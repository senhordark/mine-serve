"""Porco-espinho que brilha sob UV (30/11/2026) — baseado em make_leopardo.py."""
import math, sys, os, random
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, sun, sea, lerp


RED = (240, 80, 70); DARKT = (40, 30, 70)
BROWN = (120, 86, 58); BROWN2 = (92, 64, 44); QUILL = (236, 214, 150); QTIP = (110, 80, 55)
GLOWG = (90, 255, 150); GLOWB = (90, 170, 255); UVC = (170, 90, 255)
TRUNK = (110, 74, 48); LEAF = (70, 140, 80); LEAF2 = (50, 110, 64); NIGHT = (22, 16, 48)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="O porco-espinho que brilha!",
         body="Cientistas do México flagraram o brilho na luz ultravioleta."),
    dict(kind="cor", dur=5.0, label="FATO 01 / 06", title="Brilho verde e azul",
         body="Ninguém sabe pra que serve. Talvez ajude a se acharem no escuro."),
    dict(kind="acaso", dur=5.0, label="FATO 02 / 06", title="Descoberto por acaso",
         body="Num exame de rotina, a lanterna UV fez duas fêmeas acenderem."),
    dict(kind="vinte", dur=5.0, label="FATO 03 / 06", title="20 testados, 20 brilharam",
         body="Todos os animais vivos examinados tinham o brilho."),
    dict(kind="cabeca", dur=5.0, label="FATO 04 / 06", title="A cabeça brilha mais",
         body="E os espinhos ficam verdes, com as pontas azuis."),
    dict(kind="museu", dur=5.0, label="FATO 05 / 06", title="No museu, quase apagado",
         body="Em animais guardados há anos, o brilho vai sumindo."),
    dict(kind="outros", dur=5.0, label="FATO 06 / 06", title="+100 mamíferos brilham",
         body="Até o ornitorrinco e o vombate, segundo um estudo de 2023."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual fato te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES

def s(v): return v * S2

def pill(d, cx, cy, w, h, text, size, bg=YELLOW, fg=DARKT, k=1.0):
    k = min(1, k)
    d.rounded_rectangle((s(cx - w / 2 * k), s(cy - h / 2 * k), s(cx + w / 2 * k), s(cy + h / 2 * k)), radius=s(h / 2 * k), fill=bg)
    if k > 0.6: ctext(d, s(cx), s(cy - size * 0.62 * k), text, s(size * k), fg)

def porc(d, x, y, sz, gt, g=0.0, flip=False, seed=1, headglow=1.6):
    """porco-espinho de lado (desenho original). g = intensidade do brilho UV (0..1)."""
    k = -1 if flip else 1; u = sz / 400.0
    P = lambda dx, dy: (s(x + k * dx * u), s(y + dy * u))
    def E_(cx, cy, rx, ry, fill):
        a, b = P(cx - rx, cy - ry), P(cx + rx, cy + ry)
        d.ellipse((min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1])), fill=fill)
    g = max(0.0, min(1.0, g))
    if g > 0:
        for r, a in ((1.35, 40), (1.18, 60)):
            E_(0, -20, 230 * r, 150 * r, GLOWG + (int(a * g),))
        E_(175, 10, 120 * headglow * 0.8, 110 * headglow * 0.8, (150, 255, 220, int(90 * g)))
    body = lerp(BROWN, (60, 120, 110), g * 0.6); body2 = lerp(BROWN2, (40, 90, 100), g * 0.6)
    # cauda preênsil enrolada
    pts = []
    for i in range(14):
        t = i / 13; a = math.pi * 0.2 + t * math.pi * 1.6
        rr = 70 * (1 - t * 0.55)
        pts.append((-200 - 30 * t + math.cos(a) * rr * t * 1.2, 40 + math.sin(a) * rr * t + math.sin(gt * 1.5) * 4 * t))
    for (px, py) in pts: E_(px, py, 18, 18, body2)
    # patas
    for lx in (-110, -40, 60, 120):
        E_(lx, 100, 26, 30, body2)
    E_(0, 0, 190, 115, body)
    # espinhos (atrás da cabeça, na parte de cima)
    rnd = random.Random(seed)
    qcol = lerp(QUILL, GLOWG, g); tcol = lerp(QTIP, GLOWB, g)
    for i in range(46):
        a = math.pi * (1.02 + 0.9 * i / 45) + rnd.uniform(-0.04, 0.04)
        bx, by = math.cos(a) * 175, math.sin(a) * 105
        ln = rnd.uniform(70, 105)
        ex, ey = bx + math.cos(a) * ln, by + math.sin(a) * ln
        mx, my = bx + math.cos(a) * ln * 0.72, by + math.sin(a) * ln * 0.72
        d.line([P(bx, by), P(mx, my)], fill=qcol, width=max(2, int(s(7 * u))))
        d.line([P(mx, my), P(ex, ey)], fill=tcol, width=max(2, int(s(6 * u))))
    # cabeça
    hc = lerp(body, (120, 240, 200), g * 0.8)
    E_(175, 15, 85, 75, hc)
    E_(250, 35, 42, 32, lerp((150, 110, 80), (160, 255, 210), g))
    E_(286, 32, 16, 14, (240, 140, 150))
    E_(195, -8, 13, 13, (20, 20, 20)); E_(199, -12, 4, 4, (255, 255, 255))
    E_(140, -50, 16, 12, body2)
    for wy in (30, 42):
        d.line([P(275, wy), P(330, wy - 10 + (wy - 36))], fill=(255, 255, 255, 170), width=max(1, int(s(3 * u))))

