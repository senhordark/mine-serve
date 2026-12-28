"""Vídeo LONGO (28/12/2026): Ano Novo chegando + 15 curiosidades sobre o tempo, o calendário e os fusos.
Base: make_calor.py / make_longo.py. Desenhos originais com PIL.
Uso: python3 make_tempo.py durs d0,...,d16 [preview | i,j,...]"""
import math, sys, os
from PIL import Image, ImageDraw
import make_longo as ML
import make_corvo as C
import make_lua as L
import make_elnino as E
import make_peixe as P
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp
from make_peixe import s, pill, box

N = 15
def F(i, kind, num, title, body):
    return dict(kind=kind, dur=20.0, label=f"FATO {i:02d} / {N}", title=title, body=body, num=num)

SCENES = [
    dict(kind="hook", dur=15.0, label="EM ALTA", title="Faltam 3 dias pro Ano Novo!",
         body="15 curiosidades sobre o tempo, o calendário e a virada.", num=""),
    F(1, "orbita", "365 D 5 H 48 MIN", "Um ano não tem 365 dias", "São 365 dias, 5 horas e 48 minutos. Daí vem o bissexto."),
    F(2, "bissexto", "2100: NÃO", "A pegadinha do bissexto", "Ano de século só é bissexto se der para dividir por 400."),
    F(3, "c1582", "-10 DIAS", "Os 10 dias que sumiram", "Em 1582, depois de 4 de outubro veio o dia 15."),
    F(4, "c1752", "-11 DIAS", "Os ingleses atrasados", "O Reino Unido só mudou em 1752 e pulou 11 dias."),
    F(5, "dezembro", "DECEM = 10", "Dezembro quer dizer dez", "Era o 10º mês do calendário romano, que começava em março."),
    F(6, "primeiro", "UTC+14", "O 1º a entrar no Ano Novo", "Ilha Kiritimati (Kiribati): vira às 7h de 31/12 em Brasília."),
    F(7, "ultimo", "26 HORAS", "A virada dura 26 horas", "Os últimos: as ilhas Baker e Howland, onde não mora ninguém."),
    F(8, "samoa", "SEM DIA 30", "O país que pulou um dia", "Samoa foi de 29 direto para 31 de dezembro de 2011."),
    F(9, "fusos", "4 FUSOS", "O Brasil tem 4 fusos", "A virada começa em Noronha e termina no Acre, 3 h depois."),
    F(10, "segundo", "27 SEGUNDOS", "O segundo extra", "27 desde 1972. O último: 31/12/2016. Fim até 2035."),
    F(11, "atomo", "9.192.631.770", "O segundo é atômico", "Oscilações do átomo de césio-133 definem o segundo desde 1967."),
    F(12, "lua", "~18 HORAS", "Os dias estão crescendo", "Há 1,4 bilhão de anos, o dia tinha pouco mais de 18 horas."),
    F(13, "perielio", "147 MI KM", "Mais perto do Sol: janeiro", "Periélio em 3/1/2027. Em julho: cerca de 152 milhões de km."),
    F(14, "iss", "16 POR DIA", "16 nasceres do Sol por dia", "A estação espacial dá uma volta na Terra a cada 90 minutos."),
    F(15, "planetas", "165 ANOS", "Vênus e Netuno", "Vênus gira mais devagar do que orbita. 1 ano em Netuno: 165 anos."),
    dict(kind="outro", dur=6.0, label="E AÍ?", title="Qual te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades! Feliz Ano Novo!", num=""),
]

SUN = (255, 214, 102); RED = (235, 70, 55); BLUE = (110, 190, 255); GREEN = (80, 170, 95)
NIGHT = (20, 25, 60); NIGHT2 = (45, 30, 90); SEA = (40, 120, 190); SEA2 = (25, 80, 150); SAND = (235, 205, 140)
PAPER = (250, 248, 240); INK = (40, 40, 55); GRAYC = (150, 150, 165)
FW = [(255, 214, 102), (255, 120, 160), (120, 220, 255), (170, 255, 150), (255, 160, 80)]

