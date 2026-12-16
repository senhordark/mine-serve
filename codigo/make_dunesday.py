"""Dunesday (17/12/2026 no Brasil): Vingadores: Doutor Destino e Duna: Parte 3 estreiam no mesmo dia.
Baseado em make_vespa.py (mesmo corvo, fundo roxo, 6 fatos). Ilustrações genéricas e originais com PIL
(tela de cinema, ingressos, pipoca, troféu, gráfico, livro) — sem personagens, logos ou pôsteres."""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp
from make_rubin import pill, starfield, s, DARKT

SAND = (240, 180, 90); SAND_D = (200, 130, 60); SKY_O = (255, 140, 70)
RED = (235, 70, 80); GOLD = (255, 200, 60); GREEN = (90, 220, 120); PINK = (255, 120, 190); BLUE = (110, 170, 255)
DARK = (30, 20, 50)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="Dunesday chegou!",
         body="Vingadores: Doutor Destino e Duna: Parte 3 estreiam juntos"),
    dict(kind="data", dur=5.0, label="FATO 01 / 06", title="Estreia no mesmo dia",
         body="No Brasil, quinta (17/12). Nos EUA, sexta (18/12)."),
    dict(kind="apelido", dur=5.0, label="FATO 02 / 06", title="O novo Barbenheimer",
         body="Em 2023, Barbie e Oppenheimer somaram US$ 2,4 bilhões no mundo."),
    dict(kind="bilhao", dur=5.0, label="FATO 03 / 06", title="US$ 1 bilhão na estreia?",
         body="Juntos, podem passar de US$ 1 bi no mundo no 1º fim de semana."),
    dict(kind="recorde", dur=5.0, label="FATO 04 / 06", title="Recorde na mira",
         body="5º filme dos Vingadores pode bater a maior estreia dos EUA: US$ 360 mi."),
    dict(kind="tela", dur=5.0, label="FATO 05 / 06", title="Telas gigantes pra Duna",
         body="Nos EUA, as salas IMAX ficaram com Duna. A data não podia mudar."),
    dict(kind="livro", dur=5.0, label="FATO 06 / 06", title="Baseado no 2º livro",
         body="Duna: Parte 3 adapta Messias de Duna e mira a maior estreia da saga."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual curiosidade te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES


def P(pts): return [(s(x), s(y)) for x, y in pts]


def screen(d, cx, cy, w, h, gt, scene="dunas"):
    """Tela de cinema com cortinas e uma paisagem genérica."""
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    d.rounded_rectangle((s(x0 - 14), s(y0 - 14), s(x1 + 14), s(y1 + 14)), radius=s(14), fill=(20, 10, 30))
    if scene == "dunas":
        for i in range(12):
            t = i / 11
            col = lerp((255, 120, 80), (255, 210, 140), t)
            d.rectangle((s(x0), s(y0 + t * h * 0.6), s(x1), s(y0 + (t + 0.1) * h * 0.6)), fill=col)
        d.ellipse((s(cx + w * 0.18 - 40), s(y0 + h * 0.18 - 40), s(cx + w * 0.18 + 40), s(y0 + h * 0.18 + 40)), fill=(255, 245, 200))
        for k, (yy, col) in enumerate([(0.55, SAND), (0.7, SAND_D), (0.85, (180, 110, 50))]):
            pts = [(x0, y1)]
            for j in range(21):
                x = x0 + w * j / 20
                pts.append((x, y0 + h * yy + 30 * math.sin(j * 0.7 + k * 2 + gt * 0.3)))
            pts.append((x1, y1))
            d.polygon(P(pts), fill=col)
    else:  # espaço com raios de energia genéricos
        d.rectangle((s(x0), s(y0), s(x1), s(y1)), fill=(25, 30, 80))
        for i in range(14):
            a = i / 14 * 2 * math.pi + gt * 0.4
            d.line([(s(cx), s(cy)), (s(cx + math.cos(a) * w * 0.6), s(cy + math.sin(a) * h * 0.6))], fill=(120, 170, 255, 90), width=int(s(10)))
        r = 50 + 8 * math.sin(gt * 4)
        d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), fill=(220, 240, 255))
    # cortinas
    for sgn in (-1, 1):
        xc = x0 if sgn < 0 else x1
        d.polygon(P([(xc - sgn * 10, y0 - 30), (xc + sgn * 60, y0 - 30), (xc + sgn * 10, y1 + 30), (xc - sgn * 10, y1 + 30)]), fill=(170, 30, 50))
    d.rectangle((s(x0 - 30), s(y0 - 50), s(x1 + 30), s(y0 - 18)), fill=(190, 40, 60))


