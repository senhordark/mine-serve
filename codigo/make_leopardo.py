"""Leopardo (29/11/2026) — baseado em make_jacare.py (mesmo corvo, fundo roxo, 6 fatos)."""
import math, sys, os, random
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, sun, sea, lerp

RED = (240, 80, 70); DARKT = (40, 30, 70)
FUR = (232, 178, 82); FUR2 = (200, 140, 60); BELLY = (250, 236, 200); ROS = (60, 40, 25)
BLK = (34, 30, 38); BLK2 = (52, 46, 58)
TRUNK = (110, 74, 48); LEAF = (70, 140, 80); LEAF2 = (50, 110, 64); GRASS = (150, 170, 70)
LAND = (226, 190, 110); OCEAN = (70, 120, 200)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="O leopardo gordinho viralizou!",
         body="Um zoológico da China desistiu da dieta dele."),
    dict(kind="arvore", dur=5.0, label="FATO 01 / 06", title="Sobe na árvore com a presa",
         body="Mesmo presas mais pesadas que ele. Lá em cima, leões e hienas não pegam."),
    dict(kind="pantera", dur=5.0, label="FATO 02 / 06", title="A pantera negra é um leopardo",
         body="Pelo escuro, mas no sol as manchas aparecem."),
    dict(kind="mapa", dur=5.0, label="FATO 03 / 06", title="O grande felino mais espalhado",
         body="Vive em boa parte da África e também na Ásia."),
    dict(kind="cardapio", dur=5.0, label="FATO 04 / 06", title="Cardápio gigante",
         body="Mais de 90 espécies já registradas, de bichinhos a antílopes."),
    dict(kind="salto", dur=5.0, label="FATO 05 / 06", title="3 m pra cima, 6 m pra frente",
         body="Num salto só. E ainda nada muito bem."),
    dict(kind="manchas", dur=5.0, label="FATO 06 / 06", title="Manchas = impressão digital",
         body="Cada leopardo tem um desenho único."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual fato te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES

def s(v): return v * S2

def rosette(d, x, y, r, col=ROS, inner=None):
    if inner: d.ellipse((s(x - r * 0.6), s(y - r * 0.6), s(x + r * 0.6), s(y + r * 0.6)), fill=inner)
    for k in range(4):
        a = k * math.pi / 2 + 0.4 + (x * 0.013 + y * 0.007)
        px, py = x + math.cos(a) * r * 0.75, y + math.sin(a) * r * 0.75
        d.ellipse((s(px - r * 0.32), s(py - r * 0.32), s(px + r * 0.32), s(py + r * 0.32)), fill=col)

def leopard(d, x, y, Lg, gt, col=FUR, col2=FUR2, belly=BELLY, ros=ROS, flip=False, fat=1.0, pose="stand", seed=3):
    """leopardo de lado, desenho original; x,y = centro do corpo; Lg ~ comprimento sem cauda."""
    k = -1 if flip else 1
    u = Lg / 500.0
    P = lambda dx, dy: (s(x + k * dx * u), s(y + dy * u))
    def E_(cx, cy, rx, ry, fill):
        a, b = P(cx - rx, cy - ry), P(cx + rx, cy + ry)
        d.ellipse((min(a[0], b[0]), a[1], max(a[0], b[0]), b[1]), fill=fill)
    sw = math.sin(gt * 2.0) * 18
    bh = 70 * fat
    # cauda
    pts = []
    for i in range(12):
        t = i / 11
        pts.append((-200 - 160 * t, -20 - 90 * t * t + sw * t))
    for (px, py) in pts:
        E_(px, py, 20, 20, col)
    E_(pts[-1][0], pts[-1][1], 22, 22, ros)
    # patas
    if pose == "jump":
        legs = [(-150, 40, -260, 90), (-110, 40, -220, 100), (140, 30, 260, 70), (110, 30, 230, 90)]
        for (ax, ay, bx, by) in legs:
            d.line([P(ax, ay * fat), P(bx, by)], fill=col2, width=int(s(40 * u)))
            E_(bx, by, 24, 18, col2)
    elif pose == "lie":
        for lx in (120, 175):
            E_(lx + 40, 50 * fat, 70, 22, col2)
    else:
        for lx in (-150, -100, 110, 160):
            d.rounded_rectangle((min(P(lx - 22, 0)[0], P(lx + 22, 0)[0]), s(y), max(P(lx - 22, 0)[0], P(lx + 22, 0)[0]), s(y + (bh + 90) * u)), radius=s(16 * u), fill=col2 if lx in (-100, 160) else col)
            E_(lx + 6, bh + 88, 28, 16, col)
    # corpo
    E_(0, 0, 230, bh, col)
    E_(10, bh * 0.45, 180, bh * 0.5, belly)
    rnd = random.Random(seed)
    for i in range(14):
        rx = rnd.uniform(-190, 170); ry = rnd.uniform(-bh * 0.75, bh * 0.25)
        pp = P(rx, ry)
        rosette(d, pp[0] / S2, pp[1] / S2, 16 * u, ros)
    # cabeça
    hx, hy = 250, -60
    E_(hx - 40, hy + 30, 70, 60, col)  # pescoço
    E_(hx, hy, 82, 72, col)
    for ex in (-40, 30):
        E_(hx + ex, hy - 66, 24, 24, col); E_(hx + ex, hy - 64, 12, 12, col2)
    E_(hx + 60, hy + 22, 40, 30, belly)
    E_(hx + 88, hy + 8, 13, 10, (200, 100, 110))
    E_(hx + 30, hy - 14, 13, 13, (250, 230, 120)); E_(hx + 32, hy - 14, 4, 11, (20, 20, 20))
    for (sx, sy) in [(-30, -30), (-50, 10), (0, 20), (-20, -50)]:
        pp = P(hx + sx, hy + sy)
        d.ellipse((pp[0] - s(6 * u), pp[1] - s(6 * u), pp[0] + s(6 * u), pp[1] + s(6 * u)), fill=ros)
    for wy in (14, 26):
        d.line([P(hx + 80, hy + wy), P(hx + 140, hy + wy - 6 + (wy - 20))], fill=(255, 255, 255, 200), width=int(s(3)))

def pill(d, cx, cy, w, h, text, size, bg=YELLOW, fg=DARKT, k=1.0):
    k = min(1, k)
    d.rounded_rectangle((s(cx - w / 2 * k), s(cy - h / 2 * k), s(cx + w / 2 * k), s(cy + h / 2 * k)), radius=s(h / 2 * k), fill=bg)
    if k > 0.6: ctext(d, s(cx), s(cy - size * 0.62 * k), text, s(size * k), fg)

def antelope(d, x, y, sc, col=(170, 110, 70), hang=False):
    if hang:
        d.ellipse((s(x - 40 * sc), s(y), s(x + 40 * sc), s(y + 160 * sc)), fill=col)
        d.ellipse((s(x - 26 * sc), s(y + 150 * sc), s(x + 26 * sc), s(y + 200 * sc)), fill=col)
        for lx in (-28, 28):
            d.line([(s(x + lx * sc), s(y + 30 * sc)), (s(x + lx * 1.6 * sc), s(y - 10 * sc))], fill=col, width=int(s(10 * sc)))
        return
    d.ellipse((s(x - 70 * sc), s(y - 30 * sc), s(x + 70 * sc), s(y + 30 * sc)), fill=col)
    for lx in (-50, -30, 35, 55):
        d.line([(s(x + lx * sc), s(y + 10 * sc)), (s(x + lx * sc), s(y + 90 * sc))], fill=col, width=int(s(9 * sc)))
    d.line([(s(x + 60 * sc), s(y - 10 * sc)), (s(x + 90 * sc), s(y - 60 * sc))], fill=col, width=int(s(20 * sc)))
    d.ellipse((s(x + 75 * sc), s(y - 85 * sc), s(x + 120 * sc), s(y - 55 * sc)), fill=col)
    for hx in (85, 100):
        d.line([(s(x + hx * sc), s(y - 80 * sc)), (s(x + (hx - 10) * sc), s(y - 130 * sc))], fill=(70, 50, 40), width=int(s(6 * sc)))

def beetle(d, x, y, sc):
    for i in (-1, 0, 1):
        d.line([(s(x - 40 * sc), s(y + i * 18 * sc)), (s(x + 40 * sc), s(y + i * 22 * sc))], fill=(40, 40, 40), width=int(s(5 * sc)))
    d.ellipse((s(x - 26 * sc), s(y - 34 * sc), s(x + 26 * sc), s(y + 34 * sc)), fill=(60, 130, 90))
    d.line([(s(x), s(y - 30 * sc)), (s(x), s(y + 34 * sc))], fill=(30, 80, 50), width=int(s(4 * sc)))
    d.ellipse((s(x - 14 * sc), s(y - 50 * sc), s(x + 14 * sc), s(y - 28 * sc)), fill=(40, 40, 40))

def bird(d, x, y, sc):
    d.ellipse((s(x - 50 * sc), s(y - 30 * sc), s(x + 40 * sc), s(y + 30 * sc)), fill=(120, 170, 230))
    d.ellipse((s(x + 20 * sc), s(y - 55 * sc), s(x + 60 * sc), s(y - 15 * sc)), fill=(120, 170, 230))
    d.polygon([(s(x + 58 * sc), s(y - 38 * sc)), (s(x + 85 * sc), s(y - 32 * sc)), (s(x + 58 * sc), s(y - 26 * sc))], fill=(250, 180, 60))
    d.polygon([(s(x - 30 * sc), s(y - 10 * sc)), (s(x + 10 * sc), s(y - 5 * sc)), (s(x - 20 * sc), s(y + 25 * sc))], fill=(80, 130, 200))

def rabbit(d, x, y, sc):
    col = (200, 190, 180)
    d.ellipse((s(x - 45 * sc), s(y - 30 * sc), s(x + 45 * sc), s(y + 35 * sc)), fill=col)
    d.ellipse((s(x + 20 * sc), s(y - 55 * sc), s(x + 60 * sc), s(y - 15 * sc)), fill=col)
    for ex in (28, 46):
        d.ellipse((s(x + ex * sc - 8 * sc), s(y - 110 * sc), s(x + ex * sc + 8 * sc), s(y - 45 * sc)), fill=col)

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        d.chord((s(-200), s(820), s(1280), s(1300)), 180, 360, fill=GRASS + (200,))
        leopard(d, 420, 720, 520, gt, fat=1.55 if kind == "hook" else 1.0, flip=False)
        paste_crow(img, s(870), s(380) + bob, s(300), gt, angle=tilt, flip=True)
        if kind == "hook":
            k = ease_back((u - 0.2) / 0.3)
            if k > 0: pill(d, 330, 220, 400, 110, "VIRALIZOU!", 64, bg=RED, fg=WHITE, k=k)
        for i, (sx, sy, r) in enumerate([(150, 120, 24), (980, 120, 18), (620, 80, 16)]):
            kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
            star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))
    elif kind == "arvore":
        d.chord((s(-200), s(900), s(1280), s(1300)), 180, 360, fill=GRASS + (200,))
        d.polygon([(s(380), s(1000)), (s(460), s(1000)), (s(450), s(420)), (s(400), s(420))], fill=TRUNK)
        d.polygon([(s(420), s(470)), (s(900), s(420)), (s(900), s(450)), (s(430), s(510))], fill=TRUNK)
        for (cx, cy, r) in [(300, 330, 150), (520, 280, 170), (760, 330, 150), (900, 380, 110)]:
            d.ellipse((s(cx - r), s(cy - r * 0.6), s(cx + r), s(cy + r * 0.6)), fill=LEAF)
            d.ellipse((s(cx - r * 0.6), s(cy - r * 0.5), s(cx + r * 0.5), s(cy + r * 0.2)), fill=LEAF2)
        sway = math.sin(gt * 1.2) * 4
        antelope(d, 760 + sway, 450, 1.0, hang=True)
        leopard(d, 650, 400, 300, gt, pose="lie", fat=0.9)
        # predadores no chão (silhuetas)
        g = ease_out(min(1, max(0, (u - 0.25) / 0.4)))
        for i, hx in enumerate((150, 860)):
            hx2 = hx + (1 - g) * (-200 if i == 0 else 200)
            d.ellipse((s(hx2 - 80), s(880), s(hx2 + 80), s(950)), fill=(60, 50, 80, 220))
            d.ellipse((s(hx2 + (60 if i == 0 else -110)), s(840), s(hx2 + (110 if i == 0 else -60)), s(900)), fill=(60, 50, 80, 220))
            for lx in (-50, 50):
                d.line([(s(hx2 + lx), s(930)), (s(hx2 + lx), s(990))], fill=(60, 50, 80, 220), width=int(s(16)))
        k = ease_back((u - 0.45) / 0.3)
        if k > 0: pill(d, 540, 150, 560, 110, "PRESA + PESADA", 60, bg=RED, fg=WHITE, k=k)
        paste_crow(img, s(180), s(640) + bob, s(220), gt, angle=tilt * 0.5)
    elif kind == "pantera":
        sun(d, 880, 170, 80, gt)
        for i in range(4):
            a = 2.4 + i * 0.12
            d.polygon([(s(880), s(170)), (s(880 + 900 * math.cos(a - 0.03)), s(170 + 900 * math.sin(a - 0.03))),
                       (s(880 + 900 * math.cos(a + 0.03)), s(170 + 900 * math.sin(a + 0.03)))], fill=(255, 220, 120, 40))
        reveal = 0.35 + 0.35 * ease_out(min(1, max(0, (u - 0.2) / 0.5)))
        rcol = (int(BLK[0] + (90 - BLK[0]) * reveal), int(BLK[1] + (75 - BLK[1]) * reveal), int(BLK[2] + (60 - BLK[2]) * reveal))
        leopard(d, 470, 640, 560, gt, col=BLK, col2=BLK2, belly=(48, 44, 54), ros=rcol)
        k = ease_back((u - 0.4) / 0.3)
        if k > 0: pill(d, 360, 220, 560, 110, "MESMA ESPÉCIE", 62, k=k)
        paste_crow(img, s(900), s(900) + bob, s(220), gt, angle=tilt * 0.5, flip=True)
    elif kind == "mapa":
        d.rounded_rectangle((s(60), s(140), s(1020), s(900)), radius=s(40), fill=OCEAN + (200,))
        africa = [(400, 420), (470, 400), (540, 430), (600, 470), (640, 560), (590, 600), (580, 700), (540, 800),
                  (500, 840), (470, 780), (450, 690), (400, 620), (330, 590), (300, 510), (330, 450)]
        asia = [(600, 260), (720, 220), (860, 230), (960, 280), (980, 360), (930, 420), (880, 430), (860, 500),
                (800, 470), (760, 520), (720, 470), (660, 450), (610, 400), (580, 330)]
        europe = [(420, 280), (500, 250), (590, 270), (590, 330), (530, 380), (450, 370), (410, 330)]
        for poly, c in ((europe, (200, 190, 170)), (africa, LAND), (asia, LAND)):
            d.polygon([(s(px), s(py)) for px, py in poly], fill=c)
        dots = [(380, 520), (450, 480), (520, 520), (560, 600), (500, 680), (520, 760), (470, 620), (600, 520),
                (650, 420), (720, 430), (780, 450), (830, 400), (880, 330), (900, 380), (740, 330), (830, 480)]
        for i, (px, py) in enumerate(dots):
            if i / len(dots) < u * 1.6:
                r = 14 + 3 * math.sin(gt * 4 + i)
                d.ellipse((s(px - r), s(py - r), s(px + r), s(py + r)), fill=YELLOW, outline=ROS, width=int(s(4)))
        k1 = ease_back((u - 0.3) / 0.3); k2 = ease_back((u - 0.45) / 0.3)
        if k1 > 0: pill(d, 300, 980, 300, 100, "ÁFRICA", 58, k=k1)
        if k2 > 0: pill(d, 760, 980, 260, 100, "ÁSIA", 58, k=k2)
        paste_crow(img, s(170), s(250) + bob, s(200), gt, angle=tilt * 0.5)
    elif kind == "cardapio":
        d.rounded_rectangle((s(160), s(160), s(920), s(960)), radius=s(40), fill=(250, 244, 230))
        d.rounded_rectangle((s(160), s(160), s(920), s(290)), radius=s(40), fill=RED)
        d.rectangle((s(160), s(250), s(920), s(290)), fill=RED)
        ctext(d, s(540), s(185), "CARDÁPIO", s(66), WHITE)
        rows = [(beetle, 1.0, "insetos", 0), (bird, 0.9, "aves", 0), (rabbit, 0.8, "coelhos", 20), (antelope, 0.6, "antílopes", -10)]
        for i, (f, sc, lab, dy) in enumerate(rows):
            if i / 4 < u * 1.5:
                yy = 390 + i * 150
                f(d, 300, yy + dy, sc)
                ctext(d, s(600), s(yy - 34), lab, s(54), DARKT)
        k = ease_back((u - 0.4) / 0.3)
        if k > 0: pill(d, 540, 1000, 520, 110, "+90 espécies", 66, bg=YELLOW, k=k)
        paste_crow(img, s(940), s(560) + bob, s(200), gt, angle=tilt * 0.5, flip=True)
    elif kind == "salto":
        sea(d, 930, gt, col=(70, 150, 210, 220), amp=10)
        y = 940
        d.rounded_rectangle((s(80), s(y - 20), s(1000), s(y + 10)), radius=s(8), fill=YELLOW)
        for i in range(7):
            x = 80 + i * 150
            d.line([(s(x), s(y - 20)), (s(x), s(y + 10))], fill=DARKT, width=int(s(5)))
            ctext(d, s(x), s(y + 20), f"{i} m", s(34), WHITE)
        d.rounded_rectangle((s(40), s(470), s(66), s(920)), radius=s(8), fill=YELLOW)
        for i in range(1, 4):
            yy = 920 - i * 150
            d.line([(s(40), s(yy)), (s(66), s(yy))], fill=DARKT, width=int(s(5)))
            ctext(d, s(110), s(yy - 20), f"{i} m", s(34), WHITE)
        p = min(1.0, max(0.0, (u - 0.05) / 0.85))
        jx = 80 + 900 * p; jy = 860 - 450 * math.sin(math.pi * p)
        for q in range(1, 30):
            pq = p * q / 30
            d.ellipse((s(80 + 900 * pq - 4), s(860 - 450 * math.sin(math.pi * pq) - 4), s(80 + 900 * pq + 4), s(860 - 450 * math.sin(math.pi * pq) + 4)), fill=(255, 255, 255, 120))
        leopard(d, jx - 40, jy, 260, gt, pose="jump", fat=0.8)
        k1 = ease_back((u - 0.15) / 0.3); k2 = ease_back((u - 0.35) / 0.3)
        if k1 > 0: pill(d, 300, 200, 360, 110, "3 m ↑", 64, k=k1)
        if k2 > 0: pill(d, 740, 200, 360, 110, "6 m →", 64, bg=RED, fg=WHITE, k=k2)
    elif kind == "manchas":
        for j, (px, sd) in enumerate([(300, 11), (780, 29)]):
            d.rounded_rectangle((s(px - 200), s(260), s(px + 200), s(760)), radius=s(40), fill=FUR)
            rnd = random.Random(sd)
            for i in range(16):
                rx = px + rnd.uniform(-160, 160); ry = rnd.uniform(300, 720)
                rosette(d, rx, ry, rnd.uniform(22, 34))
            ctext(d, s(px), s(780), f"leopardo {'A' if j == 0 else 'B'}", s(48), WHITE)
        # lupa
        a = gt * 0.8
        lx, ly = 300 + 240 * (0.5 + 0.5 * math.sin(a)) * 2, 500 + 80 * math.cos(a)
        d.ellipse((s(lx - 110), s(ly - 110), s(lx + 110), s(ly + 110)), outline=WHITE, width=int(s(16)))
        d.ellipse((s(lx - 100), s(ly - 100), s(lx + 100), s(ly + 100)), fill=(255, 255, 255, 40))
        d.line([(s(lx + 78), s(ly + 78)), (s(lx + 170), s(ly + 170))], fill=WHITE, width=int(s(26)))
        k = ease_back((u - 0.35) / 0.3)
        if k > 0: pill(d, 540, 160, 420, 110, "ÚNICO!", 70, bg=RED, fg=WHITE, k=k)
        paste_crow(img, s(540), s(950) + bob, s(200), gt, angle=tilt * 0.5)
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
