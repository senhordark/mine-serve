"""Pegadas de gato em telha romana viralizam — gatos e a história — 05/12/2026, baseado em make_tardigrado.py."""
import math, sys, os, random
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, sun

RED = (240, 80, 70); DARKT = (40, 30, 70)
TILE = (205, 110, 70); TILE2 = (175, 88, 55); TILE3 = (225, 140, 95); PRINT = (130, 62, 40)
CAT = (245, 165, 80); CAT2 = (215, 125, 50); CATD = (60, 40, 40)
WILD = (205, 180, 130); WILD2 = (150, 120, 85)
LEO = (225, 185, 110); LEO2 = (95, 60, 35)
SEA = (70, 140, 220); LAND = (120, 190, 120); LAND2 = (225, 195, 130); SAND = (232, 196, 130); SAND2 = (210, 170, 105)
GREY = (190, 195, 210)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="Pegadas de gato de quase 2 mil anos!",
         body="A telha antiga viralizou. Vem ver 6 fatos sobre gatos e a história!"),
    dict(kind="telha", dur=5.0, label="FATO 01 / 06", title="Telha romana do ano 100",
         body="Feita na Inglaterra. O gatinho pisou no barro enquanto ele secava ao sol."),
    dict(kind="raras", dur=5.0, label="FATO 02 / 06", title="Pegada de gato é rara",
         body="Marcas de cachorro e de sapato aparecem nessas telhas. As de gato, quase nunca!"),
    dict(kind="europa", dur=5.0, label="FATO 03 / 06", title="Na Europa só há ~2 mil anos",
         body="Estudo de 2025: os gatos vieram do norte da África, provavelmente de navio."),
    dict(kind="chipre", dur=5.0, label="FATO 04 / 06", title="Amizade de 9.500 anos",
         body="Em Chipre, um gato foi enterrado junto com uma pessoa."),
    dict(kind="selvagem", dur=5.0, label="FATO 05 / 06", title="O avô de todos os gatos",
         body="Um gato selvagem do Oriente Médio, que ainda vive nos desertos."),
    dict(kind="china", dur=5.0, label="FATO 06 / 06", title="China: só há ~1.400 anos",
         body="Chegou pela Rota da Seda. Antes, o povo convivia com o gato-leopardo."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual fato te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES

def s(v): return v * S2

def paw(d, x, y, r, col=PRINT, rot=0.0, alpha=255):
    """pegada de gato (almofada + 4 dedos, sem garras)."""
    c = col + (alpha,)
    ca, sa = math.cos(rot), math.sin(rot)
    R = lambda dx, dy: (x + dx * ca - dy * sa, y + dx * sa + dy * ca)
    px, py = R(0, 0.25 * r)
    d.ellipse((s(px - r * 0.55), s(py - r * 0.45), s(px + r * 0.55), s(py + r * 0.45)), fill=c)
    for dx, dy in [(-0.62, -0.38), (-0.22, -0.78), (0.22, -0.78), (0.62, -0.38)]:
        tx, ty = R(dx * r, dy * r)
        d.ellipse((s(tx - r * 0.2), s(ty - r * 0.25), s(tx + r * 0.2), s(ty + r * 0.25)), fill=c)

def dogpaw(d, x, y, r, col=PRINT):
    d.ellipse((s(x - r * 0.6), s(y - r * 0.2), s(x + r * 0.6), s(y + r * 0.7)), fill=col)
    for dx, dy in [(-0.55, -0.45), (-0.2, -0.85), (0.2, -0.85), (0.55, -0.45)]:
        tx, ty = x + dx * r, y + dy * r
        d.ellipse((s(tx - r * 0.22), s(ty - r * 0.3), s(tx + r * 0.22), s(ty + r * 0.3)), fill=col)
        d.polygon([(s(tx - 6), s(ty - r * 0.3)), (s(tx + 6), s(ty - r * 0.3)), (s(tx + dx * 8), s(ty - r * 0.55))], fill=col)

def shoe(d, x, y, sc=1.0, col=PRINT):
    """marca de sandália romana com cravos."""
    d.rounded_rectangle((s(x - 45 * sc), s(y - 120 * sc), s(x + 45 * sc), s(y + 120 * sc)), radius=s(45 * sc), outline=col, width=int(s(7)))
    for j in range(7):
        for i in (-1, 0, 1):
            yy = y - 95 * sc + j * 32 * sc
            d.ellipse((s(x + i * 22 * sc - 6), s(yy - 6), s(x + i * 22 * sc + 6), s(yy + 6)), fill=col)

def tile(d, x0, y0, x1, y1):
    d.rounded_rectangle((s(x0), s(y0), s(x1), s(y1)), radius=s(24), fill=TILE)
    d.rounded_rectangle((s(x0), s(y0), s(x0 + 40), s(y1)), radius=s(20), fill=TILE2)
    d.rounded_rectangle((s(x1 - 40), s(y0), s(x1), s(y1)), radius=s(20), fill=TILE2)
    rnd = random.Random(int(x0 + y0))
    for i in range(18):
        px, py = rnd.uniform(x0 + 60, x1 - 60), rnd.uniform(y0 + 20, y1 - 20)
        d.ellipse((s(px - 4), s(py - 4), s(px + 4), s(py + 4)), fill=TILE3)

def cat(d, x, y, Lg, gt, flip=False, walk=1.0, col=CAT, col2=CAT2, stripes=False, spots=False, sit=False):
    """gato de lado, desenho original simples; x,y = centro do corpo; Lg ~ comprimento."""
    k = -1 if flip else 1
    u = Lg / 400.0
    P = lambda dx, dy: (s(x + k * dx * u), s(y + dy * u))
    def E_(cx, cy, rx, ry, fill):
        a, b = P(cx - rx, cy - ry), P(cx + rx, cy + ry)
        d.ellipse((min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1])), fill=fill)
    # rabo (curva de bolinhas)
    for i in range(14):
        t = i / 13
        tx = -150 - 60 * math.sin(t * 1.6) + 10 * t
        ty = 0 - 190 * t + math.sin(gt * 3 + t * 3) * 18 * t
        E_(tx, ty, 18, 18, col2 if (stripes and i % 3 == 0) else col)
    if not sit:
        for j, lx in enumerate([-110, -70, 70, 110]):
            back = j in (1, 3)
            sw = math.sin(gt * 7 + j * 1.6) * 16 * walk
            cc = col2 if back else col
            a, b = P(lx + sw - 18, 40), P(lx + sw + 18, 150)
            d.rounded_rectangle((min(a[0], b[0]), a[1], max(a[0], b[0]), b[1]), radius=s(16 * u), fill=cc)
            E_(lx + sw, 150, 24, 12, cc)
        E_(0, 20, 175, 80, col)
    else:
        E_(-40, 40, 140, 120, col)
        E_(50, 150, 30, 18, col); E_(-120, 150, 60, 25, col2)
    if stripes:
        for xx in (-90, -40, 10, 60):
            a, b = P(xx - 10, -55), P(xx + 10, 10)
            d.rectangle((min(a[0], b[0]), a[1], max(a[0], b[0]), b[1]), fill=col2)
    if spots:
        rnd = random.Random(4)
        for i in range(9):
            sx, sy = rnd.uniform(-140, 120), rnd.uniform(-30, 60)
            E_(sx, sy, 16, 12, col2)
    hx, hy = (160, -60) if not sit else (60, -80)
    # orelhas
    for ex in (-38, 32):
        d.polygon([P(hx + ex - 26, hy - 40), P(hx + ex + 26, hy - 40), P(hx + ex + 4 * k, hy - 110)], fill=col)
        d.polygon([P(hx + ex - 12, hy - 45), P(hx + ex + 12, hy - 45), P(hx + ex + 3 * k, hy - 85)], fill=(250, 170, 170))
    E_(hx, hy, 78, 70, col)
    E_(hx + 30, hy + 25, 34, 24, (255, 235, 210))
    blink = (gt % 3.4) < 0.12
    for ex in (-25, 35):
        if blink: d.line([P(hx + ex - 10, hy - 8), P(hx + ex + 10, hy - 8)], fill=CATD, width=int(s(5 * u)))
        else:
            E_(hx + ex, hy - 8, 11, 15, CATD); E_(hx + ex + 3, hy - 13, 4, 4, (255, 255, 255))
    E_(hx + 32, hy + 14, 8, 6, (240, 120, 130))
    for dy in (-6, 6):
        d.line([P(hx + 60, hy + 22 + dy), P(hx + 120, hy + 16 + dy * 2.5)], fill=(255, 255, 255, 200), width=int(s(3)))

