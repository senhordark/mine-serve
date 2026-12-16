"""Pães indígenas enterrados na Amazônia (estudo na revista Science, 10/12/2026, USP/Max Planck/UFAM) —
baseado em make_vespa.py (mesmo corvo, fundo roxo, 6 fatos). Ilustrações originais com PIL."""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp
from make_rubin import pill, starfield, s, DARKT

CRUST = (196, 130, 62); CRUST_D = (150, 92, 42); CRUMB = (240, 210, 160)
SOIL = (120, 78, 48); SOIL_D = (88, 56, 34); GRASS = (70, 170, 90)
LEAF = (60, 160, 85); LEAF_D = (40, 120, 65); TRUNK = (110, 72, 45)
GREEN = (90, 220, 120); RED = (255, 90, 90); SKY_BLUE = (150, 210, 255)
MUSH = (235, 90, 80)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="Pães de 750 anos na Amazônia!",
         body="6 curiosidades sobre os pães que ficavam enterrados"),
    dict(kind="fungo", dur=5.0, label="FATO 01 / 06", title="Achavam que era fungo",
         body="Por décadas, essas bolotas foram tratadas como fungos. Eram pães!"),
    dict(kind="quarenta", dur=5.0, label="FATO 02 / 06", title="44 pães estudados",
         body="Os mais antigos têm uns 750 anos: antes da chegada dos europeus."),
    dict(kind="receita", dur=5.0, label="FATO 03 / 06", title="Receita da floresta",
         body="Mandioca, milho, pimenta, frutos de palmeira e a batata mairá."),
    dict(kind="forno", dur=5.0, label="FATO 04 / 06", title="Fermentado e assado",
         body="A massa fermentava e era assada devagar ou defumada."),
    dict(kind="enterro", dur=5.0, label="FATO 05 / 06", title="Despensa debaixo da terra",
         body="Enterrados para guardar comida. Podiam ser comidos anos depois."),
    dict(kind="macio", dur=5.0, label="FATO 06 / 06", title="Ainda saem macios!",
         body="Muitos foram achados por moradores e indígenas da região."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual curiosidade te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES


def loaf(d, cx, cy, sc, a=255):
    """Pão redondo e rústico (desenho original)."""
    d.ellipse((s(cx - 150 * sc), s(cy - 95 * sc), s(cx + 150 * sc), s(cy + 95 * sc)), fill=CRUST_D + (a,))
    d.ellipse((s(cx - 142 * sc), s(cy - 100 * sc), s(cx + 142 * sc), s(cy + 80 * sc)), fill=CRUST + (a,))
    for k in (-1, 0, 1):
        x = cx + k * 60 * sc
        d.arc((s(x - 40 * sc), s(cy - 70 * sc), s(x + 40 * sc), s(cy + 10 * sc)), 200, 340, fill=CRUMB + (a,), width=max(2, int(s(9 * sc))))
    d.ellipse((s(cx - 90 * sc), s(cy - 85 * sc), s(cx - 30 * sc), s(cy - 60 * sc)), fill=(235, 180, 110, int(a * 0.6)))


def tree(d, x, y, sc, gt=0.0):
    sway = math.sin(gt * 1.2 + x) * 6 * sc
    d.rectangle((s(x - 16 * sc), s(y - 170 * sc), s(x + 16 * sc), s(y)), fill=TRUNK)
    for (dx, dy, r, col) in [(0, -230, 95, LEAF_D), (-60, -190, 70, LEAF), (60, -190, 70, LEAF), (0, -280, 70, LEAF)]:
        d.ellipse((s(x + dx * sc + sway - r * sc), s(y + dy * sc - r * sc), s(x + dx * sc + sway + r * sc), s(y + dy * sc + r * sc)), fill=col)


def mushroom(d, cx, cy, sc):
    d.rounded_rectangle((s(cx - 30 * sc), s(cy - 20 * sc), s(cx + 30 * sc), s(cy + 110 * sc)), radius=s(18 * sc), fill=(245, 235, 220))
    d.pieslice((s(cx - 120 * sc), s(cy - 110 * sc), s(cx + 120 * sc), s(cy + 70 * sc)), 180, 360, fill=MUSH)
    for (dx, dy, r) in [(-55, -55, 16), (10, -80, 13), (60, -40, 14)]:
        d.ellipse((s(cx + (dx - r) * sc), s(cy + (dy - r) * sc), s(cx + (dx + r) * sc), s(cy + (dy + r) * sc)), fill=WHITE)


def check(d, x, y, r, ok):
    col = GREEN if ok else RED
    d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=col)
    w = int(s(r * 0.22))
    if ok:
        d.line([(s(x - r * 0.45), s(y)), (s(x - r * 0.1), s(y + r * 0.38)), (s(x + r * 0.5), s(y - r * 0.4))], fill=WHITE, width=w, joint="curve")
    else:
        d.line([(s(x - r * 0.4), s(y - r * 0.4)), (s(x + r * 0.4), s(y + r * 0.4))], fill=WHITE, width=w)
        d.line([(s(x - r * 0.4), s(y + r * 0.4)), (s(x + r * 0.4), s(y - r * 0.4))], fill=WHITE, width=w)