def sky(d, top=200, bot=1000, gt=0):
    box(d, 40, top, 1040, bot, NIGHT, NIGHT2, n=16)
    for i in range(30):
        x = 60 + (i * 137) % 960; y = top + 20 + (i * 71) % (bot - top - 40)
        a = int(120 + 100 * math.sin(gt * 2 + i))
        d.ellipse((s(x - 3), s(y - 3), s(x + 3), s(y + 3)), fill=(255, 255, 255, max(30, a)))

def sun(d, x, y, r, gt, col=SUN):
    for k in range(12):
        a = gt * 0.5 + k * math.pi / 6
        d.line([(s(x + math.cos(a) * (r + 15)), s(y + math.sin(a) * (r + 15))),
                (s(x + math.cos(a) * (r + 50)), s(y + math.sin(a) * (r + 50)))], fill=col + (200,), width=int(s(8)))
    d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=col)

def earth(d, x, y, r, gt=0):
    d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=(50, 120, 220))
    for k, (dx, dy, rr) in enumerate([(-0.35, -0.3, 0.32), (0.3, 0.1, 0.38), (-0.1, 0.45, 0.22), (0.45, -0.45, 0.18)]):
        ox = ((dx + gt * 0.05 + 1.2) % 2.4) - 1.2
        if abs(ox) < 0.85:
            d.ellipse((s(x + ox * r - rr * r), s(y + dy * r - rr * r * 0.8), s(x + ox * r + rr * r), s(y + dy * r + rr * r * 0.8)), fill=(90, 180, 100))
    d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), outline=(200, 230, 255, 160), width=int(s(4)))

def moon(d, x, y, r):
    d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=(220, 220, 215))
    for dx, dy, rr in [(-0.3, -0.2, 0.2), (0.3, 0.3, 0.15), (0.2, -0.35, 0.12)]:
        d.ellipse((s(x + dx * r - rr * r), s(y + dy * r - rr * r), s(x + dx * r + rr * r), s(y + dy * r + rr * r)), fill=(180, 180, 175))

def clock(d, x, y, r, hh, mm, sec=None):
    d.ellipse((s(x - r - 14), s(y - r - 14), s(x + r + 14), s(y + r + 14)), fill=(120, 80, 200))
    d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=PAPER)
    for k in range(12):
        a = k * math.pi / 6
        d.line([(s(x + math.cos(a) * r * 0.82), s(y + math.sin(a) * r * 0.82)), (s(x + math.cos(a) * r * 0.95), s(y + math.sin(a) * r * 0.95))], fill=INK, width=int(s(6)))
    ah = (hh % 12 + mm / 60) / 12 * 2 * math.pi - math.pi / 2
    am = mm / 60 * 2 * math.pi - math.pi / 2
    d.line([(s(x), s(y)), (s(x + math.cos(ah) * r * 0.5), s(y + math.sin(ah) * r * 0.5))], fill=INK, width=int(s(12)))
    d.line([(s(x), s(y)), (s(x + math.cos(am) * r * 0.78), s(y + math.sin(am) * r * 0.78))], fill=INK, width=int(s(8)))
    if sec is not None:
        a = sec / 60 * 2 * math.pi - math.pi / 2
        d.line([(s(x), s(y)), (s(x + math.cos(a) * r * 0.85), s(y + math.sin(a) * r * 0.85))], fill=RED, width=int(s(4)))
    d.ellipse((s(x - 12), s(y - 12), s(x + 12), s(y + 12)), fill=RED)

