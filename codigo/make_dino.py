"""Dinossauro novo da Mongólia (dez/2026): Vividavenatrix pandonyx, troodontídeo de braços curtos,
PNAS 14/12/2026 (Johns Hopkins / EurekAlert, Popular Science, Sci.News, Estado de Minas).
Baseado em make_bugio.py (mesmo corvo, fundo roxo). Ilustrações originais com PIL."""
import math, sys, os, random
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp
from make_rubin import pill, starfield, s, DARKT

SAND = (230, 190, 120); SAND_D = (200, 155, 90); DINO = (120, 170, 110); DINO_D = (75, 120, 70)
FEATH = (160, 200, 120); BONE = (245, 235, 210); BONE_D = (200, 185, 150); PLASTER = (240, 240, 235)
SHELF = (140, 100, 70); RED = (240, 80, 80); SKY_BLUE = (150, 210, 255); KERA = (60, 50, 45)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="Dinossauro novo na Mongólia!",
         body="Parente das aves, ele mexe com a história de como elas surgiram"),
    dict(kind="tamanho", dur=5.0, label="FATO 01 / 06", title="Do tamanho de um cavalo pequeno",
         body="Vividavenatrix pandonyx viveu há 85 a 100 milhões de anos."),
    dict(kind="gesso", dur=5.0, label="FATO 02 / 06", title="15 anos guardado no gesso",
         body="Achado em 2002 por uma expedição no deserto de Gobi, na Mongólia."),
    dict(kind="esqueleto", dur=5.0, label="FATO 03 / 06", title="Quase completo — só sem a cabeça",
         body="Mais 3 anos para tirar a areia: do pescoço à ponta da cauda."),
    dict(kind="bracos", dur=5.0, label="FATO 04 / 06", title="Braços curtinhos",
         body="Parente das aves, mas com braços curtos como os do tiranossauro."),
    dict(kind="garras", dur=5.0, label="FATO 05 / 06", title="Garras com capa dura",
         body="A capa de queratina das garras dos pés ficou preservada — algo raro na Mongólia."),
    dict(kind="aves", dur=5.0, label="FATO 06 / 06", title="Aves são dinossauros vivos",
         body="Comparando 247 dinossauros: o caminho até as aves não foi uma linha reta."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual curiosidade te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES


def dino(d, cx, cy, sc, gt=0.0, flip=False, arm=1.0, col=DINO, dark=DINO_D, head=True, claw_glow=0.0):
    """Troodontídeo genérico (desenho original): bípede, cauda longa, penas, braços ajustáveis."""
    f = -1 if flip else 1
    def X(v): return s(cx + f * v * sc)
    def Y(v): return s(cy + v * sc)
    def box(x0, y0, x1, y1): return (min(X(x0), X(x1)), min(Y(y0), Y(y1)), max(X(x0), X(x1)), max(Y(y0), Y(y1)))
    w = max(1, int(s(18 * sc)))
    step = math.sin(gt * 5) * 14
    # cauda
    tail = [(X(-60), Y(-20)), (X(-180), Y(-40 + math.sin(gt * 2) * 8)), (X(-300), Y(-70 + math.sin(gt * 2 + 1) * 14)), (X(-60), Y(30))]
    d.polygon(tail, fill=col)
    for i in range(5):
        tx = -110 - i * 40
        d.line([(X(tx), Y(-38 - i * 6)), (X(tx - 30), Y(-62 - i * 8))], fill=FEATH, width=max(1, int(s(8 * sc))))
    # pernas
    for k, ph in ((0, 0), (1, math.pi)):
        st = math.sin(gt * 5 + ph) * 14
        hx = 0 + k * 20
        d.line([(X(hx), Y(20)), (X(hx + 20 + st), Y(110))], fill=dark, width=w)
        d.line([(X(hx + 20 + st), Y(110)), (X(hx + st), Y(170))], fill=dark, width=w)
        d.line([(X(hx + st), Y(170)), (X(hx + 40 + st), Y(172))], fill=dark, width=max(1, int(s(10 * sc))))
        if claw_glow > 0:
            d.ellipse(box(hx + st + 8, 150, hx + st + 34, 176), outline=(255, 214, 102, int(255 * claw_glow)), width=max(1, int(s(5 * sc))))
    # corpo
    d.ellipse(box(-90, -60, 90, 60), fill=col)
    for i in range(6):
        d.arc(box(-70 + i * 22, -50, -30 + i * 22, -10), 200, 340, fill=FEATH, width=max(1, int(s(5 * sc))))
    # pescoço e cabeça
    d.line([(X(60), Y(-20)), (X(120), Y(-120))], fill=col, width=int(s(40 * sc)))
    if head:
        d.ellipse(box(95, -170, 175, -110), fill=col)
        d.polygon([(X(160), Y(-155)), (X(215), Y(-135)), (X(160), Y(-120))], fill=col)
        d.ellipse(box(130, -158, 150, -138), fill=WHITE); d.ellipse(box(137, -152, 147, -142), fill=(10, 10, 10))
        d.line([(X(110), Y(-175)), (X(90), Y(-200))], fill=FEATH, width=max(1, int(s(8 * sc))))
    # braço (comprimento ajustável)
    L_ = 80 * arm
    d.line([(X(60), Y(0)), (X(60 + L_ * 0.7), Y(L_ * 0.6))], fill=dark, width=max(1, int(s(12 * sc))))
    d.line([(X(60 + L_ * 0.7), Y(L_ * 0.6)), (X(60 + L_ * 0.7 + 14), Y(L_ * 0.6 + 12))], fill=dark, width=max(1, int(s(6 * sc))))


def dunes(d, y0, gt):
    pts = [(s(0), s(1100))]
    for x in range(0, 1081, 30):
        pts.append((s(x), s(y0 + 40 * math.sin(x / 170 + 1) + 20 * math.sin(x / 70))))
    pts.append((s(1080), s(1100)))
    d.polygon(pts, fill=SAND)
    pts2 = [(s(0), s(1100))]
    for x in range(0, 1081, 30):
        pts2.append((s(x), s(y0 + 120 + 30 * math.sin(x / 130 + 3))))
    pts2.append((s(1080), s(1100)))
    d.polygon(pts2, fill=SAND_D)


def bone(d, x0, y0, x1, y1, w, col=BONE):
    d.line([(s(x0), s(y0)), (s(x1), s(y1))], fill=col, width=int(s(w)))
    for (x, y) in ((x0, y0), (x1, y1)):
        d.ellipse((s(x - w * 0.8), s(y - w * 0.8), s(x + w * 0.8), s(y + w * 0.8)), fill=col)


def skeleton(d, cx, cy, sc, k=1.0):
    """Esqueleto genérico sem crânio (vértebras do pescoço à cauda)."""
    n = int(34 * k)
    for i in range(n):
        t = i / 33
        x = cx + (240 - 560 * t) * sc
        y = cy + (-180 * (1 - t) ** 3 + 60 * math.sin(t * 3)) * sc
        r = (16 - 10 * t) * sc
        d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=BONE, outline=BONE_D, width=int(s(2)))
    if k > 0.5:
        for i in range(7):
            x = cx + (60 - i * 28) * sc
            d.arc((s(x - 30 * sc), s(cy - 10 * sc), s(x + 30 * sc), s(cy + 110 * sc)), 0, 180, fill=BONE, width=int(s(7)))
        bone(d, cx - 40 * sc, cy + 40 * sc, cx - 10 * sc, cy + 180 * sc, 14 * sc)
        bone(d, cx - 10 * sc, cy + 180 * sc, cx - 40 * sc, cy + 280 * sc, 11 * sc)
        bone(d, cx + 10 * sc, cy + 40 * sc, cx + 40 * sc, cy + 180 * sc, 14 * sc)
        bone(d, cx + 40 * sc, cy + 180 * sc, cx + 10 * sc, cy + 280 * sc, 11 * sc)
        bone(d, cx + 150 * sc, cy - 50 * sc, cx + 190 * sc, cy + 10 * sc, 8 * sc)


