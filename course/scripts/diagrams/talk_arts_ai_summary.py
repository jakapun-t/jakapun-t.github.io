"""The take-home infographic of the talk "อักษรฯ รุ่นไหนก็ใช้ AI ได้" (L01-S31): t01-summary.

    python3 scripts/diagrams/talk_arts_ai_summary.py courses/talks/images

Six tiles (five techniques and "fix it"), each a number, an icon, a 2-3 word name and the sentence to type, shown as
a chat bubble. Same family as parts A-C (helpers in talk_svg.py).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from talk_svg import ACCENT, CARD, INK, TONE, W, Fig  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else "courses/talks/images"

TILES = [("1", "สั่งให้ชัด", "target", ["ช่วย[ทำอะไร] จาก[ข้อมูล]", "ขอเป็น[หน้าตาคำตอบ]"]),
         ("2", "ให้ตัวอย่าง", "clipboard", ["ทำตามตัวอย่างนี้:", "[ตัวอย่างหนึ่งอัน]"]),
         ("3", "ให้ดูรูป", "app-photos", ["ในรูปนี้คืออะไร", "ตรงไหนไม่ชัดให้บอก"]),
         ("4", "ให้ช่วยวางแผน", "calendar", ["เป้าหมายคือ… ข้อจำกัดคือ…", "ข้อมูลไม่พอ ให้ถามฉันก่อน"]),
         ("5", "อ่านเอกสาร", "document", ["ค้นเว็บและแนบที่มา (RAG)", "ขอเลขหน้าและข้อความต้นฉบับ"]),
         ("+", "แก้ต่อได้เสมอ", "loop", ["ขอสั้นลง · สุภาพขึ้น", "จัดเป็นข้อ ๆ"])]

s = Fig(OUT, "t01-summary", "ห้าเทคนิคของวันนี้ พร้อมประโยคที่ใช้ได้เลย " +
        " ".join(f"{k} {name}: {' '.join(rows)}" for k, name, _, rows in TILES) +
        " ให้ชัด คำตอบก็ตรง และเราเป็นคนตรวจก่อนใช้")
s.pic("ag-student-happy", 28, 2, 82, 98)
s.bubble(130, 18, 560, 64, "l", 34, shadow=True)
s.t(410, 18 + 32 + 11, "5 เทคนิค พร้อมประโยคที่พิมพ์ได้เลย", 30, "bold", "middle", INK)
TW_, TH, GAP, TY = 366, 184, 16, 112
for i, (k, name, icon, rows) in enumerate(TILES):
    x = 25 + (i % 3) * (TW_ + GAP)
    y = TY + (i // 3) * (TH + GAP)
    last = k == "+"
    s.card(x, y, TW_, TH, 20, shadow=True, fill=TONE["good"]["bg"] if last else CARD)
    s.badge(x + 34, y + 36, k, 22, TONE["good"]["dot"] if last else ACCENT)
    s.t(x + 68, y + 46, name, 28, "bold", "start", INK)
    s.ic(icon, x + TW_ - 44, y + 38, 54)
    s.said(x + 16, y + 74, TW_ - 32, rows, 22, "you", lh=32, pad=14)
BY = TY + 2 * TH + GAP + 16
s.strip(25, BY, W - 50, "ให้ชัด คำตอบก็ตรง และเราเป็นคนตรวจก่อนใช้", fs=27, icon="shield")
s.save(BY + 62 + 12)
