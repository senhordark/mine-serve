"""Wisdom, a albatroz-de-laysan de pelo menos 75 anos, volta ao Atol de Midway (USFWS, 11/12/2026)
— baseado em make_morcego.py (mesmo corvo, fundo roxo, 6 fatos)."""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp
from make_rubin import pill, starfield, s, DARKT

ALB_W = (250, 250, 248); ALB_SH = (215, 215, 225)
WING = (70, 62, 66); WING_D = (45, 40, 45)
BILL = (240, 175, 165); BILL_T = (90, 80, 90)
SEA = (40, 90, 170); SEA2 = (30, 70, 140); FOAM = (190, 220, 255)
SAND = (235, 215, 160); SAND_D = (210, 185, 130)
GREEN = (60, 150, 80); SKY_BLUE = (150, 210, 255)
EGG = (245, 238, 225)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="A ave mais velha do mundo voltou!",
         body="6 curiosidades sobre a albatroz Wisdom, de 75+ anos"),
    dict(kind="anel", dur=5.0, label="FATO 01 / 06", title="Anilhada em 1956",
         body="E já era adulta: tinha pelo menos 5 anos."),
    dict(kind="ovos", dur=5.0, label="FATO 02 / 06", title="50 a 60 ovos na vida",
         body="E até 30 filhotes dela aprenderam a voar."),
    dict(kind="par", dur=5.0, label="FATO 03 / 06", title="Um novo parceiro",
         body="Albatrozes ficam com o mesmo par por anos. O dela sumiu, e ela achou outro."),
    dict(kind="ninho", dur=5.0, label="FATO 04 / 06", title="Só 1 ovo por ano",
         body="Pai e mãe se revezam para chocar por mais de 2 meses."),
    dict(kind="ilha", dur=5.0, label="FATO 05 / 06", title="Quase 70% numa só ilha",
         body="O Atol de Midway, no meio do Pacífico, é a casa da espécie."),
    dict(kind="voo", dur=5.0, label="FATO 06 / 06", title="Asas de 2 metros",
         body="Ela plana com o vento sobre o mar, quase sem bater as asas."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual curiosidade te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES


def albatross_fly(d, cx, cy, sc, gt, phase=0.0):
    """Albatroz em voo planado: asas longas e estreitas, escuras em cima, corpo branco."""
    f = math.sin(gt * 1.5 + phase) * 0.25
    for sgn in (-1, 1):
        tip = (cx + sgn * 300 * sc, cy - 30 * sc - 60 * sc * f)
        mid = (cx + sgn * 150 * sc, cy - 22 * sc - 25 * sc * f)
        poly = [(cx + sgn * 25 * sc, cy - 18 * sc), mid, tip,
                (cx + sgn * 290 * sc, cy - 12 * sc - 60 * sc * f), (cx + sgn * 150 * sc, cy + 6 * sc - 25 * sc * f),
                (cx + sgn * 25 * sc, cy + 16 * sc)]
        d.polygon([(s(x), s(y)) for x, y in poly], fill=WING)
        d.polygon([(s(x), s(y)) for x, y in [poly[0], poly[1], poly[4], poly[5]]], fill=lerp(WING, ALB_W, 0.15))
    # corpo
    d.ellipse((s(cx - 85 * sc), s(cy - 22 * sc), s(cx + 70 * sc), s(cy + 26 * sc)), fill=ALB_W)
    d.polygon([(s(cx - 80 * sc), s(cy - 8 * sc)), (s(cx - 120 * sc), s(cy)), (s(cx - 80 * sc), s(cy + 12 * sc))], fill=WING_D)
    # cabeça (voltada para a direita)
    hx, hy = cx + 82 * sc, cy - 6 * sc
    d.ellipse((s(hx - 26 * sc), s(hy - 24 * sc), s(hx + 26 * sc), s(hy + 22 * sc)), fill=ALB_W)
    d.polygon([(s(hx + 18 * sc), s(hy - 6 * sc)), (s(hx + 70 * sc), s(hy + 2 * sc)), (s(hx + 18 * sc), s(hy + 10 * sc))], fill=BILL)
    d.polygon([(s(hx + 58 * sc), s(hy)), (s(hx + 70 * sc), s(hy + 2 * sc)), (s(hx + 58 * sc), s(hy + 6 * sc))], fill=BILL_T)
    d.ellipse((s(hx + 2 * sc), s(hy - 10 * sc), s(hx + 14 * sc), s(hy + 1 * sc)), fill=(30, 25, 30))


def albatross_sit(d, cx, cy, sc, gt, flip=False, band=False, nod=0.0):
    """Albatroz pousada/deitada (vista de lado), cabeça branca, dorso e asas escuros."""
    g = -1 if flip else 1
    # corpo
    d.ellipse((s(cx - 120 * sc), s(cy - 60 * sc), s(cx + 120 * sc), s(cy + 60 * sc)), fill=ALB_W)
    d.chord((s(cx - 125 * sc), s(cy - 70 * sc), s(cx + 115 * sc), s(cy + 40 * sc)), 180, 360, fill=WING)
    d.ellipse((s(cx - 125 * sc), s(cy - 40 * sc), s(cx + 115 * sc), s(cy + 10 * sc)), fill=WING)
    d.ellipse((s(cx - 115 * sc), s(cy - 10 * sc), s(cx + 115 * sc), s(cy + 60 * sc)), fill=ALB_W)
    # cauda
    tx = cx - g * 120 * sc
    d.polygon([(s(tx), s(cy - 30 * sc)), (s(tx - g * 50 * sc), s(cy - 10 * sc)), (s(tx), s(cy + 10 * sc))], fill=WING_D)
    # pescoço e cabeça
    hx = cx + g * 115 * sc; hy = cy - 75 * sc + nod * 20 * sc
    d.ellipse((s(cx + g * 60 * sc - 45 * sc), s(cy - 70 * sc), s(cx + g * 60 * sc + 45 * sc), s(cy + 10 * sc)), fill=ALB_W)
    d.ellipse((s(hx - 48 * sc), s(hy - 44 * sc), s(hx + 48 * sc), s(hy + 44 * sc)), fill=ALB_W)
    # bico
    bx = hx + g * 40 * sc
    d.polygon([(s(bx), s(hy - 12 * sc)), (s(bx + g * 85 * sc), s(hy + 4 * sc)), (s(bx), s(hy + 16 * sc))], fill=BILL)
    d.polygon([(s(bx + g * 68 * sc), s(hy)), (s(bx + g * 85 * sc), s(hy + 4 * sc)), (s(bx + g * 70 * sc), s(hy + 12 * sc))], fill=BILL_T)
    # mancha escura do olho e olho
    ex = hx + g * 12 * sc
    d.ellipse((s(ex - 20 * sc), s(hy - 16 * sc), s(ex + 14 * sc), s(hy + 4 * sc)), fill=(150, 140, 150))
    d.ellipse((s(ex - 8 * sc), s(hy - 12 * sc), s(ex + 8 * sc), s(hy + 2 * sc)), fill=(25, 20, 25))
    d.ellipse((s(ex - 2 * sc), s(hy - 10 * sc), s(ex + 3 * sc), s(hy - 5 * sc)), fill=(255, 255, 255))
    # pés rosados
    for k in (-30, 20):
        d.ellipse((s(cx + k * sc - 28 * sc), s(cy + 48 * sc), s(cx + k * sc + 28 * sc), s(cy + 70 * sc)), fill=(225, 170, 175))
    if band:
        d.rounded_rectangle((s(cx - 48 * sc), s(cy + 36 * sc), s(cx - 12 * sc), s(cy + 60 * sc)), radius=s(4), fill=(255, 90, 80))


def sea(d, top, gt, color=SEA, color2=SEA2):
    d.rectangle((0, s(top), s(W), s(LH)), fill=color)
    for r in range(6):
        y = top + 40 + r * 70
        for k in range(8):
            x = (k * 160 + gt * 40 * (1 + r % 2) + r * 50) % (W + 160) - 80
            d.arc((s(x - 50), s(y - 12), s(x + 50), s(y + 12)), 200, 340, fill=FOAM + (150,), width=int(s(4)))


def egg(d, cx, cy, r, col=EGG):
    d.ellipse((s(cx - r * 0.78), s(cy - r), s(cx + r * 0.78), s(cy + r * 0.9)), fill=col, outline=(200, 190, 170), width=int(s(3)))


def chick(d, cx, cy, sc, gt, i=0):
    """Filhote: bolinha cinza fofa com bico escuro."""
    b = math.sin(gt * 4 + i) * 4
    d.ellipse((s(cx - 40 * sc), s(cy - 30 * sc + b), s(cx + 40 * sc), s(cy + 40 * sc + b)), fill=(140, 130, 145))
    d.ellipse((s(cx - 26 * sc), s(cy - 62 * sc + b), s(cx + 26 * sc), s(cy - 12 * sc + b)), fill=(155, 145, 160))
    d.polygon([(s(cx + 20 * sc), s(cy - 42 * sc + b)), (s(cx + 46 * sc), s(cy - 36 * sc + b)), (s(cx + 20 * sc), s(cy - 30 * sc + b))], fill=(60, 55, 65))
    d.ellipse((s(cx + 4 * sc), s(cy - 46 * sc + b), s(cx + 12 * sc), s(cy - 38 * sc + b)), fill=(20, 15, 20))


def heart(d, cx, cy, r, col=(255, 110, 140, 230)):
    d.ellipse((s(cx - r), s(cy - r * 0.8), s(cx), s(cy + r * 0.2)), fill=col)
    d.ellipse((s(cx), s(cy - r * 0.8), s(cx + r), s(cy + r * 0.2)), fill=col)
    d.polygon([(s(cx - r * 0.97), s(cy - r * 0.15)), (s(cx + r * 0.97), s(cy - r * 0.15)), (s(cx), s(cy + r))], fill=col)


def island(d, cx, cy, rx, ry, gt):
    d.ellipse((s(cx - rx - 25), s(cy - ry - 18), s(cx + rx + 25), s(cy + ry + 18)), fill=(120, 200, 220))
    d.ellipse((s(cx - rx), s(cy - ry), s(cx + rx), s(cy + ry)), fill=SAND)
    d.ellipse((s(cx - rx * 0.6), s(cy - ry * 0.6), s(cx + rx * 0.5), s(cy + ry * 0.5)), fill=GREEN)


def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        starfield(d, gt, 24, 700)
        sea(d, 780, gt)
        albatross_fly(d, 640 + 40 * math.sin(gt * 0.6), 330 + 20 * math.sin(gt * 1.2), 1.25, gt)
        paste_crow(img, s(250), s(720) + bob, s(420), gt, angle=tilt)
        if kind == "hook":
            k = ease_back((u - 0.2) / 0.3)
            if k > 0: pill(d, 760, 620, 300, 110, "75+", 84, k=k)
        for i, (sx, sy, r) in enumerate([(150, 120, 24), (520, 80, 16), (980, 600, 18)]):
            kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
            star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))
    elif kind == "anel":
        sea(d, 800, gt)
        d.rectangle((0, s(680), s(W), s(800)), fill=SAND)
        albatross_sit(d, 470, 560, 1.5, gt, band=True, nod=0.3 * math.sin(gt * 1.5))
        k = ease_back((u - 0.25) / 0.3)
        if k > 0:
            pill(d, 470, 160, 340, 120, "1956", 88, k=k)
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0:
            d.line([(s(320), s(690)), (s(250), s(860))], fill=(255, 255, 255, 200), width=int(s(5)))
            ctext(d, s(250), s(910), "anel", s(50), YELLOW)
        paste_crow(img, s(900), s(860) + bob, s(240), gt, angle=tilt * 0.5, flip=True)
    elif kind == "ovos":
        starfield(d, gt, 16, 400, seed=3)
        g = min(1, max(0, (u - 0.05) / 0.55))
        shown = int(60 * ease_out(g))
        for i in range(60):
            if i >= shown: break
            c, r = i % 10, i // 10
            egg(d, 120 + c * 88, 120 + r * 92, 34)
        k = ease_back((u - 0.5) / 0.3)
        if k > 0:
            for i in range(5):
                chick(d, 180 + i * 150, 860, 0.9, gt, i)
            pill(d, 520, 720, 420, 100, "até 30 filhotes", 56, k=k)
        paste_crow(img, s(960), s(860) + bob, s(200), gt, angle=tilt * 0.5, flip=True)
    elif kind == "par":
        sea(d, 820, gt)
        d.rectangle((0, s(700), s(W), s(820)), fill=SAND)
        nod = math.sin(gt * 3)
        albatross_sit(d, 300, 580, 1.1, gt, nod=0.4 * nod)
        albatross_sit(d, 760, 580, 1.1, gt, flip=True, nod=-0.4 * nod)
        k = ease_back((u - 0.2) / 0.3)
        if k > 0:
            heart(d, 530, 280 + 10 * math.sin(gt * 3), 70 * min(1, k))
        paste_crow(img, s(940), s(200) + bob, s(200), gt, angle=tilt * 0.5, flip=True)
    elif kind == "ninho":
        d.rectangle((0, s(650), s(W), s(LH)), fill=SAND)
        d.ellipse((s(220), s(560), s(860), s(760)), fill=SAND_D)
        egg(d, 540, 600, 70)
        # pai e mãe alternando
        ph = (gt * 0.5) % 2
        a = albatross_sit
        if ph < 1:
            a(d, 260, 470, 0.95, gt, nod=0.2 * math.sin(gt * 2))
            a(d, 850, 470, 0.75, gt, flip=True)
        else:
            a(d, 240, 470, 0.75, gt)
            a(d, 830, 470, 0.95, gt, flip=True, nod=0.2 * math.sin(gt * 2))
        k = ease_back((u - 0.3) / 0.3)
        if k > 0: pill(d, 540, 160, 420, 110, "1 ovo / ano", 70, k=k)
        k2 = ease_back((u - 0.55) / 0.3)
        if k2 > 0: pill(d, 540, 860, 640, 100, "+ de 2 meses chocando", 52, k=k2)
        paste_crow(img, s(950), s(940) + bob, s(180), gt, angle=tilt * 0.5, flip=True)
    elif kind == "ilha":
        sea(d, 300, gt)
        island(d, 540, 600, 280, 150, gt)
        # muitas albatrozes como pontinhos na ilha
        import random
        rnd = random.Random(4)
        g = ease_out(min(1, u / 0.6))
        for i in range(int(70 * g)):
            ang = rnd.random() * 2 * math.pi; rr = rnd.random() ** 0.5
            x = 540 + math.cos(ang) * 250 * rr; y = 600 + math.sin(ang) * 130 * rr
            d.ellipse((s(x - 9), s(y - 6), s(x + 9), s(y + 6)), fill=ALB_W)
            d.ellipse((s(x - 9), s(y - 6), s(x + 9), s(y)), fill=WING)
        k = ease_back((u - 0.35) / 0.3)
        if k > 0: pill(d, 540, 380, 300, 120, "~70%", 88, k=k)
        albatross_fly(d, 230 + 60 * math.sin(gt * 0.7), 820, 0.45, gt)
        paste_crow(img, s(930), s(880) + bob, s(200), gt, angle=tilt * 0.5, flip=True)
    elif kind == "voo":
        sea(d, 760, gt)
        g = ease_out(min(1, u / 0.4))
        cx, cy = 540, 400 + 20 * math.sin(gt * 1.2)
        albatross_fly(d, cx, cy, 1.55 * g + 0.05, gt)
        k = ease_back((u - 0.35) / 0.3)
        if k > 0:
            y = 610
            d.line([(s(80), s(y)), (s(1000), s(y))], fill=YELLOW + (230,), width=int(s(6)))
            for x in (80, 1000):
                d.line([(s(x), s(y - 25)), (s(x), s(y + 25))], fill=YELLOW + (230,), width=int(s(6)))
            pill(d, 540, y, 280, 100, "~2 m", 70, k=k)
        # linhas de vento
        for i in range(5):
            x = (gt * 300 + i * 260) % (W + 300) - 150
            y = 200 + i * 110
            d.line([(s(x), s(y)), (s(x + 120), s(y))], fill=(255, 255, 255, 110), width=int(s(4)))
        paste_crow(img, s(920), s(900) + bob, s(200), gt, angle=tilt * 0.5, flip=True)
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
