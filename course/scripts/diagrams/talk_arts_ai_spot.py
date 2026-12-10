"""How to spot AI-made pictures and clips, for the talk "อักษรฯ รุ่นไหนก็ใช้ AI ได้" (L01-S30): t01-spot-ai.

    python3 scripts/diagrams/talk_arts_ai_spot.py courses/talks/images

Three places to look, each shown with a real picture (courses/talks/images/spot/*.jpg, credits in PHOTO-CREDITS.txt),
and under each how it is dodged; then the one rule. Helpers in talk_svg.py.
"""

import base64
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from talk_svg import ACCENT, BORDER, INK, INK2, TONE, W, Fig, tw  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else "courses/talks/images"

COLS = [("mark", "ลายน้ำบนภาพ", "เครื่องหมาย ✦ ที่มุมขวาล่าง", "ปิดได้ในการตั้งค่า หรือครอปออก"),
        ("label", "ป้ายของแอป", "ป้ายใต้ชื่อคนโพสต์ว่าทำด้วย AI", "ขึ้นเฉพาะบางโพสต์"),
        ("check", "ลายน้ำที่ตามองไม่เห็น", "แนบรูปถาม Gemini: \"ทำด้วย AI ไหม\"", "ตรวจได้เฉพาะ AI ของ Google")]

s = Fig(OUT, "t01-spot-ai", "รูปหรือคลิปนี้ทำด้วย AI หรือเปล่า ดูได้ 3 ที่ และแต่ละที่หลบได้อย่างไร " +
        " ".join(f"{i + 1} {a} {b} แต่ {c}" for i, (_, a, b, c) in enumerate(COLS)) +
        " เจอลายน้ำแปลว่าทำด้วย AI ไม่เจอไม่ได้แปลว่าเป็นของจริง")
ASK = "รูปนี้ คลิปนี้ ทำด้วย AI หรือเปล่า?"
s.pic("ag-student-ask", 250, 2, 84, 100)
aw = tw(ASK, 29, "bold") + 60
s.bubble(354, 18, aw, 64, "l", 34, shadow=True)
s.t(354 + aw / 2, 18 + 32 + 10, ASK, 29, "bold", "middle", INK)
TW_, GAP, TY, PW, PH = 366, 16, 112, 342, 214
TH = 12 + PH + 150
for i, (img, a, b, c) in enumerate(COLS):
    x = 25 + i * (TW_ + GAP)
    s.card(x, TY, TW_, TH, 20, shadow=True)
    with open(os.path.join(OUT, "spot", img + ".jpg"), "rb") as f:
        uri = "data:image/jpeg;base64," + base64.b64encode(f.read()).decode()
    px, py = x + 12, TY + 12
    s.raw(f'<image x="{px}" y="{py}" width="{PW}" height="{PH}" preserveAspectRatio="xMidYMid slice" href="{uri}"/>')
    s.rect(px, py, PW, PH, "none", 4, BORDER, 1.5)
    if img == "label":  # ring the small label on the phone screen
        s.raw(f'<ellipse cx="{px + 88}" cy="{py + 163}" rx="78" ry="17" style="fill:none;stroke:{ACCENT};stroke-width:4"/>')
    s.badge(x + 12, TY + 12, i + 1, 22)
    s.t(x + 16, py + PH + 40, a, 27, "bold", "start", INK)
    s.t(x + 16, py + PH + 72, b, 21, "text", "start", INK2, TW_ - 32)
    s.rect(x + 12, py + PH + 88, TW_ - 24, 46, TONE["bad"]["bg"], 12)
    s.t(x + 24, py + PH + 119, "แต่ " + c, 20, "semi", "start", TONE["bad"]["fg"], TW_ - 48)
BY = TY + TH + 16
s.strip(25, BY, W - 50, "เจอลายน้ำ = ทำด้วย AI   ·   ไม่เจอ ≠ ของจริง", fs=28, icon="shield")
s.save(BY + 62 + 12)
