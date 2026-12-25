"""Hoje é Natal: luzes de Natal / pisca-pisca (25/12/2026) — baseado em make_tilapia.py
(mesmo corvo, fundo roxo, 6 fatos). Voz ElevenLabs."""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp

DARKT = (40, 30, 70)
TREE = (40, 150, 80); TREE2 = (25, 105, 60); TRUNK = (120, 75, 45); WOOD = (170, 115, 60); WOOD2 = (130, 85, 45)
RED = (240, 80, 80); BLUE = (80, 150, 255); GREEN = (110, 220, 120); ORANGE = (255, 160, 60)
NIGHT = (25, 30, 70); NIGHT2 = (50, 40, 100); HOUSE = (200, 170, 140); ROOF = (150, 70, 70)
COLS = [RED, YELLOW, BLUE, GREEN, (255, 120, 220), WHITE]

SCENES = [
    dict(kind="hook", dur=4.0, label="TODO MUNDO TÁ FALANDO", title="Hoje é Natal! 6 fatos sobre o pisca-pisca",
         body="Essas luzinhas têm uma história incrível."),
    dict(kind="velas", dur=5.0, label="FATO 01 / 06", title="Antes eram velas de verdade",
         body="Antes da eletricidade, as árvores eram iluminadas com velas. E muitas pegavam fogo!"),
    dict(kind="primeira", dur=5.0, label="FATO 02 / 06", title="A 1ª árvore elétrica: 1882",
         body="Em Nova York: 80 lâmpadas vermelhas, brancas e azuis, ligadas à mão."),
    dict(kind="gira", dur=5.0, label="FATO 03 / 06", title="E ela ainda girava!",
         body="Cerca de 6 voltas por minuto, em cima de uma caixa de madeira."),
    dict(kind="preco", dur=5.0, label="FATO 04 / 06", title="Pisca-pisca era coisa de rico",
         body="O primeiro kit pronto (1903) custava US$ 12 — mais de US$ 300 em valores de hoje."),
    dict(kind="gigante", dur=5.0, label="FATO 05 / 06", title="Árvore do Rockefeller Center",
         body="Já teve mais de 50 mil luzes de LED, ligadas por uns 8 km de fio."),
    dict(kind="recorde", dur=5.0, label="FATO 06 / 06", title="Recorde: +600 mil luzes",
         body="Uma casa nos EUA bateu o recorde do Guinness em 2014: 601.736 luzes!"),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual fato te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES

def s(v): return v * S2

def pill(d, cx, cy, w, h, text, size, bg=YELLOW, fg=DARKT, k=1.0):
    k = min(1, k)
    d.rounded_rectangle((s(cx - w / 2 * k), s(cy - h / 2 * k), s(cx + w / 2 * k), s(cy + h / 2 * k)), radius=s(h / 2 * k), fill=bg)
    if k > 0.6: ctext(d, s(cx), s(cy - size * 0.62 * k), text, s(size * k), fg)

def box(d, x0, y0, x1, y1, col, col2, n=24):
    for i in range(n):
        c = lerp(col, col2, i / (n - 1))
        ya = y0 + (y1 - y0) * i / n; yb = y0 + (y1 - y0) * (i + 1) / n + 1
        d.rectangle((s(x0), s(ya), s(x1), s(yb)), fill=c + (255,))

def bulb(d, x, y, r, col, on=1.0):
    if on > 0.5:
        d.ellipse((s(x - r * 2.2), s(y - r * 2.2), s(x + r * 2.2), s(y + r * 2.2)), fill=col + (70,))
    c = col if on > 0.5 else lerp(col, (60, 60, 80), 0.6)
    d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=c)
    d.ellipse((s(x - r * 0.4), s(y - r * 0.6), s(x), s(y - r * 0.2)), fill=(255, 255, 255, 150))

def tree_pts(cx, base, h, w):
    """3 camadas de triângulo."""
    tiers = []
    for k in range(3):
        top = base - h + k * h * 0.28
        bot = base - h * 0.62 + k * h * 0.31
        ww = w * (0.55 + 0.22 * k)
        tiers.append((top, bot, ww))
    return tiers

