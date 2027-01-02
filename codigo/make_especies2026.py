"""Bichos novos de 2026 (retrospectiva das espécies descobertas) — 02/01/2027, base make_perielio.py.
Fontes: KCRA/CNN (30/12/2026), Butler/Mongabay (31/12/2026), UC Berkeley/EurekAlert, Discover Wildlife,
Smithsonian, Mongabay, Field Museum, CBS, Macquarie Univ., UAH, Auburn, Yale.
Uso: python3 make_especies2026.py durs d0,...,d7 [preview | i,j,...]"""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
import make_geminidas as G
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp
from make_geminidas import s, pill, DARKT, RED, ORANGE

SEA = (30, 80, 150); DEEP = (15, 25, 70); SAND = (225, 200, 150); ICE = (225, 240, 255)
GREEN = (60, 150, 90); GREEN2 = (35, 105, 65); BLUE = (90, 170, 255); CAVE = (55, 45, 60)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA · RETROSPECTIVA 2026", title="Os bichos novos de 2026!",
         body="As espécies que a ciência descobriu no ano que passou."),
    dict(kind="pinguim", dur=5.0, label="FATO 01 / 06", title="Pinguim novo!",
         body="O 1º em mais de 100 anos: um pinguim-gentoo das Ilhas Kerguelen, achado pelo genoma."),
    dict(kind="tubarao", dur=5.0, label="FATO 02 / 06", title="O tubarão que anda",
         body="Hemiscyllium dudgeonae (Papua-Nova Guiné) usa as nadadeiras como pernas na maré baixa."),
    dict(kind="polvo", dur=5.0, label="FATO 03 / 06", title="Polvo azul mini",
         body="Do tamanho de uma bolinha de golfe, a ~1.770 m de fundo, perto de Galápagos."),
    dict(kind="aranha", dur=5.0, label="FATO 04 / 06", title="Aranha catapulta",
         body="Na Austrália, a teia dela lança formigas a até 140 vezes a força da gravidade."),
    dict(kind="peixe", dur=5.0, label="FATO 05 / 06", title="Peixe sem olhos",
         body="O “peixe-demônio” de uma caverna do Alabama (EUA): sem olhos e sem cor."),
    dict(kind="macaco", dur=5.0, label="FATO 06 / 06", title="Macaco de boca laranja",
         body="O likweli, do Congo: só a 5ª espécie nova de macaco africano em 75 anos."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual curiosidade te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = G.SCENES = SCENES


def panel(d, top, bot=None, y0=160, y1=1000):
    """painel arredondado com degradê vertical top->bot."""
    bot = bot or top
    n = 40
    for i in range(n):
        c = lerp(top, bot, i / (n - 1))
        ya = y0 + (y1 - y0) * i / n; yb = y0 + (y1 - y0) * (i + 1) / n + 1
        d.rectangle((s(40), s(ya), s(1040), s(yb)), fill=c + (225,))
    # cantos arredondados: máscara simples com a cor de fundo transparente não é possível, então contorno
    d.rounded_rectangle((s(40), s(y0), s(1040), s(y1)), radius=s(40), outline=(255, 255, 255, 60), width=int(s(4)))


def bubbles(d, gt, n=10, x0=80, x1=1000, y0=200, y1=980):
    for i in range(n):
        p = (gt * 0.25 + i * 0.173) % 1
        x = x0 + (i * 211) % (x1 - x0) + math.sin(gt * 2 + i) * 10
        y = y1 - (y1 - y0) * p
        r = 6 + (i % 3) * 4
        d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), outline=(255, 255, 255, 150), width=int(s(3)))


