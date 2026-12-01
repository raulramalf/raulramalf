#!/usr/bin/env python3
"""Genera los SVG animados del perfil (assets/). Sin dependencias.

Uso:  python3 scripts/build_assets.py
Edita los datos de PROJECTS / TIMELINE / VALUE / MARQUEE y vuelve a ejecutarlo.
"""
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"

SANS = "'Segoe UI', Ubuntu, 'Helvetica Neue', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Fira Code', Consolas, 'Ubuntu Mono', Menlo, monospace"
BG, PANEL, BORDER = "#0a0f1f", "#0d1326", "#1f2a44"
TEXT, MUTED, DIM = "#e2e8f0", "#94a3b8", "#64748b"
CYAN, INDIGO, VIOLET, GREEN, PINK, ORANGE = "#22d3ee", "#818cf8", "#c084fc", "#22c55e", "#f472b6", "#fb923c"


def e(s):
    return escape(str(s))


def text_w(s, size, mono=False):
    """Ancho aproximado del texto en px (para chips y centrados)."""
    k = 0.61 if mono else 0.56
    narrow = sum(1 for c in s if c in "iIl.,:;·|!'() ")
    return (len(s) - narrow * 0.45) * size * k


def wrap(s, n):
    lines, cur = [], ""
    for w in s.split():
        if len(cur) + len(w) + 1 > n and cur:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    if cur:
        lines.append(cur)
    return lines


COMMON_CSS = f"""
    .sans {{ font-family: {SANS}; }}
    .mono {{ font-family: {MONO}; }}
    .up {{ animation: up .8s cubic-bezier(.2,.7,.2,1) both; }}
    @keyframes up {{ from {{ opacity: 0; transform: translateY(12px); }} to {{ opacity: 1; transform: none; }} }}
    .pulse {{ animation: pulse 2s ease-out infinite; transform-box: fill-box; transform-origin: center; }}
    @keyframes pulse {{ 0% {{ transform: scale(1); opacity: .7; }} 100% {{ transform: scale(3); opacity: 0; }} }}
"""


def write(name, svg):
    p = OUT / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(svg, encoding="utf-8")
    print("✓", p.relative_to(ROOT))


# ───────────────────────────── Proyectos ─────────────────────────────
PROJECTS = [
    dict(slug="browseme", mono="BM", accent=CYAN, accent2=INDIGO, title="BrowseMe",
         tag="Open source · Demo online",
         desc="Auditoría SEO para pymes explicada en lenguaje sencillo. Reglas deterministas detectan; una IA local (Ollama) solo explica y prioriza lo verificado.",
         facts=["37 reglas SEO", "Arquitectura hexagonal", "Anti-SSRF + ArchUnit"],
         stack=["Java 25", "Spring Boot 4", "Spring AI", "React 19", "PostgreSQL", "Docker"],
         cta="Ver demo →"),
    dict(slug="makeup", mono="MY", accent=PINK, accent2=VIOLET, title="Makeup by Yona",
         tag="Cliente real · En producción · Equipo",
         desc="Web profesional para una maquilladora en Ibiza: citas, reseñas y venta de cursos online con pago Stripe y acceso con caducidad.",
         facts=["Webhooks Stripe idempotentes", "API REST + SPA", "Tests de backend"],
         stack=["Laravel 13", "Angular 21", "TypeScript", "Tailwind 4", "MySQL", "Stripe"],
         cta="Ver web →"),
    dict(slug="selecto", mono="SA", accent=GREEN, accent2=CYAN, title="Selecto Asesores",
         tag="Plataforma para asesoría",
         desc="Web pública, área de cliente y panel del asesor con roles. KPIs con Chart.js y un flujo n8n que propone noticias fiscales para aprobar.",
         facts=["2FA con TOTP", "3 áreas con permisos", "Automatización n8n"],
         stack=["Laravel 12", "Vue 3", "Inertia", "PostgreSQL", "Redis", "Docker"],
         cta="Ver código →"),
    dict(slug="metodoesn", mono="ME", accent=GREEN, accent2=CYAN, title="Método ESN",
         tag="Web para cliente · Multilingüe",
         desc="Web y catálogo de servicios para un centro de entrenamiento, salud y nutrición, en tres idiomas, sin frameworks y con citas enlazadas a Doctoralia.",
         facts=["CSRF + honeypot + PDO", "i18n ES · EN · DE", "RGPD y cookies"],
         stack=["PHP 8", "SQLite", "CSS3", "JavaScript"],
         cta="Ver código →"),
    dict(slug="lily", mono="LY", accent=VIOLET, accent2=PINK, title="Lily OS",
         tag="Sistema operativo · En desarrollo",
         desc="SO ligero en español sobre Arch Linux (Wayland) con escritorio propio en Qt Quick. Una sola ISO que se ajusta sola a cada equipo.",
         facts=["~650 MB RAM en reposo", "~150 tests en QEMU", "Herramientas en C"],
         stack=["C", "Qt 6 / QML", "Arch Linux", "systemd", "GitHub Actions"],
         cta="Ver web →"),
    dict(slug="dungeons", mono="DD", accent=ORANGE, accent2=PINK, title="Dungeons for Dummies",
         tag="Demo online",
         desc="Compañero web para D&D 5.5e en español: fichas con exportación a PDF, campañas con calendario, bestiario, taberna social y reto diario.",
         facts=["Carga diferida de three.js", "Vídeos 35 MB → 3 MB", "Deploy en Vercel"],
         stack=["Laravel 13", "PHP 8.5", "MySQL", "Vite", "JavaScript"],
         cta="Ver demo →"),
]


