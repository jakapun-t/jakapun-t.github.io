# Course pages: build brief

This folder (`course/`) turns lecture Markdown into password-protected lecture pages for
**jakapun-t.github.io**. Read this whole file before writing code. The design was settled in a
long session; follow it rather than re-deciding. Ask before changing anything marked **Decided**.

**Writing or changing a lesson? Read `LESSON-STYLE.md` first** (teaching style the teacher asked for;
`courses/nlp-basic/lesson10-pandas.md` is the model lesson).

Owner: อ.ดร.จักรพันธ์ เตไชยา (Jakapun Tachaiya), Linguistics / Language and Information Technology,
Chulalongkorn University. Courses: Python, pandas, scikit-learn, matplotlib, statistics for
digital humanities and NLP. Students are humanities majors, many new to programming.

---

## 1. Goal

- Stop rebuilding Google Slides every week. One Markdown file per lecture is the only thing the
  teacher edits.
- The same file produces **two views of one page**:
  - **Page view** for reading and review (scrolls, full explanations).
  - **Focus mode** for teaching on a projector (one idea per frame, step-by-step reveal).
- Pages are **static**, hosted on the existing GitHub Pages site, and **encrypted with one fixed
  password per course** (StatiCrypt). Nothing readable is ever committed.

## 2. Where things live (Decided)

```
jakapun-t.github.io/                 existing Vite + React site, deployed by .github/workflows/deploy.yml
├── src/ ...                        do not touch the existing site except to add a link to courses
├── public/courses/<course>/        ENCRYPTED output only, committed, shipped by the existing deploy
│   ├── index.html                  course home (encrypted): this year's schedule
│   └── lesson10-pandas.html        one encrypted file per lesson
└── course/                         this tool (own package.json, separate from the site)
    ├── CLAUDE.md                   this file
    ├── tokens.css                  design tokens (source of truth for colors/type)
    ├── reference/                  static HTML exports of the approved designs (visual spec)
    ├── courses/<course>/           SOURCE, gitignored, backed up outside git (Google Drive)
    │   ├── course.yml              course settings + this year's schedule (lesson → week, date)
    │   ├── lesson10-pandas.md      lessons are numbered in course order, never by week
    │   ├── data/*.csv              dataframe sources
    │   ├── images/*.png            figures and plot images
    │   └── notebooks/*.ipynb
    ├── templates/                  page shell, focus mode, password screen
    ├── src/                        build code
    ├── .preview/                   unencrypted local preview, gitignored
    ├── .env                        COURSE_PASSWORD_<COURSE>=..., gitignored
    └── .env.example
```

Course slug for the first course: `nlp-basic` ("Basic Programming for NLP").

## 3. Commands to build

| Command | Does |
|---|---|
| `npm run dev` | Build unencrypted into `.preview/`, serve on localhost, rebuild + reload on save |
| `npm run build` | Build unencrypted HTML into `.preview/` once |
| `npm run publish -- <course>` | Build, encrypt with the password from `.env`, write to `../public/courses/<course>/`. Only released lessons (see Release dates); `--all` publishes every lesson (testing only) |
| `npm run check` | The guard (section 9) on demand |
| `npm run outputs -- <course> <lesson>` | Run a lesson's Python cells with `course/.venv` (Colab's pandas, 2.2.x) and write the real results into its ```output blocks |

The teacher's loop: edit `.md` → watch `npm run dev` → `npm run publish -- nlp-basic` → commit → push.
The existing deploy workflow then ships `public/`.

## 4. Design system (Decided)

All values are in `tokens.css`. Use the variables; never hard-code colors in components.

- **Fonts** (Google Fonts):
  - Thai text: **Sarabun** (400/500/600). Body 20px, line-height 1.85.
  - English text and all headings: **Anuphan** (500/600).
  - Code: **IBM Plex Mono**, with Sarabun as fallback for Thai inside code.
  - Math: **textbook serif**. Render LaTeX with **KaTeX at build time**, using its default fonts.
  - Latin glyphs must use Anuphan even inside Thai paragraphs. Do this with `@font-face`
    `unicode-range` (Latin ranges → Anuphan, Thai range U+0E00–0E7F → Sarabun). The canvas
    mock only approximated this with `[lang="en"]`.
- **Theme: "Paper"**. Ink `#2a2722`, muted `#6b655c` (never lighter for text; the lighter grey
  `#8a8378` failed contrast at 3.8:1), accent rust `#a44f2b`, cream `#f5f2e9`, page ground
  `#efebe3`.
