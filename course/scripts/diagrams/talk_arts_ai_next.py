"""Four frames for the click-through "AI picks the next word" picture (talk card 4).
Usage: python3 scripts/diagrams/talk_arts_ai_next.py courses/talks/images
Numbers are illustrations, as the picture says."""
import sys, os
from talk_svg import tw   # text width with the real fonts
OUT = sys.argv[1]
STEPS = [
    (["ฉันหั่นผักด้วย"], [("มีด", .72), ("กรรไกร", .15), ("เครื่องปั่น", .08), ("มือ", .04), ("ท้องฟ้า", .01)]),
    (["ฉันหั่นผักด้วย", "มีด"], [("ที่", .46), ("เล่มใหม่", .21), ("และ", .14), ("ทุกวัน", .12), ("ท้องฟ้า", .01)]),
    (["ฉันหั่นผักด้วย", "มีด", "ที่"], [("คม", .58), ("แม่ซื้อให้", .17), ("ใหญ่", .12), ("ทื่อ", .09), ("อร่อย", .01)]),
    (["ฉันหั่นผักด้วย", "มีด", "ที่", "คม"], [("มาก", .52), ("กริบ", .20), ("ที่สุด", .15), ("พอดี", .08), ("ช้า", .01)]),
]
W, H = 1100, 400
def frame(k, chips, bars):
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" class="diagram diagram-wide" role="img">'
         f'<title>ขั้นที่ {k+1}: ประโยค {"".join(chips)} แล้ว AI ให้โอกาสคำถัดไป คำที่โอกาสสูงสุดคือ {bars[0][0]}</title>']
    # left: the sentence so far
    o.append(f'<rect x="10" y="10" width="470" height="{H-20}" rx="22" style="fill:var(--tag-concept-bg)"/>')
    o.append('<text x="36" y="56" class="pl-label" style="font-size:26px;fill:var(--tag-concept-fg)">ประโยคตอนนี้</text>')
    x, y = 36, 86
    for i, c in enumerate(chips):
        w = tw(c, 30, "bold") + 30
        if x + w > 456: x, y = 36, y + 64
        new = i == len(chips) - 1 and i > 0
        fill = 'var(--card)'; stroke = 'var(--accent)' if i > 0 else 'var(--tag-concept-dot)'
        o.append(f'<rect x="{x}" y="{y}" width="{w:.0f}" height="52" rx="12" style="fill:{fill};stroke:{stroke};stroke-width:{3 if new else 1.6}"{" class=\"grow-new\"" if new else ""}/>')
        o.append(f'<text x="{x+w/2:.0f}" y="{y+36}" text-anchor="middle" class="pl-label" style="font-size:30px;fill:var(--ink)"{" class=\"grow-new\"" if False else ""}>{c}</text>')
        x += w + 10
    if x + 96 > 456: x, y = 36, y + 64
    o.append(f'<rect x="{x}" y="{y}" width="96" height="52" rx="12" style="fill:none;stroke:var(--accent);stroke-width:2.4;stroke-dasharray:7 6"/>')
    o.append(f'<text x="{x+48}" y="{y+37}" text-anchor="middle" class="pl-label" style="font-size:30px;fill:var(--accent)">?</text>')
    o.append(f'<text x="36" y="{H-88}" class="pl-text" style="font-size:22px;fill:var(--muted)">คำสีส้ม = คำที่ AI เลือกมาแล้ว</text>')
    o.append(f'<text x="36" y="{H-52}" class="pl-text" style="font-size:22px;fill:var(--muted)">ช่อง ? = คำถัดไปที่กำลังทาย</text>')
    # arrow
    o.append('<path d="M490 200 L536 200" style="stroke:var(--accent);stroke-width:4;fill:none"/><path d="M526 190 L538 200 L526 210" style="stroke:var(--accent);stroke-width:4;fill:none;stroke-linejoin:round"/>')
    # right: bars
    o.append(f'<rect x="548" y="10" width="{W-558}" height="{H-20}" rx="22" style="fill:var(--tag-example-bg)"/>')
    o.append('<text x="574" y="56" class="pl-label" style="font-size:26px;fill:var(--tag-example-fg)">โอกาสของคำถัดไป (ตัวอย่าง)</text>')
    top = bars[0][1]
    for i, (name, v) in enumerate(bars):
        yy = 72 + i * 52
        first = i == 0
        o.append(f'<text x="574" y="{yy+32}" class="pl-label" style="font-size:{30 if first else 27}px;fill:{"var(--accent)" if first else "var(--ink)"};font-weight:{700 if first else 500}">{name}</text>')
        bw = max(6, 300 * v / .72)
        o.append(f'<rect x="740" y="{yy+6}" width="{bw:.0f}" height="34" rx="8" style="fill:{"var(--accent)" if first else "var(--tag-concept-dot)"};opacity:{1 if first else .75}"/>')
        o.append(f'<text x="{740+bw+12:.0f}" y="{yy+31}" class="pl-text" style="font-size:24px;fill:var(--ink);font-family:var(--font-mono)">{("%.2f" % v)}</text>')
    o.append(f'<text x="574" y="{H-30}" class="pl-label" style="font-size:24px;fill:var(--tag-example-fg)">เลือก “{bars[0][0]}” แล้วต่อท้ายประโยค</text>')
    o.append('</svg>')
    open(os.path.join(OUT, f't01-next-{k}.svg'), 'w').write('\n'.join(o))
for k, (c, b) in enumerate(STEPS): frame(k, c, b)
print('wrote', len(STEPS), 'frames')
