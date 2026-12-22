// Builds unencrypted lecture pages into .preview/ (npm run build). publish.mjs reuses buildCourse
// and encrypts the result. The preview holds every lesson (unreleased ones carry a badge); the
// published build holds only released lessons (release.mjs).
//
//   node src/build.mjs            all courses
//   node src/build.mjs nlp-basic  one course

import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { load as loadYaml } from 'js-yaml';
import { parseLecture, LectureError } from './parse.mjs';
import { renderLecture, setFile, esc, T, UI, formatDate } from './render.mjs';
import { initHighlighter } from './highlight.mjs';
import { pageHtml, lessonNavHtml, COURSE_DIR } from './page.mjs';
import { renderFocusDeck, focusDeckHtml } from './focus.mjs';
import { copyFonts } from './fonts.mjs';
import { releaseOf, todayBangkok } from './release.mjs';

// COURSE_SOURCES lets tests build from another folder
export const COURSES_DIR = process.env.COURSE_SOURCES ? path.resolve(process.env.COURSE_SOURCES) : path.join(COURSE_DIR, 'courses');
// COURSE_PREVIEW writes the preview somewhere else (building one lesson on its own)
export const PREVIEW_DIR = process.env.COURSE_PREVIEW ? path.resolve(process.env.COURSE_PREVIEW) : path.join(COURSE_DIR, '.preview');

export function listCourses() {
  if (!fs.existsSync(COURSES_DIR)) return [];
  return fs
    .readdirSync(COURSES_DIR, { withFileTypes: true })
    .filter((d) => d.isDirectory() && fs.existsSync(path.join(COURSES_DIR, d.name, 'course.yml')))
    .map((d) => d.name);
}

export function loadCourse(slug) {
  const dir = path.join(COURSES_DIR, slug);
  const ymlPath = path.join(dir, 'course.yml');
  if (!fs.existsSync(ymlPath)) throw new Error(`No course "${slug}" (expected ${path.relative(COURSE_DIR, ymlPath)})`);
  const course = { slug, ...loadYaml(fs.readFileSync(ymlPath, 'utf8')) };
  const readAll = (pattern) =>
    fs
      .readdirSync(dir)
      .filter((f) => pattern.test(f))
      .sort()
      .map((f) => {
        const file = path.join(dir, f);
        const rel = path.relative(COURSE_DIR, file);
        const lecture = parseLecture(fs.readFileSync(file, 'utf8'), rel);
        return { slug: f.replace(/\.md$/, ''), file, rel, ...lecture };
      });
  const lectures = readAll(/^lesson\d+.*\.md$/).sort((a, b) => Number(a.meta.lesson) - Number(b.meta.lesson));
  const seen = new Map();
  for (const l of lectures) {
    if (l.meta.lesson == null || !Number.isInteger(Number(l.meta.lesson))) throw new LectureError(l.rel, 1, 'front matter needs "lesson:" (its running number in the course, e.g. lesson: 10)');
    if (seen.has(Number(l.meta.lesson))) throw new LectureError(l.rel, 1, `lesson ${l.meta.lesson} is also used by ${seen.get(Number(l.meta.lesson))}`);
    seen.set(Number(l.meta.lesson), l.rel);
  }
  // Handouts (2026-12): assignment, project and exam-guide pages, `handout-<code>-*.md` with front matter `handout: a1`
  // (two characters, also the prefix of its section IDs). They have no lesson number and stay out of prev / next.
  const handouts = readAll(/^handout-.*\.md$/);
  const codes = new Map();
  for (const h of handouts) {
    const code = String(h.meta.handout ?? '');
    if (!/^[a-z][a-z\d]$/.test(code)) throw new LectureError(h.rel, 1, 'front matter needs "handout:" (a two-character code, e.g. handout: a1)');
    if (codes.has(code)) throw new LectureError(h.rel, 1, `handout ${code} is also used by ${codes.get(code)}`);
    codes.set(code, h.rel);
  }
  return { dir, course, lectures, handouts };
}

