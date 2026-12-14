"""Nova espécie de morcego descoberta no Brasil: Molossops olrogi, morcego "cara de cachorro" da Mata Atlântica
(Zoosystematics and Evolution, 03/12/2026) — baseado em make_roman.py (mesmo corvo, fundo roxo, 6 fatos)."""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp
from make_rubin import pill, starfield, s, DARKT

CINNAMON = (196, 130, 78); CIN_D = (150, 92, 52)
REDDARK = (110, 48, 40); RED_D = (75, 30, 28)
GRAY = (120, 112, 140); GRAY_D = (85, 78, 105)
GREEN = (40, 110, 70); GREEN2 = (30, 85, 55); TRUNK = (70, 45, 40)
SKY_BLUE = (150, 210, 255)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="Morcego novo descoberto no Brasil!",
         body="6 curiosidades sobre o morcego \"cara de cachorro\""),
    dict(kind="mata", dur=5.0, label="FATO 01 / 06", title="Ele mora na Mata Atlântica",
         body="No Sul e Sudeste do Brasil. É um morcego \"cara de cachorro\"."),
    dict(kind="pelo", dur=5.0, label="FATO 02 / 06", title="Escondido por décadas",
         body="Era confundido com um primo da Amazônia. Mas seu pelo é mais claro, cor de canela."),
    dict(kind="museu", dur=5.0, label="FATO 03 / 06", title="54 morcegos estudados",
         body="Guardados em museus do Brasil, EUA, Canadá e Argentina."),
    dict(kind="voo", dur=5.0, label="FATO 04 / 06", title="Os únicos mamíferos que voam",
         body="São mais de 1.300 espécies: cerca de 1 em cada 5 mamíferos."),
    dict(kind="eco", dur=5.0, label="FATO 05 / 06", title="Eles \"enxergam\" com o som",
         body="Soltam gritos agudos e o eco mostra onde estão os insetos."),
    dict(kind="vampiro", dur=5.0, label="FATO 06 / 06", title="Só 3 espécies tomam sangue",
         body="E não chupam: elas lambem o sangue, como um gatinho."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual curiosidade te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES


def bat(d, cx, cy, sc, gt, fur=CINNAMON, fur_d=CIN_D, flap=True, phase=0.0, hang=False):
    """Morcego original: asas de membrana com bordas recortadas, focinho de 'cachorro', orelhas grandes."""
    f = math.sin(gt * 9 + phase) if flap else 0.3
    wing = (60, 45, 70) if fur != GRAY else (70, 65, 90)
    rib = (110, 90, 120)
    for sgn in (-1, 1):
        tip_y = cy - 90 * sc * f
        pts = [(cx + sgn * 30 * sc, cy - 30 * sc),
               (cx + sgn * 120 * sc, cy - 70 * sc - 40 * sc * f),
               (cx + sgn * 230 * sc, tip_y - 20 * sc),
               (cx + sgn * 250 * sc, tip_y + 40 * sc)]
        # borda recortada (3 arcos)
        bottom = []
        for k in range(4):
            t = k / 3
            bx = cx + sgn * (250 - 220 * t) * sc
            by = (tip_y + 40 * sc) * (1 - t) + (cy + 40 * sc) * t
            bottom.append((bx, by))
            if k < 3:
                t2 = (k + 0.5) / 3
                mx = cx + sgn * (250 - 220 * t2) * sc
                my = (tip_y + 40 * sc) * (1 - t2) + (cy + 40 * sc) * t2 - 28 * sc
                bottom.append((mx, my))
        poly = pts + bottom
        d.polygon([(s(x), s(y)) for x, y in poly], fill=wing)
        for k in range(3):
            t = (k + 1) / 3.2
            bx = cx + sgn * (250 - 220 * t) * sc
            by = (tip_y + 40 * sc) * (1 - t) + (cy + 40 * sc) * t
            d.line([(s(cx + sgn * 120 * sc), s(cy - 70 * sc - 40 * sc * f)), (s(bx), s(by))], fill=rib, width=int(s(3 * sc) + 1))
    # corpo
    d.ellipse((s(cx - 55 * sc), s(cy - 60 * sc), s(cx + 55 * sc), s(cy + 75 * sc)), fill=fur)
    d.ellipse((s(cx - 30 * sc), s(cy - 10 * sc), s(cx + 30 * sc), s(cy + 60 * sc)), fill=lerp(fur, (255, 230, 200), 0.25))
    # orelhas
    hy = cy - 85 * sc
    for sgn in (-1, 1):
        d.polygon([(s(cx + sgn * 15 * sc), s(hy - 20 * sc)), (s(cx + sgn * 62 * sc), s(hy - 75 * sc)), (s(cx + sgn * 50 * sc), s(hy + 5 * sc))], fill=fur_d)
        d.polygon([(s(cx + sgn * 25 * sc), s(hy - 18 * sc)), (s(cx + sgn * 55 * sc), s(hy - 58 * sc)), (s(cx + sgn * 45 * sc), s(hy - 2 * sc))], fill=(230, 160, 150))
    # cabeça
    d.ellipse((s(cx - 50 * sc), s(hy - 40 * sc), s(cx + 50 * sc), s(hy + 45 * sc)), fill=fur)
    # focinho de cachorro
    d.ellipse((s(cx - 26 * sc), s(hy + 5 * sc), s(cx + 26 * sc), s(hy + 42 * sc)), fill=lerp(fur, (255, 230, 200), 0.3))
    d.ellipse((s(cx - 10 * sc), s(hy + 8 * sc), s(cx + 10 * sc), s(hy + 20 * sc)), fill=(40, 25, 30))
    # olhos
    for sgn in (-1, 1):
        d.ellipse((s(cx + sgn * 22 * sc - 9 * sc), s(hy - 14 * sc), s(cx + sgn * 22 * sc + 9 * sc), s(hy + 4 * sc)), fill=(25, 15, 25))
        d.ellipse((s(cx + sgn * 22 * sc - 3 * sc), s(hy - 11 * sc), s(cx + sgn * 22 * sc + 2 * sc), s(hy - 6 * sc)), fill=(255, 255, 255))


def hanging_bat(d, cx, top, sc, fur=CINNAMON, fur_d=CIN_D):
    """Morcego pendurado de cabeça para baixo, asas fechadas."""
    d.line([(s(cx - 12 * sc), s(top)), (s(cx - 12 * sc), s(top + 25 * sc))], fill=(40, 30, 40), width=int(s(5)))
    d.line([(s(cx + 12 * sc), s(top)), (s(cx + 12 * sc), s(top + 25 * sc))], fill=(40, 30, 40), width=int(s(5)))
    d.ellipse((s(cx - 48 * sc), s(top + 20 * sc), s(cx + 48 * sc), s(top + 170 * sc)), fill=(60, 45, 70))
    d.ellipse((s(cx - 30 * sc), s(top + 40 * sc), s(cx + 30 * sc), s(top + 150 * sc)), fill=fur)
    hy = top + 185 * sc
    for sgn in (-1, 1):
        d.polygon([(s(cx + sgn * 15 * sc), s(hy + 20 * sc)), (s(cx + sgn * 55 * sc), s(hy + 70 * sc)), (s(cx + sgn * 45 * sc), s(hy - 5 * sc))], fill=fur_d)
    d.ellipse((s(cx - 40 * sc), s(hy - 35 * sc), s(cx + 40 * sc), s(hy + 35 * sc)), fill=fur)
    d.ellipse((s(cx - 20 * sc), s(hy - 32 * sc), s(cx + 20 * sc), s(hy - 4 * sc)), fill=lerp(fur, (255, 230, 200), 0.3))
    d.ellipse((s(cx - 8 * sc), s(hy - 28 * sc), s(cx + 8 * sc), s(hy - 18 * sc)), fill=(40, 25, 30))
    for sgn in (-1, 1):
        d.ellipse((s(cx + sgn * 17 * sc - 7 * sc), s(hy - 2 * sc), s(cx + sgn * 17 * sc + 7 * sc), s(hy + 12 * sc)), fill=(25, 15, 25))


def moon(d, cx, cy, r, gt):
    for i in range(4, 0, -1):
        rr = r + i * 22
        d.ellipse((s(cx - rr), s(cy - rr), s(cx + rr), s(cy + rr)), fill=(255, 240, 190, 18))
    d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), fill=(255, 244, 205))
    for (dx, dy, rr) in [(-0.3, -0.2, 0.18), (0.25, 0.2, 0.13), (0.1, -0.4, 0.09)]:
        d.ellipse((s(cx + dx * r - rr * r), s(cy + dy * r - rr * r), s(cx + dx * r + rr * r), s(cy + dy * r + rr * r)), fill=(235, 220, 175))


