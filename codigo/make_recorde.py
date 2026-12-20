"""Vingadores: Doutor Destino quebra recordes de bilheteria (estreia 17/12/2026 no Brasil, 18/12 nos EUA).
Baseado em make_dunesday.py (mesmo corvo, fundo roxo, 6 fatos). Ilustrações genéricas e originais com PIL
(tela de cinema, poltronas, moedas, ingresso, troféu, globo, gráfico) — sem personagens, logos ou pôsteres."""
import math, sys, os
from PIL import Image, ImageDraw
import make_dunesday as Dn
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp
from make_rubin import pill, starfield, s, DARKT
from make_dunesday import screen, ticket, popcorn, clapper, trophy, RED, GOLD, GREEN, PINK, BLUE, DARK

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="Recorde nos cinemas!",
         body="Vingadores: Doutor Destino estreou quebrando recordes"),
    dict(kind="publico", dur=5.0, label="FATO 01 / 06", title="1,58 milhão no 1º dia",
         body="Maior estreia da história dos cinemas no Brasil."),
    dict(kind="renda", dur=5.0, label="FATO 02 / 06", title="R$ 40,92 milhões",
         body="Nenhum filme tinha arrecadado tanto num dia de estreia no Brasil."),
    dict(kind="ranking", dur=5.0, label="FATO 03 / 06", title="Brasil em 5º lugar",
         body="Fora dos EUA, só China, Reino Unido, México e Índia renderam mais."),
    dict(kind="quinta", dur=5.0, label="FATO 04 / 06", title="US$ 70 mi+ na quinta",
         body="Só nas sessões de quinta à noite nos EUA, antes da estreia oficial."),
    dict(kind="sexta", dur=5.0, label="FATO 05 / 06", title="Maior dia de estreia",
         body="US$ 180 mi nos EUA, acima do recorde de Homem-Aranha: Um Novo Dia."),
    dict(kind="mundo", dur=5.0, label="FATO 06 / 06", title="US$ 500 mi+ no mundo",
         body="Já na sexta! E o fim de semana nos EUA deve ir a uns US$ 380 mi, recorde."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual curiosidade te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = Dn.SCENES = SCENES


def P(pts): return [(s(x), s(y)) for x, y in pts]


def seat(d, x, y, col, head=None):
    d.rounded_rectangle((s(x - 34), s(y - 40), s(x + 34), s(y + 30)), radius=s(12), fill=col)
    d.rounded_rectangle((s(x - 40), s(y + 10), s(x + 40), s(y + 38)), radius=s(8), fill=tuple(max(0, c - 40) for c in col))
    if head:
        d.ellipse((s(x - 22), s(y - 78), s(x + 22), s(y - 34)), fill=head)


def coin(d, x, y, r, sym="$"):
    d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=GOLD, outline=(200, 140, 30), width=int(s(5)))
    ctext(d, s(x), s(y), sym, s(r * 1.1), (150, 90, 20))


def globe(d, cx, cy, r, gt):
    d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), fill=(60, 140, 230), outline=WHITE, width=int(s(6)))
    for i in range(4):  # continentes genéricos (manchas que giram)
        a = gt * 0.5 + i * 1.6
        x = cx + math.sin(a) * r * 0.55
        if math.cos(a) < -0.2: continue
        y = cy + (i - 1.5) * r * 0.38
        rx = r * 0.28 * max(0.2, math.cos(a)); ry = r * 0.18
        d.ellipse((s(x - rx), s(y - ry), s(x + rx), s(y + ry)), fill=(100, 210, 120))
    for k in (-0.5, 0, 0.5):
        d.arc((s(cx - r), s(cy - r * (1 - abs(k)) ), s(cx + r), s(cy + r * (1 - abs(k)))), 0, 360, fill=(255, 255, 255, 70), width=int(s(3)))


