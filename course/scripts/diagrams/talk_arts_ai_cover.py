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
         ("3", "ให้ดูรูป", "icon-app-photos", "#e3efe6"), ("4", "ให้ช่วยคิด", "icon-target", "#f8e5dc")]

# ---------------------------------------------------------------- cover (first projector frame)
W, H = 1180, 530
b = ['<defs><linearGradient id="t01cv" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f7e6dc"/>'
     '<stop offset=".5" stop-color="#f5efe4"/><stop offset="1" stop-color="#e6eef7"/></linearGradient></defs>',
     f'<rect x="0" y="0" width="{W}" height="{H}" rx="28" fill="url(#t01cv)"/>']
# date pill
b.append(f'<rect x="345" y="20" width="490" height="46" rx="23" fill="{INK}"/>')
b.append(t(590, 51, "เสาร์ 12 ธันวาคม 2569 · 2 ชั่วโมง · ลงมือทำ 6 ครั้ง", 21, 600, "#f5f2e9"))
# robot + bubble
b.append(bubble(34, 58, 270, 58, "สวัสดีชาวอักษรฯ!", 26, 150))
b.append(img("ag-robot-mini", 24, 140, 290, 292))
# four picture tiles, 2 x 2
tw, th, gx, gy, x0, y0 = 240, 170, 14, 14, 343, 84
for i, (n, word, icon, tint) in enumerate(TILES):
    x, y = x0 + (i % 2) * (tw + gx), y0 + (i // 2) * (th + gy)
    b.append(f'<rect x="{x}" y="{y}" width="{tw}" height="{th}" rx="22" fill="{CARD}" stroke="#e4ddd0" stroke-width="2"/>')
    b.append(f'<rect x="{x + 10}" y="{y + 10}" width="{tw - 20}" height="104" rx="16" fill="{tint}"/>')
    b.append(img(icon, x + tw / 2 - 46, y + 16, 92, 92, "xMidYMid"))
    b.append(f'<circle cx="{x + 34}" cy="{y + 34}" r="18" fill="{RUST}"/>' + t(x + 34, y + 42, n, 22, 700, CARD))
    b.append(t(x + tw / 2, y + 150, word, 30, 600))
# two people + bubble
b.append(bubble(856, 58, 296, 58, "ลองบนมือถือไปพร้อมกัน", 24, 1004))
b.append(img("ag-student-ask", 846, 150, 170, 282))
b.append(img("ai-normal-happy", 996, 150, 170, 282))
# bottom strip
b.append(f'<rect x="24" y="446" width="{W - 48}" height="62" rx="20" fill="{CARD}" stroke="#e4ddd0" stroke-width="2"/>')
b.append(t(W / 2, 487, "เตรียมมือถือ + แอป ChatGPT (บัญชีฟรีใช้ได้) · ไม่เน้นทฤษฎี ทำไปทีละขั้น", 25, 600))
save("t01-cover.svg", W, H,
     "ภาพเปิดการบรรยาย: หุ่นยนต์ทักว่า สวัสดีชาวอักษรฯ ตรงกลางเป็นสี่เทคนิคของวันนี้ คือ สั่งให้ชัด ให้ตัวอย่าง ให้ดูรูป ให้ช่วยคิด "
     "ขวาเป็นสองคนถือมือถือ พูดว่า ลองบนมือถือไปพร้อมกัน ด้านล่าง: เตรียมมือถือและแอป ChatGPT บัญชีฟรีใช้ได้ "
     "เสาร์ 12 ธันวาคม 2569 สองชั่วโมง ลงมือทำ 6 ครั้ง", b)

# ---------------------------------------------------------------- hero (page banner art)
W, H = 520, 330
b = [bubble(20, 8, 250, 54, "สวัสดีชาวอักษรฯ!", 24, 120),
     img("ag-robot-mini", 0, 84, 240, 246),
     img("ag-student-ask", 226, 100, 150, 230),
     img("ai-normal-happy", 356, 100, 150, 230)]
for i, (n, word, icon, tint) in enumerate(TILES):
    pass
save("t01-hero.svg", W, H, "หุ่นยนต์ทักทายว่า สวัสดีชาวอักษรฯ ข้าง ๆ เป็นสองคนถือมือถือ", b)