def tree(d, x, base, h, w, col=GREEN, col2=GREEN2):
    d.rectangle((s(x - w * 0.08), s(base - h * 0.45), s(x + w * 0.08), s(base)), fill=TRUNK)
    for k, (yy, ww) in enumerate([(0.35, 1.0), (0.55, 0.85), (0.75, 0.6)]):
        c = col if k % 2 == 0 else col2
        d.ellipse((s(x - w * ww / 2), s(base - h * yy - h * 0.2), s(x + w * ww / 2), s(base - h * yy + h * 0.15)), fill=c)


def insect(d, x, y, gt, col=(255, 230, 120)):
    d.ellipse((s(x - 10), s(y - 6), s(x + 10), s(y + 6)), fill=(60, 50, 50))
    a = 100 + int(100 * abs(math.sin(gt * 20)))
    d.ellipse((s(x - 16), s(y - 18), s(x - 2), s(y - 2)), fill=col + (a,))
    d.ellipse((s(x + 2), s(y - 18), s(x + 16), s(y - 2)), fill=col + (a,))


def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        starfield(d, gt, 30, 900)
        moon(d, 760, 300, 150, gt)
        bat(d, 720 + 30 * math.sin(gt * 0.8), 360 + math.sin(gt * 1.6) * 25, 1.05, gt)
        for (tx, th) in [(80, 380), (980, 300)]:
            tree(d, tx, 1060, th, 260)
        paste_crow(img, s(290), s(760) + bob, s(480), gt, angle=tilt)
        for i, (sx, sy, r) in enumerate([(150, 140, 26), (520, 90, 16), (980, 620, 18)]):
            kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
            star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))
    elif kind == "mata":
        moon(d, 900, 260, 70, gt)
        starfield(d, gt, 14, 300, seed=5)
        for i, (tx, th, tw) in enumerate([(60, 700, 300), (300, 800, 340), (560, 740, 320), (820, 820, 360), (1040, 700, 300)]):
            tree(d, tx, 1060, th, tw, GREEN2 if i % 2 else GREEN, GREEN if i % 2 else GREEN2)
        # galho e morcego pendurado
        d.line([(s(180), s(330)), (s(620), s(360))], fill=TRUNK, width=int(s(18)))
        hanging_bat(d, 430, 350, 0.9 + 0.02 * math.sin(gt * 2))
        k = ease_back((u - 0.25) / 0.3)
        if k > 0: pill(d, 470, 960, 580, 110, "MATA ATLÂNTICA", 62, k=k)
        paste_crow(img, s(860), s(840) + bob, s(280), gt, angle=tilt * 0.5, flip=True)
    elif kind == "pelo":
        starfield(d, gt, 18, 900, seed=7)
        g = ease_out(min(1, u / 0.4))
        bat(d, 290, 380 + 10 * math.sin(gt * 2), 0.95 * g + 0.05, gt, REDDARK, RED_D, flap=False)
        bat(d, 790, 380 + 10 * math.sin(gt * 2 + 1), 0.95 * g + 0.05, gt, CINNAMON, CIN_D, flap=False)
        ctext(d, s(290), s(560), "Amazônia", s(48), SKY_BLUE)
        ctext(d, s(790), s(560), "Mata Atlântica", s(48), YELLOW)
        # amostras de cor
        k = ease_back((u - 0.3) / 0.3)
        if k > 0:
            for (x, col) in [(290, REDDARK), (790, CINNAMON)]:
                r = 55 * min(1, k)
                d.ellipse((s(x - r), s(720 - r), s(x + r), s(720 + r)), fill=col, outline=(255, 255, 255), width=int(s(5)))
            ctext(d, s(290), s(790), "escuro", s(40), (230, 220, 240))
            ctext(d, s(790), s(790), "canela", s(40), (255, 220, 170))
        paste_crow(img, s(540), s(930) + bob, s(220), gt, angle=tilt * 0.5)
    elif kind == "museu":
        # estante de museu com 54 frascos aparecendo
        d.rounded_rectangle((s(70), s(110), s(800), s(900)), radius=s(20), fill=(90, 60, 50))
        d.rounded_rectangle((s(90), s(130), s(780), s(880)), radius=s(14), fill=(60, 40, 40))
        g = min(1, max(0, (u - 0.05) / 0.6))
        shown = int(54 * ease_out(g))
        for i in range(54):
            if i >= shown: break
            c, r = i % 9, i // 9
            x, y = 125 + c * 73, 160 + r * 120
            d.rounded_rectangle((s(x), s(y + 20), s(x + 56), s(y + 100)), radius=s(10), fill=(170, 220, 230, 150), outline=(220, 240, 255), width=int(s(3)))
            d.rectangle((s(x + 8), s(y + 8), s(x + 48), s(y + 22)), fill=(200, 160, 90))
            col = CINNAMON if r >= 2 else REDDARK
            d.ellipse((s(x + 14), s(y + 45), s(x + 42), s(y + 88)), fill=col)
        for r in range(6):
            d.rectangle((s(90), s(262 + r * 120), s(780), s(272 + r * 120)), fill=(110, 75, 60))
        k = ease_back((u - 0.55) / 0.3)
        if k > 0: pill(d, 440, 960, 260, 120, "54", 90, k=k)
        paste_crow(img, s(930), s(700) + bob, s(240), gt, angle=tilt * 0.5, flip=True)
    elif kind == "voo":
        starfield(d, gt, 26, 900, seed=9)
        moon(d, 200, 170, 80, gt)
        bat(d, 540 + 180 * math.sin(gt * 0.9), 330 + 40 * math.sin(gt * 1.7), 0.9, gt)
        # 1 em cada 5: cinco bolinhas, uma destacada
        k = ease_back((u - 0.25) / 0.3)
        if k > 0:
            for i in range(5):
                x = 220 + i * 120
                r = 46 * min(1, k)
                col = YELLOW if i == 0 else (150, 140, 180)
                d.ellipse((s(x - r), s(700 - r), s(x + r), s(700 + r)), fill=col)
            ctext(d, s(460), s(770), "1 em cada 5 mamíferos", s(46), WHITE)
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0: pill(d, 460, 930, 360, 110, "1.300+", 76, k=k2)
        paste_crow(img, s(930), s(820) + bob, s(230), gt, angle=tilt * 0.5, flip=True)
    elif kind == "eco":
        bx, by = 280, 450
        # ondas indo (amarelas) e voltando (azuis)
        for i in range(4):
            ph = ((gt * 0.9 + i * 0.25) % 1.0)
            r = 90 + ph * 480
            a = int(220 * (1 - ph))
            d.arc((s(bx - r), s(by - r), s(bx + r), s(by + r)), -35, 35, fill=YELLOW + (a,), width=int(s(10)))
        ix, iy = 860, 450 + 30 * math.sin(gt * 3)
        for i in range(3):
            ph = ((gt * 0.9 + i * 0.33 + 0.5) % 1.0)
            r = 40 + ph * 300
            a = int(200 * (1 - ph))
            d.arc((s(ix - r), s(iy - r), s(ix + r), s(iy + r)), 150, 210, fill=SKY_BLUE + (a,), width=int(s(7)))
        insect(d, ix, iy, gt)
        insect(d, 760, 640 + 20 * math.sin(gt * 2.4), gt)
        bat(d, bx, by, 0.75, gt)
        ctext(d, s(470), s(760), "som", s(48), YELLOW)
        ctext(d, s(720), s(760), "eco", s(48), SKY_BLUE)
        paste_crow(img, s(900), s(900) + bob, s(220), gt, angle=tilt * 0.5, flip=True)
    elif kind == "vampiro":
        starfield(d, gt, 20, 900, seed=11)
        # muitos morcegos cinzas pequenos e só 3 destacados
        k = ease_out(min(1, u / 0.4))
        idx = 0
        for r in range(3):
            for c in range(5):
                x, y = 140 + c * 200, 170 + r * 210
                hot = (r, c) in [(0, 3), (1, 1), (2, 4)]
                if hot:
                    bat(d, x, y, 0.42, gt, REDDARK, RED_D, phase=idx)
                    rr = 95 + 8 * math.sin(gt * 4 + idx)
                    d.ellipse((s(x - rr), s(y - rr), s(x + rr), s(y + rr)), outline=YELLOW + (int(230 * k),), width=int(s(6)))
                else:
                    bat(d, x, y, 0.42, gt, GRAY, GRAY_D, phase=idx)
                idx += 1
        k2 = ease_back((u - 0.35) / 0.3)
        if k2 > 0: pill(d, 440, 870, 300, 120, "SÓ 3", 84, k=k2)
        paste_crow(img, s(900), s(880) + bob, s(220), gt, angle=tilt * 0.5, flip=True)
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
