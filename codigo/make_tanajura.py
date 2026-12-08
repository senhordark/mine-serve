"""Tanajura (pão com tanajura viralizou em Caruaru, 08/12/2026) — baseado em make_floresta.py
(mesmo corvo, fundo roxo, 6 fatos)."""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, sun, lerp, cloud

DARKT = (40, 30, 70)
ANT = (150, 60, 35); ANT2 = (110, 40, 25); ANT3 = (185, 85, 50)
WING = (220, 235, 255, 150); SKY = (120, 175, 230); SKY2 = (80, 120, 190)
SOIL = (120, 80, 50); SOIL2 = (90, 58, 36); CHAMB = (60, 38, 25)
LEAF = (80, 180, 80); LEAF2 = (50, 140, 60); FUNGO = (245, 240, 225); FUNGO2 = (220, 210, 190)
BREAD = (230, 170, 90); BREAD2 = (200, 135, 60); CHEESE = (255, 220, 110); HAM = (240, 150, 160)
EGG = (255, 250, 235)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="Pão com tanajura viralizou! 6 fatos",
         body="O quilo dessa formiga pode chegar a R$ 350!"),
    dict(kind="rainha", dur=5.0, label="FATO 01 / 06", title="Ela é a rainha da saúva",
         body="A formiga cortadeira com asas. Em alguns lugares, é chamada de içá."),
    dict(kind="revoada", dur=5.0, label="FATO 02 / 06", title="Só aparece na revoada",
         body="O voo de acasalamento, que acontece depois das chuvas."),
    dict(kind="asas", dur=5.0, label="FATO 03 / 06", title="As asas caem!",
         body="E ela guarda o esperma dos machos pela vida toda: milhões de ovos."),
    dict(kind="fungo", dur=5.0, label="FATO 04 / 06", title="Um fungo na boca",
         body="Ela leva um pedacinho de fungo do formigueiro onde nasceu."),
    dict(kind="horta", dur=5.0, label="FATO 05 / 06", title="Elas não comem folhas!",
         body="As folhas servem pra cultivar um fungo, que alimenta o formigueiro."),
    dict(kind="ovos", dur=5.0, label="FATO 06 / 06", title="Mais de 10 anos de vida",
         body="Mais de 25 mil ovos por dia. Um formigueiro tem milhões de formigas!"),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual fato te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES

def s(v): return v * S2

def pill(d, cx, cy, w, h, text, size, bg=YELLOW, fg=DARKT, k=1.0):
    k = min(1, k)
    d.rounded_rectangle((s(cx - w / 2 * k), s(cy - h / 2 * k), s(cx + w / 2 * k), s(cy + h / 2 * k)), radius=s(h / 2 * k), fill=bg)
    if k > 0.6: ctext(d, s(cx), s(cy - size * 0.62 * k), text, s(size * k), fg)

def box(d, x0, y0, x1, y1, col, col2, n=24):
    for i in range(n):
        c = lerp(col, col2, i / (n - 1))
        ya = y0 + (y1 - y0) * i / n; yb = y0 + (y1 - y0) * (i + 1) / n + 1
        d.rectangle((s(x0), s(ya), s(x1), s(yb)), fill=c + (255,))

