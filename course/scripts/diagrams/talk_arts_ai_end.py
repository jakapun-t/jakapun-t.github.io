"""The closing picture of the talk "อักษรฯ รุ่นไหนก็ใช้ AI ได้" (L01-S32): t01-first-job.

    python3 scripts/diagrams/talk_arts_ai_end.py courses/talks/images

Six small first jobs to try tonight. (The QR code back to the page is in the page banner, so it is not repeated here.)
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from talk_svg import CARD, INK, INK2, MUTED, TONE, W, Fig, tw  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else "courses/talks/images"
JOBS = [("app-translate", "แปลฉลากหรือเมนู"), ("document", "สรุปประกาศยาว ๆ"), ("chat", "ร่างข้อความที่พูดยาก"),
        ("calendar", "วางแผนเที่ยว"), ("app-photos", "ทำการ์ดอวยพร"), ("magnifier", "อ่านเงื่อนไขตัวเล็ก")]

s = Fig(OUT, "t01-first-job", "คืนนี้ลองสักหนึ่งอย่าง " + " ".join(j for _, j in JOBS) +
        " เริ่มจากงานเล็ก ๆ หนึ่งอย่าง ไม่ถูกใจก็สั่งแก้ต่อ")
ASK = "คืนนี้ ลองสักหนึ่งอย่าง"
s.pic("ag-student-happy", 28, 2, 82, 98)
aw = tw(ASK, 31, "bold") + 64
s.bubble(130, 18, aw, 64, "l", 34, shadow=True)
s.t(130 + aw / 2, 18 + 32 + 11, ASK, 31, "bold", "middle", INK)
GAP, TY, TH = 14, 112, 152
TW_ = (W - 50 - 2 * GAP) / 3  # the six jobs fill the width (the QR lives in the page banner; teacher, 2026-12-11)
for i, (icon, name) in enumerate(JOBS):
    x = 25 + (i % 3) * (TW_ + GAP)
    y = TY + (i // 3) * (TH + GAP)
    s.card(x, y, TW_, TH, 20, shadow=True)
    s.ic(icon, x + TW_ / 2, y + 56, 82)
    s.t(x + TW_ / 2, y + 128, name, 24, "bold", "middle", INK, TW_ - 20)
QH = 2 * TH + GAP
BY = TY + QH + 16
s.strip(25, BY, W - 50, "เริ่มจากงานเล็ก ๆ หนึ่งอย่าง ไม่ถูกใจก็สั่งแก้ต่อ", fs=27, icon="thumbs")
s.save(BY + 62 + 12)
