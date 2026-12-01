#!/usr/bin/env python3
"""Genera dist/stats.svg con datos reales de GitHub (lo ejecuta la Action cada día).

Uso:  GITHUB_TOKEN=... python3 scripts/stats.py raulramalf dist/
      python3 scripts/stats.py --demo dist/   (datos de ejemplo, para probar el diseño)
"""
import json
import os
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from xml.sax.saxutils import escape as e

SANS = "'Segoe UI', Ubuntu, 'Helvetica Neue', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Fira Code', Consolas, 'Ubuntu Mono', Menlo, monospace"
IGNORE = {"Shell", "Makefile", "Dockerfile", "Batchfile", "PowerShell", "Procfile", "Nix", "CMake"}

QUERY = """
query($login: String!) {
  user(login: $login) {
    createdAt
    followers { totalCount }
    repositories(ownerAffiliations: OWNER, privacy: PUBLIC, first: 100, isFork: false) {
      totalCount
      nodes { languages(first: 10, orderBy: {field: SIZE, direction: DESC}) { edges { size node { name color } } } }
    }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalRepositoriesWithContributedCommits
      contributionCalendar { totalContributions weeks { contributionDays { contributionCount date } } }
    }
  }
}"""


def fetch(login, token):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json", "User-Agent": "profile-stats"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if "errors" in data:
        raise SystemExit(f"GraphQL: {data['errors']}")
    return data["data"]["user"]


def summarize(u):
    langs = {}
    for repo in u["repositories"]["nodes"]:
        for edge in repo["languages"]["edges"]:
            n = edge["node"]["name"]
            if n in IGNORE:
                continue
            c = langs.setdefault(n, [0, edge["node"]["color"] or "#8b949e"])
            c[0] += edge["size"]
    total = sum(v[0] for v in langs.values()) or 1
    top = sorted(langs.items(), key=lambda kv: -kv[1][0])[:6]
    top = [(n, v[0] / total * 100, v[1]) for n, v in top]

    cc = u["contributionsCollection"]
    days = [d for w in cc["contributionCalendar"]["weeks"] for d in w["contributionDays"]]
    best = streak = cur = 0
    for d in days:
        streak = streak + 1 if d["contributionCount"] > 0 else 0
        best = max(best, streak)
    for d in reversed(days):
        if d["contributionCount"] > 0:
            cur += 1
        elif cur or d is not days[-1]:
            break
    active = sum(1 for d in days if d["contributionCount"] > 0)
    weeks = cc["contributionCalendar"]["weeks"][-26:]
    last30 = [sum(d["contributionCount"] for d in w["contributionDays"]) for w in weeks]
    return dict(
        contributions=cc["contributionCalendar"]["totalContributions"],
        commits=cc["totalCommitContributions"],
        prs=cc["totalPullRequestContributions"],
        repos=u["repositories"]["totalCount"],
        active_days=active, best_streak=best, current_streak=cur,
        langs=top, last30=last30,
    )


