"""Genera las tarjetas SVG del README del perfil Carlos-Gnd.

Mismo estilo que la portada de LinkedIn (Gnd-Code): azul noche + teal.
Uso: python3 scripts/gen_cards.py assets
"""
import os
import sys
from html import escape

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

SANS = "'Noto Sans','Segoe UI',Helvetica,Arial,sans-serif"
MONO = "'Cascadia Mono','JetBrains Mono',Consolas,'Courier New',monospace"
BG, GRID, PANEL = "#0B1120", "#121A2B", "#0F1729"
TEAL, GREEN, AMBER, SKY, GRAY = "#14B8A6", "#34D399", "#FBBF24", "#38BDF8", "#94A3B8"
WHITE, LIGHT = "#F1F5F9", "#CBD5E1"

STATUS = {
    "activo": ("ACTIVO", GREEN),
    "entregado": ("ENTREGADO", TEAL),
    "pausado": ("EN PAUSA", AMBER),
    "congelado": ("CONGELADO", GRAY),
    "propuesta": ("PROPUESTA", SKY),
}


def frame(w, h, body, uid):
    """Fondo azul noche con cuadrícula, como la portada de LinkedIn."""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">
<defs>
  <pattern id="grid{uid}" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0 H0 V32" fill="none" stroke="{GRID}" stroke-width="1"/></pattern>
  <clipPath id="clip{uid}"><rect width="{w}" height="{h}" rx="14"/></clipPath>
