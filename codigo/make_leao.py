"""Leão branco (03/12/2026) — baseado em make_leopardo.py (mesmo corvo, fundo roxo, 6 fatos)."""
import math, sys, os, random
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, sun, lerp

RED = (240, 80, 70); DARKT = (40, 30, 70)
TAN = (214, 166, 92); TAN2 = (186, 136, 70); TMANE = (150, 92, 44); TBELLY = (240, 214, 160)
WHT = (246, 238, 222); WHT2 = (222, 210, 188); WMANE = (236, 222, 196); WBELLY = (252, 248, 240)
GRASS = (150, 170, 70); SAV = (214, 176, 90); SAV2 = (190, 150, 70); LAND = (226, 190, 110); OCEAN = (70, 120, 200)
BLUEEYE = (90, 170, 235); GREENEYE = (110, 190, 110); AMBER = (240, 170, 50)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="Filhotes de leão branco viralizaram!",
         body="Por que eles são brancos? Vem ver 6 fatos."),
    dict(kind="olhos", dur=5.0, label="FATO 01 / 06", title="Não é albino!",
         body="Uma mutação rara tira a cor do pelo, mas os olhos continuam coloridos."),
    dict(kind="gene", dur=5.0, label="FATO 02 / 06", title="Um gene escondido",
         body="O pai e a mãe precisam carregar o mesmo gene. Por isso são tão raros."),
    dict(kind="creme", dur=5.0, label="FATO 03 / 06", title="Nem é tão branco assim",
         body="O pelo é um marrom bem clarinho, quase cor de creme."),
    dict(kind="mapa", dur=5.0, label="FATO 04 / 06", title="Só na África do Sul",
         body="Na natureza, só numa pequena região. A maioria vive em reservas ou zoológicos."),
    dict(kind="caca", dur=5.0, label="FATO 05 / 06", title="Camuflagem ruim",
         body="Na savana dourada, o pelo claro atrapalha na hora de caçar."),
    dict(kind="especie", dur=5.0, label="FATO 06 / 06", title="Mesma espécie",
         body="É o leão africano, só com outra cor. E os filhotes nascem com manchinhas!"),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual fato te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES

def s(v): return v * S2

WHITE_LION = dict(col=WHT, col2=WHT2, mane=WMANE, belly=WBELLY, eye=BLUEEYE)
TAN_LION = dict(col=TAN, col2=TAN2, mane=TMANE, belly=TBELLY, eye=AMBER)

