"""Bugio-vermelho-do-Mato-Grosso (dez/2026): nova espécie de bugio (Alouatta matogrossensis), descrita na
Communications Biology (30/10/2026), flagrada em ponte de dossel em Alta Floresta (MT) - BBC News Brasil, CNN Brasil.
Baseado em make_narval.py (mesmo corvo, fundo roxo). Ilustrações originais com PIL."""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp
from make_rubin import pill, starfield, s, DARKT

FUR = (178, 72, 38); FUR_D = (120, 45, 25); FACE = (60, 35, 30)
LEAF = (70, 170, 90); LEAF_D = (40, 120, 65); TRUNK = (110, 75, 50)
ROPE = (215, 180, 120); ROAD = (70, 70, 85); SKY_BLUE = (150, 210, 255); PINK = (255, 120, 170)
RED = (240, 80, 80)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="Macaco novo na Amazônia!",
         body="Flagrado atravessando uma ponte de cordas em Mato Grosso"),
    dict(kind="nome", dur=5.0, label="FATO 01 / 06", title="Bugio vermelho do Mato Grosso",
         body="O primeiro bugio novo descrito pela ciência em mais de 80 anos."),
    dict(kind="ponte", dur=5.0, label="FATO 02 / 06", title="Flagrado na ponte de cordas",
         body="Pontes sobre a estrada deixam os macacos atravessar sem descer ao chão."),
    dict(kind="dna", dur=5.0, label="FATO 03 / 06", title="Prova no material genético",
         body="Cientistas compararam o DNA de 11 espécies de bugio."),
    dict(kind="grito", dur=5.0, label="FATO 04 / 06", title="Grito ouvido a quase 5 km",
         body="Um osso oco na garganta funciona como caixa de som."),
    dict(kind="folhas", dur=5.0, label="FATO 05 / 06", title="Dieta de folhas",
         body="Folhas dão pouca energia: ele passa quase metade do dia descansando."),
    dict(kind="ameaca", dur=5.0, label="FATO 06 / 06", title="Já nasce ameaçado",
         body="Desmatamento e estradas cortam a floresta. Cientistas pedem avaliação urgente."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual curiosidade te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES


def monkey(d, cx, cy, sc, gt=0.0, flip=False, mouth=False, sleep=False, fur=FUR, dark=FUR_D):
    """Bugio genérico (desenho original): corpo arredondado avermelhado, barba, rabo enrolado."""
    f = -1 if flip else 1
    def X(v): return s(cx + f * v * sc)
    def Y(v): return s(cy + v * sc)
    def box(x0, y0, x1, y1): return (min(X(x0), X(x1)), min(Y(y0), Y(y1)), max(X(x0), X(x1)), max(Y(y0), Y(y1)))
    w = max(1, int(s(16 * sc)))
    sway = math.sin(gt * 2) * 10
    # rabo (preênsil, enrolado na ponta)
    pts = []
    for i in range(30):
        t = i / 29
        pts.append((X(-60 - 120 * t), Y(60 - 150 * t * t + sway * t)))
    d.line(pts, fill=dark, width=w)
    ex, ey = -180, -90 + sway
    d.arc(box(ex - 30, ey - 30, ex + 30, ey + 30), 0, 300, fill=dark, width=w)
    # corpo
    d.ellipse(box(-90, -40, 70, 110), fill=fur)
    # braços e pernas
    d.line([(X(-50), Y(0)), (X(-80), Y(120))], fill=dark, width=w)
    d.line([(X(40), Y(0)), (X(70), Y(120))], fill=dark, width=w)
    # cabeça com barba
    d.ellipse(box(-55, -140, 65, -20), fill=fur)
    d.ellipse(box(-40, -60, 50, 10), fill=dark)  # barba / garganta
    d.ellipse(box(-30, -115, 45, -45), fill=FACE)
    if sleep:
        d.arc(box(-18, -95, 2, -80), 0, 180, fill=(240, 220, 200), width=max(1, int(s(4 * sc))))
        d.arc(box(15, -95, 35, -80), 0, 180, fill=(240, 220, 200), width=max(1, int(s(4 * sc))))
    else:
        d.ellipse(box(-16, -98, 0, -82), fill=WHITE); d.ellipse(box(-11, -93, -3, -85), fill=(10, 10, 10))
        d.ellipse(box(17, -98, 33, -82), fill=WHITE); d.ellipse(box(22, -93, 30, -85), fill=(10, 10, 10))
    if mouth:
        d.ellipse(box(-5, -72, 25, -48), fill=(30, 10, 10))
    else:
        d.arc(box(0, -72, 22, -58), 20, 160, fill=(240, 220, 200), width=max(1, int(s(3 * sc))))


def tree(d, x, y, h, sc=1.0):
    d.rectangle((s(x - 18 * sc), s(y - h), s(x + 18 * sc), s(y)), fill=TRUNK)
    for (dx, dy, r) in ((-60, -h, 80), (50, -h - 20, 85), (0, -h - 70, 90), (-20, -h + 40, 70)):
        d.ellipse((s(x + dx * sc - r * sc), s(y + dy - r * sc), s(x + dx * sc + r * sc), s(y + dy + r * sc)), fill=LEAF)


def leaf(d, x, y, r, ang, col=LEAF):
    pts = []
    for i in range(20):
        t = i / 19 * math.pi * 2
        px, py = math.cos(t) * r, math.sin(t) * r * 0.45
        ca, sa = math.cos(ang), math.sin(ang)
        pts.append((s(x + px * ca - py * sa), s(y + px * sa + py * ca)))
    d.polygon(pts, fill=col)
    d.line([(s(x - r * math.cos(ang)), s(y - r * math.sin(ang))), (s(x + r * math.cos(ang)), s(y + r * math.sin(ang)))],
           fill=LEAF_D, width=int(s(4)))


def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro", "ponte"):
        starfield(d, gt, 14, 300, seed=3)
        # estrada
        d.rectangle((s(0), s(700), s(1080), s(860)), fill=ROAD)
        for i in range(6):
            x = i * 220 + (gt * 120) % 220 - 100
            d.rectangle((s(x), s(772), s(x + 110), s(788)), fill=YELLOW)
        # postes e ponte de cordas
        for px in (110, 970):
            d.rectangle((s(px - 14), s(250), s(px + 14), s(700)), fill=(200, 200, 210))
        tree(d, 40, 700, 380, 0.9); tree(d, 1040, 700, 380, 0.9)
        rope_y = lambda x: 300 + 60 * math.sin(math.pi * (x - 110) / 860)
        d.line([(s(x), s(rope_y(x))) for x in range(110, 971, 20)], fill=ROPE, width=int(s(10)))
        d.line([(s(x), s(rope_y(x) - 90)) for x in range(110, 971, 20)], fill=ROPE, width=int(s(6)))
        for x in range(130, 960, 60):
            d.line([(s(x), s(rope_y(x) - 90)), (s(x), s(rope_y(x)))], fill=ROPE, width=int(s(4)))
        # carro passando
        cx = 1200 - ((gt * 260) % 1500)
        d.rounded_rectangle((s(cx), s(735), s(cx + 200), s(800)), radius=s(20), fill=(90, 170, 240))
        d.rounded_rectangle((s(cx + 40), s(700), s(cx + 150), s(745)), radius=s(14), fill=(140, 200, 250))
        for wx in (cx + 40, cx + 160):
            d.ellipse((s(wx - 22), s(785), s(wx + 22), s(829)), fill=(20, 20, 30))
        if kind == "ponte":
            mx = 200 + 640 * ease_out(min(1, u / 0.85))
        else:
            mx = 540
        monkey(d, mx, rope_y(mx) - 125, 0.75, gt)
        if kind == "ponte":
            # câmera no poste
            d.rounded_rectangle((s(960), s(200), s(1050), s(260)), radius=s(10), fill=(40, 40, 50))
            d.ellipse((s(965), s(212), s(999), s(246)), fill=(80, 160, 255))
            if int(gt * 2) % 2 == 0: d.ellipse((s(1030), s(208), s(1044), s(222)), fill=RED)
            k = ease_back((u - 0.4) / 0.3)
            if k > 0: pill(d, 540, 940, 560, 100, "FLAGRADO!", 56, k=k)
        else:
            k = ease_back((u - 0.25) / 0.3) if kind == "hook" else 1
            if k > 0: pill(d, 540, 940, 520, 100, "ESPÉCIE NOVA", 58, k=k)
        paste_crow(img, s(900) if kind != "ponte" else s(170), s(560) + bob, s(290), gt, angle=tilt * 0.5,
                   flip=(kind != "ponte"))
    elif kind == "nome":
        starfield(d, gt, 14, 900, seed=5)
        tree(d, 300, 900, 520, 1.3)
        k = ease_back((u - 0.05) / 0.3)
        if k > 0: monkey(d, 330, 330, 1.1 * min(1, k), gt)
        k2 = ease_back((u - 0.35) / 0.3)
        if k2 > 0:
            pill(d, 800, 260, 380, 120, "80+ ANOS", 64, k=k2)
            ctext(d, s(800), s(370), "sem bugio novo", s(42), YELLOW)
        k3 = ease_back((u - 0.55) / 0.3)
        if k3 > 0: pill(d, 780, 560, 460, 90, "Alouatta matogrossensis", 32, bg=SKY_BLUE, k=k3)
        paste_crow(img, s(860), s(860) + bob, s(290), gt, angle=tilt * 0.5, flip=True)
    elif kind == "dna":
        starfield(d, gt, 14, 900, seed=9)
        k = ease_out(min(1, max(0, u / 0.5)))
        n = int(40 * k)
        for i in range(n):
            y = 140 + i * 17
            a = i * 0.35 + gt * 2
            x1 = 300 + 110 * math.sin(a); x2 = 300 + 110 * math.sin(a + math.pi)
            d.line([(s(x1), s(y)), (s(x2), s(y))], fill=(255, 255, 255, 90), width=int(s(4)))
            d.ellipse((s(x1 - 11), s(y - 11), s(x1 + 11), s(y + 11)), fill=PINK)
            d.ellipse((s(x2 - 11), s(y - 11), s(x2 + 11), s(y + 11)), fill=(90, 150, 255))
        # 11 rostinhos (11 espécies comparadas), um destacado
        for i in range(11):
            kk = ease_back((u - 0.2 - i * 0.03) / 0.2)
            if kk <= 0: continue
            col, row = i % 3, i // 3
            x, y = 620 + col * 140, 200 + row * 150
            hl = (i == 10)
            r = 52 * min(1, kk)
            d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=FUR if hl else (150, 110, 90))
            d.ellipse((s(x - r * 0.6), s(y - r * 0.5), s(x + r * 0.6), s(y + r * 0.7)), fill=FACE)
            if hl: d.ellipse((s(x - r - 10), s(y - r - 10), s(x + r + 10), s(y + r + 10)), outline=YELLOW, width=int(s(7)))
        k2 = ease_back((u - 0.6) / 0.3)
        if k2 > 0: pill(d, 760, 840, 420, 100, "11 ESPÉCIES", 58, k=k2)
        paste_crow(img, s(160), s(920) + bob, s(260), gt, angle=tilt * 0.5)
    elif kind == "grito":
        starfield(d, gt, 14, 900, seed=11)
        tree(d, 200, 900, 480, 1.1)
        monkey(d, 230, 360, 1.0, gt, mouth=True)
        # garganta destacada (osso oco)
        k0 = ease_back((u - 0.45) / 0.3)
        if k0 > 0:
            d.ellipse((s(205), s(270), s(285), s(340)), outline=YELLOW, width=int(s(7)))
            d.line([(s(285), s(305)), (s(420), s(560))], fill=YELLOW, width=int(s(5)))
            pill(d, 520, 620, 300, 90, "osso oco", 40, bg=SKY_BLUE, k=k0)
        for i in range(4):
            r = 60 + ((gt * 160 + i * 110) % 440)
            a = max(0, 230 - r * 0.5)
            d.arc((s(330 - r), s(290 - r), s(330 + r), s(290 + r)), 300, 60, fill=(255, 214, 102, int(a)), width=int(s(9)))
        k = ease_back((u - 0.2) / 0.3)
        if k > 0: pill(d, 830, 200, 340, 110, "~5 km", 72, k=k)
        paste_crow(img, s(880), s(880) + bob, s(260), gt, angle=tilt * 0.5, flip=True)
    elif kind == "folhas":
        starfield(d, gt, 14, 900, seed=13)
        # galho
        d.line([(s(60), s(520)), (s(1020), s(470))], fill=TRUNK, width=int(s(30)))
        for i, (x, y, a) in enumerate(((120, 470, 0.6), (250, 560, -0.4), (700, 420, 0.5), (900, 510, -0.6), (1000, 420, 0.3))):
            leaf(d, x, y + 6 * math.sin(gt * 2 + i), 55, a)
        sleeping = u > 0.45
        monkey(d, 500, 380, 1.0, gt * (0.3 if sleeping else 1), sleep=sleeping)
        if not sleeping:
            leaf(d, 600, 330, 40, 0.8)
        else:
            for i in range(3):
                t = (gt * 0.8 + i / 3) % 1
                ctext(d, s(620 + 60 * t + i * 10), s(260 - 160 * t), "z", s(40 + 30 * t), (255, 255, 255, int(255 * (1 - t))))
        k = ease_back((u - 0.5) / 0.3)
        if k > 0:
            # relógio meio cheio
            d.ellipse((s(720), s(640), s(900), s(820)), fill=(255, 255, 255, 60), outline=WHITE, width=int(s(6)))
            d.pieslice((s(720), s(640), s(900), s(820)), -90, 90, fill=YELLOW)
            pill(d, 400, 730, 480, 100, "≈ METADE DO DIA", 46, k=k)
        paste_crow(img, s(160), s(930) + bob, s(250), gt, angle=tilt * 0.5)
    elif kind == "ameaca":
        starfield(d, gt, 14, 300, seed=15)
        # floresta de um lado, tocos do outro, estrada no meio
        tree(d, 130, 760, 330, 0.8); tree(d, 300, 760, 360, 0.8)
        d.rectangle((s(420), s(560), s(600), s(760)), fill=ROAD)
        for y in range(580, 760, 60):
            d.rectangle((s(503), s(y), s(517), s(y + 30)), fill=YELLOW)
        k = ease_out(min(1, max(0, (u - 0.1) / 0.4)))
        for i, x in enumerate((700, 820, 940)):
            if k > i / 3:
                d.rectangle((s(x - 22), s(700), s(x + 22), s(760)), fill=TRUNK)
                d.ellipse((s(x - 22), s(690), s(x + 22), s(712)), fill=(190, 150, 110))
        monkey(d, 230, 300 + math.sin(gt * 2) * 6, 0.7, gt)
        k2 = ease_back((u - 0.45) / 0.3)
        if k2 > 0: pill(d, 540, 880, 620, 110, "AMEAÇADO!", 64, bg=RED, k=k2)
        paste_crow(img, s(900), s(380) + bob, s(260), gt, angle=tilt * 0.5, flip=True)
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
