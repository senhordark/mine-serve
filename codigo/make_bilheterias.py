"""2026, o ano dos recordes de bilheteria (retrospectiva, 26/12/2026). Baseado em make_jumanji.py.
Ilustrações genéricas e originais (tela de cinema, pipoca, troféu, ingressos, moedas, gráficos, barco de vela
genérico, celular com play, calendário) — sem personagens, logos, pôsteres ou cenas. Nomes só escritos."""
import math, sys, os
from PIL import Image, ImageDraw
import make_dunesday as Dn
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp
from make_rubin import pill, starfield, s, phone
from make_dunesday import screen, popcorn, clapper, trophy, ticket, P, RED, GOLD, GREEN, PINK, BLUE, DARK
from make_jogoano import controller, calendar
from make_recorde import coin

SCENES = [
    dict(kind="hook", dur=4.0, label="TODO MUNDO TÁ FALANDO", title="2026: o ano dos recordes no cinema!",
         body="6 fatos sobre as maiores bilheterias do ano"),
    dict(kind="bilhao", dur=5.0, label="FATO 01 / 06", title="5 filmes passaram de US$ 1 bi",
         body="Homem-Aranha, A Odisseia, Toy Story 5, Michael e Super Mario Galaxy, que veio do videogame!"),
    dict(kind="campeao", dur=5.0, label="FATO 02 / 06", title="Campeão: ~US$ 2,5 bi",
         body="Homem-Aranha: Um Novo Dia estreou com US$ 927 milhões no mundo e passou de US$ 1 bi em 6 dias."),
    dict(kind="eua", dur=5.0, label="FATO 03 / 06", title="Recorde histórico nos EUA",
         body="Com US$ 936,8 milhões, passou Star Wars: O Despertar da Força (2015) no mercado americano."),
    dict(kind="odisseia", dur=5.0, label="FATO 04 / 06", title="A Odisseia: ~US$ 1,8 bi",
         body="Maior sucesso de Christopher Nolan: passou O Cavaleiro das Trevas Ressurge (US$ 1,085 bi)."),
    dict(kind="youtube", dur=5.0, label="FATO 05 / 06", title="Do YouTube para o cinema",
         body="Backrooms custou uns US$ 10 milhões, passou de US$ 400 milhões e virou recorde da A24."),
    dict(kind="fimdesemana", dur=5.0, label="FATO 06 / 06", title="O maior fim de semana da história",
         body="18 a 20/12: com Vingadores: Doutor Destino e Duna: Parte Três, os cinemas dos EUA fizeram ~US$ 462 mi."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual fato te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = Dn.SCENES = SCENES


def bars(d, base, items, g, x0=300, gap=400, scale=1.0):
    for i, (lab, hh, col, val) in enumerate(items):
        x = x0 + i * gap
        d.rounded_rectangle((s(x - 110), s(base - hh * g * scale), s(x + 110), s(base)), radius=s(14), fill=col)
        ctext(d, s(x), s(base + 45), lab, s(42), WHITE)
        ctext(d, s(x), s(base - hh * g * scale - 45), val, s(50), YELLOW)
    d.line([(s(100), s(base)), (s(980), s(base))], fill=WHITE, width=int(s(6)))


def boat(d, cx, cy, sc, gt):
    rock = math.sin(gt * 1.6) * 8
    d.polygon(P([(cx - 170 * sc, cy + rock), (cx + 170 * sc, cy - rock), (cx + 120 * sc, cy + 70 * sc), (cx - 120 * sc, cy + 70 * sc)]), fill=(140, 85, 45))
    d.rectangle((s(cx - 8 * sc), s(cy - 260 * sc), s(cx + 8 * sc), s(cy)), fill=(110, 70, 40))
    d.polygon(P([(cx + 12 * sc, cy - 250 * sc), (cx + 150 * sc + 10 * math.sin(gt * 2), cy - 140 * sc), (cx + 12 * sc, cy - 30 * sc)]), fill=(245, 240, 225))
    d.polygon(P([(cx - 12 * sc, cy - 220 * sc), (cx - 120 * sc, cy - 60 * sc), (cx - 12 * sc, cy - 40 * sc)]), fill=(230, 220, 200))


def waves(d, y, gt, col, amp=18, ph=0):
    pts = [(0, 900)]
    for j in range(31):
        x = 1080 * j / 30
        pts.append((x, y + amp * math.sin(j * 0.8 + gt * 1.5 + ph)))
    pts.append((1080, 900))
    d.polygon(P(pts), fill=col)


def play_button(d, cx, cy, r, col=RED):
    d.rounded_rectangle((s(cx - r * 1.4), s(cy - r), s(cx + r * 1.4), s(cy + r)), radius=s(r * 0.4), fill=col)
    d.polygon(P([(cx - r * 0.4, cy - r * 0.55), (cx + r * 0.6, cy), (cx - r * 0.4, cy + r * 0.55)]), fill=WHITE)


def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        starfield(d, gt, 20, 900)
        screen(d, 560, 330, 620, 330, gt, "espaco")
        popcorn(d, 870, 780, 0.6, gt)
        trophy(d, 600, 720, 0.55, gt)
        paste_crow(img, s(220), s(800) + bob, s(340), gt, angle=tilt)
        for i, (sx, sy, r) in enumerate([(120, 120, 22), (960, 110, 16), (520, 60, 18)]):
            kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
            star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))
    elif kind == "bilhao":
        starfield(d, gt, 14, 900, seed=5)
        cols = [RED, BLUE, GREEN, PINK, GOLD]
        for i in range(5):
            k = ease_back((u - i * 0.08) / 0.3)
            if k <= 0: continue
            x = 200 + i * 170; y = 330 + (i % 2) * 70
            ticket(d, x, y, 150 * k + 1, 210 * k + 1, cols[i], str(i + 1), "")
        k2 = ease_back((u - 0.45) / 0.3)
        if k2 > 0: pill(d, 400, 660, 520, 120, "US$ 1 BI+", 80, bg=GREEN, k=k2)
        k3 = ease_back((u - 0.55) / 0.3)
        if k3 > 0: controller(d, 820, 690, 0.6 * k3, gt)
        paste_crow(img, s(150), s(880) + bob, s(150), gt, angle=tilt * 0.5)
    elif kind == "campeao":
        starfield(d, gt, 14, 900, seed=7)
        k1 = ease_back(min(1, u / 0.35))
        trophy(d, 540, 420, 1.0 * k1 + 0.01, gt)
        k = ease_back((u - 0.35) / 0.3)
        if k > 0: pill(d, 540, 700, 560, 120, "US$ 2,5 BI", 80, k=k)
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0: pill(d, 540, 830, 560, 90, "estreia: US$ 927 mi", 46, bg=BLUE, fg=WHITE, k=k2)
        paste_crow(img, s(930), s(880) + bob, s(160), gt, angle=tilt * 0.5, flip=True)
    elif kind == "eua":
        starfield(d, gt, 12, 900, seed=9)
        g = ease_out(min(1, u / 0.6))
        bars(d, 700, [("2015", 470, (150, 190, 255), "US$ 936,7 mi"), ("2026", 500, GREEN, "US$ 936,8 mi")], g)
        k = ease_back((u - 0.55) / 0.3)
        if k > 0: star(d, s(960), s(560), s(50) * k, (255, 220, 100, 255))
        paste_crow(img, s(110), s(870) + bob, s(140), gt, angle=tilt * 0.5)
    elif kind == "odisseia":
        starfield(d, gt, 12, 500, seed=11)
        d.ellipse((s(800), s(90), s(920), s(210)), fill=(255, 235, 170))
        waves(d, 520, gt, (40, 90, 170), ph=1)
        boat(d, 470, 470, 0.9, gt)
        waves(d, 580, gt, (30, 70, 150), amp=22)
        k = ease_back((u - 0.35) / 0.3)
        if k > 0: pill(d, 540, 700, 520, 120, "US$ 1,8 BI", 80, k=k)
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0: pill(d, 540, 830, 620, 90, "recorde do diretor", 48, bg=BLUE, fg=WHITE, k=k2)
        paste_crow(img, s(940), s(880) + bob, s(150), gt, angle=tilt * 0.5, flip=True)
    elif kind == "youtube":
        starfield(d, gt, 12, 900, seed=13)
        k1 = ease_out(min(1, u / 0.3))
        phone(d, 220, 330, 0.4 + 1.2 * k1)
        if k1 > 0.6: play_button(d, 220, 330, 32)
        ar = ease_out((u - 0.2) / 0.25)
        if ar > 0:
            d.line([(s(330), s(330)), (s(330 + 150 * ar), s(330))], fill=YELLOW, width=int(s(16)))
            if ar > 0.9: d.polygon(P([(480, 295), (530, 330), (480, 365)]), fill=YELLOW)
        k2 = ease_back((u - 0.3) / 0.3)
        if k2 > 0: screen(d, 790, 330, 400 * k2 + 1, 240 * k2 + 1, gt, "espaco")
        g = ease_out((u - 0.4) / 0.4)
        if g > 0:
            base = 830
            for i, (lab, hh, col, val) in enumerate([("CUSTO", 25, (150, 190, 255), "US$ 10 mi"), ("BILHETERIA", 260, GREEN, "US$ 400 mi")]):
                x = 380 + i * 360
                d.rounded_rectangle((s(x - 100), s(base - hh * g), s(x + 100), s(base)), radius=s(12), fill=col)
                ctext(d, s(x), s(base + 40), lab, s(38), WHITE)
                ctext(d, s(x), s(base - hh * g - 40), val, s(44), YELLOW)
        paste_crow(img, s(110), s(880) + bob, s(130), gt, angle=tilt * 0.5)
    elif kind == "fimdesemana":
        starfield(d, gt, 16, 900, seed=17)
        k1 = ease_back(min(1, u / 0.3))
        calendar(d, 270, 320, 300 * k1 + 1, 300 * k1 + 1, "DEZ", "18-20", col=RED)
        k2 = ease_back((u - 0.2) / 0.3)
        if k2 > 0: popcorn(d, 760, 420, 0.8 * k2 + 0.01, gt)
        for i in range(6):
            coin(d, 300 + i * 100, 860 + 20 * math.sin(gt * 2 + i), 30)
        k = ease_back((u - 0.45) / 0.3)
        if k > 0: pill(d, 520, 680, 560, 120, "~US$ 462 MI", 78, bg=GREEN, k=k)
        paste_crow(img, s(950), s(870) + bob, s(140), gt, angle=tilt * 0.5, flip=True)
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
