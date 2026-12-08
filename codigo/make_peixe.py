"""Peixe centenário (blue sucker de 130 anos viralizou, 08/12/2026) — baseado em make_tanajura.py
(mesmo corvo, fundo roxo, 6 fatos)."""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp

DARKT = (40, 30, 70)
FISH = (70, 105, 160); FISH2 = (45, 70, 120); BELLY = (190, 205, 225); FIN = (55, 85, 140)
WAT = (60, 140, 190); WAT2 = (25, 70, 120); SAND = (170, 150, 110); SAND2 = (130, 110, 80)
STONE = (235, 225, 200); STONE2 = (190, 170, 135); RED = (240, 90, 90); GREEN = (110, 200, 120)
CONC = (175, 175, 185); CONC2 = (130, 130, 145)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="Peixe mais velho que o Titanic! 6 fatos",
         body="Cientistas acharam peixes de rio com até 130 anos."),
    dict(kind="rio", dur=5.0, label="FATO 01 / 06", title="Nasceu nos anos 1800",
         body="Num rio de Montana (EUA), uns 20 anos antes do Titanic afundar."),
    dict(kind="barras", dur=5.0, label="FATO 02 / 06", title="Achavam que vivia 40 anos",
         body="A nova pesquisa mostrou mais que o triplo: até 130 anos!"),
    dict(kind="ouvido", dur=5.0, label="FATO 03 / 06", title="Idade contada no ouvido",
         body="Pedrinhas no ouvido ganham uma camada por ano, como anéis de árvore."),
    dict(kind="bomba", dur=5.0, label="FATO 04 / 06", title="Confirmado pelas bombas",
         body="Testes atômicos dos anos 50 e 60 deixaram um rastro de carbono nas pedrinhas."),
    dict(kind="vovos", dur=5.0, label="FATO 05 / 06", title="Um rio de vovôs",
         body="Mais da metade tinha mais de 90 anos. E quase não há filhotes, talvez pelas barragens."),
    dict(kind="familia", dur=5.0, label="FATO 06 / 06", title="O 4º peixe centenário",
         body="Da mesma família, desde 2019. Os outros três são os peixes-búfalo."),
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

def river(d, gt, top=120, bot=1000):
    box(d, 40, top, 1040, bot, WAT, WAT2)
    for i in range(5):
        y = top + 40 + i * 60
        for k in range(6):
            x = 80 + k * 170 + (gt * 40 + i * 50) % 170
            if x < 1000:
                d.arc((s(x), s(y), s(x + 80), s(y + 24)), 200, 340, fill=(255, 255, 255, 60), width=int(s(4)))
    d.rounded_rectangle((s(40), s(bot - 110), s(1040), s(bot)), radius=s(20), fill=SAND)
    for i in range(14):
        x = 70 + (i * 73) % 950; y = bot - 80 + (i * 29) % 60
        d.ellipse((s(x - 16), s(y - 10), s(x + 16), s(y + 10)), fill=SAND2)

def bubbles(d, gt, x0, y0, n=6):
    for i in range(n):
        p_ = (gt * 0.5 + i / n) % 1
        x = x0 + math.sin(gt * 2 + i) * 14 + i * 9; y = y0 - p_ * 260; r = 8 + i % 3 * 4
        d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), outline=(255, 255, 255, int(200 * (1 - p_))), width=int(s(3)))

def fish(d, cx, cy, sc, gt, flip=False, col=FISH, col2=FISH2, beard=False, swim=True, badge=None):
    """Peixe comprido e esguio (estilo blue sucker), cabeça pequena, nadadeira dorsal em foice.
    sc=1 -> ~420 px de comprimento."""
    f = -1 if flip else 1
    wob = math.sin(gt * 6) * 8 if swim else 0
    X = lambda v: s(cx + f * v * sc); Y = lambda v: s(cy + v * sc)
    # cauda (bifurcada)
    d.polygon([(X(-170), Y(0)), (X(-235), Y(-60 + wob)), (X(-215), Y(0)), (X(-235), Y(60 + wob))], fill=col2)
    # dorsal em foice
    d.polygon([(X(10), Y(-52)), (X(-15), Y(-105)), (X(5), Y(-100)), (X(70), Y(-54))], fill=FIN)
    # corpo
    pts = []
    for k in range(41):
        t = k / 40; x = -180 + t * 390
        hh = 62 * math.sin(math.pi * (0.08 + 0.84 * t)) ** 0.8
        pts.append((X(x), Y(-hh)))
    for k in range(40, -1, -1):
        t = k / 40; x = -180 + t * 390
        hh = 52 * math.sin(math.pi * (0.08 + 0.84 * t)) ** 0.8
        pts.append((X(x), Y(hh)))
    d.polygon(pts, fill=col)
    # barriga
    bp = []
    for k in range(31):
        t = k / 30; x = -150 + t * 330
        bp.append((X(x), Y(10 + 36 * math.sin(math.pi * t) * 0.6)))
    for k in range(30, -1, -1):
        t = k / 30; x = -150 + t * 330
        bp.append((X(x), Y(10 + 46 * math.sin(math.pi * t))))
    d.polygon(bp, fill=BELLY)
    # nadadeiras de baixo
    d.polygon([(X(60), Y(40)), (X(20), Y(95 + wob * 0.5)), (X(0), Y(40))], fill=FIN)
    d.polygon([(X(-90), Y(38)), (X(-120), Y(80)), (X(-130), Y(30))], fill=FIN)
    # olho e boca (boca de sugador, embaixo)
    d.ellipse((min(X(160), X(180)), Y(-26), max(X(160), X(180)), Y(-6)), fill=(255, 255, 255))
    d.ellipse((min(X(166), X(178)), Y(-21), max(X(166), X(178)), Y(-9)), fill=(15, 15, 25))
    d.ellipse((min(X(178), X(200)), Y(12), max(X(178), X(200)), Y(26)), fill=(200, 120, 130))
    # escamas
    for k in range(6):
        x = -110 + k * 45
        d.arc((min(X(x), X(x + 40)), Y(-30), max(X(x), X(x + 40)), Y(10)), 240 if f > 0 else -60, 300 if f > 0 else 60, fill=col2, width=int(s(3 * sc)))
    if beard:
        d.line([(X(150), Y(-32)), (X(185), Y(-36))], fill=(235, 235, 240), width=int(s(6 * sc)))
    if badge:
        pill(d, cx + f * 20 * sc, cy - 150 * sc, 150 * max(sc, 0.6), 64 * max(sc, 0.6), badge, 40 * max(sc, 0.6))

