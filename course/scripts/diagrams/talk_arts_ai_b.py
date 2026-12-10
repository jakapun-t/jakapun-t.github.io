"""Infographics for the talk "อักษรฯ รุ่นไหนก็ใช้ AI ได้" (courses/talks/lesson01-arts-ai.md), part B:
t01-voice-modes, t01-scam-call.

    python3 scripts/diagrams/talk_arts_ai_b.py courses/talks/images

One family with parts A and C (helpers in talk_svg.py): the waving robot is ChatGPT, the person with a phone is เรา,
app mock-ups carry the examples, labels are 2-5 words, and one coloured strip at the bottom gives the result.
Every text is Thai and shows in both ไทย and EN modes. Fake values only, no brand logos. Art comes from assets/.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from talk_svg import ACCENT, BORDER, CARD, INK, INK2, MUTED, TONE, W, Fig, tw  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else "courses/talks/images"


def sound(s, x, cy, d=1, n=3, color=ACCENT):
    """Sound arcs leaving a mouth at (x, cy); d = 1 to the right, -1 to the left."""
    for i in range(n):
        r = 12 + i * 11
        px = x + d * i * 9
        s.path(f"M{px:g} {cy - r * 0.8:g} A{r} {r} 0 0 {1 if d > 0 else 0} {px:g} {cy + r * 0.8:g}", color, 3.2)


def wavy(s, x1, x2, y, color, rev=False):
    """A wavy arrow (a voice travelling) from x1 to x2, or back when rev."""
    seg, amp = 30, 9
    n = int((x2 - x1 - 18) // seg)
    x0 = x1 + 18 if rev else x1
    d = f"M{x0:g} {y:g} q{seg / 4:g} {-amp:g} {seg / 2:g} 0 t{seg / 2:g} 0" + "".join(f" t{seg / 2:g} 0" for _ in range(2 * (n - 1)))
    s.path(d, color, 3.4)
    if rev:
        s.arrow(x0 + 2, y, x1, y, color)
    else:
        s.arrow(x0 + n * seg - 2, y, x0 + n * seg + 18, y, color)


# ================================================================ t01-voice-modes
ASKED = "รูดบัตรที่เกาหลี ยังได้คะแนนไหม?"   # the card's own question, said aloud
s = Fig(OUT, "t01-voice-modes", "สองวิธีใช้เสียงในแอป ChatGPT วิธีที่ 1 พูดแทนพิมพ์: เราพูด แตะปุ่มไมค์ เสียงกลายเป็นตัวหนังสือในช่องพิมพ์ "
        f"{ASKED} เราอ่านและแก้ได้ก่อนกดส่ง วิธีที่ 2 คุยด้วยเสียง: แตะปุ่มคุยด้วยเสียง เราถามด้วยเสียง AI ตอบเป็นเสียง คุยโต้ตอบได้ต่อเนื่อง")
LH = 210
for k, (tone, title) in enumerate((("blue", "พูดแทนพิมพ์"), ("amber", "คุยด้วยเสียง"))):
    y = 10 + k * (LH + 12)
    s.panel(20, y, W - 40, LH, tone)
    s.badge(56, y + 40, k + 1, 22, TONE[tone]["dot"])
    s.t(90, y + 51, title, 30, "bold", "start", TONE[tone]["fg"])
    s.pic("ag-student-ask", 44, y + 70, 104, 132)
    sound(s, 160, y + 118)
# lane 1: speak -> mic -> words in the box -> send
y, cy = 10, 10 + 122
s.arrow(214, cy, 262, cy)
s.circle(322, cy, 50, CARD, BORDER, 1.6)
s.ic("microphone", 322, cy, 76)
s.t(322, y + 198, "แตะปุ่มไมค์", 23, "bold", "middle", INK)
s.arrow(384, cy, 432, cy)
FX, FW = 444, 484
s.t(FX + FW / 2, y + 74, "เสียงกลายเป็นตัวหนังสือ", 22, "text", "middle", INK2)
s.card(FX, cy - 34, FW, 68, 34, shadow=True)
s.circle(FX + 36, cy, 19, TONE["cream"]["bg"], BORDER, 1.4)
s.path(f"M{FX + 28} {cy} H{FX + 44} M{FX + 36} {cy - 8} V{cy + 8}", INK2, 2.6)
s.t(FX + 68, cy + 9, ASKED, 25, "text", "start", INK, FW - 68 - 40)
cx_ = FX + 68 + tw(ASKED, 25) + 6
s.line(cx_, cy - 15, cx_, cy + 15, TONE["blue"]["dot"], 2.6)
s.ic("pencil", FX + 96, y + 190, 34)
s.t(FX + 120, y + 198, "อ่านและแก้ได้ก่อนส่ง", 23, "bold", "start", INK)
s.arrow(FX + FW + 12, cy, FX + FW + 60, cy)
SX = FX + FW + 114
s.circle(SX, cy, 40, ACCENT)
s.path(f"M{SX} {cy + 16} V{cy - 15} M{SX - 14} {cy - 2} L{SX} {cy - 16} L{SX + 14} {cy - 2}", CARD, 5.4)
s.t(SX, y + 198, "กดส่ง", 23, "bold", "middle", INK)
# lane 2: speak <-> the robot speaks back
y = 10 + LH + 12
cy = y + 122
s.arrow(214, cy, 262, cy)
s.circle(322, cy, 44, INK)
for i, h in enumerate((10, 22, 36, 22, 10)):
    xb = 322 + (i - 2) * 11
    s.path(f"M{xb:g} {cy - h / 2:g} V{cy + h / 2:g}", CARD, 5)
s.t(322, y + 198, "แตะปุ่มคุยด้วยเสียง", 23, "bold", "middle", INK)
X1, X2 = 440, 880
wavy(s, X1, X2, cy - 48, TONE["blue"]["dot"])
wavy(s, X1, X2, cy + 10, ACCENT, rev=True)
s.cchip((X1 + X2) / 2, cy - 48, "เราถาม", "blue", 22, 40, 16, "bold")
s.cchip((X1 + X2) / 2, cy + 10, "AI ตอบเป็นเสียง", "white", 22, 40, 16, "bold")
s.t((X1 + X2) / 2, y + 198, "คุยโต้ตอบได้ต่อเนื่อง", 23, "bold", "middle", INK)
sound(s, 912, cy - 6, -1)
s.pic("ag-robot-mini", 924, y + 48, 150, 150)
s.ic("headphones", 1104, y + 60, 64)
BY = 10 + 2 * LH + 12 + 14
s.strip(20, BY, W - 40, "พิมพ์ไม่ถนัด ใช้เสียงได้ 2 แบบ", icon="microphone")
s.save(BY + 62 + 12)


# ================================================================ t01-scam-call
s = Fig(OUT, "t01-scam-call", "สายโทรเข้าจากเบอร์ใหม่ที่ไม่รู้จัก คนพูดว่า ยาย ผมมีเรื่องด่วน ช่วยโอนเงินให้ก่อนนะ เบอร์เดิมใช้ไม่ได้ "
        "สัญญาณเตือน 3 อย่างคือ เบอร์ใหม่ ด่วน และโอนเงิน ทางที่ถูกมีสามขั้น 1 หยุด ยังไม่โอน 2 วางสาย แม้เสียงเหมือนมาก 3 โทรกลับเบอร์ที่รู้จัก "
        "เสียงเหมือนคนรู้จักเป็นเหตุให้ตรวจเพิ่ม ไม่ใช่เหตุให้รีบโอน")
LX, LW, RX, RW, PY, PH = 20, 470, 510, 650, 10, 424
s.panel(LX, PY, LW, PH, "bad")
s.panel(RX, PY, RW, PH, "good")
s.head(LX + 24, 60, False, "สายแบบนี้ ต้องระวัง")
s.head(RX + 24, 60, True, "ทำ 3 อย่างนี้ตามลำดับ")
# left: a call from a new number, and what the voice says
s.pic("icon-app-scam", LX + 26, 88, 122, 200, "xMidYMid")
for sg in (-1, 1):
    for r in (13, 24):
        x = LX + 87 + sg * (68 + r * 0.4)
        s.path(f"M{x:g} {118 - r} Q{x + sg * r * 0.55:g} 118 {x:g} {118 + r}", ACCENT, 3)
BX, BY_, BW, BH = LX + 176, 96, 276, 160
s.bubble(BX, BY_, BW, BH, "l", 80, shadow=True)
HOT = TONE["bad"]["fg"]
QUOTE = [[("“ยาย ผมมีเรื่อง", "text", INK, None), ("ด่วน", "bold", HOT, "bad")],
         [("ช่วย", "text", INK, None), ("โอนเงิน", "bold", HOT, "bad"), ("ให้ก่อนนะ", "text", INK, None)],
         [("เบอร์เดิมใช้ไม่ได้", "bold", HOT, "bad"), ("”", "text", INK, None)]]
for k, parts in enumerate(QUOTE):
    x = BX + 22
    for j, (txt, kind, fill, hl) in enumerate(parts):
        x = s.rich(x + (9 if hl and j else 0), BY_ + 48 + k * 44, [(txt, kind, fill, hl)], 25) + (9 if hl else 0)
# the three warning signs
ty = 318
s.raw(f'<path d="M{LX + 44} {ty - 28} L{LX + 62} {ty + 2} H{LX + 26} Z" style="fill:{CARD};stroke:{ACCENT};stroke-width:2.6;stroke-linejoin:round"/>')
s.t(LX + 44, ty - 3, "!", 19, "bold", "middle", ACCENT, extra="font-weight:700")
s.t(LX + 74, ty, "สัญญาณเตือน 3 อย่าง", 25, "bold", "start", TONE["bad"]["fg"])
x = LX + 24
for k, sign in enumerate(("เบอร์ใหม่", "ด่วน", "โอนเงิน")):
    w = tw(sign, 24, "bold") + 62
    s.rect(x, ty + 24, w, 50, CARD, 25, ACCENT, 2)
    s.badge(x + 25, ty + 49, k + 1, 16)
    s.t(x + 48, ty + 58, sign, 24, "bold", "start", TONE["bad"]["fg"])
    x += w + 10
# right: three steps
TW_, GAP, TY, TH = 180, 35, 100, 306
STEPS = [("หยุด", "ยังไม่โอน"), ("วางสาย", "แม้เสียงเหมือนมาก"), ("โทรกลับ", "เบอร์ที่รู้จัก")]
for k, (a, b) in enumerate(STEPS):
    x = RX + 20 + k * (TW_ + GAP)
    cx, cy = x + TW_ / 2, TY + 128
    s.card(x, TY, TW_, TH, 22, shadow=True)
    if k == 0:
        s.ic("noentry", cx, cy, 128)
    elif k == 1:  # the red hang-up button
        s.circle(cx, cy, 60, ACCENT)
        s.path(f"M{cx - 34:g} {cy + 12:g} V{cy:g} Q{cx:g} {cy - 30:g} {cx + 34:g} {cy:g} V{cy + 12:g}", CARD, 16)
    else:  # a saved contact, with the number we already know
        s.rect(cx - 78, cy - 56, 156, 112, TONE["blue"]["bg"], 14, TONE["blue"]["dot"], 1.8)
        s.ic("profile", cx - 42, cy - 18, 52)
        s.rect(cx - 6, cy - 32, 70, 10, TONE["blue"]["dot"], 5)
        s.rect(cx - 6, cy - 14, 48, 10, TONE["blue"]["dot"], 5)
        s.t(cx, cy + 40, "081-000-0000", 21, "bold", "middle", TONE["blue"]["fg"])
        s.ic("shield", cx + 58, cy - 52, 56)
    s.badge(cx, TY, k + 1, 25)
    s.t(cx, TY + 244, a, 30, "bold", "middle", INK)
    s.t(cx, TY + 280, b, 22, "bold" if k == 2 else "text", "middle", INK if k == 2 else INK2, TW_ - 10)
    if k < 2:
        s.arrow(x + TW_ + 4, cy, x + TW_ + GAP - 4, cy, head=15)
SY = PY + PH + 14
s.strip(20, SY, W - 40, "เสียงเหมือนคนรู้จัก = เหตุให้ตรวจเพิ่ม ไม่ใช่เหตุให้รีบโอน", fs=27, icon="shield")
s.save(SY + 62 + 12)
