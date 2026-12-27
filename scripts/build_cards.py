"""Builds the project cards (assets/projects/*.svg) and assets/footer.svg.
Edit the text below, then run: python scripts/build_cards.py"""
from html import escape
from pathlib import Path

PROJECTS = [  # file name, title, two lines of text, built with
    ("smart-fit", "Smart-Fit", "AI fashion assistant for the Pakistani", "market, with chat and virtual try-on", "Flutter · FastAPI · Supabase"),
    ("appointments", "Appointment Management", "Online appointment booking with a full", "DevOps setup around it", "Express · PostgreSQL · Kubernetes"),
    ("trade-pulse", "Trade-Pulse", "Forex analytics with live rates, price", "forecasts and news sentiment", "Next.js · Express · Prisma"),
    ("hisaab", "Hisaab", "Splits shared expenses and tracks", "who owes what", "Flutter · Dart"),
    ("portfolio", "My Portfolio", "Personal portfolio with an interactive", "3D scene", "React · Three.js · GSAP"),
    ("abu-ul-qasim", "Abu-ul-Qasim", "Website for a blood donation society", "", "React · Express · PostgreSQL"),
]

ASSETS = Path(__file__).resolve().parent.parent / "assets"
SANS = "'Segoe UI',-apple-system,BlinkMacSystemFont,'Helvetica Neue',Arial,sans-serif"
CALM = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


def project(i, title, a, b, tech):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 412 168" width="412" height="168" role="img" aria-label="{escape(f'{title}: {a} {b}. {tech}')}" font-family="{SANS}">
<defs><radialGradient id="g"><stop offset="0" stop-color="#c08f6c" stop-opacity=".34"/><stop offset="1" stop-color="#c08f6c" stop-opacity="0"/></radialGradient>
<clipPath id="c"><rect width="412" height="168" rx="14"/></clipPath></defs>
<style>.g{{animation:breathe 7s ease-in-out {-i * 1.2:.1f}s infinite alternate}}@keyframes breathe{{from{{opacity:.35}}to{{opacity:1}}}}{CALM}</style>
<g clip-path="url(#c)"><rect width="412" height="168" fill="#12171e"/><circle class="g" cx="392" cy="6" r="150" fill="url(#g)"/></g>
<rect x=".5" y=".5" width="411" height="167" rx="13.5" fill="none" stroke="#2f3843"/>
<text x="24" y="43" font-size="21" font-weight="700" fill="#f4efe9">{escape(title)}</text>
<path d="M372 40l12-12m-9 0h9v9" fill="none" stroke="#d9a07a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<text x="24" y="75" font-size="16" fill="#b4bdc7">{escape(a)}</text>
<text x="24" y="98" font-size="16" fill="#b4bdc7">{escape(b)}</text>
<text x="24" y="142" font-size="15" font-weight="600" fill="#d9a07a">{escape(tech)}</text>
</svg>
'''


def footer():
    def wave(y, amp):  # repeats every 420px, so sliding by 420 loops cleanly
        return f"M-420 {y}" + "".join(f"q105 {-amp} 210 0t210 0" for _ in range(3)) + "V120H-420z"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 110" width="840" height="110" role="img" aria-label="Thanks for stopping by">
<defs><clipPath id="c"><rect width="840" height="110" rx="14"/></clipPath></defs>
<style>.w{{animation:slide 14s linear infinite}}.b{{animation-duration:22s;animation-direction:reverse}}@keyframes slide{{to{{transform:translateX(420px)}}}}{CALM}</style>
<g clip-path="url(#c)"><rect width="840" height="110" fill="#12171e"/>
<path class="w b" d="{wave(82, 26)}" fill="#c08f6c" fill-opacity=".22"/>
<path class="w" d="{wave(92, 20)}" fill="#c08f6c" fill-opacity=".4"/></g>
<text x="420" y="46" text-anchor="middle" font-family="{SANS}" font-size="20" font-weight="600" fill="#f4efe9">Thanks for stopping by</text>
</svg>
'''


if __name__ == "__main__":
    (ASSETS / "projects").mkdir(parents=True, exist_ok=True)
    for i, (name, *text) in enumerate(PROJECTS):
        (ASSETS / "projects" / f"{name}.svg").write_text(project(i, *text), encoding="utf-8", newline="\n")
    (ASSETS / "footer.svg").write_text(footer(), encoding="utf-8", newline="\n")
