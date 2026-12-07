"""Maior floresta marinha tropical do mundo, no Banco dos Abrolhos (07/12/2026) — baseado em make_arara.py
(mesmo corvo, fundo roxo, 6 fatos)."""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, sun, lerp

DARKT = (40, 30, 70)
WATER = (30, 110, 170); WATER2 = (18, 70, 130); DEEP = (12, 40, 90)
SAND = (214, 190, 130); ALGA = (150, 110, 45); ALGA2 = (115, 82, 30); BLAD = (190, 150, 70)
PINK = (225, 120, 150); PINK2 = (190, 80, 120); PINK3 = (245, 170, 190)
TENNIS = (205, 230, 60); BOAT = (240, 240, 245); RED = (240, 80, 70)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="Floresta gigante no mar da Bahia! 6 fatos",
         body="A maior floresta marinha tropical do mundo!"),
    dict(kind="tamanho", dur=5.0, label="FATO 01 / 06", title="14.500 km² de floresta",
         body="Pelo menos 12 vezes o tamanho da cidade do Rio de Janeiro."),
    dict(kind="algas", dur=5.0, label="FATO 02 / 06", title="Uma floresta sem árvores",
         body="Feita de algas marrons, principalmente sargaço, de até 1 metro."),
    dict(kind="rodolito", dur=5.0, label="FATO 03 / 06", title="Pedras vivas: os rodolitos",
         body="Do tamanho de uma bola de tênis, feitas por algas vermelhas ao longo de séculos."),
    dict(kind="sonar", dur=5.0, label="FATO 04 / 06", title="No Banco dos Abrolhos",
         body="Entre a Bahia e o Espírito Santo, até 60 metros de fundo. Mapeada com sonar."),
    dict(kind="tropico", dur=5.0, label="FATO 05 / 06", title="Surpresa nos trópicos!",
         body="Florestas assim só eram conhecidas em mares frios!"),
    dict(kind="carbono", dur=5.0, label="FATO 06 / 06", title="Ela ajuda o clima",
         body="Cerca de 50 mil toneladas de carbono por ano vão pro fundo do mar."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual fato te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES

def s(v): return v * S2

def pill(d, cx, cy, w, h, text, size, bg=YELLOW, fg=DARKT, k=1.0):
    k = min(1, k)
    d.rounded_rectangle((s(cx - w / 2 * k), s(cy - h / 2 * k), s(cx + w / 2 * k), s(cy + h / 2 * k)), radius=s(h / 2 * k), fill=bg)
    if k > 0.6: ctext(d, s(cx), s(cy - size * 0.62 * k), text, s(size * k), fg)

def water_box(d, x0, y0, x1, y1, gt, col=WATER, col2=WATER2, r=40):
    """Janela de mar: degradê de cima para baixo, com raios de luz."""
    n = 24
    for i in range(n):
        c = lerp(col, col2, i / (n - 1))
        ya = y0 + (y1 - y0) * i / n; yb = y0 + (y1 - y0) * (i + 1) / n + 1
        d.rectangle((s(x0), s(ya), s(x1), s(yb)), fill=c + (255,))
    for i in range(4):
        xx = x0 + 40 + i * (x1 - x0 - 240) / 3 + math.sin(gt * 0.7 + i) * 20
        d.polygon([(s(xx), s(y0)), (s(xx + 60), s(y0)), (s(xx + 160), s(y1)), (s(xx + 90), s(y1))], fill=lerp(col, (255, 255, 255), 0.08) + (255,))

def seaweed(d, x, base, height, gt, ph=0.0, col=ALGA, col2=ALGA2, width=10):
    """Sargaço: haste ondulante com folhinhas e bolinhas (vesículas)."""
    n = 10; pts = []
    for i in range(n + 1):
        t = i / n
        sw = math.sin(gt * 1.6 + ph + t * 2.5) * 28 * t
        pts.append((x + sw, base - height * t))
    d.line([(s(a), s(b)) for a, b in pts], fill=col2, width=int(s(width)), joint="curve")
    for i in range(1, n + 1):
        px, py = pts[i]; side = 1 if i % 2 else -1
        lx, ly = px + side * 34, py - 10
        d.ellipse((s(min(px, lx) - 4), s(ly - 9), s(max(px, lx) + 4), s(ly + 9)), fill=col)
        if i % 3 == 0:
            d.ellipse((s(px - side * 16 - 8), s(py - 8), s(px - side * 16 + 8), s(py + 8)), fill=BLAD)

def rhodolith(d, cx, cy, r, layers=5, k=1.0):
    for i in range(layers):
        rr = r * (1 - i / layers) * k
        c = [PINK2, PINK, PINK3][i % 3]
        d.ellipse((s(cx - rr), s(cy - rr * 0.9), s(cx + rr), s(cy + rr * 0.9)), fill=c)
    for a in range(0, 360, 40):
        x = cx + math.cos(math.radians(a)) * r * k * 0.98; y = cy + math.sin(math.radians(a)) * r * k * 0.88
        d.ellipse((s(x - 8 * k), s(y - 8 * k), s(x + 8 * k), s(y + 8 * k)), fill=PINK2)

def fish(d, x, y, sc, col=(255, 200, 80), flip=False):
    f = -1 if flip else 1
    d.ellipse((s(x - 40 * sc), s(y - 22 * sc), s(x + 40 * sc), s(y + 22 * sc)), fill=col)
    d.polygon([(s(x - f * 36 * sc), s(y)), (s(x - f * 70 * sc), s(y - 24 * sc)), (s(x - f * 70 * sc), s(y + 24 * sc))], fill=col)
    d.ellipse((s(x + f * 20 * sc - 5 * sc), s(y - 9 * sc), s(x + f * 20 * sc + 5 * sc), s(y + 1 * sc)), fill=(20, 20, 30))

def bubbles(d, gt, x0, x1, y0, y1, n=10, seed=0):
    for i in range(n):
        p_ = (gt * 0.25 + i / n + seed) % 1
        x = x0 + ((i * 137 + seed * 50) % 100) / 100 * (x1 - x0) + math.sin(gt * 2 + i) * 10
        y = y1 - p_ * (y1 - y0); r = 6 + (i % 3) * 4
        d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), outline=(255, 255, 255, 150), width=int(s(3)))

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        water_box(d, 40, 120, 1040, 1000, gt)
        d.rounded_rectangle((s(40), s(900), s(1040), s(1000)), radius=s(30), fill=SAND)
        for i in range(9):
            seaweed(d, 110 + i * 105, 920, 330 + (i % 3) * 90, gt, ph=i)
        for i in range(7):
            rhodolith(d, 90 + i * 150, 930, 28)
        fish(d, 200 + (gt * 60) % 700, 300, 1.0)
        fish(d, 900 - (gt * 45) % 700, 420, 0.8, col=(120, 220, 255), flip=True)
        bubbles(d, gt, 80, 1000, 150, 880, n=8)
        paste_crow(img, s(700), s(560) + bob, s(480), gt, angle=tilt)
    elif kind == "tamanho":
        # 12 quadrados "Rio" enchendo uma grande área de floresta
        g = ease_out(min(1, u / 0.7))
        d.rounded_rectangle((s(90), s(170), s(990), s(830)), radius=s(30), fill=(30, 100, 150, 200))
        cols, rows = 4, 3; cw, chh = 210, 200
        for k in range(12):
            if g * 12 < k + 0.2: continue
            cx_, cy_ = 120 + (k % cols) * (cw + 5), 200 + (k // cols) * (chh + 10)
            d.rounded_rectangle((s(cx_), s(cy_), s(cx_ + cw - 10), s(cy_ + chh - 10)), radius=s(18), fill=(70, 160, 110, 230))
            for j in range(3):
                seaweed(d, cx_ + 45 + j * 60, cy_ + chh - 25, 120, gt, ph=k + j, width=6)
            ctext(d, s(cx_ + cw / 2 - 5), s(cy_ + 8), "RIO", s(34), WHITE)
        k2 = ease_back((u - 0.6) / 0.3)
        if k2 > 0: pill(d, 470, 920, 520, 120, "12 x RIO", 78, k=k2)
        paste_crow(img, s(940), s(890) + bob, s(230), gt, angle=tilt * 0.5, flip=True)
    elif kind == "algas":
        water_box(d, 40, 120, 1040, 1000, gt)
        d.rounded_rectangle((s(40), s(900), s(1040), s(1000)), radius=s(30), fill=SAND)
        g = ease_out(min(1, u / 0.6))
        for i in range(6):
            seaweed(d, 120 + i * 95, 920, (380 + (i % 2) * 120) * g, gt, ph=i * 0.7, width=12)
        # régua de 1 metro ao lado
        top = 920 - 560 * g
        d.rounded_rectangle((s(760), s(top), s(820), s(920)), radius=s(10), fill=(255, 230, 140))
        for k in range(11):
            yy = 920 - k * 56
            if yy >= top: d.line([(s(760), s(yy)), (s(785 if k % 5 else 800), s(yy))], fill=DARKT, width=int(s(5)))
        k = ease_back((u - 0.45) / 0.3)
        if k > 0: pill(d, 790, 260, 360, 110, "1 METRO", 66, k=k)
        bubbles(d, gt, 100, 700, 150, 880, n=6)
        paste_crow(img, s(940), s(880) + bob, s(240), gt, angle=tilt * 0.5, flip=True)
    elif kind == "rodolito":
        water_box(d, 40, 120, 1040, 1000, gt, col=(40, 120, 175), col2=(25, 85, 140))
        d.rounded_rectangle((s(40), s(880), s(1040), s(1000)), radius=s(30), fill=SAND)
        g = ease_back(min(1, u / 0.4))
        rhodolith(d, 360, 520, 230, layers=7, k=max(0.01, g))
        # pedaço de alga crescendo em cima
        seaweed(d, 360, 330, 180 * g, gt, width=10)
        # bola de tênis para comparar
        k1 = ease_back((u - 0.3) / 0.3)
        if k1 > 0:
            r = 85 * min(1, k1)
            d.ellipse((s(780 - r), s(560 - r), s(780 + r), s(560 + r)), fill=TENNIS)
            d.arc((s(780 - r * 1.6), s(560 - r), s(780 - r * 0.2), s(560 + r)), -60, 60, fill=WHITE, width=int(s(8)))
            d.arc((s(780 + r * 0.2), s(560 - r), s(780 + r * 1.6), s(560 + r)), 120, 240, fill=WHITE, width=int(s(8)))
            ctext(d, s(670), s(510), "=", s(80), WHITE)
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0: pill(d, 540, 210, 420, 110, "SÉCULOS", 70, k=k2)
        paste_crow(img, s(940), s(880) + bob, s(230), gt, angle=tilt * 0.5, flip=True)
    elif kind == "sonar":
        # céu + barco + ondas de sonar descendo até a floresta
        d.rounded_rectangle((s(40), s(120), s(1040), s(330)), radius=s(30), fill=(120, 190, 240, 220))
        sun(d, 900, 200, 45, gt)
        water_box(d, 40, 300, 1040, 1000, gt, col=WATER, col2=DEEP, r=0)
        E.sea(d, 300, gt, col=WATER + (255,), x0=40, x1=1040, y1=360)
        bx = 420 + math.sin(gt * 0.8) * 20; by = 295 + math.sin(gt * 2) * 6
        d.polygon([(s(bx - 140), s(by - 30)), (s(bx + 140), s(by - 30)), (s(bx + 100), s(by + 30)), (s(bx - 100), s(by + 30))], fill=BOAT)
        d.rectangle((s(bx - 50), s(by - 90), s(bx + 40), s(by - 30)), fill=RED)
        for i in range(4):
            p_ = (gt * 0.6 + i / 4) % 1
            yy = by + 40 + p_ * 520; ww = 60 + p_ * 380
            d.arc((s(bx - ww), s(yy - 40), s(bx + ww), s(yy + 40)), 20, 160, fill=(255, 230, 140, int(255 * (1 - p_))), width=int(s(8)))
        d.rectangle((s(40), s(900), s(1040), s(1000)), fill=SAND)
        for i in range(10):
            seaweed(d, 80 + i * 100, 915, 120 + (i % 3) * 40, gt, ph=i, width=7)
        k = ease_back((u - 0.35) / 0.3)
        if k > 0: pill(d, 830, 560, 300, 110, "60 m", 74, k=k)
        d.line([(s(830), s(370)), (s(830), s(500))], fill=WHITE, width=int(s(6)))
        d.line([(s(830), s(620)), (s(830), s(880))], fill=WHITE, width=int(s(6)))
        paste_crow(img, s(160), s(700) + bob, s(200), gt, angle=tilt * 0.5)
    elif kind == "tropico":
        # dois painéis: mar frio (gelo) x mar quente (sol)
        water_box(d, 40, 160, 520, 900, gt, col=(150, 200, 230), col2=(80, 130, 190))
        water_box(d, 560, 160, 1040, 900, gt, col=(40, 170, 190), col2=(20, 110, 150))
        for i in range(4):  # floco de neve
            cx_, cy_ = 280, 270
            a = math.radians(i * 45 + gt * 20)
            d.line([(s(cx_ - math.cos(a) * 60), s(cy_ - math.sin(a) * 60)), (s(cx_ + math.cos(a) * 60), s(cy_ + math.sin(a) * 60))], fill=WHITE, width=int(s(10)))
        sun(d, 800, 270, 55, gt)
        for i in range(4):
            seaweed(d, 110 + i * 110, 880, 260, gt, ph=i, col=(110, 120, 60), col2=(80, 90, 40), width=8)
        g = ease_out(min(1, max(0, (u - 0.2) / 0.5)))
        for i in range(4):
            seaweed(d, 620 + i * 110, 880, 320 * g, gt, ph=i + 2, width=10)
        ctext(d, s(280), s(380), "FRIO", s(56), WHITE)
        ctext(d, s(800), s(380), "QUENTE", s(56), YELLOW)
        k = ease_back((u - 0.5) / 0.3)
        if k > 0: pill(d, 800, 960, 440, 100, "NOVIDADE!", 60, k=k)
        paste_crow(img, s(200), s(920) + bob, s(200), gt, angle=tilt * 0.5)
    elif kind == "carbono":
        water_box(d, 40, 200, 1040, 1000, gt, col=WATER, col2=DEEP)
        d.rounded_rectangle((s(40), s(120), s(1040), s(230)), radius=s(30), fill=(170, 200, 230, 200))
        E.sea(d, 220, gt, col=WATER + (255,), x0=40, x1=1040, y1=280)
        # bolinhas de carbono descendo com pedacinhos de alga
        for i in range(9):
            p_ = (gt * 0.22 + i / 9) % 1
            x = 120 + (i * 97) % 780; y = 150 + p_ * 780
            if i % 2:
                d.ellipse((s(x - 26), s(y - 26), s(x + 26), s(y + 26)), fill=(70, 70, 85, 220))
                ctext(d, s(x), s(y - 16), "C", s(28), WHITE)
            else:
                d.ellipse((s(x - 30), s(y - 10), s(x + 30), s(y + 10)), fill=ALGA)
        d.rectangle((s(40), s(930), s(1040), s(1000)), fill=(10, 25, 60))
        k = ease_back((u - 0.35) / 0.3)
        if k > 0: pill(d, 540, 560, 640, 120, "50 MIL TONELADAS", 60, k=k)
        paste_crow(img, s(930), s(860) + bob, s(230), gt, angle=tilt * 0.5, flip=True)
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
