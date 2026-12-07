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

THEMES = {
    "dark": dict(bg="#0d1117", panel="#161b22", line="#30363d", ink="#e6edf3", dim="#8b949e",
                 accent="#3fc49e", key="#d2a8ff", repo="#58a6ff"),
    "light": dict(bg="#ffffff", panel="#f6f8fa", line="#d0d7de", ink="#1f2328", dim="#59636e",
                  accent="#1a7f64", key="#8250df", repo="#0969da"),
}
LANG = {"Python": "#3572A5", "TypeScript": "#3178c6", "JavaScript": "#f1e05a", "Go": "#00ADD8",
        "Rust": "#dea584", "Java": "#b07219", "C#": "#178600"}
SANS = "Dep,ui-monospace,monospace"
MONO = "Silk,ui-monospace,monospace"
HEAD = "Pixelify,ui-monospace,monospace"


def fonts():
    import base64
    out = []
    for fam, f in [("Pixelify", "pixelify-sans-latin-700-normal.woff2"), ("Silk", "silkscreen-latin-400-normal.woff2"), ("Dep", "departure-mono-latin-400-normal.woff2")]:
        data = base64.b64encode((ASSETS / "fonts" / f).read_bytes()).decode()
        out.append(f"@font-face{{font-family:{fam};src:url(data:font/woff2;base64,{data}) format('woff2')}}")
    return "<style>" + "".join(out) + "</style>"


def notch(x, y, w, h, n=6):
    return (f"M{x + n} {y}H{x + w - n}V{y + n}H{x + w}V{y + h - n}H{x + w - n}V{y + h}H{x + n}V{y + h - n}H{x}V{y + n}H{x + n}Z")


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
        "recent": [(f"{d:%b} {d.day}", n, msg) for d, n, msg in sorted(recent, reverse=True)[:5]],
        "date": now.strftime("%Y-%m-%d"),
        "last": days_ago(now - max(d for d, _, _ in recent)) if recent else "-",
    }


def days_ago(delta):
    d = delta.days
    return "today" if d == 0 else "yesterday" if d == 1 else f"{d} days ago"


