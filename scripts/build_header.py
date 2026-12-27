"""Builds assets/banner.svg and assets/typing.svg. Edit the text below, then run:
    python scripts/build_header.py
Set PROFILE_EMAIL first to include an email address in the banner.
"""
import os
from html import escape
from pathlib import Path

NAME = "Sinnan Hussain"
ROLE = "Software Engineer"
DETAILS = [  # shown one at a time in the banner's moving bar
    ("PHONE", "+92 324 6018002"),
    ("GITHUB", "github.com/khawajasinnan"),
    ("STUDYING", "Software Engineering, COMSATS"),
]
if os.environ.get("PROFILE_EMAIL"):
    DETAILS.insert(0, ("EMAIL", os.environ["PROFILE_EMAIL"]))
TYPED = [
    "Hi there, I'm Sinnan Hussain.",
    "I design product architecture.",
    "I build full-stack web apps.",
    "I build mobile apps with Flutter.",
    "I ship with Docker, Kubernetes and AWS.",
    "I love fixing bugs for hours.",
]

ASSETS = Path(__file__).resolve().parent.parent / "assets"
SANS = "'Segoe UI',-apple-system,BlinkMacSystemFont,'Helvetica Neue',Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
STEP = 4  # seconds each detail stays up


def banner():
    n = len(DETAILS)
    total, share = STEP * n, 100 / n
    slides = "".join(
        f'<g class="slide" style="animation-delay:{i * STEP}s">'
        f'<text x="84" y="257" class="label">{escape(k)}</text>'
        f'<text x="196" y="258" class="value">{escape(v)}</text></g>'
        for i, (k, v) in enumerate(DETAILS))
    # Code window: (indent, [(width, colour)])
    c, t, g = "#d9a07a", "#e9e2da", "#6f7a86"
    rows = [(0, [(54, c), (96, t)]), (22, [(38, c), (70, g), (52, t)]),
            (22, [(120, t), (34, c)]), (44, [(62, g), (88, t)]),
            (44, [(46, c), (104, g)]), (22, [(84, t)]), (0, [(30, c)])]
    code, k = "", 0
    for r, (indent, bars) in enumerate(rows):
        x = 822 + indent
        for w, col in bars:
            code += (f'<rect class="code" style="animation-delay:{k * .22:.2f}s" x="{x}" '
                     f'y="{122 + r * 24}" width="{w}" height="9" rx="4.5" fill="{col}"/>')
            x += w + 10
            k += 1
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 340" width="1200" height="340" role="img" aria-label="{escape(NAME)}, {escape(ROLE)}. {escape('; '.join(v for _, v in DETAILS))}">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#12171e"/><stop offset="1" stop-color="#1d2229"/></linearGradient>
<radialGradient id="glow"><stop offset="0" stop-color="#c08f6c" stop-opacity=".42"/><stop offset="1" stop-color="#c08f6c" stop-opacity="0"/></radialGradient>
<clipPath id="card"><rect width="1200" height="340" rx="18"/></clipPath>
<clipPath id="bar"><rect x="60" y="222" width="620" height="58" rx="12"/></clipPath>
</defs>
<style>
.label{{font:600 14px {SANS};letter-spacing:1.5px;fill:#d9a07a}}
.value{{font:500 22px {SANS};fill:#f4efe9}}
.glow{{animation:drift 14s ease-in-out infinite alternate}}
.slide{{opacity:0;animation:slide {total}s cubic-bezier(.2,.7,.2,1) infinite}}
.timer{{transform-box:fill-box;transform-origin:left;animation:timer {STEP}s linear infinite}}
.code{{transform-box:fill-box;transform-origin:left;animation:code 9s cubic-bezier(.2,.7,.2,1) infinite both}}
.intro{{animation:intro .9s cubic-bezier(.2,.7,.2,1) both}}
@keyframes drift{{to{{transform:translate(-520px,40px)}}}}
@keyframes slide{{0%{{opacity:0;transform:translateY(26px)}}{share * .14:.2f}%{{opacity:1;transform:none}}{share * .88:.2f}%{{opacity:1;transform:none}}{share:.2f}%,100%{{opacity:0;transform:translateY(-26px)}}}}
@keyframes timer{{from{{transform:scaleX(0)}}to{{transform:scaleX(1)}}}}
@keyframes code{{0%{{transform:scaleX(0)}}7%,92%{{transform:scaleX(1);opacity:1}}98%,100%{{transform:scaleX(1);opacity:0}}}}
@keyframes intro{{from{{opacity:0;transform:translateY(16px)}}to{{opacity:1;transform:none}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.slide:first-of-type{{opacity:1}}}}
</style>
<g clip-path="url(#card)">
<rect width="1200" height="340" fill="url(#bg)"/>
<circle class="glow" cx="960" cy="120" r="330" fill="url(#glow)"/>
<g class="intro">
<text x="58" y="124" font-family="{SANS}" font-size="72" font-weight="700" letter-spacing="-1.5" fill="#f4efe9">{escape(NAME)}</text>
<text x="61" y="174" font-family="{SANS}" font-size="28" font-weight="500" fill="#d9a07a">{escape(ROLE)}</text>
</g>
<rect x="60" y="222" width="620" height="58" rx="12" fill="#0b0f14" fill-opacity=".72"/>
<g clip-path="url(#bar)"><g>{slides}</g>
<rect class="timer" x="60" y="277" width="620" height="3" fill="#c08f6c"/></g>
<rect x="790" y="58" width="350" height="238" rx="14" fill="#0b0f14" fill-opacity=".78" stroke="#39414b"/>
<path d="M790 96h350" stroke="#39414b"/>
<circle cx="814" cy="77" r="5" fill="#59636f"/><circle cx="832" cy="77" r="5" fill="#59636f"/><circle cx="850" cy="77" r="5" fill="#59636f"/>
{code}
</g></svg>
'''


def typing():
    cw, x0 = 15, 70  # width of one character, start of the text
    type_s, hold_s, erase_s, gap_s = .06, 1.7, .025, .35
    total = sum(len(s) * (type_s + erase_s) + hold_s + gap_s for s in TYPED)
    now, body, caret = 0.0, "", [(0.0, 0)]
    for i, s in enumerate(TYPED):
        pts = [(0.0, 0)]
        for j in range(1, len(s) + 1):
            now += type_s
            pts.append((now, j))
        now += hold_s
        for j in range(len(s) - 1, -1, -1):
            now += erase_s
            pts.append((now, j))
        now += gap_s
        caret += pts[1:]
        times = ";".join(f"{t / total:.5f}" for t, _ in pts)
        widths = ";".join(str(j * cw) for _, j in pts)
        body += (f'<clipPath id="c{i}"><rect x="{x0}" y="0" height="64" width="{len(s) * cw if i == 0 else 0}">'
                 f'<animate attributeName="width" calcMode="discrete" dur="{total:.3f}s" repeatCount="indefinite" '
                 f'keyTimes="{times}" values="{widths}"/></rect></clipPath>'
                 f'<text x="{x0}" y="41" clip-path="url(#c{i})" textLength="{len(s) * cw}" '
                 f'lengthAdjust="spacingAndGlyphs" xml:space="preserve">{escape(s)}</text>')
    times = ";".join(f"{t / total:.5f}" for t, _ in caret)
    xs = ";".join(str(x0 + j * cw + 3) for _, j in caret)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 64" width="840" height="64" role="img" aria-label="{escape(' '.join(TYPED))}">
<rect width="840" height="64" rx="12" fill="#12171e"/>
<g font-family="{MONO}" font-size="25" font-weight="600" fill="#f4efe9"><text x="32" y="41" fill="#d9a07a">&gt;</text>
{body}</g>
<rect x="{x0}" y="19" width="3" height="28" fill="#d9a07a"><animate attributeName="x" calcMode="discrete" dur="{total:.3f}s" repeatCount="indefinite" keyTimes="{times}" values="{xs}"/></rect>
</svg>
'''


if __name__ == "__main__":
    ASSETS.mkdir(exist_ok=True)
    (ASSETS / "banner.svg").write_text(banner(), encoding="utf-8", newline="\n")
    (ASSETS / "typing.svg").write_text(typing(), encoding="utf-8", newline="\n")
