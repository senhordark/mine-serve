"""Flor de 100 milhões de anos escondida numa pedra de museu, 28/12/2026 — baseado em make_gaia.py
(mesmo corvo, fundo roxo, 6 fatos). Ilustrações originais desenhadas com PIL."""
import math, sys, os, random
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_arvorecosmica import pill, panel, sun, s, DARKT, BLUE, ICE, GREEN, SUN, ORANGE, GREY

ROCK = (150, 115, 85); ROCK2 = (120, 90, 65); ROCKD = (95, 70, 50)
PETAL = (255, 160, 200); SEPAL = (150, 210, 120); STAM = (255, 220, 90); PINK = (240, 110, 170)
XRAY = (120, 230, 255); RICE = (250, 245, 230); DINO = (110, 180, 120); PALM = (70, 170, 100); TRUNK = (150, 105, 70)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA AGORA", title="A flor da era dos dinossauros!",
         body="Escondida dentro de uma pedra de museu."),
    dict(kind="arroz", dur=5.0, label="FATO 01 / 06", title="Menor que um grão de arroz",
         body="Só 1,5 mm de altura e 1,2 mm de largura."),
    dict(kind="dino", dur=5.0, label="FATO 02 / 06", title="Cerca de 100 milhões de anos",
         body="Ela floresceu na época dos dinossauros."),
    dict(kind="museu", dur=5.0, label="FATO 03 / 06", title="Mais de 130 anos na gaveta",
         body="Achada por acaso no museu Smithsonian (EUA)."),
    dict(kind="raiox", dur=5.0, label="FATO 04 / 06", title="Uma flor feita de buraco",
         body="Só sobrou o molde. Raios X criaram a flor em 3D."),
    dict(kind="tres", dur=5.0, label="FATO 05 / 06", title="Tudo de três em três",
         body="3 pétalas, 3 sépalas e 6 estames, como nas palmeiras e no milho."),
    dict(kind="palma", dur=5.0, label="FATO 06 / 06", title="Uma palmeira ancestral?",
         body="Se confirmado: palmeiras-leque quase 20 milhões de anos mais antigas."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual curiosidade te surpreendeu?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES

def rock(d, cx, cy, rw, rh, seed=3):
    rnd = random.Random(seed)
    pts = []
    for k in range(18):
        a = k / 18 * 2 * math.pi
        r = 1 + rnd.uniform(-0.08, 0.08)
        pts.append((s(cx + math.cos(a) * rw * r), s(cy + math.sin(a) * rh * r)))
    d.polygon(pts, fill=ROCK)
    for k in range(14):
        x = cx + rnd.uniform(-0.7, 0.7) * rw; y = cy + rnd.uniform(-0.6, 0.6) * rh; r = rnd.uniform(5, 14)
        d.ellipse((s(x - r), s(y - r * 0.7), s(x + r), s(y + r * 0.7)), fill=ROCK2)
    for k in range(3):
        y = cy - rh * 0.5 + k * rh * 0.45
        d.line([(s(cx - rw * 0.8), s(y)), (s(cx + rw * 0.8), s(y + 12))], fill=ROCKD + (120,), width=int(s(4)))

def flower(d, cx, cy, r, ang=0.0, outline=False, col=PETAL, k=1.0):
    """flor de monocotiledônea: 3 sépalas, 3 pétalas, 6 estames, 3 carpelos."""
    r *= k
    if r < 2: return
    def leaf(a, L_, w, fill):
        tip = (cx + math.cos(a) * L_, cy + math.sin(a) * L_)
        l = (cx + math.cos(a + 1.57) * w, cy + math.sin(a + 1.57) * w)
        rr = (cx + math.cos(a - 1.57) * w, cy + math.sin(a - 1.57) * w)
        m1 = (cx + math.cos(a + 0.35) * L_ * 0.6, cy + math.sin(a + 0.35) * L_ * 0.6)
        m2 = (cx + math.cos(a - 0.35) * L_ * 0.6, cy + math.sin(a - 0.35) * L_ * 0.6)
        p = [(s(x), s(y)) for x, y in (l, m1, tip, m2, rr)]
        if outline: d.polygon(p, outline=fill, width=int(s(5)))
        else: d.polygon(p, fill=fill)
    for i in range(3):
        leaf(ang + math.pi / 3 + i * 2 * math.pi / 3, r * 0.95, r * 0.22, XRAY if outline else SEPAL)
    for i in range(3):
        leaf(ang + i * 2 * math.pi / 3, r, r * 0.28, XRAY if outline else col)
    for i in range(6):
        a = ang + i * math.pi / 3 + math.pi / 6
        x, y = cx + math.cos(a) * r * 0.38, cy + math.sin(a) * r * 0.38
        d.line([(s(cx), s(cy)), (s(x), s(y))], fill=(XRAY if outline else (240, 240, 200)), width=int(s(max(2, r * 0.03))))
        rr = r * 0.07
        d.ellipse((s(x - rr), s(y - rr), s(x + rr), s(y + rr)), fill=(XRAY if outline else STAM))
    for i in range(3):
        a = ang + i * 2 * math.pi / 3
        x, y = cx + math.cos(a) * r * 0.1, cy + math.sin(a) * r * 0.1
        rr = r * 0.09
        d.ellipse((s(x - rr), s(y - rr), s(x + rr), s(y + rr)), fill=(XRAY if outline else (140, 200, 90)))

def magnifier(d, x, y, r):
    d.line([(s(x + r * 0.7), s(y + r * 0.7)), (s(x + r * 1.5), s(y + r * 1.5))], fill=TRUNK, width=int(s(r * 0.25)))
    d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), outline=GREY, width=int(s(r * 0.14)))
    d.ellipse((s(x - r * 0.88), s(y - r * 0.88), s(x + r * 0.88), s(y + r * 0.88)), fill=(220, 240, 255, 60))