def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        starfield(d, gt, 14, 400, seed=3)
        d.ellipse((s(780), s(80), s(940), s(240)), fill=(255, 214, 102, 220))
        dunes(d, 640, gt)
        x = 120 + (gt * 60) % 900 if kind == "outro" else 300 + 200 * ease_out(min(1, u / 0.8))
        dino(d, x, 470, 1.0, gt)
        k = ease_back((u - 0.25) / 0.3) if kind == "hook" else 1
        if k > 0: pill(d, 540, 940, 560, 100, "ESPÉCIE NOVA", 58, k=k)
        paste_crow(img, s(880), s(400) + bob, s(280), gt, angle=tilt * 0.5, flip=True)
    elif kind == "tamanho":
        starfield(d, gt, 14, 900, seed=5)
        d.line([(s(80), s(760)), (s(1000), s(760))], fill=(255, 255, 255, 120), width=int(s(4)))
        k = ease_back((u - 0.05) / 0.3)
        if k > 0: dino(d, 420, 590, 1.0 * min(1, k), gt * 0.4)
        # régua de altura
        d.line([(s(880), s(760)), (s(880), s(380))], fill=YELLOW, width=int(s(6)))
        for y in range(380, 761, 38):
            d.line([(s(865), s(y)), (s(895), s(y))], fill=YELLOW, width=int(s(4)))
        k2 = ease_back((u - 0.3) / 0.3)
        if k2 > 0: pill(d, 760, 300, 420, 90, "≈ cavalo pequeno", 42, bg=SKY_BLUE, k=k2)
        k3 = ease_back((u - 0.5) / 0.3)
        if k3 > 0:
            pill(d, 540, 880, 640, 110, "85–100 MILHÕES DE ANOS", 46, k=k3)
        paste_crow(img, s(160), s(300) + bob, s(220), gt, angle=tilt * 0.5)
    elif kind == "gesso":
        starfield(d, gt, 14, 900, seed=9)
        # prateleira de museu com bloco de gesso
        d.rectangle((s(120), s(640), s(960), s(670)), fill=SHELF)
        for px in (150, 930):
            d.rectangle((s(px - 12), s(670), s(px + 12), s(860)), fill=SHELF)
        d.rounded_rectangle((s(260), s(420), s(820), s(640)), radius=s(70), fill=PLASTER)
        for i in range(6):
            x = 300 + i * 90
            d.line([(s(x), s(430)), (s(x + 30), s(630))], fill=(215, 215, 205), width=int(s(6)))
        ctext(d, s(540), s(530), "MONGÓLIA 2002", s(52), (120, 110, 100))
        # poeira caindo
        for i in range(10):
            t = (gt * 0.3 + i / 10) % 1
            d.ellipse((s(280 + i * 55 - 4), s(300 + 120 * t - 4), s(280 + i * 55 + 4), s(300 + 120 * t + 4)), fill=(255, 255, 255, int(120 * (1 - t))))
        # calendário 2002 -> 2017
        k = ease_out(min(1, max(0, (u - 0.2) / 0.6)))
        yr = 2002 + int(round(15 * k))
        d.rounded_rectangle((s(380), s(110), s(700), s(300)), radius=s(20), fill=WHITE)
        d.rectangle((s(380), s(110), s(700), s(160)), fill=RED)
        ctext(d, s(540), s(235), str(yr), s(84), DARKT)
        k2 = ease_back((u - 0.6) / 0.3)
        if k2 > 0: pill(d, 540, 900, 460, 110, "≈ 15 ANOS", 64, k=k2)
        paste_crow(img, s(900), s(880) + bob, s(230), gt, angle=tilt * 0.5, flip=True)
    elif kind == "esqueleto":
        starfield(d, gt, 14, 300, seed=11)
        d.rectangle((s(0), s(560), s(1080), s(1000)), fill=SAND_D)
        k = ease_out(min(1, max(0, u / 0.55)))
        skeleton(d, 560, 420, 1.0, k)
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0:
            d.ellipse((s(780), s(160), s(940), s(320)), outline=RED, width=int(s(8)))
            ctext(d, s(860), s(245), "?", s(110), RED)
            pill(d, 860, 100, 300, 80, "sem cabeça", 40, bg=SKY_BLUE, k=k2)
        k3 = ease_back((u - 0.7) / 0.3)
        if k3 > 0: pill(d, 540, 900, 520, 100, "QUASE COMPLETO", 54, k=k3)
        paste_crow(img, s(150), s(820) + bob, s(220), gt, angle=tilt * 0.5)
    elif kind == "bracos":
        starfield(d, gt, 14, 900, seed=13)
        d.line([(s(60), s(780)), (s(1020), s(780))], fill=(255, 255, 255, 120), width=int(s(4)))
        # esperado x real
        k = ease_back((u - 0.05) / 0.3)
        if k > 0:
            dino(d, 300, 610, 0.8, gt * 0.3, arm=2.0, col=(130, 130, 160), dark=(100, 100, 130))
            pill(d, 300, 220, 340, 80, "esperado", 42, bg=SKY_BLUE, k=k)
        k2 = ease_back((u - 0.35) / 0.3)
        if k2 > 0:
            dino(d, 780, 610, 0.8, gt * 0.3, arm=0.6)
            pill(d, 780, 220, 300, 80, "real", 42, k=k2)
            d.ellipse((s(780 + 48 - 50), s(610 - 50), s(780 + 48 + 70), s(610 + 70)), outline=YELLOW, width=int(s(6)))
        k3 = ease_back((u - 0.6) / 0.3)
        if k3 > 0: pill(d, 540, 900, 620, 100, "BRAÇOS CURTINHOS", 52, k=k3)
        paste_crow(img, s(540), s(330) + bob, s(200), gt, angle=tilt * 0.5)
    elif kind == "garras":
        starfield(d, gt, 14, 900, seed=15)
        # pé grande com garras (osso + capa)
        k = ease_back((u - 0.05) / 0.3)
        if k > 0:
            cx, cy, sc = 480, 520, 1.3 * min(1, k)
            for i, a in enumerate((-0.5, 0.0, 0.5)):
                ex = cx + math.sin(a) * 260 * sc; ey = cy + math.cos(a) * 60 * sc
                bone(d, cx, cy - 200 * sc, ex, ey, 22 * sc)
                # garra com capa de queratina
                gx, gy = ex + 60 * sc, ey + 40 * sc
                d.polygon([(s(ex - 18 * sc), s(ey - 10 * sc)), (s(gx + 40 * sc), s(gy + 30 * sc)), (s(ex + 10 * sc), s(ey + 30 * sc))], fill=KERA)
                d.polygon([(s(ex - 8 * sc), s(ey - 2 * sc)), (s(gx + 20 * sc), s(gy + 18 * sc)), (s(ex + 4 * sc), s(ey + 18 * sc))], fill=BONE_D)
        # brilho UV
        k2 = ease_back((u - 0.35) / 0.3)
        if k2 > 0:
            gl = 0.5 + 0.5 * math.sin(gt * 4)
            d.ellipse((s(560), s(560), s(820), s(760)), outline=(180, 120, 255, int(120 + 120 * gl)), width=int(s(8)))
            pill(d, 800, 260, 420, 90, "capa preservada", 40, bg=SKY_BLUE, k=k2)
        k3 = ease_back((u - 0.6) / 0.3)
        if k3 > 0: pill(d, 540, 900, 380, 100, "RARO!", 64, bg=RED, k=k3)
        paste_crow(img, s(170), s(300) + bob, s(220), gt, angle=tilt * 0.5)
    elif kind == "aves":
        starfield(d, gt, 14, 900, seed=17)
        # árvore da evolução que se ramifica (não é linha reta)
        k = ease_out(min(1, max(0, u / 0.6)))
        root = (200, 820)
        branches = [((200, 840), (330, 700)), ((330, 700), (300, 520)), ((330, 700), (520, 620)),
                    ((520, 620), (480, 450)), ((520, 620), (700, 540)), ((700, 540), (680, 380)), ((700, 540), (860, 450))]
        n = int(len(branches) * k + 0.999)
        for i, (a, b) in enumerate(branches[:n]):
            d.line([(s(a[0]), s(a[1])), (s(b[0]), s(b[1]))], fill=YELLOW, width=int(s(10)))
        rng = random.Random(4)
        tips = [(300, 520), (480, 450), (680, 380)]
        for i, (x, y) in enumerate(tips[:max(0, n - 3)]):
            dino(d, x, y - 40, 0.28, gt, flip=(i % 2 == 1))
        if n >= 7:
            paste_crow(img, s(880), s(370) + bob, s(200), gt, angle=tilt * 0.5, flip=True)
        k2 = ease_back((u - 0.3) / 0.3)
        if k2 > 0: pill(d, 820, 720, 380, 90, "247 dinossauros", 40, bg=SKY_BLUE, k=k2)
        k3 = ease_back((u - 0.65) / 0.3)
        if k3 > 0: pill(d, 560, 920, 700, 100, "DINOSSAUROS VIVOS", 52, k=k3)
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
