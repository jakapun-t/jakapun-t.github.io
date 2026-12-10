"""The closing picture of the talk "อักษรฯ รุ่นไหนก็ใช้ AI ได้" (L01-S32): t01-first-job.

    python3 scripts/diagrams/talk_arts_ai_end.py courses/talks/images

Six small first jobs to try tonight (left) and a QR code back to the public page (right). The QR matrix is
assets/qr-arts-ai-2026.json (made once with segno for https://jakapun-t.github.io/talks/arts-ai-2026.html).
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from talk_svg import CARD, INK, INK2, MUTED, TONE, W, Fig, tw  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else "courses/talks/images"
URL = "jakapun-t.github.io/talks/arts-ai-2026.html"
JOBS = [("app-translate", "แปลฉลากหรือเมนู"), ("document", "สรุปประกาศยาว ๆ"), ("chat", "ร่างข้อความที่พูดยาก"),
        ("calendar", "วางแผนเที่ยว"), ("app-photos", "ทำการ์ดอวยพร"), ("magnifier", "อ่านเงื่อนไขตัวเล็ก")]

s = Fig(OUT, "t01-first-job", "คืนนี้ลองสักหนึ่งอย่าง " + " ".join(j for _, j in JOBS) +
        " สแกนคิวอาร์โค้ดเพื่อเปิดหน้านี้อีกครั้ง " + URL + " เริ่มจากงานเล็ก ๆ หนึ่งอย่าง ไม่ถูกใจก็สั่งแก้ต่อ")
ASK = "คืนนี้ ลองสักหนึ่งอย่าง"
s.pic("ag-student-happy", 28, 2, 82, 98)
aw = tw(ASK, 31, "bold") + 64
s.bubble(130, 18, aw, 64, "l", 34, shadow=True)
s.t(130 + aw / 2, 18 + 32 + 11, ASK, 31, "bold", "middle", INK)
TW_, TH, GAP, TY = 252, 152, 14, 112
for i, (icon, name) in enumerate(JOBS):
    x = 25 + (i % 3) * (TW_ + GAP)
    y = TY + (i // 3) * (TH + GAP)
    s.card(x, y, TW_, TH, 20, shadow=True)
    s.ic(icon, x + TW_ / 2, y + 56, 82)
    s.t(x + TW_ / 2, y + 128, name, 23, "bold", "middle", INK, TW_ - 20)
# the QR card
QX, QW = 25 + 3 * (TW_ + GAP) + 6, W - 25 - (25 + 3 * (TW_ + GAP) + 6)
QH = 2 * TH + GAP
s.rect(QX, TY, QW, QH, TONE["blue"]["bg"], 20)
s.t(QX + QW / 2, TY + 38, "เปิดหน้านี้อีกครั้ง", 25, "bold", "middle", INK)
m = json.load(open(os.path.join(HERE, "assets", "qr-arts-ai-2026.json")))
n = len(m)
side = 216
cell = side / (n + 4)
qx, qy = QX + (QW - side) / 2, TY + 54
s.rect(qx, qy, side, side, "#ffffff", 10)
d = "".join(f"M{qx + (c + 2) * cell:.2f} {qy + (r + 2) * cell:.2f}h{cell:.2f}v{cell:.2f}h-{cell:.2f}z"
            for r in range(n) for c in range(n) if m[r][c])
s.raw(f'<path d="{d}" style="fill:#000000"/>')
s.t(QX + QW / 2, TY + QH - 22, "สแกนด้วยกล้องมือถือ", 20, "text", "middle", INK2)
BY = TY + QH + 16
s.strip(25, BY, W - 50, "เริ่มจากงานเล็ก ๆ หนึ่งอย่าง ไม่ถูกใจก็สั่งแก้ต่อ", fs=27, icon="thumbs")
s.save(BY + 62 + 12)
