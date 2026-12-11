"""Title-slide picture and banner art for the talk "อักษรฯ รุ่นไหนก็ใช้ AI ได้" (courses/talks/lesson01-arts-ai.md).

    python3 scripts/diagrams/talk_arts_ai_cover.py courses/talks/images

Writes t01-cover.svg (first projector frame: robot, the four techniques as picture tiles, two people, what to bring)
and t01-hero.svg (the same characters, for the page banner). Characters and icons come from scripts/diagrams/assets.
"""
import base64, os, sys
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else "courses/talks/images"
INK, MUTED, RUST, CARD = "#2a2722", "#6b655c", "#a44f2b", "#ffffff"
HEAD, TEXT = "var(--font-head)", "var(--font-text)"


def img(name, x, y, w, h, align="xMidYMax"):
    data = base64.b64encode(open(os.path.join(HERE, "assets", name + ".png"), "rb").read()).decode()
    return (f'<image x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" preserveAspectRatio="{align} meet" '
            f'href="data:image/png;base64,{data}"/>')


def t(x, y, s, size, weight=600, fill=INK, anchor="middle", font=HEAD):
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{anchor}" '
            f'style="font:{weight} {size}px {font};fill:{fill}">{escape(s)}</text>')


def bubble(x, y, w, h, s, size, tail_x, down=True):
    ty = y + h
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{h / 2:g}" fill="{CARD}" stroke="#e4ddd0" stroke-width="2"/>'
            f'<path d="M{tail_x - 14:g} {ty - 1:g} L{tail_x:g} {ty + 18:g} L{tail_x + 14:g} {ty - 1:g}" fill="{CARD}" stroke="#e4ddd0" stroke-width="2" stroke-linejoin="round"/>'
            f'<rect x="{tail_x - 15:g}" y="{ty - 4:g}" width="30" height="5" fill="{CARD}"/>'
            + t(x + w / 2, y + h / 2 + size * 0.36, s, size))


def save(name, w, h, title, body):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" class="diagram diagram-wide" role="img">'
                f'<title>{escape(title)}</title>\n' + "\n".join(body) + "\n</svg>\n")
    print("wrote", name, w, h)


TILES = [("1", "สั่งให้ชัด", "icon-chat", "#e6eef7"), ("2", "ให้ตัวอย่าง", "icon-notepad", "#faf0d9"),
         ("3", "ให้ดูรูป", "icon-app-photos", "#e3efe6"), ("4", "ให้ช่วยวางแผน", "icon-calendar", "#f8e5dc"),
         ("5", "อ่านเอกสาร", "icon-document", "#e6eef7")]

# ---------------------------------------------------------------- cover (first projector frame)
W, H = 1180, 530
b = ['<defs><linearGradient id="t01cv" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f7e6dc"/>'
     '<stop offset=".5" stop-color="#f5efe4"/><stop offset="1" stop-color="#e6eef7"/></linearGradient></defs>',
     f'<rect x="0" y="0" width="{W}" height="{H}" rx="28" fill="url(#t01cv)"/>']
# date pill
b.append(f'<rect x="345" y="20" width="490" height="46" rx="23" fill="{INK}"/>')
b.append(t(590, 51, "เสาร์ 12 ธันวาคม 2569 · 2 ชั่วโมง · 5 เรื่อง", 21, 600, "#f5f2e9"))
# robot + bubble
b.append(bubble(34, 58, 270, 58, "สวัสดีชาวอักษรฯ!", 26, 150))
b.append(img("ag-robot-mini", 24, 140, 290, 292))
# five picture tiles: three on top, two centred below (the same five as the route map and the summary)
tw, th, gx, gy, x0, y0 = 156, 170, 13, 14, 343, 84
for i, (n, word, icon, tint) in enumerate(TILES):
    row, col = divmod(i, 3)
    x = x0 + col * (tw + gx) + (0 if row == 0 else (tw + gx) / 2)
    y = y0 + row * (th + gy)
    b.append(f'<rect x="{x:g}" y="{y}" width="{tw}" height="{th}" rx="20" fill="{CARD}" stroke="#e4ddd0" stroke-width="2"/>')
    b.append(f'<rect x="{x + 9:g}" y="{y + 9}" width="{tw - 18}" height="104" rx="14" fill="{tint}"/>')
    b.append(img(icon, x + tw / 2 - 42, y + 18, 84, 84, "xMidYMid"))
    b.append(f'<circle cx="{x + 28:g}" cy="{y + 28}" r="16" fill="{RUST}"/>' + t(x + 28, y + 35, n, 20, 700, CARD))
    b.append(t(x + tw / 2, y + 148, word, 23, 600))
