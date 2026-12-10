"""Shared drawing helpers for the talk pictures (courses/talks, scripts/diagrams/talk_arts_ai_*.py).

One infographic family: a cute character or a large icon from assets/ doing the thing, real-looking chat mock-ups,
tinted panels with soft corners, big step badges, thick arrows, and one coloured result strip at the bottom.
Few words: labels of 2-5 words, body text 24px and up at a 1180-wide viewBox (many viewers are older and read on
a phone). All text is Thai and shows in both ไทย and EN modes.

Colours are the page's CSS variables (tokens.css); the SVG is inlined in the page, so they resolve there. Text
uses the page's classes for its font (pl-text = body font, pl-label = heading font) with an inline size and fill.

Text widths are measured with the real fonts (public/courses/_fonts, read with fontTools) when they are there,
so bubbles and chips fit their words; `maxw=` on a text prints a warning when the words are wider than their box.
"""

import base64
import math
import os
import sys
import unicodedata
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")
FONTS = os.path.normpath(os.path.join(HERE, "..", "..", "..", "public", "courses", "_fonts"))
W = 1180

INK, INK2, MUTED, ACCENT = "var(--ink)", "var(--ink-2)", "var(--muted)", "var(--accent)"
CARD, BORDER, CREAM, RULE = "var(--card)", "var(--card-border)", "var(--cream)", "var(--rule)"
TONE = {
    "bad": dict(bg="var(--tag-warning-bg)", fg="var(--tag-warning-fg)", dot="var(--accent)"),
    "good": dict(bg="var(--tag-exercise-bg)", fg="var(--tag-exercise-fg)", dot="var(--tag-exercise-dot)"),
    "blue": dict(bg="var(--tag-concept-bg)", fg="var(--tag-concept-fg)", dot="var(--tag-concept-dot)"),
    "amber": dict(bg="var(--tag-example-bg)", fg="var(--tag-example-fg)", dot="var(--tag-example-dot)"),
    "cream": dict(bg="var(--cream)", fg="var(--ink)", dot="var(--card-border)"),
}
# the colours of the days (the running example), from the palette only: amber, a pale rust pink, green
DAY = {"เหลือง": ("var(--tag-example-dot)", "var(--tag-example-fg)"),
       "ชมพู": ("var(--tag-warning-bg)", "var(--accent)"),
       "เขียว": ("var(--tag-exercise-dot)", "var(--tag-exercise-fg)")}

# kind of text -> (class, weight used for measuring, heading font?)
KIND = {"text": ("pl-text", 400, False), "bold": ("pl-label", 600, True), "semi": ("sw-warn-text", 600, False)}

_faces = {}


def _face(prefix, subset, weight):
    key = (prefix, subset, weight)
    if key not in _faces:
        try:
            from fontTools.ttLib import TTFont
            f = TTFont(os.path.join(FONTS, f"{prefix}-{subset}-{weight}-normal.woff2"))
            _faces[key] = (f.getBestCmap(), f["hmtx"].metrics, f["head"].unitsPerEm)
        except Exception:  # no fontTools, no brotli or no font file: fall back to a rough width
            _faces[key] = None
    return _faces[key]


def tw(s, fs=24, kind="text"):
    """Width of a text in viewBox units."""
    _, weight, head = KIND[kind]
    total = 0.0
    for c in s:
        thai = 0x0E00 <= ord(c) <= 0x0E7F
        face = _face("anuphan" if head or not thai else "sarabun", "thai" if thai else "latin", weight)
        if face and ord(c) in face[0]:
            total += face[1][face[0][ord(c)]][0] / face[2] * fs
        elif unicodedata.category(c) == "Mn":
            pass
        else:
            total += fs * (0.95 if ord(c) > 0x2100 else 0.56)
    return total


def data_uri(name):
    return "data:image/png;base64," + base64.b64encode(open(os.path.join(ASSETS, name + ".png"), "rb").read()).decode()


