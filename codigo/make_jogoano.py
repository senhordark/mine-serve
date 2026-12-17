"""GTA VI é o Jogo do Ano (The Game Awards, 10/12/2026). Baseado em make_dunesday.py.
Ilustrações genéricas e originais (controle de videogame, troféu, gráfico, tela com play, calendário) —
sem personagens, logos, capas ou imagens do jogo. O nome aparece só escrito."""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
import make_dunesday as DN
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp
from make_rubin import pill, starfield, s
from make_dunesday import trophy, P, GOLD, GREEN, RED, PINK, BLUE, DARK

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="GTA 6 é o Jogo do Ano!",
         body="6 curiosidades sobre o jogo que todo mundo tá falando"),
    dict(kind="premios", dur=5.0, label="FATO 01 / 06", title="8 troféus numa noite",
         body="No The Game Awards (10/12), levou 8 de 9 prêmios, incluindo Jogo do Ano."),
    dict(kind="vendas", dur=5.0, label="FATO 02 / 06", title="US$ 3,79 bilhões em 1 dia",
         body="O maior lançamento de entretenimento da história, segundo a Take-Two."),
    dict(kind="compara", dur=5.0, label="FATO 03 / 06", title="Mais de 4x o GTA 5",
         body="O GTA 5 fez US$ 815 milhões no 1º dia, em 2013."),
    dict(kind="trailer", dur=5.0, label="FATO 04 / 06", title="Trailer recordista",
         body="Em 2023, o 1º trailer passou de 80 milhões de views em menos de 1 dia."),
    dict(kind="anos", dur=5.0, label="FATO 05 / 06", title="13 anos de espera",
         body="O GTA 5 saiu em setembro de 2013. O 6 chegou em novembro de 2026."),
    dict(kind="adiado", dur=5.0, label="FATO 06 / 06", title="Adiado 2 vezes",
         body="Era pra 2025, depois maio de 2026. Saiu em 19/11/2026."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual curiosidade te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = DN.SCENES = SCENES


def controller(d, cx, cy, sc, gt):
    body = (60, 60, 80); hi = (90, 90, 115)
    for sgn in (-1, 1):
        d.ellipse((s(cx + sgn * 150 * sc - 95 * sc), s(cy - 40 * sc), s(cx + sgn * 150 * sc + 95 * sc), s(cy + 170 * sc)), fill=body)
    d.rounded_rectangle((s(cx - 230 * sc), s(cy - 110 * sc), s(cx + 230 * sc), s(cy + 90 * sc)), radius=s(90 * sc), fill=body)
    d.rounded_rectangle((s(cx - 210 * sc), s(cy - 100 * sc), s(cx + 210 * sc), s(cy - 70 * sc)), radius=s(15 * sc), fill=hi)
    # direcional
    dx, dy = cx - 140 * sc, cy - 10 * sc
    d.rectangle((s(dx - 18 * sc), s(dy - 55 * sc), s(dx + 18 * sc), s(dy + 55 * sc)), fill=(30, 30, 40))
    d.rectangle((s(dx - 55 * sc), s(dy - 18 * sc), s(dx + 55 * sc), s(dy + 18 * sc)), fill=(30, 30, 40))
    # botões
    bx, by = cx + 140 * sc, cy - 10 * sc
    cols = [GREEN, RED, BLUE, GOLD]
    for i, (ox, oy) in enumerate([(0, 45), (45, 0), (-45, 0), (0, -45)]):
        pulse = 1 + 0.15 * max(0, math.sin(gt * 5 - i * 1.5))
        r = 22 * sc * pulse
        d.ellipse((s(bx + ox * sc - r), s(by + oy * sc - r), s(bx + ox * sc + r), s(by + oy * sc + r)), fill=cols[i])
    # alavancas
    for sgn in (-1, 1):
        x, y = cx + sgn * 65 * sc, cy + 60 * sc
        d.ellipse((s(x - 38 * sc), s(y - 38 * sc), s(x + 38 * sc), s(y + 38 * sc)), fill=(25, 25, 35))
        d.ellipse((s(x - 26 * sc), s(y - 26 * sc), s(x + 26 * sc), s(y + 26 * sc)), fill=(70, 70, 90))


def calendar(d, cx, cy, w, h, top, big, col=RED, cross=False, check=False):
    d.rounded_rectangle((s(cx - w / 2), s(cy - h / 2), s(cx + w / 2), s(cy + h / 2)), radius=s(18), fill=WHITE)
    d.rounded_rectangle((s(cx - w / 2), s(cy - h / 2), s(cx + w / 2), s(cy - h / 2 + 70)), radius=s(18), fill=col)
    d.rectangle((s(cx - w / 2), s(cy - h / 2 + 40), s(cx + w / 2), s(cy - h / 2 + 70)), fill=col)
    ctext(d, s(cx), s(cy - h / 2 + 36), top, s(40), WHITE)
    ctext(d, s(cx), s(cy + 30), big, s(int(min(90, w * 0.32))), DARK)
    if cross:
        d.line([(s(cx - w / 2 + 20), s(cy - h / 2 + 90)), (s(cx + w / 2 - 20), s(cy + h / 2 - 20))], fill=(230, 50, 60), width=int(s(16)))
        d.line([(s(cx + w / 2 - 20), s(cy - h / 2 + 90)), (s(cx - w / 2 + 20), s(cy + h / 2 - 20))], fill=(230, 50, 60), width=int(s(16)))
    if check:
        d.line([(s(cx - 60), s(cy + h / 2 + 30)), (s(cx - 15), s(cy + h / 2 + 75)), (s(cx + 70), s(cy + h / 2 - 10))], fill=GREEN, width=int(s(20)))


def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        starfield(d, gt, 26, 900)
        controller(d, 560, 300, 1.15, gt)
        trophy(d, 840, 760, 0.75, gt)
        paste_crow(img, s(300), s(800) + bob, s(400), gt, angle=tilt)
        for i, (sx, sy, r) in enumerate([(120, 120, 22), (980, 110, 16), (1010, 560, 18)]):
            kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
            star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))
    elif kind == "premios":
        starfield(d, gt, 14, 900, seed=5)
        trophy(d, 540, 400, 1.0 * ease_out(min(1, u / 0.35)) + 0.01, gt)
        for i in range(9):
            k = ease_back((u - 0.2 - i * 0.04) / 0.2)
            if k <= 0: continue
            x = 140 + i * 100; y = 680
            col = (255, 214, 102, 255) if i < 8 else (120, 110, 150, 255)
            star(d, s(x), s(y), s(38) * min(1.1, k), col)
        k2 = ease_back((u - 0.6) / 0.3)
        if k2 > 0: pill(d, 540, 800, 420, 110, "8 DE 9", 70, k=k2)
        paste_crow(img, s(900), s(330) + bob, s(190), gt, angle=tilt * 0.5, flip=True)
    elif kind == "vendas":
        starfield(d, gt, 14, 900, seed=9)
        for i in range(7):
            ph = (gt * 0.6 + i * 0.15) % 1
            x = 180 + i * 120 + 30 * math.sin(i * 2.3)
            y = 120 + ph * 520
            d.ellipse((s(x - 42), s(y - 42), s(x + 42), s(y + 42)), fill=GOLD, outline=(200, 140, 30), width=int(s(5)))
            ctext(d, s(x), s(y), "$", s(50), (150, 90, 20))
        k = ease_back((u - 0.25) / 0.3)
        if k > 0: pill(d, 540, 720, 600, 130, "US$ 3,79 BI", 76, k=k)
        controller(d, 540, 430, 0.55, gt)
        paste_crow(img, s(170), s(900) + bob, s(200), gt, angle=tilt * 0.5)
    elif kind == "compara":
        starfield(d, gt, 14, 900, seed=11)
        g = ease_out(min(1, u / 0.6)); base = 700
        for i, (hgt, col, lab, yr) in enumerate([(110, (150, 210, 255), "US$ 815 MI", "2013"), (500, GREEN, "US$ 3,79 BI", "2026")]):
            x = 330 + i * 360; hh = hgt * (g if i else min(1, u / 0.25))
            d.rounded_rectangle((s(x - 110), s(base - hh), s(x + 110), s(base)), radius=s(16), fill=col)
            ctext(d, s(x), s(base - hh - 45), lab, s(48), WHITE)
            ctext(d, s(x), s(base + 50), yr, s(48), (230, 220, 240))
        d.line([(s(150), s(base)), (s(900), s(base))], fill=WHITE, width=int(s(6)))
        k = ease_back((u - 0.5) / 0.3)
        if k > 0: pill(d, 330, 330, 260, 110, "4x+", 76, bg=BLUE, k=k)
        paste_crow(img, s(940), s(880) + bob, s(180), gt, angle=tilt * 0.5, flip=True)
    elif kind == "trailer":
        starfield(d, gt, 10, 900, seed=13)
        x0, y0, x1, y1 = 170, 130, 910, 560
        d.rounded_rectangle((s(x0 - 16), s(y0 - 16), s(x1 + 16), s(y1 + 16)), radius=s(26), fill=(20, 12, 35))
        for i in range(10):
            t = i / 9
            d.rectangle((s(x0), s(y0 + t * (y1 - y0) * 0.9), s(x1), s(y0 + (t + 0.12) * (y1 - y0) * 0.9)), fill=lerp((255, 120, 170), (120, 90, 220), t))
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 - 20
        r = 85 * (1 + 0.06 * math.sin(gt * 4))
        d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), fill=(255, 255, 255, 230))
        d.polygon(P([(cx - 25, cy - 40), (cx - 25, cy + 40), (cx + 45, cy)]), fill=(200, 50, 80))
        d.rectangle((s(x0 + 30), s(y1 - 40), s(x1 - 30), s(y1 - 28)), fill=(255, 255, 255, 90))
        d.rectangle((s(x0 + 30), s(y1 - 40), s(x0 + 30 + (x1 - x0 - 60) * min(1, u)), s(y1 - 28)), fill=RED)
        n = int(80 * ease_out(min(1, u / 0.7)))
        pill(d, 540, 700, 560, 120, f"{n} MI+ views", 64, k=1)
        paste_crow(img, s(170), s(900) + bob, s(190), gt, angle=tilt * 0.5)
    elif kind == "anos":
        starfield(d, gt, 14, 900, seed=15)
        k1 = ease_back((u - 0.05) / 0.3); k2 = ease_back((u - 0.35) / 0.3)
        if k1 > 0: calendar(d, 280, 380, 300 * min(1, k1), 320 * min(1, k1), "SET", "2013", col=BLUE)
        if k2 > 0: calendar(d, 800, 380, 300 * min(1, k2), 320 * min(1, k2), "NOV", "2026", col=RED)
        g = ease_out(min(1, max(0, (u - 0.2) / 0.3)))
        if g > 0:
            d.line([(s(450), s(380)), (s(450 + 180 * g), s(380))], fill=GOLD, width=int(s(14)))
            if g > 0.95: d.polygon(P([(640, 350), (640, 410), (675, 380)]), fill=GOLD)
        k3 = ease_back((u - 0.55) / 0.3)
        if k3 > 0: pill(d, 540, 720, 420, 120, "13 ANOS", 72, k=k3)
        paste_crow(img, s(920), s(900) + bob, s(180), gt, angle=tilt * 0.5, flip=True)
    elif kind == "adiado":
        starfield(d, gt, 14, 900, seed=17)
        items = [(200, "OUTONO", "2025", (130, 130, 160), True, False),
                 (540, "MAIO", "2026", (130, 130, 160), True, False),
                 (880, "NOV", "19", GREEN, False, True)]
        for i, (x, top, big, col, cr, ck) in enumerate(items):
            k = ease_back((u - 0.05 - i * 0.18) / 0.25)
            if k <= 0: continue
            calendar(d, x, 360, 260 * min(1, k), 290 * min(1, k), top, big, col=col,
                     cross=cr and u > 0.2 + i * 0.18, check=ck and u > 0.65)
        k3 = ease_back((u - 0.55) / 0.3)
        if k3 > 0: pill(d, 540, 680, 520, 110, "2 ADIAMENTOS", 62, k=k3)
        paste_crow(img, s(170), s(900) + bob, s(190), gt, angle=tilt * 0.5)
    return img.resize((W, LH), Image.LANCZOS)
L.illustration = C.illustration = E.illustration = DN.illustration = illustration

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