def calpage(d, x, y, w, h, top, big, k=1.0, cross=False, hdr=RED):
    if k <= 0.02: return
    w2, h2 = w * k, h * k
    x0, y0 = x - w2 / 2, y - h2 / 2
    d.rounded_rectangle((s(x0 + 8), s(y0 + 10), s(x0 + w2 + 8), s(y0 + h2 + 10)), radius=s(22 * k), fill=(0, 0, 0, 70))
    d.rounded_rectangle((s(x0), s(y0), s(x0 + w2), s(y0 + h2)), radius=s(22 * k), fill=PAPER)
    d.rounded_rectangle((s(x0), s(y0), s(x0 + w2), s(y0 + h2 * 0.3)), radius=s(22 * k), fill=hdr)
    d.rectangle((s(x0), s(y0 + h2 * 0.18), s(x0 + w2), s(y0 + h2 * 0.3)), fill=hdr)
    for r_ in (0.25, 0.75):
        d.ellipse((s(x0 + w2 * r_ - 10 * k), s(y0 - 14 * k), s(x0 + w2 * r_ + 10 * k), s(y0 + 14 * k)), fill=GRAYC)
    if k > 0.6:
        ctext(d, s(x), s(y0 + h2 * 0.05), top, s(h2 * 0.16), WHITE)
        ctext(d, s(x), s(y0 + h2 * 0.36), big, s(h2 * 0.42), INK)
    if cross:
        d.line([(s(x0 + 20), s(y0 + 20)), (s(x0 + w2 - 20), s(y0 + h2 - 20))], fill=RED, width=int(s(14)))
        d.line([(s(x0 + w2 - 20), s(y0 + 20)), (s(x0 + 20), s(y0 + h2 - 20))], fill=RED, width=int(s(14)))

def arrow(d, x0, y, x1, col=WHITE):
    d.line([(s(x0), s(y)), (s(x1 - 30), s(y))], fill=col, width=int(s(12)))
    d.polygon([(s(x1), s(y)), (s(x1 - 40), s(y - 28)), (s(x1 - 40), s(y + 28))], fill=col)

def firework(d, x, y, gt, ph, col):
    p = (gt * 0.45 + ph) % 1
    if p < 0.25:
        yy = y + 300 * (1 - p / 0.25)
        d.ellipse((s(x - 6), s(yy - 6), s(x + 6), s(yy + 6)), fill=col)
        return
    q = (p - 0.25) / 0.75; R = 40 + 140 * ease_out(q); a = int(255 * (1 - q))
    for k in range(14):
        an = k * 2 * math.pi / 14
        x1 = x + math.cos(an) * R; y1 = y + math.sin(an) * R + q * q * 40
        x2 = x + math.cos(an) * R * 0.7; y2 = y + math.sin(an) * R * 0.7 + q * q * 30
        d.line([(s(x2), s(y2)), (s(x1), s(y1))], fill=col + (a,), width=int(s(6)))

def island(d, x, base, sc=1.0, palm=True):
    d.chord((s(x - 220 * sc), s(base - 80 * sc), s(x + 220 * sc), s(base + 80 * sc)), 180, 360, fill=SAND)
    if palm:
        d.line([(s(x), s(base - 60 * sc)), (s(x + 30 * sc), s(base - 260 * sc))], fill=(130, 90, 50), width=int(s(18 * sc)))
        tx, ty = x + 30 * sc, base - 260 * sc
        for k in range(5):
            an = math.pi * (1.05 + 0.22 * k)
            d.line([(s(tx), s(ty)), (s(tx + math.cos(an) * 130 * sc), s(ty + math.sin(an) * 60 * sc + 40 * sc))], fill=(60, 150, 70), width=int(s(16 * sc)))

def sea(d, top, bot, gt):
    box(d, 40, top, 1040, bot, SEA, SEA2, n=12)
    for i in range(4):
        y = top + 30 + i * 60
        for k in range(6):
            x = 80 + k * 170 + (gt * 30 + i * 50) % 170
            if x < 1000: d.arc((s(x - 30), s(y - 8), s(x + 30), s(y + 8)), 200, 340, fill=(255, 255, 255, 110), width=int(s(4)))

def station(d, x, y, sc=1.0):
    d.rectangle((s(x - 60 * sc), s(y - 14 * sc), s(x + 60 * sc), s(y + 14 * sc)), fill=(220, 220, 230))
    d.line([(s(x), s(y - 70 * sc)), (s(x), s(y + 70 * sc))], fill=(200, 200, 210), width=int(s(6 * sc)))
    for sy in (-1, 1):
        for sx in (-1, 1):
            d.rectangle((s(x + sx * 30 * sc - 26 * sc), s(y + sy * 70 * sc - 22 * sc), s(x + sx * 30 * sc + 26 * sc), s(y + sy * 70 * sc + 22 * sc)), fill=(70, 90, 170))

