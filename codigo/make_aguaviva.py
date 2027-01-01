"""Vídeo LONGO (01/01/2027): águas-vivas no verão (8.567 atendimentos no litoral gaúcho) — 15 curiosidades.
Base: make_eclipse.py / make_longo.py. Desenhos originais com PIL.
Uso: python3 make_aguaviva.py durs d0,...,d16 [preview | i,j,...]"""
import math, sys, os
from PIL import Image, ImageDraw
import make_tempo as T
import make_longo as ML
import make_corvo as C
import make_lua as L
import make_elnino as E
import make_peixe as P
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp
from make_peixe import s, pill, box, bubbles
from make_tempo import sky, sun, earth, arrow, SUN, RED, BLUE, GREEN, island, sea

N = 15
def F(i, kind, num, title, body):
    return dict(kind=kind, dur=20.0, label=f"FATO {i:02d} / {N}", title=title, body=body, num=num)

SCENES = [
    dict(kind="hook", dur=15.0, label="EM ALTA", title="Águas-vivas no verão!",
         body="8.567 atendimentos no litoral gaúcho de 19 a 27/12. Torres lidera.", num=""),
    F(1, "antiga", "500+ MI ANOS", "Mais velhas que dinossauros", "Fóssil de nadadora com ~505 milhões de anos, achado no Canadá."),
    F(2, "cerebro", "SEM CÉREBRO", "Sem cérebro nem coração", "Nem sangue! No lugar, uma rede de nervos pelo corpo."),
    F(3, "agua", "~95% ÁGUA", "Quase só água", "Por isso é transparente. Sem comida, algumas até encolhem."),
    F(4, "imortal", "VOLTA A PÓLIPO", "A água-viva \"imortal\"", "Turritopsis dohrnii volta a ser pólipo. Mas ainda pode morrer."),
    F(5, "olhos", "24 OLHOS", "24 olhos, zero cérebro", "Cubomedusas: 4 grupos de 6 olhos, alguns com lente."),
    F(6, "juba", "~36 M", "Tentáculos gigantes", "Juba-de-leão de 1870: corpo de 2,28 m. Maior que a baleia-azul."),
    F(7, "caravela", "NÃO É ÁGUA-VIVA", "A caravela é uma colônia", "Caravela-portuguesa: um sifonóforo, vários seres juntos."),
    F(8, "arpao", "700 NANOSSEGUNDOS", "O arpão mais rápido", "As células do tentáculo disparam com mais de 5 milhões de g."),
    F(9, "espaco", "1991", "Águas-vivas no espaço", "~2.500 pólipos no ônibus Columbia viraram ~60 mil."),
    F(10, "gfp", "NOBEL 2008", "A proteína que brilha", "GFP, da Aequorea victoria: Nobel de Química de 2008."),
    F(11, "sono", "2017", "Sem cérebro, mas dorme", "A água-viva de cabeça para baixo (Cassiopea) descansa à noite."),
    F(12, "tartaruga", "COMIDA FAVORITA", "O prato da tartaruga", "A tartaruga-de-couro ama águas-vivas. O plástico engana."),
    F(13, "comida", "1.700+ ANOS", "Água-viva no prato", "Na China, elas são pescadas há pelo menos 1.700 anos."),
    F(14, "morta", "QUEIMA MORTA", "Cuidado na areia", "Úmida, ainda queima. Não pegue nem pise, nem em pedaços!"),
    F(15, "nomura", "ATÉ 200 KG", "A gigante do Japão", "Água-viva-de-nomura: até cerca de 2 m de largura."),
    dict(kind="outro", dur=6.0, label="E AÍ?", title="Qual te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!", num=""),
]

DEEP = (20, 60, 120); DEEP2 = (8, 20, 50); PINK = (255, 170, 200); SAND = (235, 205, 150); SAND2 = (215, 180, 120)

def ocean(d, gt, top=200, bot=1000, floor=True):
    box(d, 40, top, 1040, bot, DEEP, DEEP2)
    for i in range(16):
        x = 60 + (i * 97) % 960; y = top + 30 + ((i * 61 + gt * 14) % (bot - top - 60))
        d.ellipse((s(x - 3), s(y - 3), s(x + 3), s(y + 3)), fill=(200, 230, 255, 80))
    if floor: d.rounded_rectangle((s(40), s(bot - 80), s(1040), s(bot)), radius=s(20), fill=(70, 80, 100))