// Returns { course, pages: [{ name, html }], skipped } for one course. Throws LectureError on
// authoring mistakes.
//   released: true  → build only lessons whose release date has come (publish); the rest are
//                     returned in `skipped`, listed on the course home without a link, and
//                     left out of prev / next
//   released: false → build every lesson, with a "not published yet" badge on unreleased ones
export async function buildCourse(slug, { dev = false, released = false } = {}) {
  await initHighlighter();
  const { dir, course, lectures, handouts } = loadCourse(slug);
  const today = todayBangkok();
  for (const l of [...lectures, ...handouts]) l.release = releaseOf(course, l, today);
  const built = released ? lectures.filter((l) => l.release.released) : lectures;
  // prev / next follow the lesson numbers, not the calendar
  const navInfo = (l) => (l ? { slug: l.slug, lesson: Number(l.meta.lesson), title: l.meta.title, title_th: l.meta.title_th } : null);

  const pages = [];
  const builtHandouts = released ? handouts.filter((h) => h.release.released) : handouts;
  for (const lec of [...built, ...builtHandouts]) {
    const meta = lec.meta;
    const index = built.indexOf(lec);
    if (!meta.title) throw new LectureError(lec.rel, 1, 'front matter needs "title:"');
    const isHandout = meta.handout != null;
    const lessonPad = isHandout ? String(meta.handout) : String(meta.lesson).padStart(2, '0');
    const idPrefix = isHandout ? `${lessonPad}-` : `l${lessonPad}-`;
    for (const s of lec.sections) {
      if (!s.id.startsWith(idPrefix)) throw new LectureError(lec.rel, s.line, `section ID "${s.id}" should start with ${idPrefix} on this page`);
    }

    const files = {};
    let fileSeq = 0;
    const ctx = {
      env: meta.env ?? course.env ?? 'colab',
      install: meta.install ?? course.install ?? null,
      // `code: collapsed` in course.yml or front matter folds the code cells; a lesson's `code: open` unfolds them
      codeCollapsed: (meta.code ?? course.code) === 'collapsed',
      // `prompt_switch: true` (course.yml or front matter): each bilingual prompt gets its own ไทย | EN buttons (talks, 2026-12)
      promptSwitch: (meta.prompt_switch ?? course.prompt_switch) === true,
      promptLang: course.lang === 'en' ? 'en' : 'th',
      // `focus: full` (course.yml or front matter): the projector frames keep the page's text (talks, 2026-12; src/focus.mjs)
      // `focus_answers: true`: text answers of an exercise show on its projector frame (src/focus.mjs answerText)
      focusAnswers: (meta.focus_answers ?? course.focus_answers) === true,
      focusFull: (meta.focus ?? course.focus) === 'full',
      chartData: meta.chart_data ?? null, // default table for plot cells' cols= snippets
      chartDataName: meta.chart_data_name ?? null,
      installShown: false,
      dev,
      cellCount: 0,
      figureCount: 0,
      sourceDir: dir,
      lessonPad,
      addFile(f) {
        const id = `f${++fileSeq}`;
        files[id] = f;
        return id;
      },
      readData(rel, line) {
        const p = path.join(dir, rel);
        if (!fs.existsSync(p)) throw new LectureError(lec.rel, line, `file "${rel}" not found in ${path.relative(COURSE_DIR, dir)}/`);
        return fs.readFileSync(p, 'utf8');
      },
      notebookFor(node) {
        if (!node.attrs.notebook) return null;
        const p = path.join(dir, node.attrs.notebook);
        if (!fs.existsSync(p)) throw new LectureError(lec.rel, node.line, `notebook "${node.attrs.notebook}" not found`);
        return fs.readFileSync(p, 'utf8');
      },
    };
    if (!['colab', 'vscode'].includes(ctx.env)) throw new LectureError(lec.rel, 1, `env must be colab or vscode, not "${ctx.env}"`);

    setFile(lec.rel);
    const { sectionsHtml, toc } = renderLecture(lec, ctx);
    const focusDeck = focusDeckHtml(renderFocusDeck(lec, ctx));
    const html = pageHtml({
      course,
      meta,
      lessonPad,
      sectionsHtml,
      toc,
      sectionCount: lec.sections.length,
      lessonNav: isHandout ? '' : lessonNavHtml(navInfo(built[index - 1]), navInfo(built[index + 1])),
      scheduled: isHandout ? null : scheduleFor(course, meta.lesson),
      release: lec.release,
      files,
      dev,
      focusDeck,
      srcFile: lec.rel,
      frontMatter: lec.frontMatter,
    });
    pages.push({ name: `${lec.slug}.html`, html, lecture: lec });
  }
  pages.push({ name: 'index.html', html: courseHomeHtml(course, lectures, dev, released, handouts) });
  const skipped = [...lectures.filter((l) => !built.includes(l)), ...handouts.filter((h) => !builtHandouts.includes(h))].map((l) => ({ name: `${l.slug}.html`, lesson: Number(l.meta.lesson), release: l.release.date }));
  return { course, pages, skipped };
}