def tree(d, cx, base, h, w, star_on=True):
    d.rectangle((s(cx - w * 0.07), s(base - h * 0.06), s(cx + w * 0.07), s(base + h * 0.05)), fill=TRUNK)
    for top, bot, ww in tree_pts(cx, base, h, w):
        d.polygon([(s(cx), s(top)), (s(cx - ww / 2), s(bot)), (s(cx + ww / 2), s(bot))], fill=TREE)
        d.polygon([(s(cx), s(top)), (s(cx + ww / 2), s(bot)), (s(cx + ww * 0.1), s(bot))], fill=TREE2)
    if star_on: star(d, s(cx), s(base - h - 10), s(h * 0.07), YELLOW)

def tree_lights(d, cx, base, h, w, gt, n=40, cols=COLS, phase=0.0, r=12, blink=True):
    """lâmpadas em guirlandas diagonais sobre a árvore; phase gira as luzes (efeito de rotação)."""
    tiers = tree_pts(cx, base, h, w)
    for i in range(n):
        tier = tiers[i % 3]
        top, bot, ww = tier
        t = ((i * 0.618) % 1)
        y = top + (bot - top) * (0.25 + 0.7 * t)
        half = ww / 2 * (y - top) / (bot - top)
        a = (i * 2.39 + phase) % (2 * math.pi)
        if math.cos(a) < -0.2: continue  # lado de trás
        x = cx + half * 0.92 * math.sin(a)
        on = 1.0 if not blink else (1.0 if math.sin(gt * 4 + i * 1.7) > -0.3 else 0.0)
        bulb(d, x, y, r, cols[i % len(cols)], on)

def candle(d, x, y, gt, k=0):
    d.rectangle((s(x - 7), s(y - 34), s(x + 7), s(y)), fill=(250, 245, 230))
    fl = 1 + 0.15 * math.sin(gt * 13 + x)
    d.ellipse((s(x - 9 * fl), s(y - 64 * fl), s(x + 9 * fl), s(y - 34)), fill=ORANGE)
    d.ellipse((s(x - 4), s(y - 52), s(x + 4), s(y - 36)), fill=YELLOW)

def fire(d, cx, cy, sc, gt):
    for k in range(5):
        fx = cx + (k - 2) * 40 * sc
        hh = (120 + 40 * math.sin(gt * 9 + k * 2)) * sc
        d.polygon([(s(fx - 34 * sc), s(cy)), (s(fx), s(cy - hh)), (s(fx + 34 * sc), s(cy))], fill=ORANGE + (230,))
        d.polygon([(s(fx - 18 * sc), s(cy)), (s(fx), s(cy - hh * 0.6)), (s(fx + 18 * sc), s(cy))], fill=YELLOW)

