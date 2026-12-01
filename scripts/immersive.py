#!/usr/bin/env python3
"""Piezas "inmersivas" del perfil: hero con órbita de logos, tarjetas con capturas
reales en bucle, cinta de tecnologías con logos reales y galería en perspectiva.

Todo se incrusta dentro de cada SVG (imágenes en base64 y logos como trazados),
porque GitHub no deja que un SVG cargue recursos externos.
"""
import base64
import json
import math
import random
from pathlib import Path

from build_assets import (BG, BORDER, COMMON_CSS, CYAN, DIM, GREEN, INDIGO, MONO, MUTED, ORANGE, PANEL, PINK, SANS,
                          TEXT, VIOLET, e, text_w, wrap, write)

MEDIA = Path(__file__).resolve().parent / "media"
ICONS = json.loads((MEDIA / "icons.json").read_text())


# ───────────────────────────── utilidades ─────────────────────────────
def uri(path):
    p = MEDIA / path
    mime = {"webp": "image/webp", "png": "image/png", "svg": "image/svg+xml", "jpg": "image/jpeg"}[p.suffix[1:]]
    return f"data:{mime};base64,{base64.b64encode(p.read_bytes()).decode()}"


def lum(hexc):
    r, g, b = (int(hexc[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def brand(key):
    h = ICONS[key]["hex"]
    L = lum(h)
    if L < 0.08:
        return "#e2e8f0"
    if L < 0.32:  # marcas oscuras: se aclaran para que se lean sobre fondo oscuro
        r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
        t = 0.42
        return "#%02x%02x%02x" % tuple(round(c + (255 - c) * t) for c in (r, g, b))
    return f"#{h}"


TITLES = {"java": "Java", "node": "Node.js", "spring2": "Spring AI"}


def logo(key, x, y, size, color=None):
    """Logo real (Simple Icons) dibujado en un cuadrado de `size` px con esquina en (x, y)."""
    return (f'<svg x="{x:.1f}" y="{y:.1f}" width="{size}" height="{size}" viewBox="0 0 24 24">'
            f'<path fill="{color or brand(key)}" d="{ICONS[key]["path"]}"/></svg>')


STACK_KEYS = {
    "Java 25": "java", "Spring Boot 4": "spring", "Spring AI": "spring2", "React 19": "react", "PostgreSQL": "postgres",
    "Docker": "docker", "Laravel 13": "laravel", "Laravel 12": "laravel", "Angular 21": "angular", "TypeScript": "ts",
    "Tailwind 4": "tailwind", "MySQL": "mysql", "Stripe": "stripe", "Vue 3": "vue", "Inertia": "inertia", "Redis": "redis",
    "n8n": "n8n", "PHP 8": "php", "PHP 8.5": "php", "SQLite": "sqlite", "CSS3": "css", "JavaScript": "js", "C": "c",
    "Qt 6 / QML": "qt", "Arch Linux": "arch", "GitHub Actions": "actions", "Vite": "vite",
}


# ───────────────────────────── HERO ─────────────────────────────
ORBIT_OUTER = ["odoo", "python", "java", "spring", "postgres", "docker", "react", "laravel"]
ORBIT_INNER = ["n8n", "make", "ollama", "ts", "claude"]


def orbit(cx, cy, rx, ry, rot, keys, dur, r_badge, cls, back=.35):
    path = f"M{rx} 0 A{rx} {ry} 0 1 1 {-rx} 0 A{rx} {ry} 0 1 1 {rx} 0"
    out = [f'<g transform="translate({cx},{cy}) rotate({rot})">',
           f'<path d="{path}" fill="none" stroke="#818cf8" stroke-opacity=".28" stroke-width="1.2" stroke-dasharray="2 6"/>']
    n = len(keys)
    for i, k in enumerate(keys):
        begin = -dur * i / n
        s = r_badge * 2
        out.append(
            f'<g><animateMotion dur="{dur}s" begin="{begin:.2f}s" repeatCount="indefinite" calcMode="linear" '
            f'keyPoints="0;.25;.5;.75;1" keyTimes="0;.25;.5;.75;1" path="{path}"/>'
            f'<g transform="rotate({-rot})"><g>'
            f'<animateTransform attributeName="transform" type="scale" dur="{dur}s" begin="{begin:.2f}s" repeatCount="indefinite" '
            f'values="1;1.22;1;.72;1" keyTimes="0;.25;.5;.75;1"/>'
            f'<animate attributeName="opacity" dur="{dur}s" begin="{begin:.2f}s" repeatCount="indefinite" values="1;1;.85;{back};1" keyTimes="0;.25;.5;.75;1"/>'
            f'<circle r="{r_badge}" fill="#0d1326" stroke="{brand(k)}" stroke-opacity=".55" stroke-width="1.5"/>'
            f'{logo(k, -s * .27, -s * .27, round(s * .54))}'
            f'</g></g></g>')
    out.append("</g>")
    return "\n".join(out)


def hero_svg():
    W, H = 1200, 480
    rnd = random.Random(7)
    stars = "".join(
        f'<circle cx="{rnd.uniform(0, W):.0f}" cy="{rnd.uniform(0, 330):.0f}" r="{rnd.choice([.6, .8, 1, 1.3, 1.6])}" fill="#fff" '
        f'class="tw" style="animation-delay:{rnd.uniform(0, 4):.2f}s;animation-duration:{rnd.uniform(2.5, 5):.1f}s"/>'
        for _ in range(90))
    # suelo en perspectiva
    vpx, hz = 600, 352
    verticals = "".join(f'<line x1="{vpx}" y1="{hz}" x2="{vpx + (x - vpx) * 3.2:.0f}" y2="{H + 200}"/>' for x in range(-300, 1501, 75))
    horiz = []
    n = 9
    for i in range(n):
        horiz.append(
            f'<line x1="0" x2="{W}" y1="{hz}" y2="{hz}">'
            f'<animate attributeName="y1" values="{hz};{H}" dur="3.6s" begin="{-3.6 * i / n:.2f}s" repeatCount="indefinite" calcMode="spline" keyTimes="0;1" keySplines=".55 0 1 1"/>'
            f'<animate attributeName="y2" values="{hz};{H}" dur="3.6s" begin="{-3.6 * i / n:.2f}s" repeatCount="indefinite" calcMode="spline" keyTimes="0;1" keySplines=".55 0 1 1"/>'
            f'<animate attributeName="stroke-opacity" values="0;.9" dur="3.6s" begin="{-3.6 * i / n:.2f}s" repeatCount="indefinite"/></line>')
    cx, cy = 912, 196
    stats = [("2", "empresas de desarrollo"), ("6", "proyectos destacados"), ("40+", "tecnologías")]
    stat_svg = []
    for i, (big, small) in enumerate(stats):
        x = 60 + i * 175
        stat_svg.append(f'<g class="up" style="animation-delay:{1.1 + i * .15:.2f}s">'
                        f'<text x="{x}" y="300" class="sans" font-size="30" font-weight="800" fill="url(#name)">{big}</text>'
                        f'<text x="{x}" y="322" class="sans" font-size="13" fill="{MUTED}">{e(small)}</text></g>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Raúl Ramírez Alfaro — Desarrollador Backend y Full-Stack">
<defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05070f"/><stop offset=".62" stop-color="#0e1230"/><stop offset=".74" stop-color="#1b1446"/><stop offset="1" stop-color="#07091a"/></linearGradient>
  <linearGradient id="name" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#67e8f9"/><stop offset=".5" stop-color="#a5b4fc"/><stop offset="1" stop-color="#e879f9"/>
    <animateTransform attributeName="gradientTransform" type="translate" values="-.5 0;.5 0;-.5 0" dur="9s" repeatCount="indefinite"/></linearGradient>
  <linearGradient id="hzn" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#22d3ee" stop-opacity="0"/><stop offset=".5" stop-color="#e879f9"/><stop offset="1" stop-color="#22d3ee" stop-opacity="0"/></linearGradient>
  <linearGradient id="floorfade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".35" stop-color="#fff" stop-opacity=".7"/><stop offset="1" stop-color="#fff"/></linearGradient>
  <mask id="floormask"><rect y="{hz}" width="{W}" height="{H - hz}" fill="url(#floorfade)"/></mask>
  <radialGradient id="neb1" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#7c3aed" stop-opacity=".45"/><stop offset="1" stop-color="#7c3aed" stop-opacity="0"/></radialGradient>
  <radialGradient id="neb2" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#0891b2" stop-opacity=".4"/><stop offset="1" stop-color="#0891b2" stop-opacity="0"/></radialGradient>
  <radialGradient id="halo" cx=".5" cy=".5" r=".5"><stop offset=".55" stop-color="#22d3ee" stop-opacity=".35"/><stop offset="1" stop-color="#22d3ee" stop-opacity="0"/></radialGradient>
  <radialGradient id="sun" cx=".5" cy="1" r=".9"><stop offset="0" stop-color="#e879f9" stop-opacity=".55"/><stop offset="1" stop-color="#e879f9" stop-opacity="0"/></radialGradient>
  <linearGradient id="ring" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#22d3ee"/><stop offset=".5" stop-color="#818cf8"/><stop offset="1" stop-color="#e879f9"/></linearGradient>
  <clipPath id="frame"><rect width="{W}" height="{H}" rx="22"/></clipPath>
  <clipPath id="face"><circle cx="{cx}" cy="{cy}" r="80"/></clipPath>
</defs>
<style>{COMMON_CSS}
  .tw {{ animation-name: tw; animation-iteration-count: infinite; animation-timing-function: ease-in-out; }}
  @keyframes tw {{ 0%,100% {{ opacity: .15; }} 50% {{ opacity: .95; }} }}
  .neb1 {{ animation: n1 16s ease-in-out infinite alternate; }} @keyframes n1 {{ to {{ transform: translate(140px, 30px) scale(1.15); }} }}
  .neb2 {{ animation: n2 20s ease-in-out infinite alternate; }} @keyframes n2 {{ to {{ transform: translate(-160px, 20px) scale(.9); }} }}
  .spin {{ animation: spin 14s linear infinite; transform-origin: {cx}px {cy}px; }}
  .spinr {{ animation: spin 22s linear infinite reverse; transform-origin: {cx}px {cy}px; }}
  @keyframes spin {{ to {{ transform: rotate(360deg); }} }}
  .breath {{ animation: br 4s ease-in-out infinite; transform-origin: {cx}px {cy}px; }}
  @keyframes br {{ 50% {{ transform: scale(1.08); opacity: .7; }} }}
  .shoot {{ animation: shoot 7s ease-in 2s infinite; opacity: 0; }}
  @keyframes shoot {{ 0% {{ transform: translate(0,0); opacity: 0; }} 3% {{ opacity: 1; }} 12% {{ transform: translate(-420px, 170px); opacity: 0; }} 100% {{ opacity: 0; }} }}
  .d1 {{ animation-delay: .1s; }} .d2 {{ animation-delay: .35s; }} .d3 {{ animation-delay: .6s; }} .d4 {{ animation-delay: .85s; }}
</style>
<g clip-path="url(#frame)">
  <rect width="{W}" height="{H}" fill="url(#sky)"/>
  <circle class="neb1" cx="260" cy="120" r="300" fill="url(#neb1)"/>
  <circle class="neb2" cx="1000" cy="90" r="320" fill="url(#neb2)"/>
  <g>{stars}</g>
  <g class="shoot"><line x1="1040" y1="40" x2="1110" y2="12" stroke="#fff" stroke-width="1.6" stroke-linecap="round"/></g>
  <ellipse cx="{vpx}" cy="{hz}" rx="460" ry="60" fill="url(#sun)" opacity=".7"/>
  <g mask="url(#floormask)" stroke="#a855f7" stroke-width="1.1">
    <rect y="{hz}" width="{W}" height="{H - hz}" fill="#0a0620" stroke="none"/>
    <g stroke-opacity=".55">{verticals}</g>
    <g stroke="#e879f9">{''.join(horiz)}</g>
  </g>
  <rect x="0" y="{hz - 1}" width="{W}" height="2" fill="url(#hzn)"/>

  <!-- texto -->
  <g class="up d1">
    <rect x="60" y="44" width="246" height="32" rx="16" fill="#22c55e" fill-opacity=".12" stroke="#22c55e" stroke-opacity=".5"/>
    <circle class="pulse" cx="78" cy="60" r="5" fill="#22c55e"/><circle cx="78" cy="60" r="5" fill="#22c55e"/>
    <text x="92" y="65" class="sans" font-size="14" font-weight="600" fill="#86efac">Open to work · Sevilla o remoto</text>
  </g>
  <text x="57" y="146" class="sans up d2" font-size="52" font-weight="800" fill="url(#name)">Raúl Ramírez Alfaro</text>
  <text x="60" y="190" class="sans up d3" font-size="24" font-weight="700" fill="{TEXT}">Desarrollador Backend &amp; Full-Stack</text>
  <text x="60" y="222" class="mono up d4" font-size="14.5" fill="{MUTED}"><tspan fill="{CYAN}">&gt;</tspan> Odoo · APIs REST · Java/Spring · Automatización con IA</text>
  {''.join(stat_svg)}

  <!-- órbita -->
  <circle class="breath" cx="{cx}" cy="{cy}" r="128" fill="url(#halo)"/>
  {orbit(cx, cy, 250, 70, -9, ORBIT_OUTER, 26, 19, "o1")}
  <circle cx="{cx}" cy="{cy}" r="88" fill="#05070f"/>
  <g clip-path="url(#face)"><image href="{uri('photo.webp')}" x="{cx - 80}" y="{cy - 80}" width="160" height="160" preserveAspectRatio="xMidYMid slice"/></g>
  <circle class="spin" cx="{cx}" cy="{cy}" r="88" fill="none" stroke="url(#ring)" stroke-width="3" stroke-dasharray="120 40 30 40" stroke-linecap="round"/>
  <circle class="spinr" cx="{cx}" cy="{cy}" r="98" fill="none" stroke="#818cf8" stroke-opacity=".5" stroke-width="1.2" stroke-dasharray="1 9"/>
  {orbit(cx, cy, 168, 46, 14, ORBIT_INNER, 17, 16, "o2", back=0)}
</g>
<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="22" fill="none" stroke="#2a2f55"/>
</svg>"""


# ───────────────────────────── TARJETAS DE PROYECTO ─────────────────────────────
CARDS = [
    dict(slug="browseme", logo="logos/browseme.svg", logo_bg="#0e1a19", accent="#3ddc91", accent2=CYAN, title="BrowseMe",
         url="browse-me.vercel.app", tag="Open source · Demo online",
         desc="Auditoría SEO para pymes en lenguaje sencillo. Reglas deterministas detectan; una IA local (Ollama) solo explica y prioriza lo verificado.",
         facts=["37 reglas SEO", "Arquitectura hexagonal", "Anti-SSRF"],
         stack=["Java 25", "Spring Boot 4", "React 19", "PostgreSQL", "Docker"], cta="Ver demo →"),
    dict(slug="makeup", logo="logos/makeup.svg", logo_bg="#f5ede3", accent="#e2a878", accent2=PINK, title="Makeup by Yona",
         url="makeupbyyona.es", tag="Cliente real · En producción · Equipo",
         desc="Web profesional de una maquilladora en Ibiza: citas, reseñas y venta de cursos online con Stripe y accesos con caducidad.",
         facts=["Webhooks idempotentes", "API REST + SPA", "Tests backend"],
         stack=["Laravel 13", "Angular 21", "TypeScript", "MySQL", "Stripe"], cta="Ver web →"),
    dict(slug="selecto", logo="logos/selecto.png", logo_bg="#1c2230", accent="#d9c7a3", accent2=CYAN, title="Selecto Asesores",
         url="selecto-asesores", tag="Plataforma para asesoría",
         desc="Web pública, área de cliente y panel del asesor con roles. KPIs con Chart.js y un flujo n8n que propone noticias fiscales.",
         facts=["2FA con TOTP", "3 áreas con roles", "Automatización n8n"],
         stack=["Laravel 12", "Vue 3", "PostgreSQL", "Redis", "n8n"], cta="Ver código →"),
    dict(slug="metodoesn", logo="logos/metodoesn.png", logo_bg="#f6ece8", accent="#c98b84", accent2=PINK, title="Método ESN",
         url="metodoesn", tag="Web para cliente · ES · EN · DE",
         desc="Web y servicios de una dietista-nutricionista: tres idiomas, reservas enlazadas a Doctoralia y PHP nativo sin frameworks.",
         facts=["CSRF + honeypot", "PDO sin SQLi", "RGPD"],
         stack=["PHP 8", "SQLite", "CSS3", "JavaScript"], cta="Ver código →"),
    dict(slug="lily", logo="logos/lily.png", logo_bg="#000", accent="#f87171", accent2=VIOLET, title="Lily OS",
         url="rros-xi.vercel.app", tag="Sistema operativo · En desarrollo",
         desc="SO ligero en español sobre Arch Linux (Wayland) con escritorio propio en Qt Quick. Una sola ISO que se ajusta a cada equipo.",
         facts=["~650 MB en reposo", "~150 tests en QEMU", "Herramientas en C"],
         stack=["C", "Qt 6 / QML", "Arch Linux", "GitHub Actions"], cta="Ver web →"),
    dict(slug="dungeons", logo="logos/dungeons.svg", logo_bg="#1a0509", accent="#e3c25a", accent2="#ef4444", title="Dungeons for Dummies",
         url="dungeons-for-dummies", tag="Compañero web para D&D 5.5e",
         desc="Fichas de personaje con PDF, campañas con calendario, bestiario del DM, taberna social y reto diario, todo en español.",
         facts=["three.js diferido", "Vídeos 35 → 3 MB", "Laravel en Vercel"],
         stack=["Laravel 13", "PHP 8.5", "MySQL", "Vite"], cta="Ver código →"),
]


def slides_css(n, step=3.5):
    f = 100 / n
    fade = min(6, f / 3)
    return (f"@keyframes sl{n} {{ 0% {{ opacity: 0; transform: scale(1.0); }} {fade:.1f}% {{ opacity: 1; }} "
            f"{f:.1f}% {{ opacity: 1; }} {f + fade:.1f}% {{ opacity: 0; transform: scale(1.09); }} 100% {{ opacity: 0; transform: scale(1.09); }} }}"
            f" .s{n} {{ animation: sl{n} {n * step}s linear infinite both; transform-box: fill-box; transform-origin: 30% 20%; }}")


def card_svg(c):
    W, H = 600, 500
    a, a2 = c["accent"], c["accent2"]
    shots = sorted((MEDIA / "shots" / c["slug"]).glob("*.webp"))
    n = len(shots)
    sx, sy, sw, sh = 22, 22, W - 44, 262
    bar = 30
    imgs = "".join(
        f'<image class="s{n}" style="animation-delay:{i * 3.5}s" href="{uri(p.relative_to(MEDIA))}" x="{sx}" y="{sy + bar}" width="{sw}" height="{sw * 10 / 16:.0f}" preserveAspectRatio="xMidYMin slice"/>'
        for i, p in enumerate(shots))
    dots = "".join(
        f'<rect x="{W / 2 - n * 9 + i * 18:.0f}" y="{sy + sh - 16}" width="10" height="4" rx="2" fill="#fff" fill-opacity=".35"/>'
        f'<rect class="dot{n}" style="animation-delay:{i * 3.5}s" x="{W / 2 - n * 9 + i * 18:.0f}" y="{sy + sh - 16}" width="10" height="4" rx="2" fill="{a}"/>'
        for i in range(n))
    lines = wrap(c["desc"], 72)[:2]
    # logo
    lx, ly, ls = 40, sy + sh - 30, 66
    logo_img = f'<image href="{uri(c["logo"])}" x="{lx + 7}" y="{ly + 7}" width="{ls - 14}" height="{ls - 14}" preserveAspectRatio="xMidYMid meet"/>'
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{e(c["title"])}">',
           f"""<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{PANEL}"/><stop offset="1" stop-color="#121735"/></linearGradient>
  <linearGradient id="ac" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{a2}"/></linearGradient>
  <linearGradient id="shade" x1="0" y1="0" x2="0" y2="1"><stop offset=".55" stop-color="{PANEL}" stop-opacity="0"/><stop offset="1" stop-color="{PANEL}" stop-opacity=".92"/></linearGradient>
  <linearGradient id="gl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".12"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{a}" stop-opacity=".25"/><stop offset="1" stop-color="{a}" stop-opacity="0"/></radialGradient>
  <clipPath id="card"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="20"/></clipPath>
  <clipPath id="scr"><rect x="{sx}" y="{sy + bar}" width="{sw}" height="{sh - bar}"/></clipPath>
  <clipPath id="lg"><rect x="{lx}" y="{ly}" width="{ls}" height="{ls}" rx="16"/></clipPath>
</defs>
<style>{COMMON_CSS}
  {slides_css(n)}
  .dot{n} {{ animation: dt{n} {n * 3.5}s linear infinite both; }}
  @keyframes dt{n} {{ 0%, {100 / n:.1f}% {{ opacity: 1; }} {100 / n + .1:.1f}%, 100% {{ opacity: 0; }} }}
  .run {{ animation: run 8s linear infinite; }} @keyframes run {{ to {{ stroke-dashoffset: -1000; }} }}
  .glare {{ animation: glare 7s ease-in-out infinite; }} @keyframes glare {{ 0%,60% {{ transform: translateX(-300px) skewX(-22deg); }} 100% {{ transform: translateX({W + 100}px) skewX(-22deg); }} }}
  .float {{ animation: float 7s ease-in-out infinite alternate; }} @keyframes float {{ to {{ transform: translate(-60px, 40px); }} }}
  .nudge {{ animation: nudge 1.6s ease-in-out infinite; }} @keyframes nudge {{ 50% {{ transform: translateX(5px); }} }}
  .lpop {{ animation: lpop .9s cubic-bezier(.3,1.5,.5,1) .3s both; transform-box: fill-box; transform-origin: center; }}
  @keyframes lpop {{ from {{ transform: scale(.4) rotate(-10deg); opacity: 0; }} }}
  .d3 {{ animation-delay: .35s; }} .d4 {{ animation-delay: .5s; }} .d5 {{ animation-delay: .65s; }}
</style>
<g clip-path="url(#card)">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <circle class="float" cx="{W - 40}" cy="{H - 60}" r="220" fill="url(#glow)"/>
</g>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="20" fill="none" stroke="{BORDER}" stroke-width="1.5"/>
<rect class="run" x="1" y="1" width="{W - 2}" height="{H - 2}" rx="20" fill="none" stroke="url(#ac)" stroke-width="2" pathLength="1000" stroke-dasharray="160 840" stroke-linecap="round"/>

<!-- ventana con capturas reales -->
<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="12" fill="#0b0f1d" stroke="#2a3352"/>
<g clip-path="url(#scr)">{imgs}<rect x="{sx}" y="{sy + bar}" width="{sw}" height="{sh - bar}" fill="url(#shade)"/>
  <rect class="glare" x="{sx}" y="{sy}" width="120" height="{sh}" fill="url(#gl)"/></g>
<path d="M{sx} {sy + 12}a12 12 0 0 1 12 -12h{sw - 24}a12 12 0 0 1 12 12v{bar - 12}h-{sw}z" fill="#161c33"/>
<circle cx="{sx + 16}" cy="{sy + 15}" r="5" fill="#ff5f57"/><circle cx="{sx + 32}" cy="{sy + 15}" r="5" fill="#febc2e"/><circle cx="{sx + 48}" cy="{sy + 15}" r="5" fill="#28c840"/>
<rect x="{W / 2 - 120}" y="{sy + 6}" width="240" height="18" rx="9" fill="#0b0f1d"/>
<path d="M{W / 2 - 108} {sy + 17}v-3.5a3 3 0 0 1 6 0v3.5" fill="none" stroke="{GREEN}" stroke-width="1.4"/><rect x="{W / 2 - 110}" y="{sy + 15}" width="10" height="6" rx="1.5" fill="{GREEN}"/>
<text x="{W / 2 - 94}" y="{sy + 19}" class="mono" font-size="11" fill="{MUTED}">{e(c["url"])}</text>
{dots}

<!-- logo real -->
<g class="lpop">
  <rect class="pulse" style="animation-duration:2.8s" x="{lx}" y="{ly}" width="{ls}" height="{ls}" rx="16" fill="none" stroke="{a}" stroke-width="2"/>
  <rect x="{lx - 3}" y="{ly - 3}" width="{ls + 6}" height="{ls + 6}" rx="18" fill="{PANEL}"/>
  <rect x="{lx}" y="{ly}" width="{ls}" height="{ls}" rx="16" fill="{c['logo_bg']}" stroke="url(#ac)" stroke-width="2"/>
  <g clip-path="url(#lg)">{logo_img}</g>
</g>
"""]
    tx = lx + ls + 18
    out.append(f'<text x="{tx}" y="{sy + sh + 30}" class="sans up d3" font-size="25" font-weight="800" fill="{TEXT}">{e(c["title"])}</text>')
    tw = text_w(c["tag"], 12.8) + 28
    out.append(f'<g class="up d3"><rect x="{tx}" y="{sy + sh + 40}" width="{tw:.0f}" height="22" rx="11" fill="{a}" fill-opacity=".12" stroke="{a}" stroke-opacity=".45"/>'
               f'<circle cx="{tx + 12}" cy="{sy + sh + 51}" r="3.5" fill="{a}"/><circle class="pulse" cx="{tx + 12}" cy="{sy + sh + 51}" r="3.5" fill="{a}"/>'
               f'<text x="{tx + 21}" y="{sy + sh + 55.5}" class="sans" font-size="12" font-weight="600" fill="{a}">{e(c["tag"])}</text></g>')
    y = sy + sh + 98
    for i, ln in enumerate(lines):
        out.append(f'<text x="28" y="{y + i * 21}" class="sans up d4" font-size="14.5" fill="{MUTED}">{e(ln)}</text>')
    y += len(lines) * 21 + 12
    x = 28
    out.append('<g class="up d4">')
    for f in c["facts"]:
        out.append(f'<path d="M{x + 2} {y - 4} l4 4 l8 -9" fill="none" stroke="{a}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'
                   f'<text x="{x + 18}" y="{y + 1}" class="sans" font-size="13" font-weight="600" fill="{TEXT}">{e(f)}</text>')
        x += text_w(f, 14.2) + 40
    out.append("</g>")
    x, y = 28, H - 44
    out.append('<g class="up d5">')
    for s in c["stack"]:
        k = STACK_KEYS.get(s)
        w = text_w(s, 12, mono=True) + (40 if k else 18)
        if x + w > W - 125:
            break
        out.append(f'<rect x="{x}" y="{y}" width="{w:.0f}" height="26" rx="7" fill="#1e293b" fill-opacity=".85" stroke="#334155"/>')
        if k:
            out.append(logo(k, x + 8, y + 6, 14))
        out.append(f'<text x="{x + (28 if k else 9)}" y="{y + 17.5}" class="mono" font-size="12" fill="#cbd5e1">{e(s)}</text>')
        x += w + 7
    out.append(f'<text class="sans nudge" x="{W - 28}" y="{y + 18}" text-anchor="end" font-size="14.5" font-weight="700" fill="{a}">{e(c["cta"])}</text>')
    out.append("</g></svg>")
    return "\n".join(out)


# ───────────────────────────── QUÉ APORTO (con logos reales) ─────────────────────────────
VALUE = [
    dict(title="Backend & ERP", accent=VIOLET, logos=["odoo", "python", "postgres", "java", "spring"],
         items=["Módulos de Odoo a medida en Python", "Vistas e informes XML / QWeb", "Integración de APIs externas", "PostgreSQL: integridad y rendimiento"]),
    dict(title="Full-Stack Web", accent=CYAN, logos=["laravel", "react", "vue", "angular", "docker"],
         items=["Java + Spring Boot · Laravel · Node", "React · Vue · Angular · TypeScript", "APIs REST, auth y pagos con Stripe", "Docker, CI y despliegue"]),
    dict(title="Automatización + IA", accent=GREEN, logos=["n8n", "make", "ollama", "claude", "stripe"],
         items=["Flujos con n8n y Make", "Formularios → CRM → BD → mensajería", "LLMs locales con Ollama / Spring AI", "Menos trabajo manual, más negocio"]),
]


def value_svg():
    W, H, cw, gap = 1200, 340, 368, 42
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Qué aporto">',
           f"""<defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#101633"/><stop offset="1" stop-color="{PANEL}"/></linearGradient></defs>
<style>{COMMON_CSS}
  .bar {{ animation: bar 2s ease-out both; transform-box: fill-box; transform-origin: left; }} @keyframes bar {{ from {{ transform: scaleX(0); }} }}
  .bob {{ animation: bob 3s ease-in-out infinite; }} @keyframes bob {{ 50% {{ transform: translateY(-5px); }} }}
  .rot {{ animation: rot 18s linear infinite; transform-box: fill-box; transform-origin: center; }} @keyframes rot {{ to {{ transform: rotate(360deg); }} }}
</style>"""]
    for i, v in enumerate(VALUE):
        x = i * (cw + gap) + 6
        a = v["accent"]
        d = i * .18
        out.append(f'<g class="up" style="animation-delay:{d}s">')
        out.append(f'<rect x="{x}" y="6" width="{cw}" height="{H - 12}" rx="18" fill="url(#bg)" stroke="{BORDER}" stroke-width="1.5"/>')
        out.append(f'<rect class="bar" style="animation-delay:{d + .3}s" x="{x + 24}" y="6" width="{cw - 48}" height="3" rx="1.5" fill="{a}"/>')
        # logo principal grande con anillo giratorio
        k0 = v["logos"][0]
        out.append(f'<circle cx="{x + 58}" cy="64" r="34" fill="{brand(k0)}" fill-opacity=".1"/>'
                   f'<circle class="rot" cx="{x + 58}" cy="64" r="40" fill="none" stroke="{a}" stroke-opacity=".6" stroke-width="1.5" stroke-dasharray="4 7"/>'
                   f'<g class="bob">{logo(k0, x + 40, 46, 36)}</g>')
        out.append(f'<text x="{x + 112}" y="60" class="sans" font-size="22" font-weight="800" fill="{TEXT}">{e(v["title"])}</text>')
        out.append(f'<text x="{x + 112}" y="84" class="mono" font-size="12" fill="{a}">0{i + 1} / 03</text>')
        for j, it in enumerate(v["items"]):
            y = 142 + j * 33
            out.append(f'<g class="up" style="animation-delay:{d + .4 + j * .12:.2f}s"><path d="M{x + 28} {y - 5} l4 4 l8 -9" fill="none" stroke="{a}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'
                       f'<text x="{x + 48}" y="{y}" class="sans" font-size="15" fill="#cbd5e1">{e(it)}</text></g>')
        # fila de logos reales
        out.append(f'<line x1="{x + 24}" y1="{H - 66}" x2="{x + cw - 24}" y2="{H - 66}" stroke="{BORDER}"/>')
        for j, k in enumerate(v["logos"]):
            bx = x + 28 + j * 66
            out.append(f'<g class="up" style="animation-delay:{d + 1 + j * .1:.2f}s"><g class="bob" style="animation-delay:{j * .4:.1f}s">'
                       f'<rect x="{bx}" y="{H - 52}" width="54" height="34" rx="9" fill="#0b1020" stroke="#263052"/>'
                       f'{logo(k, bx + 17, H - 45, 20)}</g></g>')
        out.append("</g>")
    out.append("</svg>")
    return "\n".join(out)


# ───────────────────────────── CINTA CON LOGOS REALES ─────────────────────────────
MARQUEE = [
    ["python", "odoo", "java", "spring", "php", "laravel", "symfony", "node", "express", "postgres", "mysql", "mongodb", "redis", "docker", "nginx"],
    ["react", "ts", "js", "vue", "angular", "next", "astro", "tailwind", "vite", "n8n", "make", "ollama", "claude", "stripe", "actions", "linux", "postman", "jira", "figma"],
]


def marquee_svg():
    W, H = 1200, 128
    css, rows = [], []
    for r, keys in enumerate(MARQUEE):
        x, chips = 0, []
        for k in keys:
            t = TITLES.get(k, ICONS[k]["title"])
            w = text_w(t, 15) + 58
            col = brand(k)
            chips.append(f'<rect x="{x:.0f}" y="0" width="{w:.0f}" height="42" rx="21" fill="{PANEL}" stroke="{col}" stroke-opacity=".35" stroke-width="1.3"/>'
                         f'{logo(k, x + 14, 11, 20)}'
                         f'<text x="{x + 42:.0f}" y="26.5" class="sans" font-size="15" font-weight="600" fill="#e2e8f0">{e(t)}</text>')
            x += w + 12
        period = x
        body = "".join(chips)
        name = f"mq{r}"
        frm, to = ("0", f"-{period:.0f}px") if r == 0 else (f"-{period:.0f}px", "0")
        css.append(f".{name} {{ animation: {name} {period / 40:.1f}s linear infinite; }} @keyframes {name} {{ from {{ transform: translateX({frm}); }} to {{ transform: translateX({to}); }} }}")
        rows.append(f'<g transform="translate(0,{10 + r * 58})"><g class="{name}"><g id="row{r}">{body}</g>'
                    f'<use href="#row{r}" x="{period:.0f}"/><use href="#row{r}" x="{2 * period:.0f}"/></g></g>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Tecnologías">
<defs>
  <linearGradient id="fade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".07" stop-color="#fff"/><stop offset=".93" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <mask id="m"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask>
</defs>
<style>.sans {{ font-family: {SANS}; }} {' '.join(css)}</style>
<g mask="url(#m)">{''.join(rows)}</g>
</svg>"""


# ───────────────────────────── GALERÍA EN PERSPECTIVA ─────────────────────────────
def showcase_svg():
    W, H = 1200, 360
    fw, fh = 288, 194
    defs, rows, css = [], [], []
    all_shots = []
    for c in CARDS:
        for p in sorted((MEDIA / "shots" / c["slug"]).glob("*.webp")):
            all_shots.append((c, p))
    for i, (c, p) in enumerate(all_shots):
        defs.append(f'<image id="im{i}" href="{uri(p.relative_to(MEDIA))}" width="{fw}" height="{fw * 10 / 16:.0f}" preserveAspectRatio="xMidYMin slice"/>')
    half = (len(all_shots) + 1) // 2
    groups = [list(range(0, len(all_shots), 2)), list(range(1, len(all_shots), 2))]
    for r, idxs in enumerate(groups):
        x, frames = 0, []
        for i in idxs:
            c = all_shots[i][0]
            frames.append(f'<g transform="translate({x},0)">'
                          f'<rect width="{fw}" height="{fh}" rx="10" fill="#0b0f1d" stroke="{c["accent"]}" stroke-opacity=".5"/>'
                          f'<rect width="{fw}" height="18" rx="9" fill="#161c33"/><rect y="9" width="{fw}" height="9" fill="#161c33"/>'
                          f'<circle cx="11" cy="9" r="3" fill="#ff5f57"/><circle cx="21" cy="9" r="3" fill="#febc2e"/><circle cx="31" cy="9" r="3" fill="#28c840"/>'
                          f'<text x="{fw - 10}" y="13" text-anchor="end" class="mono" font-size="9" fill="{c["accent"]}">{e(c["title"])}</text>'
                          f'<svg y="18" width="{fw}" height="{fh - 18}"><use href="#im{i}"/></svg></g>')
            x += fw + 22
        period = x
        name = f"g{r}"
        frm, to = ("0", f"-{period}px") if r == 0 else (f"-{period}px", "0")
        css.append(f".{name} {{ animation: {name} {period / 30:.0f}s linear infinite; }} @keyframes {name} {{ from {{ transform: translateX({frm}); }} to {{ transform: translateX({to}); }} }}")
        body = "".join(frames)
        rows.append(f'<g transform="translate(-120,{r * (fh + 24)})"><g class="{name}"><g id="r{r}">{body}</g><use href="#r{r}" x="{period}"/><use href="#r{r}" x="{2 * period}"/></g></g>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Galería de proyectos">
<defs>
  {''.join(defs)}
  <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05070f"/><stop offset="1" stop-color="#121735"/></linearGradient>
  <linearGradient id="fx" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".15" stop-color="#fff"/><stop offset=".85" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <linearGradient id="fy" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".18" stop-color="#fff"/><stop offset=".82" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <mask id="mx"><rect width="{W}" height="{H}" fill="url(#fx)"/></mask>
  <mask id="my"><rect width="{W}" height="{H}" fill="url(#fy)"/></mask>
  <radialGradient id="spot" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#818cf8" stop-opacity=".35"/><stop offset="1" stop-color="#818cf8" stop-opacity="0"/></radialGradient>
  <clipPath id="fr"><rect width="{W}" height="{H}" rx="22"/></clipPath>
</defs>
<style>.mono {{ font-family: {MONO}; }} {' '.join(css)}
  .sway {{ animation: sway 12s ease-in-out infinite alternate; transform-origin: 600px 180px; }}
  @keyframes sway {{ from {{ transform: rotate(-1.5deg); }} to {{ transform: rotate(1.5deg); }} }}
</style>
<g clip-path="url(#fr)">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <ellipse cx="600" cy="180" rx="560" ry="160" fill="url(#spot)"/>
  <g mask="url(#mx)"><g mask="url(#my)"><g class="sway">
    <g transform="matrix(1 -0.16 0.42 1 -60 48)">{''.join(rows)}</g>
  </g></g></g>
</g>
</svg>"""


def build():
    write("hero.svg", hero_svg())
    for c in CARDS:
        write(f"projects/{c['slug']}.svg", card_svg(c))
    write("value.svg", value_svg())
    write("marquee.svg", marquee_svg())
    write("showcase.svg", showcase_svg())


if __name__ == "__main__":
    build()