def night(d, x0=60, y0=140, x1=1020, y1=960):
    d.rounded_rectangle((s(x0), s(y0), s(x1), s(y1)), radius=s(40), fill=NIGHT + (235,))

def lantern(d, x, y, ang, on, length=520):
    ca, sa = math.cos(ang), math.sin(ang)
    if on > 0:
        w = 0.28
        tip = [(x + math.cos(ang - w) * length, y + math.sin(ang - w) * length), (x + math.cos(ang + w) * length, y + math.sin(ang + w) * length)]
        d.polygon([(s(x), s(y))] + [(s(a), s(b)) for a, b in tip], fill=UVC + (int(80 * on),))
    # corpo da lanterna
    bx, by = x - ca * 110, y - sa * 110
    d.line([(s(bx), s(by)), (s(x), s(y))], fill=(60, 60, 70), width=int(s(46)))
    d.ellipse((s(x - 30), s(y - 30), s(x + 30), s(y + 30)), fill=lerp((90, 90, 100), UVC, on))

def platypus(d, x, y, sc, g):
    col = lerp((120, 80, 55), (110, 230, 200), g)
    if g > 0: d.ellipse((s(x - 170 * sc), s(y - 90 * sc), s(x + 170 * sc), s(y + 90 * sc)), fill=GLOWG + (int(50 * g),))
    d.ellipse((s(x - 150 * sc), s(y - 35 * sc), s(x + 30 * sc), s(y + 25 * sc)), fill=lerp((100, 70, 50), (90, 200, 180), g))
    d.ellipse((s(x - 90 * sc), s(y - 55 * sc), s(x + 90 * sc), s(y + 55 * sc)), fill=col)
    d.rounded_rectangle((s(x + 70 * sc), s(y - 22 * sc), s(x + 165 * sc), s(y + 18 * sc)), radius=s(18 * sc), fill=(60, 60, 70))
    d.ellipse((s(x + 40 * sc), s(y - 30 * sc), s(x + 56 * sc), s(y - 14 * sc)), fill=(20, 20, 20))
    for lx in (-50, 40):
        d.ellipse((s(x + lx * sc - 30 * sc), s(y + 35 * sc), s(x + lx * sc + 30 * sc), s(y + 65 * sc)), fill=(60, 60, 70))