def rice(d, x, y, l, w, ang=0.3):
    pts = []
    for k in range(24):
        a = k / 24 * 2 * math.pi
        px, py = math.cos(a) * l / 2, math.sin(a) * w / 2
        pts.append((s(x + px * math.cos(ang) - py * math.sin(ang)), s(y + px * math.sin(ang) + py * math.cos(ang))))
    d.polygon(pts, fill=RICE)

def sauropod(d, x, y, sc, gt, col=DINO):
    # dinossauro pescoçudo genérico (silhueta simples)
    d.ellipse((s(x - 150 * sc), s(y - 70 * sc), s(x + 150 * sc), s(y + 60 * sc)), fill=col)
    sw = math.sin(gt * 1.2) * 8
    d.line([(s(x + 110 * sc), s(y - 30 * sc)), (s(x + 190 * sc), s(y - 170 * sc + sw)), (s(x + 230 * sc), s(y - 230 * sc + sw))], fill=col, width=int(s(46 * sc)))
    d.ellipse((s(x + 205 * sc), s(y - 262 * sc + sw), s(x + 285 * sc), s(y - 218 * sc + sw)), fill=col)
    d.ellipse((s(x + 255 * sc), s(y - 250 * sc + sw), s(x + 267 * sc), s(y - 238 * sc + sw)), fill=DARKT)
    d.line([(s(x - 140 * sc), s(y - 10 * sc)), (s(x - 290 * sc), s(y + 40 * sc))], fill=col, width=int(s(30 * sc)))
    for lx in (-100, -40, 50, 110):
        d.rectangle((s(x + lx * sc - 18 * sc), s(y + 20 * sc), s(x + lx * sc + 18 * sc), s(y + 130 * sc)), fill=col)