def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        starfield(d, gt, 26, 900)
        screen(d, 540, 300, 640, 340, gt, "espaco")
        trophy(d, 830, 760, 0.6, gt)
        popcorn(d, 560, 800, 0.7, gt)
        paste_crow(img, s(230), s(800) + bob, s(380), gt, angle=tilt)
        for i, (sx, sy, r) in enumerate([(120, 120, 22), (960, 110, 16), (1010, 560, 18)]):
            kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
            star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))
    elif kind == "publico":
        starfield(d, gt, 10, 900, seed=5)
        screen(d, 540, 330, 520, 210, gt, "espaco")
        heads = [(250, 200, 160), (140, 90, 60), (90, 60, 40), (220, 170, 120), (180, 120, 80)]
        n = 0
        for r in range(3):
            for c in range(8):
                x = 145 + c * 113 + (55 if r % 2 else 0); y = 580 + r * 105
                if x > 1000: continue
                appear = ease_out((u - 0.05 - n * 0.012) / 0.15)
                seat(d, x, y, (200, 50, 70), heads[(r * 3 + c) % 5] if appear > 0.5 else None)
                n += 1
        k = ease_back((u - 0.4) / 0.3)
        if k > 0: pill(d, 540, 900, 520, 110, "1,58 MILHÃO", 70, k=k)
    elif kind == "renda":
        starfield(d, gt, 14, 900, seed=9)
        for i in range(7):
            ph = (gt * 0.5 + i * 0.143) % 1
            x = 140 + i * 135 + 30 * math.sin(i * 2.1)
            y = 80 + ph * 650
            coin(d, x, y, 44, "R$" if i % 2 else "$")
        k1 = ease_back((u - 0.1) / 0.3)
        if k1 > 0: ticket(d, 540, 430, 680 * min(1, k1), 240, (255, 230, 120), "R$ 40,92", "milhões em 1 dia")
        k = ease_back((u - 0.45) / 0.3)
        if k > 0: pill(d, 540, 700, 440, 110, "RECORDE", 70, bg=GREEN, k=k)
        paste_crow(img, s(880), s(900) + bob, s(200), gt, angle=tilt * 0.5, flip=True)
    elif kind == "ranking":
        starfield(d, gt, 12, 900, seed=11)
        g = ease_out(min(1, u / 0.6))
        base = 740
        data = [("CHN", 470), ("RU", 330), ("MÉX", 260), ("ÍND", 240), ("BRA", 200)]
        for i, (lab, hgt) in enumerate(data):
            x = 170 + i * 185
            hh = hgt * g
            col = GREEN if lab == "BRA" else (150, 190, 255)
            d.rounded_rectangle((s(x - 65), s(base - hh), s(x + 65), s(base)), radius=s(12), fill=col)
            ctext(d, s(x), s(base + 48), lab, s(44), WHITE)
            ctext(d, s(x), s(base - hh - 40), f"{i + 1}º", s(46), YELLOW if lab == "BRA" else WHITE)
        d.line([(s(80), s(base)), (s(1000), s(base))], fill=WHITE, width=int(s(6)))
        k = ease_back((u - 0.45) / 0.3)
        if k > 0: pill(d, 400, 170, 440, 110, "TOP 5", 72, k=k)
        paste_crow(img, s(880), s(230) + bob, s(170), gt, angle=tilt * 0.5, flip=True)
    elif kind == "quinta":
        starfield(d, gt, 30, 900, seed=13)
        d.ellipse((s(800), s(90), s(960), s(250)), fill=(250, 245, 210))
        d.ellipse((s(850), s(70), s(1000), s(220)), fill=(45, 25, 80))
        screen(d, 460, 380, 560, 280, gt, "espaco")
        clapper(d, 820, 640, 0.75, gt)
        k = ease_back((u - 0.4) / 0.3)
        if k > 0: pill(d, 420, 700, 520, 120, "US$ 70 MI+", 72, k=k)
        paste_crow(img, s(200), s(900) + bob, s(190), gt, angle=tilt * 0.5)
    elif kind == "sexta":
        starfield(d, gt, 16, 900, seed=17)
        trophy(d, 540, 400, 1.0 * ease_out(min(1, u / 0.35)) + 0.01, gt)
        k = ease_back((u - 0.35) / 0.3)
        if k > 0: pill(d, 540, 680, 520, 120, "US$ 180 MI", 72, k=k)
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0: pill(d, 540, 820, 500, 90, "antes: US$ 169,8 mi", 46, bg=BLUE, k=k2)
        paste_crow(img, s(170), s(880) + bob, s(200), gt, angle=tilt * 0.5)
    elif kind == "mundo":
        starfield(d, gt, 18, 900, seed=19)
        globe(d, 380, 380, 230 * ease_out(min(1, u / 0.35)) + 1, gt)
        for i in range(4):
            ph = (gt * 0.6 + i * 0.25) % 1
            a = ph * 2 * math.pi
            coin(d, 380 + math.cos(a) * 300, 380 + math.sin(a) * 120, 36)
        k = ease_back((u - 0.35) / 0.3)
        if k > 0: pill(d, 400, 720, 520, 120, "US$ 500 MI+", 70, k=k)
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0: pill(d, 400, 860, 520, 90, "EUA: ~US$ 380 mi", 50, bg=GREEN, k=k2)
        paste_crow(img, s(880), s(820) + bob, s(210), gt, angle=tilt * 0.5, flip=True)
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
