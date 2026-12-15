"""Vespas reconhecem rostos: estudo na revista Cell (23/11/2026, Cornell) achou neurônios de rosto na vespa-de-papel
Polistes fuscatus — baseado em make_morcego.py (mesmo corvo, fundo roxo, 6 fatos). Ilustrações originais com PIL."""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp
from make_rubin import pill, starfield, s, DARKT

WY = (255, 200, 40); WB = (35, 25, 30); WR = (150, 85, 45); WR_D = (110, 60, 35)
EYE = (70, 40, 35); WING = (210, 230, 255, 120)
GREEN = (90, 220, 120); RED = (255, 90, 90); SKY_BLUE = (150, 210, 255)
PAPER = (205, 195, 175); PAPER_D = (165, 155, 140)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="Vespas reconhecem rostos!",
         body="6 curiosidades sobre a vespa que lembra de cada cara"),
    dict(kind="cerebro", dur=5.0, label="FATO 01 / 06", title="Células que amam rostos",
         body="No cérebro dela, neurônios disparam ao ver outra vespa de frente."),
    dict(kind="perfil", dur=5.0, label="FATO 02 / 06", title="De lado? Nem ligam",
         body="Vespa de perfil ou rosto de outro inseto quase não ativa essas células."),
    dict(kind="arroz", dur=5.0, label="FATO 03 / 06", title="Cérebro de um grão de arroz",
         body="Cerca de 1 milhão de neurônios. O nosso tem bilhões!"),
    dict(kind="manchas", dur=5.0, label="FATO 04 / 06", title="Cada rosto é único",
         body="Manchas amarelas, marrons e pretas mudam de uma vespa para outra."),
    dict(kind="memoria", dur=5.0, label="FATO 05 / 06", title="Memória de 1 semana",
         body="Elas lembram de uma colega por pelo menos 7 dias."),
    dict(kind="pintura", dur=5.0, label="FATO 06 / 06", title="Rosto pintado = briga",
         body="Cientistas pintaram rostos e as colegas do ninho atacaram."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual curiosidade te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES


def wasp_face(d, cx, cy, sc, pattern=0, gt=0.0, paint=None):
    """Rosto de vespa de frente (desenho original): cabeça triangular arredondada, olhos compostos, antenas, manchas."""
    # antenas
    for sgn in (-1, 1):
        wob = math.sin(gt * 2.5 + sgn) * 8 * sc
        p = [(cx + sgn * 18 * sc, cy - 80 * sc), (cx + sgn * 50 * sc + wob, cy - 170 * sc),
             (cx + sgn * 110 * sc + wob, cy - 215 * sc)]
        d.line([(s(x), s(y)) for x, y in p], fill=WB, width=int(s(9 * sc)) + 1, joint="curve")
        d.ellipse((s(p[2][0] - 10 * sc), s(p[2][1] - 10 * sc), s(p[2][0] + 10 * sc), s(p[2][1] + 10 * sc)), fill=WR)
    # cabeça
    head = [(cx - 120 * sc, cy - 70 * sc), (cx + 120 * sc, cy - 70 * sc), (cx + 95 * sc, cy + 40 * sc),
            (cx + 40 * sc, cy + 120 * sc), (cx - 40 * sc, cy + 120 * sc), (cx - 95 * sc, cy + 40 * sc)]
    d.polygon([(s(x), s(y)) for x, y in head], fill=WR)
    d.ellipse((s(cx - 125 * sc), s(cy - 120 * sc), s(cx + 125 * sc), s(cy + 10 * sc)), fill=WR)
    # olhos compostos
    for sgn in (-1, 1):
        ex = cx + sgn * 92 * sc
        d.ellipse((s(ex - 42 * sc), s(cy - 105 * sc), s(ex + 42 * sc), s(cy + 55 * sc)), fill=EYE)
        d.ellipse((s(ex - 16 * sc - sgn * 8 * sc), s(cy - 80 * sc), s(ex + 2 * sc - sgn * 8 * sc), s(cy - 52 * sc)), fill=(200, 160, 140, 160))
    # manchas (variam por padrão)
    if pattern == 0:
        d.polygon([(s(cx - 45 * sc), s(cy + 10 * sc)), (s(cx + 45 * sc), s(cy + 10 * sc)), (s(cx + 30 * sc), s(cy + 100 * sc)), (s(cx - 30 * sc), s(cy + 100 * sc))], fill=WY)
        d.ellipse((s(cx - 14 * sc), s(cy + 30 * sc), s(cx + 14 * sc), s(cy + 60 * sc)), fill=WB)
        d.ellipse((s(cx - 30 * sc), s(cy - 70 * sc), s(cx + 30 * sc), s(cy - 30 * sc)), fill=WY)
    elif pattern == 1:
        d.polygon([(s(cx - 50 * sc), s(cy + 5 * sc)), (s(cx + 50 * sc), s(cy + 5 * sc)), (s(cx + 32 * sc), s(cy + 100 * sc)), (s(cx - 32 * sc), s(cy + 100 * sc))], fill=WY)
        d.rectangle((s(cx - 8 * sc), s(cy + 5 * sc), s(cx + 8 * sc), s(cy + 100 * sc)), fill=WB)
        for sgn in (-1, 1):
            d.ellipse((s(cx + sgn * 38 * sc - 12 * sc), s(cy - 60 * sc), s(cx + sgn * 38 * sc + 12 * sc), s(cy - 36 * sc)), fill=WY)
    elif pattern == 2:
        d.polygon([(s(cx - 40 * sc), s(cy + 15 * sc)), (s(cx + 40 * sc), s(cy + 15 * sc)), (s(cx + 28 * sc), s(cy + 100 * sc)), (s(cx - 28 * sc), s(cy + 100 * sc))], fill=WB)
        d.ellipse((s(cx - 22 * sc), s(cy + 35 * sc), s(cx + 22 * sc), s(cy + 75 * sc)), fill=WY)
        d.polygon([(s(cx), s(cy - 80 * sc)), (s(cx + 28 * sc), s(cy - 30 * sc)), (s(cx - 28 * sc), s(cy - 30 * sc))], fill=WY)
    else:
        d.polygon([(s(cx - 45 * sc), s(cy + 10 * sc)), (s(cx + 45 * sc), s(cy + 10 * sc)), (s(cx + 30 * sc), s(cy + 100 * sc)), (s(cx - 30 * sc), s(cy + 100 * sc))], fill=WY)
        for sgn in (-1, 1):
            d.ellipse((s(cx + sgn * 16 * sc - 10 * sc), s(cy + 40 * sc), s(cx + sgn * 16 * sc + 10 * sc), s(cy + 62 * sc)), fill=WB)
    # mandíbulas
    for sgn in (-1, 1):
        d.polygon([(s(cx + sgn * 10 * sc), s(cy + 112 * sc)), (s(cx + sgn * 42 * sc), s(cy + 108 * sc)), (s(cx + sgn * 18 * sc), s(cy + 140 * sc))], fill=WB)
    if paint is not None:
        d.ellipse((s(cx - 50 * sc), s(cy - 5 * sc), s(cx + 50 * sc), s(cy + 75 * sc)), fill=paint)


def wasp_side(d, cx, cy, sc, gt, flip=False):
    """Vespa de perfil (corpo listrado amarelo e preto, cintura fina, asas batendo)."""
    sg = -1 if flip else 1
    X = lambda v: cx + sg * v * sc
    # asas
    f = abs(math.sin(gt * 30))
    for k in (0, 1):
        d.ellipse((s(X(-40) - 70 * sc), s(cy - (95 + 30 * f + k * 12) * sc), s(X(-40) + 70 * sc), s(cy - (20 - k * 6) * sc)), fill=WING)
    # abdome listrado
    ax = X(-120)
    d.ellipse((s(ax - 85 * sc), s(cy - 45 * sc), s(ax + 85 * sc), s(cy + 50 * sc)), fill=WY)
    for k in range(3):
        xx = ax + sg * (-45 + k * 40) * sc
        d.rectangle((s(xx - 10 * sc), s(cy - 40 * sc), s(xx + 10 * sc), s(cy + 45 * sc)), fill=WB)
    d.polygon([(s(X(-200)), s(cy)), (s(X(-235)), s(cy + 5 * sc)), (s(X(-200)), s(cy + 14 * sc))], fill=WB)
    # tórax
    d.ellipse((s(X(-30) - 42 * sc), s(cy - 40 * sc), s(X(-30) + 42 * sc), s(cy + 40 * sc)), fill=WR)
    # cabeça
    d.ellipse((s(X(40) - 36 * sc), s(cy - 42 * sc), s(X(40) + 36 * sc), s(cy + 30 * sc)), fill=WR)
    d.ellipse((s(X(46) - 16 * sc), s(cy - 34 * sc), s(X(46) + 16 * sc), s(cy + 10 * sc)), fill=EYE)
    d.line([(s(X(58)), s(cy - 34 * sc)), (s(X(100)), s(cy - 95 * sc))], fill=WB, width=int(s(6 * sc)) + 1)
    # pernas
    for k in range(3):
        x0 = X(-50 + k * 22)
        d.line([(s(x0), s(cy + 30 * sc)), (s(x0 - sg * 10 * sc), s(cy + 85 * sc))], fill=WB, width=int(s(5 * sc)) + 1)


def fly_face(d, cx, cy, sc):
    """Rosto genérico de mosca (olhos vermelhos enormes)."""
    d.ellipse((s(cx - 90 * sc), s(cy - 80 * sc), s(cx + 90 * sc), s(cy + 90 * sc)), fill=(70, 70, 80))
    for sgn in (-1, 1):
        d.ellipse((s(cx + sgn * 55 * sc - 60 * sc), s(cy - 85 * sc), s(cx + sgn * 55 * sc + 60 * sc), s(cy + 40 * sc)), fill=(190, 50, 50))
    d.rectangle((s(cx - 10 * sc), s(cy + 40 * sc), s(cx + 10 * sc), s(cy + 110 * sc)), fill=(50, 50, 55))


def check(d, x, y, r, ok):
    col = GREEN if ok else RED
    d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=col)
    w = int(s(r * 0.22))
    if ok:
        d.line([(s(x - r * 0.45), s(y)), (s(x - r * 0.1), s(y + r * 0.38)), (s(x + r * 0.5), s(y - r * 0.4))], fill=WHITE, width=w, joint="curve")
    else:
        d.line([(s(x - r * 0.4), s(y - r * 0.4)), (s(x + r * 0.4), s(y + r * 0.4))], fill=WHITE, width=w)
        d.line([(s(x - r * 0.4), s(y + r * 0.4)), (s(x + r * 0.4), s(y - r * 0.4))], fill=WHITE, width=w)