def penguin(d, x, y, sc, gt, flip=False):
    sw = math.sin(gt * 3) * 4
    f = -1 if flip else 1
    d.ellipse((s(x - 70 * sc), s(y - 120 * sc), s(x + 70 * sc), s(y + 120 * sc)), fill=(30, 35, 50))
    d.ellipse((s(x - 48 * sc), s(y - 60 * sc), s(x + 48 * sc), s(y + 112 * sc)), fill=WHITE)
    d.ellipse((s(x - 45 * sc), s(y - 150 * sc), s(x + 45 * sc), s(y - 60 * sc)), fill=(30, 35, 50))
    # mancha branca acima do olho (gentoo)
    d.ellipse((s(x + f * 2 * sc), s(y - 135 * sc), s(x + f * 38 * sc), s(y - 118 * sc)), fill=WHITE)
    d.ellipse((s(x + f * 18 * sc - 7 * sc), s(y - 118 * sc), s(x + f * 18 * sc + 7 * sc), s(y - 104 * sc)), fill=(10, 10, 10))
    bx = x + f * 42 * sc
    d.polygon([(s(bx), s(y - 112 * sc)), (s(bx + f * 40 * sc), s(y - 102 * sc)), (s(bx), s(y - 92 * sc))], fill=(255, 110, 40))
    for sgn in (-1, 1):
        d.polygon([(s(x + sgn * 62 * sc), s(y - 50 * sc)), (s(x + sgn * (95 * sc)), s(y + (40 + sw) * sc)), (s(x + sgn * 60 * sc), s(y + 30 * sc))], fill=(30, 35, 50))
        d.ellipse((s(x + sgn * 30 * sc - 28 * sc), s(y + 108 * sc), s(x + sgn * 30 * sc + 28 * sc), s(y + 132 * sc)), fill=(255, 110, 40))


def shark(d, x, y, sc, gt):
    st = math.sin(gt * 4)
    body = (205, 175, 130); dot = (120, 85, 55)
    d.ellipse((s(x - 220 * sc), s(y - 45 * sc), s(x + 120 * sc), s(y + 45 * sc)), fill=body)
    d.polygon([(s(x - 200 * sc), s(y - 15 * sc)), (s(x - 380 * sc), s(y - 5 * sc + st * 10)), (s(x - 200 * sc), s(y + 25 * sc))], fill=body)
    d.polygon([(s(x - 60 * sc), s(y - 40 * sc)), (s(x - 20 * sc), s(y - 90 * sc)), (s(x + 10 * sc), s(y - 38 * sc))], fill=body)
    d.polygon([(s(x - 180 * sc), s(y - 30 * sc)), (s(x - 150 * sc), s(y - 70 * sc)), (s(x - 130 * sc), s(y - 30 * sc))], fill=body)
    # nadadeiras-perna, alternando
    for k, (fx, ph) in enumerate([(50, 0), (-110, math.pi)]):
        a = math.sin(gt * 4 + ph) * 20
        d.polygon([(s(x + fx * sc), s(y + 25 * sc)), (s(x + (fx + a - 30) * sc), s(y + 95 * sc)), (s(x + (fx + a + 35) * sc), s(y + 95 * sc))], fill=(185, 150, 105))
    for i in range(14):
        px = x - 190 * sc + (i * 37 % 290) * sc; py = y - 28 * sc + (i * 23 % 56) * sc
        d.ellipse((s(px - 6 * sc), s(py - 6 * sc), s(px + 6 * sc), s(py + 6 * sc)), fill=dot)
    # "dragona" (mancha escura com borda branca)
    d.ellipse((s(x + 20 * sc), s(y - 30 * sc), s(x + 70 * sc), s(y + 10 * sc)), fill=(40, 30, 30), outline=WHITE, width=int(s(4)))
    d.ellipse((s(x + 88 * sc), s(y - 22 * sc), s(x + 104 * sc), s(y - 6 * sc)), fill=(15, 15, 15))


def octopus(d, x, y, sc, gt):
    col = (70, 140, 255); col2 = (50, 40, 120)
    for i in range(8):
        a = math.radians(200 + i * 20)
        pts = []
        for k in range(8):
            r = (70 + k * 18) * sc
            aa = a + math.sin(gt * 2 + i + k * 0.5) * 0.15
            pts.append((s(x + math.cos(aa) * r * 0.9), s(y + 40 * sc + abs(math.sin(aa)) * r * 0.4 + k * 6 * sc)))
        d.line(pts, fill=col, width=int(s(22 * sc)), joint="curve")
    d.ellipse((s(x - 95 * sc), s(y - 110 * sc), s(x + 95 * sc), s(y + 70 * sc)), fill=col)
    d.ellipse((s(x - 60 * sc), s(y - 85 * sc), s(x - 10 * sc), s(y - 40 * sc)), fill=(140, 195, 255))
    for ex in (-38, 38):
        d.ellipse((s(x + ex * sc - 16 * sc), s(y + 5 * sc), s(x + ex * sc + 16 * sc), s(y + 37 * sc)), fill=WHITE)
        d.ellipse((s(x + ex * sc - 8 * sc), s(y + 14 * sc), s(x + ex * sc + 8 * sc), s(y + 32 * sc)), fill=col2)


