"""Infographics for the talk "อักษรฯ รุ่นไหนก็ใช้ AI ได้" (courses/talks/lesson01-arts-ai.md), part A:
t01-rcrc, t01-ask-first, t01-quote-back.

    python3 scripts/diagrams/talk_arts_ai_a.py courses/talks/images

One family with parts B and C (helpers in talk_svg.py): the waving robot is ChatGPT, the person with a phone is เรา,
chat mock-ups carry the examples, labels are 2-5 words, and one coloured strip at the bottom gives the result.
Every text is Thai and shows in both ไทย and EN modes. Art comes from assets/ (see assets/LICENSES.md).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from talk_svg import ACCENT, BORDER, CARD, INK, INK2, MUTED, TONE, W, Fig, tw  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else "courses/talks/images"


# ================================================================ t01-rcrc
s = Fig(OUT, "t01-rcrc", "คำสั่งสั้น เทียบกับคำสั่งที่บอกครบ 4 เรื่อง ซ้าย: ช่วยเขียนข้อความปฏิเสธคนชวนซื้อประกัน ได้ข้อความทางการ "
        "หลายแบบ ไม่รู้ว่าคุยกับใคร ยังไม่ใช่เรา ขวา: 1 บทบาท เขียนข้อความสุภาพ ชัดเจน 2 บริบท รุ่นพี่ชวนซื้อประกัน เราเพิ่งต่อประกันไป "
        "3 คำสั่ง ร่างข้อความปฏิเสธ 4 เงื่อนไข ไม่เกิน 3 บรรทัด ไม่ให้ความหวัง ได้ข้อความสั้นที่ส่งได้เลย ขอบคุณ บอกเหตุผล และขอโทษ ไม่เสียน้ำใจ")
LX, LW, RX, RW, PY, PH = 20, 480, 520, 640, 10, 490
s.panel(LX, PY, LW, PH, "bad")
s.panel(RX, PY, RW, PH, "good")
s.head(LX + 24, 56, False, "สั้นไป")
s.head(RX + 24, 56, True, "บอกครบ 4 เรื่อง")
# left: one short line in the app -> a formal reply with blanks
WX, WY, WW, WH = LX + 24, 76, LW - 48, 272
top = s.window(WX, WY, WW, WH, bar=42)
ASK0 = "ช่วยเขียนข้อความปฏิเสธคนชวนซื้อประกัน"
fs0 = 23
while tw(ASK0, fs0) + 36 > WW - 28: fs0 -= 1  # the sent message must stay inside the chat window
print("rcrc prompt font", fs0, "width", tw(ASK0, fs0) + 36, "room", WW - 28)
b = s.said(0, top + 12, 0, [ASK0], fs0, "you", right=WX + WW - 14)
by = b + 10
s.rect(WX + 14, by, 344, 138, TONE["amber"]["bg"], 18, BORDER, 1.3)
s.lines(WX + 32, by + 34, ["ขอบคุณที่นำเสนอประกันให้", "ขออนุญาตปฏิเสธก่อนนะคะ"], 23, "text", "start", INK, 32)
x = WX + 32
for blank in ("แบบที่ 1", "2", "3", "4"):
    w = tw(blank, 23, "bold") + 24
    s.rect(x, by + 86, w, 40, CARD, 10, ACCENT, 1.8, ' stroke-dasharray="5 4"')
    s.t(x + w / 2, by + 114, blank, 23, "bold", "middle", ACCENT)
    x += w + 10
e = s.chip(LX + 24, 386, "ไม่รู้ว่าคุยกับใคร", "white", 23, 44)
s.chip(e + 10, 386, "ภาษาทางการ", "white", 23, 44)
s.pic("ag-robot-think", LX + LW - 118, 358, 100, 134)
s.verdict(LX + 24, PY + PH - 66, LW - 48 - 106, False, "ยังไม่ใช่เรา", 52)
# right: the four parts, numbered -> a short LINE message
ROWS = [("บทบาท", "เขียนข้อความสุภาพ ชัดเจน", "profile", "blue"), ("บริบท", "รุ่นพี่ชวนซื้อประกัน เราเพิ่งต่อไป", "calendar", "amber"),
        ("คำสั่ง", "ร่างข้อความปฏิเสธ", "pencil", "good"), ("เงื่อนไข", "≤ 3 บรรทัด ไม่ให้ความหวัง", "ruler", "bad")]
for k, (key, txt, icon, tone) in enumerate(ROWS):
    y = 78 + k * 54
    s.rect(RX + 24, y, RW - 48, 48, CARD, 16, TONE[tone]["dot"], 1.6)
    s.rect(RX + 24, y, 204, 48, TONE[tone]["bg"], 16, TONE[tone]["dot"], 1.6)
    s.badge(RX + 52, y + 24, k + 1, 18, TONE[tone]["dot"])
    s.ic(icon, RX + 98, y + 24, 36)
    s.t(RX + 124, y + 33, key, 26, "bold", "start", TONE[tone]["fg"])
    s.t(RX + 246, y + 33, txt, 23, "text", "start", INK, RW - 48 - 234)
ry = 78 + 4 * 54 + 12
s.arrow(RX + RW / 2, ry - 16, RX + RW / 2, ry - 2)
s.pic("ag-robot-mini", RX + 22, ry + 2, 118, 110)
LINE = ["ขอบคุณที่นึกถึงนะคะพี่", "เพิ่งต่อประกันไปเดือนก่อนค่ะ", "ขอโทษนะคะ ไว้เจอกันงานรุ่น"]
print("rcrc bubble", max(tw(r, 23) for r in LINE) + 44, "room", RW - 160 - 116 - 8)
bw = max(tw(r, 23) for r in LINE) + 44
s.bubble(RX + 160, ry, bw, 114, "l", 56, shadow=True)
s.lines(RX + 182, ry + 35, LINE, 23, "text", "start", INK, 33)
s.pic("ag-student-happy", RX + RW - 116, ry, 96, 114)
s.verdict(RX + 24, PY + PH - 66, RW - 48, True, "ส่งได้เลย ไม่เสียน้ำใจ", 52)
s.save(PY + PH + 12)


# ================================================================ t01-ask-first
s = Fig(OUT, "t01-ask-first", "ให้ AI ถามก่อน แทนที่จะเดาเอง ซ้าย: บอกแค่ เที่ยวเกียวโตหนึ่งวัน เดินน้อย กลับก่อนค่ำ AI ตอบแผนทันที "
        "โดยเดาเองว่า วันที่ 12 เมษายน เดินขึ้นเนิน 40 นาที แวะ 6 จุดในวันเดียว แผนไม่ตรงกับกลุ่มเรา ขวา: เพิ่มประโยค ถ้าข้อมูลไม่พอ ถามฉันทีละข้อ "
        "AI ถาม 3 ข้อ ไปวันไหน ขึ้นแท็กซี่ได้ไหม อยากไปที่ไหนเป็นพิเศษ แล้วจัดแผนตามคำตอบของเรา ขึ้นแท็กซี่ช่วงเนิน กลับก่อน 18.00 น. แผนตรงกับกลุ่มเรา")
LX, RX, PW, PY, PH = 20, 600, 560, 10, 538
s.panel(LX, PY, PW, PH, "bad")
s.panel(RX, PY, PW, PH, "good")
s.head(LX + 24, 60, False, "AI ตอบทันที")
s.head(RX + 24, 60, True, "ให้ AI ถามก่อน")
ASK = "เที่ยวเกียวโตหนึ่งวัน เดินน้อย กลับก่อนค่ำ"
# left: the goal only -> a plan full of guesses
b = s.said(0, 82, 0, [ASK], 23, "you", right=LX + PW - 24)
s.arrow(LX + 330, b + 8, LX + 330, b + 58)
cy0 = b + 66
s.pic("ag-robot-plan", LX + 18, cy0 + 6, 116, 168)
s.bubble(LX + 152, cy0, PW - 176, 170, "l", 70, shadow=True)
GUESS = ["วันที่ 12 เมษายน", "เดินขึ้นเนิน 40 นาที", "แวะ 6 จุดในวันเดียว"]
for k, g in enumerate(GUESS):
    y = cy0 + 44 + k * 50
    s.t(LX + 172, y, g, 24, "text", "start", INK)
    s.chip(LX + PW - 24 - 16 - (tw("เดาเอง?", 21, "semi") + 24), y - 8, "เดาเอง?", "bad", 21, 36, 12)
s.pic("ai-normal-puzzled", LX + PW - 136, PY + PH - 172, 122, 162)
s.verdict(LX + 24, PY + PH - 70, PW - 48 - 122, False, "แผนไม่ตรงกับกลุ่มเรา")
# right: the goal + one sentence -> three questions -> a plan from our answers
b = s.said(0, 82, 0, [ASK], 23, "you", right=RX + PW - 24)
KEY = "ถ้าข้อมูลไม่พอ ถามฉันทีละข้อ"
kw = tw(KEY, 24, "bold") + 78
kx, ky = RX + PW - 24 - kw, b + 8
s.rect(kx, ky, kw, 52, TONE["amber"]["bg"], 18, ACCENT, 2.4)
s.ic("key", kx + 30, ky + 26, 36)
s.t(kx + 56, ky + 35, KEY, 24, "bold", "start", INK)
s.t(kx - 14, ky + 37, "+", 34, "bold", "end", ACCENT)
s.arrow(RX + 330, ky + 58, RX + 330, ky + 76)
qy = ky + 82
s.pic("ag-robot-mini", RX + 14, qy + 6, 130, 132)
s.bubble(RX + 152, qy, PW - 176, 142, "l", 70, shadow=True)
for k, q in enumerate(["ไปวันไหน?", "ขึ้นแท็กซี่ได้ไหม?", "อยากไปที่ไหนเป็นพิเศษ?"]):
    y = qy + 40 + k * 42
    s.badge(RX + 186, y - 8, k + 1, 16)
    s.t(RX + 214, y, q, 24, "text", "start", INK)
py = qy + 142 + 8
s.arrow(RX + 330, py, RX + 330, py + 18)
PLAN = "ขึ้นแท็กซี่ช่วงเนิน · กลับก่อน 18.00 น."
pw = tw(PLAN, 22, "bold") + 40
s.rect(RX + 24, py + 24, pw, 46, CARD, 14, TONE["good"]["dot"], 1.8)
s.t(RX + 24 + pw / 2, py + 55, PLAN, 22, "bold", "middle", TONE["good"]["fg"])
s.pic("ag-student-happy", RX + PW - 124, PY + PH - 150, 104, 140)
s.verdict(RX + 24, PY + PH - 70, PW - 48 - 122, True, "แผนตรงกับกลุ่มเรา")
s.save(PY + PH + 12)


# ================================================================ t01-quote-back
s = Fig(OUT, "t01-quote-back", "คำตอบที่ดีบอกเลขหน้า และยกข้อความต้นฉบับมาให้ตรวจ คำถาม: รูดบัตรที่ญี่ปุ่น มีค่าอะไรเพิ่มไหม ซ้าย เล่าเฉย ๆ: มีค่าธรรมเนียมนิดหน่อย "
        "ไม่รู้ว่ามาจากไหน ตรวจไม่ได้ ขวา บอกหน้าและยกข้อความ: มีค่าแปลงสกุลเงิน ไม่เกิน 2.0% หน้า 12 ข้อ 21 ลูกศรชี้ไปที่บรรทัดที่ไฮไลต์ในเอกสาร "
        "KTC ข้อตกลงบัตรเครดิต ข้อ 21 ค่าความเสี่ยงจากการแปลงสกุลเงิน ไม่เกินร้อยละ 2.0 ตรงกัน เปิดไฟล์ตรวจเองได้")
ASK = "รูดบัตรที่ญี่ปุ่น มีค่าอะไรเพิ่มไหม?"
s.pic("ag-student-ask", 330, 2, 84, 100)
aw = tw(ASK, 28, "bold") + 60
s.bubble(434, 18, aw, 64, "l", 34, shadow=True)
s.t(434 + aw / 2, 18 + 32 + 10, ASK, 28, "bold", "middle", INK)
LX, LW, RX, RW, PY, PH = 20, 320, 360, 800, 106, 340
s.panel(LX, PY, LW, PH, "bad")
s.panel(RX, PY, RW, PH, "good")
s.head(LX + 24, PY + 46, False, "เล่าเฉย ๆ")
s.head(RX + 24, PY + 46, True, "บอกหน้า และยกข้อความ")
# left: an answer with no source
s.pic("ag-robot-mini", LX + 6, PY + 84, 92, 100)
QB = ["มีค่าธรรมเนียม", "นิดหน่อย"]
qx, qw = LX + 112, LW - 124  # the bubble runs to 12 px from the panel edge
fsq = 27
while max(tw(r, fsq, "bold") for r in QB) > qw - 40: fsq -= 0.5  # the words must stay inside the bubble
print("quote-back bubble font", fsq)
s.bubble(qx, PY + 68, qw, 112, "l", 62, shadow=True)
s.lines(qx + 20, PY + 112, QB, fsq, "bold", "start", INK, 42)
s.ic("document", LX + 70, PY + 232, 76, opacity=0.4)
s.t(LX + 70, PY + 250, "?", 50, "bold", "middle", ACCENT)
s.t(LX + 122, PY + 242, "มาจากไหน?", 26, "bold", "start", TONE["bad"]["fg"])
s.verdict(LX + 24, PY + PH - 64, LW - 48, False, "ตรวจไม่ได้", 50)
# right: the answer names the page, and the page really says so
s.pic("ag-robot-tools", RX + 8, PY + 100, 100, 146)
BX, BY, BW, BH = RX + 114, PY + 68, 296, 192
s.bubble(BX, BY, BW, BH, "l", 100, shadow=True)
s.t(BX + 22, BY + 36, "คำตอบของ ChatGPT", 20, "semi", "start", MUTED)
s.t(BX + 22, BY + 80, "มีค่าแปลงสกุลเงิน", 30, "bold", "start", INK)
s.t(BX + 22, BY + 120, "ไม่เกิน 2.0%", 24, "bold", "start", INK, BW - 40)
s.chip(BX + 22, BY + 158, "หน้า 12 ข้อ 21", "blue", 23, 40, 16, "bold")
s.verdict(RX + 24, PY + PH - 64, BX + BW - RX - 24, True, "เปิดไฟล์ตรวจเองได้", 50)
# the page of the real document
DX, DY, DW, DH = RX + RW - 24 - 292, PY + 60, 292, 266
s.raw(f'<path d="M{DX + 14} {DY} H{DX + DW - 36} L{DX + DW} {DY + 36} V{DY + DH - 14} Q{DX + DW} {DY + DH} {DX + DW - 14} {DY + DH} '
      f'H{DX + 14} Q{DX} {DY + DH} {DX} {DY + DH - 14} V{DY + 14} Q{DX} {DY} {DX + 14} {DY} Z" '
      f'style="fill:{CARD};stroke:{BORDER};stroke-width:1.8" filter="drop-shadow(0 2px 4px rgba(42,39,34,.10))"/>')
s.raw(f'<path d="M{DX + DW - 36} {DY} V{DY + 36} H{DX + DW} Z" style="fill:{TONE["cream"]["bg"]};stroke:{BORDER};stroke-width:1.8;stroke-linejoin:round"/>')
s.rect(DX + 16, DY + 14, 58, 32, ACCENT, 8)
s.t(DX + 45, DY + 38, "PDF", 20, "bold", "middle", CARD, extra="font-weight:700")
s.chip(DX + 86, DY + 30, "หน้า 12", "blue", 21, 34, 12, "bold")
s.t(DX + 16, DY + 80, "KTC", 22, "bold", "start", INK, DW - 32)
s.t(DX + 16, DY + 108, "ข้อตกลงบัตรเครดิต", 20, "text", "start", MUTED)
s.line(DX + 16, DY + 120, DX + DW - 16, DY + 120, BORDER, 1.5)
s.t(DX + 16, DY + 150, "ข้อ 21. ค่าความเสี่ยงจากการแปลงสกุลเงิน", 17, "text", "start", INK2, DW - 32)
HY = DY + 166
s.rect(DX + 8, HY, DW - 16, 52, TONE["amber"]["bg"], 10, TONE["amber"]["dot"], 2)
s.t(DX + 18, HY + 33, "ไม่เกินร้อยละ 2.0", 21, "bold", "start", INK, DW - 34)
s.rect(DX + 16, HY + 66, 244, 10, BORDER, 5)
s.rect(DX + 16, HY + 82, 190, 10, BORDER, 5)
# the answer points at the line it came from
gx = (BX + BW + DX) / 2
s.arrow(BX + BW + 8, HY + 26, DX - 4, HY + 26)
s.t(gx - 5, HY + 6, "ตรงกัน", 22, "bold", "middle", TONE["good"]["fg"])
s.mark(gx, HY + 62, True, 17)
SY = PY + PH + 14
s.strip(20, SY, W - 40, "คำตอบที่ดี บอกหน้า และยกข้อความต้นฉบับ", icon="magnifier")
s.save(SY + 62 + 12)