def beach(d, gt, top=200, bot=1000):
    box(d, 40, top, 1040, top + 260, (140, 200, 240), (190, 225, 245))
    d.ellipse((s(820), s(top + 40), s(930), s(top + 150)), fill=SUN)
    sea(d, top + 260, top + 470, gt)
    box(d, 40, top + 470, 1040, bot, SAND, SAND2, n=10)

def jelly(d, cx, cy, r, gt, col=PINK, a=210, tl=1.0, nt=9, pulse=True, core=(255, 110, 140)):
    pul = 1 + (math.sin(gt * 3) * 0.07 if pulse else 0)
    for k in range(nt):
        x = cx - r * 0.8 + k * r * 1.6 / max(1, nt - 1)
        pts = [(s(x + math.sin(gt * 2 + j * 0.6 + k) * 12 * min(1, j / 4)), s(cy + j * 22 * tl)) for j in range(14)]
        d.line(pts, fill=col[:3] + (int(a * 0.8),), width=int(s(4)), joint="curve")
    for k in range(4):
        x = cx - r * 0.3 + k * r * 0.2
        pts = [(s(x + math.sin(gt * 1.5 + j * 0.5 + k) * 18), s(cy + j * 16 * tl)) for j in range(10)]
        d.line(pts, fill=(255, 240, 245, int(a * 0.7)), width=int(s(10)), joint="curve")
    d.chord((s(cx - r * pul), s(cy - r * 0.95), s(cx + r * pul), s(cy + r * 0.45)), 180, 360, fill=col[:3] + (a,))
    d.chord((s(cx - r * 0.75 * pul), s(cy - r * 0.75), s(cx + r * 0.75 * pul), s(cy + r * 0.35)), 180, 360, fill=(255, 255, 255, 40))
    if core: d.ellipse((s(cx - r * 0.32), s(cy - r * 0.5), s(cx + r * 0.32), s(cy - r * 0.12)), fill=core + (a,))

def turtle(d, cx, cy, sc, gt):
    col = (60, 70, 80)
    fl = math.sin(gt * 2) * 20
    d.polygon([(s(cx - 40 * sc), s(cy - 30 * sc)), (s(cx - 160 * sc), s(cy - 130 * sc - fl)), (s(cx - 90 * sc), s(cy - 10 * sc))], fill=col)
    d.polygon([(s(cx - 40 * sc), s(cy + 30 * sc)), (s(cx - 160 * sc), s(cy + 130 * sc + fl)), (s(cx - 90 * sc), s(cy + 10 * sc))], fill=col)
    d.ellipse((s(cx - 160 * sc), s(cy - 70 * sc), s(cx + 120 * sc), s(cy + 70 * sc)), fill=(50, 58, 66))
    for k in range(-2, 3):
        d.line([(s(cx - 140 * sc), s(cy + k * 22 * sc)), (s(cx + 100 * sc), s(cy + k * 22 * sc))], fill=(90, 100, 110), width=int(s(3)))
    d.ellipse((s(cx + 100 * sc), s(cy - 40 * sc), s(cx + 190 * sc), s(cy + 35 * sc)), fill=col)
    d.ellipse((s(cx + 150 * sc), s(cy - 20 * sc), s(cx + 166 * sc), s(cy - 4 * sc)), fill=WHITE)

def bag(d, cx, cy, sc, gt):
    w = math.sin(gt * 2) * 10
    d.polygon([(s(cx - 70 * sc), s(cy - 60 * sc)), (s(cx + 70 * sc), s(cy - 60 * sc)), (s(cx + 80 * sc + w), s(cy + 110 * sc)), (s(cx - 80 * sc + w), s(cy + 110 * sc))], fill=(235, 240, 245, 150))
    d.arc((s(cx - 60 * sc), s(cy - 110 * sc), s(cx - 10 * sc), s(cy - 40 * sc)), 180, 360, fill=(235, 240, 245, 180), width=int(s(8)))
    d.arc((s(cx + 10 * sc), s(cy - 110 * sc), s(cx + 60 * sc), s(cy - 40 * sc)), 180, 360, fill=(235, 240, 245, 180), width=int(s(8)))