def project_card(p):
    W, H = 600, 280
    a, a2 = p["accent"], p["accent2"]
    lines = wrap(p["desc"], 70)[:3]
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{e(p["title"])}">',
           f"""<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{PANEL}"/><stop offset="1" stop-color="#121735"/></linearGradient>
  <linearGradient id="ac" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{a2}"/></linearGradient>
  <linearGradient id="sh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".07"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{a}" stop-opacity=".22"/><stop offset="1" stop-color="{a}" stop-opacity="0"/></radialGradient>
  <clipPath id="c"><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18"/></clipPath>
</defs>
<style>{COMMON_CSS}
  .run {{ animation: run 7s linear infinite; }}
  @keyframes run {{ to {{ stroke-dashoffset: -1000; }} }}
  .shine {{ animation: shine 6s ease-in-out infinite; }}
  @keyframes shine {{ 0%,55% {{ transform: translateX(-260px) skewX(-20deg); }} 100% {{ transform: translateX({W+60}px) skewX(-20deg); }} }}
  .float {{ animation: float 6s ease-in-out infinite alternate; }}
  @keyframes float {{ to {{ transform: translate(-40px, 30px); }} }}
  .nudge {{ animation: nudge 1.6s ease-in-out infinite; }}
  @keyframes nudge {{ 50% {{ transform: translateX(5px); }} }}
  .d1 {{ animation-delay: .05s; }} .d2 {{ animation-delay: .2s; }} .d3 {{ animation-delay: .35s; }} .d4 {{ animation-delay: .5s; }} .d5 {{ animation-delay: .65s; }}
</style>
<g clip-path="url(#c)">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <circle class="float" cx="{W-60}" cy="40" r="170" fill="url(#glow)"/>
  <rect class="shine" x="0" y="-20" width="140" height="{H+40}" fill="url(#sh)"/>
</g>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="none" stroke="{BORDER}" stroke-width="1.5"/>
<rect class="run" x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="none" stroke="url(#ac)" stroke-width="2" pathLength="1000" stroke-dasharray="140 860" stroke-linecap="round"/>
"""]
    # cabecera
    out.append(f'<g class="up d1"><rect x="28" y="28" width="56" height="56" rx="14" fill="url(#ac)"/>'
               f'<text x="56" y="64" text-anchor="middle" class="sans" font-size="21" font-weight="800" fill="#0a0f1f">{e(p["mono"])}</text></g>')
    out.append(f'<text x="100" y="54" class="sans up d1" font-size="25" font-weight="800" fill="{TEXT}">{e(p["title"])}</text>')
    tw = text_w(p["tag"], 12.8) + 28
    out.append(f'<g class="up d2"><rect x="100" y="64" width="{tw:.0f}" height="22" rx="11" fill="{a}" fill-opacity=".12" stroke="{a}" stroke-opacity=".45"/>'
               f'<circle cx="112" cy="75" r="3.5" fill="{a}"/><circle class="pulse" cx="112" cy="75" r="3.5" fill="{a}"/>'
               f'<text x="121" y="79.5" class="sans" font-size="12" font-weight="600" fill="{a}">{e(p["tag"])}</text></g>')
    # descripción
    for i, ln in enumerate(lines):
        out.append(f'<text x="28" y="{122 + i*22}" class="sans up d3" font-size="15" fill="{MUTED}">{e(ln)}</text>')
    # datos destacados
    x, y = 28, 122 + len(lines) * 22 + 16
    out.append('<g class="up d4">')
    for f in p["facts"]:
        w = text_w(f, 14.2) + 26
        out.append(f'<g><path d="M{x+4} {y-4} l4 4 l8 -9" fill="none" stroke="{a}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'
                   f'<text x="{x+20}" y="{y+1}" class="sans" font-size="13" font-weight="600" fill="{TEXT}">{e(f)}</text></g>')
        x += w + 8
    out.append("</g>")
    # stack + CTA
    x, y = 28, H - 50
    out.append('<g class="up d5">')
    for s in p["stack"]:
        w = text_w(s, 12, mono=True) + 18
        if x + w > W - 120:
            break
        out.append(f'<rect x="{x}" y="{y}" width="{w:.0f}" height="24" rx="6" fill="#1e293b" fill-opacity=".8" stroke="#334155"/>'
                   f'<text x="{x + w/2:.0f}" y="{y+16}" text-anchor="middle" class="mono" font-size="12" fill="#cbd5e1">{e(s)}</text>')
        x += w + 7
    out.append(f'<text class="sans nudge" x="{W-28}" y="{y+17}" text-anchor="end" font-size="14" font-weight="700" fill="{a}">{e(p["cta"])}</text>')
    out.append("</g></svg>")
    return "\n".join(out)