def golfball(d, x, y, r):
    d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=(245, 245, 245))
    for i in range(9):
        a = i * 0.7; rr = r * (0.3 + 0.5 * ((i * 37) % 10) / 10)
        px, py = x + math.cos(a) * rr, y + math.sin(a) * rr
        d.ellipse((s(px - 5), s(py - 5), s(px + 5), s(py + 5)), fill=(200, 200, 210))


def ant(d, x, y, sc, rot=0.0):
    c = (120, 200, 80)
    for k, rr in enumerate([10, 8, 13]):
        ox = (k - 1) * 20 * sc
        px, py = x + math.cos(rot) * ox, y + math.sin(rot) * ox
        d.ellipse((s(px - rr * sc), s(py - rr * sc * 0.8), s(px + rr * sc), s(py + rr * sc * 0.8)), fill=c)
    for k in range(3):
        ox = (k - 1) * 8 * sc
        px, py = x + math.cos(rot) * ox, y + math.sin(rot) * ox
        d.line([(s(px - 14 * sc), s(py - 14 * sc)), (s(px + 14 * sc), s(py + 14 * sc))], fill=c, width=int(s(3)))


def spider(d, x, y, sc, gt):
    c = (60, 50, 45)
    for sgn in (-1, 1):
        for k in range(4):
            a = math.radians(-50 + k * 33) + math.sin(gt * 3 + k) * 0.05
            kx = x + sgn * math.cos(a) * 45 * sc; ky = y + math.sin(a) * 45 * sc - 20 * sc
            ex = x + sgn * math.cos(a) * 85 * sc; ey = y + math.sin(a) * 60 * sc + 25 * sc
            d.line([(s(x), s(y)), (s(kx), s(ky)), (s(ex), s(ey))], fill=c, width=int(s(6 * sc)))
    d.ellipse((s(x - 40 * sc), s(y - 10 * sc), s(x + 40 * sc), s(y + 60 * sc)), fill=(200, 170, 90))
    d.ellipse((s(x - 25 * sc), s(y - 40 * sc), s(x + 25 * sc), s(y + 5 * sc)), fill=c)
    for ex in (-9, 9):
        d.ellipse((s(x + ex * sc - 5 * sc), s(y - 30 * sc), s(x + ex * sc + 5 * sc), s(y - 20 * sc)), fill=WHITE)


def cavefish(d, x, y, sc, gt):
    body = (245, 225, 230); fin = (235, 200, 215)
    w = math.sin(gt * 3) * 12
    d.polygon([(s(x - 150 * sc), s(y)), (s(x - 250 * sc), s(y - 60 * sc + w)), (s(x - 240 * sc), s(y + 60 * sc + w))], fill=fin)
    d.ellipse((s(x - 180 * sc), s(y - 60 * sc), s(x + 170 * sc), s(y + 60 * sc)), fill=body)
    d.polygon([(s(x - 60 * sc), s(y - 55 * sc)), (s(x - 10 * sc), s(y - 110 * sc)), (s(x + 40 * sc), s(y - 55 * sc))], fill=fin)
    # cérebro visível (leve rosado) e sem olhos
    d.ellipse((s(x + 70 * sc), s(y - 40 * sc), s(x + 120 * sc), s(y - 5 * sc)), fill=(240, 170, 190))
    d.arc((s(x + 110 * sc), s(y - 5 * sc), s(x + 165 * sc), s(y + 35 * sc)), 20, 120, fill=(180, 130, 150), width=int(s(4)))


def monkey(d, x, y, sc, gt):
    blk = (25, 25, 30); org = (255, 160, 70)
    tail = [(s(x + 60 * sc + k * 14 * sc), s(y + 100 * sc + math.sin(gt * 2 + k * 0.4) * 20 * sc + k * 8 * sc)) for k in range(14)]
    d.line(tail, fill=blk, width=int(s(14 * sc)), joint="curve")
    d.ellipse((s(x - 90 * sc), s(y - 10 * sc), s(x + 90 * sc), s(y + 190 * sc)), fill=blk)
    d.ellipse((s(x - 85 * sc), s(y - 170 * sc), s(x + 85 * sc), s(y + 10 * sc)), fill=blk)
    d.ellipse((s(x - 50 * sc), s(y - 120 * sc), s(x + 50 * sc), s(y - 10 * sc)), fill=(70, 60, 60))
    # boca laranja
    d.ellipse((s(x - 42 * sc), s(y - 60 * sc), s(x + 42 * sc), s(y - 8 * sc)), fill=org)
    d.ellipse((s(x - 20 * sc), s(y - 40 * sc), s(x + 20 * sc), s(y - 18 * sc)), fill=(120, 40, 30))
    for ex in (-24, 24):
        d.ellipse((s(x + ex * sc - 12 * sc), s(y - 105 * sc), s(x + ex * sc + 12 * sc), s(y - 81 * sc)), fill=WHITE)
        d.ellipse((s(x + ex * sc - 6 * sc), s(y - 99 * sc), s(x + ex * sc + 6 * sc), s(y - 87 * sc)), fill=blk)


