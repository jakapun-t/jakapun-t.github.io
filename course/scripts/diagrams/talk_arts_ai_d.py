"""Infographics for the talk "อักษรฯ รุ่นไหนก็ใช้ AI ได้" (courses/talks/lesson01-arts-ai.md), part D:
t01-fill-in, t01-jobs, t01-photo-uses, t01-safety.

    python3 scripts/diagrams/talk_arts_ai_d.py courses/talks/images

One family with parts A, B and C (helpers in talk_svg.py): the waving robot is ChatGPT, the person with a phone is เรา,
labels are 2-5 words, and one coloured strip at the bottom gives the result. Every text is Thai and shows in both
ไทย and EN modes. Art comes from assets/ (see assets/LICENSES.md).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from talk_svg import ACCENT, BORDER, CARD, INK, INK2, MUTED, TONE, W, Fig, tw  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else "courses/talks/images"


def chiprow(s, cx, cy, texts, tone="white", fs=22, h=40, pad=14, gap=8, maxw=None):
    """Chips side by side, centred on cx."""
    ws = [tw(t_, fs, "semi") + 2 * pad for t_ in texts]
    total = sum(ws) + gap * (len(texts) - 1)
    if maxw and total > maxw:
        print(f"  ! chip row {texts} is {total:.0f} wide, box {maxw:.0f}", file=sys.stderr)
    x = cx - total / 2
    for t_, w in zip(texts, ws):
        s.chip(x, cy, t_, tone, fs, h, pad)
        x += w + gap


def flow(s, cx, y, a, b, fs=22, maxw=None):
    """'a → b' with a drawn arrow, centred on cx (baseline y), so no glyph falls back to another font."""
    wa, wb = tw(a, fs), tw(b, fs)
    total = wa + 14 + 30 + 14 + wb
    if maxw and total > maxw:
        print(f"  ! flow {a}/{b} is {total:.0f} wide, box {maxw:.0f}", file=sys.stderr)
    x = cx - total / 2
    s.t(x, y, a, fs, "text", "start", INK2)
    s.arrow(x + wa + 14, y - fs * 0.34, x + wa + 44, y - fs * 0.34, INK2, 2.6, head=10)
    s.t(x + wa + 58, y, b, fs, "text", "start", INK2)


# ================================================================ t01-fill-in
s = Fig(OUT, "t01-fill-in", "AI เติมรายละเอียดเอง ซ้าย: เราพิมพ์ ช่วยเขียนข้อความชวนคนในรุ่นไปกินข้าว โดยไม่ได้บอกวัน เวลา ที่ไหน "
        "ขวา: ChatGPT ตอบ เจอกันวันเสาร์เที่ยง ที่ร้านเดิมนะ คำว่า วันเสาร์เที่ยง และ ร้านเดิม ไม่ได้มาจากเรา AI เติมเอง "
        "อ่านลื่น ไม่ได้แปลว่าถูก เรื่องสำคัญต้องตรวจก่อนใช้")
LX, LW, RX, RW, PY, PH = 20, 460, 540, 620, 10, 380
s.panel(LX, PY, LW, PH, "blue")
s.panel(RX, PY, RW, PH, "amber")
s.badge(LX + 38, 52, 1, 22, TONE["blue"]["dot"])
s.t(LX + 72, 62, "สิ่งที่เราพิมพ์", 30, "bold", "start", TONE["blue"]["fg"])
s.badge(RX + 38, 52, 2, 22, TONE["amber"]["dot"])
s.t(RX + 72, 62, "สิ่งที่ AI ตอบ", 30, "bold", "start", TONE["amber"]["fg"])
# left: our short request, and what it leaves out
b = s.said(0, 86, 0, ["ช่วยเขียนข้อความชวน", "คนในรุ่นไปกินข้าว"], 25, "you", right=LX + LW - 24)
s.cchip(LX + LW / 2, b + 42, "ไม่ได้บอกวัน เวลา ที่ไหน", "white", 23, 44, 16)
s.pic("ag-student-ask", LX + LW / 2 - 60, 262, 120, 116)
# the arrow from what we typed to the reply
s.arrow(LX + LW + 6, 140, RX - 4, 140, ACCENT, 4, head=16)
# right: the reply, two words are not from us
s.pic("ag-robot-mini", RX + 14, 84, 120, 112)
s.tag(RX + 74, 204, "ChatGPT")
parts = [("เจอกัน", None), ("วันเสาร์เที่ยง", "amber"), (" ที่", None), ("ร้านเดิม", "amber"), ("นะ", None)]
FS = 26
HG = 9  # air around a highlighted word
fullw = sum(tw(p, FS, "bold") + (2 * HG if hl else 0) for p, hl in parts)
BX, BY, BH = RX + 150, 84, 104
BW = fullw + 60
s.bubble(BX, BY, BW, BH, "l", 52, shadow=True)
x = BX + 30
cxs = []
for p, hl in parts:
    w = tw(p, FS, "bold")
    if hl:
        x += HG
        cxs.append(x + w / 2)
        s.rect(x - 6, BY + BH / 2 - 24, w + 12, 48, TONE["amber"]["bg"], 10, ACCENT, 2)
    s.t(x, BY + BH / 2 + FS * 0.35, p, FS, "bold", "start", INK)
    x += w + (HG if hl else 0)
for cx in cxs:
    s.arrow(cx, 236, cx, BY + BH + 6, ACCENT, 3.2, head=12)
    s.cchip(cx, 262, "AI เติมเอง", "bad", 23, 44, 16, "semi")
s.pic("ai-normal-puzzled", RX + RW / 2 - 55, 290, 110, 88)
SY = PY + PH + 14
s.strip(20, SY, W - 40, "อ่านลื่น ไม่ได้แปลว่าถูก · เรื่องสำคัญ ตรวจก่อนใช้", icon="magnifier")
s.save(SY + 62 + 12)


# ================================================================ t01-jobs
s = Fig(OUT, "t01-jobs", "8 งานที่ AI ช่วยได้ 1 แปลภาษา ไทยเป็นอังกฤษ 2 สรุปเรื่องยาว ประกาศยาวให้เหลือ 3 ข้อ 3 ปรับน้ำเสียง จากห้วนเป็นสุภาพ "
        "4 ตรวจและเกลา คำผิด วรรคตอน 5 อธิบายคำใหม่ ด้วยตัวอย่างใกล้ตัว 6 ช่วยคิดไอเดีย ของขวัญ เมนู 7 จัดเป็นตาราง จากโน้ตเป็นตาราง "
        "8 ร่างคำตอบ ตอบรับ ปฏิเสธ AI ช่วยร่างและช่วยคิด คนตรวจครั้งสุดท้ายคือเรา")
JOBS = [("แปลภาษา", ("ไทย", "อังกฤษ"), "app-translate", "blue"),
        ("สรุปเรื่องยาว", ("ประกาศยาว", "3 ข้อ"), "scroll", "amber"),
        ("ปรับน้ำเสียง", ("ห้วน", "สุภาพ"), "smile", "blue"),
        ("ตรวจและเกลา", "คำผิด วรรคตอน", "magnifier", "amber"),
        ("อธิบายคำใหม่", "ด้วยตัวอย่างใกล้ตัว", "owl", "amber"),
        ("ช่วยคิดไอเดีย", "ของขวัญ เมนู", "genie", "blue"),
        ("จัดเป็นตาราง", ("โน้ต", "ตาราง"), "tiles", "amber"),
        ("ร่างคำตอบ", "ตอบรับ ปฏิเสธ", "envelope", "blue")]
TW_, TH, GAP, X0 = 268, 200, 16, 30
for k, (title, sub, icon, tone) in enumerate(JOBS):
    x = X0 + (k % 4) * (TW_ + GAP)
    y = 14 + (k // 4) * (TH + 18)
    cx = x + TW_ / 2
    s.card(x, y, TW_, TH, 22, shadow=True)
    s.rect(x + 12, y + 12, TW_ - 24, 92, TONE[tone]["bg"], 14)
    s.ic(icon, cx, y + 58, 88)
    s.badge(x + 12, y + 12, k + 1, 22)
    s.t(cx, y + 140, title, 28, "bold", "middle", INK, TW_ - 20)
    if isinstance(sub, tuple):
        flow(s, cx, y + 178, sub[0], sub[1], 24, TW_ - 20)
    else:
        s.t(cx, y + 178, sub, 24, "text", "middle", INK2, TW_ - 20)
BY = 14 + 2 * TH + 18 + 14
s.strip(30, BY, W - 60, "AI ช่วยร่างและช่วยคิด · คนตรวจครั้งสุดท้ายคือเรา", icon="pencil")
s.save(BY + 62 + 12)


# ================================================================ t01-photo-uses
s = Fig(OUT, "t01-photo-uses", "แนบรูปให้ AI ดู ทำได้ 3 ขั้น 1 แตะ + 2 ถ่ายหรือเลือกรูป 3 พิมพ์ว่าอยากให้ดูอะไร "
        "แล้วถามได้ 4 แบบ อ่าน ตัวหนังสือเล็ก ลายมือ แปล ฉลาก เมนู ป้าย หา ของชิ้นเล็กในภาพ บอกว่าคืออะไร ของที่ไม่รู้จัก "
        "แนบรูปคือให้ AI ดูสิ่งเดียวกับที่เราเห็น")
s.pic("ag-student-ask", 24, 10, 110, 134)
STEPS = [("แตะ +", None), ("ถ่ายหรือเลือกรูป", "app-photos"), ("พิมพ์ว่าอยากให้ดูอะไร", "pencil")]
SW, SX0, SGAP = 300, 170, 50
for k, (label, icon) in enumerate(STEPS):
    x = SX0 + k * (SW + SGAP)
    cx = x + SW / 2
    s.card(x, 18, SW, 128, 20, shadow=True)
    if icon:
        s.ic(icon, cx, 62, 70)
    else:  # the + button of the chat box
        s.circle(cx, 62, 31, TONE["blue"]["bg"], TONE["blue"]["dot"], 2.4)
        s.path(f"M{cx - 15:g} 62 H{cx + 15:g} M{cx:g} 47 V77", ACCENT, 6)
    s.badge(x + 12, 30, k + 1, 22)
    s.t(cx, 122, label, 25, "bold", "middle", INK, SW - 20)
    if k < 2:
        s.arrow(x + SW + 8, 82, x + SW + SGAP - 8, 82, ACCENT, 4, head=15)
s.t(W / 2, 192, "แล้วถามได้ 4 แบบ", 28, "bold", "middle", ACCENT)
USES = [("อ่าน", "ตัวหนังสือเล็ก ลายมือ", "magnifier", "blue"),
        ("แปล", "ฉลาก เมนู ป้าย", "app-translate", "amber"),
        ("หา", "ของชิ้นเล็กในภาพ", "target", "blue"),
        ("บอกว่าคืออะไร", "ของที่ไม่รู้จัก", "owl", "amber")]
TW_, TH, GAP, TY = 270, 206, 20, 212
for k, (title, sub, icon, tone) in enumerate(USES):
    x = 20 + k * (TW_ + GAP)
    cx = x + TW_ / 2
    s.card(x, TY, TW_, TH, 22, shadow=True)
    s.rect(x + 12, TY + 12, TW_ - 24, 104, TONE[tone]["bg"], 14)
    s.ic(icon, cx, TY + 64, 92)
    s.t(cx, TY + 156, title, 28, "bold", "middle", INK, TW_ - 16)
    s.t(cx, TY + 190, sub, 22, "text", "middle", INK2, TW_ - 16)
BY = TY + TH + 16
s.strip(20, BY, W - 40, "แนบรูป = ให้ AI ดูสิ่งเดียวกับที่เราเห็น", icon="app-photos")
s.save(BY + 62 + 12)


# ================================================================ t01-safety
s = Fig(OUT, "t01-safety", "3 เรื่องที่เราทำเองเสมอ 1 ตรวจก่อนใช้ วัน เวลา ราคา เรื่องยา 2 ไม่ส่งข้อมูลส่วนตัว รหัสผ่าน OTP เลขบัตร "
        "3 รูปและคลิปปลอมได้ ดูลายน้ำ ถามเจ้าตัว AI ช่วยได้มาก สามเรื่องนี้เราทำเองเสมอ")
SAFE = [("ตรวจก่อนใช้", [["วัน", "เวลา", "ราคา", "เรื่องยา"]], ("shield", "magnifier")),
        ("ไม่ส่งข้อมูลส่วนตัว", [["รหัสผ่าน", "OTP"], ["เลขบัตร"]], ("padlock", "noentry")),
        ("รูปและคลิปปลอมได้", [["ดูลายน้ำ"], ["ถามเจ้าตัว"]], ("app-photos", "magnifier"))]
TW_, TH, GAP, TY = 360, 354, 20, 14
for k, (title, rows, (big, small)) in enumerate(SAFE):
    x = 30 + k * (TW_ + GAP)
    cx = x + TW_ / 2
    s.card(x, TY, TW_, TH, 22, shadow=True)
    s.rect(x + 12, TY + 12, TW_ - 24, 158, TONE["bad"]["bg"], 14)
    if small:
        s.ic(big, cx - 12, TY + 88, 124)
        s.ic(small, cx + 56, TY + 122, 78)
    else:
        s.ic(big, cx, TY + 91, 132)
    s.badge(x + 12, TY + 12, k + 1, 24)
    s.t(cx, TY + 220, title, 29, "bold", "middle", INK, TW_ - 20)
    for j, row in enumerate(rows):
        chiprow(s, cx, TY + 266 + j * 50, row, "white", 23, 42, 14, 8, TW_ - 24)
BY = TY + TH + 16
s.strip(30, BY, W - 60, "AI ช่วยได้มาก · สามเรื่องนี้เราทำเองเสมอ", icon="shield")
s.save(BY + 62 + 12)