def brain(d, cx, cy, sc, gt, fire=1.0):
    d.ellipse((s(cx - 170 * sc), s(cy - 110 * sc), s(cx + 170 * sc), s(cy + 110 * sc)), fill=(240, 170, 190))
    for k in range(5):
        xx = cx - 120 * sc + k * 60 * sc
        d.arc((s(xx - 40 * sc), s(cy - 80 * sc), s(xx + 40 * sc), s(cy + 10 * sc)), 200, 340, fill=(200, 120, 150), width=int(s(6 * sc)))
        d.arc((s(xx - 40 * sc), s(cy - 10 * sc), s(xx + 40 * sc), s(cy + 80 * sc)), 20, 160, fill=(200, 120, 150), width=int(s(6 * sc)))
    pts = [(-90, -40), (-30, 20), (40, -30), (100, 30), (0, -60), (60, 60), (-70, 50)]
    for i, (px, py) in enumerate(pts):
        a = 0.5 + 0.5 * math.sin(gt * 8 + i * 1.3)
        r = (10 + 10 * a * fire) * sc
        x, y = cx + px * sc, cy + py * sc
        d.ellipse((s(x - r * 2), s(y - r * 2), s(x + r * 2), s(y + r * 2)), fill=YELLOW + (int(90 * a * fire),))
        d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=(255, 240, 150))
    for i in range(len(pts) - 1):
        (x1, y1), (x2, y2) = pts[i], pts[i + 1]
        d.line([(s(cx + x1 * sc), s(cy + y1 * sc)), (s(cx + x2 * sc), s(cy + y2 * sc))], fill=(255, 230, 120, int(150 * fire)), width=int(s(4 * sc)) + 1)