def wombat(d, x, y, sc, g):
    col = lerp((140, 115, 95), (170, 230, 255), g)
    if g > 0: d.ellipse((s(x - 160 * sc), s(y - 120 * sc), s(x + 160 * sc), s(y + 120 * sc)), fill=GLOWB + (int(50 * g),))
    d.ellipse((s(x - 120 * sc), s(y - 75 * sc), s(x + 120 * sc), s(y + 80 * sc)), fill=col)
    d.ellipse((s(x + 50 * sc), s(y - 90 * sc), s(x + 150 * sc), s(y + 10 * sc)), fill=col)
    d.ellipse((s(x + 60 * sc), s(y - 110 * sc), s(x + 90 * sc), s(y - 75 * sc)), fill=col)
    d.ellipse((s(x + 118 * sc), s(y - 55 * sc), s(x + 150 * sc), s(y - 30 * sc)), fill=(60, 50, 50))
    d.ellipse((s(x + 95 * sc), s(y - 62 * sc), s(x + 108 * sc), s(y - 49 * sc)), fill=(20, 20, 20))
    for lx in (-80, 70):
        d.ellipse((s(x + lx * sc - 26 * sc), s(y + 55 * sc), s(x + lx * sc + 26 * sc), s(y + 95 * sc)), fill=lerp((110, 90, 75), col, g))

