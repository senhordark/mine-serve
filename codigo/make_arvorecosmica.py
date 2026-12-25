"""Árvore de Natal cósmica da NASA (NGC 2264), 25/12/2026 — baseado em make_luzes.py
(mesmo corvo, fundo roxo, 6 fatos). Voz ElevenLabs."""
import math, sys, os, random
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp

DARKT = (40, 30, 70)
BLUE = (110, 170, 255); ICE = (200, 225, 255); GREEN = (90, 200, 130); SUN = (255, 190, 70); ORANGE = (255, 150, 60)
SPACE = (18, 14, 45); SPACE2 = (45, 30, 95); EARTH = (70, 140, 230); LAND = (90, 190, 110); GREY = (170, 170, 195)

SCENES = [
    dict(kind="hook", dur=4.0, label="TODO MUNDO TÁ FALANDO", title="A árvore de Natal da NASA! 6 fatos",
         body="Uma árvore feita de estrelas, na constelação do Unicórnio."),
    dict(kind="dist", dur=5.0, label="FATO 01 / 06", title="Fica a 2.500 anos-luz",
         body="A luz que você vê saiu de lá há uns 2.500 anos!"),
    dict(kind="idade", dur=5.0, label="FATO 02 / 06", title="Estrelas bebês",
         body="Têm de 1 a 5 milhões de anos. O Sol tem uns 4,6 bilhões!"),
    dict(kind="raiox", dur=5.0, label="FATO 03 / 06", title="Luzes de raios X",
         body="Azuis e brancas: estrelas jovens vistas pelo telescópio Chandra."),
    dict(kind="massa", dur=5.0, label="FATO 04 / 06", title="Enfeite de todo tamanho",
         body="De 1/10 da massa do Sol até 7 vezes mais."),
    dict(kind="gira", dur=5.0, label="FATO 05 / 06", title="A imagem foi girada 160°",
         body="Só assim ela fica com cara de árvore. No céu, aparece de outro jeito!"),
    dict(kind="pisca", dur=5.0, label="FATO 06 / 06", title="Pisca-pisca bem lento",
         body="Piscam devagar e fora de ritmo. Péssimas luzes de Natal!"),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual fato te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES

def s(v): return v * S2

def pill(d, cx, cy, w, h, text, size, bg=YELLOW, fg=DARKT, k=1.0):
    k = min(1, k)
    d.rounded_rectangle((s(cx - w / 2 * k), s(cy - h / 2 * k), s(cx + w / 2 * k), s(cy + h / 2 * k)), radius=s(h / 2 * k), fill=bg)
    if k > 0.6: ctext(d, s(cx), s(cy - size * 0.62 * k), text, s(size * k), fg)

def panel(d, x0, y0, x1, y1):
    n = 24
    for i in range(n):
        c = lerp(SPACE, SPACE2, i / (n - 1))
        ya = y0 + (y1 - y0) * i / n; yb = y0 + (y1 - y0) * (i + 1) / n + 1
        d.rectangle((s(x0), s(ya), s(x1), s(yb)), fill=c + (235,))
    rnd = random.Random(7)
    for _ in range(70):
        x, y = rnd.uniform(x0 + 10, x1 - 10), rnd.uniform(y0 + 10, y1 - 10); r = rnd.uniform(1.5, 3.5)
        d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=(255, 255, 255, 140))

# pontos da árvore cósmica (fixos)
_R = random.Random(2264)
TREE_PTS = []
while len(TREE_PTS) < 70:
    x, y = _R.uniform(-0.5, 0.5), _R.uniform(0, 1)  # y=0 topo, 1 base
    if abs(x) <= 0.5 * y + 0.03:
        TREE_PTS.append((x, y, _R.random(), _R.uniform(0.6, 1.4)))
HAZE = []
while len(HAZE) < 26:
    x, y = _R.uniform(-0.5, 0.5), _R.uniform(0.1, 1)
    if abs(x) <= 0.45 * y: HAZE.append((x, y, _R.uniform(0.08, 0.16)))

def rot(px, py, cx, cy, ang):
    a = math.radians(ang); dx, dy = px - cx, py - cy
    return cx + dx * math.cos(a) - dy * math.sin(a), cy + dx * math.sin(a) + dy * math.cos(a)