def otolith(d, cx, cy, r, rings, col=STONE):
    d.ellipse((s(cx - r * 1.25), s(cy - r), s(cx + r * 1.25), s(cy + r)), fill=col)
    for k in range(1, rings + 1):
        rr = r * k / (rings + 1)
        d.ellipse((s(cx - rr * 1.25), s(cy - rr), s(cx + rr * 1.25), s(cy + rr)), outline=STONE2, width=int(s(3)))

def dam(d, x0, x1, y0, y1):
    d.polygon([(s(x0), s(y1)), (s(x0 + 50), s(y0)), (s(x1 - 10), s(y0)), (s(x1), s(y1))], fill=CONC)
    for k in range(5):
        y = y0 + (y1 - y0) * (k + 1) / 6
        d.line([(s(x0 + 30), s(y)), (s(x1 - 5), s(y))], fill=CONC2, width=int(s(4)))

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind == "hook":
        river(d, gt, 220, 960)
        g = ease_back(min(1, u / 0.35))
        fish(d, 440, 560, 1.15 * max(0.01, g), gt, beard=True)
        bubbles(d, gt, 700, 520)
        k = ease_back((u - 0.35) / 0.3)
        if k > 0: pill(d, 430, 330, 420, 120, "130 ANOS", 74, k=k)
        paste_crow(img, s(900), s(830) + bob, s(260), gt, angle=tilt, flip=True)
    elif kind == "outro":
        river(d, gt, 300, 1000)
        for i in range(4):
            p_ = (gt * 0.08 + i / 4) % 1
            fish(d, 200 + p_ * 680, 450 + (i % 2) * 230, 0.5, gt + i, beard=i % 2 == 0)
        paste_crow(img, s(860), s(180) + bob, s(300), gt, angle=tilt, flip=True)
    elif kind == "rio":
        river(d, gt, 200)
        x = 120 + ease_out(min(1, u / 0.7)) * 330
        fish(d, x, 560, 1.0, gt, beard=True)
        bubbles(d, gt, x + 230, 520, 5)
        k = ease_back((u - 0.3) / 0.3)
        if k > 0: pill(d, 340, 230, 480, 110, "BLUE SUCKER", 60, k=k)
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0: pill(d, 720, 380, 380, 100, "ANOS 1800", 58, bg=WHITE, k=k2)
        paste_crow(img, s(930), s(860) + bob, s(230), gt, angle=tilt * 0.5, flip=True)
    elif kind == "barras":
        base = 900
        g1 = ease_out(min(1, u / 0.35)); g2 = ease_out(max(0, min(1, (u - 0.3) / 0.45)))
        h1 = 200 * g1; h2 = 650 * g2
        d.rounded_rectangle((s(170), s(base - h1), s(390), s(base)), radius=s(20), fill=(150, 150, 175))
        d.rounded_rectangle((s(520), s(base - max(h2, 1)), s(740), s(base)), radius=s(20), fill=YELLOW)
        d.line([(s(120), s(base)), (s(800), s(base))], fill=WHITE, width=int(s(6)))
        ctext(d, s(280), s(base - h1 - 90), "40", s(70), WHITE)
        if g2 > 0.05: ctext(d, s(630), s(base - h2 - 90), str(int(130 * g2)), s(70), YELLOW)
        ctext(d, s(280), s(base + 20), "ANTES", s(42), SOFT)
        ctext(d, s(630), s(base + 20), "AGORA", s(42), SOFT)
        if u > 0.7: fish(d, 630, base - h2 - 160, 0.35, gt, beard=True)
        paste_crow(img, s(930), s(840) + bob, s(230), gt, angle=tilt * 0.5, flip=True)
    elif kind == "ouvido":
        river(d, gt, 200, 1000)
        fish(d, 330, 360, 0.9, gt, swim=False)
        ex, ey = 330 + 130 * 0.9, 360 - 5
        d.ellipse((s(ex - 14), s(ey - 10), s(ex + 14), s(ey + 10)), fill=STONE)
        k = ease_out(max(0, min(1, (u - 0.15) / 0.35)))
        if k > 0:
            zx, zy, zr = 470, 720, 220 * k
            d.line([(s(ex), s(ey)), (s(zx - zr * 0.7), s(zy - zr * 0.7))], fill=WHITE, width=int(s(4)))
            d.ellipse((s(zx - zr), s(zy - zr), s(zx + zr), s(zy + zr)), fill=(30, 50, 90), outline=WHITE, width=int(s(8)))
            rings = int(min(1, max(0, (u - 0.3) / 0.5)) * 10)
            otolith(d, zx, zy, 150 * k, rings)
        k2 = ease_back((u - 0.55) / 0.3)
        if k2 > 0: pill(d, 470, 990, 460, 100, "1 CAMADA = 1 ANO", 50, k=k2)
        paste_crow(img, s(930), s(840) + bob, s(220), gt, angle=tilt * 0.5, flip=True)
    elif kind == "bomba":
        x0, x1, y0, y1 = 140, 860, 280, 760
        d.rounded_rectangle((s(100), s(220), s(900), s(820)), radius=s(30), fill=(30, 25, 60))
        d.line([(s(x0), s(y1)), (s(x1), s(y1))], fill=WHITE, width=int(s(5)))
        d.line([(s(x0), s(y0)), (s(x0), s(y1))], fill=WHITE, width=int(s(5)))
        prog = min(1, u / 0.7)
        pts = []
        for k in range(101):
            t = k / 100
            if t > prog: break
            yr = 1900 + t * 120
            v = 0.15 + 0.8 * math.exp(-((yr - 1964) / 7) ** 2) * (1 if yr >= 1955 else 0.3) + (0.35 * math.exp(-(yr - 1964) / 18) if yr > 1964 else 0)
            v = min(v, 1)
            pts.append((s(x0 + t * (x1 - x0)), s(y1 - v * (y1 - y0) * 0.9)))
        if len(pts) > 1: d.line(pts, fill=RED, width=int(s(9)), joint="curve")
        for yr, lab in ((1900, "1900"), (1960, "1960"), (2020, "2020")):
            ctext(d, s(x0 + (yr - 1900) / 120 * (x1 - x0)), s(y1 + 14), lab, s(36), SOFT)
        k = ease_back((u - 0.5) / 0.3)
        if k > 0: pill(d, 560, 330, 380, 96, "CARBONO", 54, k=k)
        otolith(d, 260, 930, 70, 6)
        k2 = ease_back((u - 0.65) / 0.3)
        if k2 > 0: pill(d, 580, 930, 360, 90, "CONFIRMADO", 48, bg=GREEN, k=k2)
        paste_crow(img, s(930), s(880) + bob, s(200), gt, angle=tilt * 0.5, flip=True)
    elif kind == "vovos":
        river(d, gt)
        dam(d, 860, 1040, 180, 1000)
        for i in range(5):
            x = 170 + (i % 3) * 230 + math.sin(gt + i) * 10; y = 300 + i * 120
            fish(d, x, y, 0.5, gt + i * 0.7, beard=True)
        k = ease_back((u - 0.3) / 0.3)
        if k > 0: pill(d, 420, 190, 520, 100, "+ DE 90 ANOS", 58, k=k)
        if u > 0.55:
            d.ellipse((s(560), s(830), s(640), s(870)), fill=FISH)
            d.line([(s(520), s(780)), (s(680), s(920))], fill=RED, width=int(s(10)))
            d.line([(s(680), s(780)), (s(520), s(920))], fill=RED, width=int(s(10)))
            pill(d, 300, 850, 300, 80, "FILHOTES?", 44, bg=WHITE)
        paste_crow(img, s(950), s(110) + bob, s(170), gt, angle=tilt * 0.5, flip=True)
    elif kind == "familia":
        river(d, gt)
        for i in range(4):
            k = ease_back((u - i * 0.12) / 0.3)
            if k <= 0: continue
            y = 260 + i * 175
            last = i == 3
            col = (FISH, FISH2) if last else ((150, 120, 90), (110, 85, 60))
            fish(d, 400, y, 0.55 * k, gt + i, col=col[0], col2=col[1])
            if k > 0.6:
                pill(d, 720, y, 200, 76, "100+", 48, bg=YELLOW if last else WHITE)
        k = ease_back((u - 0.6) / 0.3)
        if k > 0: pill(d, 420, 930, 440, 80, "PEIXES-BÚFALO + ELE", 40, k=k)
        paste_crow(img, s(950), s(870) + bob, s(190), gt, angle=tilt * 0.5, flip=True)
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