def fanpalm(d, x, y, h, gt, k=1.0):
    top = y - h * k
    d.line([(s(x), s(y)), (s(x + 10), s(top))], fill=TRUNK, width=int(s(28)))
    for j in range(8):
        d.line([(s(x - 14), s(y - j * h * k / 8)), (s(x + 16), s(y - j * h * k / 8 - 8))], fill=(120, 80, 50), width=int(s(4)))
    sway = math.sin(gt * 1.1) * 0.06
    for i in range(13):
        a = math.pi + i * math.pi / 12 + sway
        L_ = 190 * k
        x1, y1 = x + 10 + math.cos(a) * L_, top + math.sin(a) * L_ * 0.9
        d.line([(s(x + 10), s(top)), (s(x1), s(y1))], fill=PALM, width=int(s(22 * k + 1)))
    d.ellipse((s(x - 8), s(top - 14), s(x + 28), s(top + 14)), fill=(60, 140, 80))

def drawers(d, x0, y0, w, h, open_k):
    d.rounded_rectangle((s(x0), s(y0), s(x0 + w), s(y0 + h)), radius=s(14), fill=(140, 95, 60))
    rows = 4; rh = (h - 30) / rows
    for r in range(rows):
        yy = y0 + 15 + r * rh
        ext = 120 * open_k if r == 2 else 0
        d.rectangle((s(x0 + 15), s(yy + 5), s(x0 + w - 15 + ext), s(yy + rh - 5)), fill=(185, 135, 90))
        d.rounded_rectangle((s(x0 + w / 2 - 30 + ext / 2), s(yy + rh / 2 - 7), s(x0 + w / 2 + 30 + ext / 2), s(yy + rh / 2 + 7)), radius=s(5), fill=GOLD_)

