"""3ª caminhada espacial em 6 dias conserta o resfriamento da Estação Espacial (29/12/2026) — baseado em
make_nautilo.py (mesmo corvo, fundo roxo, 6 fatos). Ilustrações originais desenhadas com PIL."""
import math, sys, os, random
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_arvorecosmica import pill, panel, sun, s, DARKT, BLUE, ICE, GREEN, SUN, ORANGE, GREY

SPACE = (14, 12, 48); SUIT = (240, 240, 245); VISOR = (230, 175, 60); TRUSS = (190, 195, 210)
SOLAR = (60, 90, 190); SOLARL = (120, 150, 240); RED = (240, 90, 90); WATER = (50, 140, 220)
COLD = (120, 200, 255); HOT = (255, 120, 60); TANK = (90, 200, 140)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA HOJE", title="3 saídas da estação em 6 dias!",
         body="Astronautas consertaram o resfriamento da nave."),
    dict(kind="bomba", dur=5.0, label="FATO 01 / 06", title="Uma bomba parou no dia 21",
         body="A estação tem 2 sistemas. O outro seguiu funcionando."),
    dict(kind="relogio", dur=5.0, label="FATO 02 / 06", title="Quase 19 horas lá fora",
         body="Saídas em 24, 27 e 29 de dezembro. A de hoje: 6h27."),
    dict(kind="temp", dur=5.0, label="FATO 03 / 06", title="Do forno ao congelador",
         body="No sol, até 120 °C. Na sombra, até −160 °C."),
    dict(kind="oxigenio", dur=5.0, label="FATO 04 / 06", title="Horas de oxigênio puro",
         body="Tira o nitrogênio do corpo e evita bolhas no sangue."),
    dict(kind="piscina", dur=5.0, label="FATO 05 / 06", title="Treino numa piscina enorme",
         body="7 horas de treino para cada hora no espaço. Mais de 23 milhões de litros."),
    dict(kind="historia", dur=5.0, label="FATO 06 / 06", title="A 1ª durou só 10 minutos",
         body="Foi em 1965. Só nessa estação já foram 289 caminhadas."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual curiosidade te surpreendeu?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES


def space_bg(d, gt, x0=70, y0=320, x1=1010, y1=980):
    d.rounded_rectangle((s(x0), s(y0), s(x1), s(y1)), radius=s(30), fill=SPACE + (230,))
    rnd = random.Random(7)
    for i in range(40):
        x = rnd.uniform(x0 + 20, x1 - 20); y = rnd.uniform(y0 + 20, y1 - 20)
        r = rnd.uniform(1.5, 4) * (0.7 + 0.3 * math.sin(gt * 2 + i))
        d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=(255, 255, 255, 200))


def station(d, cx, cy, sc, gt, k=1.0):
    """estação espacial genérica: treliça + módulos + 4 painéis solares + radiadores."""
    sc *= k
    if sc < 0.05: return
    def R(x0, y0, x1, y1, col, rad=0):
        d.rounded_rectangle((s(cx + x0 * sc), s(cy + y0 * sc), s(cx + x1 * sc), s(cy + y1 * sc)), radius=s(rad * sc), fill=col)
    R(-330, -14, 330, 14, TRUSS, 4)
    for sx in (-1, 1):
        for sy in (-1, 1):
            x0 = sx * 250
            R(x0 - 50, sy * 30 if sy > 0 else -190, x0 + 50, 190 if sy > 0 else -30, SOLAR, 4)
            for j in range(6):
                yy = (30 + j * 27) * sy
                d.line([(s(cx + (x0 - 50) * sc), s(cy + yy * sc)), (s(cx + (x0 + 50) * sc), s(cy + yy * sc))], fill=SOLARL, width=max(1, int(s(2 * sc))))
    R(-40, -120, 40, 120, (225, 225, 230), 30)
    R(-110, -40, 110, 40, (210, 210, 220), 30)
    for sy in (-1, 1):
        R(-140, sy * 60 - 8 if sy > 0 else -60 - 40, -100, sy * 100 if sy > 0 else -52, (245, 245, 250), 3)


