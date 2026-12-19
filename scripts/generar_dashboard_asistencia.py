"""Genera la versión PDF estática del tablero desde el libro de asistencia."""
from collections import Counter, defaultdict
from datetime import timedelta
from pathlib import Path

import openpyxl
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "semana-1/entregable/Riwi_Asistencia_BD_RIWI.xlsx"
OUTPUT = ROOT / "semana-2/entregable/Riwi_Asistencia_Dashboard_Resumen.pdf"
fonts = Path("C:/Windows/Fonts")
if (fonts / "segoeui.ttf").exists():
    pdfmetrics.registerFont(TTFont("UI", str(fonts / "segoeui.ttf")))
    pdfmetrics.registerFont(TTFont("UIBold", str(fonts / "segoeuib.ttf")))
    REG, BOLD = "UI", "UIBold"
else:
    REG, BOLD = "Helvetica", "Helvetica-Bold"

book = openpyxl.load_workbook(SOURCE, data_only=True)
coders = {r[0]: r for r in list(book["Coders"].values)[1:] if r[0]}
rows = [r for r in list(book["Asistencias"].values)[1:] if r[0]]
days = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
start, end = min(r[1].date() for r in rows), max(r[1].date() for r in rows)
total = len(rows)
attended = sum(r[4] in ("Presente", "Tarde") for r in rows)
punctual = sum(r[4] == "Presente" for r in rows)
absent = sum(r[4] == "Ausente" for r in rows)
late = [r for r in rows if r[4] == "Tarde"]
late_avg = sum(r[6] or 0 for r in late) / len(late) if late else 0

def rates(key):
    groups = defaultdict(list)
    for r in rows:
        groups[key(r)].append(r)
    return {k: sum(r[4] in ("Presente", "Tarde") for r in v) / len(v)
            for k, v in groups.items()}

clan_rates = rates(lambda r: coders[r[3]][2])
day_rates = rates(lambda r: days[r[1].weekday()])
weeks = rates(lambda r: r[1].date() - timedelta(days=r[1].weekday()))
late_clans = Counter(coders[r[3]][2] for r in late)
by_coder = defaultdict(list)
for r in rows:
    by_coder[r[3]].append(r)
follow = []
for cid, records in by_coder.items():
    n = sum(r[4] == "Ausente" for r in records)
    if n >= 3:
        follow.append((cid, n, sum(r[4] == "Tarde" for r in records),
                       sum(r[6] or 0 for r in records),
                       sum(r[4] in ("Presente", "Tarde") for r in records) / len(records)))
follow.sort(key=lambda x: (-x[1], x[0]))

W, H = landscape(A4)
c = canvas.Canvas(str(OUTPUT), pagesize=(W, H))
c.setTitle("Riwi Asistencia | Informe de seguimiento")
c.setAuthor("Equipo Van Rossum")
BG, WHITE, INK, MUTED = "#F3F5FA", "#FFFFFF", "#18243B", "#516078"
BLUE, DARK, LINE, RED = "#4740C9", "#25245E", "#DCE2EE", "#B92E42"
PALE, GREEN = "#EBEAFE", "#137451"

def box(x, y, w, h, fill=WHITE, stroke=None, radius=9):
    c.setFillColor(colors.HexColor(fill))
    c.setStrokeColor(colors.HexColor(stroke or fill))
    c.roundRect(x, H-y-h, w, h, radius, fill=1, stroke=int(stroke is not None))

def txt(x, y, value, size=10, color=INK, bold=False, align="left"):
    c.setFont(BOLD if bold else REG, size)
    c.setFillColor(colors.HexColor(color))
    method = {"left": c.drawString, "right": c.drawRightString, "center": c.drawCentredString}[align]
    method(x, H-y, str(value))

def line(x1, y1, x2, y2, color=LINE, width=1):
    c.setStrokeColor(colors.HexColor(color))
    c.setLineWidth(width)
    c.line(x1, H-y1, x2, H-y2)

def pct(v):
    return f"{100*v:.1f}".replace(".", ",") + " %"

def heading(page, title, subtitle):
    box(0, 0, W, H, BG, radius=0)
    box(0, 0, W, 65, DARK, radius=0)
    txt(26, 22, "RIWI  /  ANÁLISIS DE DATOS", 9, "#C9C8FF", True)
    txt(26, 47, title, 22, WHITE, True)
    txt(W-26, 24, "Equipo Van Rossum", 11, WHITE, True, "right")
    txt(W-26, 47, subtitle, 9, "#D4D4F8", False, "right")
    box(25, 76, W-50, 28, PALE)
    txt(36, 94, f"Periodo  {start:%d/%m/%Y} – {end:%d/%m/%Y}     |     Clan: todos     |     Jornada: todas     |     Ruta: todas", 10, DARK)
    line(25, H-28, W-25, H-28)
    txt(25, H-12, "Datos ficticios · Base Riwi Asistencia · Vista PDF estática", 8, MUTED)
    txt(W-25, H-12, f"{page} / 2", 9, MUTED, True, "right")

heading(1, "Riwi Asistencia · Resumen ejecutivo", "Página 1 · Indicadores del periodo")
cards = [
    ("% asistencia", pct(attended/total), f"{attended} de {total} · Presente o Tarde"),
    ("% puntualidad", pct(punctual/total), f"{punctual} de {total} · Solo Presente"),
    ("Retraso promedio", f"{late_avg:.1f}".replace(".", ",") + " min", f"Sobre {len(late)} llegadas tarde"),
    ("Ausencias", str(absent), f"{len(follow)} coders con 3 o más"),
]
cw = (W-50-24)/4
for i, (label, value, note) in enumerate(cards):
    x = 25+i*(cw+8)
    box(x, 115, cw, 65, WHITE, LINE)
    txt(x+11, 131, label, 10, MUTED, True)
    txt(x+11, 153, value, 20, RED if i == 3 else BLUE, True)
    txt(x+11, 170, note, 8.5, MUTED)

