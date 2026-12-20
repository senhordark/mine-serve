"""Path of Exile 2 sai do acesso antecipado de graça e quase bate 1 milhão de jogadores (11-14/12/2026).
Base: make_jogoano.py. Ilustrações genéricas e originais (controle, pessoas, gráfico, etiqueta de preço,
calendário, mapa, HD) — sem personagens, logos, capas ou imagens do jogo. O nome aparece só escrito."""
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
from make_dunesday import trophy, P, GOLD, GREEN, RED, PINK, BLUE, DARK
from make_jogoano import controller, calendar

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="Path of Exile 2 ficou de graça!",
         body="6 curiosidades sobre o jogo que quase bateu 1 milhão de jogadores"),
    dict(kind="pessoas", dur=5.0, label="FATO 01 / 06", title="958 mil ao mesmo tempo",
         body="Jogadores simultâneos somando PC, PS5 e Xbox."),
    dict(kind="recorde", dur=5.0, label="FATO 02 / 06", title="Recorde na Steam",
         body="682.105 jogadores simultâneos, acima dos 578.569 de dezembro de 2024."),
    dict(kind="gratis", dur=5.0, label="FATO 03 / 06", title="Agora é grátis",
         body="No acesso antecipado era pago (US$ 30). A versão 1.0 é free-to-play."),
    dict(kind="anos", dur=5.0, label="FATO 04 / 06", title="2 anos em teste",
         body="Acesso antecipado desde 6/12/2024. A versão 1.0 saiu em 11/12/2026."),
    dict(kind="mapa", dur=5.0, label="FATO 05 / 06", title="24 áreas e 18 chefões",
         body="Os atos 5 e 6 chegaram e completaram a campanha de 6 atos."),
    dict(kind="hd", dur=5.0, label="FATO 06 / 06", title="Cerca de 150 GB",
         body="É o espaço que o jogo pede para instalar. Um gigante!"),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual curiosidade te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = DN.SCENES = JG.SCENES = SCENES