def ant(d, cx, cy, sc, gt, queen=False, wings=0.0, flip=False, leaf=False, crown=False, fungus=False, walk=True):
    """Formiga vista de lado. sc=1 -> ~200 px de comprimento. wings 0..1 (opacidade)."""
    f = -1 if flip else 1
    X = lambda v: s(cx + f * v * sc); Y = lambda v: s(cy + v * sc)
    ph = gt * 10 if walk else 0
    # pernas
    for i, lx in enumerate((-10, 10, 30)):
        sw = math.sin(ph + i * 2.1) * 10
        d.line([(X(lx), Y(5)), (X(lx - 18 + sw), Y(35)), (X(lx - 26 + sw), Y(62))], fill=ANT2, width=int(s(6 * sc)), joint="curve")
    ab = 1.45 if queen else 1.0
    # abdômen (gáster)
    d.ellipse((X(-40 - 70 * ab) if f > 0 else X(-40), Y(-34 * ab), X(-40) if f > 0 else X(-40 - 70 * ab), Y(30 * ab)), fill=ANT)
    if queen:
        for k in range(3):
            xx = -60 - k * 25
            d.arc((X(xx) - s(14 * sc), Y(-46), X(xx) + s(14 * sc), Y(42)), 80, 280 if f > 0 else 100, fill=ANT2, width=int(s(4 * sc)))
    # tórax
    d.ellipse((min(X(-42), X(28)), Y(-22), max(X(-42), X(28)), Y(14)), fill=ANT3)
    # asas
    if wings > 0:
        a = int(150 * wings)
        for k, (dx, dy) in enumerate(((-130, -110), (-110, -70))):
            d.polygon([(X(-5), Y(-18)), (X(dx), Y(dy)), (X(dx - 60), Y(dy + 30)), (X(-20), Y(-10))], fill=(220, 235, 255, a), outline=(255, 255, 255, min(255, a + 60)))
    # cabeça
    d.ellipse((min(X(22), X(78)), Y(-34), max(X(22), X(78)), Y(18)), fill=ANT)
    d.ellipse((min(X(52), X(64)), Y(-22), max(X(52), X(64)), Y(-10)), fill=(20, 15, 15))
    # mandíbulas
    d.polygon([(X(74), Y(4)), (X(96), Y(14)), (X(76), Y(16))], fill=ANT2)
    # antenas
    sw = math.sin(gt * 3) * 6
    d.line([(X(60), Y(-32)), (X(78), Y(-72 + sw)), (X(106), Y(-82 + sw))], fill=ANT2, width=int(s(5 * sc)), joint="curve")
    d.line([(X(48), Y(-32)), (X(56), Y(-78 - sw)), (X(84), Y(-96 - sw))], fill=ANT2, width=int(s(5 * sc)), joint="curve")
    if crown:
        bx = cx + f * 50 * sc; by = cy - 40 * sc
        pts = [(-30, 0), (-30, -34), (-15, -14), (0, -42), (15, -14), (30, -34), (30, 0)]
        d.polygon([(s(bx + px * sc), s(by + py * sc)) for px, py in pts], fill=YELLOW)
    if leaf:
        lx, ly = cx + f * 90 * sc, cy - 70 * sc
        d.polygon([(s(lx), s(ly + 60 * sc)), (s(lx - 50 * sc), s(ly - 40 * sc)), (s(lx + 10 * sc), s(ly - 90 * sc)), (s(lx + 60 * sc), s(ly - 30 * sc))], fill=LEAF)
        d.line([(s(lx), s(ly + 60 * sc)), (s(lx + 5 * sc), s(ly - 70 * sc))], fill=LEAF2, width=int(s(4 * sc)))
    if fungus:
        fx, fy = cx + f * 92 * sc, cy + 8 * sc
        r = 16 * sc + math.sin(gt * 4) * 2
        d.ellipse((s(fx - r * 1.8), s(fy - r * 1.8), s(fx + r * 1.8), s(fy + r * 1.8)), fill=(255, 255, 200, 70))
        d.ellipse((s(fx - r), s(fy - r), s(fx + r), s(fy + r)), fill=FUNGO)

def fungus_garden(d, cx, cy, w, h, gt):
    for i in range(26):
        x = cx - w / 2 + ((i * 53) % 100) / 100 * w
        y = cy - h / 2 + ((i * 37) % 100) / 100 * h * 0.8 + h * 0.1
        r = 34 + (i % 4) * 10 + math.sin(gt * 1.5 + i) * 3
        d.ellipse((s(x - r), s(y - r * 0.8), s(x + r), s(y + r * 0.8)), fill=FUNGO if i % 2 else FUNGO2)

