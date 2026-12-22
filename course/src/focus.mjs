// Focus mode (CLAUDE.md §7): the same lecture as projector frames, one idea per frame.
// Frames are rendered here at build time; templates/focus.js only switches between them.
//
// What a section becomes:
//   ::: focus      → one frame per block, showing exactly its content (overrides the default)
//   ::: steps      → one frame, one step per list item ({focus=false}: none, for a ::: focus copy)
//   code {steps=}  → one frame that highlights one line per step, with ::: step-outputs
//   ::: transform  → one frame with the before → after tables ({focus=false}: none, for a ::: focus copy)
//   otherwise      → heading + the first example, tokens, figure, plot, dataframe, code,
//                    table or key-term list (heading alone if there is none)
// Paragraphs never show; the teacher says them. Each frame does carry the card's one-line ::: summary
// under its heading (the takeaway students keep in the slide PDF).

import { esc, inline, T, UI, icon, renderSummary, renderTokens, renderTable, renderBlocks, wrapLastExpression, ctxFile, splitColumns, outputTable, plotDataSnippet } from './render.mjs';
import { renderTransform } from './transform.mjs';
import { renderDataframe, renderPrompt, renderFigure, renderIndexExplorer, renderCards, imageTag, renderBpeExplorer } from './blocks.mjs';
import { highlightLines } from './highlight.mjs';
import { renderInteractive, INTERACTIVE_LANGS } from './interactives.mjs';
import { splitTrailingAttrs, LectureError } from './parse.mjs';

const plain = (html) => html.replace(/<[^>]+>/g, '').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&amp;/g, '&');
const bi = (th, en) => T([th ?? en ?? '', en ?? th ?? ''], { thHtml: true, enHtml: true });

export function renderFocusDeck(lecture, ctx) {
  const frames = [];
  for (const s of lecture.sections) frames.push(...sectionFrames(s, ctx));
  return frames.join('\n');
}

