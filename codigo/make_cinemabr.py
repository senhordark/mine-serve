"""Cinema no Brasil bate recorde de bilheteria em 2026 (30/12/2026). Baseado em make_bilheterias.py.
Ilustrações genéricas e originais (tela de cinema, pipoca, ingressos, moedas, gráficos, poltronas, troféu,
termômetro de preço) — sem personagens, logos, pôsteres ou cenas. Nomes só escritos."""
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
from make_dunesday import screen, popcorn, clapper, trophy, ticket, P, RED, GOLD, GREEN, PINK, BLUE, DARK
from make_recorde import coin
from make_bilheterias import bars

SCENES = [
    dict(kind="hook", dur=4.0, label="TODO MUNDO TÁ FALANDO", title="Recorde histórico no cinema do Brasil!",
         body="6 curiosidades sobre a maior bilheteria da história do país"),
    dict(kind="tresbi", dur=5.0, label="FATO 01 / 06", title="Mais de R$ 3 bilhões",
         body="Pela 1ª vez, a venda de ingressos no Brasil passou de R$ 3 bi em um só ano."),
    dict(kind="anterior", dur=5.0, label="FATO 02 / 06", title="Recorde anterior: 2019",
         body="Eram R$ 2,8 bilhões. Em 2026, a arrecadação cresceu cerca de 30% sobre 2025."),
    dict(kind="publico", dur=5.0, label="FATO 03 / 06", title="Recorde de dinheiro, não de público",
         body="Foram mais de 130 milhões de espectadores. Em 2016 foram 184 milhões!"),
    dict(kind="preco", dur=5.0, label="FATO 04 / 06", title="Ingresso mais caro",
         body="Inflação, salas VIP e telas gigantes como o IMAX fizeram o preço médio subir."),
    dict(kind="campeao", dur=5.0, label="FATO 05 / 06", title="Campeão: R$ 416 milhões",
         body="Homem-Aranha: Um Novo Dia foi o filme mais visto, com cerca de 19 milhões de pessoas."),
    dict(kind="nacional", dur=5.0, label="FATO 06 / 06", title="O brasileiro campeão",
         body="A comédia Minha Melhor Amiga levou mais de 6 milhões de pessoas e fez quase R$ 110 milhões."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual curiosidade te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = Dn.SCENES = SCENES

BR_G, BR_Y = (0, 156, 59), (255, 223, 0)


def seats(d, y, n, col, gt, filled=1.0, x0=120, gap=105):
    for i in range(n):
        x = x0 + i * gap
        on = i < round(n * filled)
        c = col if on else (90, 60, 120)
        d.rounded_rectangle((s(x - 40), s(y - 60), s(x + 40), s(y + 10)), radius=s(14), fill=c)
        d.rounded_rectangle((s(x - 48), s(y), s(x + 48), s(y + 40)), radius=s(10), fill=tuple(max(0, v - 40) for v in c))
        if on:
            hb = 4 * math.sin(gt * 3 + i)
            d.ellipse((s(x - 22), s(y - 115 + hb), s(x + 22), s(y - 71 + hb)), fill=(250, 220, 190))


def flag_ticket(d, cx, cy, sc):
    w, h = 360 * sc, 220 * sc
    d.rounded_rectangle((s(cx - w / 2), s(cy - h / 2), s(cx + w / 2), s(cy + h / 2)), radius=s(18), fill=BR_G)
    d.polygon(P([(cx - w * 0.38, cy), (cx, cy - h * 0.4), (cx + w * 0.38, cy), (cx, cy + h * 0.4)]), fill=BR_Y)
    d.ellipse((s(cx - h * 0.25), s(cy - h * 0.25), s(cx + h * 0.25), s(cy + h * 0.25)), fill=(0, 39, 118))
    for sgn in (-1, 1):
        x = cx + sgn * w / 2
        d.ellipse((s(x - 22), s(cy - 22), s(x + 22), s(cy + 22)), fill=(60, 30, 100))


def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        starfield(d, gt, 20, 900)
        screen(d, 560, 330, 620, 330, gt, "espaco")
        popcorn(d, 870, 780, 0.6, gt)
        flag_ticket(d, 590, 720, 0.6)
        paste_crow(img, s(220), s(800) + bob, s(340), gt, angle=tilt)
        for i, (sx, sy, r) in enumerate([(120, 120, 22), (960, 110, 16), (520, 60, 18)]):
            kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
            star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))
    elif kind == "tresbi":
        starfield(d, gt, 14, 900, seed=5)
        for i in range(9):
            k = ease_out((u - i * 0.04) / 0.3)
            if k <= 0: continue
            x = 260 + (i % 3) * 110; y = 300 + (i // 3) * 30
            coin(d, x, 120 + (y - 120) * k, 48, "R$")
        k1 = ease_back((u - 0.2) / 0.3)
        if k1 > 0: flag_ticket(d, 780, 330, 0.9 * k1 + 0.01)
        k2 = ease_back((u - 0.4) / 0.3)
        if k2 > 0: pill(d, 540, 640, 640, 130, "R$ 3 BI+", 90, bg=GREEN, k=k2)
        k3 = ease_back((u - 0.55) / 0.3)
        if k3 > 0: pill(d, 540, 790, 600, 90, "1ª vez na história", 50, bg=BLUE, fg=WHITE, k=k3)
        paste_crow(img, s(140), s(880) + bob, s(150), gt, angle=tilt * 0.5)
    elif kind == "anterior":
        starfield(d, gt, 12, 900, seed=9)
        g = ease_out(min(1, u / 0.6))
        bars(d, 720, [("2019", 450, (150, 190, 255), "R$ 2,8 bi"), ("2026", 500, GREEN, "R$ 3 bi+")], g)
        k = ease_back((u - 0.55) / 0.3)
        if k > 0: pill(d, 540, 885, 600, 100, "+30% sobre 2025", 50, bg=YELLOW, k=k)
        paste_crow(img, s(110), s(880) + bob, s(140), gt, angle=tilt * 0.5)
    elif kind == "publico":
        starfield(d, gt, 12, 900, seed=11)
        ctext(d, s(540), s(110), "2016", s(56), YELLOW)
        seats(d, 300, 9, (200, 50, 70), gt, 1.0)
        ctext(d, s(540), s(390), "184 milhões", s(52), WHITE)
        ctext(d, s(540), s(500), "2026", s(56), YELLOW)
        k = ease_out(min(1, u / 0.6))
        seats(d, 690, 9, (200, 50, 70), gt, 0.71 * k)
        ctext(d, s(540), s(780), "130+ milhões", s(52), WHITE)
        paste_crow(img, s(960), s(560) + bob, s(110), gt, angle=tilt * 0.5, flip=True)
    elif kind == "preco":
        starfield(d, gt, 12, 900, seed=13)
        k1 = ease_back(min(1, u / 0.3))
        ticket(d, 300, 330, 300 * k1 + 1, 200 * k1 + 1, PINK, "R$", "")
        g = ease_out((u - 0.15) / 0.5)
        if g > 0:
            ax = 620
            d.line([(s(ax), s(470)), (s(ax + 120 + 230 * g), s(470 - 260 * g))], fill=GREEN, width=int(s(18)))
            if g > 0.9: d.polygon(P([(ax + 350 - 30, 210 - 20), (ax + 380, 180), (ax + 360, 240)]), fill=GREEN)
        k2 = ease_back((u - 0.35) / 0.3)
        if k2 > 0:
            # poltrona de luxo genérica
            cx, cy = 300, 720
            d.rounded_rectangle((s(cx - 120 * k2), s(cy - 140 * k2), s(cx + 120 * k2), s(cy + 40 * k2)), radius=s(40 * k2), fill=(150, 40, 60))
            d.rounded_rectangle((s(cx - 150 * k2), s(cy + 10 * k2), s(cx + 150 * k2), s(cy + 90 * k2)), radius=s(30 * k2), fill=(120, 30, 50))
            star(d, s(cx), s(cy - 60 * k2), s(30) * k2, (255, 220, 100, 255))
        k3 = ease_back((u - 0.5) / 0.3)
        if k3 > 0: screen(d, 780, 700, 420 * k3 + 1, 240 * k3 + 1, gt, "espaco")
        paste_crow(img, s(110), s(900) + bob, s(110), gt, angle=tilt * 0.5)
    elif kind == "campeao":
        starfield(d, gt, 14, 900, seed=7)
        k1 = ease_back(min(1, u / 0.35))
        trophy(d, 540, 420, 1.0 * k1 + 0.01, gt)
        k = ease_back((u - 0.35) / 0.3)
        if k > 0: pill(d, 540, 700, 600, 120, "R$ 416 MI", 80, k=k)
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0: pill(d, 540, 830, 600, 90, "~19 milhões de pessoas", 46, bg=BLUE, fg=WHITE, k=k2)
        paste_crow(img, s(930), s(880) + bob, s(160), gt, angle=tilt * 0.5, flip=True)
    elif kind == "nacional":
        starfield(d, gt, 14, 900, seed=17)
        k1 = ease_back(min(1, u / 0.3))
        flag_ticket(d, 320, 320, 1.0 * k1 + 0.01)
        k2 = ease_back((u - 0.15) / 0.3)
        if k2 > 0: clapper(d, 780, 360, 0.9 * k2 + 0.01, gt)
        k = ease_back((u - 0.35) / 0.3)
        if k > 0: pill(d, 540, 640, 620, 120, "6 MILHÕES+", 78, bg=GREEN, k=k)
        k3 = ease_back((u - 0.5) / 0.3)
        if k3 > 0: pill(d, 540, 790, 600, 90, "quase R$ 110 mi", 50, bg=BLUE, fg=WHITE, k=k3)
        paste_crow(img, s(950), s(890) + bob, s(130), gt, angle=tilt * 0.5, flip=True)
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