def ground(d, y, h=400):
    d.rectangle((s(0), s(y), s(1080), s(y + h)), fill=SOIL)
    d.rectangle((s(0), s(y - 14), s(1080), s(y + 6)), fill=GRASS)
    for i in range(22):
        x = (i * 173) % 1060 + 10; yy = y + 40 + (i * 97) % (h - 60)
        d.ellipse((s(x - 8), s(yy - 6), s(x + 8), s(yy + 6)), fill=SOIL_D)


def cassava(d, cx, cy, sc):
    d.polygon([(s(cx - 30 * sc), s(cy - 90 * sc)), (s(cx + 30 * sc), s(cy - 90 * sc)), (s(cx + 8 * sc), s(cy + 100 * sc)), (s(cx - 8 * sc), s(cy + 100 * sc))], fill=(150, 95, 55))
    d.ellipse((s(cx - 30 * sc), s(cy - 105 * sc), s(cx + 30 * sc), s(cy - 75 * sc)), fill=(245, 240, 225))


def corn(d, cx, cy, sc):
    d.ellipse((s(cx - 34 * sc), s(cy - 90 * sc), s(cx + 34 * sc), s(cy + 90 * sc)), fill=(255, 210, 60))
    for r in range(6):
        for c in (-1, 0, 1):
            x, y = cx + c * 18 * sc, cy - 65 * sc + r * 26 * sc
            d.ellipse((s(x - 7 * sc), s(y - 9 * sc), s(x + 7 * sc), s(y + 9 * sc)), fill=(240, 180, 30))
    d.polygon([(s(cx - 40 * sc), s(cy + 90 * sc)), (s(cx - 10 * sc), s(cy - 20 * sc)), (s(cx), s(cy + 100 * sc))], fill=LEAF)
    d.polygon([(s(cx + 40 * sc), s(cy + 90 * sc)), (s(cx + 10 * sc), s(cy - 20 * sc)), (s(cx), s(cy + 100 * sc))], fill=LEAF_D)


def pepper(d, cx, cy, sc):
    d.ellipse((s(cx - 26 * sc), s(cy - 70 * sc), s(cx + 26 * sc), s(cy + 60 * sc)), fill=(225, 45, 45))
    d.polygon([(s(cx - 20 * sc), s(cy + 30 * sc)), (s(cx + 20 * sc), s(cy + 30 * sc)), (s(cx), s(cy + 100 * sc))], fill=(225, 45, 45))
    d.rectangle((s(cx - 6 * sc), s(cy - 100 * sc), s(cx + 6 * sc), s(cy - 64 * sc)), fill=LEAF_D)


def palmfruit(d, cx, cy, sc):
    d.line([(s(cx), s(cy - 100 * sc)), (s(cx), s(cy - 40 * sc))], fill=(130, 90, 50), width=int(s(8 * sc)) + 1)
    for i, (dx, dy) in enumerate([(0, -30), (-28, -10), (28, -10), (-14, 18), (14, 18), (0, 45), (-30, 40), (30, 40)]):
        d.ellipse((s(cx + (dx - 19) * sc), s(cy + (dy - 19) * sc), s(cx + (dx + 19) * sc), s(cy + (dy + 19) * sc)), fill=(95, 40, 110), outline=(60, 20, 70))


def bigtuber(d, cx, cy, sc):
    d.ellipse((s(cx - 80 * sc), s(cy - 60 * sc), s(cx + 80 * sc), s(cy + 70 * sc)), fill=(170, 115, 70))
    d.ellipse((s(cx - 20 * sc), s(cy - 40 * sc), s(cx + 50 * sc), s(cy + 10 * sc)), fill=(190, 135, 85))
    for (dx, dy) in [(-40, 20), (30, 35), (-10, -30)]:
        d.ellipse((s(cx + (dx - 5) * sc), s(cy + (dy - 5) * sc), s(cx + (dx + 5) * sc), s(cy + (dy + 5) * sc)), fill=(120, 80, 45))


