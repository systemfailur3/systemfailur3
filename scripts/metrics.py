"""Build the profile cards in assets/ from the GitHub API.

Runs daily in .github/workflows/metrics.yml. Locally:
    GITHUB_TOKEN=... python scripts/metrics.py
"""
import json
import os
import urllib.request
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path
from xml.sax.saxutils import escape

USER = os.environ.get("GH_USER", "systemfailur3")
ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
API = "https://api.github.com"
SKIP = {USER, f"{USER}.github.io"}

BG, PANEL, LINE = "#1d1730", "#251d3c", "#3a2f5a"
CREAM, DIM = "#f6e7c8", "#a99bbf"
CORAL, AMBER, LILAC, MINT, SKY = "#ff7059", "#ffb454", "#b49cff", "#7fd1b9", "#7ab8ff"
LANG_COLORS = [CORAL, AMBER, LILAC, MINT, SKY, "#f78fb3"]
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"


def get(path):
    out, url = [], f"{API}{path}"
    while url:
        req = urllib.request.Request(url, headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}",
        })
        with urllib.request.urlopen(req, timeout=30) as r:
            data = json.load(r)
            link = r.headers.get("Link", "")
        if not isinstance(data, list):
            return data
        out += data
        url = next((p.split(";")[0].strip(" <>") for p in link.split(",") if 'rel="next"' in p), None)
    return out


