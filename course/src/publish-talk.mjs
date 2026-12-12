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
import crypto from 'node:crypto';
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

// A talk is public, so its pictures need not sit inside the HTML (course pages must keep them inside the encrypted
// payload). Each distinct picture becomes one file in public/talks/img/, named by its content, byte for byte the same:
// the page and the projector share it, and phones fetch a photo only when the reader gets near it.
// Wide screens fetch everything at once, so the slides keep working if the room's Wi-Fi drops.
const imgDir = path.join(outDir, 'img');
fs.mkdirSync(imgDir, { recursive: true });
const pictures = new Set();
function pixelSize(b, type) {
  if (type === 'png') return [b.readUInt32BE(16), b.readUInt32BE(20)];
  for (let i = 2; type === 'jpeg' && i + 9 < b.length; ) {
    if (b[i] !== 0xff) { i++; continue; }
    const m = b[i + 1];
    if (m >= 0xc0 && m <= 0xcf && ![0xc4, 0xc8, 0xcc].includes(m)) return [b.readUInt16BE(i + 7), b.readUInt16BE(i + 5)];
    i += m === 0xff ? 1 : 2 + b.readUInt16BE(i + 2);
  }
  return null;
}
function picturesToFiles(html) {
  const out = html.replace(/(href|src)="data:image\/(png|jpeg);base64,([A-Za-z0-9+/=]+)"/g, (_, attr, type, b64) => {
    const bytes = Buffer.from(b64, 'base64');
    const name = `${crypto.createHash('sha256').update(bytes).digest('hex').slice(0, 16)}.${type === 'png' ? 'png' : 'jpg'}`;
    if (!pictures.has(name)) fs.writeFileSync(path.join(imgDir, name), bytes);
    pictures.add(name);
    // the size keeps the layout still (and the slide fitting right) before the picture arrives
    const size = attr === 'src' ? pixelSize(bytes, type) : null;
    return attr === 'src'
      ? `loading="lazy" decoding="async"${size ? ` width="${size[0]}" height="${size[1]}"` : ''} src="img/${name}"`
      : `href="img/${name}"`;
  });
  const loader = `<script>(function(){function all(){document.querySelectorAll('img[loading="lazy"]').forEach(function(i){i.loading='eager';});}
addEventListener('load',function(){if(innerWidth>=900)all();});addEventListener('beforeprint',all);
document.addEventListener('click',function(e){if(e.target.closest&&e.target.closest('[data-print-slides]'))all();},true);})();</script>`;
  const end = out.lastIndexOf('</body>');
  return out.slice(0, end) + loader + '\n' + out.slice(end);
}

const { pages } = await buildCourse(slug, { dev: false, released: false });
const written = [];
for (const l of lectures) {
  const name = l.meta.public_name;
  if (!name) {
    console.error(`✗ ${l.rel}: add public_name: to the front matter (the published file name).`);
    process.exit(1);
  }
  const page = pages.find((p) => p.name === `${l.slug}.html`);
  const html = picturesToFiles(page.html)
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

for (const f of fs.readdirSync(imgDir)) if (!pictures.has(f)) fs.rmSync(path.join(imgDir, f)); // no longer used

const files = path.join(COURSES_DIR, slug, 'files');
if (fs.existsSync(files)) {
  for (const f of fs.readdirSync(files)) {
    fs.copyFileSync(path.join(files, f), path.join(outDir, f));
    written.push(f);
  }
}
console.log(`✓ open (no password) → public/talks/: ${written.join(', ')} + ${pictures.size} pictures in img/`);