def astronaut(d, x, y, r, gt, wave=0.0, flip=False):
    """astronauta genérico com traje branco e visor dourado."""
    f = -1 if flip else 1
    w = int(s(max(3, r * 0.32)))
    a = math.sin(gt * 2 + wave) * 0.4
    # mochila
    d.rounded_rectangle((s(x - f * r * 0.75 - r * 0.25), s(y - r * 0.35), s(x - f * r * 0.75 + r * 0.25), s(y + r * 0.75)), radius=s(r * 0.1), fill=(210, 210, 220))
    # pernas
    d.line([(s(x - r * 0.22), s(y + r * 0.9)), (s(x - r * 0.35), s(y + r * 1.6))], fill=SUIT, width=w)
    d.line([(s(x + r * 0.22), s(y + r * 0.9)), (s(x + r * 0.45), s(y + r * 1.55))], fill=SUIT, width=w)
    # braços
    d.line([(s(x - r * 0.5), s(y)), (s(x - r * 1.0), s(y + r * 0.6))], fill=SUIT, width=w)
    d.line([(s(x + f * r * 0.5), s(y)), (s(x + f * r * (0.9 + 0.2 * a)), s(y - r * (0.6 + a * 0.5)))], fill=SUIT, width=w)
    # corpo
    d.rounded_rectangle((s(x - r * 0.55), s(y - r * 0.3), s(x + r * 0.55), s(y + r * 1.0)), radius=s(r * 0.3), fill=SUIT)
    d.rectangle((s(x - r * 0.3), s(y + r * 0.1), s(x + r * 0.3), s(y + r * 0.4)), fill=(200, 205, 220))
    d.ellipse((s(x - r * 0.08), s(y + r * 0.16), s(x + r * 0.08), s(y + r * 0.32)), fill=RED)
    # capacete
    d.ellipse((s(x - r * 0.55), s(y - r * 1.05), s(x + r * 0.55), s(y + r * 0.0)), fill=SUIT)
    d.ellipse((s(x - r * 0.38 + f * r * 0.06), s(y - r * 0.85), s(x + r * 0.38 + f * r * 0.06), s(y - r * 0.2)), fill=VISOR)
    d.ellipse((s(x - r * 0.25 + f * r * 0.06), s(y - r * 0.75), s(x - r * 0.08 + f * r * 0.06), s(y - r * 0.55)), fill=(255, 240, 200))


def tether(d, x0, y0, x1, y1, gt):
    pts = []
    for i in range(21):
        t = i / 20
        sag = math.sin(t * math.pi) * (40 + 12 * math.sin(gt * 1.5))
        pts.append((s(x0 + (x1 - x0) * t), s(y0 + (y1 - y0) * t + sag)))
    d.line(pts, fill=(255, 220, 120), width=int(s(4)))


def pipe_loop(d, x, y, w, h, col, ok, gt, lab):
    d.rounded_rectangle((s(x - w / 2), s(y - h / 2), s(x + w / 2), s(y + h / 2)), radius=s(40), outline=col, width=int(s(16)))
    if ok:
        for i in range(5):
            t = (gt * 0.25 + i / 5) % 1
            per = 2 * (w + h); p = t * per
            if p < w: px, py = x - w / 2 + p, y - h / 2
            elif p < w + h: px, py = x + w / 2, y - h / 2 + (p - w)
            elif p < 2 * w + h: px, py = x + w / 2 - (p - w - h), y + h / 2
            else: px, py = x - w / 2, y + h / 2 - (p - 2 * w - h)
            d.ellipse((s(px - 12), s(py - 12), s(px + 12), s(py + 12)), fill=WHITE)
    # bomba
    d.ellipse((s(x - 50), s(y + h / 2 - 50), s(x + 50), s(y + h / 2 + 50)), fill=(80, 80, 110), outline=col, width=int(s(6)))
    pill(d, x, y, 120, 90, lab, 60, bg=WHITE)