def cosmic_tree(d, cx, top, h, w, gt, ang=0.0, n=70, slow=False, top_star=True):
    ccx, ccy = cx, top + h / 2
    for x, y, r in HAZE:
        px, py = rot(cx + x * w, top + y * h, ccx, ccy, ang); rr = r * w
        d.ellipse((s(px - rr), s(py - rr * 0.8), s(px + rr), s(py + rr * 0.8)), fill=GREEN + (55,))
    for i, (x, y, ph, sz) in enumerate(TREE_PTS[:n]):
        px, py = rot(cx + x * w, top + y * h, ccx, ccy, ang)
        if slow:
            on = 0.35 + 0.65 * (0.5 + 0.5 * math.sin(gt * 0.9 + ph * 12))
        else:
            on = 0.75 + 0.25 * math.sin(gt * 3 + ph * 9)
        col = BLUE if ph < 0.55 else ICE
        r = 9 * sz * (0.7 + 0.5 * on)
        d.ellipse((s(px - r * 2.4), s(py - r * 2.4), s(px + r * 2.4), s(py + r * 2.4)), fill=col + (int(60 * on),))
        d.ellipse((s(px - r), s(py - r), s(px + r), s(py + r)), fill=lerp((60, 60, 110), col, on))
    if top_star:
        px, py = rot(cx, top - 30, ccx, ccy, ang)
        star(d, s(px), s(py), s(42), YELLOW)

def sun(d, x, y, r, col=SUN, gt=0):
    for k in range(12):
        a = k * math.pi / 6 + gt * 0.4
        d.line([(s(x + math.cos(a) * r * 1.15), s(y + math.sin(a) * r * 1.15)), (s(x + math.cos(a) * r * 1.4), s(y + math.sin(a) * r * 1.4))], fill=col, width=int(s(10)))
    d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=col)