def person(d, x, y, r, col):
    d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=col)
    d.pieslice((s(x - r * 1.7), s(y + r * 1.1), s(x + r * 1.7), s(y + r * 4.2)), 180, 360, fill=col)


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
    elif kind == "pessoas":
        starfield(d, gt, 14, 900, seed=5)
        cols = [(150, 210, 255), (255, 170, 200), (255, 214, 102), (140, 230, 170), (200, 170, 255)]
        n = int(48 * ease_out(min(1, u / 0.6)))
        for i in range(n):
            row, col = divmod(i, 8)
            x = 150 + col * 110 + (55 if row % 2 else 0); y = 170 + row * 90
            person(d, x, y + 4 * math.sin(gt * 4 + i), 20, cols[i % 5])
        k = ease_back((u - 0.4) / 0.3)
        if k > 0: pill(d, 540, 760, 520, 130, "958 MIL", 80, k=k)
        paste_crow(img, s(930), s(900) + bob, s(180), gt, angle=tilt * 0.5, flip=True)
    elif kind == "recorde":
        starfield(d, gt, 14, 900, seed=11)
        g = ease_out(min(1, u / 0.6)); base = 620
        for i, (hgt, col, lab, yr) in enumerate([(360, (150, 210, 255), "578.569", "2024"), (430, GREEN, "682.105", "2026")]):
            x = 330 + i * 360; hh = hgt * (g if i else min(1, u / 0.25))
            d.rounded_rectangle((s(x - 110), s(base - hh), s(x + 110), s(base)), radius=s(16), fill=col)
            ctext(d, s(x), s(base - hh - 45), lab, s(52), WHITE)
            ctext(d, s(x), s(base + 50), yr, s(48), (230, 220, 240))
        d.line([(s(150), s(base)), (s(900), s(base))], fill=WHITE, width=int(s(6)))
        k = ease_back((u - 0.55) / 0.3)
        if k > 0: pill(d, 540, 840, 560, 110, "NOVO RECORDE", 60, bg=BLUE, k=k)
        paste_crow(img, s(950), s(880) + bob, s(170), gt, angle=tilt * 0.5, flip=True)
    elif kind == "gratis":
        starfield(d, gt, 14, 900, seed=9)
        cx, cy = 520, 340; sw = math.sin(gt * 1.5) * 4
        pts = [(cx - 230, cy - 120), (cx + 150, cy - 120), (cx + 250, cy), (cx + 150, cy + 120), (cx - 230, cy + 120)]
        d.polygon(P(pts), fill=(255, 214, 102))
        d.ellipse((s(cx + 120), s(cy - 22), s(cx + 164), s(cy + 22)), fill=(60, 30, 90))
        ctext(d, s(cx - 30), s(cy), "US$ 30", s(80), (90, 50, 20))
        if u > 0.3:
            g = ease_out(min(1, (u - 0.3) / 0.2))
            d.line([(s(cx - 240), s(cy + 100)), (s(cx - 240 + 480 * g), s(cy + 100 - 200 * g))], fill=(230, 50, 60), width=int(s(22)))
        k = ease_back((u - 0.5) / 0.3)
        if k > 0: pill(d, 540, 680, 480, 140, "GRÁTIS", 96, bg=GREEN, k=k)
        controller(d, 300, 880, 0.4, gt)
        paste_crow(img, s(880), s(890) + bob, s(190), gt, angle=tilt * 0.5, flip=True)
    elif kind == "anos":
        starfield(d, gt, 14, 900, seed=15)
        k1 = ease_back((u - 0.05) / 0.3); k2 = ease_back((u - 0.35) / 0.3)
        if k1 > 0: calendar(d, 280, 380, 300 * min(1, k1), 320 * min(1, k1), "DEZ", "2024", col=BLUE)
        if k2 > 0: calendar(d, 800, 380, 300 * min(1, k2), 320 * min(1, k2), "DEZ", "2026", col=RED)
        g = ease_out(min(1, max(0, (u - 0.2) / 0.3)))
        if g > 0:
            d.line([(s(450), s(380)), (s(450 + 180 * g), s(380))], fill=GOLD, width=int(s(14)))
            if g > 0.95: d.polygon(P([(640, 350), (640, 410), (675, 380)]), fill=GOLD)
        k3 = ease_back((u - 0.55) / 0.3)
        if k3 > 0: pill(d, 540, 720, 420, 120, "2 ANOS", 72, k=k3)
        paste_crow(img, s(920), s(900) + bob, s(180), gt, angle=tilt * 0.5, flip=True)
    elif kind == "mapa":
        starfield(d, gt, 10, 900, seed=13)
        x0, y0, x1, y1 = 140, 90, 940, 600
        d.rounded_rectangle((s(x0), s(y0), s(x1), s(y1)), radius=s(30), fill=(225, 200, 150), outline=(140, 100, 60), width=int(s(10)))
        n = int(24 * ease_out(min(1, u / 0.5)))
        for i in range(n):
            r_, c_ = divmod(i, 6)
            x = x0 + 90 + c_ * 125 + (30 if r_ % 2 else 0); y = y0 + 80 + r_ * 115
            d.ellipse((s(x - 26), s(y - 26), s(x + 26), s(y + 26)), fill=(80, 150, 90), outline=(40, 80, 50), width=int(s(4)))
        m = int(18 * ease_out(max(0, min(1, (u - 0.35) / 0.4))))
        for i in range(m):
            x = 120 + (i % 9) * 105; y = 690 + (i // 9) * 75
            d.ellipse((s(x - 28), s(y - 24), s(x + 28), s(y + 28)), fill=(200, 60, 90))
            d.polygon(P([(x - 24, y - 12), (x - 34, y - 44), (x - 8, y - 20)]), fill=(240, 230, 220))
            d.polygon(P([(x + 24, y - 12), (x + 34, y - 44), (x + 8, y - 20)]), fill=(240, 230, 220))
            d.ellipse((s(x - 13), s(y - 4), s(x - 3), s(y + 6)), fill=(255, 240, 120))
            d.ellipse((s(x + 3), s(y - 4), s(x + 13), s(y + 6)), fill=(255, 240, 120))
        paste_crow(img, s(1000), s(380) + bob, s(150), gt, angle=tilt * 0.5, flip=True)
    elif kind == "hd":
        starfield(d, gt, 14, 900, seed=17)
        cx, cy = 540, 330
        d.rounded_rectangle((s(cx - 300), s(cy - 190), s(cx + 300), s(cy + 190)), radius=s(30), fill=(70, 70, 95))
        d.ellipse((s(cx - 150), s(cy - 150), s(cx + 150), s(cy + 150)), fill=(180, 185, 200))
        d.ellipse((s(cx - 30), s(cy - 30), s(cx + 30), s(cy + 30)), fill=(70, 70, 95))
        a = gt * 2
        d.line([(s(cx + 250), s(cy + 150)), (s(cx + 60 * math.cos(a) + 40), s(cy - 60 + 20 * math.sin(a)))], fill=(230, 230, 240), width=int(s(16)))
        g = ease_out(min(1, u / 0.7))
        d.rounded_rectangle((s(190), s(600), s(890), s(660)), radius=s(30), fill=(255, 255, 255, 60))
        d.rounded_rectangle((s(190), s(600), s(190 + 700 * g), s(660)), radius=s(30), fill=GREEN)
        k = ease_back((u - 0.4) / 0.3)
        if k > 0: pill(d, 540, 790, 460, 130, f"{int(150 * g)} GB", 80, k=k)
        paste_crow(img, s(170), s(890) + bob, s(180), gt, angle=tilt * 0.5)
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