// This year's date for a lesson, from course.yml schedule (lesson pages never hard-code it).
export function scheduleFor(course, lesson) {
  return (course.schedule ?? []).find((e) => Number(e.lesson) === Number(lesson)) ?? null;
}

// Course home: this year's schedule from course.yml, linking the lessons that exist. With
// `released`, a lesson whose release date has not come shows that date instead of a link.
function courseHomeHtml(course, lectures, dev, released, handouts = []) {
  const byLesson = new Map(lectures.map((l) => [Number(l.meta.lesson), l]));
  const entries = course.schedule?.length ? course.schedule : lectures.map((l) => ({ lesson: l.meta.lesson }));
  const items = entries
    .map((e) => {
      const date = formatDate(e.date);
      const when = [date ? T(date) : '', e.week ? T(UI.week(e.week)) : ''].filter(Boolean).join('<span aria-hidden="true"> · </span>');
      if (e.lesson == null) {
        return `<li class="sched-row is-event"><span class="sched-when">${when}</span><span class="sched-title">${T([e.note_th ?? e.note ?? '', e.note ?? e.note_th ?? ''])}</span></li>`;
      }
      const l = byLesson.get(Number(e.lesson));
      const title = l?.meta.title ?? e.title ?? '';
      const titleTh = l?.meta.title_th ?? e.title_th;
      const name = `<span class="sched-n">${T(UI.lesson(e.lesson))}</span><span class="sched-name"><span lang="en">${esc(title)}</span>${titleTh ? `<span class="cell-sub" data-only="th">${esc(titleTh)}</span>` : ''}</span>`;
      if (l && !l.release.released) {
        const opens = formatDate(l.release.date);
        if (released) return `<li class="sched-row"><span class="sched-when">${when}</span><span class="sched-title">${name}<span class="sched-soon">${T(UI.opens(opens))}</span></span></li>`;
        return `<li class="sched-row is-open"><span class="sched-when">${when}</span><a class="sched-title" href="${l.slug}.html">${name}<span class="badge-unreleased">${T(UI.unreleased(opens))}</span></a></li>`;
      }
      return l
        ? `<li class="sched-row is-open"><span class="sched-when">${when}</span><a class="sched-title" href="${l.slug}.html">${name}</a></li>`
        : `<li class="sched-row"><span class="sched-when">${when}</span><span class="sched-title">${name}<span class="sched-soon">${T(UI.notYet)}</span></span></li>`;
    })
    .join('');
  const sectionsHtml = `<section class="card section"><div class="section-body"><div class="section-head"><h2 id="sched-title">${T(['ตารางเรียน', 'Schedule'])}</h2></div><ul class="sched" aria-labelledby="sched-title">${items}</ul></div></section>`;
  // assignments, project and exam guide: one row each, with its due date
  const hItems = handouts
    .map((h) => {
      const m = h.meta;
      const due = formatDate(m.due);
      const when = due ? T([`ส่ง ${due[0]}`, `Due ${due[1]}`]) : m.when_en || m.when_th ? T([m.when_th ?? m.when_en, m.when_en ?? m.when_th]) : '';
      const name = `<span class="sched-n">${T([m.label_th ?? m.label_en ?? '', m.label_en ?? m.label_th ?? ''])}</span><span class="sched-name"><span lang="en">${esc(m.title)}</span>${m.title_th ? `<span class="cell-sub" data-only="th">${esc(m.title_th)}</span>` : ''}</span>`;
      const head = `<span class="sched-when">${when}</span>`;
      if (h.release.released) return `<li class="sched-row is-open">${head}<a class="sched-title" href="${h.slug}.html">${name}</a></li>`;
      const opens = formatDate(h.release.date);
      if (released) return `<li class="sched-row">${head}<span class="sched-title">${name}<span class="sched-soon">${T(UI.opens(opens))}</span></span></li>`;
      return `<li class="sched-row is-open">${head}<a class="sched-title" href="${h.slug}.html">${name}<span class="badge-unreleased">${T(UI.unreleased(opens))}</span></a></li>`;
    })
    .join('');
  const handoutsHtml = hItems
    ? `<section class="card section"><div class="section-body"><div class="section-head"><h2 id="handouts-title">${T(['งานและโปรเจกต์', 'Assignments and project'])}</h2></div><ul class="sched" aria-labelledby="handouts-title">${hItems}</ul></div></section>`
    : '';
  return pageHtml({
    course,
    meta: { lesson: '', title: course.title, title_th: course.title_th, lead_th: course.lead_th, lead_en: course.lead_en },
    lessonPad: '',
    sectionsHtml: sectionsHtml + handoutsHtml,
    toc: '',
    sectionCount: lectures.length,
    lessonNav: '',
    files: {},
    dev,
  })
    .replace(/<ul class="pills">[\s\S]*?<\/ul>/, '')
    .replace(/<title>[^<]*<\/title>/, `<title>${esc(course.title)}</title>`)
    .replace('class="wrap layout"', 'class="wrap layout layout-home"');
}