def wire(d, pts, col=(30, 60, 40)):
    d.line([(s(x), s(y)) for x, y in pts], fill=col, width=int(s(6)))

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind == "hook":
        g = ease_back(min(1, u / 0.35))
        tree(d, 470, 960, 720 * max(0.01, g), 620 * max(0.01, g))
        if g > 0.9: tree_lights(d, 470, 960, 720, 620, gt, n=46)
        k = ease_back((u - 0.35) / 0.3)
        if k > 0: pill(d, 470, 160, 540, 110, "HOJE É NATAL", 64, k=k)
        paste_crow(img, s(900), s(860) + bob, s(240), gt, angle=tilt, flip=True)
    elif kind == "velas":
        tree(d, 430, 980, 700, 600)
        for i, (x, y) in enumerate([(330, 560), (530, 560), (280, 760), (430, 720), (580, 760), (250, 950), (430, 920), (610, 950), (430, 420)]):
            candle(d, x, y, gt)
        k = ease_out(max(0, min(1, (u - 0.3) / 0.35)))
        if k > 0: fire(d, 610, 960, 0.9 * k, gt)
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0: pill(d, 470, 200, 420, 100, "PERIGO: FOGO!", 54, bg=RED, fg=WHITE, k=k2)
        paste_crow(img, s(900), s(820) + bob, s(220), gt, angle=tilt * 0.5, flip=True)
    elif kind == "primeira":
        tree(d, 430, 980, 700, 600)
        nshow = int(80 * ease_out(min(1, u / 0.6)))
        tree_lights(d, 430, 980, 700, 600, gt, n=max(1, nshow), cols=[RED, WHITE, BLUE], r=10, blink=False)
        k = ease_back((u - 0.4) / 0.3)
        if k > 0: pill(d, 270, 220, 260, 100, "1882", 64, k=k)
        k2 = ease_back((u - 0.55) / 0.3)
        if k2 > 0: pill(d, 800, 360, 400, 90, f"80 LÂMPADAS", 46, bg=WHITE, k=k2)
        paste_crow(img, s(900), s(820) + bob, s(220), gt, angle=tilt * 0.5, flip=True)
    elif kind == "gira":
        # caixa de madeira
        d.rectangle((s(250), s(900), s(610), s(1010)), fill=WOOD)
        d.line([(s(250), s(955)), (s(610), s(955))], fill=WOOD2, width=int(s(6)))
        tree(d, 430, 900, 640, 560)
        tree_lights(d, 430, 900, 640, 560, gt, n=60, cols=[RED, WHITE, BLUE], r=10, phase=gt * 2 * math.pi * 0.1, blink=False)
        # seta circular
        cx_, cy_, rx, ry = 430, 870, 330, 70
        a0 = (gt * 200) % 360
        d.arc((s(cx_ - rx), s(cy_ - ry), s(cx_ + rx), s(cy_ + ry)), a0, a0 + 250, fill=YELLOW, width=int(s(10)))
        ae = math.radians(a0 + 250)
        ax, ay = cx_ + rx * math.cos(ae), cy_ + ry * math.sin(ae)
        d.ellipse((s(ax - 18), s(ay - 18), s(ax + 18), s(ay + 18)), fill=YELLOW)
        k = ease_back((u - 0.4) / 0.3)
        if k > 0: pill(d, 470, 160, 640, 104, "6 VOLTAS POR MINUTO", 46, k=k)
        paste_crow(img, s(900), s(700) + bob, s(220), gt, angle=tilt * 0.5, flip=True)
    elif kind == "preco":
        # fio com 24 lâmpadas em guirlanda
        pts = []
        for k in range(25):
            x = 70 + k * 40; y = 300 + 60 * abs(math.sin(k / 24 * math.pi * 3))
            pts.append((x, y))
        wire(d, pts)
        for k, (x, y) in enumerate(pts[:24]):
            bulb(d, x + 20, y + 22, 13, COLS[k % 4], 1.0 if math.sin(gt * 4 + k) > -0.4 else 0)
        # etiqueta de preço
        k = ease_back((u - 0.1) / 0.35)
        if k > 0:
            tx, ty = 420, 640
            d.polygon([(s(tx - 260 * k), s(ty - 130 * k)), (s(tx + 200 * k), s(ty - 130 * k)), (s(tx + 300 * k), s(ty)),
                       (s(tx + 200 * k), s(ty + 130 * k)), (s(tx - 260 * k), s(ty + 130 * k))], fill=WHITE)
            d.ellipse((s(tx + 190 * k), s(ty - 18 * k), s(tx + 226 * k), s(ty + 18 * k)), fill=(150, 130, 200))
            if k > 0.8: ctext(d, s(tx - 20), s(ty - 70), "US$ 12", s(110), DARKT)
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0: pill(d, 420, 880, 560, 96, "≈ US$ 325 HOJE", 54, bg=YELLOW, k=k2)
        k3 = ease_back((u - 0.3) / 0.3)
        if k3 > 0: pill(d, 200, 180, 230, 86, "1903", 54, bg=WHITE, k=k3)
        paste_crow(img, s(900), s(800) + bob, s(220), gt, angle=tilt * 0.5, flip=True)
    elif kind == "gigante":
        box(d, 40, 120, 1040, 1010, NIGHT, NIGHT2)
        # prédios genéricos ao fundo
        for i, (x, w, h) in enumerate([(60, 130, 520), (200, 110, 700), (820, 140, 640), (960, 80, 460)]):
            d.rectangle((s(x), s(1010 - h), s(x + w), s(1010)), fill=(35, 35, 75))
            for r in range(int(h / 60)):
                for c in range(int(w / 40)):
                    if (r * 7 + c * 3 + i) % 4 == 0:
                        d.rectangle((s(x + 10 + c * 40), s(1010 - h + 20 + r * 60), s(x + 30 + c * 40), s(1010 - h + 45 + r * 60)), fill=(255, 220, 140, 150))
        tree(d, 520, 1000, 800, 560)
        nshow = int(220 * ease_out(min(1, u / 0.5)))
        tree_lights(d, 520, 1000, 800, 560, gt, n=max(1, nshow), r=6)
        k = ease_back((u - 0.4) / 0.3)
        if k > 0: pill(d, 520, 160, 500, 96, "+ 50 MIL LEDs", 54, k=k)
        k2 = ease_back((u - 0.6) / 0.3)
        if k2 > 0: pill(d, 860, 560, 280, 84, "8 km de fio", 44, bg=WHITE, k=k2)
        paste_crow(img, s(160), s(760) + bob, s(190), gt, angle=tilt * 0.5)
    elif kind == "recorde":
        box(d, 40, 120, 1040, 1010, NIGHT, NIGHT2)
        # casa genérica coberta de luzes
        hx0, hx1, hy0, hy1 = 170, 790, 560, 960
        d.rectangle((s(hx0), s(hy0), s(hx1), s(hy1)), fill=HOUSE)
        d.polygon([(s(hx0 - 50), s(hy0)), (s((hx0 + hx1) / 2), s(hy0 - 240)), (s(hx1 + 50), s(hy0))], fill=ROOF)
        d.rectangle((s(430), s(800), s(530), s(hy1)), fill=WOOD2)
        for wx in (230, 610):
            d.rectangle((s(wx), s(640), s(wx + 120), s(740)), fill=(255, 220, 140))
        nshow = ease_out(min(1, u / 0.5))
        idx = 0
        for k in range(30):
            t = k / 29
            x = hx0 - 50 + (hx1 - hx0 + 100) * t
            y = hy0 - 240 * (1 - abs(2 * t - 1))
            if t < nshow: bulb(d, x, y, 9, COLS[k % 5], 1 if math.sin(gt * 5 + k) > -0.3 else 0)
        for row in range(4):
            for k in range(22):
                t = k / 21
                if t > nshow: continue
                x = hx0 + (hx1 - hx0) * t; y = hy0 + 20 + row * 125
                bulb(d, x, y, 8, COLS[(k + row) % 5], 1 if math.sin(gt * 5 + k + row) > -0.3 else 0)
        # troféu
        k = ease_back((u - 0.4) / 0.3)
        if k > 0:
            tx, ty = 900, 420
            d.pieslice((s(tx - 70 * k), s(ty - 120 * k), s(tx + 70 * k), s(ty + 20 * k)), 0, 180, fill=YELLOW)
            d.rectangle((s(tx - 70 * k), s(ty - 60 * k), s(tx + 70 * k), s(ty - 50 * k)), fill=YELLOW)
            d.rectangle((s(tx - 12 * k), s(ty + 10 * k), s(tx + 12 * k), s(ty + 70 * k)), fill=YELLOW)
            d.rectangle((s(tx - 55 * k), s(ty + 70 * k), s(tx + 55 * k), s(ty + 95 * k)), fill=(200, 150, 50))
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0: pill(d, 450, 190, 560, 104, "601.736 LUZES", 60, k=k2)
        k3 = ease_back((u - 0.65) / 0.3)
        if k3 > 0: pill(d, 900, 600, 200, 80, "2014", 48, bg=WHITE, k=k3)
        paste_crow(img, s(920), s(880) + bob, s(180), gt, angle=tilt * 0.5, flip=True)
    elif kind == "outro":
        tree(d, 360, 1000, 680, 560)
        tree_lights(d, 360, 1000, 680, 560, gt, n=50)
        paste_crow(img, s(840), s(560) + bob, s(300), gt, angle=tilt, flip=True)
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
