"""Primeira pérola de náutilo confirmada (Current Biology, 21/12/2026), 28/12/2026 — baseado em make_flor.py
(mesmo corvo, fundo roxo, 6 fatos). Ilustrações originais desenhadas com PIL."""
import math, sys, os, random
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_arvorecosmica import pill, panel, sun, s, DARKT, BLUE, ICE, GREEN, SUN, ORANGE, GREY

SHELL = (250, 235, 215); STRIPE = (190, 100, 60); BODY = (235, 170, 140); PEARL = (255, 248, 230)
SEA = (40, 90, 160); OYST = (160, 150, 140); OYIN = (225, 225, 235); DNA1 = (120, 230, 255); DNA2 = (255, 150, 200)
SUBM = (255, 200, 60); RED = (240, 90, 90); PAPER = (240, 225, 185); INK = (110, 80, 50)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA AGORA", title="A primeira pérola de náutilo!",
         body="Um bicho do mar de 500 milhões de anos."),
    dict(kind="polvo", dur=5.0, label="FATO 01 / 06", title="Pérola de parente do polvo",
         body="Até agora, só ostras e mexilhões eram famosos por pérolas."),
    dict(kind="mist", dur=5.0, label="FATO 02 / 06", title="Mistério de mais de 300 anos",
         body="Em 1705, um naturalista já falava de uma pedrinha brilhante."),
    dict(kind="botao", dur=5.0, label="FATO 03 / 06", title="Do tamanho de um botão",
         body="Cerca de 1,5 cm. Por fora, igual a uma pérola de ostra."),
    dict(kind="dna", dur=5.0, label="FATO 04 / 06", title="A prova veio do DNA",
         body="1,7 mg de pó: DNA de náutilo, nada de ostra."),
    dict(kind="bomba", dur=5.0, label="FATO 05 / 06", title="Datada pelas bombas atômicas",
         body="O carbono dos testes nucleares mostra: 2ª metade do século 20."),
    dict(kind="camaras", dur=5.0, label="FATO 06 / 06", title="90 braços e um submarino",
         body="Sem ventosas. A concha tem ~30 câmaras com gás."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual curiosidade te surpreendeu?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES

def nautilus(d, cx, cy, r, gt, k=1.0, cut=False, arms=True):
    """náutilo genérico: concha espiral listrada + capuz + braços."""
    r *= k
    if r < 3: return
    # braços (à esquerda)
    if arms:
        for i in range(12):
            a = math.pi + (i - 5.5) * 0.09
            L_ = r * (0.75 + 0.12 * math.sin(gt * 2 + i))
            x0, y0 = cx - r * 0.55, cy + r * 0.15
            pts = []
            for t in range(6):
                tt = t / 5
                pts.append((s(x0 + math.cos(a) * L_ * tt), s(y0 + math.sin(a) * L_ * tt + math.sin(gt * 3 + i + tt * 3) * r * 0.05 * tt)))
            d.line(pts, fill=BODY, width=int(s(max(2, r * 0.045))))
        d.ellipse((s(cx - r * 0.8), s(cy - r * 0.25), s(cx - r * 0.3), s(cy + r * 0.45)), fill=BODY)
        d.ellipse((s(cx - r * 0.62), s(cy - r * 0.05), s(cx - r * 0.5), s(cy + r * 0.07)), fill=DARKT)
    # concha
    d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), fill=SHELL)
    if cut:
        # câmaras internas (espiral de septos)
        for i in range(22):
            a0 = i * 0.42
            rr = r * 0.95 * math.exp(-a0 / 7.5)
            rr2 = r * 0.95 * math.exp(-(a0 + 0.42) / 7.5)
            x1, y1 = cx + math.cos(-a0) * rr * 0.98, cy + math.sin(-a0) * rr * 0.98
            x2, y2 = cx + math.cos(-a0) * rr * 0.45, cy + math.sin(-a0) * rr * 0.45
            if i > 2:
                d.line([(s(x1), s(y1)), (s(x2), s(y2))], fill=STRIPE, width=int(s(max(2, r * 0.025))))
        pts = [(s(cx + math.cos(-t * 0.1) * r * 0.95 * math.exp(-t * 0.1 / 7.5)), s(cy + math.sin(-t * 0.1) * r * 0.95 * math.exp(-t * 0.1 / 7.5))) for t in range(0, 140)]
        d.line(pts, fill=STRIPE, width=int(s(max(2, r * 0.03))))
        # gás brilhando nas câmaras
        for i in range(6):
            a = -(1.6 + i * 0.85); rr = r * 0.6 * math.exp(-(1.6 + i * 0.85) / 7.5)
            br = r * 0.07 * (0.8 + 0.3 * math.sin(gt * 3 + i))
            x, y = cx + math.cos(a) * rr, cy + math.sin(a) * rr
            d.ellipse((s(x - br), s(y - br), s(x + br), s(y + br)), fill=(150, 220, 255, 150))
    else:
        for i in range(7):
            a = -0.4 - i * 0.55
            x1, y1 = cx + math.cos(a) * r * 0.97, cy + math.sin(a) * r * 0.97
            x2, y2 = cx + math.cos(a + 0.35) * r * 0.35, cy + math.sin(a + 0.35) * r * 0.35
            d.line([(s(x1), s(y1)), (s(x2), s(y2))], fill=STRIPE, width=int(s(max(3, r * 0.08))))
        d.ellipse((s(cx - r * 0.16), s(cy - r * 0.16), s(cx + r * 0.16), s(cy + r * 0.16)), fill=(220, 200, 180))
    d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), outline=(200, 160, 120), width=int(s(max(2, r * 0.03))))