# two people + bubble
b.append(bubble(856, 58, 296, 58, "ลองบนมือถือไปพร้อมกัน", 24, 1004))
b.append(img("ag-student-ask", 846, 150, 170, 282))
b.append(img("ai-normal-happy", 996, 150, 170, 282))
# bottom strip
b.append(f'<rect x="24" y="446" width="{W - 48}" height="62" rx="20" fill="{CARD}" stroke="#e4ddd0" stroke-width="2"/>')
b.append(t(W / 2, 487, "เตรียมมือถือ + แอป ChatGPT (บัญชีฟรีใช้ได้) · ไม่เน้นทฤษฎี ทำไปทีละขั้น", 25, 600))
save("t01-cover.svg", W, H,
     "ภาพเปิดการบรรยาย: หุ่นยนต์ทักว่า สวัสดีชาวอักษรฯ ตรงกลางเป็นห้าเรื่องของวันนี้ คือ สั่งให้ชัด ให้ตัวอย่าง ให้ดูรูป ให้ช่วยวางแผน อ่านเอกสาร "
     "ขวาเป็นสองคนถือมือถือ พูดว่า ลองบนมือถือไปพร้อมกัน ด้านล่าง: เตรียมมือถือและแอป ChatGPT บัญชีฟรีใช้ได้ "
     "เสาร์ 12 ธันวาคม 2569 สองชั่วโมง ห้าเรื่อง ลงมือทำบนมือถือ", b)

# ---------------------------------------------------------------- hero (page banner art)
def qr_card(x, y, side, label):
    """A styled QR code of the talk's public address (assets/qr-arts-ai-2026-q.json, level Q, made once with segno
    for https://jakapun-t.github.io/talks/arts-ai-2026.html): round ink dots, rust corner eyes, the robot in the
    middle. Tested with a QR reader after every change (it must still read as that address)."""
    import json
    m = json.load(open(os.path.join(HERE, "assets", "qr-arts-ai-2026-q.json")))
    n = len(m)
    c = side / (n + 2)                       # one module; a 1-module margin inside the white card
    ox, oy = x + c, y + c
    mid, hole = (n - 1) / 2, 4.3             # modules hidden under the robot (level Q repairs them)
    out = [f'<rect x="{x - 12:g}" y="{y - 12:g}" width="{side + 24:g}" height="{side + 62:g}" rx="26" fill="{CARD}" stroke="#e4ddd0" stroke-width="2"/>']
    eyes = [(0, 0), (n - 7, 0), (0, n - 7)]
    dots = []
    for r in range(n):
        for k in range(n):
            if not m[r][k] or any(ex <= k < ex + 7 and ey <= r < ey + 7 for ex, ey in eyes):
                continue
            if (r - mid) ** 2 + (k - mid) ** 2 < hole ** 2:
                continue
            dots.append(f'M{ox + (k + .5) * c - c * .47:.2f} {oy + (r + .5) * c:.2f}a{c * .47:.2f} {c * .47:.2f} 0 1 0 {c * .94:.2f} 0a{c * .47:.2f} {c * .47:.2f} 0 1 0 -{c * .94:.2f} 0z')
    out.append(f'<path d="{"".join(dots)}" fill="{INK}"/>')
    for ex, ey in eyes:                       # corner eyes: a rounded rust ring with an ink centre
        ax, ay = ox + ex * c, oy + ey * c
        out.append(f'<rect x="{ax + c / 2:.2f}" y="{ay + c / 2:.2f}" width="{6 * c:.2f}" height="{6 * c:.2f}" rx="{1.7 * c:.2f}" fill="none" stroke="{RUST}" stroke-width="{c:.2f}"/>')
        out.append(f'<rect x="{ax + 2 * c:.2f}" y="{ay + 2 * c:.2f}" width="{3 * c:.2f}" height="{3 * c:.2f}" rx="{c:.2f}" fill="{INK}"/>')
    cx, cy = ox + n * c / 2, oy + n * c / 2
    out.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{(hole - .35) * c:.2f}" fill="#f7e6dc"/>')
    rw = (hole - .5) * c * 2
    out.append(img("ag-robot-mini", cx - rw / 2, cy - rw / 2 + c * .3, rw, rw, "xMidYMid"))
    out.append(f'<rect x="{x:g}" y="{y + side + 6:g}" width="{side:g}" height="34" rx="17" fill="{RUST}"/>')
    out.append(t(x + side / 2, y + side + 30, label, 19, 600, CARD))
    return "".join(out)


W, H, DY = 520, 508, 178
b = [qr_card(306, 14, 196, "สแกนเปิดหน้านี้"),
     bubble(20, 8 + DY, 250, 54, "สวัสดีชาวอักษรฯ!", 24, 120),
     img("ag-robot-mini", 0, 84 + DY, 240, 246),
     img("ag-student-ask", 226, 100 + DY, 150, 230),
     img("ai-normal-happy", 356, 100 + DY, 150, 230)]
save("t01-hero.svg", W, H, "คิวอาร์โค้ดของหน้านี้ jakapun-t.github.io/talks/arts-ai-2026.html หุ่นยนต์ทักทายว่า สวัสดีชาวอักษรฯ ข้าง ๆ เป็นสองคนถือมือถือ", b)