def lion(d, x, y, Lg, gt, col, col2, mane, belly, eye, flip=False, adult=True, spots=False, look=0.0):
    """leão de lado, desenho original; x,y = centro do corpo; Lg ~ comprimento do corpo."""
    k = -1 if flip else 1
    u = Lg / 500.0
    P = lambda dx, dy: (s(x + k * dx * u), s(y + dy * u))
    def E_(cx, cy, rx, ry, fill):
        a, b = P(cx - rx, cy - ry), P(cx + rx, cy + ry)
        d.ellipse((min(a[0], b[0]), a[1], max(a[0], b[0]), b[1]), fill=fill)
    sw = math.sin(gt * 2.2) * 16
    bh = 72 if adult else 66
    # cauda com tufo
    pts = [(-200 - 120 * (i / 10), -10 - 110 * (i / 10) ** 1.6 + sw * i / 10) for i in range(11)]
    for (px, py) in pts: E_(px, py, 13, 13, col)
    E_(pts[-1][0], pts[-1][1] - 6, 26, 30, mane if adult else col2)
    # patas
    for lx in (-150, -100, 110, 160):
        c = col2 if lx in (-100, 160) else col
        a, b = P(lx - 24, 0), P(lx + 24, 0)
        d.rounded_rectangle((min(a[0], b[0]), s(y), max(a[0], b[0]), s(y + (bh + 100) * u)), radius=s(16 * u), fill=c)
        E_(lx + 8, bh + 98, 30, 16, col)
    # corpo
    E_(0, 0, 230, bh, col)
    E_(10, bh * 0.45, 180, bh * 0.5, belly)
    if spots:
        rnd = random.Random(7)
        for i in range(10):
            rx, ry = rnd.uniform(-180, 170), rnd.uniform(-bh * 0.6, bh * 0.5)
            E_(rx, ry, 13, 10, col2)
        for lx in (-150, 110):
            E_(lx, bh + 40, 10, 8, col2)
    # cabeça
    hx, hy = (250, -70) if adult else (230, -60)
    hr = 1.0 if adult else 1.15
    if adult:
        for i in range(14):
            a = i / 14 * 2 * math.pi
            E_(hx - 18 + math.cos(a) * 92, hy + math.sin(a) * 100, 58, 58, mane)
        E_(hx - 20, hy, 120, 128, mane)
    for ex in (-46, 26):
        E_(hx + ex * hr, hy - 70 * hr, 22 * hr, 22 * hr, col); E_(hx + ex * hr, hy - 68 * hr, 11 * hr, 11 * hr, col2)
    E_(hx, hy, 82 * hr, 76 * hr, col)
    E_(hx + 58 * hr, hy + 26 * hr, 42 * hr, 32 * hr, belly)
    E_(hx + 90 * hr, hy + 10 * hr, 14 * hr, 11 * hr, (200, 120, 120))
    ex, ey = hx + 30 * hr, hy - 16 * hr
    E_(ex, ey, 15 * hr, 15 * hr, eye); E_(ex + 3 + look * 4, ey, 6 * hr, 10 * hr, (20, 20, 20))
    E_(ex + 7, ey - 6, 3, 3, (255, 255, 255))
    for wy in (18, 30):
        d.line([P(hx + 82 * hr, hy + wy * hr), P(hx + 140 * hr, hy + (wy - 8 + (wy - 24)) * hr)], fill=(255, 255, 255, 200), width=int(s(3)))

def lion_face(d, cx, cy, R, eye, gt, col=WHT, mane=WMANE, belly=WBELLY):
    """rosto de frente, original."""
    for i in range(18):
        a = i / 18 * 2 * math.pi
        rr = R * 0.42
        d.ellipse((s(cx + math.cos(a) * R * 0.9 - rr), s(cy + math.sin(a) * R * 0.9 - rr), s(cx + math.cos(a) * R * 0.9 + rr), s(cy + math.sin(a) * R * 0.9 + rr)), fill=mane)
    d.ellipse((s(cx - R * 1.05), s(cy - R * 1.05), s(cx + R * 1.05), s(cy + R * 1.05)), fill=mane)
    for ex in (-1, 1):
        d.ellipse((s(cx + ex * R * 0.55 - R * 0.2), s(cy - R * 0.85), s(cx + ex * R * 0.55 + R * 0.2), s(cy - R * 0.45)), fill=col)
    d.ellipse((s(cx - R * 0.75), s(cy - R * 0.7), s(cx + R * 0.75), s(cy + R * 0.8)), fill=col)
    blink = (gt % 3.2) < 0.12
    for ex in (-1, 1):
        x0 = cx + ex * R * 0.3; y0 = cy - R * 0.18
        if blink:
            d.line([(s(x0 - R * 0.13), s(y0)), (s(x0 + R * 0.13), s(y0))], fill=(40, 30, 30), width=int(s(6)))
        else:
            d.ellipse((s(x0 - R * 0.14), s(y0 - R * 0.11), s(x0 + R * 0.14), s(y0 + R * 0.11)), fill=eye)
            d.ellipse((s(x0 - R * 0.05), s(y0 - R * 0.1), s(x0 + R * 0.05), s(y0 + R * 0.1)), fill=(20, 20, 20))
            d.ellipse((s(x0 + R * 0.03), s(y0 - R * 0.07), s(x0 + R * 0.07), s(y0 - R * 0.03)), fill=(255, 255, 255))
    d.ellipse((s(cx - R * 0.36), s(cy + R * 0.12), s(cx + R * 0.36), s(cy + R * 0.62)), fill=belly)
    d.polygon([(s(cx - R * 0.14), s(cy + R * 0.12)), (s(cx + R * 0.14), s(cy + R * 0.12)), (s(cx), s(cy + R * 0.3))], fill=(200, 120, 120))
    d.line([(s(cx), s(cy + R * 0.3)), (s(cx), s(cy + R * 0.42))], fill=(120, 80, 70), width=int(s(4)))