def flame(d, cx, cy, sc, gt):
    for i, (col, k) in enumerate([((255, 120, 40), 1.0), ((255, 200, 60), 0.65), ((255, 245, 180), 0.35)]):
        f = 1 + 0.12 * math.sin(gt * 12 + i)
        w, h = 70 * sc * k, 130 * sc * k * f
        d.polygon([(s(cx - w), s(cy)), (s(cx), s(cy - h)), (s(cx + w), s(cy)), (s(cx), s(cy + 20 * sc * k))], fill=col)


def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        starfield(d, gt, 20, 500)
        for x in (620, 820, 1000): tree(d, x, 560, 0.8, gt)
        ground(d, 560, 440)
        loaf(d, 760, 750 + 8 * math.sin(gt * 1.5), 1.2)
        k = ease_back((u - 0.15) / 0.3) if kind == "hook" else 1
        if k > 0: pill(d, 760, 930, 360, 100, "750 ANOS", 62, k=k)
        paste_crow(img, s(250), s(720) + bob, s(420), gt, angle=tilt)
        for i, (sx, sy, r) in enumerate([(150, 140, 26), (520, 90, 16), (1000, 120, 18)]):
            kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
            star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))
    elif kind == "fungo":
        starfield(d, gt, 14, 900, seed=5)
        d.rounded_rectangle((s(70), s(150), s(500), s(680)), radius=s(26), fill=(255, 255, 255, 40), outline=(255, 255, 255, 120), width=int(s(4)))
        d.rounded_rectangle((s(580), s(150), s(1010), s(680)), radius=s(26), fill=(255, 255, 255, 40), outline=(255, 255, 255, 120), width=int(s(4)))
        mushroom(d, 285, 420, 1.2)
        ctext(d, s(285), s(610), "fungo?", s(46), WHITE)
        k = ease_back((u - 0.2) / 0.3)
        if k > 0: check(d, 285, 740, 52 * min(1, k), False)
        k2 = ease_back((u - 0.35) / 0.3)
        if k2 > 0:
            loaf(d, 795, 400, 0.95 * min(1, k2))
            ctext(d, s(795), s(610), "pão!", s(46), WHITE)
            check(d, 795, 740, 52 * min(1, k2), True)
        paste_crow(img, s(540), s(940) + bob, s(190), gt, angle=tilt * 0.5)
    elif kind == "quarenta":
        starfield(d, gt, 14, 900, seed=7)
        n = int(44 * ease_out(min(1, max(0, (u - 0.05) / 0.5))))
        for i in range(n):
            c, r = i % 11, i // 11
            loaf(d, 90 + c * 90, 170 + r * 85, 0.26)
        k = ease_back((u - 0.4) / 0.3)
        if k > 0: pill(d, 540, 560, 400, 110, f"{n} PÃES", 70, k=k)
        # linha do tempo
        k2 = ease_out(min(1, max(0, (u - 0.5) / 0.3)))
        if k2 > 0:
            d.line([(s(120), s(720)), (s(120 + 840 * k2), s(720))], fill=(255, 255, 255, 200), width=int(s(8)))
            d.ellipse((s(100), s(700), s(140), s(740)), fill=YELLOW)
            ctext(d, s(150), s(760), "750 anos", s(38), YELLOW)
            if k2 > 0.9:
                d.ellipse((s(940), s(700), s(980), s(740)), fill=SKY_BLUE)
                ctext(d, s(930), s(760), "hoje", s(38), SKY_BLUE)
        paste_crow(img, s(880), s(920) + bob, s(200), gt, angle=tilt * 0.5, flip=True)
    elif kind == "receita":
        starfield(d, gt, 14, 900, seed=9)
        items = [(cassava, 150, "mandioca"), (corn, 340, "milho"), (pepper, 540, "pimenta"), (palmfruit, 740, "palmeira"), (bigtuber, 940, "mairá")]
        for i, (fn, x, lab) in enumerate(items):
            k = ease_back((u - 0.03 - i * 0.1) / 0.25)
            if k <= 0: continue
            fn(d, x, 300 + 10 * math.sin(gt * 2 + i), 0.9 * min(1, k))
            ctext(d, s(x), s(420), lab, s(34), WHITE)
        k2 = ease_out(min(1, max(0, (u - 0.55) / 0.3)))
        if k2 > 0:
            d.pieslice((s(330), s(480), s(750), s(820)), 0, 180, fill=(170, 110, 70, int(255 * k2)))
            d.ellipse((s(330), s(600), s(750), s(700)), fill=(230, 200, 150, int(255 * k2)))
            ctext(d, s(540), s(745), "massa", s(42), (60, 35, 20))
        paste_crow(img, s(160), s(900) + bob, s(190), gt, angle=tilt * 0.5)
    elif kind == "forno":
        starfield(d, gt, 14, 900, seed=11)
        # tigela fermentando
        d.pieslice((s(90), s(260), s(470), s(560)), 0, 180, fill=(170, 110, 70))
        d.ellipse((s(90), s(360), s(470), s(460)), fill=(235, 205, 155))
        for i in range(6):
            ph = (gt * 0.8 + i * 0.17) % 1.0
            x = 150 + (i * 53) % 260; y = 380 - ph * 200; r = 10 + 8 * ph
            d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), outline=(255, 255, 255, int(220 * (1 - ph))), width=int(s(4)))
        ctext(d, s(280), s(620), "fermenta", s(42), WHITE)
        d.polygon([(s(520), s(410)), (s(580), s(380)), (s(580), s(440))], fill=YELLOW)
        # pão sobre fogo com fumaça
        k = ease_out(min(1, max(0, (u - 0.2) / 0.3)))
        loaf(d, 820, 360, 0.8)
        d.line([(s(680), s(450)), (s(960), s(450))], fill=(80, 80, 90), width=int(s(10)))
        flame(d, 820, 580, 1.0 * max(0.2, k), gt)
        for i in range(4):
            ph = (gt * 0.5 + i * 0.25) % 1.0
            x = 760 + 40 * i + 30 * math.sin(gt + i); y = 250 - ph * 200; r = 30 + 30 * ph
            d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=(220, 220, 230, int(120 * (1 - ph) * k)))
        ctext(d, s(820), s(620), "assa devagar", s(42), WHITE)
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0: pill(d, 820, 750, 360, 100, "DEFUMADO", 58, k=k2)
        paste_crow(img, s(250), s(880) + bob, s(210), gt, angle=tilt * 0.5)
    elif kind == "enterro":
        starfield(d, gt, 10, 300, seed=13)
        for x in (150, 380, 900): tree(d, x, 380, 0.75, gt)
        ground(d, 380, 620)
        # buraco com o pão
        k = ease_out(min(1, max(0, (u - 0.1) / 0.4)))
        d.ellipse((s(500), s(520), s(820), s(760)), fill=SOIL_D)
        loaf(d, 660, 420 + 220 * k, 0.75)
        if k > 0.95:
            for i in range(10):
                x = 520 + i * 30; d.ellipse((s(x - 16), s(560 - 10), s(x + 16), s(560 + 10)), fill=SOIL)
        # calendário "anos depois"
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0: pill(d, 660, 860, 420, 100, "ANOS DEPOIS", 56, k=k2)
        paste_crow(img, s(230), s(830) + bob, s(220), gt, angle=tilt * 0.5)
    elif kind == "macio":
        starfield(d, gt, 10, 300, seed=15)
        for x in (120, 960): tree(d, x, 420, 0.7, gt)
        ground(d, 420, 580)
        k = ease_out(min(1, max(0, (u - 0.05) / 0.4)))
        loaf(d, 560, 640 - 230 * k, 0.85)
        # pá
        sx, sy = 820, 300 + 40 * math.sin(gt * 3)
        d.line([(s(sx), s(sy)), (s(sx + 120), s(sy - 200))], fill=(170, 110, 60), width=int(s(16)))
        d.polygon([(s(sx - 50), s(sy - 10)), (s(sx + 30), s(sy - 30)), (s(sx + 10), s(sy + 80)), (s(sx - 60), s(sy + 60))], fill=(180, 185, 195))
        # dedo apertando + "fofo"
        k2 = ease_back((u - 0.45) / 0.3)
        if k2 > 0:
            for i in range(3):
                a = gt * 2 + i * 2.1
                x, y = 560 + 200 * math.cos(a), 410 + 110 * math.sin(a)
                star(d, s(x), s(y), s(18), (255, 240, 150, 230))
            pill(d, 560, 700, 340, 100, "MACIO!", 64, k=k2)
        paste_crow(img, s(250), s(860) + bob, s(210), gt, angle=tilt * 0.5)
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