def person(d, x, y, sc=1.0, col=(255, 220, 190)):
    d.ellipse((s(x - 38 * sc), s(y - 170 * sc), s(x + 38 * sc), s(y - 94 * sc)), fill=col)
    d.rounded_rectangle((s(x - 55 * sc), s(y - 90 * sc), s(x + 55 * sc), s(y + 60 * sc)), radius=s(40 * sc), fill=(110, 170, 240))

def pill(d, cx, cy, w, h, text, size, bg=YELLOW, fg=DARKT, k=1.0):
    k = min(1, k)
    d.rounded_rectangle((s(cx - w / 2 * k), s(cy - h / 2 * k), s(cx + w / 2 * k), s(cy + h / 2 * k)), radius=s(h / 2 * k), fill=bg)
    if k > 0.6: ctext(d, s(cx), s(cy - size * 0.62 * k), text, s(size * k), fg)

def heart(d, x, y, r, col=(255, 110, 140)):
    d.ellipse((s(x - r), s(y - r * 0.8), s(x), s(y + r * 0.2)), fill=col)
    d.ellipse((s(x), s(y - r * 0.8), s(x + r), s(y + r * 0.2)), fill=col)
    d.polygon([(s(x - r * 0.95), s(y - r * 0.1)), (s(x + r * 0.95), s(y - r * 0.1)), (s(x), s(y + r))], fill=col)

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind == "hook":
        tile(d, 140, 180, 940, 760)
        steps = [(300, 640, -0.3), (400, 540, -0.3), (520, 470, -0.2), (620, 380, -0.2), (740, 320, -0.1)]
        for i, (px, py, r_) in enumerate(steps):
            if u > 0.1 + i * 0.12: paw(d, px, py, 48, rot=r_)
        k = ease_back((u - 0.55) / 0.3)
        if k > 0: pill(d, 540, 880, 560, 110, "VIRALIZOU!", 66, bg=RED, fg=WHITE, k=k)
        paste_crow(img, s(900), s(870) + bob, s(220), gt, angle=tilt, flip=True)
        for i, (sx, sy, r) in enumerate([(150, 110, 24), (980, 90, 18), (560, 70, 16)]):
            kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
            star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))
    elif kind == "outro":
        cat(d, 400, 640, 440, gt, sit=True, walk=0)
        for i, (px, py) in enumerate([(180, 900), (330, 960), (480, 900)]):
            paw(d, px, py, 36, col=(255, 255, 255), alpha=160)
        paste_crow(img, s(860), s(380) + bob, s(280), gt, angle=tilt, flip=True)
        for i, (sx, sy, r) in enumerate([(150, 110, 24), (980, 90, 18), (560, 70, 16)]):
            kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
            star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))
    elif kind == "telha":
        sun(d, 880, 150, 70, gt, col=(255, 215, 110))
        tile(d, 100, 560, 980, 900)
        p = min(1, max(0, (u - 0.1) / 0.6))
        cx = 120 + 760 * p
        for i in range(6):
            fx = 180 + i * 130
            if fx < cx - 60: paw(d, fx, 760 + (20 if i % 2 else -30), 38, rot=1.57)
        cat(d, cx, 440, 340, gt, walk=1.0 if p < 1 else 0)
        k = ease_back((u - 0.5) / 0.3)
        if k > 0: pill(d, 300, 1000, 400, 100, "ANO 100", 62, bg=RED, fg=WHITE, k=k)
        k2 = ease_back((u - 0.62) / 0.3)
        if k2 > 0: pill(d, 750, 1000, 440, 100, "INGLATERRA", 56, k=k2)
        paste_crow(img, s(150), s(180) + bob, s(180), gt, angle=tilt * 0.5)
    elif kind == "raras":
        tile(d, 80, 150, 1000, 820)
        shoe(d, 260, 470, 1.2); shoe(d, 420, 420, 1.1)
        dogpaw(d, 640, 300, 50); dogpaw(d, 800, 420, 50); dogpaw(d, 640, 560, 50); dogpaw(d, 860, 680, 46)
        paw(d, 560, 720, 40)
        k = ease_back((u - 0.35) / 0.3)
        if k > 0:
            r = 80 + 8 * math.sin(gt * 6)
            d.ellipse((s(560 - r), s(710 - r), s(560 + r), s(710 + r)), outline=YELLOW, width=int(s(10)))
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0: pill(d, 540, 960, 460, 110, "RARÍSSIMA!", 66, bg=RED, fg=WHITE, k=k2)
        paste_crow(img, s(940), s(940) + bob, s(170), gt, angle=tilt * 0.5, flip=True)
    elif kind == "europa":
        d.rounded_rectangle((s(30), s(130), s(1050), s(1060)), radius=s(40), fill=SEA + (120,))
        d.chord((s(30), s(-150), s(1050), s(380)), 0, 180, fill=LAND)
        ctext(d, s(230), s(200), "EUROPA", s(56), WHITE)
        d.ellipse((s(-200), s(760), s(1300), s(1400)), fill=LAND2)
        ctext(d, s(540), s(880), "ÁFRICA", s(60), DARKT)
        p = ease_out(min(1, max(0, (u - 0.05) / 0.7)))
        bx, by = 480 + 60 * p, 720 - 300 * p + math.sin(gt * 3) * 8
        for i in range(8):
            yy = by + 60 + i * 40
            if yy < 720: d.ellipse((s(bx - 6), s(yy), s(bx + 6), s(yy + 12)), fill=(255, 255, 255, 150))
        d.polygon([(s(bx - 140), s(by)), (s(bx + 140), s(by)), (s(bx + 100), s(by + 60)), (s(bx - 100), s(by + 60))], fill=(150, 98, 60))
        d.line([(s(bx), s(by)), (s(bx), s(by - 190))], fill=(110, 70, 45), width=int(s(10)))
        d.polygon([(s(bx + 6), s(by - 180)), (s(bx + 6), s(by - 30)), (s(bx + 120), s(by - 40))], fill=(250, 245, 235))
        cat(d, bx - 70, by - 50, 110, gt, walk=0, sit=True)
        k = ease_back((u - 0.5) / 0.3)
        if k > 0: pill(d, 540, 1000, 560, 100, "≈ 2 MIL ANOS", 60, bg=RED, fg=WHITE, k=k)
        paste_crow(img, s(930), s(560) + bob, s(180), gt, angle=tilt * 0.5, flip=True)
    elif kind == "chipre":
        d.rectangle((0, s(200), s(1080), s(1060)), fill=SEA + (110,))
        d.ellipse((s(80), s(520), s(1000), s(900)), fill=SAND)
        d.ellipse((s(200), s(560), s(880), s(780)), fill=LAND)
        person(d, 420, 720, 1.2)
        cat(d, 640, 700, 200, gt, sit=True, walk=0)
        k = ease_back((u - 0.25) / 0.3)
        if k > 0: heart(d, 535, 470 + math.sin(gt * 3) * 10, 55 * min(1, k))
        ctext(d, s(540), s(290), "CHIPRE", s(64), WHITE)
        k2 = ease_back((u - 0.45) / 0.3)
        if k2 > 0: pill(d, 540, 990, 560, 110, "9.500 ANOS", 70, bg=RED, fg=WHITE, k=k2)
        paste_crow(img, s(940), s(330) + bob, s(180), gt, angle=tilt * 0.5, flip=True)
    elif kind == "selvagem":
        sun(d, 860, 160, 80, gt, col=(255, 210, 100))
        d.ellipse((s(-300), s(620), s(700), s(1200)), fill=SAND2)
        d.ellipse((s(300), s(580), s(1400), s(1200)), fill=SAND)
        cat(d, 520, 560, 420, gt, col=WILD, col2=WILD2, stripes=True, walk=0.7)
        k = ease_back((u - 0.4) / 0.3)
        if k > 0: pill(d, 540, 990, 600, 110, "ORIENTE MÉDIO", 62, bg=RED, fg=WHITE, k=k)
        paste_crow(img, s(150), s(200) + bob, s(180), gt, angle=tilt * 0.5)
    elif kind == "china":
        # estrada da seda pontilhada com caravana: gato andando; gato-leopardo esperando
        for i in range(14):
            xx = 40 + i * 75; yy = 760 + math.sin(i * 0.6) * 30
            d.rounded_rectangle((s(xx), s(yy), s(xx + 45), s(yy + 16)), radius=s(8), fill=SAND)
        p = min(1, max(0, (u - 0.05) / 0.6))
        cat(d, 120 + 440 * p, 620, 250, gt, walk=1 if p < 1 else 0)
        cat(d, 830, 560, 260, gt, col=LEO, col2=LEO2, spots=True, sit=True, flip=True, walk=0)
        ctext(d, s(830), s(290), "gato-leopardo", s(46), WHITE)
        ctext(d, s(330), s(870), "Rota da Seda", s(46), YELLOW)
        k = ease_back((u - 0.45) / 0.3)
        if k > 0: pill(d, 540, 1000, 580, 100, "≈ 1.400 ANOS", 60, bg=RED, fg=WHITE, k=k)
        paste_crow(img, s(160), s(220) + bob, s(170), gt, angle=tilt * 0.5)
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
            lt = SCENES[i]["dur"] * 0.85
            ims.append(L.frame_at(SCENES[i], L.build_text(SCENES[i]), lt, st[i] + lt).resize((540, 960)))
        sh = Image.new("RGB", (540 * 4, 960 * 2)); [sh.paste(im, ((k % 4) * 540, (k // 4) * 960)) for k, im in enumerate(ims)]
        sh.save("outc/sheet.jpg", quality=88)
    else:
        only = [int(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else range(len(SCENES))
        for i in only: C.render_scene(i, st[i])