def pill(d, cx, cy, w, h, text, size, bg=YELLOW, fg=DARKT, k=1.0):
    k = min(1, k)
    d.rounded_rectangle((s(cx - w / 2 * k), s(cy - h / 2 * k), s(cx + w / 2 * k), s(cy + h / 2 * k)), radius=s(h / 2 * k), fill=bg)
    if k > 0.6: ctext(d, s(cx), s(cy - size * 0.62 * k), text, s(size * k), fg)

def grass(d, y, gt, col=SAV, col2=SAV2, n=40):
    d.rectangle((0, s(y), s(1080), s(1100)), fill=col)
    rnd = random.Random(3)
    for i in range(n):
        gx = rnd.uniform(0, 1080); h_ = rnd.uniform(50, 110); sw = math.sin(gt * 1.6 + i) * 8
        d.polygon([(s(gx - 10), s(y + 10)), (s(gx + 10), s(y + 10)), (s(gx + sw), s(y - h_))], fill=col2 if i % 2 else col)

def antelope(d, x, y, sc, col=(170, 110, 70)):
    d.ellipse((s(x - 70 * sc), s(y - 30 * sc), s(x + 70 * sc), s(y + 30 * sc)), fill=col)
    for lx in (-50, -30, 35, 55):
        d.line([(s(x + lx * sc), s(y + 10 * sc)), (s(x + lx * sc), s(y + 90 * sc))], fill=col, width=int(s(9 * sc)))
    d.line([(s(x - 60 * sc), s(y - 10 * sc)), (s(x - 90 * sc), s(y - 60 * sc))], fill=col, width=int(s(20 * sc)))
    d.ellipse((s(x - 120 * sc), s(y - 85 * sc), s(x - 75 * sc), s(y - 55 * sc)), fill=col)
    for hx in (-85, -100):
        d.line([(s(x + hx * sc), s(y - 80 * sc)), (s(x + (hx + 10) * sc), s(y - 130 * sc))], fill=(70, 50, 40), width=int(s(6 * sc)))