def nest(d, cx, cy, sc):
    d.line([(s(cx), s(cy - 260 * sc)), (s(cx), s(cy - 150 * sc))], fill=PAPER_D, width=int(s(14 * sc)))
    d.ellipse((s(cx - 200 * sc), s(cy - 170 * sc), s(cx + 200 * sc), s(cy + 60 * sc)), fill=PAPER)
    for r in range(3):
        for c in range(6 - (r % 2)):
            x = cx - 160 * sc + c * 62 * sc + (31 * sc if r % 2 else 0)
            y = cy - 100 * sc + r * 54 * sc
            hexp = [(x + 30 * sc * math.cos(math.radians(a)), y + 30 * sc * math.sin(math.radians(a))) for a in range(30, 390, 60)]
            d.polygon([(s(px), s(py)) for px, py in hexp], fill=PAPER_D, outline=(130, 120, 105))


def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        starfield(d, gt, 26, 900)
        wasp_face(d, 740, 470 + 10 * math.sin(gt * 1.5), 1.15, 0, gt)
        wasp_side(d, 760 + 80 * math.sin(gt * 0.9), 960 + 20 * math.sin(gt * 2), 0.55, gt, flip=True)
        paste_crow(img, s(280), s(760) + bob, s(470), gt, angle=tilt)
        for i, (sx, sy, r) in enumerate([(150, 140, 26), (520, 90, 16), (1000, 760, 18)]):
            kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
            star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))
    elif kind == "cerebro":
        starfield(d, gt, 14, 900, seed=5)
        wasp_face(d, 270, 480, 0.95, 1, gt)
        k = ease_out(min(1, max(0, (u - 0.15) / 0.3)))
        brain(d, 760, 380, 1.1, gt, fire=k)
        # "linha de visão" do rosto até o cérebro
        for i in range(5):
            ph = (gt * 1.2 + i * 0.2) % 1.0
            x = 420 + ph * 200
            d.ellipse((s(x - 9), s(440 - 9), s(x + 9), s(440 + 9)), fill=YELLOW + (int(220 * (1 - ph) * k),))
        k2 = ease_back((u - 0.4) / 0.3)
        if k2 > 0: pill(d, 760, 600, 420, 100, "NEURÔNIOS", 62, k=k2)
        paste_crow(img, s(860), s(870) + bob, s(250), gt, angle=tilt * 0.5, flip=True)
    elif kind == "perfil":
        starfield(d, gt, 14, 900, seed=7)
        cards = [(190, "de frente", True), (540, "de lado", False), (890, "outro inseto", False)]
        for i, (x, lab, ok) in enumerate(cards):
            k = ease_back((u - 0.05 - i * 0.15) / 0.3)
            if k <= 0: continue
            kk = min(1, k)
            d.rounded_rectangle((s(x - 160 * kk), s(170), s(x + 160 * kk), s(670)), radius=s(26), fill=(255, 255, 255, 40), outline=(255, 255, 255, 120), width=int(s(4)))
            if kk > 0.6:
                if i == 0: wasp_face(d, x, 400, 0.62, 0, gt)
                elif i == 1: wasp_side(d, x + 40, 400, 0.6, gt)
                else: fly_face(d, x, 390, 0.85)
                ctext(d, s(x), s(615), lab, s(40), WHITE)
                check(d, x, 750, 48, ok)
        paste_crow(img, s(540), s(930) + bob, s(200), gt, angle=tilt * 0.5)
    elif kind == "arroz":
        starfield(d, gt, 16, 900, seed=9)
        g = ease_out(min(1, u / 0.4))
        # grão de arroz gigante com cérebro dentro
        rx, ry = 330 * g + 10, 150 * g + 5
        d.ellipse((s(540 - rx), s(380 - ry), s(540 + rx), s(380 + ry)), fill=(250, 248, 235), outline=(220, 215, 195), width=int(s(6)))
        if g > 0.6: brain(d, 540, 380, 0.75, gt)
        ctext(d, s(540), s(580), "grão de arroz", s(44), (230, 220, 240))
        k = ease_back((u - 0.35) / 0.3)
        if k > 0: pill(d, 330, 720, 420, 110, "1 MILHÃO", 70, k=k)
        k2 = ease_back((u - 0.55) / 0.3)
        if k2 > 0: pill(d, 760, 720, 360, 110, "nós: bilhões", 54, bg=SKY_BLUE, k=k2)
        paste_crow(img, s(900), s(900) + bob, s(220), gt, angle=tilt * 0.5, flip=True)
    elif kind == "manchas":
        starfield(d, gt, 14, 900, seed=11)
        for i, (x, pat) in enumerate([(200, 0), (540, 1), (880, 2)]):
            k = ease_back((u - 0.05 - i * 0.15) / 0.3)
            if k <= 0: continue
            wasp_face(d, x, 420 + 8 * math.sin(gt * 2 + i), 0.75 * min(1, k), pat, gt)
        k2 = ease_out(min(1, max(0, (u - 0.5) / 0.3)))
        if k2 > 0:
            for i, (col, lab) in enumerate([(WY, "amarelo"), (WR, "marrom"), (WB, "preto")]):
                x = 240 + i * 300
                d.ellipse((s(x - 36), s(700 - 36), s(x + 36), s(700 + 36)), fill=col + (int(255 * k2),), outline=(255, 255, 255), width=int(s(4)))
                ctext(d, s(x), s(770), lab, s(40), WHITE)
        paste_crow(img, s(540), s(940) + bob, s(190), gt, angle=tilt * 0.5)
    elif kind == "memoria":
        starfield(d, gt, 14, 900, seed=13)
        wasp_face(d, 250, 420, 0.8, 1, gt)
        # balão de pensamento com rosto da colega
        for (bx, by, r) in [(400, 250, 16), (440, 205, 24)]:
            d.ellipse((s(bx - r), s(by - r), s(bx + r), s(by + r)), fill=(255, 255, 255, 200))
        d.ellipse((s(420), s(30), s(640), s(200)), fill=(255, 255, 255, 220))
        wasp_face(d, 530, 125, 0.32, 3, gt)
        # calendário com 7 dias
        d.rounded_rectangle((s(620), s(260), s(1020), s(660)), radius=s(22), fill=(255, 255, 255))
        d.rounded_rectangle((s(620), s(260), s(1020), s(340)), radius=s(22), fill=(230, 80, 90))
        d.rectangle((s(620), s(310), s(1020), s(340)), fill=(230, 80, 90))
        n = int(7 * ease_out(min(1, max(0, (u - 0.1) / 0.6))))
        for i in range(7):
            c, r = i % 4, i // 4
            x, y = 680 + c * 90, 400 + r * 120
            d.rounded_rectangle((s(x - 32), s(y - 32), s(x + 32), s(y + 32)), radius=s(10), fill=(235, 230, 245))
            if i < n:
                d.line([(s(x - 22), s(y)), (s(x - 5), s(y + 18)), (s(x + 24), s(y - 20))], fill=(60, 170, 90), width=int(s(9)), joint="curve")
        k = ease_back((u - 0.6) / 0.3)
        if k > 0: pill(d, 820, 760, 360, 110, "7 DIAS+", 70, k=k)
        paste_crow(img, s(250), s(860) + bob, s(230), gt, angle=tilt * 0.5)
    elif kind == "pintura":
        starfield(d, gt, 10, 900, seed=15)
        nest(d, 300, 400, 0.9)
        k = ease_out(min(1, max(0, (u - 0.2) / 0.3)))
        wasp_face(d, 780, 420, 0.8, 0, gt, paint=(90, 200, 255, int(230 * k)) if k > 0 else None)
        # pincel
        bx, by = 920 - 60 * k, 300 + 60 * k
        d.line([(s(bx), s(by)), (s(bx + 120), s(by - 140))], fill=(170, 110, 60), width=int(s(18)))
        d.ellipse((s(bx - 18), s(by - 18), s(bx + 18), s(by + 18)), fill=(90, 200, 255))
        # vespas atacando (marcas de raiva)
        k2 = ease_out(min(1, max(0, (u - 0.45) / 0.3)))
        if k2 > 0:
            wasp_side(d, 470 + 30 * math.sin(gt * 6), 650, 0.5, gt)
            for i in range(3):
                a = gt * 10 + i * 2.1
                x, y = 780 + 210 * math.cos(i * 2.1 + 0.6), 420 + 200 * math.sin(i * 2.1 + 0.6)
                d.line([(s(x - 20), s(y - 20)), (s(x + 20), s(y + 20))], fill=RED + (int(255 * k2),), width=int(s(8)))
                d.line([(s(x - 20), s(y + 20)), (s(x + 20), s(y - 20))], fill=RED + (int(255 * k2),), width=int(s(8)))
            pill(d, 780, 800, 320, 100, "ATAQUE!", 62, bg=RED, fg=WHITE, k=min(1, ease_back((u - 0.5) / 0.3)) if u > 0.5 else 0.01)
        paste_crow(img, s(160), s(880) + bob, s(210), gt, angle=tilt * 0.5)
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
