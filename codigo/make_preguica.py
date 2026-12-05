"""Bicho-preguiça (resgate em Manaus viralizou) — 05/12/2026, baseado em make_tardigrado.py."""
import math, sys, os, random
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, sun

RED = (240, 80, 70); DARKT = (40, 30, 70)
FUR = (150, 120, 95); FUR2 = (120, 92, 72); FACE = (236, 220, 196); MASK = (70, 50, 40)
ALGA = (120, 170, 90)
LEAF = (90, 175, 95); LEAF2 = (60, 135, 70); BARK = (110, 75, 50); BARK2 = (85, 55, 38)
WATER = (70, 140, 220); WATER2 = (120, 185, 240)
GREY = (190, 195, 210); GREY2 = (140, 145, 165)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="A preguiça viralizou!",
         body="Resgatada em Manaus. Vem ver 6 fatos sobre ela!"),
    dict(kind="chao", dur=5.0, label="FATO 01 / 06", title="Desce 1 vez por semana",
         body="Só pra fazer cocô. E é o momento mais perigoso da vida dela."),
    dict(kind="algas", dur=5.0, label="FATO 02 / 06", title="Pelo com algas",
         body="Elas deixam a preguiça meio verde e ajudam a esconder das aves de rapina."),
    dict(kind="digestao", dur=5.0, label="FATO 03 / 06", title="Digestão lentíssima",
         body="Uma única folha pode levar uns 30 dias para ser digerida!"),
    dict(kind="pescoco", dur=5.0, label="FATO 04 / 06", title="Gira a cabeça 270°",
         body="A preguiça-de-três-dedos tem vértebras extras no pescoço."),
    dict(kind="nado", dur=5.0, label="FATO 05 / 06", title="Ótima nadadora",
         body="E gasta menos da metade da energia esperada para o seu tamanho."),
    dict(kind="gigante", dur=5.0, label="FATO 06 / 06", title="Já existiram gigantes",
         body="Preguiças de até 6 metros e 4 toneladas. O Brasil também teve as suas!"),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual fato te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES

def s(v): return v * S2

def ell(d, cx, cy, rx, ry, fill):
    d.ellipse((s(cx - rx), s(cy - ry), s(cx + rx), s(cy + ry)), fill=fill)

def limb(d, x0, y0, x1, y1, w, col):
    d.line([(s(x0), s(y0)), (s(x1), s(y1))], fill=col, width=int(s(w)))
    ell(d, x0, y0, w / 2, w / 2, col); ell(d, x1, y1, w / 2, w / 2, col)

def claws(d, x, y, sc, up=True):
    for k in (-1, 0, 1):
        x0 = x + k * 9 * sc
        if up:
            d.arc((s(x0 - 10 * sc), s(y - 26 * sc), s(x0 + 10 * sc), s(y - 2 * sc)), 180, 360, fill=(70, 55, 45), width=int(max(2, s(5 * sc))))
        else:
            d.arc((s(x0 - 10 * sc), s(y + 2 * sc), s(x0 + 10 * sc), s(y + 26 * sc)), 0, 180, fill=(70, 55, 45), width=int(max(2, s(5 * sc))))