function sectionFrames(s, ctx) {
  ctx.section = s;
  const out = [];
  const summary = s.blocks.find((b) => b.type === 'container' && b.name === 'summary');
  const take = summary ? `<p class="fx-take">${renderSummary(summary)}</p>` : '';
  const head = (size = '') => `<header class="fx-head${size}"><h2 lang="${/[\u0E00-\u0E7F]/.test(s.title) ? 'th' : 'en'}">${inline(s.title)}</h2>${s.attrs.th ? `<p class="fx-sub" data-only="th">${inline(s.attrs.th)}</p>` : ''}${take}</header>`;
  const frame = (kind, body, { steps = 1, extra = '' } = {}) =>
    `<section class="fx-frame fx-k-${kind}" data-section="${s.id}" data-title="${esc(plain(inline(s.title)))}" data-steps="${steps}"${extra} hidden>${body}</section>`;

  // ::: columns: one two-part frame, each side showing only what projects well
  // (code, tables, figures, prompts, and lists such as a ::: steps loop beside them)
  const columnsFrame = (cols) => {
    const [main, side] = splitColumns(cols.children);
    const left = focusPiece(main, ctx);
    const right = focusPiece(side, ctx);
    if (left && right) {
      const even = cols.attrs.split === 'even' ? ' fx-cols-even' : '';
      return frame('cols', `${head(' fx-head-sm')}<div class="fx-body"><div class="fx-cols${even}"><div class="fx-col">${left}</div><div class="fx-col">${right}</div></div></div>`);
    }
    if (left || right) return frame('default', `${head(' fx-head-sm')}<div class="fx-body">${left || right}</div>`);
    return null;
  };

  let top = -1; // index in s.blocks of the top-level block being walked (focus: full)
  const walk = (nodes, fn, parentExercise = null) => {
    for (let i = 0; i < nodes.length; i++) {
      const n = nodes[i];
      if (nodes === s.blocks) top = i;
      // {focus=false} on ::: columns, ::: exercise or ::: steps: no projector frame from it or anything inside it
      // (put a compact ::: focus {page=false} copy next to it instead)
      if (n.type === 'container' && ['columns', 'exercise', 'steps'].includes(n.name) && n.attrs?.focus === 'false') continue;
      fn(n, i, nodes, parentExercise);
      if (n.type === 'container' && !['th', 'en', 'answer', 'focus', 'summary', 'columns'].includes(n.name)) {
        walk(n.children, fn, n.name === 'exercise' ? n : parentExercise);
      }
    }
  };

  const owner = [];
  walk(s.blocks, (n, i, siblings, exercise) => {
    const before = out.length;
    frameFor(n, i, siblings, exercise);
    for (let k = before; k < out.length; k++) owner[k] = top;
  });
  if (ctx.focusFull) return withPageText(s, out, owner, head, frame, ctx);
  if (out.length) return out;
  return [defaultFrame()];

  function frameFor(n, i, siblings, exercise) {
    if (n.type === 'container' && n.name === 'columns') {
      const f = columnsFrame(n);
      if (f) out.push(f);
      return;
    }
    if (n.type === 'container' && n.name === 'focus') {
      const answer = exercise?.children.find((c) => c.type === 'container' && c.name === 'answer');
      out.push(focusFrame(n, exercise, answer, head, frame, ctx));
    } else if (n.type === 'container' && n.name === 'steps') {
      out.push(stepsFrame(n, head, frame));
    } else if (n.type === 'fence' && n.attrs.steps) {
      const next = siblings[i + 1]?.type === 'fence' && siblings[i + 1].lang === 'output' ? siblings[i + 2] : siblings[i + 1];
      const stepOutputs = next?.type === 'container' && next.name === 'step-outputs' ? next : null;
      out.push(codeFrame(n, stepOutputs, s, frame, ctx));
    } else if (n.type === 'fence' && n.attrs.focus !== 'false' && siblings[i + 1]?.type === 'fence' && siblings[i + 1].lang === 'output' && siblings[i + 1].attrs.plot) {
      // a plotting cell: the code beside the chart it draws
      const plot = `<div class="fx-plot">${imageTag(siblings[i + 1].attrs.plot, { ...ctx, file: ctxFile() }, siblings[i + 1].attrs.alt ?? '', siblings[i + 1].line)}</div>`;
      out.push(frame('cols', `${head(' fx-head-sm')}<div class="fx-body"><div class="fx-cols fx-cols-plot"><div class="fx-col">${visualHtml(n, ctx)}${plotDataSnippet(n, ctx)}</div><div class="fx-col">${plot}</div></div></div>`));
    } else if (n.type === 'fence' && n.lang === 'cards' && n.attrs.focus !== 'false') {
      out.push(frame('widget', `${head(' fx-head-sm')}<div class="fx-body">${renderCards(n, { ...ctx, file: ctxFile() })}</div>`));
    } else if (n.type === 'fence' && n.lang === 'bpe-explorer' && n.attrs.focus !== 'false') {
      out.push(frame('widget', `${head(' fx-head-sm')}<div class="fx-body">${renderBpeExplorer(n, { ...ctx, file: ctxFile() })}</div>`));
    } else if (n.type === 'fence' && INTERACTIVE_LANGS.has(n.lang) && n.attrs.focus !== 'false') {
      out.push(frame('widget', `${head(' fx-head-sm')}<div class="fx-body">${renderInteractive(n, { ...ctx, file: ctxFile() })}</div>`));
    } else if (n.type === 'fence' && n.lang === 'index-explorer' && n.attrs.focus !== 'false') {
      out.push(frame('widget', `${head(' fx-head-sm')}<div class="fx-body">${renderIndexExplorer(n, { ...ctx, file: ctxFile() })}</div>`));
    } else if (n.type === 'container' && n.name === 'transform' && n.attrs.focus !== 'false') {
      out.push(frame('transform', `${head(' fx-head-sm')}<div class="fx-body">${renderTransform(n, { ...ctx, file: ctxFile(), renderBlocks: (nodes) => renderBlocks(nodes, ctx) })}</div>`));
    }
  }

  // default: heading plus the first visual block
  function defaultFrame() {
  let visual = null;
  walk(s.blocks, (n) => {
    if (visual) return;
    if (n.type === 'container' && (n.name === 'example' || n.name === 'tokens')) visual = n;
    else if (n.type === 'fence' && n.lang !== 'output' && n.lang !== 'project' && !(n.lang === 'prompt' && n.attrs.attach) && n.attrs.focus !== 'false') visual = n;
    else if (n.type === 'table' || n.type === 'deflist') visual = n;
  });
  const compact = visual && (visual.type === 'table' || visual.type === 'fence');
  return frame(visual ? 'default' : 'title', `${head(!visual ? ' fx-head-lg' : compact ? ' fx-head-sm' : '')}${visual ? `<div class="fx-body">${visualHtml(visual, ctx)}</div>` : ''}`);
  }
}