# ───────────────────────────── Qué aporto ─────────────────────────────
VALUE = [
    dict(title="Backend & ERP", accent=VIOLET, icon="db",
         items=["Módulos de Odoo a medida en Python", "Vistas e informes XML / QWeb", "Integración de APIs externas", "PostgreSQL: integridad y rendimiento"]),
    dict(title="Full-Stack Web", accent=CYAN, icon="web",
         items=["Java + Spring Boot · Laravel · Node", "React · Vue · Angular · TypeScript", "APIs REST, auth, pagos con Stripe", "Docker, CI y despliegue"]),
    dict(title="Automatización + IA", accent=GREEN, icon="flow",
         items=["Flujos con n8n y Make", "Formularios → CRM → BD → mensajería", "LLMs locales con Ollama / Spring AI", "Menos trabajo manual, más negocio"]),
]


def icon(kind, cx, cy, a):
    if kind == "db":
        return f"""<g transform="translate({cx-22},{cy-26})" fill="none" stroke="{a}" stroke-width="2.4">
  <ellipse cx="22" cy="8" rx="20" ry="7"/>
  <path d="M2 8v36c0 4 9 7 20 7s20-3 20-7V8"/>
  <path d="M2 20c0 4 9 7 20 7s20-3 20-7M2 32c0 4 9 7 20 7s20-3 20-7"/>
  <ellipse cx="22" cy="8" rx="20" ry="7" fill="{a}" fill-opacity=".25" class="blinkA"/>
  <circle cx="22" cy="8" r="3" fill="{a}" stroke="none"><animate attributeName="cy" values="8;44;8" dur="2.6s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;.2;1" dur="2.6s" repeatCount="indefinite"/></circle>
</g>"""
    if kind == "web":
        bars = "".join(
            f'<rect x="8" y="{20+i*9}" width="{w}" height="4" rx="2" fill="{a}" fill-opacity="{o}" class="grow" style="animation-delay:{i*.35}s"/>'
            for i, (w, o) in enumerate([(30, .9), (40, .6), (22, .6)]))
        return f"""<g transform="translate({cx-28},{cy-24})">
  <rect x="0" y="0" width="56" height="48" rx="7" fill="none" stroke="{a}" stroke-width="2.4"/>
  <path d="M0 11h56" stroke="{a}" stroke-width="2.4"/>
  <circle cx="7" cy="5.5" r="1.8" fill="{a}"/><circle cx="13" cy="5.5" r="1.8" fill="{a}"/><circle cx="19" cy="5.5" r="1.8" fill="{a}"/>
  {bars}
</g>"""
    # flow
    path = "M-26 14 C-10 -16 10 -16 26 14"
    return f"""<g transform="translate({cx},{cy})">
  <path id="fl" d="{path}" fill="none" stroke="{a}" stroke-opacity=".45" stroke-width="2" stroke-dasharray="4 4"/>
  <path d="M-26 14 H26" fill="none" stroke="{a}" stroke-opacity=".45" stroke-width="2" stroke-dasharray="4 4"/>
  <circle cx="-26" cy="14" r="9" fill="{PANEL}" stroke="{a}" stroke-width="2.4"/>
  <circle cx="26" cy="14" r="9" fill="{PANEL}" stroke="{a}" stroke-width="2.4"/>
  <circle cx="0" cy="-8" r="9" fill="{a}" fill-opacity=".25" stroke="{a}" stroke-width="2.4"/>
  <circle r="3.2" fill="{a}"><animateMotion dur="2.4s" repeatCount="indefinite" path="{path}"/></circle>
  <circle r="3.2" fill="{a}"><animateMotion dur="2.4s" begin="1.2s" repeatCount="indefinite" path="M26 14 H-26"/></circle>
</g>"""