box(25, 191, 388, 164, WHITE, LINE)
txt(38, 210, "¿Cómo cambia la asistencia semana a semana?", 12, INK, True)
wk = sorted(weeks)
left, right, top, bottom = 64, 390, 228, 321
for value in (0.6, 0.7, 0.8, 0.9, 1.0):
    y = bottom-(value-.6)/.4*(bottom-top)
    line(left, y, right, y)
    txt(left-5, y+3, f"{int(value*100)}%", 8, MUTED, align="right")
points = []
for i, week in enumerate(wk):
    x = left+15+i*(right-left-30)/max(1, len(wk)-1)
    y = bottom-(weeks[week]-.6)/.4*(bottom-top)
    points.append((x, y))
    txt(x, 340, week.strftime("%d/%m"), 8, MUTED, align="center")
for a, b in zip(points, points[1:]):
    line(*a, *b, BLUE, 2.5)
for (x, y), week in zip(points, wk):
    c.setFillColor(colors.HexColor(BLUE))
    c.circle(x, H-y, 3.5, fill=1, stroke=0)
    txt(x, y-7, pct(weeks[week]), 8, BLUE, True, "center")

def bars(x, y, w, h, title, values):
    box(x, y, w, h, WHITE, LINE)
    txt(x+13, y+19, title, 12, INK, True)
    ordered = sorted(values.items(), key=lambda p: (p[1], p[0]))
    step = min(17, (h-33)/max(1, len(ordered)))
    for i, (label, rate) in enumerate(ordered):
        yy = y+34+i*step
        txt(x+13, yy+3, label, 9, MUTED)
        bx, bw = x+92, w-149
        box(bx, yy-6, bw, 8, "#E8EAF2", radius=4)
        if rate:
            box(bx, yy-6, bw*rate, 8, RED if i == 0 else BLUE, radius=4)
        txt(x+w-12, yy+3, pct(rate), 9, INK, True, "right")

bars(423, 191, W-448, 164, "¿Qué clanes tienen menor asistencia?", clan_rates)
bars(25, 366, 388, 174, "¿Qué días tienen menor asistencia?", day_rates)
box(423, 366, W-448, 174, WHITE, LINE)
weak_clan = min(clan_rates, key=clan_rates.get)
weak_day = min(day_rates, key=day_rates.get)
txt(437, 386, "Lectura del periodo", 12, INK, True)
txt(437, 408, f"{weak_clan} registra la menor asistencia: {pct(clan_rates[weak_clan])}.", 10)
txt(437, 426, f"{weak_day} presenta {pct(day_rates[weak_day])} de asistencia.", 10)
txt(437, 450, "Definición de asistencia", 10, BLUE, True)
txt(437, 467, "Presente y Tarde cuentan como asistencia.", 10, MUTED)
txt(437, 483, "El denominador incluye todos los registros.", 10, MUTED)
txt(437, 508, "Filtros mostrados arriba · Selección completa", 9, MUTED)
c.showPage()

heading(2, "Coders en seguimiento", "Página 2 · Tres o más ausencias")
box(25, 115, W-50, 143, WHITE, LINE)
txt(39, 136, "Pregunta propia · ¿En qué clan se concentran más llegadas tarde?", 12, INK, True)
ordered = sorted(late_clans.items(), key=lambda p: (-p[1], p[0]))
plot_x, plot_w, base, plot_h = 54, W-108, 231, 70
for i, (clan, count) in enumerate(ordered):
    slot = plot_w/len(ordered)
    x = plot_x+i*slot+slot*.23
    height = plot_h*count/max(late_clans.values())
    box(x, base-height, slot*.54, height, BLUE if i == 0 else "#8998B3", radius=3)
    txt(x+slot*.27, base-height-4, count, 9, INK, True, "center")
    txt(x+slot*.27, 246, clan, 9, MUTED, align="center")

box(25, 269, W-50, 42+len(follow)*18, WHITE, LINE)
txt(38, 289, "¿Quién requiere seguimiento?", 12, INK, True)
cols = [38, 95, 265, 385, 475, 575, 650, 714]
labels = ["ID", "Nombre ficticio", "Clan", "Jornada", "Ausencias", "Tarde", "Min.", "Asist."]
for x, label in zip(cols, labels):
    txt(x, 306, label, 8.5, BLUE, True)
for i, (cid, n, tardies, minutes, rate) in enumerate(follow):
    y = 324+i*18
    line(38, y-12, W-38, y-12)
    info = coders[cid]
    values = [cid, info[1], info[2], info[4], n, tardies, int(minutes), pct(rate)]
    for x, value in zip(cols, values):
        txt(x, y, value, 9, RED if x == 475 else INK, x == 475)

panel_y = 324+(len(follow)-1)*18+12
box(25, panel_y, W-50, 43, PALE)
lead_clan, lead_count = ordered[0]
txt(38, panel_y+17, "Hallazgo", 10, BLUE, True)
txt(38, panel_y+35, f"{lead_clan} concentra {lead_count} de {len(late)} llegadas tarde. {follow[0][0]} acumula {follow[0][1]} ausencias.", 10, DARK)
box(25, panel_y+49, W-50, 43, "#E2F2EB")
txt(38, panel_y+66, "Recomendación para coordinación", 10, GREEN, True)
txt(38, panel_y+83, f"Priorizar contacto individual con los {len(follow)} coders en alerta, empezando por {follow[0][0]}.", 10, INK)
c.save()
print(OUTPUT)
