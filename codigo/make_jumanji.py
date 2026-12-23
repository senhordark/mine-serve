"""Jumanji 3 estreia no Natal (25/12/2026 nos EUA). Baseado em make_recorde.py / make_jogoano.py.
Ilustrações genéricas e originais (livro, medalha, monitor com bichos de formas simples, moedas, tabuleiro,
dados, controle, claquete, calendário, árvore de Natal) — sem personagens, logos, pôsteres ou cenas. Nome só escrito."""
import math, sys, os
from PIL import Image, ImageDraw
import make_dunesday as Dn
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp
from make_rubin import pill, starfield, s
from make_dunesday import screen, popcorn, clapper, trophy, P, RED, GOLD, GREEN, PINK, BLUE, DARK
from make_jogoano import controller, calendar
from make_recorde import coin

JG = (40, 150, 80); JG2 = (25, 110, 60); WOOD = (150, 95, 50)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="Jumanji 3 estreia no Natal!",
         body="6 curiosidades sobre o filme do jogo mágico da selva"),
    dict(kind="livro", dur=5.0, label="FATO 01 / 06", title="Nasceu de um livro",
         body="Livro infantil de 1981, de Chris Van Allsburg. Ganhou a Medalha Caldecott em 1982."),
    dict(kind="cg", dur=5.0, label="FATO 02 / 06", title="Bichos de computador",
         body="No filme de 1995, a ILM criou rinocerontes, elefantes e macacos em computação gráfica."),
    dict(kind="bilheteria", dur=5.0, label="FATO 03 / 06", title="US$ 65 mi → US$ 262 mi",
         body="O 1º filme custou uns US$ 65 milhões e faturou US$ 262,8 milhões no mundo."),
    dict(kind="videogame", dur=5.0, label="FATO 04 / 06", title="Virou videogame",
         body="Em Bem-Vindo à Selva (2017), o tabuleiro vira videogame: US$ 962 milhões!"),
    dict(kind="continua", dur=5.0, label="FATO 05 / 06", title="US$ 800 mi+ em 2019",
         body="Próxima Fase passou de US$ 800 milhões. As gravações do 3º começaram em nov/2025."),
    dict(kind="natal", dur=5.0, label="FATO 06 / 06", title="De 11/12 para o Natal",
         body="Mudou pra 25/12 (EUA) para fugir do Dunesday. Agora o jogo invade o mundo real!"),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual curiosidade te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = Dn.SCENES = SCENES


def leaf(d, x, y, ang, ln, col):
    pts = []
    for j in range(9):
        t = j / 8
        w = math.sin(t * math.pi) * ln * 0.22
        px = x + math.cos(ang) * ln * t; py = y + math.sin(ang) * ln * t
        pts.append((px - math.sin(ang) * w, py + math.cos(ang) * w))
    for j in range(8, -1, -1):
        t = j / 8
        w = math.sin(t * math.pi) * ln * 0.22
        px = x + math.cos(ang) * ln * t; py = y + math.sin(ang) * ln * t
        pts.append((px + math.sin(ang) * w, py - math.cos(ang) * w))
    d.polygon(P(pts), fill=col)


def jungle(d, gt, y0=900):
    for i, (x, a, ln, col) in enumerate([(0, -0.4, 330, JG2), (0, -1.0, 280, JG), (1080, math.pi + 0.4, 330, JG2),
                                          (1080, math.pi + 1.0, 280, JG), (60, -1.4, 250, JG), (1020, math.pi + 1.5, 250, JG2)]):
        leaf(d, x, y0 - 40 * (i % 2), a + 0.05 * math.sin(gt * 1.5 + i), ln, col)