def pearl(d, x, y, r, gt=0, button=False):
    g = (math.sin(gt * 3) + 1) / 2
    if button:
        d.ellipse((s(x - r), s(y - r * 0.75), s(x + r), s(y + r * 0.75)), fill=PEARL)
    else:
        d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=PEARL)
    d.ellipse((s(x - r * 0.55), s(y - r * 0.55), s(x - r * 0.1), s(y - r * 0.2)), fill=(255, 255, 255, 220))
    star(d, s(x + r * 0.9), s(y - r * 0.9), s(r * 0.35 * (0.6 + 0.4 * g)), (255, 255, 255))

def oyster(d, x, y, r, open_k=1.0):
    d.ellipse((s(x - r), s(y - r * 0.45), s(x + r), s(y + r * 0.45)), fill=OYST)
    d.ellipse((s(x - r * 0.85), s(y - r * 0.3), s(x + r * 0.85), s(y + r * 0.35)), fill=OYIN)
    d.pieslice((s(x - r), s(y - r * 0.45 - r * 0.8 * open_k), s(x + r), s(y - r * 0.45 + r * 0.8 * open_k)), 180, 360, fill=(140, 130, 120))

def octopus(d, x, y, r, gt):
    for i in range(6):
        a = math.pi * 0.15 + i * math.pi * 0.14
        pts = [(s(x + math.cos(a) * r * 0.5 * t + math.sin(gt * 3 + i + t * 4) * r * 0.08), s(y + r * 0.3 + math.sin(a) * r * 1.1 * t)) for t in [j / 6 for j in range(7)]]
        d.line(pts, fill=(200, 110, 200), width=int(s(r * 0.13)))
    d.ellipse((s(x - r * 0.6), s(y - r * 0.7), s(x + r * 0.6), s(y + r * 0.5)), fill=(210, 120, 210))
    for ex in (-0.22, 0.22):
        d.ellipse((s(x + ex * r - r * 0.1), s(y - r * 0.15), s(x + ex * r + r * 0.1), s(y + r * 0.05)), fill=WHITE)
        d.ellipse((s(x + ex * r - r * 0.04), s(y - r * 0.09), s(x + ex * r + r * 0.04), s(y - r * 0.01)), fill=DARKT)

def scroll(d, x, y, w, h):
    d.rounded_rectangle((s(x - w / 2), s(y - h / 2), s(x + w / 2), s(y + h / 2)), radius=s(18), fill=PAPER)
    d.ellipse((s(x - w / 2 - 25), s(y - h / 2 - 10), s(x - w / 2 + 25), s(y + h / 2 + 10)), fill=(215, 195, 150))
    d.ellipse((s(x + w / 2 - 25), s(y - h / 2 - 10), s(x + w / 2 + 25), s(y + h / 2 + 10)), fill=(215, 195, 150))
    for i in range(5):
        yy = y - h / 2 + 50 + i * (h - 100) / 4
        d.line([(s(x - w / 2 + 50), s(yy)), (s(x + w / 2 - 60 - (i % 2) * 60), s(yy))], fill=INK, width=int(s(5)))

def dna(d, x, y, h, gt, col1=DNA1, col2=DNA2):
    for i in range(18):
        t = i / 17
        yy = y - h / 2 + t * h
        ph = gt * 2 + t * 6
        x1 = x + math.sin(ph) * 70; x2 = x - math.sin(ph) * 70
        d.line([(s(x1), s(yy)), (s(x2), s(yy))], fill=(255, 255, 255, 120), width=int(s(4)))
        d.ellipse((s(x1 - 11), s(yy - 11), s(x1 + 11), s(yy + 11)), fill=col1)
        d.ellipse((s(x2 - 11), s(yy - 11), s(x2 + 11), s(yy + 11)), fill=col2)