def ago(delta):
    m = int(delta.total_seconds() // 60)
    if m < 60:
        return f"{max(m, 1)}m ago"
    if m < 60 * 24:
        return f"{m // 60}h ago"
    return f"{m // 1440}d ago"

def card(T, w, h, title, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}" shape-rendering="crispEdges">
  {fonts()}
  <path d="{notch(6, 6, w - 6, h - 6)}" fill="{T['line']}" opacity=".6"/>
  <path d="{notch(0, 0, w - 6, h - 6)}" fill="{T['line']}"/>
  <path d="{notch(3, 3, w - 12, h - 12, 4)}" fill="{T['bg']}"/>
  <rect x="3" y="9" width="{w - 12}" height="34" fill="{T['panel']}"/>
  <rect x="3" y="43" width="{w - 12}" height="3" fill="{T['line']}"/>
  <rect x="20" y="20" width="10" height="10" fill="{T['line']}"/><rect x="36" y="20" width="10" height="10" fill="{T['line']}"/><rect x="52" y="20" width="10" height="10" fill="{T['line']}"/>
  <text x="76" y="31" font-family="{MONO}" font-size="14" fill="{T['dim']}">{escape(title)}</text>
{body}
</svg>
'''


def portrait(T, x, y, w, h):
    path = ASSETS / "portrait.txt"
    rows = path.read_text(encoding="utf-8").rstrip("\n").split("\n") if path.exists() else None
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{T['panel']}" stroke="{T['line']}"/>']
    if not rows:
        img = ASSETS / "patch.png"
        if img.exists():
            import base64
            data = base64.b64encode(img.read_bytes()).decode()
            out.append(f'<image x="{x + 15}" y="{y + 50}" width="{w - 30}" height="{h - 100}" preserveAspectRatio="xMidYMid meet" href="data:image/png;base64,{data}"/>')
            out.append(f'<text x="{x + w / 2}" y="{y + h - 18}" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{T['dim']}">Patch eats bugs</text>')
        return "\n".join(out)
    lh = (h - 20) / len(rows)
    for i, row in enumerate(rows):
        out.append(f'<text x="{x + 10}" y="{y + 10 + (i + .8) * lh:.1f}" font-family="{MONO}" font-size="{lh * 1.05:.1f}" '
                   f'textLength="{w - 20}" lengthAdjust="spacingAndGlyphs" xml:space="preserve" fill="{T['accent']}">{escape(row)}</text>')
    return "\n".join(out)


def about(m, T):
    total = sum(v for _, v in m["langs"]) or 1
    top = " · ".join(f"{k} {v * 100 // total}%" for k, v in m["langs"][:3])
    rows = [
        ("role", "Technical application support"),
        ("location", "Europe, open to remote"),
        ("languages", "English C1 · German B1 · Ukrainian · Russian"),
        ("support since", "2023"),
        ("repos", f"{m['repos']} public"),
        ("commits", f"{m['commits']} in the last 12 months"),
        ("top code", top),
        ("approach", "logs first, then the fix, then the write-up"),
    ]
    x = 320
    out = [f'<text x="{x}" y="82" font-family="{SANS}" font-size="17" font-weight="600" fill="{T['ink']}">Ivan Sazoniuk</text>',
           f'<text x="{x}" y="104" font-family="{MONO}" font-size="13" fill="{T['dim']}">@systemfailur3</text>',
           f'<line x1="{x}" y1="120" x2="870" y2="120" stroke="{T['line']}"/>']
    for i, (k, v) in enumerate(rows):
        y = 148 + i * 26
        out.append(f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="13" fill="{T['key']}">{escape(k)}</text>'
                   f'<text x="{x + 130}" y="{y}" font-family="{SANS}" font-size="14" fill="{T['ink']}">{escape(v)}</text>')
    out.append(f'<text x="870" y="370" text-anchor="end" font-family="{MONO}" font-size="11" fill="{T['dim']}">updated {m["date"]}</text>')
    return card(T, 900, 390, "about.md", portrait(T, 24, 60, 270, 310) + "\n" + "\n".join(out))


def activity(m, T):
    total = sum(v for _, v in m["langs"]) or 1
    figs = [(str(m["commits"]), "commits, 12 months"), (str(m["repos"]), "public projects"),
            (m["last"], "last commit")]
    out = []
    for i, (big, label) in enumerate(figs):
        x = 28 + i * 290
        out.append(f'<path d="{notch(x, 62, 270, 96, 5)}" fill="{T['line']}"/><path d="{notch(x + 3, 65, 264, 90, 3)}" fill="{T['panel']}"/>'
                   f'<text x="{x + 20}" y="110" font-family="{HEAD}" font-size="44" fill="{T['accent']}">{escape(big)}</text>'
                   f'<text x="{x + 20}" y="138" font-family="{SANS}" font-size="17" fill="{T['dim']}">{escape(label)}</text>')
    out.append(f'<text x="28" y="196" font-family="{HEAD}" font-size="22" fill="{T['ink']}">Recent commits</text>')
    for i, (when, repo, msg) in enumerate(m["recent"][:4]):
        y = 230 + i * 32
        msg = msg if len(msg) <= 24 else msg[:23] + "…"
        out.append(f'<rect x="29" y="{y - 11}" width="10" height="10" fill="none" stroke="{T['dim']}" stroke-width="2"/>'
                   f'<text x="50" y="{y}" font-family="{SANS}" font-size="17" fill="{T['repo']}">{escape(repo)}</text>'
                   f'<text x="204" y="{y}" font-family="{SANS}" font-size="17" fill="{T['ink']}">{escape(msg)}</text>'
                   f'<text x="520" y="{y}" text-anchor="end" font-family="{SANS}" font-size="15" fill="{T['dim']}">{escape(when)}</text>')
    lx, lw = 578, 294
    out.append(f'<line x1="552" y1="176" x2="552" y2="336" stroke="{T['line']}"/>')
    out.append(f'<text x="{lx}" y="196" font-family="{HEAD}" font-size="22" fill="{T['ink']}">Languages</text>')
    out.append(f'<clipPath id="bar"><rect x="{lx}" y="214" width="{lw}" height="12"/></clipPath><g clip-path="url(#bar)">')
    cx = lx
    for k, v in m["langs"]:
        w = v / total * lw
        out.append(f'<rect x="{cx:.1f}" y="214" width="{w + .5:.1f}" height="12" fill="{LANG.get(k, T['dim'])}"/>')
        cx += w
    out.append('</g>')
    for i, (k, v) in enumerate(m["langs"][:3]):
        y = 260 + i * 30
        out.append(f'<rect x="{lx}" y="{y - 12}" width="12" height="12" fill="{LANG.get(k, T['dim'])}"/>'
                   f'<text x="{lx + 20}" y="{y}" font-family="{SANS}" font-size="17" fill="{T['ink']}">{escape(k)}</text>'
                   f'<text x="{lx + lw}" y="{y}" text-anchor="end" font-family="{SANS}" font-size="17" fill="{T['dim']}">{v * 100 / total:.0f}%</text>')
    out.append(f'<text x="872" y="352" text-anchor="end" font-family="{MONO}" font-size="11" fill="{T['dim']}">updated daily · {m["date"]}</text>')
    return card(T, 900, 370, "activity", "\n".join(out))


if __name__ == "__main__":
    m = collect()
    for name, T in THEMES.items():
        (ASSETS / f"stats-{name}.svg").write_text(activity(m, T), encoding="utf-8")
    print(json.dumps({k: v for k, v in m.items() if k != "weeks"}))