def face(d, x, y, r, baby=False):
    e = r * 0.28
    for sx in (-1, 1):
        d.ellipse((s(x + sx * e - r * 0.08), s(y - r * 0.18), s(x + sx * e + r * 0.08), s(y - r * 0.02)), fill=DARKT)
    d.arc((s(x - r * 0.3), s(y - r * 0.05), s(x + r * 0.3), s(y + r * 0.35)), 20, 160, fill=DARKT, width=int(s(6)))
    if baby:
        d.ellipse((s(x - r * 0.12), s(y - r * 0.85), s(x + r * 0.12), s(y - r * 0.6)), fill=DARKT)

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind == "hook":
        panel(d, 40, 120, 1040, 1010)
        g = ease_out(min(1, u / 0.5))
        cosmic_tree(d, 450, 330, 600, 560, gt, n=max(1, int(70 * g)))
        k = ease_back((u - 0.35) / 0.3)
        if k > 0: pill(d, 540, 200, 700, 104, "ÁRVORE DE NATAL CÓSMICA", 48, k=k)
        paste_crow(img, s(900), s(850) + bob, s(220), gt, angle=tilt, flip=True)
    elif kind == "dist":
        panel(d, 40, 120, 1040, 1010)
        cosmic_tree(d, 820, 300, 300, 280, gt, n=50)
        # Terra
        d.ellipse((s(120), s(800), s(300), s(980)), fill=EARTH)
        d.ellipse((s(150), s(840), s(220), s(900)), fill=LAND); d.ellipse((s(220), s(900), s(280), s(950)), fill=LAND)
        # raio de luz viajando
        p = (gt * 0.35) % 1
        for k in range(14):
            t = k / 13
            x, y = 820 + (220 - 820) * t, 560 + (870 - 560) * t
            d.ellipse((s(x - 6), s(y - 6), s(x + 6), s(y + 6)), fill=(255, 255, 255, 120))
        x, y = 820 + (220 - 820) * p, 560 + (870 - 560) * p
        d.ellipse((s(x - 16), s(y - 16), s(x + 16), s(y + 16)), fill=YELLOW)
        k = ease_back((u - 0.25) / 0.3)
        if k > 0: pill(d, 440, 260, 520, 110, "2.500 ANOS-LUZ", 60, k=k)
        paste_crow(img, s(540), s(900) + bob, s(170), gt, angle=tilt * 0.5)
    elif kind == "idade":
        panel(d, 40, 120, 1040, 1010)
        k1 = ease_back(min(1, u / 0.3))
        sun(d, 740, 520, 190 * max(0.01, k1), gt=gt)
        if k1 > 0.9: face(d, 740, 520, 190)
        k2 = ease_back((u - 0.2) / 0.3)
        if k2 > 0:
            star(d, s(280), s(560), s(120 * k2), ICE)
            if k2 > 0.9: face(d, 280, 575, 90, baby=True)
        k3 = ease_back((u - 0.4) / 0.3)
        if k3 > 0:
            pill(d, 280, 800, 400, 90, "1 a 5 milhões", 46, bg=ICE, k=k3)
            pill(d, 740, 840, 400, 90, "Sol: 4,6 bilhões", 46, k=k3)
        k4 = ease_back((u - 0.55) / 0.3)
        if k4 > 0: pill(d, 280, 330, 260, 84, "BEBÊ!", 52, bg=WHITE, k=k4)
        paste_crow(img, s(540), s(940) + bob, s(150), gt, angle=tilt * 0.5)
    elif kind == "raiox":
        panel(d, 40, 120, 1040, 1010)
        cosmic_tree(d, 330, 330, 560, 480, gt, n=70)
        # telescópio genérico
        tx, ty = 820, 420
        d.polygon([(s(tx - 150), s(ty - 50)), (s(tx + 110), s(ty - 50)), (s(tx + 110), s(ty + 50)), (s(tx - 150), s(ty + 50))], fill=GREY)
        d.ellipse((s(tx - 180), s(ty - 50), s(tx - 120), s(ty + 50)), fill=(110, 110, 140))
        for sy in (-1, 1):
            ya, yb = sorted((ty + sy * 60, ty + sy * 200)); d.rectangle((s(tx - 40), s(ya), s(tx + 40), s(yb)), fill=(60, 90, 190))
            for r in range(4):
                d.line([(s(tx - 40), s(ty + sy * (90 + r * 30))), (s(tx + 40), s(ty + sy * (90 + r * 30)))], fill=(150, 180, 255), width=int(s(3)))
        # ondas
        for k in range(3):
            ph = (gt * 0.8 + k / 3) % 1
            x = tx - 200 - ph * 160
            d.arc((s(x - 40), s(ty - 70), s(x + 40), s(ty + 70)), 120, 240, fill=BLUE + (int(255 * (1 - ph)),), width=int(s(8)))
        k = ease_back((u - 0.3) / 0.3)
        if k > 0: pill(d, 820, 760, 300, 104, "RAIOS X", 60, k=k)
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0: pill(d, 820, 880, 300, 80, "Chandra", 46, bg=WHITE, k=k2)
        paste_crow(img, s(160), s(900) + bob, s(150), gt, angle=tilt * 0.5)
    elif kind == "massa":
        panel(d, 40, 120, 1040, 1010)
        items = [(190, 40, ICE, "1/10 do Sol"), (450, 95, SUN, "Sol"), (790, 150, BLUE, "7× o Sol")]
        for i, (x, r, col, lab) in enumerate(items):
            k = ease_back((u - i * 0.15) / 0.3)
            if k <= 0: continue
            y = 560
            d.ellipse((s(x - r * k * 1.5), s(y - r * k * 1.5), s(x + r * k * 1.5), s(y + r * k * 1.5)), fill=col + (60,))
            d.ellipse((s(x - r * k), s(y - r * k), s(x + r * k), s(y + r * k)), fill=col)
            if k > 0.9: pill(d, x, 840, 260 if i != 1 else 150, 80, lab, 40, bg=WHITE)
        k = ease_back((u - 0.5) / 0.3)
        if k > 0: pill(d, 540, 230, 700, 100, "ENFEITES DE TODO TAMANHO", 40, k=k)
        paste_crow(img, s(540), s(960) + bob, s(130), gt, angle=tilt * 0.5)
    elif kind == "gira":
        panel(d, 40, 120, 1040, 1010)
        a = 160 * (1 - ease_out(max(0, min(1, (u - 0.15) / 0.5))))
        cosmic_tree(d, 470, 330, 560, 500, gt, ang=a)
        cx_, cy_, r = 470, 610, 380
        d.arc((s(cx_ - r), s(cy_ - r), s(cx_ + r), s(cy_ + r)), 200, 340, fill=YELLOW, width=int(s(10)))
        ex, ey = cx_ + r * math.cos(math.radians(340)), cy_ + r * math.sin(math.radians(340))
        d.polygon([(s(ex - 10), s(ey - 40)), (s(ex + 40), s(ey + 10)), (s(ex - 30), s(ey + 30))], fill=YELLOW)
        k = ease_back((u - 0.1) / 0.3)
        if k > 0: pill(d, 860, 300, 220, 110, "160°", 70, k=k)
        paste_crow(img, s(900), s(850) + bob, s(190), gt, angle=tilt * 0.5, flip=True)
    elif kind == "pisca":
        panel(d, 40, 120, 1040, 1010)
        cosmic_tree(d, 430, 330, 600, 540, gt, slow=True)
        k = ease_back((u - 0.3) / 0.3)
        if k > 0: pill(d, 540, 210, 700, 100, "DEVAGAR E FORA DE RITMO", 42, k=k)
        # relógio
        k2 = ease_back((u - 0.45) / 0.3)
        if k2 > 0:
            cx_, cy_, r = 870, 520, 90 * k2
            d.ellipse((s(cx_ - r), s(cy_ - r), s(cx_ + r), s(cy_ + r)), fill=WHITE)
            a = gt * 0.6
            d.line([(s(cx_), s(cy_)), (s(cx_ + math.sin(a) * r * 0.8), s(cy_ - math.cos(a) * r * 0.8))], fill=DARKT, width=int(s(8)))
            d.line([(s(cx_), s(cy_)), (s(cx_ + r * 0.45), s(cy_))], fill=DARKT, width=int(s(8)))
        paste_crow(img, s(900), s(860) + bob, s(190), gt, angle=tilt * 0.5, flip=True)
    elif kind == "outro":
        panel(d, 40, 120, 1040, 1010)
        cosmic_tree(d, 360, 330, 600, 520, gt)
        paste_crow(img, s(840), s(600) + bob, s(280), gt, angle=tilt, flip=True)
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
