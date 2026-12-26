"""Réveillon em Copacabana: fogos de artifício (26/12/2026) — baseado em make_luzes.py
(mesmo corvo, fundo roxo, 6 fatos). Voz ElevenLabs."""
import math, sys, os, random
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
import make_luzes as Z
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp
from make_luzes import pill, box, fire, DARKT, NIGHT, NIGHT2

RED = (255, 80, 90); GREEN = (90, 230, 120); BLUE = (80, 140, 255); ORANGE = (255, 160, 60)
PINK = (255, 120, 220); GOLD = (255, 210, 110)
SEA, SEA2 = (30, 70, 140), (15, 40, 95); SAND = (235, 205, 150); BAMBOO = (150, 190, 80); BAMBOO2 = (100, 140, 50)
BCOLS = [RED, GOLD, BLUE, GREEN, PINK, WHITE]

SCENES = [
    dict(kind="hook", dur=4.0, label="TODO MUNDO TÁ FALANDO", title="Réveillon em Copacabana! 6 fatos sobre os fogos",
         body="A virada tá chegando!"),
    dict(kind="balsas", dur=5.0, label="FATO 01 / 06", title="12 minutos de fogos",
         body="Com 19 balsas espalhadas pela orla de Copacabana."),
    dict(kind="disparos", dur=5.0, label="FATO 02 / 06", title="Mais de 24 mil disparos",
         body="Tudo automático e sincronizado com a música."),
    dict(kind="publico", dur=5.0, label="FATO 03 / 06", title="2,6 milhões de pessoas",
         body="Foi o público em Copacabana na última virada, segundo a Riotur."),
    dict(kind="bambu", dur=5.0, label="FATO 04 / 06", title="Tudo começou com bambu",
         body="Na China, há uns 2 mil anos, bambu no fogo estourava com um estalo."),
    dict(kind="polvora", dur=5.0, label="FATO 05 / 06", title="Pólvora: século 9",
         body="Diz a lenda que alquimistas chineses buscavam o elixir da imortalidade."),
    dict(kind="cores", dur=5.0, label="FATO 06 / 06", title="A cor vem do metal",
         body="Estrôncio = vermelho, bário = verde, cobre = azul. O azul é o mais difícil!"),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual fato te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = Z.SCENES = SCENES

def s(v): return v * S2

def burst(d, cx, cy, R, age, col, n=22, seed=0):
    """explosão radial: age 0..1 (expansão e desbotamento)."""
    if age <= 0 or age >= 1: return
    rr = R * ease_out(min(1, age / 0.6))
    a = int(255 * (1 - max(0, (age - 0.55) / 0.45)))
    drop = 60 * age * age
    for i in range(n):
        ang = i * 2 * math.pi / n + seed
        x = cx + rr * math.cos(ang); y = cy + rr * math.sin(ang) + drop
        x2 = cx + rr * 0.72 * math.cos(ang); y2 = cy + rr * 0.72 * math.sin(ang) + drop * 0.7
        d.line([(s(x2), s(y2)), (s(x), s(y))], fill=col + (a,), width=int(s(7)))
        r = 9
        d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=col + (a,))
    if age < 0.25:
        g = 1 - age / 0.25
        d.ellipse((s(cx - 40 * g), s(cy - 40 * g), s(cx + 40 * g), s(cy + 40 * g)), fill=(255, 255, 230, int(220 * g)))

def show(d, gt, spots, period=1.8, R=170, cols=BCOLS):
    """várias explosões em loop, defasadas."""
    for k, (x, y) in enumerate(spots):
        age = ((gt + k * 0.53) % period) / period * 1.25
        burst(d, x, y, R, age, cols[k % len(cols)], seed=k * 0.4)

def sea(d, y0, gt, x0=40, x1=1040, y1=1010):
    box(d, x0, y0, x1, y1, SEA, SEA2)
    for k in range(4):
        yy = y0 + 22 + k * 40
        pts = [(s(x), s(yy + 6 * math.sin(x / 50 + gt * 2 + k))) for x in range(x0, x1 + 1, 20)]
        d.line(pts, fill=(120, 170, 230, 110), width=int(s(4)))

def barge(d, x, y, w=60):
    d.polygon([(s(x - w / 2), s(y)), (s(x + w / 2), s(y)), (s(x + w * 0.38), s(y + 16)), (s(x - w * 0.38), s(y + 16))], fill=(70, 60, 60))
    d.rectangle((s(x - w * 0.3), s(y - 10), s(x + w * 0.3), s(y)), fill=(110, 100, 100))

def note(d, x, y, sc=1.0, col=WHITE):
    d.ellipse((s(x - 18 * sc), s(y - 12 * sc), s(x + 18 * sc), s(y + 12 * sc)), fill=col)
    d.rectangle((s(x + 12 * sc), s(y - 70 * sc), s(x + 18 * sc), s(y)), fill=col)
    d.polygon([(s(x + 18 * sc), s(y - 70 * sc)), (s(x + 46 * sc), s(y - 52 * sc)), (s(x + 18 * sc), s(y - 46 * sc))], fill=col)