def value_svg():
    W, H, cw, gap = 1200, 300, 368, 42
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Qué aporto">',
           f"""<defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#101633"/><stop offset="1" stop-color="{PANEL}"/></linearGradient></defs>
<style>{COMMON_CSS}
  .grow {{ animation: grow 3s ease-in-out infinite; transform-box: fill-box; transform-origin: left; }}
  @keyframes grow {{ 0% {{ transform: scaleX(0); }} 40%,80% {{ transform: scaleX(1); }} 100% {{ transform: scaleX(0); }} }}
  .blinkA {{ animation: bl 2.6s ease-in-out infinite; }}
  @keyframes bl {{ 50% {{ fill-opacity: 0; }} }}
  .bar {{ animation: bar 2.2s ease-out both; transform-box: fill-box; transform-origin: left; }}
  @keyframes bar {{ from {{ transform: scaleX(0); }} }}
</style>"""]
    for i, v in enumerate(VALUE):
        x = i * (cw + gap) + 6
        a = v["accent"]
        d = i * 0.18
        out.append(f'<g class="up" style="animation-delay:{d}s">')
        out.append(f'<rect x="{x}" y="6" width="{cw}" height="{H-12}" rx="18" fill="url(#bg)" stroke="{BORDER}" stroke-width="1.5"/>')
        out.append(f'<rect class="bar" style="animation-delay:{d+.3}s" x="{x+24}" y="6" width="{cw-48}" height="3" rx="1.5" fill="{a}"/>')
        out.append(f'<circle cx="{x+60}" cy="68" r="38" fill="{a}" fill-opacity=".08"/>')
        out.append(icon(v["icon"], x + 60, 68, a))
        out.append(f'<text x="{x+116}" y="64" class="sans" font-size="22" font-weight="800" fill="{TEXT}">{e(v["title"])}</text>')
        out.append(f'<text x="{x+116}" y="88" class="mono" font-size="12" fill="{a}">0{i+1} / 03</text>')
        for j, it in enumerate(v["items"]):
            y = 146 + j * 34
            out.append(f'<g class="up" style="animation-delay:{d+.4+j*.12:.2f}s"><path d="M{x+28} {y-5} l4 4 l8 -9" fill="none" stroke="{a}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'
                       f'<text x="{x+48}" y="{y}" class="sans" font-size="15" fill="#cbd5e1">{e(it)}</text></g>')
        out.append("</g>")
    out.append("</svg>")
    return "\n".join(out)


# ───────────────────────────── Trayectoria ─────────────────────────────
TIMELINE = [
    ("2022", "Grado Medio SMR", "Sistemas y redes · CESUR", DIM),
    ("2024", "Soporte IT", "MPE · equipos y software", DIM),
    ("2024", "Empiezo DAW", "Grado Superior · CESUR", INDIGO),
    ("2025", "Desarrollador Web", "CodeArts · React, PHP, Docker", CYAN),
    ("2026", "Desarrollador Backend", "Ingetexia · Odoo, Python, SQL", VIOLET),
    ("2026", "Titulado en DAW", "Técnico Superior · junio", INDIGO),
    ("HOY", "Open to work", "Sevilla · remoto", GREEN),
]