GOLD_ = (240, 200, 90)

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    panel(d, 40, 120, 1040, 1010)
    if kind == "hook":
        rock(d, 480, 590, 330, 230)
        k = ease_out(min(1, max(0, (u - 0.15) / 0.5)))
        # brilho revelando a flor
        d.ellipse((s(480 - 150 * k), s(590 - 150 * k), s(480 + 150 * k), s(590 + 150 * k)), fill=(255, 240, 200, int(90 * k)))
        flower(d, 480, 590, 120, ang=-math.pi / 2 + gt * 0.2, k=k)
        k2 = ease_back((u - 0.4) / 0.3)
        if k2 > 0: pill(d, 540, 220, 700, 104, "100 MILHÕES DE ANOS", 52, k=k2)
        paste_crow(img, s(880), s(860) + bob, s(380), gt, angle=tilt, flip=True)
    elif kind == "arroz":
        rice(d, 330, 560, 330, 140, ang=0.25)
        k = ease_back((u - 0.15) / 0.3)
        if k > 0:
            flower(d, 740, 560, 110, ang=-math.pi / 2 + gt * 0.2, k=k)
            pill(d, 330, 730, 300, 70, "grão de arroz", 38, bg=WHITE)
        k2 = ease_back((u - 0.35) / 0.3)
        if k2 > 0: pill(d, 740, 730, 300, 70, "a flor", 38, bg=WHITE, k=k2)
        k3 = ease_back((u - 0.5) / 0.3)
        if k3 > 0: pill(d, 540, 230, 520, 110, "1,5 mm", 72, k=k3)
        paste_crow(img, s(170), s(880) + bob, s(247), gt, angle=tilt * 0.5)
    elif kind == "dino":
        d.rectangle((s(60), s(800), s(1020), s(990)), fill=(70, 120, 70, 160))
        sauropod(d, 430, 650, 1.0, gt)
        for i, x in enumerate((180, 760, 900)):
            k = ease_back((u - 0.15 - i * 0.12) / 0.3)
            if k > 0:
                d.line([(s(x), s(860)), (s(x), s(800))], fill=PALM, width=int(s(6)))
                flower(d, x, 790, 55, ang=-math.pi / 2, k=k, col=[PETAL, (255, 200, 120), PINK][i])
        k2 = ease_back((u - 0.45) / 0.3)
        if k2 > 0: pill(d, 540, 230, 640, 110, "≈ 100 MILHÕES", 66, k=k2)
        paste_crow(img, s(880), s(560) + bob, s(247), gt, angle=tilt * 0.5, flip=True)
    elif kind == "museu":
        ok = ease_out(min(1, max(0, (u - 0.1) / 0.4)))
        drawers(d, 120, 340, 480, 560, ok)
        if ok > 0.5:
            rock(d, 690, 690, 90, 55, seed=7)
        k = ease_back((u - 0.35) / 0.3)
        if k > 0:
            magnifier(d, 760 + math.sin(gt) * 10, 520, 80 * k)
        k2 = ease_back((u - 0.25) / 0.3)
        if k2 > 0: pill(d, 540, 230, 560, 110, "+130 ANOS", 70, k=k2)
        k3 = ease_back((u - 0.55) / 0.3)
        if k3 > 0: pill(d, 760, 880, 360, 80, "achada por acaso", 40, bg=WHITE, k=k3)
        paste_crow(img, s(880), s(360) + bob, s(228), gt, angle=tilt * 0.5, flip=True)
    elif kind == "raiox":
        rock(d, 380, 580, 260, 190, seed=5)
        # buraco (molde) na pedra
        flower(d, 380, 580, 95, ang=-math.pi / 2, col=ROCKD)
        # feixe de raio X varrendo
        sx = 140 + (u * 1.4 % 1) * 480
        d.rectangle((s(sx - 6), s(360), s(sx + 6), s(800)), fill=XRAY + (200,))
        d.rectangle((s(sx - 30), s(360), s(sx + 30), s(800)), fill=XRAY + (50,))
        k = ease_back((u - 0.35) / 0.3)
        if k > 0:
            d.line([(s(650), s(580)), (s(720), s(580))], fill=WHITE, width=int(s(8)))
            d.polygon([(s(740), s(580)), (s(715), s(560)), (s(715), s(600))], fill=WHITE)
            flower(d, 860, 580, 110, ang=-math.pi / 2 + gt * 0.4, outline=True, k=k)
            pill(d, 860, 760, 200, 70, "3D", 44, bg=WHITE, k=k)
        k2 = ease_back((u - 0.15) / 0.3)
        if k2 > 0: pill(d, 540, 230, 560, 110, "RAIOS X", 70, k=k2)
        paste_crow(img, s(170), s(880) + bob, s(228), gt, angle=tilt * 0.5)
    elif kind == "tres":
        flower(d, 420, 590, 260, ang=-math.pi / 2 + math.sin(gt * 0.6) * 0.08)
        labs = [("3 pétalas", PETAL), ("3 sépalas", SEPAL), ("6 estames", STAM)]
        for i, (t, col) in enumerate(labs):
            k = ease_back((u - 0.15 - i * 0.15) / 0.3)
            if k > 0: pill(d, 830, 450 + i * 130, 300, 90, t, 42, bg=col, k=k)
        k2 = ease_back((u - 0.05) / 0.3)
        if k2 > 0: pill(d, 540, 220, 560, 104, "3 · 3 · 6", 70, k=k2)
        paste_crow(img, s(880), s(880) + bob, s(228), gt, angle=tilt * 0.5, flip=True)
    elif kind == "palma":
        k = ease_out(min(1, u / 0.5))
        fanpalm(d, 420, 900, 470, gt, k=max(0.05, k))
        k2 = ease_back((u - 0.35) / 0.3)
        if k2 > 0:
            flower(d, 800, 560, 90, ang=-math.pi / 2 + gt * 0.3, k=k2)
            pill(d, 800, 720, 340, 80, "+20 mi de anos?", 40, bg=WHITE, k=k2)
        k3 = ease_back((u - 0.15) / 0.3)
        if k3 > 0: pill(d, 540, 220, 600, 104, "PALMEIRA-LEQUE?", 56, k=k3)
        paste_crow(img, s(170), s(880) + bob, s(228), gt, angle=tilt * 0.5)
    elif kind == "outro":
        rock(d, 380, 600, 260, 190, seed=3)
        flower(d, 380, 600, 110, ang=-math.pi / 2 + gt * 0.3)
        paste_crow(img, s(840), s(600) + bob, s(532), gt, angle=tilt, flip=True)
    return img.resize((W, LH), Image.LANCZOS)
L.illustration = C.illustration = E.illustration = illustration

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