def person(d, x, y, sc, col):
    d.ellipse((s(x - 9 * sc), s(y - 30 * sc), s(x + 9 * sc), s(y - 12 * sc)), fill=col)
    d.rounded_rectangle((s(x - 12 * sc), s(y - 12 * sc), s(x + 12 * sc), s(y + 22 * sc)), radius=s(8 * sc), fill=col)

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind == "hook":
        box(d, 40, 120, 1040, 1010, NIGHT, NIGHT2)
        show(d, gt, [(280, 360), (620, 280), (460, 560), (820, 470)], R=160)
        sea(d, 820, gt)
        k = ease_back((u - 0.3) / 0.3)
        if k > 0: pill(d, 400, 190, 470, 100, "VIRADA 2027", 60, k=k)
        paste_crow(img, s(880), s(800) + bob, s(230), gt, angle=tilt, flip=True)
    elif kind == "balsas":
        box(d, 40, 120, 1040, 1010, NIGHT, NIGHT2)
        nb = int(19 * ease_out(min(1, u / 0.5)))
        pos = [(80 + i * 48, 790 + (i % 2) * 22) for i in range(19)]
        show(d, gt, [(pos[i][0], 330 + (i % 3) * 120) for i in range(0, 19, 3)], R=110, period=1.6)
        sea(d, 760, gt)
        for i in range(nb): barge(d, pos[i][0], pos[i][1], 40)
        box(d, 40, 900, 1040, 1010, SAND, (210, 180, 130))
        k = ease_back((u - 0.25) / 0.3)
        if k > 0: pill(d, 300, 200, 360, 110, "12 MIN", 70, k=k)
        k2 = ease_back((u - 0.45) / 0.3)
        if k2 > 0: pill(d, 760, 200, 360, 100, "19 BALSAS", 54, bg=WHITE, k=k2)
        paste_crow(img, s(930), s(900) + bob, s(150), gt, angle=tilt * 0.5, flip=True)
    elif kind == "disparos":
        box(d, 40, 120, 1040, 1010, NIGHT, NIGHT2)
        show(d, gt, [(250, 330), (520, 260), (790, 340), (380, 520), (680, 500)], R=130, period=1.4)
        # painel/computador genérico de controle
        d.rounded_rectangle((s(180), s(700), s(640), s(960)), radius=s(20), fill=(45, 45, 70))
        d.rounded_rectangle((s(205), s(725), s(615), s(900)), radius=s(10), fill=(20, 25, 45))
        for b in range(14):
            hh = 20 + 70 * abs(math.sin(gt * 5 + b * 0.8))
            d.rectangle((s(225 + b * 27), s(890 - hh), s(243 + b * 27), s(890)), fill=BCOLS[b % 6])
        d.rectangle((s(380), s(960), s(440), s(990)), fill=(45, 45, 70))
        for j in range(3):
            note(d, 720 + j * 90, 860 - 30 * math.sin(gt * 3 + j), 0.9, [GOLD, PINK, WHITE][j])
        k = ease_back((u - 0.25) / 0.3)
        if k > 0: pill(d, 520, 200, 560, 110, "+ 24 MIL", 70, k=k)
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0: pill(d, 420, 640, 400, 80, "AUTOMÁTICO", 44, bg=WHITE, k=k2)
        paste_crow(img, s(940), s(640) + bob, s(150), gt, angle=tilt * 0.5, flip=True)
    elif kind == "publico":
        box(d, 40, 120, 1040, 1010, NIGHT, NIGHT2)
        show(d, gt, [(300, 320), (700, 300), (500, 450)], R=140)
        sea(d, 600, gt, y1=700)
        box(d, 40, 700, 1040, 1010, SAND, (210, 180, 130))
        rnd = random.Random(5)
        nshow = ease_out(min(1, u / 0.6))
        for row in range(7):
            for c in range(22):
                if rnd.random() > nshow: continue
                x = 60 + c * 45 + (row % 2) * 22 + rnd.uniform(-6, 6)
                y = 750 + row * 38 + math.sin(gt * 6 + c + row) * 3
                person(d, x, y, 0.8 + row * 0.06, lerp(WHITE, (200, 190, 230), rnd.random() * 0.6))
        k = ease_back((u - 0.3) / 0.3)
        if k > 0: pill(d, 500, 190, 620, 110, "2,6 MILHÕES", 70, k=k)
        paste_crow(img, s(930), s(520) + bob, s(150), gt, angle=tilt * 0.5, flip=True)
    elif kind == "bambu":
        # gomos de bambu no fogo
        fire(d, 430, 960, 1.4, gt)
        for j, (x0, ang) in enumerate([(300, -0.25), (450, 0.1), (560, -0.1)]):
            L_ = 420
            x1 = x0 + L_ * math.sin(ang); y1 = 960 - L_ * math.cos(ang)
            d.line([(s(x0), s(960)), (s(x1), s(y1))], fill=BAMBOO, width=int(s(46)))
            for t in (0.3, 0.6, 0.9):
                xx = x0 + (x1 - x0) * t; yy = 960 + (y1 - 960) * t
                d.line([(s(xx - 26), s(yy)), (s(xx + 26), s(yy))], fill=BAMBOO2, width=int(s(8)))
        age = (gt % 1.2) / 1.2 * 1.25
        burst(d, 470, 470, 200, age, GOLD, n=16)
        k = ease_back((u - 0.35) / 0.3)
        if k > 0: pill(d, 470, 230, 320, 120, "POW!", 80, bg=RED, fg=WHITE, k=k)
        k2 = ease_back((u - 0.55) / 0.3)
        if k2 > 0: pill(d, 780, 360, 360, 86, "~2 MIL ANOS", 46, bg=WHITE, k=k2)
        paste_crow(img, s(880), s(800) + bob, s(200), gt, angle=tilt * 0.5, flip=True)
    elif kind == "polvora":
        # frasco de alquimista borbulhando
        cx, cy = 420, 700
        d.rectangle((s(cx - 40), s(cy - 300), s(cx + 40), s(cy - 140)), fill=(200, 230, 255, 120))
        d.ellipse((s(cx - 210), s(cy - 190), s(cx + 210), s(cy + 230)), fill=(200, 230, 255, 120))
        lv = 0.55
        d.chord((s(cx - 200), s(cy - 180), s(cx + 200), s(cy + 220)), 20, 160, fill=(150, 90, 230, 230))
        d.ellipse((s(cx - 200), s(cy - 30), s(cx + 200), s(cy + 220)), fill=(150, 90, 230, 230))
        d.rectangle((s(cx - 55), s(cy - 330), s(cx + 55), s(cy - 300)), fill=(150, 110, 70))
        for b in range(7):
            ph = (gt * 0.8 + b * 0.37) % 1
            bx = cx - 120 + b * 40 + 10 * math.sin(gt * 3 + b); by = cy + 180 - ph * 520
            r = 10 + 8 * ph
            d.ellipse((s(bx - r), s(by - r), s(bx + r), s(by + r)), outline=(230, 210, 255, int(255 * (1 - ph))), width=int(s(4)))
        # brilhos
        for j in range(5):
            star(d, s(cx - 250 + j * 120), s(330 + 40 * math.sin(gt * 2 + j)), s(18), GOLD)
        k = ease_back((u - 0.3) / 0.3)
        if k > 0: pill(d, 420, 190, 440, 110, "SÉCULO 9", 70, k=k)
        k2 = ease_back((u - 0.55) / 0.3)
        if k2 > 0: pill(d, 780, 980, 400, 80, "ELIXIR?", 46, bg=WHITE, k=k2)
        paste_crow(img, s(880), s(720) + bob, s(200), gt, angle=tilt * 0.5, flip=True)
    elif kind == "cores":
        box(d, 40, 120, 1040, 1010, NIGHT, NIGHT2)
        items = [(220, 430, RED, "Sr", "ESTRÔNCIO"), (540, 330, GREEN, "Ba", "BÁRIO"), (860, 430, BLUE, "Cu", "COBRE")]
        for j, (x, y, col, sym, name) in enumerate(items):
            age = ((gt + j * 0.4) % 1.6) / 1.6 * 1.2
            burst(d, x, y, 140, age, col, n=20)
            k = ease_back((u - 0.15 - j * 0.15) / 0.3)
            if k > 0:
                d.rounded_rectangle((s(x - 70 * k), s(700 - 70 * k), s(x + 70 * k), s(700 + 70 * k)), radius=s(16), fill=col)
                if k > 0.7:
                    ctext(d, s(x), s(700 - 48), sym, s(70), WHITE)
                    ctext(d, s(x), s(790), name, s(36), WHITE)
        k = ease_back((u - 0.65) / 0.3)
        if k > 0: pill(d, 540, 930, 600, 96, "AZUL = O MAIS DIFÍCIL", 46, bg=BLUE, fg=WHITE, k=k)
        paste_crow(img, s(960), s(200) + bob, s(140), gt, angle=tilt * 0.5, flip=True)
    elif kind == "outro":
        box(d, 40, 120, 1040, 1010, NIGHT, NIGHT2)
        show(d, gt, [(260, 330), (560, 260), (380, 560)], R=150)
        sea(d, 820, gt)
        paste_crow(img, s(820), s(600) + bob, s(300), gt, angle=tilt, flip=True)
    return img.resize((W, LH), Image.LANCZOS)
L.illustration = C.illustration = E.illustration = Z.illustration = illustration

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
