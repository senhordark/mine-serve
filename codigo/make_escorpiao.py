"""Escorpião novo que vive em vulcões no Chile (10/12/2026) — baseado em make_tianwen.py."""
import math, sys, os, random
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, sun, lerp

RED = (240, 80, 70); DARKT = (40, 30, 70)
SC_Y = (232, 196, 96); SC_D = (120, 72, 40)
GLOW = (110, 255, 220); GLOWD = (40, 170, 150)
VOLC = (92, 70, 90); VOLCD = (66, 50, 70); LAVA = (255, 120, 60); SNOW = (240, 240, 255)
UV = (170, 90, 255)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="Escorpião novo vive em vulcões!",
         body="Todo mundo tá falando da espécie achada no Chile. Bora ver?"),
    dict(kind="altura", dur=5.0, label="FATO 01 / 06", title="Vive a quase 4.000 metros",
         body="Até agora, só foi achado em encostas de vulcões dos Andes, no Chile."),
    dict(kind="tamanho", dur=5.0, label="FATO 02 / 06", title="Menor que um dedo",
         body="Mede de 3 a 4 cm e tem o corpo amarelado com manchas marrons."),
    dict(kind="uv", dur=5.0, label="FATO 03 / 06", title="Achado com luz ultravioleta",
         body="De noite, abaixo de zero. Na luz UV, escorpiões brilham azul-esverdeado."),
    dict(kind="misterio", dur=5.0, label="FATO 04 / 06", title="Por que eles brilham?",
         body="Ninguém sabe ao certo. Uma ideia: o corpo capta a luz da lua e das estrelas."),
    dict(kind="parente", dur=5.0, label="FATO 05 / 06", title="Parente a mais de 400 km",
         body="O primo mais próximo vive na Bolívia. Isolado, virou uma espécie nova."),
    dict(kind="filhotes", dur=5.0, label="FATO 06 / 06", title="Filhotes nas costas da mãe",
         body="Escorpiões não botam ovos: os filhotes nascem vivos e sobem nas costas dela."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual curiosidade te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES

def s(v): return v * S2

def pill(d, cx, cy, w, h, text, size, bg=YELLOW, fg=DARKT, k=1.0):
    k = min(1, k)
    d.rounded_rectangle((s(cx - w / 2 * k), s(cy - h / 2 * k), s(cx + w / 2 * k), s(cy + h / 2 * k)), radius=s(h / 2 * k), fill=bg)
    if k > 0.6: ctext(d, s(cx), s(cy - size * 0.62 * k), text, s(size * k), fg)

def E_(d, cx, cy, rx, ry, col):
    d.ellipse((s(cx - rx), s(cy - ry), s(cx + rx), s(cy + ry)), fill=col)

def scorpion(d, cx, cy, sc=1.0, gt=0.0, glow=False, flip=False, spots=True):
    """Escorpião estilizado de lado, virado para a direita (flip = esquerda). cy = linha do chão."""
    f = -1 if flip else 1
    X = lambda x: cx + f * x * sc
    Y = lambda y: cy + y * sc
    col = GLOW if glow else SC_Y; dk = GLOWD if glow else SC_D
    if glow:
        for i in range(5, 0, -1):
            E_(d, X(-20), Y(-90), 260 * sc * (0.6 + i * 0.12), 150 * sc * (0.6 + i * 0.12), (110, 255, 220, 9))
    w = int(s(9 * sc))
    # pernas (4 de cada lado, vistas de lado)
    for i in range(4):
        x0 = 40 - i * 32; ph = math.sin(gt * 6 + i * 1.3) * 6
        kx, ky = x0 + 10 - i * 6 + ph, -4
        d.line([(s(X(x0)), s(Y(-40))), (s(X(kx + 8)), s(Y(-58))), (s(X(kx + 22)), s(Y(0)))], fill=dk, width=w, joint="curve")
    # pinças
    for (ay, dy) in ((-62, -1), (-38, 1)):
        d.line([(s(X(70)), s(Y(ay + 10))), (s(X(120)), s(Y(ay - 25 * (dy < 0) + 0 * dy))), (s(X(160)), s(Y(ay - 15)))], fill=col, width=int(s(14 * sc)), joint="curve")
        E_(d, X(180), Y(ay - 18), 32 * sc, 22 * sc, col)
        op = 0.5 + 0.5 * math.sin(gt * 4)
        d.polygon([(s(X(195)), s(Y(ay - 34))), (s(X(245)), s(Y(ay - 30 - 8 * op))), (s(X(200)), s(Y(ay - 20)))], fill=col)
        d.polygon([(s(X(195)), s(Y(ay - 4))), (s(X(238)), s(Y(ay - 12 + 6 * op))), (s(X(200)), s(Y(ay - 18)))], fill=col)
    # corpo: abdômen + cabeça
    for i in range(6):
        E_(d, X(-60 + i * 22), Y(-48), 26 * sc, 24 * sc - abs(i - 3) * 1.5 * sc, col)
    E_(d, X(70), Y(-50), 40 * sc, 26 * sc, col)
    if spots:
        for i in range(5):
            E_(d, X(-58 + i * 22), Y(-62), 7 * sc, 5 * sc, dk)
        E_(d, X(82), Y(-62), 5 * sc, 5 * sc, (20, 20, 30))
    # cauda curvada por cima das costas
    sway = math.sin(gt * 2.2) * 0.12
    R = 78; ccx, ccy = -95, -112
    pts = []
    for j in range(16):
        a = math.pi / 2 + j * (math.pi * 1.3 / 15) + sway * j / 15
        pts.append((ccx + math.cos(a) * R, ccy + math.sin(a) * R))
    for j, (px, py) in enumerate(pts):
        r = 21 - j * 0.75
        E_(d, X(px), Y(py), r * sc, r * sc, col)
        if spots and j % 4 == 0: E_(d, X(px), Y(py), r * 0.35 * sc, r * 0.35 * sc, dk)
    tx, ty = pts[-1]
    a = math.pi / 2 + math.pi * 1.25 + sway
    E_(d, X(tx + 8), Y(ty + 4), 15 * sc, 13 * sc, col)
    d.polygon([(s(X(tx + 14)), s(Y(ty + 4))), (s(X(tx + 34)), s(Y(ty + 34))), (s(X(tx + 2)), s(Y(ty + 14)))], fill=dk)

def volcano(d, cx, base, w, h, gt, smoke=True, snow=True):
    d.polygon([(s(cx - w / 2), s(base)), (s(cx - w * 0.09), s(base - h)), (s(cx + w * 0.09), s(base - h)), (s(cx + w / 2), s(base))], fill=VOLC)
    d.polygon([(s(cx), s(base)), (s(cx + w * 0.09), s(base - h)), (s(cx + w / 2), s(base))], fill=VOLCD)
    if snow:
        d.polygon([(s(cx - w * 0.17), s(base - h * 0.82)), (s(cx - w * 0.09), s(base - h)), (s(cx + w * 0.09), s(base - h)),
                   (s(cx + w * 0.17), s(base - h * 0.82)), (s(cx + w * 0.06), s(base - h * 0.88)), (s(cx - w * 0.04), s(base - h * 0.8))], fill=SNOW)
    if smoke:
        for k in range(5):
            ph = (gt * 0.35 + k / 5) % 1
            r = 20 + ph * 60
            E_(d, cx + math.sin(ph * 5 + k) * 30, base - h - 20 - ph * 260, r, r * 0.8, (200, 190, 220, int(150 * (1 - ph))))

def ground(d, y, col=(150, 110, 80)):
    d.rectangle((0, s(y), s(1080), s(1060)), fill=col)

def twinkle(d, gt, pts=((150, 140, 22), (980, 120, 18), (110, 420, 16), (980, 600, 16), (560, 80, 14))):
    for i, (sx, sy, r) in enumerate(pts):
        kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
        star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        twinkle(d, gt)
        volcano(d, 760, 760, 620, 420, gt)
        ground(d, 760, (120, 90, 80))
        scorpion(d, 640, 900, 1.2, gt)
        if kind == "hook":
            k = ease_back((u - 0.2) / 0.3)
            if k > 0: pill(d, 640, 990, 460, 100, "NOVA ESPÉCIE", 56, bg=RED, fg=WHITE, k=k)
        paste_crow(img, s(210), s(560) + bob, s(380), gt, angle=tilt)
    elif kind == "altura":
        twinkle(d, gt)
        volcano(d, 460, 900, 760, 640, gt)
        ground(d, 900, (110, 85, 80))
        g = ease_out(min(1, u / 0.5))
        x = 880; d.line([(s(x), s(900)), (s(x), s(900 - 640 * g))], fill=YELLOW, width=int(s(8)))
        d.polygon([(s(x - 22), s(900 - 640 * g + 10)), (s(x), s(900 - 640 * g - 25)), (s(x + 22), s(900 - 640 * g + 10))], fill=YELLOW)
        if g > 0.9: ctext(d, s(880), s(180), "≈ 4.000 m", s(52), WHITE)
        scorpion(d, 360, 640, 0.45, gt)
        k = ease_back((u - 0.45) / 0.3)
        if k > 0: pill(d, 540, 990, 560, 100, "SÓ NOS VULCÕES", 54, k=k)
        paste_crow(img, s(930), s(720) + bob, s(200), gt, angle=tilt * 0.5, flip=True)
    elif kind == "tamanho":
        ground(d, 700, (130, 100, 85))
        scorpion(d, 470, 700, 1.45, gt)
        g = ease_out(min(1, u / 0.5))
        y = 800; x0, x1 = 170, 170 + 640 * g
        d.rounded_rectangle((s(150), s(y - 10), s(830), s(y + 80)), radius=s(10), fill=(250, 225, 150))
        for t in range(0, 5):
            xx = 170 + t * 160
            d.line([(s(xx), s(y - 10)), (s(xx), s(y + 40))], fill=DARKT, width=int(s(5)))
            ctext(d, s(xx), s(y + 38), str(t), s(32), DARKT)
        d.line([(s(x0), s(y + 2)), (s(x1), s(y + 2))], fill=RED, width=int(s(8)))
        k = ease_back((u - 0.45) / 0.3)
        if k > 0: pill(d, 540, 980, 420, 100, "3 a 4 cm", 60, k=k)
        paste_crow(img, s(960), s(560) + bob, s(200), gt, angle=tilt * 0.5, flip=True)
    elif kind == "uv":
        twinkle(d, gt)
        ground(d, 820, (60, 50, 70))
        # lanterna e feixe UV
        lx, ly = 930, 330
        on = ease_out(min(1, u / 0.35))
        d.polygon([(s(lx - 20), s(ly)), (s(250), s(780)), (s(720), s(900))], fill=UV + (int(70 * on),))
        d.rounded_rectangle((s(lx - 40), s(ly - 40), s(lx + 90), s(ly + 40)), radius=s(12), fill=(70, 70, 90))
        E_(d, lx - 40, ly, 18, 40, UV)
        scorpion(d, 470, 850, 0.9, gt, glow=on > 0.6, spots=on <= 0.6)
        for k2 in range(10):  # flocos de frio
            ph = (gt * 0.2 + k2 / 10) % 1
            x = (k2 * 113) % 1080; y = ph * 1000
            star(d, s(x), s(y), s(10), (230, 240, 255, 180))
        k = ease_back((u - 0.4) / 0.3)
        if k > 0: pill(d, 540, 990, 520, 100, "BRILHA NO UV", 58, bg=GLOW, fg=DARKT, k=k)
    elif kind == "misterio":
        twinkle(d, gt)
        L.paste_moon(img, s(220), s(220), s(110), glow=True)
        for k2 in range(6):
            ph = (gt * 0.8 + k2 / 6) % 1
            sx, sy = 260 + 260 * ph, 260 + 360 * ph
            E_(d, sx, sy, 8, 8, (255, 250, 220, int(230 * (1 - ph * 0.6))))
        scorpion(d, 560, 800, 1.0, gt, glow=True, spots=False)
        q = 1 + 0.08 * math.sin(gt * 4)
        ctext(d, s(880), s(250), "?", s(220 * q), YELLOW)
        k = ease_back((u - 0.45) / 0.3)
        if k > 0: pill(d, 540, 990, 460, 100, "MISTÉRIO", 60, k=k)
        paste_crow(img, s(930), s(640) + bob, s(190), gt, angle=tilt * 0.5, flip=True)
    elif kind == "parente":
        twinkle(d, gt)
        g = ease_out(min(1, u / 0.6))
        ax, ay, bx, by = 230, 640, 830, 400
        n = 14
        for j in range(int(n * g)):
            t0, t1 = j / n, (j + 0.5) / n
            d.line([(s(ax + (bx - ax) * t0), s(ay + (by - ay) * t0 - 120 * math.sin(math.pi * t0))),
                    (s(ax + (bx - ax) * t1), s(ay + (by - ay) * t1 - 120 * math.sin(math.pi * t1)))], fill=YELLOW, width=int(s(8)))
        scorpion(d, ax, ay + 120, 0.6, gt)
        scorpion(d, bx, by + 120, 0.6, gt, flip=True)
        ctext(d, s(ax), s(ay + 140), "CHILE", s(46), WHITE)
        ctext(d, s(bx), s(by + 140), "BOLÍVIA", s(46), WHITE)
        k = ease_back((u - 0.45) / 0.3)
        if k > 0: pill(d, 540, 900, 420, 100, "+ 400 km", 62, k=k)
        paste_crow(img, s(160), s(240) + bob, s(180), gt, angle=tilt * 0.5)
    elif kind == "filhotes":
        ground(d, 860, (130, 100, 85))
        scorpion(d, 480, 860, 1.5, gt, spots=False)
        g = ease_out(min(1, u / 0.6))
        nb = int(9 * g)
        for j in range(nb):
            bx = 480 + (-90 + j * 22) * 1.5; by = 860 - 48 * 1.5 - 28 - (j % 2) * 16 + math.sin(gt * 3 + j) * 3
            E_(d, bx, by, 15, 10, (250, 248, 240))
            E_(d, bx + 10, by - 2, 6, 6, (250, 248, 240))
        k = ease_back((u - 0.45) / 0.3)
        if k > 0: pill(d, 540, 990, 580, 100, "NASCEM VIVOS", 58, k=k)
        paste_crow(img, s(940), s(560) + bob, s(200), gt, angle=tilt * 0.5, flip=True)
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