def ticket(d, cx, cy, w, h, col, text, sub):
    d.rounded_rectangle((s(cx - w / 2), s(cy - h / 2), s(cx + w / 2), s(cy + h / 2)), radius=s(18), fill=col)
    for sgn in (-1, 1):
        x = cx + sgn * w / 2
        d.ellipse((s(x - 22), s(cy - 22), s(x + 22), s(cy + 22)), fill=(60, 30, 100))
    for yy in range(int(cy - h / 2 + 15), int(cy + h / 2 - 10), 22):
        d.line([(s(cx + w * 0.22), s(yy)), (s(cx + w * 0.22), s(yy + 10))], fill=(255, 255, 255, 160), width=int(s(4)))
    ctext(d, s(cx - w * 0.12), s(cy - 30), text, s(56), DARK)
    ctext(d, s(cx - w * 0.12), s(cy + 35), sub, s(36), DARK)


def popcorn(d, cx, cy, sc, gt):
    for i in range(9):
        a = i * 0.7
        x = cx + (i % 3 - 1) * 45 * sc + 8 * math.sin(gt * 3 + a) * sc
        y = cy - 140 * sc - (i // 3) * 30 * sc
        d.ellipse((s(x - 34 * sc), s(y - 30 * sc), s(x + 34 * sc), s(y + 30 * sc)), fill=(255, 245, 210), outline=(240, 210, 140), width=int(s(3)))
    d.polygon(P([(cx - 110 * sc, cy - 150 * sc), (cx + 110 * sc, cy - 150 * sc), (cx + 80 * sc, cy + 110 * sc), (cx - 80 * sc, cy + 110 * sc)]), fill=WHITE)
    for k in range(-2, 3):
        d.polygon(P([(cx + (k * 44 - 14) * sc, cy - 150 * sc), (cx + (k * 44 + 14) * sc, cy - 150 * sc),
                     (cx + (k * 32 + 10) * sc, cy + 110 * sc), (cx + (k * 32 - 10) * sc, cy + 110 * sc)]), fill=RED)


def clapper(d, cx, cy, sc, gt):
    ang = 0.25 + 0.25 * max(0, math.sin(gt * 3))
    d.rectangle((s(cx - 130 * sc), s(cy - 40 * sc), s(cx + 130 * sc), s(cy + 130 * sc)), fill=(40, 40, 45))
    for k in range(4):
        d.line([(s(cx - 100 * sc), s(cy + (10 + k * 35) * sc)), (s(cx + 100 * sc), s(cy + (10 + k * 35) * sc))], fill=(200, 200, 210), width=int(s(4)))
    hx, hy = cx - 130 * sc, cy - 40 * sc
    pts = [(0, 0), (260, 0), (260, -45), (0, -45)]
    rot = [(hx + x * sc * math.cos(-ang) - y * sc * math.sin(-ang), hy + x * sc * math.sin(-ang) + y * sc * math.cos(-ang)) for x, y in pts]
    d.polygon(P(rot), fill=(240, 240, 245))
    for k in range(4):
        x1 = 20 + k * 65
        sp = [(x1, 0), (x1 + 30, 0), (x1 + 55, -45), (x1 + 25, -45)]
        d.polygon(P([(hx + x * sc * math.cos(-ang) - y * sc * math.sin(-ang), hy + x * sc * math.sin(-ang) + y * sc * math.cos(-ang)) for x, y in sp]), fill=(40, 40, 45))


def trophy(d, cx, cy, sc, gt):
    d.ellipse((s(cx - 130 * sc), s(cy - 200 * sc), s(cx + 130 * sc), s(cy + 40 * sc)), fill=GOLD)
    d.rectangle((s(cx - 130 * sc), s(cy - 200 * sc), s(cx + 130 * sc), s(cy - 90 * sc)), fill=GOLD)
    for sgn in (-1, 1):
        d.arc((s(cx + sgn * 150 * sc - 60 * sc), s(cy - 180 * sc), s(cx + sgn * 150 * sc + 60 * sc), s(cy - 40 * sc)), 0, 360, fill=GOLD, width=int(s(18 * sc)))
    d.rectangle((s(cx - 25 * sc), s(cy + 30 * sc), s(cx + 25 * sc), s(cy + 110 * sc)), fill=(230, 170, 40))
    d.rounded_rectangle((s(cx - 110 * sc), s(cy + 110 * sc), s(cx + 110 * sc), s(cy + 170 * sc)), radius=s(10), fill=(120, 70, 40))
    star(d, s(cx), s(cy - 110 * sc), s(55 * sc) * (0.9 + 0.1 * math.sin(gt * 4)), (255, 250, 220, 255))


def book(d, cx, cy, sc, gt):
    d.polygon(P([(cx, cy - 150 * sc), (cx - 300 * sc, cy - 180 * sc), (cx - 300 * sc, cy + 150 * sc), (cx, cy + 180 * sc)]), fill=(250, 245, 230))
    d.polygon(P([(cx, cy - 150 * sc), (cx + 300 * sc, cy - 180 * sc), (cx + 300 * sc, cy + 150 * sc), (cx, cy + 180 * sc)]), fill=(240, 235, 215))
    d.line([(s(cx), s(cy - 150 * sc)), (s(cx), s(cy + 180 * sc))], fill=(180, 170, 150), width=int(s(5)))
    for k in range(6):
        y = cy - 110 * sc + k * 40 * sc
        d.line([(s(cx - 260 * sc), s(y)), (s(cx - 40 * sc), s(y + 4 * sc))], fill=(190, 185, 170), width=int(s(6)))
    # dunas na página direita
    for k, col in enumerate([SAND, SAND_D]):
        pts = [(cx + 30 * sc, cy + 140 * sc)]
        for j in range(11):
            x = cx + 30 * sc + 240 * sc * j / 10
            pts.append((x, cy + (10 + k * 50) * sc + 25 * sc * math.sin(j * 0.9 + k + gt * 0.4)))
        pts.append((cx + 270 * sc, cy + 140 * sc))
        d.polygon(P(pts), fill=col)
    d.ellipse((s(cx + 170 * sc), s(cy - 120 * sc), s(cx + 230 * sc), s(cy - 60 * sc)), fill=SKY_O)


def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        starfield(d, gt, 26, 900)
        screen(d, 330, 330, 440, 260, gt, "dunas")
        screen(d, 790, 330, 440, 260, gt, "espaco")
        popcorn(d, 820, 800, 0.9, gt)
        paste_crow(img, s(300), s(800) + bob, s(400), gt, angle=tilt)
        for i, (sx, sy, r) in enumerate([(560, 120, 22), (90, 560, 16), (1010, 600, 18)]):
            kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
            star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))
    elif kind == "data":
        starfield(d, gt, 14, 900, seed=5)
        k1 = ease_back((u - 0.05) / 0.3); k2 = ease_back((u - 0.25) / 0.3)
        if k1 > 0: ticket(d, 540, 250 + (1 - min(1, k1)) * 60, 640, 200, (120, 230, 140), "BRASIL", "quinta, 17/12")
        if k2 > 0: ticket(d, 540, 500 + (1 - min(1, k2)) * 60, 640, 200, (140, 190, 255), "EUA", "sexta, 18/12")
        paste_crow(img, s(540), s(880) + bob, s(230), gt, angle=tilt * 0.5)
    elif kind == "apelido":
        starfield(d, gt, 14, 900, seed=7)
        for i, (x, col) in enumerate([(300, PINK), (780, (60, 60, 70))]):
            k = ease_back((u - 0.05 - i * 0.15) / 0.3)
            if k <= 0: continue
            r = 150 * min(1, k)
            d.ellipse((s(x - r), s(380 - r), s(x + r), s(380 + r)), fill=col, outline=WHITE, width=int(s(6)))
            for j in range(5):
                a = j / 5 * 2 * math.pi + gt * 0.8
                d.ellipse((s(x + math.cos(a) * r * 0.55 - r * 0.2), s(380 + math.sin(a) * r * 0.55 - r * 0.2),
                           s(x + math.cos(a) * r * 0.55 + r * 0.2), s(380 + math.sin(a) * r * 0.55 + r * 0.2)), fill=(20, 10, 30))
        ctext(d, s(540), s(380), "+", s(120), WHITE)
        ctext(d, s(540), s(600), "2023", s(56), (230, 220, 240))
        k3 = ease_back((u - 0.45) / 0.3)
        if k3 > 0: pill(d, 540, 730, 520, 120, "US$ 2,4 BI", 72, k=k3)
        paste_crow(img, s(160), s(900) + bob, s(200), gt, angle=tilt * 0.5)
    elif kind == "bilhao":
        starfield(d, gt, 14, 900, seed=9)
        g = ease_out(min(1, u / 0.6))
        base = 680
        for i, hgt in enumerate([140, 230, 330, 470]):
            x = 230 + i * 150
            hh = hgt * g
            d.rounded_rectangle((s(x - 55), s(base - hh), s(x + 55), s(base)), radius=s(12), fill=(GREEN if i == 3 else (150, 210, 255)))
        d.line([(s(130), s(base)), (s(800), s(base))], fill=WHITE, width=int(s(6)))
        for i in range(5):
            ph = (gt * 0.6 + i * 0.2) % 1
            x = 900 + 40 * math.sin(i * 2.3)
            y = 150 + ph * 500
            d.ellipse((s(x - 40), s(y - 40), s(x + 40), s(y + 40)), fill=GOLD, outline=(200, 140, 30), width=int(s(5)))
            ctext(d, s(x), s(y), "$", s(48), (150, 90, 20))
        k = ease_back((u - 0.45) / 0.3)
        if k > 0: pill(d, 470, 790, 520, 120, "US$ 1 BI+", 72, k=k)
        paste_crow(img, s(900), s(900) + bob, s(200), gt, angle=tilt * 0.5, flip=True)
    elif kind == "recorde":
        starfield(d, gt, 16, 900, seed=11)
        trophy(d, 540, 420, 1.0 * ease_out(min(1, u / 0.35)) + 0.01, gt)
        k = ease_back((u - 0.35) / 0.3)
        if k > 0: pill(d, 540, 720, 520, 120, "US$ 360 MI", 72, k=k)
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0: pill(d, 880, 200, 260, 100, "5º filme", 54, bg=BLUE, k=k2)
        paste_crow(img, s(180), s(880) + bob, s(220), gt, angle=tilt * 0.5)
    elif kind == "tela":
        starfield(d, gt, 10, 900, seed=13)
        g = ease_out(min(1, u / 0.4))
        screen(d, 540, 420, 520 + 300 * g, 280 + 100 * g, gt, "dunas")
        for r in range(2):
            for c in range(9):
                x = 140 + c * 100 + (50 if r else 0); y = 720 + r * 70
                d.ellipse((s(x - 28), s(y - 34), s(x + 28), s(y + 22)), fill=(20, 12, 35))
        k = ease_back((u - 0.45) / 0.3)
        if k > 0: pill(d, 540, 640, 480, 100, "TELA GIGANTE", 58, k=k)
        paste_crow(img, s(960), s(900) + bob, s(190), gt, angle=tilt * 0.5, flip=True)
    elif kind == "livro":
        starfield(d, gt, 14, 900, seed=15)
        book(d, 540, 400, 1.0, gt)
        k = ease_back((u - 0.35) / 0.3)
        if k > 0: pill(d, 540, 700, 420, 110, "2º LIVRO", 70, k=k)
        clapper(d, 880, 830, 0.6, gt)
        paste_crow(img, s(200), s(880) + bob, s(210), gt, angle=tilt * 0.5)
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