class Fig:
    def __init__(self, out_dir, name, title, w=W):
        self.dir, self.name, self.title, self.w, self.out = out_dir, name, title, w, []

    def raw(self, s):
        self.out.append(s)

    # ------------------------------------------------------------ text
    def t(self, x, y, s, fs=24, kind="text", anchor="start", fill=None, maxw=None, extra=""):
        cls = KIND[kind][0]
        if maxw is not None and tw(s, fs, kind) > maxw + 0.5:
            print(f"  ! {self.name}: “{s}” is {tw(s, fs, kind):.0f} wide, box {maxw:.0f}", file=sys.stderr)
        st = f"font-size:{fs}px" + (f";fill:{fill}" if fill else "") + (f";{extra}" if extra else "")
        self.out.append(f'<text x="{x:g}" y="{y:g}" class="{cls}" text-anchor="{anchor}" style="{st}">{escape(s)}</text>')

    def lines(self, x, y, rows, fs=24, kind="text", anchor="start", fill=None, lh=None, maxw=None):
        """Several lines; y is the first baseline. Returns the last baseline."""
        lh = lh or fs * 1.5
        for k, row in enumerate(rows):
            self.t(x, y + k * lh, row, fs, kind, anchor, fill, maxw)
        return y + (len(rows) - 1) * lh

    def rich(self, x, y, parts, fs=24, hl_h=None):
        """One line made of (text, kind, fill, highlight tone or None) parts, left edge at x. Returns the right edge."""
        hl_h = hl_h or fs * 1.55
        for s, kind, fill, hl in parts:
            w = tw(s, fs, kind)
            if hl:
                self.rect(x - 6, y - hl_h * 0.76, w + 12, hl_h, TONE[hl]["bg"], 9, TONE[hl]["dot"], 1.4)
            self.t(x, y, s, fs, kind, "start", fill)
            x += w
        return x

    # ------------------------------------------------------------ shapes
    def rect(self, x, y, w, h, fill, rx=14, stroke=None, sw=1.5, extra=""):
        st = f"fill:{fill}" + (f";stroke:{stroke};stroke-width:{sw}" if stroke else "")
        self.out.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx:g}" style="{st}"{extra}/>')

    def circle(self, cx, cy, r, fill, stroke=None, sw=1.5):
        st = f"fill:{fill}" + (f";stroke:{stroke};stroke-width:{sw}" if stroke else "")
        self.out.append(f'<circle cx="{cx:g}" cy="{cy:g}" r="{r:g}" style="{st}"/>')

    def path(self, d, stroke=ACCENT, sw=3, fill="none", dash=None, extra=""):
        st = f"fill:{fill};stroke:{stroke};stroke-width:{sw};stroke-linecap:round;stroke-linejoin:round"
        if dash:
            st += f";stroke-dasharray:{dash}"
        self.out.append(f'<path d="{d}" style="{st}"{extra}/>')

    def line(self, x1, y1, x2, y2, stroke=BORDER, sw=2, dash=None):
        self.path(f"M{x1:g} {y1:g} L{x2:g} {y2:g}", stroke, sw, dash=dash)

    def arrow(self, x1, y1, x2, y2, color=ACCENT, sw=3.4, dash=None, head=14):
        """A thick arrow with a filled head."""
        a = math.atan2(y2 - y1, x2 - x1)
        bx, by = x2 - head * 0.8 * math.cos(a), y2 - head * 0.8 * math.sin(a)
        self.path(f"M{x1:g} {y1:g} L{bx:.1f} {by:.1f}", color, sw, dash=dash)
        p1 = (x2 - head * math.cos(a - 0.5), y2 - head * math.sin(a - 0.5))
        p2 = (x2 - head * math.cos(a + 0.5), y2 - head * math.sin(a + 0.5))
        self.out.append(f'<path d="M{p1[0]:.1f} {p1[1]:.1f} L{x2:g} {y2:g} L{p2[0]:.1f} {p2[1]:.1f} Z" '
                        f'style="fill:{color};stroke:{color};stroke-width:1.5;stroke-linejoin:round"/>')

    def bent(self, x1, y1, cx, cy, x2, y2, color=ACCENT, sw=3.4, dash=None, head=14):
        """A curved arrow through the control point (cx, cy)."""
        a = math.atan2(y2 - cy, x2 - cx)
        bx, by = x2 - head * 0.8 * math.cos(a), y2 - head * 0.8 * math.sin(a)
        self.path(f"M{x1:g} {y1:g} Q{cx:g} {cy:g} {bx:.1f} {by:.1f}", color, sw, dash=dash)
        p1 = (x2 - head * math.cos(a - 0.5), y2 - head * math.sin(a - 0.5))
        p2 = (x2 - head * math.cos(a + 0.5), y2 - head * math.sin(a + 0.5))
        self.out.append(f'<path d="M{p1[0]:.1f} {p1[1]:.1f} L{x2:g} {y2:g} L{p2[0]:.1f} {p2[1]:.1f} Z" '
                        f'style="fill:{color};stroke:{color};stroke-width:1.5;stroke-linejoin:round"/>')

    def panel(self, x, y, w, h, tone, rx=24):
        self.rect(x, y, w, h, TONE[tone]["bg"], rx)

    def card(self, x, y, w, h, rx=16, stroke=BORDER, sw=1.5, shadow=False, fill=CARD):
        ex = ' filter="drop-shadow(0 2px 4px rgba(42,39,34,.10))"' if shadow else ""
        self.rect(x, y, w, h, fill, rx, stroke, sw, ex)

    def bubble(self, x, y, w, h, side=None, pos=40, fill=CARD, stroke=BORDER, sw=1.6, r=20, tl=18, tw_=24, skew=0, shadow=False):
        """A speech bubble; the tail leaves `side` (l, r, t, b) at `pos` along it and leans by `skew`."""
        p = [f"M{x + r:g} {y:g}"]
        if side == "t":
            p += [f"L{x + pos - tw_ / 2:g} {y:g}", f"L{x + pos + skew:g} {y - tl:g}", f"L{x + pos + tw_ / 2:g} {y:g}"]
        p += [f"L{x + w - r:g} {y:g}", f"Q{x + w:g} {y:g} {x + w:g} {y + r:g}"]
        if side == "r":
            p += [f"L{x + w:g} {y + pos - tw_ / 2:g}", f"L{x + w + tl:g} {y + pos + skew:g}", f"L{x + w:g} {y + pos + tw_ / 2:g}"]
        p += [f"L{x + w:g} {y + h - r:g}", f"Q{x + w:g} {y + h:g} {x + w - r:g} {y + h:g}"]
        if side == "b":
            p += [f"L{x + pos + tw_ / 2:g} {y + h:g}", f"L{x + pos + skew:g} {y + h + tl:g}", f"L{x + pos - tw_ / 2:g} {y + h:g}"]
        p += [f"L{x + r:g} {y + h:g}", f"Q{x:g} {y + h:g} {x:g} {y + h - r:g}"]
        if side == "l":
            p += [f"L{x:g} {y + pos + tw_ / 2:g}", f"L{x - tl:g} {y + pos + skew:g}", f"L{x:g} {y + pos - tw_ / 2:g}"]
        p += [f"L{x:g} {y + r:g}", f"Q{x:g} {y:g} {x + r:g} {y:g}", "Z"]
        ex = ' filter="drop-shadow(0 2px 4px rgba(42,39,34,.10))"' if shadow else ""
        self.out.append(f'<path d="{" ".join(p)}" style="fill:{fill};stroke:{stroke};stroke-width:{sw};stroke-linejoin:round"{ex}/>')

    # ------------------------------------------------------------ marks, badges, chips
    def badge(self, cx, cy, k, r=20, fill=ACCENT):
        """A big step number."""
        self.circle(cx, cy, r, fill)
        self.t(cx, cy + r * 0.38, str(k), r * 1.15, "bold", "middle", CARD, extra="font-weight:700")

    def mark(self, cx, cy, ok, r=17):
        """✓ (green) or ✗ (rust) in a filled circle, drawn so it never falls back to another font."""
        self.circle(cx, cy, r, TONE["good" if ok else "bad"]["dot"])
        k = r / 17
        if ok:
            d = f"M{cx - 8 * k:g} {cy + 0.5 * k:g} L{cx - 2.5 * k:g} {cy + 6 * k:g} L{cx + 8 * k:g} {cy - 6 * k:g}"
        else:
            d = f"M{cx - 6 * k:g} {cy - 6 * k:g} L{cx + 6 * k:g} {cy + 6 * k:g} M{cx + 6 * k:g} {cy - 6 * k:g} L{cx - 6 * k:g} {cy + 6 * k:g}"
        self.path(d, CARD, 3.4 * k)

    def head(self, x, y, ok, title, fs=28, maxw=None):
        """A panel heading: the mark, then 2-5 words. y is the text baseline."""
        self.mark(x + 17, y - fs * 0.34, ok)
        self.t(x + 44, y, title, fs, "bold", "start", TONE["good" if ok else "bad"]["fg"], maxw)

    def verdict(self, x, y, w, ok, text, h=56, fs=26):
        """The one result line of a panel: a white pill with the mark and 2-5 words."""
        tone = TONE["good" if ok else "bad"]
        self.rect(x, y, w, h, CARD, h / 2, tone["dot"], 2.2)
        full = 34 + 12 + tw(text, fs, "bold")
        x0 = x + (w - full) / 2
        self.mark(x0 + 17, y + h / 2, ok)
        self.t(x0 + 46, y + h / 2 + fs * 0.35, text, fs, "bold", "start", tone["fg"], w - 46 - 36)

    def strip(self, x, y, w, text, h=62, fs=28, icon=None, tone="amber"):
        """The single coloured result strip at the bottom of a picture."""
        self.rect(x, y, w, h, TONE[tone]["bg"], 18, TONE[tone]["dot"], 1.6)
        full = tw(text, fs, "bold") + (h - 10 + 12 if icon else 0)
        x0 = x + (w - full) / 2
        if icon:
            self.ic(icon, x0 + (h - 10) / 2, y + h / 2, h - 14)
            x0 += h - 10 + 12
        self.t(x0, y + h / 2 + fs * 0.35, text, fs, "bold", "start", INK, w - 40 - (h + 2 if icon else 0))

    def chip(self, x, cy, text, tone="bad", fs=22, h=40, pad=14, kind="semi"):
        """A small label chip with its left edge at x, centred on cy. Returns its right edge."""
        w = tw(text, fs, kind) + 2 * pad
        self.rect(x, cy - h / 2, w, h, TONE[tone]["bg"] if tone != "white" else CARD, h / 2, TONE.get(tone, TONE["bad"])["dot"], 1.6)
        self.t(x + w / 2, cy + fs * 0.35, text, fs, kind, "middle", TONE.get(tone, TONE["bad"])["fg"])
        return x + w

    def cchip(self, cx, cy, text, tone="bad", fs=22, h=40, pad=14, kind="semi"):
        self.chip(cx - (tw(text, fs, kind) + 2 * pad) / 2, cy, text, tone, fs, h, pad, kind)

    def tag(self, cx, y, text, fs=20):
        """A name tag under a character (เรา, ChatGPT)."""
        w = tw(text, fs, "bold") + 24
        self.rect(cx - w / 2, y, w, 32, INK, 16)
        self.t(cx, y + 16 + fs * 0.35, text, fs, "bold", "middle", CARD)

    def swatch(self, cx, cy, colour, r=11):
        fill, stroke = DAY[colour]
        self.circle(cx, cy, r, fill, stroke, 1.6)

    # ------------------------------------------------------------ pictures from assets/
    def pic(self, name, x, y, w, h, align="xMidYMax", opacity=None):
        """A generated picture from assets/ in the box (characters stand on the bottom edge of their box)."""
        op = f' opacity="{opacity}"' if opacity else ""
        self.out.append(f'<image x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" preserveAspectRatio="{align} meet"{op} '
                        f'href="{data_uri(name)}"/>')

    def ic(self, name, cx, cy, size, opacity=None):
        """An icon (assets/icon-<name>.png) centred on (cx, cy)."""
        self.pic("icon-" + name, cx - size / 2, cy - size / 2, size, size, "xMidYMid", opacity)

    # ------------------------------------------------------------ a chat screen
    def window(self, x, y, w, h, title="ChatGPT", bar=46):
        """A chat window like the app's: a white card with a title bar. Returns the y under the bar."""
        self.card(x, y, w, h, 20, shadow=True)
        self.pic("ag-robot-mini", x + 14, y + 6, 34, 34, "xMidYMid")
        self.t(x + 54, y + bar / 2 + 7, title, 20, "bold", "start", INK)
        self.line(x + 1, y + bar, x + w - 1, y + bar, BORDER, 1.5)
        return y + bar

    def said(self, x, y, w, rows, fs=24, who="you", lh=None, pad=16, bold=False, right=None):
        """A chat bubble with its top-left at (x, y): who = you (blue) or bot (amber). Returns its bottom y.
        With right=<x>, the bubble is as wide as its words and ends at that x (a sent message)."""
        lh = lh or fs * 1.42
        kind = "bold" if bold else "text"
        if right is not None:
            w = max(tw(r, fs, kind) for r in rows) + 2 * pad + 4
            x = right - w
        h = len(rows) * lh + 2 * pad - (lh - fs) * 0.55
        tone = TONE["blue" if who == "you" else "amber"]
        self.rect(x, y, w, h, tone["bg"], 18, tone["dot"] if who == "you" else BORDER, 1.3)
        self.lines(x + pad + 2, y + pad + fs * 0.82, rows, fs, kind, "start", INK, lh, w - 2 * pad)
        return y + h

    def save(self, h):
        svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {h:g}" class="diagram diagram-wide" role="img">'
               f'<title>{escape(self.title)}</title>', *self.out, "</svg>"]
        with open(os.path.join(self.dir, self.name + ".svg"), "w", encoding="utf-8") as f:
            f.write("\n".join(svg) + "\n")
        kb = sum(len(s) for s in svg) / 1024
        print("wrote", self.name + ".svg", f"{self.w}x{h:g}", f"{kb:.0f} KB")