def head(d, x, y, sc, gt, fur=FUR, rot=0.0, smile=True):
    """cabeça de preguiça vista de frente (desenho original). rot desloca o rosto (giro)."""
    r = 72 * sc
    ell(d, x, y, r, r * 0.95, fur)
    fx = x + rot * r * 0.45
    ell(d, fx, y + 6 * sc, r * 0.82, r * 0.7, FACE)
    blink = (gt % 3.4) < 0.12
    for k in (-1, 1):
        ex = fx + k * 28 * sc
        # máscara escura em gota, puxada para fora
        d.polygon([(s(ex - 18 * sc), s(y - 14 * sc)), (s(ex + 18 * sc), s(y - 14 * sc)),
                   (s(ex + k * 26 * sc), s(y + 22 * sc)), (s(ex + k * 6 * sc), s(y + 20 * sc))], fill=MASK)
        ell(d, ex, y - 4 * sc, 20 * sc, 16 * sc, MASK)
        if blink:
            d.line([(s(ex - 8 * sc), s(y - 4 * sc)), (s(ex + 8 * sc), s(y - 4 * sc))], fill=(20, 15, 15), width=int(max(2, s(4 * sc))))
        else:
            ell(d, ex, y - 4 * sc, 8 * sc, 8 * sc, (20, 15, 15))
            ell(d, ex + 2.5 * sc, y - 7 * sc, 2.8 * sc, 2.8 * sc, (255, 255, 255))
    ell(d, fx, y + 16 * sc, 12 * sc, 9 * sc, (60, 40, 35))
    if smile:
        d.arc((s(fx - 22 * sc), s(y + 12 * sc), s(fx + 22 * sc), s(y + 40 * sc)), 20, 160, fill=(80, 50, 45), width=int(max(2, s(4 * sc))))

def sloth_hang(d, x, by, sc, gt, fur=FUR, fur2=FUR2, swing=0.0):
    """preguiça pendurada num galho na altura by, com o corpo abaixo; x = centro."""
    sw = math.sin(gt * 1.1) * 10 * sc * (1 + swing)
    cx, cy = x + sw, by + 170 * sc
    for k in (-1, 1):  # braços até o galho
        limb(d, cx + k * 55 * sc, cy - 50 * sc, x + k * 70 * sc, by, 40 * sc, fur2)
        claws(d, x + k * 70 * sc, by + 6 * sc, sc)
    for k in (-1, 1):  # pernas também no galho
        limb(d, cx + k * 60 * sc, cy + 70 * sc, x + k * 150 * sc, by, 38 * sc, fur2)
        claws(d, x + k * 150 * sc, by + 6 * sc, sc)
    ell(d, cx, cy, 105 * sc, 125 * sc, fur)
    ell(d, cx, cy + 20 * sc, 70 * sc, 85 * sc, (170, 140, 112))
    head(d, cx, cy - 60 * sc, sc * 0.95, gt, fur)

def sloth_sit(d, x, y, sc, gt, fur=FUR, fur2=FUR2, rot=0.0, arms_up=False):
    """preguiça sentada/de pé, corpo centrado em (x, y)."""
    for k in (-1, 1):
        limb(d, x + k * 60 * sc, y + 90 * sc, x + k * 95 * sc, y + 170 * sc, 40 * sc, fur2)
        claws(d, x + k * 95 * sc, y + 175 * sc, sc, up=False)
    ell(d, x, y + 40 * sc, 105 * sc, 130 * sc, fur)
    ell(d, x, y + 60 * sc, 70 * sc, 90 * sc, (170, 140, 112))
    for k in (-1, 1):
        if arms_up:
            limb(d, x + k * 70 * sc, y - 10 * sc, x + k * 150 * sc, y - 120 * sc, 40 * sc, fur2)
            claws(d, x + k * 150 * sc, y - 120 * sc, sc)
        else:
            limb(d, x + k * 80 * sc, y - 10 * sc, x + k * 60 * sc, y + 110 * sc, 40 * sc, fur2)
    head(d, x, y - 90 * sc, sc, gt, fur, rot=rot)

def branch(d, x0, x1, y, w=34):
    d.line([(s(x0), s(y)), (s(x1), s(y))], fill=BARK, width=int(s(w)))
    for i, lx in enumerate(range(int(x0) + 40, int(x1), 140)):
        ell(d, lx, y - 26, 34, 18, LEAF if i % 2 else LEAF2)

