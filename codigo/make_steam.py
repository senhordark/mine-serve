"""Steam Replay 2026: a retrospectiva do ano da Steam (15/12/2026) e o recorde de lançamentos.
Base: make_poe2.py. Ilustrações genéricas e originais (controle, calendário, pizza, barras, cartuchos)
— sem logos, capas ou imagens de jogos. O nome "Steam" aparece só escrito."""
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
from make_jogoano import controller, calendar as _cal


def calendar(d, cx, cy, w, h, top, big, col=RED, cross=False, check=False):
    _cal(d, cx, cy, w, h, "", big, col=col, cross=cross, check=check)
    if w > 150: ctext(d, s(cx), s(cy - h / 2 + 12), top, s(40), WHITE)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="Steam Replay 2026 saiu!",
         body="6 curiosidades sobre a retrospectiva do ano da maior loja de jogos de PC"),
    dict(kind="cal", dur=5.0, label="FATO 01 / 06", title="Saiu em 15 de dezembro",
         body="O Steam Replay 2026 conta o tempo jogado de 1º de janeiro a 14 de dezembro."),
    dict(kind="pizza", dur=5.0, label="FATO 02 / 06", title="Só 10% em jogos novos",
         body="Jogos lançados em 2026 ficaram com 10% do tempo jogado. Em 2025, eram 14%."),
    dict(kind="barras", dur=5.0, label="FATO 03 / 06", title="Os clássicos no topo",
         body="46% do tempo foi em jogos com 8 anos ou mais (eram 40% em 2025)."),
    dict(kind="quatro", dur=5.0, label="FATO 04 / 06", title="Só 4 jogos no ano",
         body="Metade dos jogadores jogou 4 jogos ou menos e ganhou 10 conquistas."),
    dict(kind="recorde", dur=5.0, label="FATO 05 / 06", title="+34 mil jogos novos",
         body="Recorde! Em 2025 foram pouco mais de 21 mil lançamentos na Steam."),
    dict(kind="festival", dur=5.0, label="FATO 06 / 06", title="Festival cancelado",
         body="Com tantos jogos, o Next Fest de fevereiro de 2027 foi cancelado. O próximo é em junho."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual curiosidade te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = DN.SCENES = JG.SCENES = SCENES

CART = [(150, 210, 255), (255, 170, 200), (140, 230, 170), (255, 214, 102)]


def cartridge(d, cx, cy, sc, col):
    w, h = 150 * sc, 190 * sc
    d.rounded_rectangle((s(cx - w / 2), s(cy - h / 2), s(cx + w / 2), s(cy + h / 2)), radius=s(14 * sc), fill=col)
    d.rounded_rectangle((s(cx - w / 2 + 18 * sc), s(cy - h / 2 + 22 * sc), s(cx + w / 2 - 18 * sc), s(cy + 20 * sc)), radius=s(8 * sc), fill=(255, 255, 255, 200))
    for i in range(5):
        x = cx - w / 2 + 25 * sc + i * 25 * sc
        d.rectangle((s(x), s(cy + h / 2 - 30 * sc), s(x + 12 * sc), s(cy + h / 2 - 6 * sc)), fill=(90, 70, 40))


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
    elif kind == "cal":
        starfield(d, gt, 14, 900, seed=5)
        k1 = ease_back(u / 0.3)
        if k1 > 0: calendar(d, 540, 360, 360 * min(1, k1), 380 * min(1, k1), "DEZ", "15", col=RED)
        k2 = ease_back((u - 0.35) / 0.3)
        if k2 > 0: pill(d, 540, 700, 620, 120, "RETROSPECTIVA", 66, k=k2)
        controller(d, 220, 880, 0.4, gt)
        paste_crow(img, s(900), s(890) + bob, s(190), gt, angle=tilt * 0.5, flip=True)
    elif kind == "pizza":
        starfield(d, gt, 14, 900, seed=9)
        cx, cy, R = 520, 360, 250
        g = ease_out(min(1, u / 0.5))
        d.ellipse((s(cx - R), s(cy - R), s(cx + R), s(cy + R)), fill=(150, 210, 255))
        a1 = -90 + 36 * g
        d.pieslice((s(cx - R - 20), s(cy - R - 20), s(cx + R + 20), s(cy + R + 20)), -90, a1, fill=GREEN)
        ctext(d, s(cx + 95), s(cy - 210), "10%", s(54), DARK)
        ctext(d, s(cx - 40), s(cy + 10), "90%", s(80), DARK)
        ctext(d, s(cx - 40), s(cy + 100), "jogos antigos", s(40), DARK)
        k = ease_back((u - 0.45) / 0.3)
        if k > 0: pill(d, 540, 760, 640, 120, "SÓ 10% NOVOS", 66, bg=GREEN, k=k)
        paste_crow(img, s(940), s(900) + bob, s(170), gt, angle=tilt * 0.5, flip=True)
    elif kind == "barras":
        starfield(d, gt, 14, 900, seed=11)
        base = 640; g = ease_out(min(1, u / 0.6))
        for i, (pc, col, lab) in enumerate([(10, GREEN, "de 2026"), (42, (150, 210, 255), "1 a 7 anos"), (46, GOLD, "8+ anos")]):
            x = 250 + i * 290; hh = pc * 9.5 * g
            d.rounded_rectangle((s(x - 105), s(base - hh), s(x + 105), s(base)), radius=s(16), fill=col)
            ctext(d, s(x), s(base - hh - 70), f"{int(pc * g)}%", s(60), WHITE)
            ctext(d, s(x), s(base + 25), lab, s(42), (235, 225, 245))
        d.line([(s(110), s(base)), (s(980), s(base))], fill=WHITE, width=int(s(6)))
        k = ease_back((u - 0.55) / 0.3)
        if k > 0: pill(d, 540, 830, 560, 110, "CLÁSSICOS!", 64, k=k)
        paste_crow(img, s(960), s(890) + bob, s(160), gt, angle=tilt * 0.5, flip=True)
    elif kind == "quatro":
        starfield(d, gt, 14, 900, seed=15)
        for i in range(4):
            k = ease_back((u - 0.08 * i) / 0.25)
            if k > 0:
                cartridge(d, 210 + i * 220, 300 + 12 * math.sin(gt * 3 + i), min(1.2, 1.2 * k), CART[i])
        k2 = ease_back((u - 0.4) / 0.3)
        if k2 > 0: pill(d, 400, 600, 440, 120, "4 JOGOS", 72, k=k2)
        k3 = ease_back((u - 0.55) / 0.3)
        if k3 > 0:
            trophy(d, 820, 640, 0.55 * min(1, k3), gt)
            ctext(d, s(820), s(800), "10 conquistas", s(46), WHITE)
        paste_crow(img, s(200), s(880) + bob, s(170), gt, angle=tilt * 0.5)
    elif kind == "recorde":
        starfield(d, gt, 14, 900, seed=13)
        base = 640; g = ease_out(min(1, u / 0.6))
        for i, (v, col, yr) in enumerate([(21, (150, 210, 255), "2025"), (34, GREEN, "2026")]):
            x = 330 + i * 360; hh = v * 13 * (g if i else min(1, u / 0.25))
            # pilha de caixinhas
            d.rounded_rectangle((s(x - 115), s(base - hh), s(x + 115), s(base)), radius=s(16), fill=col)
            for yy in range(int(base - hh) + 40, base, 50):
                d.line([(s(x - 115), s(yy)), (s(x + 115), s(yy))], fill=(255, 255, 255, 90), width=int(s(4)))
            ctext(d, s(x), s(base - hh - 72), f"{v} mil", s(60), WHITE)
            ctext(d, s(x), s(base + 25), yr, s(48), (235, 225, 245))
        d.line([(s(150), s(base)), (s(900), s(base))], fill=WHITE, width=int(s(6)))
        k = ease_back((u - 0.55) / 0.3)
        if k > 0: pill(d, 540, 840, 520, 110, "RECORDE", 66, bg=BLUE, k=k)
        paste_crow(img, s(960), s(880) + bob, s(160), gt, angle=tilt * 0.5, flip=True)
    elif kind == "festival":
        starfield(d, gt, 14, 900, seed=17)
        k1 = ease_back(u / 0.3); k2 = ease_back((u - 0.4) / 0.3)
        if k1 > 0: calendar(d, 280, 360, 300 * min(1, k1), 320 * min(1, k1), "2027", "FEV", col=BLUE, cross=u > 0.25)
        g = ease_out(min(1, max(0, (u - 0.3) / 0.3)))
        if g > 0:
            d.line([(s(450), s(360)), (s(450 + 180 * g), s(360))], fill=GOLD, width=int(s(14)))
            if g > 0.95: d.polygon(P([(640, 330), (640, 390), (675, 360)]), fill=GOLD)
        if k2 > 0: calendar(d, 800, 360, 300 * min(1, k2), 320 * min(1, k2), "2027", "JUN", col=GREEN)
        k3 = ease_back((u - 0.55) / 0.3)
        if k3 > 0: pill(d, 540, 700, 520, 120, "SÓ EM JUNHO", 64, k=k3)
        paste_crow(img, s(920), s(900) + bob, s(170), gt, angle=tilt * 0.5, flip=True)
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