export function writePages(outDir, slug, pages) {
  const dir = path.join(outDir, slug);
  fs.mkdirSync(dir, { recursive: true });
  for (const p of pages) fs.writeFileSync(path.join(dir, p.name), p.html);
  copyFonts(outDir);
  // a course's files/ folder (e.g. a talk's practice PDF) is linked from its pages by a plain relative link
  const files = path.join(COURSES_DIR, slug, 'files');
  if (fs.existsSync(files)) for (const f of fs.readdirSync(files)) fs.copyFileSync(path.join(files, f), path.join(dir, f));
}

async function main() {
  const only = process.argv[2];
  const slugs = only ? [only] : listCourses();
  if (!slugs.length) {
    console.error('No courses found in course/courses/.');
    process.exit(1);
  }
  const t0 = Date.now();
  for (const slug of slugs) {
    const { pages } = await buildCourse(slug, { dev: process.env.COURSE_DEV === '1' });
    writePages(PREVIEW_DIR, slug, pages);
    console.log(`built ${slug}: ${pages.map((p) => p.name).join(', ')}`);
  }
  console.log(`→ ${path.relative(process.cwd(), PREVIEW_DIR) || '.preview'}/ in ${Date.now() - t0} ms`);
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  main().catch((err) => {
    if (err instanceof LectureError) console.error(`✗ ${err.message}`);
    else console.error(err);
    process.exit(1);
  });
}