def collect():
    names = os.environ.get("REPOS")
    if names:
        repos = [get(f"/repos/{USER}/{n}") for n in names.split(",")]
    else:
        repos = get(f"/users/{USER}/repos?type=owner&per_page=100")
    repos = [r for r in repos if not r["fork"] and not r["private"] and r["name"] not in SKIP]

    langs, weeks, total, recent = Counter(), Counter(), 0, []
    now = datetime.now(timezone.utc)
    since = (now - timedelta(days=365)).strftime("%Y-%m-%dT%H:%M:%SZ")
    for r in repos:
        for k, v in get(f"/repos/{USER}/{r['name']}/languages").items():
            if k not in {"HTML", "CSS", "Shell", "Dockerfile", "Makefile", "Batchfile", "PowerShell"}:
                langs[k] += v
        for c in get(f"/repos/{USER}/{r['name']}/commits?since={since}&per_page=100"):
            if (c.get("author") or {}).get("login") != USER:
                continue
            total += 1
            d = datetime.fromisoformat(c["commit"]["author"]["date"].replace("Z", "+00:00"))
            weeks[(now - d).days // 7] += 1
            recent.append((d, r["name"], c["commit"]["message"].split("\n")[0]))
    return {
        "repos": len(repos),
        "stars": sum(r["stargazers_count"] for r in repos),
        "commits": total,
        "langs": langs.most_common(5),
        "weeks": [weeks.get(i, 0) for i in range(25, -1, -1)],
        "recent": [(ago(now - d), n, msg) for d, n, msg in sorted(recent, reverse=True)[:5]],
        "date": now.strftime("%Y-%m-%d"),
    }


def ago(delta):
    m = int(delta.total_seconds() // 60)
    if m < 60:
        return f"{max(m, 1)}m ago"
    if m < 60 * 24:
        return f"{m // 60}h ago"
    return f"{m // 1440}d ago"


def window(w, h, title, body):
    stripes = "".join(f'<rect x="12" y="{9 + i * 4}" width="{w - 24}" height="1.5" fill="{LINE}"/>' for i in range(4))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}">
  <rect width="{w}" height="{h}" rx="14" fill="{BG}"/>
  <rect x=".75" y=".75" width="{w - 1.5}" height="{h - 1.5}" rx="13.5" fill="none" stroke="{LINE}" stroke-width="1.5"/>
  {stripes}
  <rect x="{w / 2 - len(title) * 4.6 - 14}" y="6" width="{len(title) * 9.2 + 28}" height="20" fill="{BG}"/>
  <text x="{w / 2}" y="21" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{DIM}">{escape(title)}</text>
  <rect x="18" y="8" width="14" height="14" rx="3" fill="{BG}" stroke="{CORAL}" stroke-width="1.5"/>
{body}
</svg>
'''


def portrait(x, y, w, h):
    path = ASSETS / "portrait.txt"
    if path.exists():
        rows = path.read_text(encoding="utf-8").rstrip("\n").split("\n")
    else:
        rows = DUCK_ASCII
    lh = h / len(rows)
    fs = lh * 1.05
    shades = [CORAL, AMBER, CREAM]
    out = [f'<rect x="{x}" y="{y - 8}" width="{w}" height="{h + 16}" rx="10" fill="{PANEL}"/>']
    for i, row in enumerate(rows):
        col = shades[min(2, i * 3 // len(rows))]
        out.append(f'<text x="{x + 10}" y="{y + (i + .8) * lh:.1f}" font-family="{MONO}" font-size="{fs:.1f}" '
                   f'textLength="{w - 20}" lengthAdjust="spacingAndGlyphs" xml:space="preserve" fill="{col}">{escape(row)}</text>')
    return "\n".join(out)


DUCK_ASCII = [
    "                  ",
    "         ____     ",
    "       /    o\\__  ",
    "      |      ___> ",
    "  _    \\    /     ",
    " | \\___/    \\     ",
    " |           |    ",
    "  \\         /     ",
    "   '-.___.-'      ",
    " ~~~~~~~~~~~~~~~~ ",
]


def about(m):
    lang_total = sum(v for _, v in m["langs"]) or 1
    top = " · ".join(f"{k} {v * 100 // lang_total}%" for k, v in m["langs"][:3])
    rows = [
        ("Role", "Technical application support"),
        ("Location", "Europe, open to remote"),
        ("Languages", "English C1 · German B1 · UA · RU"),
        ("Support since", "2023"),
        ("Repos", f"{m['repos']} public · {m['stars']} stars"),
        ("Commits", f"{m['commits']} in the last 12 months"),
        ("Top code", top),
        ("Debugger", "rubber duck, then the logs"),
    ]
    lines = [
        f'<text x="330" y="70" font-family="{MONO}" font-size="20" font-weight="700" fill="{CORAL}">ivan<tspan fill="{CREAM}">@</tspan><tspan fill="{AMBER}">systemfailur3</tspan></text>',
        f'<rect x="330" y="80" width="300" height="2" fill="{LINE}"/>',
    ]
    for i, (k, v) in enumerate(rows):
        y = 112 + i * 27
        lines.append(f'<text x="330" y="{y}" font-family="{MONO}" font-size="15" fill="{LILAC}" font-weight="700">{escape(k)}<tspan fill="{DIM}">:</tspan> '
                     f'<tspan fill="{CREAM}" font-weight="400">{escape(v)}</tspan></text>')
    for i, c in enumerate([CORAL, AMBER, CREAM, MINT, SKY, LILAC, "#f78fb3", PANEL]):
        lines.append(f'<rect x="{330 + i * 30}" y="340" width="26" height="16" rx="3" fill="{c}"/>')
    lines.append(f'<text x="870" y="352" text-anchor="end" font-family="{MONO}" font-size="11" fill="{DIM}">updated {m["date"]}</text>')
    body = portrait(30, 52, 270, 300) + "\n" + "\n".join(lines)
    return window(900, 380, "about.sh", body)


def activity(m):
    x0 = 30
    bars = [f'<text x="{x0}" y="62" font-family="{MONO}" font-size="15" font-weight="700" fill="{CREAM}">$ git log <tspan fill="{DIM}" font-weight="400">--all-repos -5</tspan></text>']
    for i, (when, repo, msg) in enumerate(m["recent"]):
        y = 92 + i * 24
        msg = msg if len(msg) <= 30 else msg[:29] + "…"
        bars.append(f'<text x="{x0}" y="{y}" font-family="{MONO}" font-size="13" fill="{DIM}" xml:space="preserve">{escape(when.rjust(7))}  '
                    f'<tspan fill="{AMBER}">{escape(repo)}</tspan> <tspan fill="{CREAM}">{escape(msg)}</tspan></text>')
    total = sum(v for _, v in m["langs"]) or 1
    lx, ly, lw = 545, 90, 325
    seg, cx = [f'<text x="{lx}" y="62" font-family="{MONO}" font-size="15" font-weight="700" fill="{CREAM}">code by language</text>'], lx
    for i, (k, v) in enumerate(m["langs"]):
        w = v / total * lw
        seg.append(f'<rect x="{cx:.1f}" y="{ly}" width="{max(w - 2, 1):.1f}" height="16" rx="3" fill="{LANG_COLORS[i]}"/>')
        cx += w
        row, col = divmod(i, 2)
        seg.append(f'<rect x="{lx + col * 165}" y="{128 + row * 24}" width="10" height="10" rx="2" fill="{LANG_COLORS[i]}"/>'
                   f'<text x="{lx + col * 165 + 16}" y="{137 + row * 24}" font-family="{MONO}" font-size="13" fill="{CREAM}">{escape(k)} <tspan fill="{DIM}">{v * 100 / total:.0f}%</tspan></text>')
    return window(900, 220, "stats.sh", "\n".join(bars + seg))


if __name__ == "__main__":
    m = collect()
    (ASSETS / "about.svg").write_text(about(m), encoding="utf-8")
    (ASSETS / "stats.svg").write_text(activity(m), encoding="utf-8")
    print(json.dumps({k: v for k, v in m.items() if k != "weeks"}))