def timeline_svg():
    W, H, y0, x0, x1 = 1200, 290, 150, 90, 1110
    n = len(TIMELINE)
    step = (x1 - x0) / (n - 1)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Trayectoria">',
           f"""<defs>
  <linearGradient id="ln" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#334155"/><stop offset=".4" stop-color="{CYAN}"/><stop offset=".75" stop-color="{VIOLET}"/><stop offset="1" stop-color="{GREEN}"/></linearGradient>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{BG}"/><stop offset="1" stop-color="#151a3a"/></linearGradient>
</defs>
<style>{COMMON_CSS}
  .draw {{ stroke-dasharray: 1100; stroke-dashoffset: 1100; animation: draw 2.4s ease-out forwards; }}
  @keyframes draw {{ to {{ stroke-dashoffset: 0; }} }}
  .pop {{ animation: pop .5s cubic-bezier(.3,1.6,.5,1) both; transform-box: fill-box; transform-origin: center; }}
  @keyframes pop {{ from {{ transform: scale(0); }} }}
  .comet {{ animation: comet 4.5s linear 2.6s infinite; opacity: 0; }}
  @keyframes comet {{ 0% {{ transform: translateX(0); opacity: 0; }} 10% {{ opacity: 1; }} 90% {{ opacity: 1; }} 100% {{ transform: translateX({x1-x0}px); opacity: 0; }} }}
</style>
<rect width="{W}" height="{H}" rx="18" fill="url(#bg)"/>
<path d="M{x0} {y0}H{x1}" stroke="#1e293b" stroke-width="4" stroke-linecap="round"/>
<path class="draw" d="M{x0} {y0}H{x1}" stroke="url(#ln)" stroke-width="4" stroke-linecap="round"/>
<circle class="comet" cx="{x0}" cy="{y0}" r="5" fill="#fff" style="filter: drop-shadow(0 0 6px {CYAN})"/>"""]
    for i, (yr, title, sub, col) in enumerate(TIMELINE):
        x = x0 + i * step
        d = 0.25 + i * (2.2 / n)
        top = i % 2 == 0
        last = i == n - 1
        ty = y0 - 78 if top else y0 + 46
        out.append(f'<g class="up" style="animation-delay:{d:.2f}s">')
        out.append(f'<path d="M{x:.0f} {y0 + (-14 if top else 14)}V{y0 + (-30 if top else 30)}" stroke="{col}" stroke-opacity=".5" stroke-width="1.5" stroke-dasharray="3 3"/>')
        out.append(f'<text x="{x:.0f}" y="{ty}" text-anchor="middle" class="mono" font-size="13" font-weight="700" fill="{col}">{yr}</text>')
        out.append(f'<text x="{x:.0f}" y="{ty+21}" text-anchor="middle" class="sans" font-size="15.5" font-weight="700" fill="{TEXT}">{e(title)}</text>')
        out.append(f'<text x="{x:.0f}" y="{ty+40}" text-anchor="middle" class="sans" font-size="12" fill="{MUTED}">{e(sub)}</text>')
        out.append("</g>")
        out.append(f'<g class="pop" style="animation-delay:{d:.2f}s">')
        if last:
            out.append(f'<circle class="pulse" cx="{x:.0f}" cy="{y0}" r="9" fill="{GREEN}"/>')
            out.append(f'<circle class="pulse" style="animation-delay:1s" cx="{x:.0f}" cy="{y0}" r="9" fill="{GREEN}"/>')
        out.append(f'<circle cx="{x:.0f}" cy="{y0}" r="{10 if last else 8}" fill="{BG}" stroke="{col}" stroke-width="3"/>')
        out.append(f'<circle cx="{x:.0f}" cy="{y0}" r="{4.5 if last else 3.5}" fill="{col}"/>')
        out.append("</g>")
    out.append("</svg>")
    return "\n".join(out)


# ───────────────────────────── Cinta de tecnologías ─────────────────────────────
MARQUEE = [
    ["Python", "Odoo", "Java", "Spring Boot", "Spring AI", "PHP", "Laravel", "Symfony", "Node.js", "Express", "PostgreSQL", "MySQL", "MongoDB", "Redis", "Docker"],
    ["React", "TypeScript", "Vue", "Angular", "Next.js", "Astro", "Tailwind CSS", "n8n", "Make", "Ollama", "Stripe", "Git", "GitHub Actions", "Linux", "Postman", "Jira · Scrum"],
]
DOTS = [CYAN, INDIGO, VIOLET, GREEN, PINK, ORANGE]