def rocket(d, x, y, sc=1.0):
    d.rounded_rectangle((s(x - 45 * sc), s(y - 160 * sc), s(x + 45 * sc), s(y + 120 * sc)), radius=s(40 * sc), fill=(235, 235, 245))
    d.polygon([(s(x - 45 * sc), s(y - 120 * sc)), (s(x + 45 * sc), s(y - 120 * sc)), (s(x), s(y - 230 * sc))], fill=(220, 70, 70))
    d.polygon([(s(x - 45 * sc), s(y + 40 * sc)), (s(x - 100 * sc), s(y + 140 * sc)), (s(x - 45 * sc), s(y + 120 * sc))], fill=(200, 60, 60))
    d.polygon([(s(x + 45 * sc), s(y + 40 * sc)), (s(x + 100 * sc), s(y + 140 * sc)), (s(x + 45 * sc), s(y + 120 * sc))], fill=(200, 60, 60))
    d.ellipse((s(x - 25 * sc), s(y - 90 * sc), s(x + 25 * sc), s(y - 40 * sc)), fill=(120, 190, 240))

def numpill(d, sc, u, x=480, y=240):
    k = ease_back((u - 0.15) / 0.12)
    if k > 0 and sc.get("num"):
        txt = sc["num"]; w = max(360, 40 * len(txt) + 90)
        pill(d, x, y, min(w, 820), 116, txt, 66 if len(txt) < 15 else 56, k=k)

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    sc = next(x for x in SCENES if x["kind"] == kind)
    g = max(0.01, ease_back(min(1, lt / 1.2)))
    def kk(t0): return ease_back((lt - t0) / 0.6)
    crow = (930, 870, 220); flip = True
    if kind == "hook":
        beach(d, gt)
        for k in range(5):
            jx = 120 + k * 170; jy = 540 + math.sin(gt * 1.5 + k) * 20
            jelly(d, jx, jy, 55 * g, gt + k, tl=0.35, nt=6)
        if kk(4) > 0: pill(d, 330, 800, 460, 100, "8.567 CASOS", 58, k=kk(4))
        if kk(7) > 0: pill(d, 330, 910, 460, 90, "LITORAL GAÚCHO", 48, bg=WHITE, k=kk(7))
        crow = (850, 760, 220)
    elif kind == "outro":
        ocean(d, gt, 400, 1000)
        jelly(d, 380, 600, 140, gt)
        crow = (820, 820, 260)
    elif kind == "antiga":
        ocean(d, gt)
        jelly(d, 300, 470, 120 * g, gt, tl=0.8)
        if lt > 3:
            k = kk(3)
            d.rounded_rectangle((s(560), s(560), s(560 + 360 * k), s(880)), radius=s(20), fill=(150, 130, 105))
            d.chord((s(620), s(620), s(620 + 240 * k), s(760)), 180, 360, outline=(90, 75, 60), width=int(s(6)))
            for j in range(7):
                x = 640 + j * 34 * k
                d.line([(s(x), s(690)), (s(x + 8), s(820))], fill=(90, 75, 60), width=int(s(4)))
        if lt > 6: pill(d, 740, 940, 340, 76, "> DINOSSAUROS", 40, bg=WHITE, k=kk(6))
    elif kind == "cerebro":
        ocean(d, gt)
        jelly(d, 420, 500, 200 * g, gt, a=170, tl=1.1, core=None)
        cx, cy = 420, 420
        for k in range(12):
            a = k / 12 * math.pi
            d.line([(s(cx), s(cy)), (s(cx - math.cos(a) * 170), s(cy - math.sin(a) * 90 + 40))], fill=(255, 255, 160, 160), width=int(s(3)))
        for i, t in enumerate(("CÉREBRO", "CORAÇÃO", "SANGUE")):
            if lt > 3 + i * 2:
                k = kk(3 + i * 2); y = 720 + i * 90
                pill(d, 720, y, 320, 74, t, 40, bg=WHITE, k=k)
                d.line([(s(590), s(y - 20)), (s(850), s(y + 20))], fill=RED, width=int(s(8)))
    elif kind == "agua":
        ocean(d, gt)
        jelly(d, 330, 480, 170 * g, gt, col=(190, 225, 255), a=110, core=(200, 230, 255))
        if lt > 3:
            k = kk(3); x0, y0 = 650, 420
            d.rounded_rectangle((s(x0), s(y0), s(x0 + 180), s(y0 + 400)), radius=s(20), outline=WHITE, width=int(s(6)))
            fill = min(1, (lt - 3) / 2.5) * 0.95
            d.rounded_rectangle((s(x0 + 10), s(y0 + 390 - 380 * fill), s(x0 + 170), s(y0 + 390)), radius=s(14), fill=(90, 170, 255))
            if lt > 5.5: ctext(d, s(x0 + 90), s(y0 + 150), "95%", s(54), WHITE)
    elif kind == "imortal":
        ocean(d, gt)
        ph = (lt / 3.5) % 3
        cx, cy = 480, 520
        if ph < 1: jelly(d, cx, cy, 130 * g, gt)
        elif ph < 2:
            k = ph - 1
            jelly(d, cx, cy + 200 * k, 130 * (1 - k), gt, a=int(210 * (1 - k)))
            ML.polyp(d, cx, 910, 0.5 + 1.0 * k, gt)
        else:
            k = ph - 2
            ML.polyp(d, cx, 910, 1.5, gt)
            jelly(d, cx, 740 - 220 * k, 40 + 90 * k, gt)
        d.arc((s(200), s(330), s(760), s(900)), 200, 330, fill=(255, 255, 255, 120), width=int(s(6)))
    elif kind == "olhos":
        ocean(d, gt)
        cx, cy, w = 440, 560, 220 * g
        d.rounded_rectangle((s(cx - w), s(cy - w * 0.9), s(cx + w), s(cy + w * 0.5)), radius=s(50), fill=(200, 230, 255, 150))
        for k in range(4):
            x = cx - w + 20 + k * (2 * w - 40) / 3
            pts = [(s(x + math.sin(gt * 2 + j * 0.5 + k) * 14), s(cy + w * 0.5 + j * 24)) for j in range(12)]
            d.line(pts, fill=(220, 240, 255, 180), width=int(s(6)), joint="curve")
        n = int(min(24, max(0, (lt - 1.5) * 6)))
        for i in range(n):
            grp, j = divmod(i, 6)
            gx = cx - w * 0.7 + grp * w * 0.47; gy = cy - 30
            ex = gx + (j % 3) * 26 - 26; ey = gy + (j // 3) * 30
            d.ellipse((s(ex - 10), s(ey - 10), s(ex + 10), s(ey + 10)), fill=(20, 20, 30))
            d.ellipse((s(ex - 4), s(ey - 6), s(ex + 2), s(ey)), fill=WHITE)
    elif kind == "juba":
        ocean(d, gt, floor=False)
        cx, cy = 300, 330
        tl = min(1, lt / 4)
        for k in range(16):
            x = cx - 90 + k * 12
            pts = [(s(x + j * 36 * tl + math.sin(gt * 1.5 + j * 0.4 + k) * 16), s(cy + j * 30 * tl + k * 2)) for j in range(18)]
            d.line(pts, fill=(255, 150, 80, 180), width=int(s(4)), joint="curve")
        d.chord((s(cx - 120), s(cy - 100), s(cx + 120), s(cy + 50)), 180, 360, fill=(230, 110, 50))
        if lt > 5:
            k = kk(5)
            ML.whale(d, 620, 880, 0.55 * k, gt)
            pill(d, 780, 740, 300, 74, "BALEIA-AZUL", 40, bg=WHITE, k=k)
    elif kind == "caravela":
        ocean(d, gt, top=380, floor=False)
        box(d, 40, 200, 1040, 380, (140, 200, 240), (190, 225, 245), n=8)
        cx, cy = 440, 380
        for k in range(14):
            x = cx - 100 + k * 16
            pts = [(s(x + math.sin(gt * 2 + j * 0.5 + k) * 10), s(cy + 40 + j * 38 * g)) for j in range(15)]
            d.line(pts, fill=(120, 110, 230, 200), width=int(s(4)), joint="curve")
        d.ellipse((s(cx - 150 * g), s(cy - 80 * g), s(cx + 150 * g), s(cy + 60 * g)), fill=(170, 150, 240, 220))
        d.chord((s(cx - 110 * g), s(cy - 150 * g), s(cx + 110 * g), s(cy - 10 * g)), 180, 360, fill=(230, 120, 200, 220))
        if lt > 4: pill(d, 760, 620, 320, 74, "COLÔNIA", 44, bg=WHITE, k=kk(4))
    elif kind == "arpao":
        ocean(d, gt)
        cx, cy = 480, 600
        d.ellipse((s(cx - 190 * g), s(cy - 160 * g), s(cx + 190 * g), s(cy + 160 * g)), fill=(255, 190, 210, 200))
        d.ellipse((s(cx - 70), s(cy - 40), s(cx + 70), s(cy + 100)), fill=(200, 110, 160))
        ph = (lt % 3) / 3
        if ph < 0.4:
            for j in range(8):
                a = j / 8 * 2 * math.pi
                d.arc((s(cx - 40 + 30 * math.cos(a)), s(cy - 60 + 30 * math.sin(a)), s(cx + 40 + 30 * math.cos(a)), s(cy + 20 + 30 * math.sin(a))), 0, 180, fill=(255, 255, 255), width=int(s(3)))
        else:
            ln = min(1, (ph - 0.4) * 8) * 380
            d.line([(s(cx), s(cy - 40)), (s(cx), s(cy - 40 - ln))], fill=WHITE, width=int(s(6)))
            tip = cy - 40 - ln
            d.polygon([(s(cx - 18), s(tip + 30)), (s(cx + 18), s(tip + 30)), (s(cx), s(tip - 10))], fill=YELLOW)
        if lt > 5: pill(d, 480, 930, 520, 80, "+5 MILHÕES DE g", 46, bg=WHITE, k=kk(5))
    elif kind == "espaco":
        box(d, 40, 200, 1040, 1000, (15, 15, 40), (5, 5, 20))
        for i in range(40):
            x = 60 + (i * 137) % 960; y = 220 + (i * 71) % 760
            d.ellipse((s(x - 2), s(y - 2), s(x + 2), s(y + 2)), fill=(255, 255, 255, 120 + (i * 37) % 130))
        earth(d, 180, 880, 170)
        rocket(d, 470, 560 - min(1, lt / 4) * 80, 1.2 * g)
        if lt > 3:
            n = int(min(12, (lt - 3) * 3))
            for i in range(n):
                jelly(d, 680 + (i % 4) * 80, 360 + (i // 4) * 120, 28, gt + i, tl=0.2, nt=4)
        if lt > 7: pill(d, 800, 760, 300, 80, "~60 MIL", 48, k=kk(7))
    elif kind == "gfp":
        box(d, 40, 200, 1040, 1000, (10, 20, 30), (0, 5, 10))
        glow = 0.5 + 0.5 * math.sin(gt * 2)
        for r in range(5, 0, -1):
            d.ellipse((s(350 - 60 * r), s(520 - 50 * r), s(350 + 60 * r), s(520 + 50 * r)), fill=(60, 255, 120, int(12 * glow)))
        jelly(d, 350, 520, 150 * g, gt, col=(170, 255, 190), a=150, core=(80, 255, 120))
        if lt > 3:
            k = kk(3)
            d.ellipse((s(720 - 90 * k), s(690), s(720 + 90 * k), s(760)), fill=(230, 230, 240))
            d.rounded_rectangle((s(700), s(440), s(740), s(700)), radius=s(10), fill=(200, 200, 210))
            for i in range(5):
                x = 690 + (i * 23) % 60; y = 600 + (i * 17) % 60
                d.ellipse((s(x), s(y), s(x + 14), s(y + 14)), fill=(80, 255, 120, int(255 * glow)))
    elif kind == "sono":
        box(d, 40, 200, 1040, 1000, (15, 20, 60), (5, 8, 30))
        d.ellipse((s(780), s(260), s(880), s(360)), fill=(245, 240, 210))
        d.ellipse((s(810), s(250), s(910), s(350)), fill=(15, 20, 60))
        box(d, 40, 880, 1040, 1000, SAND, SAND2, n=6)
        cx, cy = 450, 820
        pul = 1 + math.sin(gt * (1.0 if lt > 4 else 3)) * 0.05
        for k in range(8):
            a = math.pi * (0.1 + 0.8 * k / 7)
            pts = [(s(cx + math.cos(a) * (60 + j * 18)), s(cy - math.sin(a) * (40 + j * 14))) for j in range(8)]
            d.line(pts, fill=(150, 200, 170), width=int(s(12)), joint="curve")
        d.chord((s(cx - 150 * pul), s(cy - 20), s(cx + 150 * pul), s(cy + 100)), 0, 180, fill=(200, 180, 140))
        if lt > 4:
            for i in range(3):
                z = (gt * 0.6 + i / 3) % 1
                ctext(d, s(cx + 160 + i * 50), s(620 - z * 200), "Z", s(50 + i * 10), (255, 255, 255))
    elif kind == "tartaruga":
        ocean(d, gt, floor=False)
        turtle(d, 330, 560, 1.2 * g, gt)
        jelly(d, 700, 420, 70, gt, tl=0.6)
        if lt > 5:
            k = kk(5)
            bag(d, 770, 740, 1.0 * k, gt)
            pill(d, 770, 930, 300, 74, "PLÁSTICO!", 42, bg=RED, fg=WHITE, k=k)
    elif kind == "comida":
        box(d, 40, 200, 1040, 1000, (250, 230, 200), (235, 205, 165))
        cx, cy = 450, 620
        d.ellipse((s(cx - 300 * g), s(cy - 110 * g), s(cx + 300 * g), s(cy + 110 * g)), fill=(250, 250, 252))
        d.ellipse((s(cx - 240 * g), s(cy - 80 * g), s(cx + 240 * g), s(cy + 80 * g)), fill=(230, 235, 240))
        for i in range(14):
            x = cx - 180 + (i * 53) % 360; y = cy - 40 + (i * 29) % 80
            d.arc((s(x - 50), s(y - 12), s(x + 50), s(y + 12)), 180 + (i * 30) % 90, 360, fill=(230, 190, 140), width=int(s(10)))
        for i in range(6):
            x = cx - 120 + i * 50
            d.ellipse((s(x - 10), s(cy - 30 + (i % 2) * 30), s(x + 10), s(cy - 10 + (i % 2) * 30)), fill=(90, 170, 80))
        if lt > 3:
            k = kk(3)
            d.line([(s(700), s(330)), (s(560), s(620))], fill=(140, 90, 50), width=int(s(12 * k)))
            d.line([(s(760), s(340)), (s(590), s(630))], fill=(140, 90, 50), width=int(s(12 * k)))
    elif kind == "morta":
        box(d, 40, 200, 1040, 480, (140, 200, 240), (190, 225, 245), n=8)
        sea(d, 480, 620, gt)
        box(d, 40, 620, 1040, 1000, SAND, SAND2, n=10)
        cx, cy = 400, 800
        d.ellipse((s(cx - 170 * g), s(cy - 60 * g), s(cx + 170 * g), s(cy + 60 * g)), fill=(200, 190, 230, 200))
        for k in range(6):
            pts = [(s(cx + 120 + j * 20), s(cy + (k - 3) * 14 + math.sin(j + k) * 10)) for j in range(10)]
            d.line(pts, fill=(200, 190, 230, 200), width=int(s(4)), joint="curve")
        if lt > 3:
            k = kk(3)
            d.ellipse((s(680 - 120 * k), s(680), s(680 + 120 * k), s(920)), outline=RED, width=int(s(12)))
            d.line([(s(600), s(700)), (s(760), s(900))], fill=RED, width=int(s(12 * k)))
            pill(d, 680, 340, 360, 80, "NÃO TOQUE!", 46, bg=RED, fg=WHITE, k=k)
    elif kind == "nomura":
        ocean(d, gt, floor=False)
        jelly(d, 380, 470, 250 * g, gt, col=(235, 200, 160), a=200, tl=1.0, nt=12, core=(210, 150, 110))
        if lt > 4:
            k = kk(4)
            x, y = 840, 740
            for dx in (-50, 0, 50):
                d.ellipse((s(x + dx - 18 * k), s(y - 120 * k), s(x + dx + 18 * k), s(y - 84 * k)), fill=WHITE)
                d.rounded_rectangle((s(x + dx - 16 * k), s(y - 80 * k), s(x + dx + 16 * k), s(y + 20 * k)), radius=s(12), fill=WHITE)
            pill(d, 840, 860, 300, 70, "≈ 3 ADULTOS", 38, bg=WHITE, k=k)
        crow = (930, 560, 200)
    if kind not in ("hook", "outro"):
        numpill(d, sc, u, x=480, y=240)
    paste_crow(img, s(crow[0]), s(crow[1]) + bob, s(crow[2]), gt, angle=tilt * 0.5, flip=flip)
    return img.resize((W, LH), Image.LANCZOS)

ML.SCENES = L.SCENES = C.SCENES = E.SCENES = P.SCENES = T.SCENES = SCENES
ML.N_FATOS = N
ML.illustration = L.illustration = C.illustration = E.illustration = P.illustration = T.illustration = illustration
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
