"""Builds assets/stats.svg and assets/languages.svg from the GitHub API.
Runs daily in .github/workflows/profile-stats.yml. Needs GITHUB_TOKEN."""
import json
import os
import urllib.request
from datetime import date
from html import escape
from pathlib import Path

USER = os.environ.get("PROFILE_USER", "khawajasinnan")
ASSETS = Path(__file__).resolve().parent.parent / "assets"
SANS = "'Segoe UI',-apple-system,BlinkMacSystemFont,'Helvetica Neue',Arial,sans-serif"
BG, INK, MUTED, TRACK, ACCENT = "#12171e", "#f4efe9", "#a3adb8", "#262d36", "#c08f6c"
NOT_LANGUAGES = {"CMake", "Makefile", "Dockerfile", "Batchfile", "Procfile"}  # build files

QUERY = """query($login:String!,$after:String){user(login:$login){
 pullRequests{totalCount}
 contributionsCollection{totalCommitContributions
  contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}
 repositories(first:100,after:$after,ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC){
  totalCount pageInfo{hasNextPage endCursor}
  nodes{languages(first:20,orderBy:{field:SIZE,direction:DESC}){edges{size node{name}}}}}}}"""


def fetch():
    repos, after = [], None
    while True:
        req = urllib.request.Request(
            "https://api.github.com/graphql",
            data=json.dumps({"query": QUERY, "variables": {"login": USER, "after": after}}).encode(),
            headers={"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "User-Agent": "profile-stats"})
        with urllib.request.urlopen(req, timeout=30) as r:
            out = json.load(r)
        if out.get("errors") or not (out.get("data") or {}).get("user"):
            raise SystemExit(f"GitHub API error: {out.get('errors')}")
        user = out["data"]["user"]
        repos += user["repositories"]["nodes"]
        page = user["repositories"]["pageInfo"]
        if not page["hasNextPage"]:
            return user, repos
        after = page["endCursor"]


def streaks(days):
    """(current, longest). An empty today does not break the current streak."""
    longest = run = 0
    for d in days:
        run = run + 1 if d else 0
        longest = max(longest, run)
    current = 0
    for d in reversed(days[:-1] if days and not days[-1] else days):
        if not d:
            break
        current += 1
    return current, longest


def card(height, title, label, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 {height}" width="840" height="{height}" '
            f'role="img" aria-label="{escape(label)}" font-family="{SANS}">\n<style>'
            '.col{transform-box:fill-box;transform-origin:bottom;animation:up .7s cubic-bezier(.2,.7,.2,1) both}'
            '.row{transform-box:fill-box;transform-origin:left;animation:right .8s cubic-bezier(.2,.7,.2,1) both}'
            '@keyframes up{from{transform:scaleY(0)}}@keyframes right{from{transform:scaleX(0)}}'
            '@media (prefers-reduced-motion:reduce){*{animation:none!important}}</style>\n'
            f'<rect width="840" height="{height}" rx="14" fill="{BG}"/>\n'
            f'<text x="32" y="44" font-size="19" font-weight="600" fill="{INK}">{escape(title)}</text>\n{body}\n</svg>\n')


def stats_card(user):
    cc = user["contributionsCollection"]
    cal = cc["contributionCalendar"]
    weeks = [w["contributionDays"] for w in cal["weeks"]]
    current, longest = streaks([d["contributionCount"] for w in weeks for d in w])
    tiles = [("Contributions", cal["totalContributions"]), ("Commits", cc["totalCommitContributions"]),
             ("Longest streak", f"{longest} days" if longest != 1 else "1 day"),
             ("Current streak", f"{current} days" if current != 1 else "1 day"),
             ("Pull requests, all time", user["pullRequests"]["totalCount"]),
             ("Public repos", user["repositories"]["totalCount"])]
    body = ""
    for i, (name, value) in enumerate(tiles):
        x, y = 32 + (i % 3) * 264, 92 + (i // 3) * 74
        value = f"{value:,}" if isinstance(value, int) else value
        body += (f'<text x="{x}" y="{y}" font-size="32" font-weight="700" fill="{INK}">{value}</text>'
                 f'<text x="{x}" y="{y + 24}" font-size="15" fill="{MUTED}">{name}</text>\n')
    totals = [sum(d["contributionCount"] for d in w) for w in weeks]
    top, base, height = max(totals + [1]), 330, 82
    slot = 776 / len(weeks)
    body += f'<text x="32" y="232" font-size="15" fill="{MUTED}">Contributions per week, busiest week {top}</text>\n'
    seen, last_x = None, -99
    for i, (w, n) in enumerate(zip(weeks, totals)):
        x = 32 + i * slot
        h = max(3, height * n / top) if n else 2
        body += (f'<rect class="col" style="animation-delay:{i * .012:.2f}s" x="{x:.1f}" y="{base - h:.1f}" '
                 f'width="{slot - 3:.1f}" height="{h:.1f}" rx="{min(3, h / 2):.1f}" fill="{ACCENT if n else TRACK}"/>')
        month = date.fromisoformat(w[0]["date"]).strftime("%b")
        if month != seen and x - last_x > 45 and x < 780:
            body += f'<text x="{x:.1f}" y="352" font-size="13" fill="{MUTED}">{month}</text>'
            last_x = x
        seen = month
    label = "GitHub activity: " + ", ".join(f"{n} {v}" for n, v in tiles)
    return card(372, "GitHub activity, last 12 months", label, body)


def languages_card(repos):
    sizes = {}
    for repo in repos:
        for e in repo["languages"]["edges"]:
            name = e["node"]["name"]
            if name not in NOT_LANGUAGES:
                sizes[name] = sizes.get(name, 0) + e["size"]
    total = sum(sizes.values()) or 1
    ranked = sorted(sizes.items(), key=lambda kv: -kv[1])
    rows = ranked[:7]
    if len(ranked) > 7:
        rows.append(("Other", sum(v for _, v in ranked[7:])))
    top = max([v for _, v in rows] + [1])
    body = ""
    for i, (name, size) in enumerate(rows):
        y, pct = 74 + i * 32, 100 * size / total
        text = f"{pct:.1f}%" if pct >= .1 else "<0.1%"
        body += (f'<text x="32" y="{y + 13}" font-size="16" fill="{INK}">{escape(name)}</text>'
                 f'<rect class="row" style="animation-delay:{i * .07:.2f}s" x="160" y="{y + 1}" width="{max(4, 560 * size / top):.1f}" '
                 f'height="13" rx="4" fill="{MUTED if name == "Other" else ACCENT}"/>'
                 f'<text x="808" y="{y + 13}" text-anchor="end" font-size="16" fill="{INK}">{escape(text)}</text>\n')
    label = "Languages by code size: " + ", ".join(f"{n} {100 * v / total:.1f}%" for n, v in rows)
    return card(90 + len(rows) * 32, "Languages in my public repos, by code size", label, body)


if __name__ == "__main__":
    user, repos = fetch()
    ASSETS.mkdir(exist_ok=True)
    (ASSETS / "stats.svg").write_text(stats_card(user), encoding="utf-8", newline="\n")
    (ASSETS / "languages.svg").write_text(languages_card(repos), encoding="utf-8", newline="\n")