</defs>
<g clip-path="url(#clip{uid})">
<rect width="{w}" height="{h}" fill="{BG}"/>
<rect width="{w}" height="{h}" fill="url(#grid{uid})"/>
</g>
<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="14" fill="none" stroke="{TEAL}" stroke-opacity=".35"/>
{body}
</svg>
"""


def text(x, y, s, size, fill=LIGHT, weight=400, font=SANS, anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" xml:space="preserve" {extra}>{escape(s)}</text>')


def chip_row(x, y, items, max_x):
    out, cx = [], x
    for t in items:
        w = int(len(t) * 6.8 + 20)
        if cx + w > max_x:
            break
        out.append(f'<rect x="{cx}" y="{y}" width="{w}" height="22" rx="11" fill="{PANEL}" stroke="{TEAL}" stroke-opacity=".4"/>')
        out.append(text(cx + w / 2, y + 15, t, 11, LIGHT, 500, MONO, "middle"))
        cx += w + 7
    return "\n".join(out)


# ---------- Portada (hero) ----------
def plates(cx, top, hw=96, hh=42, gap=74):
    """Tres placas isométricas apiladas: cloud / systems / linux."""
    layers = [("cloud", "azure · aws · gcp", "#0F2E35"),
              ("systems", "nginx · docker · cloudflare", "#13213A"),
              ("linux", "systemd · ssh · firewall", "#111A2E")]
    out = []
    # se dibuja de abajo hacia arriba para que la placa superior quede encima
    for i, (name, tools, fill) in reversed(list(enumerate(layers))):
        y = top + i * gap          # vértice superior de la placa
        mid = y + hh               # línea media (izquierda/derecha)
        bot = y + 2 * hh
        out.append(f'<polygon points="{cx-hw},{mid} {cx},{bot} {cx},{bot+10} {cx-hw},{mid+10}" fill="#0A1324"/>')
        out.append(f'<polygon points="{cx},{bot} {cx+hw},{mid} {cx+hw},{mid+10} {cx},{bot+10}" fill="#1E293B"/>')
        out.append(f'<polygon points="{cx},{y} {cx+hw},{mid} {cx},{bot} {cx-hw},{mid}" fill="{fill}" stroke="{TEAL}" stroke-opacity=".55"/>')
        out.append(f'<line x1="{cx+hw+10}" y1="{mid}" x2="{cx+hw+40}" y2="{mid}" stroke="#475569" stroke-width="1.5"/>')
        out.append(text(cx + hw + 50, mid - 2, name, 16, WHITE, 400, MONO))
        out.append(text(cx + hw + 50, mid + 18, tools, 12.5, GRAY, 400, MONO))
    return "\n".join(out)


def hero():
    w, h = 1200, 300
    body = [
        f'<text x="40" y="52" font-family="{MONO}" font-size="17" font-weight="700" fill="{WHITE}">'
        f'<tspan fill="{TEAL}">&lt;</tspan>Gnd-Code<tspan fill="{TEAL}">/&gt;</tspan></text>',
        text(40, 100, "// open to internships", 15, TEAL, 400, MONO),
        text(38, 150, "Linux · Systems · Cloud", 40, WHITE, 700),
        text(40, 188, "Carlos Granados — Software engineering student. Curious by nature.", 17, LIGHT),
        f'<text x="40" y="228" font-family="{MONO}" font-size="15" fill="{GRAY}" xml:space="preserve">'
        f'<tspan fill="{TEAL}">$</tspan> writing code, breaking things, learning why<tspan fill="{TEAL}">_</tspan></text>',
        f'<rect x="40" y="248" width="318" height="30" rx="15" fill="#0F2E35" stroke="{TEAL}" stroke-opacity=".5"/>',
        f'<circle cx="60" cy="263" r="4.5" fill="{GREEN}"/>',
        f'<text x="72" y="268" font-family="{MONO}" font-size="13" fill="{LIGHT}" xml:space="preserve">'
        f'now learning → <tspan fill="{WHITE}">Linux Unhatched</tspan></text>',
        plates(830, 36),
        text(w - 28, h - 18, "San Miguel, El Salvador", 12, GRAY, 400, MONO, "end"),
    ]
    return frame(w, h, "\n".join(body), "hero")


# ---------- Proyectos ----------
def project(slug, title, status, lines, role, chips, private=False):
    w, h = 460, 250
    label, color = STATUS[status]
    pw = len(label) * 7.5 + 24
    path = f"~/proyectos/{slug}"
    body = [
        text(30, 42, path, 12, TEAL, 400, MONO),
        text(30 + len(path) * 7.3 + 10, 42, "· privado" if private else "", 12, GRAY, 400, MONO),
        f'<rect x="{w-30-pw}" y="27" width="{pw}" height="22" rx="11" fill="{color}" fill-opacity=".1" stroke="{color}" stroke-opacity=".6"/>',
        f'<circle cx="{w-30-pw+12}" cy="38" r="3.5" fill="{color}"/>',
        text(w - 30 - pw / 2 + 6, 42, label, 10.5, color, 700, MONO, "middle", 'letter-spacing="1"'),
        text(30, 82, title, 26, WHITE, 700),
    ]
    for i, ln in enumerate(lines):
        body.append(text(30, 110 + i * 20, ln, 13.5, "#A8B3C7"))
    ry = 110 + len(lines) * 20 + 8
    body.append(text(30, ry, "mi rol › " + role, 12, GREEN, 400, MONO))
    body.append(chip_row(30, h - 46, chips, w - 26))
    return frame(w, h, "\n".join(body), slug)


cards = {
    "hero": hero(),
    "sia-u": project("sia-u", "SIA-U", "activo",
        ["Sistema de asistencia para las 6 facultades de la",
         "UNIVO: clases, prácticas y eventos con QR firmado.",
         "Primer uso real: congreso de docentes, nov 2026."],
        "responsable principal, junto a René",
        ["React", "TypeScript", "Supabase", "Vercel"], private=True),
    "ferred": project("ferred", "FERRED", "entregado",
        ["Inventario y ventas para una ferretería con varias",
         "sucursales, que sigue funcionando sin internet.",
         "Proyecto de clase hecho con Scrum."],
        "líder de un equipo de 8",
        ["Electron", "Express", "Prisma", "SQLite", "Supabase"]),
    "check-health": project("check-health", "UNIVO Check-Health", "congelado",
        ["Asistencia para prácticas clínicas con QR y",
         "ubicación. Presentado en CONINFO 2026; la idea",
         "creció y se convirtió en SIA-U."],
        "idea original, liderazgo y pruebas",
        ["React", "Supabase", "Firebase"], private=True),
    "pokecards": project("pokecards", "PokéCards Market", "entregado",
        ["Tienda de cartas Pokémon TCG con catálogo,",
         "carrito y pagos de prueba. Aquí configuré mi",
         "primer servidor de verdad."],
        "despliegue: VPS con Docker y Nginx",
        ["React", "NestJS", "Docker", "Nginx", "Azure"]),
}

# ---------- Trayectoria ----------
steps = [
    ("CICLO I–II", "2024", ["HTML · CSS · JS", "Linux · Bash"], SKY),
    ("CICLO III", "2025-I", ["POO", "Express · MongoDB"], TEAL),
    ("CICLO IV", "2025-II", ["C# · SQL Server", "Redes · Docker"], GREEN),
    ("CICLO V", "2026-I", ["React · Prisma", "Primer VPS"], AMBER),
    ("CICLO VI", "ahora", ["Supabase · Vercel", "Fundamentos"], WHITE),
]
W, H = 920, 250
body = [text(32, 48, "Trayectoria", 24, WHITE, 700),
        text(32, 72, "Lo que he ido aprendiendo, ciclo a ciclo · Ing. en Desarrollo de Software, UNIVO", 13, GRAY),
        text(W - 32, 48, "> git log --oneline", 13, TEAL, 400, MONO, "end")]
x0, x1, ly = 90, W - 90, 116
body.append(f'<line x1="{x0}" y1="{ly}" x2="{x1}" y2="{ly}" stroke="#334155" stroke-width="2" stroke-dasharray="4 6"/>')
step = (x1 - x0) / (len(steps) - 1)
for i, (cyc, yr, items, c) in enumerate(steps):
    cx = x0 + i * step
    body.append(f'<circle cx="{cx}" cy="{ly}" r="9" fill="{BG}" stroke="{c}" stroke-width="3"/>')
    body.append(f'<circle cx="{cx}" cy="{ly}" r="3.5" fill="{c}"/>')
    body.append(text(cx, ly + 34, cyc, 12, c, 700, MONO, "middle", 'letter-spacing="1"'))
    body.append(text(cx, ly + 52, yr, 11, GRAY, 400, MONO, "middle"))
    for j, it in enumerate(items):
        body.append(text(cx, ly + 76 + j * 18, it, 12.5, LIGHT, 400, SANS, "middle"))
cards["trayectoria"] = frame(W, H, "\n".join(body), "tl")

# ---------- Ahora mismo ----------
W, H = 920, 250
body = [text(32, 48, "Ahora mismo", 24, WHITE, 700),
        text(32, 72, "Dic 2026 – Abr 2027 · plan de estudio semanal, sin atajos", 13, GRAY),
        text(W - 32, 48, "> cat now.md", 13, TEAL, 400, MONO, "end")]
cols = [
    ("// aprendiendo", GREEN, ["Linux Unhatched (Cisco)", "JavaScript y algoritmos", "Inglés, un poco cada día"]),
    ("// construyendo", TEAL, ["SIA-U: módulo de eventos", "Migrar proyectos a", "Vercel · Render · Neon"]),
    ("// siguiente", SKY, ["Intro to Cybersecurity", "AZ-900 (Azure)", "Mi primer pipeline CI/CD"]),
]
for i, (hd, c, items) in enumerate(cols):
    cx = 32 + i * 292
    body.append(f'<rect x="{cx}" y="94" width="272" height="124" rx="12" fill="{PANEL}" stroke="{c}" stroke-opacity=".4"/>')
    body.append(text(cx + 18, 122, hd, 13, c, 700, MONO))
    for j, it in enumerate(items):
        cont = i == 1 and j == 2
        body.append(text(cx + 18, 150 + j * 22, ("  " if cont else "› ") + it, 13, LIGHT))
cards["ahora"] = frame(W, H, "\n".join(body), "now")

for name, svg in cards.items():
    with open(os.path.join(OUT, f"{name}.svg"), "w", encoding="utf-8") as f:
        f.write(svg)
print("ok", list(cards))