def gene_badge(d, cx, cy, r, gt, k=1.0):
    r *= k
    d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), fill=(255, 255, 255, 235), outline=YELLOW, width=int(s(6)))
    # dupla hélice simples
    for i in range(9):
        t = i / 8; yy = cy - r * 0.65 + t * r * 1.3
        dx = math.sin(t * 2 * math.pi + gt * 2) * r * 0.4
        d.line([(s(cx - dx), s(yy)), (s(cx + dx), s(yy))], fill=(150, 120, 220), width=int(s(4)))
        d.ellipse((s(cx - dx - 6), s(yy - 6), s(cx - dx + 6), s(yy + 6)), fill=(110, 80, 200))
        d.ellipse((s(cx + dx - 6), s(yy - 6), s(cx + dx + 6), s(yy + 6)), fill=RED)

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        d.chord((s(-200), s(820), s(1280), s(1300)), 180, 360, fill=GRASS + (200,))
        if kind == "hook":
            j1 = abs(math.sin(gt * 3.0)) * 30; j2 = abs(math.sin(gt * 3.0 + 1.6)) * 30
            lion(d, 300, 760 - j1, 300, gt, adult=False, spots=True, **WHITE_LION)
            lion(d, 680, 780 - j2, 300, gt + 1, adult=False, spots=True, flip=True, **WHITE_LION)
            k = ease_back((u - 0.2) / 0.3)
            if k > 0: pill(d, 330, 220, 400, 110, "VIRALIZOU!", 64, bg=RED, fg=WHITE, k=k)
            paste_crow(img, s(880), s(400) + bob, s(260), gt, angle=tilt, flip=True)
        else:
            lion(d, 430, 720, 520, gt, **WHITE_LION)
            paste_crow(img, s(880), s(380) + bob, s(300), gt, angle=tilt, flip=True)
        for i, (sx, sy, r) in enumerate([(150, 120, 24), (980, 120, 18), (620, 80, 16)]):
            kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
            star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))
    elif kind == "olhos":
        lion_face(d, 540, 470, 280, BLUEEYE, gt)
        cols = [(BLUEEYE, "azul"), (GREENEYE, "verde"), (AMBER, "dourado")]
        for i, (c, lab) in enumerate(cols):
            k = ease_back((u - 0.25 - i * 0.12) / 0.3)
            if k > 0:
                cx = 220 + i * 320; cy = 900; r = 60 * min(1, k)
                d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), fill=c, outline=WHITE, width=int(s(6)))
                d.ellipse((s(cx - r * 0.35), s(cy - r * 0.7), s(cx + r * 0.35), s(cy + r * 0.7)), fill=(20, 20, 20))
                if k > 0.6: ctext(d, s(cx), s(cy + 72), lab, s(46), WHITE)
        k = ease_back((u - 0.1) / 0.3)
        if k > 0: pill(d, 540, 110, 520, 100, "NÃO É ALBINO", 58, bg=RED, fg=WHITE, k=k)
        paste_crow(img, s(140), s(560) + bob, s(180), gt, angle=tilt * 0.5)
    elif kind == "gene":
        lion(d, 270, 330, 330, gt, **TAN_LION)
        lion(d, 810, 330, 330, gt + 1, flip=True, **dict(TAN_LION, mane=TAN2))
        k1 = ease_back((u - 0.15) / 0.3)
        if k1 > 0:
            gene_badge(d, 200, 160, 55, gt, min(1, k1)); gene_badge(d, 880, 160, 55, gt, min(1, k1))
        g = ease_out(min(1, max(0, (u - 0.35) / 0.3)))
        if g > 0:
            for x0 in (300, 780):
                x1 = x0 + (540 - x0) * g; y1 = 520 + 160 * g
                d.line([(s(x0), s(520)), (s(x1), s(y1))], fill=YELLOW, width=int(s(12)))
        k2 = ease_back((u - 0.55) / 0.3)
        if k2 > 0:
            lion(d, 520, 860, 260 * min(1, k2), gt, adult=False, **WHITE_LION)
            gene_badge(d, 800, 820, 50, gt, min(1, k2))
            pill(d, 540, 1010, 560, 100, "GENE ESCONDIDO", 58, k=k2)
        paste_crow(img, s(140), s(800) + bob, s(180), gt, angle=tilt * 0.5)
    elif kind == "creme":
        lion(d, 460, 520, 560, gt, **WHITE_LION)
        sw_ = [((255, 255, 255), "branco"), (WHT, "creme"), (TAN, "comum")]
        for i, (c, lab) in enumerate(sw_):
            k = ease_back((u - 0.2 - i * 0.12) / 0.3)
            if k > 0:
                cx = 220 + i * 320; cy = 920; w_ = 120 * min(1, k)
                d.rounded_rectangle((s(cx - w_), s(cy - 60), s(cx + w_), s(cy + 60)), radius=s(24), fill=c, outline=(80, 60, 110), width=int(s(4)))
                if k > 0.6: ctext(d, s(cx), s(cy - 30), lab, s(44), DARKT)
        # seta apontando para "creme"
        k = ease_back((u - 0.6) / 0.25)
        if k > 0:
            ay = 790 + math.sin(gt * 5) * 10
            d.polygon([(s(540 - 30), s(ay)), (s(540 + 30), s(ay)), (s(540), s(ay + 50))], fill=YELLOW)
        k2 = ease_back((u - 0.4) / 0.3)
        if k2 > 0: pill(d, 540, 200, 480, 100, "QUASE CREME", 60, k=k2)
        paste_crow(img, s(930), s(330) + bob, s(190), gt, angle=tilt * 0.5, flip=True)
    elif kind == "mapa":
        d.rounded_rectangle((s(150), s(200), s(930), s(900)), radius=s(40), fill=OCEAN + (200,))
        T = lambda q: (s(540 + (q[0] - 540) * 0.78), s(560 + (q[1] - 540) * 0.78))
        africa = [(330, 170), (470, 140), (600, 170), (700, 230), (760, 330), (860, 360), (800, 480), (740, 560),
                  (730, 680), (690, 800), (620, 900), (530, 930), (490, 840), (470, 720), (430, 600), (380, 500),
                  (260, 450), (200, 360), (230, 250)]
        d.polygon([T(q) for q in africa], fill=LAND)
        sa = [(500, 800), (690, 790), (640, 880), (560, 925), (510, 860)]
        g = ease_out(min(1, max(0, (u - 0.15) / 0.3)))
        d.polygon([T(q) for q in sa], fill=lerp(LAND, (240, 130, 70), g))
        if g > 0.5:
            r = 26 + 6 * math.sin(gt * 5)
            cx_, cy_ = T((640, 820)); d.ellipse((cx_ - s(r), cy_ - s(r), cx_ + s(r), cy_ + s(r)), fill=YELLOW, outline=DARKT, width=int(s(5)))
        k = ease_back((u - 0.35) / 0.3)
        if k > 0: pill(d, 540, 960, 520, 100, "ÁFRICA DO SUL", 58, k=k)
        lion(d, 300, 640, 150, gt, **WHITE_LION)
        paste_crow(img, s(880), s(270) + bob, s(150), gt, angle=tilt * 0.5, flip=True)
    elif kind == "caca":
        sun(d, 870, 160, 80, gt)
        grass(d, 720, gt)
        antelope(d, 820, 640, 1.0)
        k = ease_back((u - 0.35) / 0.25)
        if k > 0:
            d.rounded_rectangle((s(700), s(430), s(760), s(540)), radius=s(14), fill=(255, 255, 255, 230))
            ctext(d, s(730), s(436), "!", s(80 * min(1, k)), RED)
        p = ease_out(min(1, u / 0.6))
        lion(d, 160 + 160 * p, 760, 380, gt, **WHITE_LION)
        grass(d, 900, gt + 2, n=30)
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0: pill(d, 540, 960, 600, 100, "CAMUFLAGEM RUIM", 58, bg=RED, fg=WHITE, k=k2)
        paste_crow(img, s(150), s(300) + bob, s(170), gt, angle=tilt * 0.5)
    elif kind == "especie":
        d.chord((s(-200), s(820), s(1280), s(1300)), 180, 360, fill=GRASS + (200,))
        lion(d, 210, 460, 300, gt, **TAN_LION)
        lion(d, 870, 460, 300, gt + 1, flip=True, **WHITE_LION)
        k = ease_back((u - 0.15) / 0.3)
        if k > 0:
            ctext(d, s(540), s(300), "=", s(130 * min(1, k)), YELLOW)
            pill(d, 540, 150, 520, 100, "MESMA ESPÉCIE", 58, k=k)
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0:
            lion(d, 470, 840, 240 * min(1, k2), gt, adult=False, spots=True, **WHITE_LION)
            if k2 > 0.6: ctext(d, s(830), s(800), "manchinhas!", s(46), WHITE)
        paste_crow(img, s(950), s(930) + bob, s(150), gt, angle=tilt * 0.5, flip=True)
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