def check(d, x, y, r, ok=True):
    d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=(GREEN if ok else RED))
    if ok:
        d.line([(s(x - r * 0.45), s(y)), (s(x - r * 0.1), s(y + r * 0.38)), (s(x + r * 0.5), s(y - r * 0.4))], fill=WHITE, width=int(s(r * 0.22)))
    else:
        d.line([(s(x - r * 0.4), s(y - r * 0.4)), (s(x + r * 0.4), s(y + r * 0.4))], fill=WHITE, width=int(s(r * 0.22)))
        d.line([(s(x - r * 0.4), s(y + r * 0.4)), (s(x + r * 0.4), s(y - r * 0.4))], fill=WHITE, width=int(s(r * 0.22)))

def atom(d, x, y, r, gt):
    for k in range(3):
        a = gt * 0.8 + k * math.pi / 3
        pts = []
        for t in range(40):
            th = t / 39 * 2 * math.pi
            px, py = math.cos(th) * r, math.sin(th) * r * 0.35
            pts.append((s(x + px * math.cos(a) - py * math.sin(a)), s(y + px * math.sin(a) + py * math.cos(a))))
        d.line(pts, fill=DNA1, width=int(s(6)))
        th = gt * 3 + k * 2
        px, py = math.cos(th) * r, math.sin(th) * r * 0.35
        ex, ey = x + px * math.cos(a) - py * math.sin(a), y + px * math.sin(a) + py * math.cos(a)
        d.ellipse((s(ex - 12), s(ey - 12), s(ex + 12), s(ey + 12)), fill=SUBM)
    d.ellipse((s(x - 26), s(y - 26), s(x + 26), s(y + 26)), fill=ORANGE)