def branch(d, y=860, gt=0):
    d.polygon([(s(-20), s(y)), (s(1100), s(y - 60)), (s(1100), s(y - 20)), (s(-20), s(y + 40))], fill=TRUNK)
    for (cx, cy, r) in [(120, y - 60, 90), (980, y - 120, 110)]:
        d.ellipse((s(cx - r), s(cy - r * 0.6), s(cx + r), s(cy + r * 0.6)), fill=LEAF)
        d.ellipse((s(cx - r * 0.6), s(cy - r * 0.5), s(cx + r * 0.5), s(cy + r * 0.2)), fill=LEAF2)

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        night(d)
        branch(d, 820)
        g = (0.5 + 0.5 * math.sin(gt * 2.2)) if kind == "hook" else 1.0
        if kind == "hook": lantern(d, 860, 260, math.radians(150), g, 560)
        porc(d, 430, 640, 400, gt, g=g)
        paste_crow(img, s(880 if kind == "outro" else 200), s(330 if kind == "outro" else 300) + bob, s(240), gt, angle=tilt, flip=(kind == "outro"))
        if kind == "hook":
            k = ease_back((u - 0.2) / 0.3)
            if k > 0: pill(d, 540, 960, 420, 110, "VIRALIZOU!", 64, bg=RED, fg=WHITE, k=k)
        for i, (sx, sy, r) in enumerate([(150, 200, 18), (600, 200, 14), (960, 560, 16)]):
            kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
            star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))
    elif kind == "cor":
        night(d); branch(d, 860)
        g = 0.85 + 0.15 * math.sin(gt * 3)
        porc(d, 300, 690, 300, gt, g=g, seed=2)
        porc(d, 790, 640, 300, gt, g=g, flip=True, seed=5)
        k = ease_back((u - 0.3) / 0.3)
        if k > 0:
            pill(d, 300, 240, 260, 100, "VERDE", 58, bg=GLOWG, k=k)
            pill(d, 760, 240, 260, 100, "AZUL", 58, bg=GLOWB, k=k)
        k2 = ease_back((u - 0.55) / 0.3)
        if k2 > 0: ctext(d, s(545), s(360), "?", s(150 * min(1, k2)), YELLOW)
    elif kind == "acaso":
        d.rounded_rectangle((s(60), s(180), s(1020), s(960)), radius=s(40), fill=(40, 34, 80, 235))
        d.rounded_rectangle((s(140), s(800), s(940), s(840)), radius=s(10), fill=(200, 205, 220))  # mesa
        on = ease_out(min(1, max(0, (u - 0.2) / 0.25)))
        lantern(d, 930, 330, math.radians(148), on * 0.6, 600)
        porc(d, 400, 620, 260, gt, g=on, seed=3)
        porc(d, 640, 690, 230, gt, g=on, seed=8)
        k = ease_back((u - 0.5) / 0.3)
        if k > 0: pill(d, 400, 270, 420, 110, "POR ACASO!", 62, bg=RED, fg=WHITE, k=k)
        paste_crow(img, s(160), s(380) + bob, s(190), gt, angle=tilt * 0.5)
    elif kind == "vinte":
        night(d, 60, 150, 1020, 900)
        for i in range(20):
            r_, c_ = divmod(i, 5)
            cx, cy = 190 + c_ * 175, 260 + r_ * 160
            on = 1.0 if i / 20 < u * 1.4 else 0.0
            porc(d, cx - 10, cy, 95, gt + i, g=on, seed=i + 1)
        k = ease_back((u - 0.75) / 0.25)
        if k > 0: pill(d, 540, 990, 420, 120, "20 de 20", 74, bg=YELLOW, k=k)
    elif kind == "cabeca":
        night(d)
        g = 0.9 + 0.1 * math.sin(gt * 3)
        porc(d, 470, 640, 560, gt, g=g, seed=4, headglow=2.0)
        k1 = ease_back((u - 0.25) / 0.3); k2 = ease_back((u - 0.45) / 0.3)
        if k1 > 0: pill(d, 800, 250, 380, 100, "CABEÇA", 60, bg=YELLOW, k=k1)
        if k2 > 0:
            pill(d, 260, 250, 360, 100, "pontas azuis", 50, bg=GLOWB, k=k2)
        if k1 > 0:
            d.line([(s(800), s(300)), (s(780), s(520))], fill=YELLOW, width=int(s(8)))
    elif kind == "museu":
        d.rounded_rectangle((s(150), s(220), s(930), s(820)), radius=s(20), fill=(30, 26, 60, 240))
        d.rounded_rectangle((s(150), s(220), s(930), s(820)), radius=s(20), outline=(200, 220, 255, 200), width=int(s(10)))
        d.rectangle((s(200), s(760), s(880), s(800)), fill=(160, 130, 100))
        g = 0.12 + 0.75 * (1 - ease_out(min(1, max(0, (u - 0.1) / 0.6))))
        porc(d, 520, 580, 360, gt, g=g, seed=6)
        lantern(d, 900, 160, math.radians(135), 0.7, 380)
        d.rounded_rectangle((s(380), s(860), s(700), s(940)), radius=s(10), fill=(250, 244, 230))
        ctext(d, s(540), s(872), "MUSEU", s(48), DARKT)
        k = ease_back((u - 0.55) / 0.3)
        if k > 0: pill(d, 540, 170, 440, 100, "APAGANDO...", 58, bg=RED, fg=WHITE, k=k)
        paste_crow(img, s(140), s(900) + bob, s(180), gt, angle=tilt * 0.5)
    elif kind == "outros":
        night(d)
        g = 0.85 + 0.15 * math.sin(gt * 3)
        on1 = ease_out(min(1, max(0, (u - 0.05) / 0.2))); on2 = ease_out(min(1, max(0, (u - 0.25) / 0.2))); on3 = ease_out(min(1, max(0, (u - 0.45) / 0.2)))
        if on1 > 0: platypus(d, 300, 360, 1.1 * on1, g)
        if on2 > 0: wombat(d, 760, 420, 1.0 * on2, g)
        if on3 > 0: porc(d, 520, 730, 260 * on3, gt, g=g, seed=9)
        k = ease_back((u - 0.6) / 0.3)
        if k > 0: pill(d, 540, 990, 600, 120, "+100 ESPÉCIES", 66, bg=YELLOW, k=k)
        paste_crow(img, s(900), s(800) + bob, s(180), gt, angle=tilt * 0.5, flip=True)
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
