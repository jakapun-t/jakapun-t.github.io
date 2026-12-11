"""Infographics for the talk "อักษรฯ รุ่นไหนก็ใช้ AI ได้" (courses/talks/lesson01-arts-ai.md), part C:
t01-map, t01-pattern, t01-layout, t01-example, t01-goal, t01-share.

    python3 scripts/diagrams/talk_arts_ai_c.py courses/talks/images

One family with parts A and B (helpers in talk_svg.py): the waving robot is ChatGPT, the person with a phone is เรา,
chat mock-ups carry the examples, labels are 2-5 words, and one coloured strip at the bottom gives the result.
Every text is Thai and shows in both ไทย and EN modes. Art comes from assets/ (see assets/LICENSES.md).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from talk_svg import ACCENT, BORDER, CARD, INK, INK2, MUTED, TONE, W, Fig, tw  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else "courses/talks/images"


def pin(s, cx, cy, k):
    """A map pin with a step number; (cx, cy) is the centre of its round head, the tip is 36 below."""
    s.raw(f'<path d="M{cx:g} {cy + 36:g} C{cx - 7:g} {cy + 20:g} {cx - 23:g} {cy + 12:g} {cx - 23:g} {cy - 2:g} '
          f'A23 23 0 1 1 {cx + 23:g} {cy - 2:g} C{cx + 23:g} {cy + 12:g} {cx + 7:g} {cy + 20:g} {cx:g} {cy + 36:g} Z" '
          f'style="fill:{ACCENT}"/>')
    s.circle(cx, cy - 2, 15, CARD)
    s.t(cx, cy + 6, str(k), 22, "bold", "middle", ACCENT, extra="font-weight:700")


def wish(s, text, x=250, fs=26):
    """The top of a ✗/✓ picture: เรา with a phone, saying what we want."""
    s.pic("ag-student-ask", x, 2, 84, 100)
    w = tw(text, fs, "bold") + 56
    s.bubble(x + 104, 18, w, 62, "l", 34, shadow=True)
    s.t(x + 104 + w / 2, 18 + 31 + fs * 0.35, text, fs, "bold", "middle", INK)


# ================================================================ t01-map
s = Fig(OUT, "t01-map", "เส้นทางของวันนี้: ChatGPT ฟรีบนมือถือ 5 เรื่องที่ลองทำวันนี้ เรียงจากซ้ายไปขวา "
        "1 สั่งให้ชัด บอกครบ 4 เรื่อง, 2 ให้ตัวอย่าง ให้ดูหนึ่งอัน, 3 ให้ดูรูป ถ่ายภาพแล้วถาม, "
        "4 ให้ช่วยวางแผน จัดทริปเกียวโต, 5 อ่านเอกสารด้วยกัน ถามจากไฟล์ PDF ทุกเรื่อง ตรวจก่อนใช้ และไม่ส่งข้อมูลส่วนตัว")
s.pic("ag-robot-mini", 22, 4, 118, 126)
HEADLINE = "ChatGPT ฟรีบนมือถือ · 5 เรื่องที่ลองทำวันนี้"
bw = tw(HEADLINE, 30, "bold") + 64
s.bubble(160, 28, bw, 72, "l", 40, shadow=True)
s.t(160 + bw / 2, 28 + 36 + 11, HEADLINE, 30, "bold", "middle", INK)
TILES = [("สั่งให้ชัด", "บอกครบ 4 เรื่อง", "chat", "blue"),
         ("ให้ตัวอย่าง", "ให้ดูหนึ่งอัน", "puzzle", "amber"),
         ("ให้ดูรูป", "ถ่ายภาพแล้วถาม", "app-photos", "blue"),
         ("ให้ช่วยวางแผน", "จัดทริปเกียวโต", "calendar", "amber"),
         ("อ่านเอกสารด้วยกัน", "ถามจากไฟล์ PDF", "document", "blue")]
TW, GAP, TY, TH = 214, 15.5, 162, 244
s.line(40, TY, W - 40, TY, ACCENT, 3, "2 10")
for k, (title, sub, icon, tone) in enumerate(TILES):
    x = 24 + k * (TW + GAP)
    cx = x + TW / 2
    s.card(x, TY, TW, TH, 22, shadow=True)
    s.rect(x + 12, TY + 12, TW - 24, 128, TONE[tone]["bg"], 14)
    s.ic(icon, cx, TY + 80, 104)
    if icon == "document":  # reading it together: a magnifier on the page
        s.ic("magnifier", cx + 38, TY + 104, 62)
    s.badge(cx, TY, k + 1, 23)
    s.t(cx, TY + 180, title, 24 if k == 4 else 26, "bold", "middle", INK, TW - 16)
    s.t(cx, TY + 218, sub, 22, "text", "middle", INK2, TW - 16)
BY = TY + TH + 16
s.strip(24, BY, W - 48, "ทุกเรื่อง: ตรวจก่อนใช้ และไม่ส่งข้อมูลส่วนตัว", icon="shield")
s.save(BY + 62 + 12)


# ================================================================ t01-pattern
s = Fig(OUT, "t01-pattern", "ลองอธิบายด้วยคำ เทียบกับให้ดูตัวอย่างการ์ดนัดหนึ่งใบ เราอยากได้การ์ดนัด ส่งเข้า LINE ได้เลย "
        "ซ้าย: สั่งด้วยคำว่า ช่วยจัดนัดให้สวย อ่านง่าย ใส่อีโมจิด้วย ChatGPT ตอบยาว เต็มไปด้วยอีโมจิ "
        "นัดหมายของคุณ กิจกรรม วันที่ และอีกหกบรรทัด ยาวไป อีโมจิคนละแบบ ต้องอธิบายใหม่หลายรอบ "
        "ขวา: สั่งว่า จัดตามตัวอย่างนี้ พร้อมตัวอย่างของเราหนึ่งใบสี่บรรทัด หมอฟัน พฤ 17 ธ.ค. 14.00 น. คลินิกสยาม ไปถึงก่อน 10 นาที "
        "ChatGPT ตอบการ์ดเลี้ยงรุ่นรูปแบบเดียวกันเป๊ะ ได้แบบเดียวกันตั้งแต่รอบแรก "
        "อธิบายยาวแค่ไหน ก็ไม่ชัดเท่าตัวอย่างหนึ่งใบ")
WISH = "อยากได้การ์ดนัด ส่งเข้า LINE ได้เลย"
s.pic("ag-student-ask", 232, 2, 80, 84)
w_ = tw(WISH, 26, "bold") + 56
s.bubble(336, 12, w_, 58, "l", 30, shadow=True)
s.t(336 + w_ / 2, 12 + 29 + 26 * 0.35, WISH, 26, "bold", "middle", INK)
LX, RX, PW, PY, PH = 20, 600, 560, 90, 414
s.panel(LX, PY, PW, PH, "bad")
s.panel(RX, PY, PW, PH, "good")
s.head(LX + 24, PY + 46, False, "อธิบายด้วยคำ")
s.head(RX + 24, PY + 46, True, "ให้ดูตัวอย่างหนึ่งใบ")
# left: words -> a long, gushing reply that is not what we wanted
b = s.said(0, PY + 62, 0, ["ช่วยจัดนัดให้สวย อ่านง่าย ใส่อีโมจิด้วย"], 24, "you", right=LX + PW - 24)
s.arrow(LX + 250, b + 4, LX + 250, b + 22)
ry, rw, lh = b + 26, 410, 33
ROWS = ["✨ นัดหมายของคุณ ✨", "📌 กิจกรรม: งานเลี้ยงรุ่นสุดพิเศษ 🎉🎉", "🗓 วันที่: วันเสาร์ที่ 19 ธันวาคม 2569", "… (อีก 6 บรรทัด)"]
rh = 4 * lh + 22
s.bubble(LX + 24, ry, rw, rh, None, shadow=True)
for k, row in enumerate(ROWS):
    last = k == len(ROWS) - 1
    s.t(LX + 44, ry + 38 + k * lh - 4, row, 23 if k == 0 else 22, "bold" if k == 0 else "text", "start",
        MUTED if last else INK, rw - 36)
s.pic("ag-robot-think", LX + 442, ry + 6, 100, rh - 12)
cy = ry + rh + 28
e = s.chip(LX + 24, cy, "ยาวไป", "white", 22, 38)
s.chip(e + 12, cy, "อีโมจิคนละแบบ", "white", 22, 38)
s.verdict(LX + 24, PY + PH - 50, PW - 48, False, "ต้องอธิบายใหม่หลายรอบ", h=44, fs=24)
# right: one starred example card -> a new card in exactly the same shape
EXL = ["🦷 หมอฟัน", "📅 พฤ 17 ธ.ค. · ⏰ 14.00 น.", "📍 คลินิกสยาม", "✅ ไปถึงก่อน 10 นาที"]
OUTL = ["🍽 เลี้ยงรุ่น", "📅 ส 19 ธ.ค. · ⏰ 12.00 น.", "📍 ร้านสามย่าน", "✅ ตอบภายใน พฤ 17 ธ.ค."]
CW = max(tw(r, 22, "text") for r in EXL + OUTL) + 70
CL, CH = 27, 4 * 27 + 18


def card(x, y, rows, tail=None):
    s.bubble(x, y, CW, CH, tail, 26, shadow=True)
    for k, r in enumerate(rows):
        s.t(x + 20, y + 33 + k * CL - 3, r, 22, "bold" if k == 0 else "text", "start", INK, CW - 30)


ob = "จัดตามตัวอย่างนี้"
obw = tw(ob, 24) + 36
s.rect(RX + PW - 24 - obw, PY + 14, obw, 48, TONE["blue"]["bg"], 18, TONE["blue"]["dot"], 1.3)
s.t(RX + PW - 24 - obw + 18, PY + 14 + 33, ob, 24, "text", "start", INK)
ex, ey = RX + 24, PY + 82
s.rect(ex - 5, ey - 5, CW + 10, CH + 10, TONE["blue"]["bg"], 22, TONE["blue"]["dot"], 1.4)
card(ex, ey, EXL)
tg = "ตัวอย่างของเรา"
tgw = tw(tg, 21, "semi") + 52
s.rect(ex + 14, ey - 24, tgw, 30, CARD, 15, TONE["blue"]["dot"], 1.6)
s.ic("stars", ex + 14 + 20, ey - 9, 28)
s.t(ex + 14 + 38, ey - 9 + 7, tg, 21, "semi", "start", TONE["blue"]["fg"])
s.arrow(ex + CW / 2, ey + CH + 4, ex + CW / 2, ey + CH + 19)
oy = ey + CH + 21
card(ex, oy, OUTL, "l")
rx0 = ex + CW + 14
s.pic("ag-robot-mini", rx0, oy + 4, RX + PW - 14 - rx0, CH - 8)
s.verdict(RX + 24, PY + PH - 50, PW - 48, True, "ได้แบบเดียวกันตั้งแต่รอบแรก", h=44, fs=24)
s.strip(20, PY + PH + 8, W - 40, "อธิบายยาวแค่ไหน ก็ไม่ชัดเท่าตัวอย่างหนึ่งใบ", h=44, fs=26)
s.save(PY + PH + 8 + 44 + 2)


# ================================================================ t01-layout
s = Fig(OUT, "t01-layout", "พิมพ์ติดกันยาว ๆ เทียบกับขึ้นบรรทัดใหม่ทีละเรื่อง ซ้าย: ข้อความร่างประกาศงานเลี้ยงรุ่นพิมพ์ติดกันเป็นก้อนเดียว "
        "ทุกเรื่องปนกัน ตกหล่นง่าย อ่านยากทั้งเราและ AI ขวา: งาน ร่างประกาศงานเลี้ยงรุ่น รายการ วันเสาร์ 12.00 น. "
        "ร้านแถวสามย่าน ตอบภายในวันพฤหัสบดี และขอคำตอบเป็นข้อ ๆ ไม่เกิน 5 บรรทัด เห็นครบทุกเรื่องในพริบตา")
LX, LW, RX, RW, PY, PH = 20, 520, 560, 600, 10, 452
s.panel(LX, PY, LW, PH, "bad")
s.panel(RX, PY, RW, PH, "good")
s.head(LX + 24, 60, False, "พิมพ์ติดกันยาว ๆ")
s.head(RX + 24, 60, True, "ขึ้นบรรทัดใหม่ทีละเรื่อง")
# keycaps: on a computer or in a browser, Shift + Enter starts a new line (Enter alone sends) (teacher, 2026-12-11)
def keycap(x, y, label, fs=19):
    w = tw(label, fs, "bold") + 26
    s.rect(x, y + 4, w, 36, "#d9d2c4", 9)
    s.rect(x, y, w, 36, CARD, 9, INK2, 1.6)
    s.t(x + w / 2, y + 25, label, fs, "bold", "middle", INK)
    return x + w
KX = RX + 24 + 28 + 12 + tw("ขึ้นบรรทัดใหม่ทีละเรื่อง", 28, "bold") + 22
x = keycap(KX, 30, "Shift")
s.t(x + 13, 55, "+", 22, "bold", "middle", INK)
x = keycap(x + 26, 30, "Enter")
print("layout keycaps end", x, "panel end", RX + RW - 14)
# left: one block of text, no spaces and no line breaks: two crammed lines across the panel (teacher, 2026-12-11: "more extreme")
RUN = ["ช่วยร่างประกาศงานเลี้ยงรุ่นวันเสาร์เที่ยงร้านแถวสามย่าน", "ตอบภายในวันพฤหัสขอเป็นข้อๆไม่เกินห้าบรรทัด"]  # split between words
CWL, fsr = LW - 48, 22
while max(tw(r, fsr) for r in RUN) > CWL - 44: fsr -= 0.5
print("layout run-on font", fsr)
s.card(LX + 24, 84, CWL, 2 * fsr * 1.5 + 34, 20, shadow=True)
s.lines(LX + 44, 84 + 17 + fsr, RUN, fsr, "text", "start", INK, fsr * 1.5, CWL - 40)
e = s.chip(LX + 24, 196, "ทุกเรื่องปนกัน", "white", 23, 44)
s.chip(LX + 24, 252, "ตกหล่นง่าย", "white", 23, 44)
s.chip(LX + 24, 308, "ไม่เว้นวรรค ไม่ขึ้นบรรทัด", "white", 23, 44)
s.pic("ag-robot-think", LX + LW - 150, 200, 120, 184)
for dx, dy, r in ((-196, 232, 15), (-160, 204, 19), (-122, 226, 15)):
    s.circle(LX + LW + dx, dy, r, CARD, ACCENT, 1.8)
    s.t(LX + LW + dx, dy + r * 0.45, "?", r * 1.3, "bold", "middle", ACCENT)
s.verdict(LX + 24, PY + PH - 70, LW - 48, False, "อ่านยาก ทั้งเราและ AI")
# right: one subject per line, the three parts in three colours
BX, BW = RX + 24, 330
s.card(BX, 84, BW, 284, 20, shadow=True)
BANDS = [("blue", 94, ["คำสั่ง: ร่างประกาศงานเลี้ยงรุ่น"], "หัวข้อ"),
         ("amber", 146, ["- วันเสาร์ เวลา 12.00 น.", "- ร้านแถวสามย่าน", "- ตอบภายในวันพฤหัสบดี"], "รายการ"),
         ("good", 270, ["ขอคำตอบ: เป็นข้อ ๆ", "ไม่เกิน 5 บรรทัด"], "หน้าตาคำตอบ")]
for k, (tone, y, rows, lab) in enumerate(BANDS):
    h = len(rows) * 36 + 10
    s.rect(BX + 10, y, BW - 20, h, TONE[tone]["bg"], 12)
    kind = "bold" if k != 1 else "text"
    fsb = 22.5
    while max(tw(r, fsb, kind) for r in rows) > BW - 44: fsb -= 0.5  # keep every line inside its band
    s.lines(BX + 22, y + 31, rows, fsb, kind, "start", INK, 36, BW - 40)
    cy = y + h / 2
    s.line(BX + BW - 8, cy, BX + BW + 20, cy, TONE[tone]["dot"], 3)
    s.badge(BX + BW + 40, cy, k + 1, 19, TONE[tone]["dot"])
    s.t(BX + BW + 68, cy + 9, lab, 24, "bold", "start", TONE[tone]["fg"], RW - BW - 24 - 68 - 12)
s.pic("ag-robot-mini", RX + RW - 150, 326, 134, 124)
s.verdict(RX + 24, PY + PH - 70, 400, True, "เห็นครบในพริบตา")
s.save(PY + PH + 12)


# ================================================================ t01-example
s = Fig(OUT, "t01-example", "บอกด้วยคำ เทียบกับให้ดูตัวอย่างหนึ่งอัน คำถามคืออยากได้คำทักทายตอนเช้า ไว้ส่งกลุ่ม LINE ทุกวัน "
        "ซ้าย: อธิบายด้วยคำว่า ขอคำทักทายสั้น ๆ สดใส ไม่ทางการ ได้ข้อความที่ยาวไปและไม่ใช่สำนวนเรา ต้องสั่งแก้อีกหลายรอบ "
        "ขวา: ให้ตัวอย่างของเรา สวัสดีวันจันทร์ ขอให้สดใสเหมือนสีเหลือง ได้วันอังคาร สีชมพู วันพุธ สีเขียว แบบเดียวกันตั้งแต่รอบแรก")
wish(s, "อยากได้คำทักทายตอนเช้า ไว้ส่งกลุ่ม LINE ทุกวัน", 232)
LX, RX, PW, PY, PH = 20, 600, 560, 110, 400
s.panel(LX, PY, PW, PH, "bad")
s.panel(RX, PY, PW, PH, "good")
s.head(LX + 24, PY + 50, False, "อธิบายด้วยคำ")
s.head(RX + 24, PY + 50, True, "ให้ดูตัวอย่างหนึ่งอัน")
# left: words -> a long reply that is not ours
b = s.said(0, PY + 72, 0, ["ขอคำทักทายสั้น ๆ สดใส ไม่ทางการ"], 24, "you", right=LX + PW - 24)
s.arrow(LX + 250, b + 4, LX + 250, b + 26)
r = s.said(LX + 24, b + 30, 400, ["อรุณสวัสดิ์ครับทุกท่าน ขอให้วันนี้", "เป็นวันที่ดีและเต็มไปด้วยความสุข…"], 23, "bot")
s.pic("ag-robot-think", LX + 440, b + 10, 106, 150)
e = s.chip(LX + 24, r + 36, "ยาวไป", "white", 23, 44)
s.chip(e + 12, r + 36, "ไม่ใช่สำนวนเรา", "white", 23, 44)
s.verdict(LX + 24, PY + PH - 70, PW - 48 - 76, False, "ต้องสั่งแก้อีกหลายรอบ")
s.ic("loop", LX + PW - 58, PY + PH - 42, 62)
# right: one example of ours -> the same shape for every day
EX = "สวัสดีวันจันทร์ ขอให้สดใสเหมือนสีเหลือง"
ew = tw(EX, 23, "bold") + 74
ex, ey = RX + PW - 24 - ew, PY + 72
s.rect(ex, ey, ew, 92, TONE["blue"]["bg"], 18, TONE["blue"]["dot"], 1.3)
s.ic("stars", ex + 30, ey + 24, 36)
s.t(ex + 54, ey + 32, "ตัวอย่างของเรา", 21, "semi", "start", TONE["blue"]["fg"])
s.t(ex + 20, ey + 72, EX, 23, "bold", "start", INK)
s.swatch(ex + ew - 30, ey + 64, "เหลือง", 12)
s.arrow(RX + 250, ey + 96, RX + 250, ey + 118)
oy = ey + 122
OUTS = [("สวัสดีวันอังคาร ขอให้ใจดีเหมือนสีชมพู", "ชมพู"), ("สวัสดีวันพุธ ขอให้สดชื่นเหมือนสีเขียว", "เขียว")]
ow = max(tw(t_, 23) for t_, _ in OUTS) + 74
for k, (txt, sw) in enumerate(OUTS):
    y = oy + k * 62
    s.rect(RX + 24, y, ow, 52, TONE["amber"]["bg"], 18, BORDER, 1.3)
    s.t(RX + 44, y + 34, txt, 23, "text", "start", INK)
    s.swatch(RX + 24 + ow - 30, y + 26, sw, 12)
s.pic("ag-robot-mini", RX + PW - 112, oy - 4, 104, 118)
s.verdict(RX + 24, PY + PH - 70, PW - 48, True, "ได้แบบเดียวกันตั้งแต่รอบแรก")
s.save(PY + PH + 12)


# ================================================================ t01-goal
s = Fig(OUT, "t01-goal", "สั่งทีละเรื่อง เทียบกับบอกเป้าหมายและข้อจำกัด เป้าหมายคืออยากเที่ยวเกียวโตหนึ่งวัน เดินน้อย กลับก่อน 18.00 น. "
        "ซ้าย: ถามสามคำถามแยกกัน ได้คำตอบแยกชิ้น เราต้องต่อเอง "
        "ขวา: บอกเป้าหมาย ข้อจำกัด และสิ่งที่ขอ ได้เส้นทาง 3 จุด ตลาดนิชิกิ กิออน วัดคิโยมิซุ พร้อมเหตุผล")
wish(s, "อยากเที่ยวเกียวโตหนึ่งวัน เดินน้อย กลับก่อน 18.00 น.", 200)
LX, RX, PW, PY, PH = 20, 600, 560, 106, 432
s.panel(LX, PY, PW, PH, "bad")
s.panel(RX, PY, PW, PH, "good")
s.head(LX + 24, PY + 46, False, "ถามทีละเรื่อง")
s.head(RX + 24, PY + 46, True, "บอกเป้าหมายและข้อจำกัด")
# left: three questions -> three loose pieces
QS = ["ไปวัดคิโยมิซุอย่างไร?", "ตลาดนิชิกิเปิดกี่โมง?", "จากกิออนกลับสถานีอย่างไร?"]
qw = max(tw(q, 23) for q in QS) + 40
for k, q in enumerate(QS):
    y = PY + 80 + k * 86
    s.rect(LX + 24, y, qw, 58, TONE["blue"]["bg"], 22, TONE["blue"]["dot"], 1.3)
    s.t(LX + 44, y + 37, q, 23, "text", "start", INK)
    s.arrow(LX + 24 + qw + 6, y + 29, LX + 24 + qw + 34, y + 29)
    px, rot = LX + 24 + qw + 70, (-14, 10, -6)[k]
    s.raw(f'<g transform="rotate({rot} {px:g} {y + 29:g})">')
    s.ic("puzzle", px, y + 29, 66)
    s.raw("</g>")
s.pic("ai-normal-puzzled", LX + PW - 104, PY + 146, 100, 150)
s.verdict(LX + 24, PY + PH - 70, PW - 48, False, "ได้คำตอบแยกชิ้น ต้องต่อเอง")
# right: one message with three parts -> one route
PARTS = [("เป้าหมาย", "เที่ยว 3 ที่ในหนึ่งวัน", "target", "blue"), ("ข้อจำกัด", "เดินน้อย กลับก่อน 18.00 น.", "clock", "amber"),
         ("ขอ", "เรียงลำดับให้เดินทางน้อยที่สุด", "pencil", "cream")]
for k, (key, txt, icon, tone) in enumerate(PARTS):
    y = PY + 62 + k * 50
    s.rect(RX + 24, y, PW - 48, 44, CARD if tone == "cream" else TONE[tone]["bg"], 14, TONE[tone]["dot"], 1.3)
    s.ic(icon, RX + 52, y + 22, 36)
    s.t(RX + 80, y + 31, key, 24, "bold", "start", INK)
    s.t(RX + 190, y + 31, txt, 23, "text", "start", INK, PW - 48 - 176)
my = PY + 62 + 3 * 50 + 14
s.arrow(RX + PW / 2, my - 18, RX + PW / 2, my - 2)
s.card(RX + 24, my, PW - 48, 110, 18, shadow=True)
s.pic("ag-robot-plan", RX + 34, my + 4, 80, 102)
PINS = [(RX + 190, "ตลาดนิชิกิ"), (RX + 340, "กิออน"), (RX + 474, "วัดคิโยมิซุ")]
for a, b_ in ((0, 1), (1, 2)):
    s.line(PINS[a][0] + 30, my + 44, PINS[b_][0] - 30, my + 44, ACCENT, 3.4, "3 9")
for k, (px, name) in enumerate(PINS):
    pin(s, px, my + 30, k + 1)
    s.t(px, my + 98, name, 23, "bold", "middle", INK)
s.verdict(RX + 24, PY + PH - 70, PW - 48, True, "AI เรียงลำดับ พร้อมบอกเหตุผล")
s.save(PY + PH + 12)


# ================================================================ t01-share
s = Fig(OUT, "t01-share", "ส่งต่อได้ 4 แบบ 1 ข้อความ คัดลอกไปวางใน LINE บัญชีฟรี 2 ลิงก์แชต คนรับเห็นทั้งแชต บัญชีฟรี "
        "3 ไฟล์ HTML ส่งเป็นไฟล์ เปิดในเบราว์เซอร์ บัญชีฟรี 4 เว็บไซต์ ส่งลิงก์ เปิดดูได้เลย บัญชีที่จ่ายเงิน "
        "ก่อนส่งทุกครั้ง ดูก่อนว่าคนรับจะเห็นอะไร")
s.pic("ag-student-happy", 28, 2, 82, 98)
s.bubble(130, 18, 320, 64, "l", 34, shadow=True)
s.t(290, 18 + 32 + 11, "ส่งต่อได้ 4 แบบ", 32, "bold", "middle", INK)
TW_, GAP, TY, TH = 268, 16, 110, 298
SHARE = [("ข้อความ", ["คัดลอกไปวางใน LINE", "เห็นเฉพาะที่เราส่ง"], "blue", True),
         ("ลิงก์แชต", ["ส่งลิงก์ของบทสนทนา", "คนรับเห็นทั้งแชต"], "amber", True),
         ("ไฟล์ HTML", ["ส่งเป็นไฟล์หนึ่งไฟล์", "เปิดในเบราว์เซอร์"], "blue", True),
         ("เว็บไซต์", ["ส่งลิงก์ของเว็บ", "เปิดดูได้เลย"], "amber", False)]
for k, (title, desc, tone, free) in enumerate(SHARE):
    x = 30 + k * (TW_ + GAP)
    cx = x + TW_ / 2
    s.card(x, TY, TW_, TH, 22, shadow=True)
    s.rect(x + 12, TY + 12, TW_ - 24, 106, TONE[tone]["bg"], 14)
    cy = TY + 65
    if k == 0:  # a message
        s.ic("chat", cx, cy, 92)
    elif k == 1:  # a chain link
        for dx in (-17, 17):
            s.raw(f'<rect x="{cx + dx - 26:g}" y="{cy - 14:g}" width="52" height="28" rx="14" '
                  f'style="fill:none;stroke:{ACCENT};stroke-width:6"/>')
    elif k == 2:  # a file
        s.ic("document", cx - 30, cy, 88)
        s.rect(cx + 6, cy - 4, 78, 34, ACCENT, 8)
        s.t(cx + 45, cy + 20, "HTML", 20, "bold", "middle", CARD, extra="font-weight:700")
    else:  # a web page on a laptop
        s.ic("laptop", cx, cy, 124)
    s.badge(x + 12, TY + 12, k + 1, 24)
    s.t(cx, TY + 158, title, 28, "bold", "middle", INK)
    s.lines(cx, TY + 192, desc, 21, "text", "middle", INK2, 30, TW_ - 24)
    if free:
        w = tw("บัญชีฟรี", 23, "bold") + 34 + 40
        s.rect(cx - w / 2, TY + TH - 60, w, 44, TONE["good"]["bg"], 22, TONE["good"]["dot"], 1.6)
        s.mark(cx - w / 2 + 24, TY + TH - 38, True, 13)
        s.t(cx - w / 2 + 46, TY + TH - 30, "บัญชีฟรี", 23, "bold", "start", TONE["good"]["fg"])
    else:
        s.cchip(cx, TY + TH - 38, "บัญชีที่จ่ายเงิน", "bad", 22, 44, 18)
BY = TY + TH + 16
s.strip(30, BY, W - 60, "ก่อนส่งทุกครั้ง ดูก่อนว่าคนรับจะเห็นอะไร", fs=25)
s.save(BY + 62 + 12)