def svg(s):
    W, H = 1200, 330
    tiles = [
        ("Contribuciones", s["contributions"], "último año", "#22d3ee"),
        ("Commits", s["commits"], "último año", "#818cf8"),
        ("Repos públicos", s["repos"], "proyectos propios", "#c084fc"),
        ("Días activos", s["active_days"], f"racha máx. {s['best_streak']} días", "#22c55e"),
    ]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Estadísticas de GitHub">',
         """<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0a0f1f"/><stop offset="1" stop-color="#151a3a"/></linearGradient>
  <linearGradient id="spark" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#22d3ee" stop-opacity=".45"/><stop offset="1" stop-color="#22d3ee" stop-opacity="0"/></linearGradient>
</defs>""",
         f"""<style>
  .sans {{ font-family: {SANS}; }} .mono {{ font-family: {MONO}; }}
  .up {{ animation: up .8s cubic-bezier(.2,.7,.2,1) both; }}
  @keyframes up {{ from {{ opacity: 0; transform: translateY(12px); }} to {{ opacity: 1; transform: none; }} }}
  .grow {{ animation: grow 1.6s cubic-bezier(.2,.7,.2,1) both; transform-box: fill-box; transform-origin: left; }}
  @keyframes grow {{ from {{ transform: scaleX(0); }} }}
  .rise {{ animation: rise 1.2s cubic-bezier(.2,.7,.2,1) both; transform-box: fill-box; transform-origin: bottom; }}
  @keyframes rise {{ from {{ transform: scaleY(0); }} }}
  .draw {{ stroke-dasharray: 1200; stroke-dashoffset: 1200; animation: draw 2.5s ease-out .4s forwards; }}
  @keyframes draw {{ to {{ stroke-dashoffset: 0; }} }}
  .live {{ animation: live 1.6s ease-in-out infinite; }}
  @keyframes live {{ 50% {{ opacity: .25; }} }}
</style>""",
         f'<rect width="{W}" height="{H}" rx="18" fill="url(#bg)"/>',
         f'<text x="32" y="44" class="sans" font-size="18" font-weight="800" fill="#e2e8f0">Actividad en GitHub</text>',
         f'<circle class="live" cx="226" cy="38" r="4" fill="#22c55e"/>',
         f'<text x="238" y="43" class="mono" font-size="12" fill="#64748b">se actualiza cada día · {datetime.now(timezone.utc):%d/%m/%Y}</text>']
    # tiles 2x2
    for i, (label, val, sub, col) in enumerate(tiles):
        x = 32 + (i % 2) * 276
        y = 68 + (i // 2) * 120
        d = 0.1 + i * 0.12
        o.append(f'<g class="up" style="animation-delay:{d:.2f}s">'
                 f'<rect x="{x}" y="{y}" width="260" height="106" rx="14" fill="#0d1326" stroke="#1f2a44" stroke-width="1.5"/>'
                 f'<rect x="{x}" y="{y+18}" width="3" height="40" rx="1.5" fill="{col}"/>'
                 f'<text x="{x+22}" y="{y+32}" class="sans" font-size="13" font-weight="600" fill="#94a3b8">{e(label)}</text>'
                 f'<text x="{x+22}" y="{y+72}" class="sans" font-size="36" font-weight="800" fill="{col}">{val}</text>'
                 f'<text x="{x+22}" y="{y+93}" class="sans" font-size="12" fill="#64748b">{e(sub)}</text></g>')
    # languages
    lx = 600
    o.append(f'<text x="{lx}" y="86" class="sans up" font-size="14" font-weight="700" fill="#e2e8f0">Lenguajes en mis repos</text>')
    x = lx
    o.append(f'<g><clipPath id="lb"><rect x="{lx}" y="98" width="568" height="12" rx="6"/></clipPath><g clip-path="url(#lb)">')
    shown = sum(p for _, p, _ in s["langs"]) or 1
    for n, pct, col in s["langs"]:
        w = 568 * pct / shown
        o.append(f'<rect class="grow" x="{x:.1f}" y="98" width="{w + .6:.1f}" height="12" fill="{col}"/>')
        x += w
    o.append("</g></g>")
    for i, (n, pct, col) in enumerate(s["langs"]):
        cx = lx + (i % 3) * 192
        cy = 138 + (i // 3) * 26
        o.append(f'<g class="up" style="animation-delay:{.5 + i*.08:.2f}s"><circle cx="{cx+6}" cy="{cy-4}" r="5" fill="{col}"/>'
                 f'<text x="{cx+18}" y="{cy}" class="sans" font-size="13" fill="#cbd5e1">{e(n)} <tspan fill="#64748b">{pct:.1f}%</tspan></text></g>')
    # last 30 days bars
    vals = s["last30"] or [0]
    mx = max(vals) or 1
    bx, by, bw, bh = lx, 296, 568, 82
    o.append(f'<text x="{lx}" y="{by-bh-12}" class="sans up" font-size="14" font-weight="700" fill="#e2e8f0">Contribuciones por semana · últimos 6 meses</text>')
    step = bw / len(vals)
    for i, v in enumerate(vals):
        h = max(2, v / mx * bh)
        col = "#22d3ee" if v else "#1e293b"
        o.append(f'<rect class="rise" style="animation-delay:{.6 + i*.03:.3f}s" x="{bx + i*step + 1:.1f}" y="{by-h:.1f}" width="{step-3:.1f}" height="{h:.1f}" rx="2" fill="{col}" fill-opacity="{.35 + .65*(v/mx):.2f}"/>')
    o.append("</svg>")
    return "\n".join(o)


def main():
    args = sys.argv[1:]
    if args and args[0] == "--demo":
        import random
        random.seed(4)
        s = dict(contributions=412, commits=355, prs=6, repos=11, active_days=118, best_streak=14, current_streak=3,
                 langs=[("JavaScript", 31.2, "#f1e05a"), ("PHP", 22.4, "#4F5D95"), ("C", 14.1, "#555555"),
                        ("Java", 11.8, "#b07219"), ("Vue", 8.3, "#41b883"), ("Python", 5.2, "#3572A5")],
                 last30=[random.choice([0, 0, 1, 2, 4, 6, 9]) for _ in range(30)])
        out = Path(args[1] if len(args) > 1 else "dist")
    else:
        login = args[0] if args else os.environ.get("GITHUB_REPOSITORY_OWNER", "raulramalf")
        out = Path(args[1] if len(args) > 1 else "dist")
        s = summarize(fetch(login, os.environ["GITHUB_TOKEN"]))
    out.mkdir(parents=True, exist_ok=True)
    (out / "stats.svg").write_text(svg(s), encoding="utf-8")
    print("✓", out / "stats.svg", {k: v for k, v in s.items() if k not in ("langs", "last30")})


if __name__ == "__main__":
    main()