def check(d, x, y, r, ok=True):
    d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=(GREEN if ok else RED))
    if ok:
        d.line([(s(x - r * 0.45), s(y)), (s(x - r * 0.1), s(y + r * 0.38)), (s(x + r * 0.5), s(y - r * 0.4))], fill=WHITE, width=int(s(r * 0.22)))
    else:
        d.line([(s(x - r * 0.4), s(y - r * 0.4)), (s(x + r * 0.4), s(y + r * 0.4))], fill=WHITE, width=int(s(r * 0.22)))
        d.line([(s(x - r * 0.4), s(y + r * 0.4)), (s(x + r * 0.4), s(y - r * 0.4))], fill=WHITE, width=int(s(r * 0.22)))


def clock(d, x, y, r, gt, frac):
    d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=WHITE)
    d.pieslice((s(x - r * 0.9), s(y - r * 0.9), s(x + r * 0.9), s(y + r * 0.9)), -90, -90 + 360 * frac, fill=(255, 210, 90))
    for i in range(12):
        a = i / 12 * 2 * math.pi
        d.line([(s(x + math.cos(a) * r * 0.8), s(y + math.sin(a) * r * 0.8)), (s(x + math.cos(a) * r * 0.92), s(y + math.sin(a) * r * 0.92))], fill=DARKT, width=int(s(5)))
    a = -math.pi / 2 + gt * 2
    d.line([(s(x), s(y)), (s(x + math.cos(a) * r * 0.7), s(y + math.sin(a) * r * 0.7))], fill=DARKT, width=int(s(8)))
    d.line([(s(x), s(y)), (s(x + math.cos(a / 12) * r * 0.45), s(y + math.sin(a / 12) * r * 0.45))], fill=DARKT, width=int(s(10)))
    d.ellipse((s(x - 12), s(y - 12), s(x + 12), s(y + 12)), fill=DARKT)


def thermometer(d, x, y, h, level, col):
    d.rounded_rectangle((s(x - 32), s(y - h / 2), s(x + 32), s(y + h / 2)), radius=s(32), fill=WHITE)
    d.ellipse((s(x - 55), s(y + h / 2 - 60), s(x + 55), s(y + h / 2 + 50)), fill=WHITE)
    d.ellipse((s(x - 42), s(y + h / 2 - 47), s(x + 42), s(y + h / 2 + 37)), fill=col)
    top = y + h / 2 - 20 - (h - 50) * level
    d.rounded_rectangle((s(x - 16), s(top), s(x + 16), s(y + h / 2)), radius=s(16), fill=col)


def tank(d, x, y, w, h):
    d.rounded_rectangle((s(x - w / 2), s(y - h / 2), s(x + w / 2), s(y + h / 2)), radius=s(w / 2), fill=TANK)
    d.rectangle((s(x - 20), s(y - h / 2 - 30), s(x + 20), s(y - h / 2 + 5)), fill=GREY)
    pill(d, x, y, w * 0.85, 80, "O2", 52, bg=WHITE)