def atom(d, x, y, r, gt):
    for k in range(3):
        an = k * math.pi / 3
        pts = []
        for j in range(61):
            t = j / 60 * 2 * math.pi
            px, py = math.cos(t) * r, math.sin(t) * r * 0.35
            pts.append((s(x + px * math.cos(an) - py * math.sin(an)), s(y + px * math.sin(an) + py * math.cos(an))))
        d.line(pts, fill=(150, 220, 255), width=int(s(6)))
        t = gt * (2 + k * 0.5) + k
        px, py = math.cos(t) * r, math.sin(t) * r * 0.35
        ex, ey = x + px * math.cos(an) - py * math.sin(an), y + px * math.sin(an) + py * math.cos(an)
        d.ellipse((s(ex - 16), s(ey - 16), s(ex + 16), s(ey + 16)), fill=YELLOW)
    for dx, dy, c in [(-18, -10, RED), (16, -12, BLUE), (0, 16, RED), (-16, 14, BLUE), (18, 12, RED)]:
        d.ellipse((s(x + dx - 22), s(y + dy - 22), s(x + dx + 22), s(y + dy + 22)), fill=c)

def numpill(d, sc, u, x=480, y=240):
    k = ease_back((u - 0.15) / 0.12)
    if k > 0 and sc.get("num"):
        txt = sc["num"]; w = max(360, 44 * len(txt) + 90)
        pill(d, x, y, w, 116, txt, 66, k=k)

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    sc = next(x for x in SCENES if x["kind"] == kind)
    g = max(0.01, ease_back(min(1, lt / 1.2)))
    def kk(t0): return ease_back((lt - t0) / 0.6)
    crow = (930, 870, 220); flip = True
    if kind == "hook":
        sky(d, 200, 1000, gt)
        for i, (x, y) in enumerate([(220, 380), (520, 330), (800, 420), (380, 520)]):
            firework(d, x, y, gt, i * 0.27, FW[i])
        clock(d, 300, 720, 170 * g, 11, 59 - min(3, lt / 4), sec=(lt * 6) % 60)
        if kk(1.5) > 0: pill(d, 740, 640, 340, 110, "3 DIAS", 70, k=kk(1.5))
        if lt > 5: pill(d, 740, 790, 400, 96, "ANO NOVO!", 56, bg=WHITE, k=kk(5))
        crow = (900, 900, 200)
    elif kind == "outro":
        sky(d, 400, 1000, gt)
        for i, (x, y) in enumerate([(200, 600), (480, 560), (700, 650)]):
            firework(d, x, y, gt, i * 0.33, FW[i + 1])
        crow = (820, 820, 260)
    elif kind == "orbita":
        sky(d, 300, 1000, gt)
        cx, cy = 480, 650
        d.ellipse((s(cx - 380), s(cy - 220), s(cx + 380), s(cy + 220)), outline=(255, 255, 255, 120), width=int(s(4)))
        sun(d, cx, cy, 80 * g, gt)
        a = gt * 0.6
        earth(d, cx + math.cos(a) * 380, cy + math.sin(a) * 220, 50 * g, gt)
        if lt > 4: pill(d, 480, 940, 600, 90, "+ QUASE 6 HORAS", 50, bg=WHITE, k=kk(4))
    elif kind == "bissexto":
        calpage(d, 300, 600, 340, 380, "FEVEREIRO", "29", k=g)
        if lt > 3: pill(d, 720, 500, 340, 100, "2000: SIM", 54, bg=GREEN, fg=WHITE, k=kk(3))
        if lt > 5: pill(d, 720, 640, 340, 100, "1900: NÃO", 54, bg=RED, fg=WHITE, k=kk(5))
        if lt > 7: pill(d, 720, 780, 340, 100, "2100: NÃO", 54, bg=RED, fg=WHITE, k=kk(7))
    elif kind in ("c1582", "c1752"):
        a, b, m, y = ("4", "15", "OUTUBRO", "1582") if kind == "c1582" else ("2", "14", "SETEMBRO", "1752")
        calpage(d, 260, 620, 300, 340, m, a, k=g)
        if lt > 2: arrow(d, 440, 620, 560)
        calpage(d, 740, 620, 300, 340, m, b, k=kk(2.5))
        if lt > 4: pill(d, 500, 900, 300, 96, y, 58, bg=WHITE, k=kk(4))
    elif kind == "dezembro":
        meses = ["MAR", "ABR", "MAI", "JUN", "JUL", "AGO", "SET", "OUT", "NOV", "DEZ"]
        for i, m in enumerate(meses):
            x = 150 + (i % 5) * 170; y = 470 + (i // 5) * 240
            kk_ = ease_back((lt - 0.3 - i * 0.25) / 0.5)
            hl = i >= 6
            calpage(d, x, y, 140, 180, m, str(i + 1), k=kk_, hdr=(RED if i == 9 else ((200, 120, 60) if hl else (120, 80, 200))))
        if lt > 4.5: pill(d, 480, 920, 520, 96, "1º MÊS: MARÇO", 54, bg=WHITE, k=kk(4.5))
    elif kind == "primeiro":
        sky(d, 200, 760, gt); sea(d, 760, 1000, gt)
        island(d, 420, 800, 1.0 * g)
        for i, (x, y) in enumerate([(250, 380), (560, 330), (760, 450)]):
            firework(d, x, y, gt, i * 0.3, FW[i])
        if lt > 3: pill(d, 480, 950, 560, 90, "7H EM BRASÍLIA", 50, bg=WHITE, k=kk(3))
    elif kind == "ultimo":
        box(d, 40, 200, 1040, 760, (255, 170, 110), (255, 210, 150), n=14); sea(d, 760, 1000, gt)
        sun(d, 780, 700, 80, gt, col=(255, 150, 80))
        island(d, 300, 800, 0.7 * g, palm=False); island(d, 620, 820, 0.5 * g, palm=False)
        if lt > 3: pill(d, 480, 420, 480, 96, "NINGUÉM MORA", 54, bg=WHITE, k=kk(3))
    elif kind == "samoa":
        calpage(d, 190, 620, 240, 300, "DEZ 2011", "29", k=g)
        calpage(d, 480, 620, 240, 300, "DEZ 2011", "30", k=kk(1.5), cross=lt > 3)
        calpage(d, 770, 620, 240, 300, "DEZ 2011", "31", k=kk(2.2))
        if lt > 4.5: pill(d, 480, 900, 500, 96, "PULOU UM DIA", 54, bg=WHITE, k=kk(4.5))
    elif kind == "fusos":
        labs = [("NORONHA", 1), ("BRASÍLIA", 0), ("MANAUS", -1), ("ACRE", -2)]
        for i, (lb, off) in enumerate(labs):
            x = 150 + i * 220; y = 600
            kk_ = ease_back((lt - 0.2 - i * 0.4) / 0.6)
            if kk_ > 0.05:
                clock(d, x, y, 85 * min(1, kk_), (12 + off) % 12, 0)
                if kk_ > 0.6: ctext(d, s(x), s(y + 120), lb, s(40), WHITE)
                ctext(d, s(x), s(y - 165), ("+1H" if off > 0 else (f"{off}H" if off < 0 else "0H")), s(44), YELLOW)
        if lt > 4: pill(d, 480, 900, 560, 96, "3 HORAS DE VIRADA", 50, bg=WHITE, k=kk(4))
    elif kind == "segundo":
        clock(d, 480, 560, 220 * g, 11, 59, sec=(lt * 8) % 60)
        if lt > 2:
            k_ = kk(2)
            d.rounded_rectangle((s(480 - 300 * min(1, k_)), s(830), s(480 + 300 * min(1, k_)), s(950)), radius=s(20), fill=(20, 20, 30))
            if k_ > 0.6: ctext(d, s(480), s(838), "23:59:60", s(84), (120, 255, 140))
    elif kind == "atomo":
        atom(d, 480, 620, 300 * g, gt)
        if lt > 4: pill(d, 480, 950, 380, 90, "CÉSIO-133", 52, bg=WHITE, k=kk(4))
    elif kind == "lua":
        sky(d, 300, 1000, gt)
        earth(d, 300, 650, 150 * g, gt)
        mx = 700 + min(1, lt / dur) * 120
        moon(d, mx, 560, 60 * g)
        if lt > 3: arrow(d, mx + 70, 560, mx + 200, col=YELLOW)
        if lt > 5: pill(d, 560, 900, 520, 90, "+3,8 CM POR ANO", 50, bg=WHITE, k=kk(5))
    elif kind == "perielio":
        sky(d, 300, 1000, gt)
        cx, cy = 560, 650
        d.ellipse((s(cx - 420), s(cy - 220), s(cx + 360), s(cy + 220)), outline=(255, 255, 255, 110), width=int(s(4)))
        sun(d, cx - 160, cy, 90 * g, gt)
        earth(d, cx - 420 + 2, cy, 45 * g, gt)
        if lt > 2: pill(d, 300, 400, 300, 90, "JANEIRO", 50, bg=WHITE, k=kk(2))
        if lt > 4:
            earth(d, cx + 360, cy, 45 * kk(4), gt); pill(d, 820, 400, 260, 90, "JULHO", 50, bg=WHITE, k=kk(4))
    elif kind == "iss":
        sky(d, 300, 1000, gt)
        earth(d, 480, 660, 200 * g, gt)
        a = gt * 1.2
        station(d, 480 + math.cos(a) * 330, 660 + math.sin(a) * 230, 0.9)
        for k in range(8):
            an = k * math.pi / 4
            sun(d, 480 + math.cos(an) * 420, 660 + math.sin(an) * 290, 14, gt) if lt > 2 + k * 0.4 else None
    elif kind == "planetas":
        sky(d, 300, 1000, gt)
        d.ellipse((s(260 - 130 * g), s(600 - 130 * g), s(260 + 130 * g), s(600 + 130 * g)), fill=(235, 200, 130))
        for j in range(3):
            d.arc((s(160), s(520 + j * 50), s(360), s(560 + j * 50)), 200, 340, fill=(210, 170, 100), width=int(s(8)))
        k2 = kk(3)
        if k2 > 0:
            r = 120 * min(1, k2)
            d.ellipse((s(700 - r), s(640 - r), s(700 + r), s(640 + r)), fill=(70, 110, 230))
            d.arc((s(700 - r * 0.8), s(600), s(700 + r * 0.8), s(640)), 200, 340, fill=(140, 180, 255), width=int(s(8)))
        ctext(d, s(260), s(770), "VÊNUS", s(44), WHITE)
        if k2 > 0.6: ctext(d, s(700), s(800), "NETUNO", s(44), WHITE)
        crow = (930, 920, 180)
    if kind not in ("hook", "outro"):
        numpill(d, sc, u, x=480, y=240)
    paste_crow(img, s(crow[0]), s(crow[1]) + bob, s(crow[2]), gt, angle=tilt * 0.5, flip=flip)
    return img.resize((W, LH), Image.LANCZOS)

ML.SCENES = L.SCENES = C.SCENES = E.SCENES = P.SCENES = SCENES
ML.N_FATOS = N
ML.illustration = L.illustration = C.illustration = E.illustration = P.illustration = illustration
L.frame_at = C.frame_at = ML.frame_at
frame_at = ML.frame_at

if __name__ == "__main__":
    os.makedirs("outc", exist_ok=True)
    if len(sys.argv) > 2 and sys.argv[1] == "durs":
        for sc, d_ in zip(SCENES, [float(x) for x in sys.argv[2].split(",")]): sc["dur"] = d_
        sys.argv = sys.argv[:1] + sys.argv[3:]
    st = C.starts()
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        ims = []
        for i in range(len(SCENES)):
            lt = min(SCENES[i]["dur"] * 0.6, 9.0)
            ims.append(frame_at(SCENES[i], L.build_text(SCENES[i]), lt, st[i] + lt).resize((360, 640)))
        cols = 6; rows = math.ceil(len(ims) / cols)
        sh = Image.new("RGB", (360 * cols, 640 * rows)); [sh.paste(im, ((k % cols) * 360, (k // cols) * 640)) for k, im in enumerate(ims)]
        sh.save("outc/sheet.jpg", quality=85)
    else:
        only = [int(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else range(len(SCENES))
        for i in only: C.render_scene(i, st[i])