def chamber(d, gt):
    box(d, 40, 120, 1040, 1000, SOIL, SOIL2)
    d.rounded_rectangle((s(40), s(120), s(1040), s(220)), radius=s(30), fill=(90, 170, 90))
    for i in range(10):
        x = 70 + i * 100
        d.polygon([(s(x), s(150)), (s(x + 20), s(110)), (s(x + 40), s(150))], fill=LEAF2)

def bread(d, cx, cy, sc, gt):
    w = 360 * sc; h = 170 * sc
    d.ellipse((s(cx - w), s(cy - h), s(cx + w), s(cy + h * 0.3)), fill=BREAD)
    d.rectangle((s(cx - w * 0.95), s(cy - 10 * sc), s(cx + w * 0.95), s(cy + 20 * sc)), fill=HAM)
    d.rectangle((s(cx - w * 0.9), s(cy + 15 * sc), s(cx + w * 0.9), s(cy + 40 * sc)), fill=CHEESE)
    for i in range(6):
        x = cx - w * 0.7 + i * w * 0.28
        d.ellipse((s(x - 32 * sc), s(cy - 30 * sc), s(x + 32 * sc), s(cy + 8 * sc)), fill=ANT)
    d.ellipse((s(cx - w), s(cy + 30 * sc), s(cx + w), s(cy + h * 0.9)), fill=BREAD2)
    for i in range(4):
        x = cx - w * 0.5 + i * w * 0.33
        d.line([(s(x - 30 * sc), s(cy - h * 0.6)), (s(x + 30 * sc), s(cy - h * 0.75))], fill=BREAD2, width=int(s(8 * sc)))

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind == "hook":
        g = ease_back(min(1, u / 0.35))
        bread(d, 420, 560, 1.05 * max(0.01, g), gt)
        for i in range(3):
            yy = 340 - ((gt * 40 + i * 30) % 90)
            d.line([(s(320 + i * 100), s(yy)), (s(330 + i * 100), s(yy - 60))], fill=(255, 255, 255, 120), width=int(s(8)))
        k = ease_back((u - 0.35) / 0.3)
        if k > 0: pill(d, 420, 880, 480, 120, "R$ 350 / kg", 70, k=k)
        paste_crow(img, s(880), s(560) + bob, s(330), gt, angle=tilt)
    elif kind == "outro":
        box(d, 40, 520, 1040, 1000, SOIL, SOIL2)
        d.polygon([(s(220), s(540)), (s(500), s(300)), (s(780), s(540))], fill=(160, 110, 70))
        d.ellipse((s(470), s(290), s(530), s(330)), fill=CHAMB)
        for i in range(6):
            p_ = (gt * 0.12 + i / 6) % 1
            ant(d, 80 + p_ * 900, 640 + (i % 2) * 180, 0.55, gt, leaf=True)
        paste_crow(img, s(870), s(330) + bob, s(380), gt, angle=tilt, flip=True)
    elif kind == "rainha":
        g = ease_back(min(1, u / 0.4))
        ant(d, 480, 560, 2.3 * max(0.01, g), gt, queen=True, wings=1.0, crown=u > 0.3, walk=False)
        k = ease_back((u - 0.45) / 0.3)
        if k > 0: pill(d, 470, 920, 380, 110, "IÇÁ", 72, k=k)
        paste_crow(img, s(930), s(880) + bob, s(230), gt, angle=tilt * 0.5, flip=True)
    elif kind == "revoada":
        box(d, 40, 120, 1040, 1000, SKY, SKY2)
        cloud(d, 280, 220, 1.3); cloud(d, 760, 200, 1.1)
        for i in range(14):
            x = 160 + (i * 71) % 760; y = 290 + ((i * 47) % 6) * 18 + ((gt * 300 + i * 40) % 160)
            d.line([(s(x), s(y)), (s(x - 10), s(y + 34))], fill=(200, 225, 255), width=int(s(5)))
        d.rectangle((s(40), s(900), s(1040), s(1000)), fill=(90, 150, 70))
        for i in range(8):
            p_ = (gt * 0.18 + i / 8) % 1
            x = 120 + (i * 113) % 800 + math.sin(gt * 2 + i) * 30
            y = 880 - p_ * 520
            ant(d, x, y, 0.45 + (i % 2) * 0.15, gt, queen=i % 2 == 0, wings=0.6 + 0.4 * abs(math.sin(gt * 18 + i)), flip=i % 3 == 0, walk=False)
        paste_crow(img, s(930), s(860) + bob, s(220), gt, angle=tilt * 0.5, flip=True)
    elif kind == "asas":
        box(d, 40, 760, 1040, 1000, SOIL, SOIL2)
        ant(d, 440, 640, 1.7, gt, queen=True, wings=max(0, 1 - u / 0.35), walk=False)
        if u > 0.25:
            p_ = min(1, (u - 0.25) / 0.4)
            for k, (x0, rot) in enumerate(((300, -1), (380, 1))):
                x = x0 + k * 40 - p_ * 120 * rot; y = 380 + p_ * 380
                d.polygon([(s(x), s(y)), (s(x + 120), s(y - 30)), (s(x + 140), s(y + 10)), (s(x + 10), s(y + 30))], fill=WING)
        k = ease_back((u - 0.5) / 0.3)
        if k > 0: pill(d, 520, 230, 600, 110, "PRA VIDA TODA", 64, k=k)
        paste_crow(img, s(930), s(880) + bob, s(230), gt, angle=tilt * 0.5, flip=True)
    elif kind == "fungo":
        chamber(d, gt)
        d.ellipse((s(120), s(330), s(960), s(900)), fill=CHAMB)
        ant(d, 470, 640, 1.9, gt, queen=True, fungus=True, walk=False)
        k = ease_back((u - 0.4) / 0.3)
        if k > 0:
            d.line([(s(660), s(620)), (s(760), s(460))], fill=WHITE, width=int(s(6)))
            pill(d, 780, 420, 300, 100, "FUNGO", 64, k=k)
        paste_crow(img, s(940), s(880) + bob, s(220), gt, angle=tilt * 0.5, flip=True)
    elif kind == "horta":
        chamber(d, gt)
        d.ellipse((s(140), s(400), s(940), s(900)), fill=CHAMB)
        g = ease_out(min(1, u / 0.6))
        fungus_garden(d, 540, 680, 560 * max(0.2, g), 300 * max(0.2, g), gt)
        for i in range(3):
            p_ = (gt * 0.2 + i / 3) % 1
            ant(d, 150 + p_ * 300, 300 + p_ * 200, 0.5, gt, leaf=True)
        k = ease_back((u - 0.45) / 0.3)
        if k > 0: pill(d, 700, 300, 520, 110, "HORTA DE FUNGO", 58, k=k)
        paste_crow(img, s(940), s(900) + bob, s(200), gt, angle=tilt * 0.5, flip=True)
    elif kind == "ovos":
        chamber(d, gt)
        d.ellipse((s(100), s(380), s(980), s(940)), fill=CHAMB)
        ant(d, 330, 640, 1.4, gt, queen=True, crown=True, walk=False)
        n = int(min(1, u / 0.8) * 40)
        for i in range(n):
            x = 600 + (i % 8) * 36 + (i // 8 % 2) * 18; y = 820 - (i // 8) * 30
            d.ellipse((s(x - 15), s(y - 22), s(x + 15), s(y + 22)), fill=EGG)
        k = ease_back((u - 0.4) / 0.3)
        if k > 0: pill(d, 560, 300, 560, 110, "25 MIL / DIA", 66, k=k)
        paste_crow(img, s(950), s(470) + bob, s(200), gt, angle=tilt * 0.5, flip=True)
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