def leaf(d, cx, cy, r, ang=0.0, col=LEAF):
    pts = []
    for t in range(0, 41):
        a = t / 40 * math.pi
        px, py = -r + 2 * r * t / 40, math.sin(a) * r * 0.45
        pts.append((px, py))
    pts += [(px, -py) for px, py in reversed(pts)]
    ca, sa = math.cos(ang), math.sin(ang)
    d.polygon([(s(cx + px * ca - py * sa), s(cy + px * sa + py * ca)) for px, py in pts], fill=col)
    d.line([(s(cx - r * ca), s(cy - r * sa)), (s(cx + r * ca), s(cy + r * sa))], fill=LEAF2, width=int(s(5)))

def pill(d, cx, cy, w, h, text, size, bg=YELLOW, fg=DARKT, k=1.0):
    k = min(1, k)
    d.rounded_rectangle((s(cx - w / 2 * k), s(cy - h / 2 * k), s(cx + w / 2 * k), s(cy + h / 2 * k)), radius=s(h / 2 * k), fill=bg)
    if k > 0.6: ctext(d, s(cx), s(cy - size * 0.62 * k), text, s(size * k), fg)

def bird(d, x, y, sz, gt):
    f = math.sin(gt * 6) * 0.35
    d.line([(s(x - sz), s(y - sz * f)), (s(x), s(y + sz * 0.25)), (s(x + sz), s(y - sz * f))], fill=(235, 235, 245), width=int(s(16)), joint="curve")

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        if kind == "hook":
            branch(d, 60, 1020, 230)
            sloth_hang(d, 470, 230, 1.35, gt)
            k = ease_back((u - 0.2) / 0.3)
            if k > 0: pill(d, 540, 1010, 560, 110, "RESGATADA!", 66, bg=RED, fg=WHITE, k=k)
            paste_crow(img, s(900), s(700) + bob, s(250), gt, angle=tilt, flip=True)
        else:
            sloth_sit(d, 400, 560, 1.3, gt, arms_up=True)
            paste_crow(img, s(880), s(380) + bob, s(280), gt, angle=tilt, flip=True)
        for i, (sx, sy, r) in enumerate([(150, 110, 24), (980, 90, 18), (720, 60, 16)]):
            kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
            star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))
    elif kind == "chao":
        # tronco vertical, chão, preguiça descendo; calendário "1x por semana"
        d.rectangle((s(330), s(170), s(470), s(900)), fill=BARK)
        ell(d, 400, 170, 70, 30, BARK2)
        for yy in range(220, 880, 110):
            d.arc((s(345), s(yy), s(455), s(yy + 60)), 200, 340, fill=BARK2, width=int(s(6)))
        d.rectangle((0, s(880), s(1080), s(1180)), fill=(95, 140, 70))
        for i in range(14):
            gx = 30 + i * 78
            d.polygon([(s(gx), s(880)), (s(gx + 14), s(840)), (s(gx + 28), s(880))], fill=(80, 125, 60))
        p = ease_out(min(1, max(0, (u - 0.05) / 0.55)))
        sy = 230 + 420 * p
        sloth_sit(d, 400, sy, 0.95, gt)
        # calendário
        cx0, cy0 = 640, 200
        d.rounded_rectangle((s(cx0), s(cy0), s(cx0 + 360), s(cy0 + 300)), radius=s(24), fill=(250, 250, 255))
        d.rectangle((s(cx0), s(cy0), s(cx0 + 360), s(cy0 + 70)), fill=RED)
        ctext(d, s(cx0 + 180), s(cy0 + 8), "SEMANA", s(44), WHITE)
        for j in range(7):
            gx, gy = cx0 + 30 + (j % 4) * 80, cy0 + 95 + (j // 4) * 95
            d.rounded_rectangle((s(gx), s(gy), s(gx + 60), s(gy + 70)), radius=s(10), fill=(225, 225, 240))
            if j == 6 and u > 0.45:
                d.line([(s(gx + 8), s(gy + 36)), (s(gx + 26), s(gy + 58)), (s(gx + 56), s(gy + 10))], fill=(60, 170, 90), width=int(s(10)))
        k = ease_back((u - 0.55) / 0.3)
        if k > 0: pill(d, 700, 975, 520, 100, "PERIGO NO CHÃO!", 54, bg=RED, fg=WHITE, k=k)
        paste_crow(img, s(870), s(680) + bob, s(200), gt, angle=tilt * 0.5, flip=True)
    elif kind == "algas":
        g = min(1, max(0, (u - 0.1) / 0.5))
        fur = tuple(int(a + (b - a) * g * 0.6) for a, b in zip(FUR, ALGA))
        fur2 = tuple(int(a + (b - a) * g * 0.6) for a, b in zip(FUR2, (90, 140, 70)))
        branch(d, 60, 1020, 330)
        sloth_hang(d, 450, 330, 1.15, gt, fur=fur, fur2=fur2)
        rnd = random.Random(11)
        for i in range(int(22 * g)):
            ax, ay = 450 + rnd.uniform(-110, 110), 330 + 195 + rnd.uniform(-120, 130)
            ell(d, ax, ay, 9, 7, (90, 160, 70, 200))
        bx = 120 + ((gt * 120) % 900)
        bird(d, bx, 200, 90, gt)
        k = ease_back((u - 0.5) / 0.3)
        if k > 0: pill(d, 540, 975, 520, 100, "CAMUFLAGEM", 66, bg=RED, fg=WHITE, k=k)
        paste_crow(img, s(900), s(720) + bob, s(210), gt, angle=tilt * 0.5, flip=True)
    elif kind == "digestao":
        # folha entrando + contador de dias
        p = ease_out(min(1, max(0, (u - 0.05) / 0.6)))
        sloth_sit(d, 320, 520, 1.1, gt)
        leaf(d, 400 + 200 * (1 - p), 470 - 60 * (1 - p), 48, ang=0.5 + gt * 0.2)
        d.ellipse((s(560), s(260), s(980), s(680)), fill=(255, 255, 255, 40), outline=(255, 255, 255, 200), width=int(s(8)))
        n = int(30 * p)
        ctext(d, s(770), s(330), f"{n}", s(190), WHITE)
        ctext(d, s(770), s(560), "DIAS", s(60), YELLOW)
        k = ease_back((u - 0.6) / 0.3)
        if k > 0: pill(d, 540, 975, 560, 100, "1 FOLHA = 1 MÊS", 58, bg=RED, fg=WHITE, k=k)
        paste_crow(img, s(940), s(860) + bob, s(180), gt, angle=tilt * 0.5, flip=True)
    elif kind == "pescoco":
        p = min(1, max(0, (u - 0.1) / 0.6))
        ang = 270 * ease_out(p)
        cx, cy = 540, 560
        # arco mostrando o giro
        d.arc((s(cx - 330), s(cy - 330), s(cx + 330), s(cy + 330)), -90, -90 + ang, fill=YELLOW, width=int(s(22)))
        a = math.radians(-90 + ang)
        ax, ay = cx + 330 * math.cos(a), cy + 330 * math.sin(a)
        ell(d, ax, ay, 26, 26, YELLOW)
        rot = math.sin(math.radians(ang)) * 0.9
        ell(d, cx, cy + 210, 150, 120, FUR)
        d.rectangle((s(cx - 55), s(cy + 40), s(cx + 55), s(cy + 140)), fill=FUR2)
        head(d, cx, cy, 2.0, gt, rot=rot)
        k = ease_back((u - 0.55) / 0.3)
        if k > 0: pill(d, 800, 975, 340, 100, f"{int(ang)}°", 80, bg=RED, fg=WHITE, k=k)
        paste_crow(img, s(150), s(200) + bob, s(180), gt, angle=tilt * 0.5)
    elif kind == "nado":
        d.rectangle((0, s(560), s(1080), s(1180)), fill=WATER)
        for j in range(4):
            yy = 600 + j * 120
            pts = [(s(x), s(yy + math.sin(x / 70 + gt * 2 + j) * 12)) for x in range(0, 1081, 20)]
            d.line(pts, fill=WATER2, width=int(s(8)))
        sx = 250 + 500 * ease_out(min(1, u * 1.2))
        # corpo na água, braços remando
        for k in (-1, 1):
            ph = gt * 4 + (0 if k > 0 else math.pi)
            limb(d, sx + 20, 580, sx + 120 * math.cos(ph) + 40, 580 + 50 * math.sin(ph), 36, FUR2)
        ell(d, sx - 60, 600, 140, 55, FUR)
        head(d, sx + 60, 530, 1.0, gt)
        for i in range(3):
            rr = ((gt * 60 + i * 40) % 120)
            d.arc((s(sx - 200 - rr), s(560 - 20), s(sx - 100 + rr), s(620)), 0, 180, fill=(255, 255, 255, int(200 - rr * 1.5)), width=int(s(5)))
        k = ease_back((u - 0.35) / 0.3)
        if k > 0: pill(d, 540, 200, 620, 110, "ÓTIMA NADADORA", 60, bg=RED, fg=WHITE, k=k)
        k2 = ease_back((u - 0.6) / 0.3)
        if k2 > 0: pill(d, 540, 975, 640, 100, "< METADE DA ENERGIA", 50, k=k2)
        paste_crow(img, s(930), s(370) + bob, s(180), gt, angle=tilt * 0.5, flip=True)
    elif kind == "gigante":
        d.rectangle((0, s(950), s(1080), s(1180)), fill=(150, 120, 80))
        p = ease_out(min(1, max(0, (u - 0.05) / 0.5)))
        # silhueta gigante de pé (escura), crescendo
        gs = 0.45 + 0.6 * p
        sil = (95, 75, 80)
        gx, gy = 560, 950 - 330 * gs
        ell(d, gx, gy + 150 * gs, 150 * gs, 190 * gs, sil)
        ell(d, gx + 40 * gs, gy - 30 * gs, 70 * gs, 60 * gs, sil)
        limb(d, gx - 60 * gs, gy + 300 * gs, gx - 90 * gs, 945, 55 * gs, sil)
        limb(d, gx + 60 * gs, gy + 300 * gs, gx + 80 * gs, 945, 55 * gs, sil)
        limb(d, gx + 60 * gs, gy + 40 * gs, gx + 200 * gs, gy - 120 * gs, 45 * gs, sil)
        d.polygon([(s(gx - 120 * gs), s(gy + 260 * gs)), (s(gx - 330 * gs), s(945)), (s(gx - 60 * gs), s(945))], fill=sil)
        # preguiça atual pequena
        sloth_sit(d, 160, 800, 0.55, gt)
        # régua
        top = gy - 90 * gs
        d.line([(s(980), s(950)), (s(980), s(top))], fill=YELLOW, width=int(s(10)))
        d.line([(s(950), s(top)), (s(1010), s(top))], fill=YELLOW, width=int(s(10)))
        if p > 0.6: ctext(d, s(980), s(top - 90), "6 m", s(64), YELLOW)
        k = ease_back((u - 0.55) / 0.3)
        if k > 0: pill(d, 540, 1010, 480, 90, "4 TONELADAS", 60, bg=RED, fg=WHITE, k=k)
        paste_crow(img, s(140), s(180) + bob, s(170), gt, angle=tilt * 0.5)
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
            lt = SCENES[i]["dur"] * 0.85
            ims.append(L.frame_at(SCENES[i], L.build_text(SCENES[i]), lt, st[i] + lt).resize((540, 960)))
        sh = Image.new("RGB", (540 * 4, 960 * 2)); [sh.paste(im, ((k % 4) * 540, (k // 4) * 960)) for k, im in enumerate(ims)]
        sh.save("outc/sheet.jpg", quality=88)
    else:
        only = [int(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else range(len(SCENES))
        for i in only: C.render_scene(i, st[i])