- **Layout of the page view** (see `reference/lecture-page-th.html`):
  - Text students read always sits on **white cards**. The page ground is warm grey.
  - Header: white bar. Course name, ไทย/EN switch, Focus button.
  - Banner: soft gradient (`--banner-gradient`) with pill tags (week, number of sections, lab),
    English title, Thai subtitle, one-line lead.
  - Left: "ในบทเรียนนี้" (in this lesson) card listing numbered sections, plus the tag legend.
  - Each section is a card. It starts with a **summary strip** holding a one-sentence takeaway
    and the section ID, then the heading, the Thai subtitle, and the body.
  - **Type tags** label content kinds, each with color plus icon, never color alone:
    แนวคิด concept (blue), ตัวอย่าง example (amber), โค้ด code (dark), ระวัง watch out (rust),
    แบบฝึกหัด exercise (green, and the whole card is tinted green).
  - Prev/next week cards at the bottom.
- Readability rules: no text below 4.5:1 contrast. Thai never smaller than 16px. Touch targets
  ≥ 44px. Keyboard focus visible.

`reference/blocks-*.html` show the **structure** of each block. They predate the final page
style, so restyle them to the card/tag look of `lecture-page-th.html`.

## 5. Bilingual rules (Decided)

- Each page has a **ไทย / EN switch**. Thai is the default, and the choice is remembered in
  localStorage, wrapped in try/catch.
- `lang: en` in `course.yml` (added 2026-10, for the international `nlp` course) makes English the
  default: pages and the password screen open in English, EN comes first in the switch, and the
  choice is remembered under `course-lang-<slug>` so a ไทย choice in a Thai course doesn't carry over.
  `lead_en` / `lead_th` in `course.yml` give the course home its lead line (code, time, room).
- **Thai mode:** Thai explanations, English technical terms, English headings with a Thai subtitle.
- **English mode:** English only, with no Thai subtitles. Thai *language data* stays (example
  sentences, tokens), because it is the object of study.
- Authoring: text outside a language block shows in both modes. `::: th` and `::: en` blocks show
  in one mode only. Headings carry their Thai subtitle as an attribute.

## 6. Markdown syntax (Decided; implement exactly)

Use markdown-it + markdown-it-container + markdown-it-attrs + gray-matter, or equivalents.
`courses/nlp-basic/lesson12-tokenization.md` is the canonical syntax example and
`lesson10-pandas.md` the canonical full lesson. Everything it uses is required, including
the forms shown only there:
- `{th="..."}` on table cells and steps items, which adds a Thai subtitle;
- definition lists whose definitions hold `::: th` / `::: en`;
- answer list items with `{th="..." en="..."}` meanings.

### Lessons, not weeks (changed 2026-10, at the teacher's request)
Lessons carry a running number in course order (`lesson: 10`), never a week number, because the
calendar changes every year. The year's calendar lives only in `course.yml` under `schedule:`
(`{ lesson: 10, week: 13, date: 2026-10-30 }`, plus `note:` entries for exams and holidays). The
course home renders that schedule; a lesson page shows "บทที่ 10 จาก 14" and its date. Prev/next
follow lesson numbers. Files are `lesson<NN>-<topic>.md`.

### Handouts (added 2026-12, llm course)
Assignments, the project page and the midterm guide are `handout-<code>-<name>.md` with front matter `handout: a1`
(two characters: a letter, then a letter or digit) and section IDs `a1-s01`. They have no lesson number and stay out of prev/next. The
course home lists them under "Assignments and project" (`label_th/en`, `title`, `due:` or `when_th/en`; `points:` adds a
pill). `release: YYYY-MM-DD` is required; publish hides them until then, exactly like lessons.