// ---------------------------------------------------------------- focus: full (talks, 2026-12)
// `focus: full` in course.yml or front matter: the projector keeps the page's own text (teacher's request: the
// slides should be as close to the page as possible). Each card still makes its usual frames, plus one frame for
// every figure, prompt, table or other visual that sits on the page outside a ::: focus block. The page text
// between them goes with them: the last plain line before a frame becomes its lead (the card's question), and
// the points, warnings and notes after a frame go under it. "อ่านเพิ่มเติม / Read more" lists stay on the page.
// A frame taller than the screen is shrunk to fit by focus.js (.fx-fit).

const READ_MORE = /^\*\*(อ่านเพิ่มเติม|Learn more|Read more)/;
const plainText = (t) => t.replace(/<[^>]+>/g, '').replace(/[*_`\\]/g, '').replace(/\s+/g, ' ').trim();

function withPageText(s, out, owner, head, frame, ctx) {
  // what the projector-only copies (::: focus {page=false}) already show, so the page version is not repeated
  const copies = s.blocks.filter((b) => b.type === 'container' && b.name === 'focus' && b.attrs?.page === 'false');
  const copyLangs = new Set(copies.flatMap((c) => c.children.filter((x) => x.type === 'fence').map((x) => x.lang)));
  const copyText = plainText(copies.map((c) => (c.lines ?? []).join(' ')).join(' '));

  const units = []; // { frames: [html] } or { text: [node] }
  const pushText = (node) => {
    const last = units[units.length - 1];
    if (last && last.text) last.text.push(node);
    else units.push({ text: [node] });
  };
  let skipList = false;
  s.blocks.forEach((n, t) => {
    const mine = out.filter((_, k) => owner[k] === t);
    // a projector-only frame (::: focus {page=false}, such as a title slide) was drawn for the screen: no page text on it
    const own = n.type === 'container' && n.name === 'focus' && n.attrs?.page === 'false';
    if (mine.length) { units.push({ frames: mine, own }); skipList = false; return; }
    if (n.type === 'container' && ['summary', 'focus', 'columns', 'exercise', 'steps', 'transform'].includes(n.name)) return;
    const visual =
      (n.type === 'fence' && !['output', 'project'].includes(n.lang) && !(n.lang === 'prompt' && n.attrs.attach) && n.attrs.focus !== 'false' && !copyLangs.has(n.lang)) ||
      n.type === 'table' || n.type === 'deflist' || (n.type === 'container' && ['example', 'tokens'].includes(n.name));
    if (visual) {
      const html = visualHtml(n, ctx);
      if (html) { units.push({ frames: [frame('page', `${head(' fx-head-sm')}<div class="fx-body">${html}</div>`)] }); skipList = false; }
      return;
    }
    if (n.type === 'md') {
      for (const chunk of n.text.split(/\n\s*\n/)) {
        const text = chunk.trim();
        if (!text) continue;
        const isList = /^\s*(?:[-*]|\d+[.)])\s/.test(text);
        if (READ_MORE.test(text)) { skipList = true; continue; }
        if (skipList && isList) continue;
        skipList = false;
        const pt = plainText(text);
        if (copyText && pt.length > 8 && copyText.includes(pt.slice(0, 24))) continue;
        pushText({ ...n, text, isList });
      }
      return;
    }
    if (n.type === 'fence' || n.type === 'html') return;
    pushText(n); // warnings, concepts and other boxed notes
  });

  const frameUnits = units.map((u, k) => (u.frames ? k : -1)).filter((k) => k >= 0);
  const takers = frameUnits.filter((k) => !units[k].own); // frames that can carry page text
  const textHtml = (nodes, cls) => (nodes.length ? `<div class="${cls}">${renderBlocks(nodes, ctx)}</div>` : '');
  if (!takers.length) {
    // nothing can carry the text: the projector-only frames as drawn, then one frame of the page text
    const all = units.flatMap((u) => u.text ?? []);
    const own = units.flatMap((u) => u.frames ?? []);
    if (!all.length) return own.length ? own : [frame('title', head(' fx-head-lg'))];
    return [...own, frame('title', `${head('')}<div class="fx-fit">${textHtml(all, 'fx-notes')}</div>`)];
  }
  const lead = new Map();
  const notes = new Map();
  units.forEach((u, k) => {
    if (!u.text) return;
    const prev = takers.filter((f) => f < k).pop();
    const next = takers.find((f) => f > k);
    let before = [...u.text];
    let after = [];
    if (next !== undefined && prev !== undefined) {
      // the last plain line opens the next frame; everything else belongs to the frame before
      const last = before[before.length - 1];
      after = last && last.type === 'md' && !last.isList ? [before.pop()] : [];
      notes.set(prev, before);
      lead.set(next, after);
    } else if (next !== undefined) lead.set(next, before);
    else notes.set(prev, before);
  });
  // long notes (many points, or a boxed warning) get a frame of their own right after the visual, so neither
  // the picture nor the text has to shrink much
  const textLen = (nodes) => nodes.reduce((t, n) => t + plainText(n.text ?? (n.lines ?? []).join(' ')).length, 0);
  const long = (nodes) => textLen(nodes) > 520;
  const result = [];
  for (const k of frameUnits) {
    const fs = units[k].frames;
    if (units[k].own) { result.push(...fs); continue; } // projector-only frames stay exactly as drawn
    const nts = notes.get(k) ?? [];
    // an exercise frame keeps its question-then-answer steps clear: the page's notes after it get their own frame
    const apart = nts.length && (long(nts) || fs.some((h) => /fx-k-exercise/.test(h)));
    fs.forEach((html, j) => {
      const l = j === 0 ? textHtml(lead.get(k) ?? [], 'fx-lead') : '';
      const nt = j === fs.length - 1 && !apart ? textHtml(nts, 'fx-notes') : '';
      // everything under the heading goes in one box that focus.js can shrink to fit the screen
      const m = html.match(/^([\s\S]*?<\/header>)([\s\S]*)(<\/section>)$/);
      if (!m) { result.push(html); return; }
      // a picture (figure or step-through) with page text: two columns, picture left, so the picture stays big
      // (teacher's request, 2026-12-11); exercises keep their question-then-answer layout
      const picture = /class="(fig|ixp)\b/.test(m[2]) && !/fx-k-exercise/.test(m[1]);
      // a tall prompt of short lines (a list or Markdown prompt) also sits left with the text beside it, so it keeps its size
      const promptLines = /class="prompt-card/.test(m[2])
        ? ((m[2].match(/class="prompt-text"[^>]*>([\s\S]*?)<\/div>/) ?? [])[1] ?? '').replace(/<br\s*\/?>/g, '\n').replace(/<[^>]+>/g, '').split('\n').filter((x) => x.trim())
        : [];
      const tallPrompt = promptLines.length >= 8 && Math.max(...promptLines.map((x) => x.length)) <= 90;
      if ((picture || tallPrompt) && (l || nt)) result.push(`${m[1]}<div class="fx-fit fx-split"><div class="fx-split-media">${m[2]}</div><div class="fx-split-text">${l}${nt}</div></div>${m[3]}`);
      else result.push(`${m[1]}<div class="fx-fit">${l}${m[2]}${nt}</div>${m[3]}`);
    });
    if (apart) result.push(frame('notes', `${head(' fx-head-sm')}<div class="fx-fit">${textHtml(nts, 'fx-notes fx-notes-big')}</div>`));
  }
  return result;
}

// What one side of a ::: columns frame shows: visuals as they are, lists as big points.
// Paragraphs and warnings are what the teacher says, so they never show.
function focusPiece(nodes, ctx) {
  return nodes
    .map((n, i) => {
      if (n.type === 'fence' && n.lang === 'output') {
        // shown under its code: in a side-by-side frame the results are what students compare
        if (nodes[i - 1]?.type !== 'fence') return '';
        if (n.attrs.plot) return `<div class="fx-plot">${imageTag(n.attrs.plot, { ...ctx, file: ctxFile() }, n.attrs.alt ?? '', n.line)}</div>`;
        return `<div class="fx-mini-out">${n.attrs.table ? outputTable(n.text, n.attrs.table) : `<pre>${esc(n.text.replace(/\s+$/, ''))}</pre>`}</div>`;
      }
      if (n.type === 'fence' && n.lang === 'prompt' && n.attrs.attach) return ''; // behind the code's Prompt button in page view
      if (n.type === 'fence') return visualHtml(n, ctx);
      if (n.type === 'table') return renderTable(n);
      if (n.type === 'md') return pointsHtml(n.text);
      if (n.type === 'container') {
        if (n.name === 'th' || n.name === 'en') {
          const inner = focusPiece(n.children, ctx);
          return inner ? `<div data-only="${n.name}" lang="${n.name}">${inner}</div>` : '';
        }
        if (n.name === 'steps') return pointsHtml(n.lines.join('\n'), true);
        if (['concept', 'example'].includes(n.name)) return focusPiece(n.children, ctx);
        if (n.name === 'tokens') return renderTokens(n);
      }
      return '';
    })
    .join('');
}

function pointsHtml(text, stripAttrs = false) {
  const items = text
    .split('\n')
    .map((l) => l.match(/^\s*(?:([-*])|(\d+)[.)])\s+(.*)$/))
    .filter(Boolean);
  if (!items.length) return '';
  const ordered = !items[0][1];
  const li = items
    .map((m) => {
      if (!stripAttrs) return `<li>${inline(m[3])}</li>`;
      const [text, attrs] = splitTrailingAttrs(m[3]);
      return `<li>${inline(text)}${attrs.th ? `<em data-only="th">${inline(attrs.th)}</em>` : ''}</li>`;
    })
    .join('');
  return ordered ? `<ol class="fx-points">${li}</ol>` : `<ul class="fx-points">${li}</ul>`;
}

function visualHtml(n, ctx) {
  if (n.type === 'container' && n.name === 'example') {
    const inner = n.children.filter((c) => !(c.type === 'container' && ['th', 'en'].includes(c.name)));
    return `<div class="fx-example">${inner.map((c) => visualHtml(c, ctx) ?? '').join('')}</div>`;
  }
  if (n.type === 'container' && n.name === 'tokens') return renderTokens(n);
  if (n.type === 'table') return renderTable(n);
  if (n.type === 'deflist') {
    return `<ul class="fx-terms">${n.items.map((it) => `<li lang="en">${inline(splitTrailingAttrs(it.term)[0])}</li>`).join('')}</ul>`;
  }
  if (n.type === 'fence') {
    if (n.lang === 'dataframe') return renderDataframe(n, { ...ctx, file: ctxFile() });
    if (n.lang === 'prompt') return renderPrompt(n, { ...ctx, file: ctxFile() });
    if (n.lang === 'figure') return renderFigure(n, { ...ctx, file: ctxFile() });
    if (n.lang === 'cards') return renderCards(n, { ...ctx, file: ctxFile() });
    if (['plot', 'error', 'formula', 'read-result'].includes(n.lang)) return '';
    return `<pre class="fx-code fx-code-plain"><code>${codeLines(n, ctx)}</code></pre>`;
  }
  if (n.type === 'md') return '';
  return '';
}

function codeLines(n, ctx) {
  let code = n.text.replace(/\s+$/, '');
  if (ctx.env === 'vscode' && ['python', 'py', 'python3'].includes(n.lang)) code = wrapLastExpression(code);
  return highlightLines(code, n.lang)
    .map((l, k) => `<span class="ln" data-ln="${k + 1}"><span class="ln-n" aria-hidden="true">${k + 1}</span><span class="ln-c">${l || ' '}</span></span>`)
    .join('');
}

// ---------------------------------------------------------------- ::: focus (and exercises)
// An exercise frame shows its question and, one step later, the answers; the page's
// "Exercise · 3 min · On your own" label stays off the projector (teacher's request, 2026-10-18).

function focusFrame(n, exercise, answer, head, frame, ctx) {
  // a focus block that is only a list shows as points, not one display sentence (talks, 2026-12)
  const isList = n.children.length === 1 && n.children[0].type === 'md' && /^\s*(?:[-*]|\d+[.)])\s/.test(n.children[0].text);
  const onlyText = !isList && n.children.length === 1 && n.children[0].type === 'md' && !n.children[0].text.includes('\n\n');
  const content = onlyText ? `<p class="fx-display">${inline(n.children[0].text.trim())}</p>` : `<div class="fx-blocks${isList ? ' fx-list-only' : ''}">${renderBlocks(n.children, ctx)}</div>`;
  // a frame that is only a figure, a table, cards or a transform: small heading, so the visual gets the height
  const visualOnly = n.children.every((c) => (c.type === 'fence' && ['figure', 'cards'].includes(c.lang)) || c.type === 'table' || (c.type === 'container' && c.name === 'transform'));
  if (!exercise) return frame('focus', `${head(visualOnly ? ' fx-head-sm' : '')}<div class="fx-body">${content}</div>`);

  // "- 1. question" would show a bullet and a number: keep the number only
  const question = ctx.focusAnswers ? content.replace(/<li>(?=\s*(?:<p>)?\s*(?:<span[^>]*>)?\s*\d+[.)]\s)/g, '<li class="fx-numbered">') : content;
  const steps = [`<div class="fx-step" data-step="0">${question}</div>`];
  const texts = answer && ctx.focusAnswers ? answerTexts(answer, ctx) : [];
  if (texts.length) texts.forEach((html, k) => steps.push(`<div class="fx-step fx-step-answer" data-step="${k + 1}">${html}</div>`));
  else if (answer) steps.push(`<div class="fx-step" data-step="1">${answerCards(answer)}</div>`);
  return frame(
    'exercise',
    `${head(' fx-head-sm')}<div class="fx-body fx-reveal">${steps.join('')}${ctx.focusAnswers ? fullQuestion(n, exercise, ctx) : ''}</div>`,
    { steps: steps.length, extra: answer ? ' data-answer="1"' : '' },
  );
}

// The page's whole question, shown across the frame until the answer appears; the short ::: focus copy then stays
// beside the answer. Text and tables only: a question with a picture or code keeps its short copy. templates/focus.js
// fits the size, and falls back to the short copy when the question cannot fit.
function fullQuestion(n, exercise, ctx) {
  const plain = (c) => ['md', 'table'].includes(c.type) || (c.type === 'container' && ['th', 'en'].includes(c.name) && c.children.every(plain));
  const parts = exercise.children.filter((c) => !(c.type === 'container' && ['focus', 'answer'].includes(c.name)));
  if (!n.children.every(plain) || !parts.length || !parts.every(plain)) return '';
  return `<div class="fx-full">${renderBlocks(parts, ctx)}</div>`;
}

// `focus_answers: true` (course.yml): an answer written as ::: th / ::: en text shows on the projector as
// that text, beside the question. A long one takes two or three steps, a few list items at a time.
// Without the option such an answer step is empty (llm, 2026-12-22).
function answerTexts(answer, ctx) {
  if (/fx-answer-card/.test(answerCards(answer))) return [];
  const size = (nodes) => Math.max(0, ...nodes.map((c) => (c.children ? c.children.reduce((t, x) => t + (x.text ?? '').length, 0) : (c.text ?? '').length)));
  const isItem = (l) => /^(?:\d+[.)]|[-*])\s/.test(l);
  const lists = answer.children.map((c) => (['th', 'en'].includes(c.name) && c.children?.length === 1 && c.children[0].type === 'md' ? c.children[0].text.split('\n') : null));
  const counts = lists.map((l) => (l ? l.filter(isItem).length : 0));
  const same = counts.length && counts.every((n) => n > 1 && n === counts[0]);
  const pages = same ? Math.min(3, counts[0], Math.ceil(size(answer.children) / 500)) : 1;
  // deal the items to the pages by length, measured on the longer language
  const lens = Array.from({ length: same ? counts[0] : 0 }, () => 0);
  if (same) for (const l of lists) { let k = -1; const own = lens.map(() => 0); for (const line of l) { if (isItem(line)) k++; if (k >= 0) own[k] += line.length; } own.forEach((n, i) => { lens[i] = Math.max(lens[i], n); }); }
  const total = lens.reduce((t, n) => t + n, 0);
  let run = 0;
  const pageOf = lens.map((n) => { const at = Math.min(pages - 1, Math.floor(((run + n / 2) / total) * pages)); run += n; return at; });
  const out = [];
  for (let pg = 0; pg < pages; pg++) {
    const nodes = pages === 1 ? answer.children : answer.children.map((c, i) => {
      let k = -1;
      const text = lists[i].filter((line) => { if (isItem(line)) k++; return k < 0 ? pg === 0 : pageOf[k] === pg; }).join('\n');
      return { ...c, children: [{ ...c.children[0], text }] };
    });
    const hasTable = answer.children.some((c) => c.type === 'table' || (c.children ?? []).some((x) => x.type === 'table'));
    const len = size(nodes) + (hasTable ? 600 : 0);
    if (!len) continue;
    out.push(`<div class="fx-answer-text fx-answer-${len > 430 ? 'sm' : len > 260 ? 'md' : 'lg'}">${renderBlocks(nodes, ctx)}</div>`);
  }
  return out;
}

function answerCards(answer) {
  // list items of the answer itself: not lines inside a code or prompt fence, and not lists
  // inside a nested ::: th / ::: en block (those explain the answer in page view)
  let inFence = false;
  let depth = 0;
  const listLines = answer.lines.filter((l) => {
    if (/^\s*(```|~~~)/.test(l)) inFence = !inFence;
    if (inFence) return false;
    if (/^\s*:::\s*\S/.test(l)) depth++;
    else if (/^\s*:::\s*$/.test(l)) depth = Math.max(0, depth - 1);
    return depth === 0;
  });
  const cards = listLines
    .map((l) => l.match(/^\s*[-*]\s+(.*)$/))
    .filter(Boolean)
    .map((m) => {
      const [text, attrs] = splitTrailingAttrs(m[1]);
      return `<li class="fx-answer-card"><span class="fx-answer-term">${inline(text.replace(/:\s*$/, ''))}</span>${attrs.th || attrs.en ? `<span class="fx-answer-meaning">${bi(attrs.th && inline(attrs.th), attrs.en && inline(attrs.en))}</span>` : ''}</li>`;
    });
  return `<ul class="fx-answers">${cards.join('')}</ul>`;
}