def die(d, cx, cy, r, n, rot=0, col=WHITE):
    pts = [(cx + r * 1.41 * math.cos(rot + math.pi / 4 + k * math.pi / 2), cy + r * 1.41 * math.sin(rot + math.pi / 4 + k * math.pi / 2)) for k in range(4)]
    d.polygon(P(pts), fill=col, outline=(200, 200, 210))
    spots = {1: [(0, 0)], 2: [(-.5, -.5), (.5, .5)], 3: [(-.5, -.5), (0, 0), (.5, .5)], 4: [(-.5, -.5), (.5, -.5), (-.5, .5), (.5, .5)],
             5: [(-.5, -.5), (.5, -.5), (0, 0), (-.5, .5), (.5, .5)], 6: [(-.5, -.5), (.5, -.5), (-.5, 0), (.5, 0), (-.5, .5), (.5, .5)]}[n]
    for ox, oy in spots:
        x = cx + (ox * math.cos(rot) - oy * math.sin(rot)) * r * 1.2; y = cy + (ox * math.sin(rot) + oy * math.cos(rot)) * r * 1.2
        d.ellipse((s(x - r * 0.16), s(y - r * 0.16), s(x + r * 0.16), s(y + r * 0.16)), fill=DARK)


def board(d, cx, cy, sz, gt):
    d.rounded_rectangle((s(cx - sz / 2 - 20), s(cy - sz / 2 - 20), s(cx + sz / 2 + 20), s(cy + sz / 2 + 20)), radius=s(20), fill=WOOD)
    d.rectangle((s(cx - sz / 2), s(cy - sz / 2), s(cx + sz / 2), s(cy + sz / 2)), fill=(70, 120, 60))
    n = 6; c = sz / n
    for i in range(n):
        for j in range(n):
            if i in (0, n - 1) or j in (0, n - 1):
                col = (230, 200, 120) if (i + j) % 2 else (200, 160, 80)
                d.rectangle((s(cx - sz / 2 + i * c + 3), s(cy - sz / 2 + j * c + 3), s(cx - sz / 2 + (i + 1) * c - 3), s(cy - sz / 2 + (j + 1) * c - 3)), fill=col)
    r = 50 + 6 * math.sin(gt * 3)
    d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), fill=(30, 50, 30), outline=GOLD, width=int(s(6)))


def medal(d, cx, cy, r, gt):
    d.polygon(P([(cx - 50, cy - r - 120), (cx - 10, cy - r - 120), (cx + 10, cy - r + 10), (cx - 30, cy - r + 10)]), fill=BLUE)
    d.polygon(P([(cx + 50, cy - r - 120), (cx + 10, cy - r - 120), (cx - 10, cy - r + 10), (cx + 30, cy - r + 10)]), fill=RED)
    d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), fill=GOLD, outline=(200, 140, 30), width=int(s(8)))
    star(d, s(cx), s(cy), s(r * 0.55) * (0.92 + 0.08 * math.sin(gt * 4)), (255, 250, 220, 255))


def monitor(d, cx, cy, w, h, gt, u):
    d.rounded_rectangle((s(cx - w / 2 - 24), s(cy - h / 2 - 24), s(cx + w / 2 + 24), s(cy + h / 2 + 24)), radius=s(24), fill=(200, 200, 215))
    d.rectangle((s(cx - w / 2), s(cy - h / 2), s(cx + w / 2), s(cy + h / 2)), fill=(15, 25, 45))
    d.rectangle((s(cx - 40), s(cy + h / 2 + 24), s(cx + 40), s(cy + h / 2 + 90)), fill=(170, 170, 185))
    d.rounded_rectangle((s(cx - 160), s(cy + h / 2 + 85), s(cx + 160), s(cy + h / 2 + 115)), radius=s(10), fill=(170, 170, 185))
    for k in range(9):  # grade de computador
        y = cy - h / 2 + h * k / 8
        d.line([(s(cx - w / 2), s(y)), (s(cx + w / 2), s(y))], fill=(60, 200, 120, 70), width=int(s(2)))
        x = cx - w / 2 + w * k / 8
        d.line([(s(x), s(cy - h / 2)), (s(x), s(cy + h / 2))], fill=(60, 200, 120, 70), width=int(s(2)))
    # elefante de formas simples, "montado" em wireframe -> sólido
    k = ease_out(min(1, u / 0.5)); col = (int(60 + 100 * k), int(200 - 40 * k), int(120 + 60 * k))
    ex, ey = cx - 40 + 30 * math.sin(gt * 1.5), cy + 10
    fill = col if k > 0.6 else None
    d.ellipse((s(ex - 130), s(ey - 80), s(ex + 110), s(ey + 70)), fill=fill, outline=(80, 255, 150), width=int(s(4)))
    d.ellipse((s(ex + 70), s(ey - 110), s(ex + 180), s(ey + 10)), fill=fill, outline=(80, 255, 150), width=int(s(4)))
    d.line([(s(ex + 165), s(ey - 20)), (s(ex + 190), s(ey + 50)), (s(ex + 170), s(ey + 95))], fill=(80, 255, 150), width=int(s(16)))
    for lx in (-100, -40, 30, 80):
        d.rectangle((s(ex + lx - 16), s(ey + 40), s(ex + lx + 16), s(ey + 120)), fill=fill, outline=(80, 255, 150), width=int(s(4)))
    d.ellipse((s(ex + 130), s(ey - 70), s(ex + 146), s(ey - 54)), fill=WHITE)