### Release dates (added 2026-10, at the teacher's request)
The teacher writes lessons ahead; each goes online a few days before its class (`src/release.mjs`).
- Release date = the lesson's class `date` in `course.yml` `schedule:` minus
  `release_days_before` (a `course.yml` setting, default 3). Front matter `release: YYYY-MM-DD`
  overrides it for one lesson. A lesson with no date counts as released.
- `npm run publish` encrypts only lessons whose release date is today or earlier (Asia/Bangkok)
  and **deletes** the published page of any lesson not released yet. Hiding a link is not enough:
  the one course password unlocks every page that is online, so an unreleased page must not exist
  in `public/`. It prints the skipped lessons with their release dates. `--all` ignores release
  dates (testing only; never commit its output).
- Published course home: an unreleased lesson shows its class date and "เปิดให้อ่าน <date> /
  Opens <date>", with no link. Prev/next on lesson pages skip unreleased lessons.
- Preview (`npm run dev` / `build`): every lesson is built and linked, and unreleased ones carry a
  "ยังไม่เผยแพร่ · เปิด <date>" badge on the course home and in the lesson banner.
- `COURSE_TODAY=YYYY-MM-DD` pretends today is another date, for testing build and publish.
- `COURSE_SOURCES=<dir>` and `COURSE_PREVIEW=<dir>` build from / into other folders (one lesson on its own).
- A lesson only goes online when someone runs publish → commit → push on the teacher's Mac (the
  password is only there), so on release day publish must be run, by hand or by a scheduled job.

### Front matter
```yaml
---
course: nlp-basic
lesson: 12
title: Tokenization and text normalization
title_th: การตัดคำและการปรับรูปข้อความ
lead_th: โปรแกรมแบ่งข้อความดิบออกเป็นหน่วยที่นับได้อย่างไร ...
lead_en: How a program cuts raw text into units it can count ...
lab: { name: Tokenizer, url: https://jakapun-t.github.io/dashboard/Lab-Tokenizer.dc.html }
reading: Jurafsky & Martin, SLP ch. 2
---
```
`env` (`colab` | `vscode`) and `install` come from `course.yml` and can be overridden per week.

### Parts (added 2026-10-18)
Front matter `parts:` groups sections top-down: `- { from: l11-s05, title: Fix the query, title_th: แก้ query }`.
A part runs from its `from` section to the next part. Each card shows "Part N of M · title" above its heading
and the menu shows part headings (`src/render.mjs` `partsOf`). See LESSON-STYLE.md "Big picture first".

### Sections and IDs
```markdown
## Spaces are not enough {#l12-s02 th="เว้นวรรคอย่างเดียวไม่พอ"}
```
- The ID format is `l<LL>-s<NN>` (lesson, section) and is **required**. Fail the build if an ID
  is missing or duplicated. IDs are shown as `L12-S02` and are how the teacher asks for fixes,
  so never renumber existing IDs automatically. Exception (teacher, 2026-10-18): after cards are
  reordered, renumber the lesson's IDs so they run S01, S02 … in card order (and update `parts: from:`);
  out-of-order IDs next to the menu's 1, 2, 3 confused the teacher.
- The summary strip:
  ```markdown
  ::: summary
  th: ภาษาไทยไม่เว้นวรรคระหว่างคำ จึงตัดด้วย `split()` ไม่ได้
  en: Thai has no spaces between words, so `split()` fails.
  :::
  ```

### Content kinds (tags)
`::: concept`, `::: example`, `::: warning`, `::: exercise {time="5 นาที" mode="pairs"}` (modes: solo, pairs, group,
class, home = homework, added 2026-11). Each can
contain `::: th` / `::: en`. An exercise may contain `::: answer`, which is hidden behind the
ดูเฉลย / Show answer button and also hidden in focus mode until revealed.

### Tokens visual (the chip rows used in examples)
```markdown
::: tokens {label="newmm" result="ok"}
ฉัน | กิน | ข้าว | ที่ | บ้าน
:::
```
`result="ok"` adds a green ✓ note and `result="bad"` a rust ✗ note. Notes come from `note_th` /
`note_en` attributes.