// ---------------------------------------------------------------- ::: steps

function parseSteps(n) {
  const items = [];
  for (const line of n.lines) {
    const m = line.match(/^\s*\d+[.)]\s+(.*)$/);
    if (m) {
      const [text, attrs] = splitTrailingAttrs(m[1]);
      items.push({ text: text.trim(), attrs });
    } else if (line.trim()) {
      throw new LectureError(ctxFile(), n.line, '::: steps must be a numbered list (1. 2. 3.)');
    }
  }
  if (!items.length) throw new LectureError(ctxFile(), n.line, '::: steps is empty');
  return items;
}

function stepsFrame(n, head, frame) {
  const items = parseSteps(n);
  const morph = items.some((it) => it.text.includes('→') || it.attrs.prompt_th || it.attrs.prompt_en || it.attrs.note_th || it.attrs.note_en);
  if (!morph) {
    // a plain list: past steps stay, faded; future steps stay hidden
    const lis = items.map((it, k) => `<li class="fx-step" data-step="${k}">${inline(it.text)}${it.attrs.th ? `<span class="fx-note" data-only="th">${inline(it.attrs.th)}</span>` : ''}${note(it)}</li>`).join('');
    return frame('steps fx-list', `${head()}<div class="fx-body"><ol class="fx-steplist">${lis}</ol></div>`, { steps: items.length });
  }

  // a morphing stage: one object changes in place (string → dashed box → token chips)
  let object = null;
  const past = [];
  const stages = items.map((it, k) => {
    const m = it.text.match(/^(.*?)\s*→\s*(.*)$/);
    let caption = '';
    if (!m) {
      object = { kind: 'text', html: inline(it.text) };
      const p = it.attrs.prompt_th || it.attrs.prompt_en ? bi(it.attrs.prompt_th, it.attrs.prompt_en) : '';
      caption = p ? `<p class="fx-prompt">${p}</p>` : '';
    } else {
      const [, label, result] = m;
      let summary = result;
      let tone = it.attrs.result ?? null;
      if (result.includes('|')) {
        const parts = result.split('|').map((t) => t.trim()).filter(Boolean);
        object = { kind: 'chips', parts };
        summary = `${parts.length} tokens`;
        tone ??= 'ok';
      } else if (/^\d+\s+\S+$/.test(result.trim()) && object) {
        // "split() → 1 token": the same object, now marked as one unit
        object = { ...object, kind: object.kind === 'chips' ? 'chips' : 'boxed' };
        tone ??= 'bad';
      } else {
        object = { kind: 'text', html: inline(result) };
      }
      const pastHtml = past.length ? `<p class="fx-past">${past.map((p) => `(${p})`).join(' ')}</p>` : '';
      caption = `<p class="fx-caption"><span class="fx-label${tone ? ` tone-${tone}` : ''}">${tone === 'ok' ? icon('ok', 26) : tone === 'bad' ? icon('bad', 26) : ''}<code>${esc(label)}</code> → ${esc(summary)}</span>${note(it)}</p>${pastHtml}`;
      past.push(`${esc(label)} → ${esc(summary)}`);
    }
    return `<div class="fx-step" data-step="${k}"><div class="fx-object">${objectHtml(object)}</div>${caption}</div>`;
  });
  return frame('steps fx-morph', `${head(' fx-head-sm')}<div class="fx-body"><div class="fx-stage">${stages.join('')}</div></div>`, { steps: items.length });
}