def leaf(d, x, y, r, rot, col=GREEN):
    pts = [(s(x + math.cos(rot) * r), s(y + math.sin(rot) * r)), (s(x + math.cos(rot + 1.9) * r * 0.45), s(y + math.sin(rot + 1.9) * r * 0.45)),
           (s(x - math.cos(rot) * r), s(y - math.sin(rot) * r)), (s(x + math.cos(rot - 1.9) * r * 0.45), s(y + math.sin(rot - 1.9) * r * 0.45))]
    d.polygon(pts, fill=col)


def roar(d, x, y, gt):
    for k in range(3):
        p = (gt * 1.2 + k / 3) % 1
        r = 40 + p * 150
        d.arc((s(x - r), s(y - r), s(x + r), s(y + r)), -40, 40, fill=(255, 255, 255, int(220 * (1 - p))), width=int(s(8)))


def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        panel(d, (60, 130, 190), (40, 110, 80))
        penguin(d, 240, 560, 0.9, gt)
        octopus(d, 800, 380, 0.75, gt)
        spider(d, 820, 760, 0.9, gt)
        k = ease_back((u - 0.1) / 0.3) if kind == "hook" else 1
        if k > 0: pill(d, 560, 250, 600, 110, "NOVOS EM 2026", 62, k=k)
        paste_crow(img, s(500), s(800) + bob, s(330), gt, angle=tilt)
    elif kind == "pinguim":
        panel(d, (120, 180, 230), (200, 225, 245))
        d.rectangle((s(40), s(820), s(1040), s(1000)), fill=ICE + (255,))
        for i, (px, sc) in enumerate([(230, 0.7), (420, 0.7), (640, 0.95)]):
            penguin(d, px, 680 if i < 2 else 620, sc, gt + i)
        k = ease_back((u - 0.25) / 0.3)
        if k > 0:
            pill(d, 640, 300, 200, 80, "NOVO!", 48, bg=RED, fg=WHITE, k=k)
        k2 = ease_back((u - 0.45) / 0.3)
        if k2 > 0: pill(d, 380, 900, 480, 100, "+100 ANOS", 64, k=k2)
        paste_crow(img, s(900), s(870) + bob, s(210), gt, angle=tilt * 0.5, flip=True)
    elif kind == "tubarao":
        panel(d, (90, 170, 210), (60, 130, 170))
        d.rounded_rectangle((s(40), s(800), s(1040), s(1000)), radius=s(40), fill=SAND + (255,)); d.ellipse((s(60), s(740), s(1020), s(880)), fill=SAND + (255,))
        for i in range(6):
            leaf(d, 100 + i * 170, 760, 50, -1.3 + math.sin(gt + i) * 0.1, GREEN2)
        xs = 520 + ((gt * 40) % 160) - 80
        shark(d, xs, 620, 1.0, gt)
        k = ease_back((u - 0.35) / 0.3)
        if k > 0: pill(d, 500, 280, 760, 110, "ANDA COM AS NADADEIRAS", 46, k=k)
        paste_crow(img, s(920), s(420) + bob, s(190), gt, angle=tilt * 0.5, flip=True)
    elif kind == "polvo":
        panel(d, (25, 45, 110), DEEP)
        bubbles(d, gt)
        octopus(d, 420, 520, 1.0, gt)
        k = ease_back((u - 0.25) / 0.3)
        if k > 0:
            golfball(d, 800, 560, 70 * min(1, k))
            ctext(d, s(800), s(650), "= bola de golfe", s(38), WHITE)
        k2 = ease_back((u - 0.45) / 0.3)
        if k2 > 0: pill(d, 540, 250, 420, 110, "~1.770 m", 72, k=k2)
        paste_crow(img, s(880), s(880) + bob, s(200), gt, angle=tilt * 0.5, flip=True)
    elif kind == "aranha":
        panel(d, (40, 90, 60), (20, 55, 40))
        for i in range(5):
            leaf(d, 120 + i * 210, 220, 70, 0.4 + i * 0.5, GREEN)
        # teia
        cx, cy = 560, 420
        for k in range(10):
            a = k * math.pi / 5
            d.line([(s(cx), s(cy)), (s(cx + math.cos(a) * 200), s(cy + math.sin(a) * 160))], fill=(255, 255, 255, 140), width=int(s(3)))
        for r in (60, 110, 160):
            d.ellipse((s(cx - r * 1.2), s(cy - r), s(cx + r * 1.2), s(cy + r)), outline=(255, 255, 255, 110), width=int(s(3)))
        spider(d, cx, cy - 10, 0.7, gt)
        # cone/mola embaixo
        d.polygon([(s(300), s(900)), (s(270), s(700)), (s(330), s(700))], fill=(255, 255, 255, 180))
        p = (u * 1.6) % 1
        ay = 870 - 450 * ease_out(min(1, p * 1.4)); ax = 300 + 200 * p
        ant(d, ax, ay, 1.2, rot=-1.0)
        for k in range(3):
            d.line([(s(ax - 20 - k * 12), s(ay + 30 + k * 18)), (s(ax - 30 - k * 12), s(ay + 60 + k * 18))], fill=(255, 255, 255, 160), width=int(s(4)))
        k2 = ease_back((u - 0.35) / 0.3)
        if k2 > 0: pill(d, 740, 830, 380, 110, "140× g", 76, bg=RED, fg=WHITE, k=k2)
        paste_crow(img, s(930), s(560) + bob, s(180), gt, angle=tilt * 0.5, flip=True)
    elif kind == "peixe":
        panel(d, (45, 38, 55), (20, 18, 30))
        for i in range(7):
            x = 90 + i * 150
            d.polygon([(s(x - 40), s(160)), (s(x + 40), s(160)), (s(x), s(260 + (i % 3) * 40))], fill=CAVE + (255,))
        d.rectangle((s(40), s(700), s(1040), s(1000)), fill=(40, 70, 110, 200))
        cavefish(d, 380, 520, 0.9, gt)
        k = ease_back((u - 0.3) / 0.3)
        if k > 0: pill(d, 380, 330, 420, 100, "SEM OLHOS", 64, k=k)
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0: pill(d, 480, 820, 560, 100, "ALABAMA · EUA", 56, bg=WHITE, k=k2)
        paste_crow(img, s(880), s(560) + bob, s(210), gt, angle=tilt * 0.5, flip=True)
    elif kind == "macaco":
        panel(d, (50, 120, 70), (25, 75, 45))
        d.line([(s(40), s(760)), (s(1040), s(700))], fill=(110, 75, 45), width=int(s(30)))
        for i in range(8):
            leaf(d, 80 + i * 130, 210 + (i % 2) * 40, 70, 0.8 + i, GREEN if i % 2 else GREEN2)
        monkey(d, 420, 580, 1.0, gt)
        roar(d, 520, 530, gt)
        k = ease_back((u - 0.3) / 0.3)
        if k > 0: pill(d, 780, 330, 320, 110, "5ª EM 75", 64, k=k)
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0: pill(d, 420, 910, 520, 90, "CONGO · ÁFRICA", 52, bg=WHITE, k=k2)
        paste_crow(img, s(900), s(860) + bob, s(190), gt, angle=tilt * 0.5, flip=True)
    return img.resize((W, LH), Image.LANCZOS)
L.illustration = C.illustration = E.illustration = G.illustration = illustration

if __name__ == "__main__":
    os.makedirs("outc", exist_ok=True)
    if len(sys.argv) > 2 and sys.argv[1] == "durs":
        for sc, d_ in zip(SCENES, [float(x) for x in sys.argv[2].split(",")]): sc["dur"] = d_
        sys.argv = sys.argv[:1] + sys.argv[3:]
    st = C.starts()
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        ims = []
        for i in range(8):
            lt = SCENES[i]["dur"] * 0.8
            ims.append(L.frame_at(SCENES[i], L.build_text(SCENES[i]), lt, st[i] + lt).resize((540, 960)))
        sh = Image.new("RGB", (540 * 4, 960 * 2)); [sh.paste(im, ((k % 4) * 540, (k // 4) * 960)) for k, im in enumerate(ims)]
        sh.save("outc/sheet.jpg", quality=88)
    else:
        only = [int(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else range(len(SCENES))
        for i in only: C.render_scene(i, st[i])