def bubbles(d, gt, n=10, x0=80, x1=1000, y0=300, y1=1000):
    rnd = random.Random(4)
    for i in range(n):
        x = rnd.uniform(x0, x1); sp = rnd.uniform(40, 90); r = rnd.uniform(6, 16)
        y = y1 - ((gt * sp + rnd.uniform(0, 800)) % (y1 - y0))
        d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), outline=(200, 230, 255, 140), width=int(s(3)))

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    panel(d, 40, 120, 1040, 1010)
    sw = math.sin(gt * 1.3) * 10
    if kind == "hook":
        d.rounded_rectangle((s(70), s(320), s(1010), s(980)), radius=s(30), fill=SEA + (110,))
        bubbles(d, gt, 9, 90, 990, 340, 970)
        k = ease_out(min(1, u / 0.4))
        nautilus(d, 520, 620 + sw, 210, gt, k=k)
        k2 = ease_back((u - 0.35) / 0.3)
        if k2 > 0: pearl(d, 800, 470, 55 * k2, gt)
        k3 = ease_back((u - 0.45) / 0.3)
        if k3 > 0: pill(d, 540, 220, 720, 104, "1ª PÉROLA DE NÁUTILO", 50, k=k3)
        paste_crow(img, s(880), s(860) + bob, s(330), gt, angle=tilt, flip=True)
    elif kind == "polvo":
        octopus(d, 280, 520 + sw, 140, gt)
        k = ease_back((u - 0.1) / 0.3)
        if k > 0: pill(d, 280, 780, 300, 76, "polvo", 40, bg=WHITE, k=k)
        k2 = ease_back((u - 0.25) / 0.3)
        if k2 > 0:
            nautilus(d, 720, 520 - sw, 150, gt, k=k2)
            pill(d, 720, 780, 300, 76, "náutilo", 40, bg=WHITE, k=k2)
            d.line([(s(420), s(520)), (s(540), s(520))], fill=WHITE, width=int(s(6)))
        k3 = ease_back((u - 0.4) / 0.3)
        if k3 > 0: pearl(d, 880, 380, 40 * k3, gt)
        k4 = ease_back((u - 0.5) / 0.3)
        if k4 > 0: pill(d, 540, 220, 600, 104, "PARENTES!", 66, k=k4)
        paste_crow(img, s(170), s(900) + bob, s(220), gt, angle=tilt * 0.5)
    elif kind == "mist":
        k = ease_out(min(1, u / 0.4))
        scroll(d, 440, 600, 520 * max(0.05, k), 380)
        k2 = ease_back((u - 0.3) / 0.3)
        if k2 > 0:
            nautilus(d, 800, 520, 110, gt, k=k2)
            pearl(d, 820, 720, 34 * k2, gt)
        k3 = ease_back((u - 0.1) / 0.3)
        if k3 > 0: pill(d, 540, 220, 480, 110, "1705", 76, k=k3)
        k4 = ease_back((u - 0.5) / 0.3)
        if k4 > 0: pill(d, 440, 880, 420, 80, "+300 anos", 44, bg=WHITE, k=k4)
        paste_crow(img, s(880), s(880) + bob, s(220), gt, angle=tilt * 0.5, flip=True)
    elif kind == "botao":
        k = ease_back((u - 0.05) / 0.3)
        if k > 0: pearl(d, 330, 560, 150 * k, gt, button=True)
        # régua de 1,5 cm
        k2 = ease_out(min(1, max(0, (u - 0.2) / 0.3)))
        if k2 > 0:
            d.rectangle((s(180), s(760), s(180 + 300 * k2), s(800)), fill=SUBM)
            for i in range(16):
                if i * 20 <= 300 * k2:
                    hh = 30 if i % 5 == 0 else 16
                    d.line([(s(180 + i * 20), s(760)), (s(180 + i * 20), s(760 + hh))], fill=DARKT, width=int(s(3)))
            pill(d, 330, 860, 260, 74, "≈ 1,5 cm", 40, bg=WHITE, k=k2)
        k3 = ease_back((u - 0.35) / 0.3)
        if k3 > 0:
            oyster(d, 780, 600, 160 * k3, 0.6)
            pearl(d, 780, 560, 40 * k3, gt)
            pill(d, 780, 760, 300, 74, "ostra", 40, bg=WHITE, k=k3)
            pill(d, 560, 560, 100, 90, "=", 60, bg=WHITE, k=k3)
        k4 = ease_back((u - 0.5) / 0.3)
        if k4 > 0: pill(d, 540, 220, 560, 104, "BOTÃO", 70, k=k4)
        paste_crow(img, s(880), s(910) + bob, s(200), gt, angle=tilt * 0.5, flip=True)
    elif kind == "dna":
        pearl(d, 230, 560, 100, gt, button=True)
        k = ease_out(min(1, max(0, (u - 0.1) / 0.3)))
        for i in range(8):
            px = 230 + 100 + k * (80 + i * 14); py = 560 + math.sin(i * 1.7) * 30 + k * 60
            d.ellipse((s(px - 6), s(py - 6), s(px + 6), s(py + 6)), fill=PEARL)
        k2 = ease_back((u - 0.25) / 0.3)
        if k2 > 0: dna(d, 560, 570, 420 * k2, gt)
        k3 = ease_back((u - 0.45) / 0.3)
        if k3 > 0:
            nautilus(d, 840, 440, 75, gt, k=k3, arms=False); check(d, 940, 520, 34 * k3, True)
            oyster(d, 840, 700, 85 * k3, 0.3); check(d, 940, 740, 34 * k3, False)
        k4 = ease_back((u - 0.05) / 0.3)
        if k4 > 0: pill(d, 540, 220, 520, 104, "1,7 mg", 70, k=k4)
        paste_crow(img, s(170), s(900) + bob, s(210), gt, angle=tilt * 0.5)
    elif kind == "bomba":
        k = ease_back((u - 0.05) / 0.3)
        if k > 0: atom(d, 320, 560, 170 * k, gt)
        k2 = ease_back((u - 0.3) / 0.3)
        if k2 > 0:
            d.line([(s(530), s(560)), (s(620), s(560))], fill=WHITE, width=int(s(8)))
            d.polygon([(s(645), s(560)), (s(615), s(535)), (s(615), s(585))], fill=WHITE)
            pearl(d, 800, 560, 90 * k2, gt, button=True)
        k3 = ease_back((u - 0.15) / 0.3)
        if k3 > 0: pill(d, 540, 220, 600, 104, "CARBONO-14", 64, k=k3)
        k4 = ease_back((u - 0.5) / 0.3)
        if k4 > 0: pill(d, 560, 820, 560, 84, "depois de 1950", 46, bg=WHITE, k=k4)
        paste_crow(img, s(880), s(910) + bob, s(200), gt, angle=tilt * 0.5, flip=True)
    elif kind == "camaras":
        nautilus(d, 520, 600 + sw * 0.5, 250, gt, cut=True)
        k = ease_back((u - 0.15) / 0.3)
        if k > 0: pill(d, 860, 420, 280, 80, "~30 câmaras", 38, bg=WHITE, k=k)
        k2 = ease_back((u - 0.3) / 0.3)
        if k2 > 0: pill(d, 230, 900, 330, 80, "90 braços", 40, bg=WHITE, k=k2)
        k3 = ease_back((u - 0.05) / 0.3)
        if k3 > 0: pill(d, 540, 220, 640, 104, "SUBMARINO VIVO", 58, k=k3)
        paste_crow(img, s(880), s(880) + bob, s(220), gt, angle=tilt * 0.5, flip=True)
    elif kind == "outro":
        d.rounded_rectangle((s(70), s(320), s(1010), s(980)), radius=s(30), fill=SEA + (110,))
        bubbles(d, gt, 8, 90, 600, 340, 970)
        nautilus(d, 360, 620 + sw, 170, gt)
        pearl(d, 560, 420, 40, gt)
        paste_crow(img, s(840), s(620) + bob, s(500), gt, angle=tilt, flip=True)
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
