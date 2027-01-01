"""Os jogos de janeiro de 2027 — 6 curiosidades (Titan Quest II 19/01, Panzer Dragoon II Zwei: Remake 21/01,
Forza Horizon 6 no PS5 26/01, e 28/01: Until Dawn 2, Tropico 7, Metroid Ravenous). Base: make_vrchat.py.
Ilustrações genéricas e originais (calendário, colunas gregas, TVs, carro genérico, montanha, ilha, lanterna,
fantasminha genérico, plataformas 2D) — sem personagens, logos, capas ou cenas dos jogos. Nomes só escritos."""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
import make_dunesday as DN
import make_jogoano as JG
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp
from make_rubin import pill, starfield, s
from make_dunesday import P, GOLD, GREEN, RED, PINK, BLUE, DARK
from make_jogoano import controller, calendar as _cal


def calendar(d, cx, cy, w, h, top, big, col=RED):
    _cal(d, cx, cy, w, h, "", big, col=col)
    if w > 150: ctext(d, s(cx), s(cy - h / 2 + 12), top, s(40), WHITE)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA · JANEIRO 2027", title="Os jogos de janeiro chegaram!",
         body="3 lançamentos grandes no mesmo dia: 28/01. Veja 6 curiosidades"),
    dict(kind="grecia", dur=5.0, label="FATO 01 / 06", title="Titan Quest II fica pronto",
         body="19/01: sai do acesso antecipado (aberto em agosto de 2025), com monstros da mitologia grega."),
    dict(kind="tvs", dur=5.0, label="FATO 02 / 06", title="Um clássico de 1996 volta",
         body="21/01: Panzer Dragoon II Zwei: Remake, o jogo de voar num dragão refeito do zero."),
    dict(kind="corrida", dur=5.0, label="FATO 03 / 06", title="Corrida no Japão chega ao PS5",
         body="26/01: Forza Horizon 6 chega ao PS5, com mais de 550 carros reais."),
    dict(kind="terror", dur=5.0, label="FATO 04 / 06", title="Terror numa ilha isolada",
         body="28/01: em Until Dawn 2, youtubers caçadores de fantasmas ficam presos numa ilha do Pacífico."),
    dict(kind="ilha", dur=5.0, label="FATO 05 / 06", title="Crie suas próprias ilhas",
         body="28/01: em Tropico 7 você governa uma ilha e pode moldar o terreno e até criar ilhas novas."),
    dict(kind="plataforma", dur=5.0, label="FATO 06 / 06", title="De volta ao 2D após 5 anos",
         body="28/01: Metroid Ravenous (Switch 2), o 1º Metroid 2D inédito desde 2021."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual curiosidade te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = DN.SCENES = JG.SCENES = SCENES

SEA = (60, 120, 220); SAND = (240, 210, 140); LEAF = (70, 190, 110); TRUNK = (140, 95, 60)


def column(d, cx, by, h, sc=1.0):
    w = 70 * sc
    d.rectangle((s(cx - w / 2 - 18 * sc), s(by - h - 24 * sc), s(cx + w / 2 + 18 * sc), s(by - h)), fill=(240, 235, 225))
    d.rectangle((s(cx - w / 2), s(by - h), s(cx + w / 2), s(by)), fill=(225, 220, 210))
    for i in range(3):
        x = cx - w / 2 + (i + 1) * w / 4
        d.line([(s(x), s(by - h + 6)), (s(x), s(by - 6))], fill=(190, 185, 175), width=int(s(5 * sc)))
    d.rectangle((s(cx - w / 2 - 18 * sc), s(by), s(cx + w / 2 + 18 * sc), s(by + 20 * sc)), fill=(240, 235, 225))


def tv(d, cx, cy, sc, old, gt):
    if old:
        w, h = 260 * sc, 220 * sc
        d.rounded_rectangle((s(cx - w / 2), s(cy - h / 2), s(cx + w / 2), s(cy + h / 2)), radius=s(30 * sc), fill=(150, 110, 70))
        d.rounded_rectangle((s(cx - w / 2 + 20 * sc), s(cy - h / 2 + 20 * sc), s(cx + w / 2 - 70 * sc), s(cy + h / 2 - 20 * sc)), radius=s(30 * sc), fill=(70, 90, 80))
        for i in range(2):
            d.ellipse((s(cx + w / 2 - 50 * sc), s(cy - 50 * sc + i * 60 * sc), s(cx + w / 2 - 20 * sc), s(cy - 20 * sc + i * 60 * sc)), fill=(60, 40, 30))
        d.line([(s(cx - 30 * sc), s(cy - h / 2)), (s(cx - 80 * sc), s(cy - h / 2 - 70 * sc))], fill=(200, 200, 200), width=int(s(5)))
        d.line([(s(cx + 10 * sc), s(cy - h / 2)), (s(cx + 60 * sc), s(cy - h / 2 - 70 * sc))], fill=(200, 200, 200), width=int(s(5)))
        # pixels grandes
        for i in range(4):
            for j in range(3):
                if (i + j + int(gt * 3)) % 2: d.rectangle((s(cx - w / 2 + 40 * sc + i * 30 * sc), s(cy - 50 * sc + j * 30 * sc), s(cx - w / 2 + 64 * sc + i * 30 * sc), s(cy - 26 * sc + j * 30 * sc)), fill=(140, 200, 150))
    else:
        w, h = 380 * sc, 220 * sc
        d.rounded_rectangle((s(cx - w / 2), s(cy - h / 2), s(cx + w / 2), s(cy + h / 2)), radius=s(12 * sc), fill=(25, 25, 40))
        d.rectangle((s(cx - w / 2 + 12 * sc), s(cy - h / 2 + 12 * sc), s(cx + w / 2 - 12 * sc), s(cy + h / 2 - 12 * sc)), fill=(120, 170, 255))
        # céu com nuvens e um sol
        d.ellipse((s(cx + 90 * sc), s(cy - 80 * sc), s(cx + 150 * sc), s(cy - 20 * sc)), fill=(255, 220, 110))
        for k in range(3):
            x = cx - 150 * sc + ((gt * 40 + k * 110) % 300) * sc
            d.ellipse((s(x), s(cy + 10 * sc), s(x + 70 * sc), s(cy + 45 * sc)), fill=WHITE)
        d.rectangle((s(cx - 20 * sc), s(cy + h / 2), s(cx + 20 * sc), s(cy + h / 2 + 30 * sc)), fill=(25, 25, 40))
        d.rounded_rectangle((s(cx - 100 * sc), s(cy + h / 2 + 25 * sc), s(cx + 100 * sc), s(cy + h / 2 + 42 * sc)), radius=s(8), fill=(25, 25, 40))


def car(d, cx, cy, sc, col=RED):
    d.rounded_rectangle((s(cx - 170 * sc), s(cy - 40 * sc), s(cx + 170 * sc), s(cy + 40 * sc)), radius=s(30 * sc), fill=col)
    d.polygon(P([(cx - 90 * sc, cy - 38 * sc), (cx - 50 * sc, cy - 95 * sc), (cx + 60 * sc, cy - 95 * sc), (cx + 110 * sc, cy - 38 * sc)]), fill=col)
    d.polygon(P([(cx - 70 * sc, cy - 42 * sc), (cx - 42 * sc, cy - 82 * sc), (cx + 5 * sc, cy - 82 * sc), (cx + 5 * sc, cy - 42 * sc)]), fill=(170, 220, 255))
    d.polygon(P([(cx + 18 * sc, cy - 42 * sc), (cx + 18 * sc, cy - 82 * sc), (cx + 55 * sc, cy - 82 * sc), (cx + 88 * sc, cy - 42 * sc)]), fill=(170, 220, 255))
    for x in (-100, 100):
        d.ellipse((s(cx + x * sc - 42 * sc), s(cy + 0 * sc), s(cx + x * sc + 42 * sc), s(cy + 84 * sc)), fill=(30, 30, 40))
        d.ellipse((s(cx + x * sc - 18 * sc), s(cy + 24 * sc), s(cx + x * sc + 18 * sc), s(cy + 60 * sc)), fill=(190, 190, 200))
    d.ellipse((s(cx + 145 * sc), s(cy - 25 * sc), s(cx + 168 * sc), s(cy - 5 * sc)), fill=(255, 240, 150))


def mountain(d, cx, by, w, h):
    d.polygon(P([(cx - w / 2, by), (cx - 40, by - h), (cx + 40, by - h), (cx + w / 2, by)]), fill=(110, 100, 170))
    d.polygon(P([(cx - 40, by - h), (cx + 40, by - h), (cx + 85, by - h + 80), (cx + 40, by - h + 60), (cx, by - h + 90), (cx - 45, by - h + 60), (cx - 85, by - h + 80)]), fill=WHITE)


def palm(d, x, by, sc, gt):
    sw = math.sin(gt * 1.5) * 8 * sc
    d.line([(s(x), s(by)), (s(x + 15 * sc), s(by - 80 * sc)), (s(x + 30 * sc + sw), s(by - 160 * sc))], fill=TRUNK, width=int(s(18 * sc)))
    tx, ty = x + 30 * sc + sw, by - 160 * sc
    for a in (-150, -110, -60, -20, 20):
        r = math.radians(a)
        d.line([(s(tx), s(ty)), (s(tx + 95 * sc * math.cos(r)), s(ty + 95 * sc * math.sin(r) + 30 * sc))], fill=LEAF, width=int(s(20 * sc)))


def island(d, cx, sy, w, h, gt, trees=True):
    d.ellipse((s(cx - w / 2), s(sy - h), s(cx + w / 2), s(sy + h)), fill=SAND)
    d.ellipse((s(cx - w / 2 + 30), s(sy - h + 18), s(cx + w / 2 - 30), s(sy + h * 0.3)), fill=(120, 200, 110))
    if trees and w > 200: palm(d, cx - w * 0.15, sy - h * 0.55, max(0.5, w / 500), gt)


def water(d, y, gt, col=SEA, y1=1060):
    pts = [(0, y1)] + [(x, y + 12 * math.sin(x / 60 + gt * 2)) for x in range(0, 1100, 20)] + [(1080, y1)]
    d.polygon(P(pts), fill=col)


def ghost(d, cx, cy, sc, a=170):
    d.pieslice((s(cx - 60 * sc), s(cy - 80 * sc), s(cx + 60 * sc), s(cy + 40 * sc)), 180, 360, fill=(255, 255, 255, a))
    d.rectangle((s(cx - 60 * sc), s(cy - 20 * sc), s(cx + 60 * sc), s(cy + 50 * sc)), fill=(255, 255, 255, a))
    for i in range(3):
        x = cx - 60 * sc + i * 40 * sc
        d.pieslice((s(x), s(cy + 30 * sc), s(x + 40 * sc), s(cy + 70 * sc)), 0, 180, fill=(255, 255, 255, a))
    for sgn in (-1, 1):
        d.ellipse((s(cx + sgn * 22 * sc - 9 * sc), s(cy - 30 * sc), s(cx + sgn * 22 * sc + 9 * sc), s(cy - 8 * sc)), fill=DARK)


def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        starfield(d, gt, 26, 900)
        calendar(d, 560, 300, 330, 340, "JANEIRO", "28", col=RED)
        controller(d, 840, 760, 0.55, gt)
        paste_crow(img, s(300), s(800) + bob, s(400), gt, angle=tilt)
        for i, (sx, sy, r) in enumerate([(120, 120, 22), (980, 110, 16), (1010, 560, 18)]):
            kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
            star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))
    elif kind == "grecia":
        starfield(d, gt, 14, 900, seed=5)
        k1 = ease_back(u / 0.3)
        if k1 > 0: calendar(d, 260, 300, 280 * min(1, k1), 300 * min(1, k1), "JAN", "19", col=BLUE)
        g = ease_out(min(1, max(0, (u - 0.15) / 0.4)))
        for i in range(3):
            column(d, 560 + i * 150, 560, 260 * g + 1, 1.0)
        d.polygon(P([(500, 560 - 260 * g - 24), (1010, 560 - 260 * g - 24), (755, 560 - 260 * g - 100)]), fill=(240, 235, 225)) if g > 0.9 else None
        k = ease_back((u - 0.5) / 0.3)
        if k > 0: pill(d, 440, 760, 740, 120, "1 ANO E MEIO EM TESTES", 54, k=k)
        paste_crow(img, s(950), s(900) + bob, s(160), gt, angle=tilt * 0.5, flip=True)
    elif kind == "tvs":
        starfield(d, gt, 14, 900, seed=9)
        k1 = ease_back(u / 0.3); k2 = ease_back((u - 0.35) / 0.3)
        if k1 > 0:
            tv(d, 250, 340, 0.95 * max(0.3, min(1, k1)), True, gt)
            ctext(d, s(250), s(480), "1996", s(60), GOLD)
        g = ease_out(min(1, max(0, (u - 0.25) / 0.3)))
        if g > 0:
            d.line([(s(420), s(340)), (s(420 + 160 * g), s(340))], fill=GOLD, width=int(s(14)))
            if g > 0.95: d.polygon(P([(580, 310), (580, 370), (615, 340)]), fill=GOLD)
        if k2 > 0:
            tv(d, 820, 320, 0.95 * max(0.3, min(1, k2)), False, gt)
            ctext(d, s(820), s(480), "2027", s(60), GOLD)
        k3 = ease_back((u - 0.6) / 0.3)
        if k3 > 0: pill(d, 450, 700, 640, 120, "REFEITO DO ZERO", 60, bg=GREEN, k=k3)
        paste_crow(img, s(940), s(890) + bob, s(170), gt, angle=tilt * 0.5, flip=True)
    elif kind == "corrida":
        starfield(d, gt, 10, 500, seed=11)
        mountain(d, 700, 560, 760, 330)
        d.rectangle((s(0), s(560), s(1080), s(720)), fill=(60, 55, 80))
        for i in range(6):
            x = (i * 220 - gt * 300) % 1320 - 120
            d.rectangle((s(x), s(632), s(x + 110), s(646)), fill=WHITE)
        g = ease_out(min(1, u / 0.35))
        car(d, -200 + 600 * g, 600, 1.1)
        v = int(550 * ease_out(min(1, max(0, (u - 0.25) / 0.4))))
        ctext(d, s(300), s(120), f"+{v}", s(130), GOLD)
        ctext(d, s(300), s(280), "carros reais", s(48), WHITE)
        k = ease_back((u - 0.6) / 0.3)
        if k > 0: pill(d, 420, 830, 560, 110, "26/01 · NO PS5", 56, k=k)
        paste_crow(img, s(950), s(900) + bob, s(160), gt, angle=tilt * 0.5, flip=True)
    elif kind == "terror":
        starfield(d, gt, 18, 500, seed=13)
        d.ellipse((s(800), s(80), s(950), s(230)), fill=(250, 245, 220))
        water(d, 620, gt, col=(40, 60, 120))
        island(d, 480, 640, 620, 110, gt, trees=False)
        for x, hh in ((330, 200), (420, 260), (560, 230), (640, 180)):
            d.polygon(P([(x - 45, 610), (x, 610 - hh), (x + 45, 610)]), fill=(30, 60, 50))
        # lanterna
        k = ease_out(min(1, u / 0.3))
        d.polygon(P([(200, 820), (560 - 80 * math.sin(gt), 380), (760 - 80 * math.sin(gt), 470)]), fill=(255, 240, 160, int(90 * k)))
        d.rounded_rectangle((s(150), s(790), s(240), s(850)), radius=s(12), fill=(50, 50, 60))
        kg = min(1, max(0, (u - 0.35) / 0.25))
        if kg > 0: ghost(d, 650 - 80 * math.sin(gt), 420 + 15 * math.sin(gt * 3), 0.9, a=int(190 * kg))
        k2 = ease_back((u - 0.6) / 0.3)
        if k2 > 0: pill(d, 560, 900, 560, 110, "28/01 · PS5", 56, bg=RED, fg=WHITE, k=k2)
        paste_crow(img, s(940), s(760) + bob, s(150), gt, angle=tilt * 0.5, flip=True)
    elif kind == "ilha":
        starfield(d, gt, 12, 400, seed=15)
        water(d, 560, gt)
        island(d, 280, 580, 380, 90, gt)
        g = ease_out(min(1, max(0, (u - 0.2) / 0.45)))
        if g > 0: island(d, 760, 580 + (1 - g) * 120, 340 * max(0.2, g), 80 * max(0.2, g), gt)
        if 0.2 < u < 0.7:
            for i in range(6):
                a = gt * 4 + i
                d.ellipse((s(760 + 180 * math.cos(a) - 8), s(560 + 30 * math.sin(a) - 8), s(760 + 180 * math.cos(a) + 8), s(560 + 30 * math.sin(a) + 8)), fill=(255, 255, 255, 180))
        k = ease_back((u - 0.55) / 0.3)
        if k > 0: pill(d, 460, 820, 700, 120, "CRIE ILHAS NOVAS", 60, k=k)
        paste_crow(img, s(950), s(900) + bob, s(150), gt, angle=tilt * 0.5, flip=True)
    elif kind == "plataforma":
        starfield(d, gt, 22, 900, seed=17)
        d.ellipse((s(720), s(70), s(960), s(310)), fill=(200, 190, 230))
        for cx_, cy_, r in ((790, 150, 30), (880, 240, 22), (760, 250, 16)):
            d.ellipse((s(cx_ - r), s(cy_ - r), s(cx_ + r), s(cy_ + r)), fill=(170, 160, 210))
        # blocos 2D genéricos
        g = ease_out(min(1, u / 0.5))
        blocks = [(80, 640, 5), (420, 540, 3), (650, 440, 4), (240, 420, 2)]
        for i, (x, y, n) in enumerate(blocks):
            if g * 4 > i:
                for j in range(n):
                    d.rectangle((s(x + j * 60), s(y), s(x + j * 60 + 56), s(y + 56)), fill=(90, 200, 160))
                    d.rectangle((s(x + j * 60 + 6), s(y + 6), s(x + j * 60 + 50), s(y + 18)), fill=(150, 240, 200))
        # bolinha de energia pulando
        t = (gt * 0.8) % 1
        bx = 120 + 600 * t; by = 600 - 240 * math.sin(math.pi * t)
        d.ellipse((s(bx - 22), s(by - 22), s(bx + 22), s(by + 22)), fill=GOLD)
        k = ease_back((u - 0.5) / 0.3)
        if k > 0: pill(d, 440, 800, 700, 120, "2D · 5 ANOS DEPOIS", 60, bg=PINK, fg=WHITE, k=k)
        paste_crow(img, s(950), s(900) + bob, s(160), gt, angle=tilt * 0.5, flip=True)
    return img.resize((W, LH), Image.LANCZOS)
L.illustration = C.illustration = E.illustration = DN.illustration = JG.illustration = illustration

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