def marquee_svg():
    W, H = 1200, 120
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Tecnologías">',
           f"""<defs>
  <linearGradient id="fade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".08" stop-color="#fff"/><stop offset=".92" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <mask id="m"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask>
</defs>"""]
    css, rows = [], []
    for r, items in enumerate(MARQUEE):
        x, chips = 0, []
        for k, it in enumerate(items):
            w = text_w(it, 15) + 44
            c = DOTS[(k + r * 3) % len(DOTS)]
            chips.append(f'<rect x="{x:.0f}" y="0" width="{w:.0f}" height="38" rx="19" fill="{PANEL}" stroke="{BORDER}" stroke-width="1.5"/>'
                         f'<circle cx="{x+19:.0f}" cy="19" r="4.5" fill="{c}"/>'
                         f'<text x="{x+31:.0f}" y="24.5" class="sans" font-size="15" font-weight="600" fill="#cbd5e1">{e(it)}</text>')
            x += w + 12
        period = x
        body = "".join(chips)
        dur = period / 38
        name = f"mq{r}"
        frm, to = ("0", f"-{period:.0f}px") if r == 0 else (f"-{period:.0f}px", "0")
        css.append(f".{name} {{ animation: {name} {dur:.1f}s linear infinite; }} @keyframes {name} {{ from {{ transform: translateX({frm if frm=='0' else frm}); }} to {{ transform: translateX({to}); }} }}")
        y = 12 + r * 52
        rows.append(f'<g transform="translate(0,{y})"><g class="{name}">{body}<g transform="translate({period:.0f},0)">{body}</g><g transform="translate({2*period:.0f},0)">{body}</g></g></g>')
    out.append(f"<style>.sans {{ font-family: {SANS}; }} " + " ".join(css) + "</style>")
    out.append(f'<g mask="url(#m)">{"".join(rows)}</g></svg>')
    return "\n".join(out)


# ───────────────────────────── Títulos de sección ─────────────────────────────
SECTIONS = [
    ("aporto", "01", "Qué aporto a tu equipo", "lo que sé hacer y ya he hecho en empresa", VIOLET),
    ("trayectoria", "02", "Trayectoria", "de sistemas y redes a desarrollo backend", CYAN),
    ("proyectos", "03", "Proyectos destacados", "pulsa una tarjeta para ver la demo o el código", PINK),
    ("stack", "04", "Stack tecnológico", "lo que uso a diario y lo que he usado en proyectos", INDIGO),
    ("actividad", "05", "Actividad", "estadísticas que se generan solas cada día", GREEN),
    ("trabajo", "06", "Cómo trabajo", "lo que puedes esperar de mí", ORANGE),
]


def section_svg(num, title, sub, a):
    W, H = 1200, 84
    tw = text_w(title, 28) + 6
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{e(title)}">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{a}" stop-opacity="0"/></linearGradient></defs>
<style>{COMMON_CSS}
  .line {{ animation: line 1.4s cubic-bezier(.2,.7,.2,1) .2s both; transform-box: fill-box; transform-origin: left; }}
  @keyframes line {{ from {{ transform: scaleX(0); }} }}
  .scan {{ animation: scan 3.5s ease-in-out 1.4s infinite; }}
  @keyframes scan {{ 0% {{ transform: translateX(0); opacity: 0; }} 15% {{ opacity: 1; }} 85% {{ opacity: 1; }} 100% {{ transform: translateX({W-160}px); opacity: 0; }} }}
</style>
<rect width="{W}" height="{H}" rx="16" fill="{BG}"/>
<rect width="{W}" height="{H}" rx="16" fill="url(#g)" fill-opacity=".06"/>
<g class="up">
  <text x="28" y="46" class="mono" font-size="15" font-weight="700" fill="{a}">{num}</text>
  <text x="56" y="46" class="mono" font-size="15" fill="#475569">//</text>
  <text x="84" y="47" class="sans" font-size="28" font-weight="800" fill="{TEXT}">{e(title)}</text>
  <text x="{84 + tw + 14:.0f}" y="47" class="sans" font-size="14" fill="{DIM}">{e(sub)}</text>
</g>
<rect class="line" x="28" y="64" width="{W-56}" height="2" rx="1" fill="url(#g)"/>
<circle class="scan" cx="34" cy="65" r="3" fill="{a}" style="filter: drop-shadow(0 0 4px {a})"/>
</svg>"""


if __name__ == "__main__":
    for slug, num, title, sub, a in SECTIONS:
        write(f"sections/{slug}.svg", section_svg(num, title, sub, a))
    for p in PROJECTS:
        write(f"projects/{p['slug']}.svg", project_card(p))
    write("value.svg", value_svg())
    write("timeline.svg", timeline_svg())
    write("marquee.svg", marquee_svg())
