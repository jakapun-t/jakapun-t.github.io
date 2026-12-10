// Publishes special talks OPEN (no password) to ../public/talks/, unlike course lessons, which
// publish.mjs encrypts into ../public/courses/. A talk is a lesson of a course whose course.yml has
// `kind: talk`; its front matter `public_name:` is the published file name.
//
//   npm run publish-talk            every lesson of the course "talks"
//   npm run publish-talk -- talks   the same, naming the course
//
// Writes public/talks/<public_name>.html plus everything in courses/<course>/files/ (handouts).
// The page sits one folder below the site root, so links to the site (../../) become ../ and the
// shared fonts come from public/courses/_fonts/ (published by publish.mjs).

import fs from 'node:fs';
import path from 'node:path';
import { buildCourse, loadCourse, COURSES_DIR } from './build.mjs';
import { COURSE_DIR } from './page.mjs';
import { copyFonts } from './fonts.mjs';

const slug = process.argv[2] ?? 'talks';
const { course, lectures } = loadCourse(slug);
if (course.kind !== 'talk') {
  console.error(`✗ ${slug} is not a talk course (course.yml needs kind: talk). Lessons are published encrypted with npm run publish.`);
  process.exit(1);
}

const outDir = path.resolve(COURSE_DIR, '..', 'public', 'talks');
fs.mkdirSync(outDir, { recursive: true });
copyFonts(path.resolve(COURSE_DIR, '..', 'public', 'courses')); // fonts live with the course pages

const { pages } = await buildCourse(slug, { dev: false, released: false });
const written = [];
for (const l of lectures) {
  const name = l.meta.public_name;
  if (!name) {
    console.error(`✗ ${l.rel}: add public_name: to the front matter (the published file name).`);
    process.exit(1);
  }
  const page = pages.find((p) => p.name === `${l.slug}.html`);
  const html = page.html
    .replaceAll('"../_fonts/', '"../courses/_fonts/')
    .replaceAll("'../_fonts/", "'../courses/_fonts/")
    .replaceAll('url(../_fonts/', 'url(../courses/_fonts/')
    .replaceAll('href="../../', 'href="../');
  const missing = [...html.matchAll(/Image not added yet[^<]*<\/[^>]+>\s*<[^>]+>([^<]+)</g)].map((m) => m[1].trim());
  if (html.includes('Image not added yet')) console.warn(`! ${name}.html has pictures not added yet${missing.length ? `: ${[...new Set(missing)].join(', ')}` : ''} (attendees will see a dashed box).`);
  if (/\.\.\/\.\.\//.test(html)) console.warn(`! ${name}.html still has a ../../ path; check its links.`);
  fs.writeFileSync(path.join(outDir, `${name}.html`), html);
  written.push(`${name}.html`);
}

const files = path.join(COURSES_DIR, slug, 'files');
if (fs.existsSync(files)) {
  for (const f of fs.readdirSync(files)) {
    fs.copyFileSync(path.join(files, f), path.join(outDir, f));
    written.push(f);
  }
}
console.log(`✓ open (no password) → public/talks/: ${written.join(', ')}`);