def xmas_tree(d, cx, by, sc, gt):
    d.rectangle((s(cx - 25 * sc), s(by - 50 * sc), s(cx + 25 * sc), s(by)), fill=WOOD)
    for k in range(3):
        y = by - 50 * sc - k * 110 * sc; w = (210 - k * 55) * sc
        d.polygon(P([(cx - w, y), (cx + w, y), (cx, y - 170 * sc)]), fill=JG if k % 2 else JG2)
    for i in range(7):
        x = cx + (i - 3) * 45 * sc; y = by - 90 * sc - (i % 3) * 100 * sc
        on = 0.5 + 0.5 * math.sin(gt * 4 + i)
        d.ellipse((s(x - 14 * sc), s(y - 14 * sc), s(x + 14 * sc), s(y + 14 * sc)), fill=(255, int(80 + 150 * on), 80))
    star(d, s(cx), s(by - 50 * sc - 3 * 110 * sc - 40 * sc), s(45 * sc), (255, 220, 100, 255))


def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        starfield(d, gt, 20, 900)
        jungle(d, gt, 420)
        board(d, 560, 420, 420, gt)
        die(d, 860, 760, 55, 5, gt * 0.8)
        die(d, 720, 820, 45, 3, -gt * 0.6)
        popcorn(d, 900, 330, 0.45, gt)
        paste_crow(img, s(230), s(800) + bob, s(360), gt, angle=tilt)
        for i, (sx, sy, r) in enumerate([(120, 120, 22), (960, 110, 16), (520, 80, 18)]):
            kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
            star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))
    elif kind == "livro":
        starfield(d, gt, 14, 900, seed=5)
        sc = 0.9 * ease_out(min(1, u / 0.35)) + 0.01
        d.polygon(P([(540, 400 - 150 * sc), (540 - 300 * sc, 400 - 180 * sc), (540 - 300 * sc, 400 + 150 * sc), (540, 400 + 180 * sc)]), fill=(250, 245, 230))
        d.polygon(P([(540, 400 - 150 * sc), (540 + 300 * sc, 400 - 180 * sc), (540 + 300 * sc, 400 + 150 * sc), (540, 400 + 180 * sc)]), fill=(240, 235, 215))
        d.line([(s(540), s(400 - 150 * sc)), (s(540), s(400 + 180 * sc))], fill=(180, 170, 150), width=int(s(5)))
        for k in range(6):
            y = 400 - 110 * sc + k * 40 * sc
            d.line([(s(540 - 260 * sc), s(y)), (s(540 - 40 * sc), s(y + 4 * sc))], fill=(190, 185, 170), width=int(s(6)))
        if sc > 0.5:
            board(d, 540 + 150 * sc, 400, 200 * sc, gt)
        k = ease_back((u - 0.35) / 0.3)
        if k > 0: pill(d, 300, 760, 300, 110, "1981", 72, k=k)
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0: medal(d, 720, 800, 85 * k2 + 1, gt)
        paste_crow(img, s(940), s(870) + bob, s(170), gt, angle=tilt * 0.5, flip=True)
    elif kind == "cg":
        starfield(d, gt, 12, 900, seed=7)
        monitor(d, 540, 390, 640, 400, gt, u)
        k = ease_back((u - 0.45) / 0.3)
        if k > 0: pill(d, 420, 790, 440, 110, "1995 · CG", 66, k=k)
        paste_crow(img, s(880), s(850) + bob, s(190), gt, angle=tilt * 0.5, flip=True)
    elif kind == "bilheteria":
        starfield(d, gt, 14, 900, seed=9)
        for i in range(7):
            ph = (gt * 0.3 + i * 0.143) % 1
            coin(d, 300 + i * 110 + 30 * math.sin(i * 2.1), 860 + 25 * math.sin(gt * 2 + i), 30)
        g = ease_out(min(1, u / 0.6)); base = 680
        for i, (lab, hh, col) in enumerate([("CUSTO", 120, (150, 190, 255)), ("BILHETERIA", 480, GREEN)]):
            x = 340 + i * 400
            d.rounded_rectangle((s(x - 110), s(base - hh * g), s(x + 110), s(base)), radius=s(14), fill=col)
            ctext(d, s(x), s(base + 50), lab, s(44), WHITE)
            ctext(d, s(x), s(base - hh * g - 45), ["US$ 65 mi", "US$ 262,8 mi"][i], s(52), YELLOW)
        d.line([(s(120), s(base)), (s(960), s(base))], fill=WHITE, width=int(s(6)))
        paste_crow(img, s(110), s(880) + bob, s(150), gt, angle=tilt * 0.5)
    elif kind == "videogame":
        starfield(d, gt, 12, 900, seed=11)
        k1 = ease_out(min(1, u / 0.3))
        board(d, 250, 330, max(80, 280 * k1), gt)
        ar = ease_out((u - 0.2) / 0.25)
        if ar > 0:
            d.line([(s(430), s(330)), (s(430 + 150 * ar), s(330))], fill=YELLOW, width=int(s(18)))
            if ar > 0.9: d.polygon(P([(590, 290), (650, 330), (590, 370)]), fill=YELLOW)
        k2 = ease_back((u - 0.35) / 0.3)
        if k2 > 0: controller(d, 840, 320, 0.75 * k2, gt)
        k = ease_back((u - 0.5) / 0.3)
        if k > 0: pill(d, 540, 680, 560, 120, "US$ 962 MI", 76, bg=GREEN, k=k)
        paste_crow(img, s(180), s(880) + bob, s(180), gt, angle=tilt * 0.5)
    elif kind == "continua":
        starfield(d, gt, 14, 900, seed=13)
        screen(d, 430, 380, 520, 230, gt, "espaco")
        clapper(d, 830, 600, 0.7, gt)
        k = ease_back((u - 0.3) / 0.3)
        if k > 0: pill(d, 400, 650, 500, 110, "US$ 800 MI+", 68, k=k)
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0: pill(d, 400, 790, 520, 90, "gravações: nov/2025", 44, bg=BLUE, fg=WHITE, k=k2)
        paste_crow(img, s(900), s(880) + bob, s(170), gt, angle=tilt * 0.5, flip=True)
    elif kind == "natal":
        starfield(d, gt, 16, 900, seed=17)
        k1 = ease_out(min(1, u / 0.3))
        calendar(d, 260, 330, 300 * k1 + 1, 300 * k1 + 1, "DEZ", "11", cross=u > 0.3)
        ar = ease_out((u - 0.3) / 0.2)
        if ar > 0:
            d.line([(s(430), s(340)), (s(430 + 110 * ar), s(340))], fill=YELLOW, width=int(s(16)))
        k2 = ease_back((u - 0.4) / 0.3)
        if k2 > 0: calendar(d, 690, 330, 300 * k2 + 1, 300 * k2 + 1, "DEZ", "25", col=GREEN)
        xmas_tree(d, 940, 640, 0.55, gt)
        k = ease_back((u - 0.55) / 0.3)
        if k > 0: pill(d, 470, 760, 600, 110, "NATAL NOS EUA", 62, k=k)
        paste_crow(img, s(130), s(880) + bob, s(150), gt, angle=tilt * 0.5)
    return img.resize((W, LH), Image.LANCZOS)
L.illustration = C.illustration = E.illustration = Dn.illustration = illustration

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