def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    panel(d, 40, 120, 1040, 1010)
    sw = math.sin(gt * 1.3) * 10
    if kind == "hook":
        space_bg(d, gt)
        k = ease_out(min(1, u / 0.4))
        station(d, 470, 560, 1.0, gt, k=k)
        k2 = ease_back((u - 0.3) / 0.3)
        if k2 > 0:
            tether(d, 560, 600, 700, 760 + sw, gt)
            astronaut(d, 720, 760 + sw, 55 * k2, gt)
        k3 = ease_back((u - 0.45) / 0.3)
        if k3 > 0: pill(d, 540, 220, 720, 104, "3 SAÍDAS EM 6 DIAS", 54, k=k3)
        paste_crow(img, s(880), s(880) + bob, s(300), gt, angle=tilt, flip=True)
    elif kind == "bomba":
        pipe_loop(d, 300, 540, 330, 330, COLD, True, gt, "A")
        okb = u > 0.6
        pipe_loop(d, 760, 540, 330, 330, (GREEN if okb else RED), okb, gt, "B")
        k = ease_back((u - 0.15) / 0.25)
        if k > 0 and not okb: check(d, 900, 380, 46 * k, False)
        if okb: check(d, 900, 380, 46 * ease_back((u - 0.6) / 0.2), True)
        k2 = ease_back((u - 0.05) / 0.3)
        if k2 > 0: pill(d, 540, 220, 520, 104, "21 DE DEZ.", 66, k=k2)
        k3 = ease_back((u - 0.35) / 0.3)
        if k3 > 0: pill(d, 300, 830, 330, 76, "seguiu firme", 38, bg=WHITE, k=k3)
        paste_crow(img, s(880), s(910) + bob, s(190), gt, angle=tilt * 0.5, flip=True)
    elif kind == "relogio":
        clock(d, 300, 560, 190, gt, min(1, u * 1.4) * 0.79)
        bars = [("24/12", 6 + 20 / 60, "6h20"), ("27/12", 6 + 9 / 60, "6h09"), ("29/12", 6 + 27 / 60, "6h27")]
        for i, (lab, hrs, t) in enumerate(bars):
            kk = ease_out(min(1, max(0, (u - 0.15 - i * 0.12) / 0.3)))
            yy = 420 + i * 150
            if kk > 0:
                d.rounded_rectangle((s(560), s(yy - 40), s(560 + 400 * kk * hrs / 6.5), s(yy + 40)), radius=s(20), fill=(SUN if i == 2 else BLUE))
                pill(d, 640, yy - 75, 150, 50, lab, 30, bg=WHITE, k=kk)
                if kk > 0.9: pill(d, 760, yy, 140, 60, t, 36, bg=WHITE)
        k3 = ease_back((u - 0.05) / 0.3)
        if k3 > 0: pill(d, 540, 220, 560, 104, "≈ 19 HORAS", 66, k=k3)
        paste_crow(img, s(170), s(900) + bob, s(200), gt, angle=tilt * 0.5)
    elif kind == "temp":
        d.rounded_rectangle((s(70), s(320), s(540), s(980)), radius=s(30), fill=(255, 180, 80, 90))
        d.rounded_rectangle((s(540), s(320), s(1010), s(980)), radius=s(30), fill=SPACE + (220,))
        sun(d, 170, 420, 60, gt=gt)
        k = ease_out(min(1, max(0, (u - 0.05) / 0.5)))
        thermometer(d, 330, 640, 420, 0.9 * k, HOT)
        thermometer(d, 760, 640, 420, 0.9 * (1 - k) + 0.05, COLD)
        k2 = ease_back((u - 0.3) / 0.3)
        if k2 > 0:
            pill(d, 330, 920, 300, 84, "+120 °C", 48, bg=WHITE, k=k2)
            pill(d, 760, 920, 300, 84, "−160 °C", 48, bg=WHITE, k=k2)
        k3 = ease_back((u - 0.05) / 0.3)
        if k3 > 0: pill(d, 540, 220, 620, 104, "SOL x SOMBRA", 64, k=k3)
        astronaut(d, 540, 520 + sw, 55, gt)
        paste_crow(img, s(920), s(420) + bob, s(150), gt, angle=tilt * 0.5, flip=True)
    elif kind == "oxigenio":
        tank(d, 260, 600, 170, 420)
        d.line([(s(300), s(400)), (s(420), s(360)), (s(520), s(470))], fill=GREY, width=int(s(12)))
        astronaut(d, 600, 580, 120, gt)
        k = ease_out(min(1, max(0, (u - 0.15) / 0.6)))
        rnd = random.Random(3)
        for i in range(10):
            ph = (gt * 0.4 + rnd.uniform(0, 1)) % 1
            if k > 0.05:
                bx = 720 + ph * 230 + rnd.uniform(-20, 20); by = 560 - ph * 200 + rnd.uniform(-60, 60)
                r = 26
                d.ellipse((s(bx - r), s(by - r), s(bx + r), s(by + r)), fill=(170, 140, 255, int(200 * (1 - ph))))
        k2 = ease_back((u - 0.35) / 0.3)
        if k2 > 0: pill(d, 830, 800, 300, 76, "sai o N2", 40, bg=WHITE, k=k2)
        k3 = ease_back((u - 0.05) / 0.3)
        if k3 > 0: pill(d, 540, 220, 600, 104, "OXIGÊNIO PURO", 60, k=k3)
        paste_crow(img, s(170), s(920) + bob, s(180), gt, angle=tilt * 0.5)
    elif kind == "piscina":
        d.rounded_rectangle((s(90), s(420), s(990), s(960)), radius=s(24), fill=WATER + (200,))
        for i in range(6):
            yy = 450 + i * 18 + math.sin(gt * 2 + i) * 4
            d.line([(s(110), s(yy + 30 * i)), (s(970), s(yy + 30 * i))], fill=(140, 200, 255, 60), width=int(s(3)))
        d.rectangle((s(230), s(700), s(640), s(720)), fill=TRUSS)
        astronaut(d, 470, 620 + sw, 75, gt)
        for i in range(6):
            by = 560 - ((gt * 80 + i * 70) % 140)
            d.ellipse((s(500 - 8 + i * 4), s(by - 8), s(500 + 8 + i * 4), s(by + 8)), outline=(220, 240, 255), width=int(s(3)))
        k = ease_back((u - 0.15) / 0.3)
        if k > 0: pill(d, 790, 560, 300, 90, "1 h = 7 h", 50, bg=WHITE, k=k)
        k2 = ease_back((u - 0.35) / 0.3)
        if k2 > 0: pill(d, 540, 880, 560, 80, "+23 milhões de litros", 40, bg=WHITE, k=k2)
        k3 = ease_back((u - 0.05) / 0.3)
        if k3 > 0: pill(d, 540, 220, 560, 104, "TREINO", 70, k=k3)
        paste_crow(img, s(880), s(360) + bob, s(170), gt, angle=tilt * 0.5, flip=True)
    elif kind == "historia":
        d.line([(s(140), s(620)), (s(940), s(620))], fill=WHITE, width=int(s(10)))
        k = ease_back((u - 0.05) / 0.3)
        if k > 0:
            d.ellipse((s(200 - 24), s(620 - 24), s(200 + 24), s(620 + 24)), fill=SUN)
            pill(d, 230, 520, 220, 80, "1965", 46, bg=WHITE, k=k)
            pill(d, 230, 720, 240, 80, "10 min", 46, k=k)
            astronaut(d, 260, 380 + sw, 45 * k, gt)
        k2 = ease_back((u - 0.35) / 0.3)
        if k2 > 0:
            d.ellipse((s(800 - 24), s(620 - 24), s(800 + 24), s(620 + 24)), fill=GREEN)
            pill(d, 800, 520, 220, 80, "hoje", 46, bg=WHITE, k=k2)
            pill(d, 780, 740, 400, 84, "289 na estação", 44, k=k2)
            station(d, 800, 400, 0.33, gt, k=k2)
        k3 = ease_back((u - 0.05) / 0.3)
        if k3 > 0: pill(d, 540, 220, 600, 104, "A PRIMEIRA", 66, k=k3)
        paste_crow(img, s(540), s(900) + bob, s(180), gt, angle=tilt * 0.5)
    elif kind == "outro":
        space_bg(d, gt)
        station(d, 360, 520, 0.7, gt)
        tether(d, 400, 560, 420, 780 + sw, gt)
        astronaut(d, 430, 780 + sw, 50, gt)
        paste_crow(img, s(840), s(620) + bob, s(480), gt, angle=tilt, flip=True)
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