### Code cell (depends on `env`)
````markdown
```python {file="week05_counts.py"}
import pandas as pd
pd.Series(words).value_counts().head(3)
```
```output
ที่     2
...
```
````
- `env: colab` renders `[n]`, a Copy button, and **Download .ipynb** (see section 8 for why this
  isn't Open in Colab). `install` becomes `!pip install -q ...` at the top.
- `env: vscode` renders the filename, Copy, and Download .py. `install` becomes a terminal line
  `$ pip install ...`. If the last line is a bare expression, wrap it in `print()` in the shown code.
- Highlight at build time with Shiki or Prism. Ship no highlighter to the browser.

### Other blocks
~~~~markdown
```dataframe {name="df_tokens" src="data/token_counts.csv" show=5}
```
```prompt {title="ตัดคำด้วย LLM"}
system: คุณเป็นผู้เชี่ยวชาญด้านการตัดคำภาษาไทย
user: |
  ตัดคำประโยคต่อไปนี้ แล้วตอบเป็น JSON list เท่านั้น
  ประโยค: {sentence}
output: ["ฉัน", "กิน", "ข้าว", "ที่", "บ้าน"]
```
```figure {src="images/w05-pipeline.png" source="https://web.stanford.edu/~jurafsky/slp3/"}
ขั้นตอนของ text preprocessing ตั้งแต่ข้อความดิบจนถึง tokens
```
```plot {src="images/w05-freq.png"}
<matplotlib code, shown behind a ดูโค้ด / Show code toggle>
```
```error {name="KeyError"}
<traceback>
---
meaning: ไม่มีคอลัมน์ชื่อ `year` ใน DataFrame
cause: ชื่อคอลัมน์สะกดต่าง หรือมีช่องว่างติดมา
fix: |
  print(df.columns)
  df.columns = df.columns.str.strip()
```
```formula
\bar{x} = \frac{1}{n}\sum_{i=1}^{n} x_i
---
name: ค่าเฉลี่ยของตัวอย่าง (sample mean)
\bar{x}: ค่าเฉลี่ย
n: จำนวนข้อมูลทั้งหมด
code: df["sentence_length"].mean()
```
```read-result
context: เปรียบเทียบความยาวประโยคเฉลี่ยของนวนิยายสองยุค ด้วย `scipy.stats.ttest_ind`
result: p = 0.03
means:
  - ถ้าไม่ต่างกันจริง โอกาสเห็นความต่างขนาดนี้หรือมากกว่ามีประมาณ 3%
not:
  - มีโอกาส 97% ที่สมมติฐานของเราถูก
```
~~~~
Inline math is `$...$`. Display math is `$$...$$` (added 2026-10, stats-dh lesson 10): KaTeX renders it at
build time (`src/math.mjs`), its fonts ship in `_fonts/katex/`, and a page gets KaTeX's CSS only when it has math.
Inline `$` follows pandoc's rule so prices stay text: no space after the opening `$` or before the closing one, and
no digit right after the closing `$` (`$\sigma(z) = $` does not render; write `$\sigma(z)$ = 0.5`). A formula frame in
focus mode is a `::: focus {page=false}` with one `$\displaystyle ...$` line. The ```formula block is still not built.

- **dataframe:** `{wrap=true}` shows long text in full, wrapped in its cell (default: pandas' 50-character cut with `...`). A pandas-like table with dtypes under the headers, an index column, `N rows × M
  columns`, and *Download CSV* (the full file) plus *Copy code* (`pd.read_csv(...)`). Infer dtypes
  as int64, float64, or object.
- **figure:** if `src` is missing, render the dashed placeholder showing the expected filename.
  Number figures automatically per week (รูปที่ 5.1, 5.2 ...).
- **prompt {attach}:** a ```prompt placed right after a code cell (and its ```output) becomes a
  **Prompt** button in that cell's header, opening the prompt above the code. Use it for "the
  plain-words prompt that writes this code". The PDF always shows it.
  `{attach open}` starts with the prompt opened (used in the groupby sections).
- **prompt reply / tip (added 2026-12, talks L01-S10):** a th/en prompt with `reply: |` (the real answer; lines starting with `|` make a table) and/or `tip: |` (a deeper follow-up prompt) renders as a chat: our prompt as a bubble, the answer behind a "tap to see the real answer" button, the tip under it. Replies must be real model output, pasted in.
- **prompt library (added 2026-12, talks L01-S10):** a ```prompt whose YAML has `items:` (plus `avatar:` PNG) renders picture tiles; tapping one opens it across the row as a chat. Each item: `title`, `sub`, `icon` (small PNG beside the lesson), `open: true`, `tip` (a deeper follow-up), and either `th`/`en`/`reply` or `ways:` (two or more `{for, th, en, reply}` shown side by side: the same job asked for different purposes). On the projector the opened job replaces the tiles and its chat scrolls.
- **prompt title_th:** `{title="✅ With CoT" title_th="✅ มี CoT"}` gives the title in both languages;
  `title` alone shows in both. Two prompts in `::: columns {split=even}` (a bad and a good one) line up at the top.
- **Plot cells (added 2026-10, lesson 11):** `{plot="images/l11-x.png"}` on a python cell makes
  `npm run outputs` save the figure it draws and write ```output {plot=...}; the page shows the chart
  under the code, and focus mode shows code beside chart (`{focus=false}` on the cell drops that frame, for code too long to sit beside it). `cols="Seat Type, Rating"` adds a snippet of
  just those columns (first `rows=5`, or the row positions in `pick="0,5,26"`) from `data="…csv"` or
  the front matter's `chart_data:` / `chart_data_name:`, so students see the data behind the chart.
- **Folded code (added 2026-10, nlp lesson 11; course-wide since):** `{collapsed}` on a code cell hides its code and
  output behind a ดูโค้ด / Show code button; Prompt, Copy and Download stay in the header. `code: collapsed` in
  `course.yml` (all three courses have it) or in front matter folds every cell; a lesson's `code: open` unfolds
  its cells, and `{open}` keeps one cell unfolded. A plot cell folds only its code, so the chart stays on the page.
  The slide PDF and focus mode are unaffected.
- **cards {cols=3}:** 3 cards per row (galleries); a card's `img:` shows a small chart.
  A card with `img:` plus `cols:` and `rows:` (added 2026-11, nlp-basic L11-S06) shows a few real rows of the
  columns the chart uses beside the chart (stacked on phones); on the projector such cards get one wide column each
  (2 or 3 per frame, a lone card centred), so split a set of 3+ into frames of 2.
  Each ```cards block is one focus frame; a set too tall for 1280×720 is split into two blocks, and
  `{start=5}` makes the second block number its cards from 5.
- **stepper / sorter (added 2026-10, stats-dh lesson 10; `src/interactives.mjs`, `templates/interactives.{js,css}`):**
  ```` ```stepper {control="slider"|"buttons"} ```` is one bar chart per step (YAML `steps:` with `label`, `bars:
  {name: value}`, `highlight`, `note_th/en`), moved by a slider or ← → buttons; every step is rendered at build time.
  Negative bars grow left of a centre line, and a bar of exactly 0 shows a crossed-out name (Lasso dropping a feature).
  A step may instead show a picture (`src: images/x.svg`, one SVG per step; parts with `class="grow-new"` fade in),
  `{play=true}` adds a ▶ Play button that walks through the steps, `{fx-height=310}` caps the picture's height on the
  projector, and `label_th` / `label_en` give a step title in both languages (added 2026-11, nlp-basic L13-S24: inside an
  LLM one step, then one token, at a time; frames from `scripts/diagrams/l13_figures.py`).
  ```` ```sorter ```` lists columns with Keep / Drop buttons and a Check button (YAML `target`, `items:` with `name`,
  `def_th/en`, `answer: keep|drop|either`, `why_th/en`). Both get their own focus frame. Numbers in them must be real
  (computed in `course/.venv`, then pasted in).
- **pipeline (added 2026-10-18, nlp lesson 12, same files):** ```` ```pipeline ```` is a clickable flow diagram: YAML
  `rows:` (bands with `title_th/en`, `note_th/en`) and `nodes:` in reading order (`id`, `row`, `icon`, `name_th/en`,
  `to: [ids]`, `what_th/en`, `example`). Clicking a box or Back / Next opens its panel and outlines the boxes it gets
  from (solid) and sends to (dashed). Icons: doc, scissors, vector, database, question, search, chunks, prompt, llm,
  answer. On the projector the map runs one line per row (row notes hidden) with the panel below; keep `example`
  to about 7 lines so the frame fits.
- **plot:** show the image first and hide the code. Remind authors in the docs that matplotlib
  needs a Thai font, or Thai labels render as boxes. Colab has no Thai font installed.

## 7. Focus mode (Decided)

The same page, toggled with the **Focus** button or the **F** key. See `reference/focus-*.html`.

- One idea per frame, full screen, 16:9-friendly, large type: heading ~60px, Thai example text
  ~90px. **Paragraphs never show.** The teacher says them.
- **The card's `::: summary` line shows under every frame's heading** (added 2026-10-18 at the teacher's
  request): the one-sentence takeaway, in the current language, so the slide PDF keeps the point of each
  frame. It is the only text from the card that shows (figure captions stay on the page); morphing-step frames use
  the smaller heading to make room.
- `{focus=false}` on `::: columns`, `::: exercise`, `::: steps` or an interactive fence (index-explorer, bpe-explorer, stepper,
  sorter) drops the frames they would make (as on transforms and plot cells); put a compact `::: focus {page=false}` copy beside them for the projector.
- Exercise frames show the question and, one step later, the answers, without the page's "Exercise · 3 min ·
  On your own" label (teacher's request, 2026-10-18). A table-question exercise with 4+ answers lays them out 2×2.
- **`focus_answers: true`** (course.yml; added 2026-12, only `llm` has it; the teacher wants `stats-dh` left as it is): step 1 of an
  exercise frame is the page's whole question, shrunk to fit; the next steps show the written answer beside the short
  `::: focus {page=false}` reminder (long answers split into 2-3 steps). The slide PDF prints the whole question, no answer.
  The question on the page must hold all its data: never put a table or number only in the projector copy.
- `{excerpt}` on a code cell (added 2026-12) marks a few key lines shown on the projector in place of long code, so it has no
  Copy or Download button. The page keeps the full cell.
- Frame chrome: top bar `W05-S02 · <English heading>` and `ขั้นที่ 2 / 3` (step 2 of 3). Bottom:
  step dots and the key hints `→ ขั้นถัดไป · ← ย้อนกลับ · F ออก` (next, back, exit).
- What makes a frame:
  - By default, a section's frame is its heading plus its first example, tokens, figure, plot,
    dataframe, or code block.
  - `::: focus ... :::` overrides that with exactly what to show. It also shows in page view; `::: focus {page=false}`
    makes it a projector-only frame (for example the table plus the code students predict).
  - `::: steps` gives one frame per list item. Past steps stay visible but faded, and future
    steps stay hidden. The changing thing stays in the same screen position, so students see it
    change (string → dashed box → token chips).
  - Code step-through: `{steps="3,4,6"}` on a code block highlights one line per press and dims
    the rest. Each step's output comes from
    ```markdown
    ::: step-outputs
    4: ['ฉันกินข้าวที่บ้าน']
    6: ['ฉัน', 'กิน', 'ข้าว', 'ที่', 'บ้าน']
    :::
    ```
  - `::: transform {before="data/x.csv" after="data/y.csv" code="df.groupby(...)" group="decade"}`
    shows a before → after table. Rows in the same group share a tint and also carry a text
    label, and the columns being used are highlighted. Authors supply both CSVs; nothing is
    computed in the browser. If its frame is too tall, `{focus=false}` drops that frame and a
    `::: focus {page=false}` right after it holds the same transform without the caption (compact rows).
- **`focus: full`** (course.yml or front matter; added 2026-12 for talks, teacher: "as close as possible to the material"):
  frames keep the page's text. Every page figure/prompt/table outside a `::: focus` also gets a frame; the last plain
  line before a frame is its lead, the points and boxes after it go under it (beside it, in two columns, when the frame
  is a picture: picture left). Notes longer than ~520 characters get their own frame; "อ่านเพิ่มเติม" lists stay on the
  page. focus.js shrinks a frame's `.fx-fit` box until it fits the screen. Other courses are unchanged.
- Arrow keys and PageUp/PageDown move between frames (clickers send these). Esc and F exit back
  to the same section in page view. Respect `prefers-reduced-motion`.

## 8. Encryption and what must never leak (Decided)

- Use StatiCrypt v3 (`npx staticrypt`; check `--help` for the exact flags) with `--short` and
  `--remember 30`, and a **custom template** styled like the lecture page: white card on the
  page ground, course title, Sarabun, one password field, Thai instructions.
- The password comes from `.env` (`COURSE_PASSWORD_NLP_BASIC`). Never print it, log it, or write
  it into any file outside `.env`.
- **Everything content-bearing must sit inside the encrypted HTML.** Anything placed in `public/`
  as a separate file is public. So:
  - Inline CSV data and generate the CSV download from a Blob after decryption.
  - Inline images as data URIs, after compressing them (target < 300 KB each).
  - Inline notebooks and `.py` files the same way, for Download .ipynb / .py.
  - Shared CSS, JS, and fonts may be separate public files, since they are design, not content.
- "Open in Colab" needs a public GitHub notebook URL, which would leak the notebook. **Default:**
  Download .ipynb (students upload it to Colab). A course may set `colab_public_notebooks: true`
  in `course.yml` to enable Open in Colab for notebooks the teacher is happy to make public.
- Interactive JS (language switch, focus mode, answer reveal, downloads) must work after
  StatiCrypt decrypts the page. Test that in the encrypted build, not just the preview.
- The course home `index.html` is encrypted too (week list with titles and status). The public
  site gets one link card: "Courses → Basic Programming for NLP".

## 9. The guard (must exist before the first publish)

A pre-commit hook (simple-git-hooks or a committed `scripts/` hook installed by `npm install`)
blocks the commit if:
1. any staged path is under `course/courses/` or is `course/.env`;
2. any staged `public/courses/**/*.html` is not a StatiCrypt file (check for its encrypted
   payload marker, and check that known content strings such as section titles from the source
   are absent);
   strings from `courses/talks/files/` are skipped: those handouts are already public (2026-12);
3. any staged file under `public/courses/` is a `.csv`, `.ipynb`, `.py`, `.md`, or an image.

Also add `course/courses/`, `course/.env`, and `course/.preview/` to the root `.gitignore`.
Git history is permanent, so one plain-text commit leaks forever.

## 10. Dropped from earlier ideas

- The in-browser ✎ edit mode is dropped, because encrypted static pages cannot save back.
  Editing happens in Markdown with Claude Code.
- Vercel and server-side auth were considered and rejected in favor of simplicity.

## 11. Milestones

1. **Week 5 end to end.** Build `courses/nlp-basic/week05.md` (provided). It covers banner,
   cards, summary strips, tags, TH/EN, code, the tokens visual, the exercise with answer, key
   terms, and prev/next. Encrypt it, add the guard, and publish. Compare with
   `reference/lecture-page-th.html` and `-en.html`.
2. **Focus mode** for week 5, matching `reference/focus-*.html`.
3. **Blocks:** dataframe, prompt, figure, plot, error, formula, read-result. Add a demo section
   using each to a scratch `week00-blocks.md`.
4. **Course home** page and the link card on the public site.
5. **Docs:** a `course/AUTHORING.md` cheat sheet in Thai covering the syntax above with
   copy-paste examples.

### Acceptance checks for each milestone
- It renders correctly at 1280px and 390px wide. The page body never scrolls horizontally, and
  wide code and tables scroll inside their own box.
- Both languages work, and the language choice survives a reload.
- Viewing the source of the published file shows no readable lecture text.
- `npm run check` passes, and an intentional plain commit is blocked.
- The Lighthouse accessibility score is at least 95 on the preview build.

## 12. Checking a change in the preview (teacher's request, 2026-11-12)

The teacher reads and selects cards in their own browser tab of the localhost preview while changes are being made.
- **Do every check in a new tab of your own**, never in the tab the teacher is reading: open a background tab, load the
  page there, and run all reloads, the 1280×720 resize, the ไทย / EN switch, focus mode, overlap audits and
  screenshots in that tab. Reset its viewport when done.
- Touch the teacher's tab only when they ask to be shown something there, and say that you are doing it.
- The overlap audit must really switch language (click the header ไทย / EN buttons and confirm
  `document.documentElement.lang`), and compare each text with its box and with nearby icons, in both languages.