function note(it) {
  return it.attrs.note_th || it.attrs.note_en ? `<span class="fx-note">${bi(it.attrs.note_th && inline(it.attrs.note_th), it.attrs.note_en && inline(it.attrs.note_en))}</span>` : '';
}

function objectHtml(o) {
  if (!o) return '';
  if (o.kind === 'chips') return `<ul class="fx-chips">${o.parts.map((p) => `<li>${inline(p)}</li>`).join('')}</ul>`;
  return `<p class="fx-string${o.kind === 'boxed' ? ' is-boxed' : ''}">${o.html}</p>`;
}

// ---------------------------------------------------------------- code step-through

function codeFrame(n, stepOutputs, s, frame, ctx) {
  const lines = String(n.attrs.steps).split(',').map((x) => Number(x.trim())).filter(Boolean);
  const total = n.text.replace(/\s+$/, '').split('\n').length;
  const bad = lines.find((l) => l < 1 || l > total);
  if (bad) throw new LectureError(ctxFile(), n.line, `steps="${n.attrs.steps}" names line ${bad}, but the code has ${total} lines`);
  const outputs = {};
  for (const l of stepOutputs?.lines ?? []) {
    const m = l.match(/^\s*(\d+)\s*:\s?(.*)$/);
    if (m) outputs[m[1]] = m[2];
  }
  const side = lines
    .map((ln, k) => {
      const out = outputs[ln];
      return `<div class="fx-step fx-out" data-step="${k}"><p class="fx-out-label">${T([`ผลลัพธ์ของบรรทัด ${ln}`, `Output of line ${ln}`])}</p>${
        out != null ? `<pre class="fx-out-value">${esc(out)}</pre>` : `<p class="fx-out-none">${T(['บรรทัดนี้ไม่แสดงผล', 'This line prints nothing'])}</p>`
      }</div>`;
    })
    .join('');
  // long lines get a wider code column and smaller type so nothing is cut off
  const longest = Math.max(...n.text.split('\n').map((l) => l.length));
  const width = longest > 62 ? ' fx-code-xlong' : longest > 44 ? ' fx-code-long' : '';
  return frame(
    'code',
    `<header class="fx-head fx-head-sm"><h2 lang="${/[\u0E00-\u0E7F]/.test(s.title) ? 'th' : 'en'}">${inline(s.title)}</h2></header><div class="fx-codegrid${width}"><pre class="fx-code"><code>${codeLines(n, ctx)}</code></pre><div class="fx-side">${side}</div></div>`,
    { steps: lines.length, extra: ` data-lines="${lines.join(',')}"` },
  );
}

// ---------------------------------------------------------------- deck chrome

export function focusDeckHtml(framesHtml) {
  return `<div id="focus" class="fx" hidden role="dialog" aria-modal="true" aria-label="โหมดโฟกัส / Focus mode" tabindex="-1">
<div class="fx-top"><span class="fx-where"></span><span class="fx-count" aria-live="polite"></span></div>
<div class="fx-frames">
${framesHtml}
</div>
<div class="fx-bottom">
<div class="fx-progress"></div>
<div class="fx-keys">
<button type="button" class="fx-key" data-fx="next"><span aria-hidden="true">→</span> <span class="fx-next-label"></span></button>
<button type="button" class="fx-key" data-fx="prev"><span aria-hidden="true">←</span> ${T(['ย้อนกลับ', 'Back'])}</button>
<button type="button" class="fx-key" data-fx="exit"><kbd>F</kbd> ${T(['ออก', 'Exit'])}</button>
</div>
</div>
</div>`;
}
