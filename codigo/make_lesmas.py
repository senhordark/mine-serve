"""Lesmas-do-mar no porto de Siracusa (dez/2026): estudo na ZooKeys (Toso, Trainito, Furfaro;
Univ. do Salento e Genoa Marine Centre) achou 34 espécies (24 nudibrânquios) num muro do porto,
1 espécie nova (Phidiana viatrix) e o 1º registro no Mediterrâneo da Spurilla braziliana.
Baseado em make_narval.py (mesmo corvo, fundo roxo). Ilustrações originais com PIL."""
import math, sys, os, random
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp
from make_rubin import pill, starfield, s, DARKT

SEA = (40, 90, 160); SEA_D = (25, 60, 120)
WALL = (120, 115, 130); WALL_D = (90, 85, 100)
SKY_BLUE = (150, 210, 255); GREEN = (90, 220, 120); PINK = (255, 120, 170)
ORANGE = (255, 150, 60); PURPLE = (170, 110, 255); RED = (240, 80, 80); WHITE_C = (250, 250, 255)
SLUG_COLS = [(ORANGE, PURPLE), (PINK, YELLOW), (SKY_BLUE, ORANGE), (PURPLE, YELLOW), (GREEN, PINK),
             (YELLOW, SKY_BLUE), (RED, WHITE_C)]

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="Mundo escondido no porto!",
         body="Cientistas acharam um monte de lesmas-do-mar num porto cheio de navios na Itália"),
    dict(kind="muro", dur=5.0, label="FATO 01 / 06", title="34 espécies num só muro",
         body="No porto de Siracusa, na Sicília. 24 delas são nudibrânquios coloridos."),
    dict(kind="nova", dur=5.0, label="FATO 02 / 06", title="Uma espécie nova!",
         body="Phidiana viatrix: listra branca da cabeça até a ponta da cauda."),
    dict(kind="brasil", dur=5.0, label="FATO 03 / 06", title="Tem uma brasileira!",
         body="A Spurilla braziliana foi descrita no Brasil e apareceu no Mediterrâneo pela 1ª vez."),
    dict(kind="carona", dur=5.0, label="FATO 04 / 06", title="Carona de navio",
         body="9 espécies vieram de fora ou têm origem desconhecida. Navios podem trazer."),
    dict(kind="ferrao", dur=5.0, label="FATO 05 / 06", title="Roubam a arma da presa",
         body="Comem anêmonas e outros bichos que queimam e guardam as células que queimam."),
    dict(kind="cores", dur=5.0, label="FATO 06 / 06", title="Cor de aviso: não me coma!",
         body="Existem cerca de 3 mil espécies de nudibrânquios no mundo."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual curiosidade te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES


def slug(d, cx, cy, sc, gt=0.0, body=ORANGE, tip=PURPLE, flip=False, stripe=False, n_cer=9):
    """Lesma-do-mar genérica (desenho original): corpo alongado, cauda fina, dois rinóforos
    (antenas) e fileira de cerata (dedinhos) nas costas."""
    f = -1 if flip else 1
    def X(v): return s(cx + f * v * sc)
    def Y(v): return s(cy + v * sc)
    def box(x0, y0, x1, y1): return (min(X(x0), X(x1)), min(Y(y0), Y(y1)), max(X(x0), X(x1)), max(Y(y0), Y(y1)))
    wig = math.sin(gt * 2.5)
    # pé / corpo
    d.polygon([(X(-210), Y(28)), (X(-120), Y(5)), (X(120), Y(0)), (X(175), Y(20)), (X(160), Y(42)),
               (X(-120), Y(42))], fill=body)
    d.ellipse(box(110, -18, 195, 42), fill=body)
    if stripe:
        d.line([(X(185), Y(8)), (X(100), Y(10)), (X(-120), Y(22)), (X(-205), Y(28))], fill=WHITE_C,
               width=max(2, int(s(7 * sc))))
    # rinóforos
    for k, dx in enumerate((160, 185)):
        a = -1.9 + 0.15 * k + 0.08 * wig
        x1, y1 = dx + 55 * math.cos(a), -5 + 55 * math.sin(a)
        d.line([(X(dx), Y(-5)), (X(x1), Y(y1))], fill=tip, width=max(2, int(s(9 * sc))))
        d.ellipse(box(x1 - 7, y1 - 7, x1 + 7, y1 + 7), fill=tip)
    # olhinho
    d.ellipse(box(165, 2, 177, 14), fill=(20, 20, 30))
    # cerata
    for i in range(n_cer):
        t = i / max(1, n_cer - 1)
        bx = 100 - t * 210
        ln = 70 - 25 * abs(t - 0.35) + 6 * math.sin(gt * 3 + i)
        a = -math.pi / 2 - 0.35 + 0.08 * math.sin(gt * 2 + i * 0.7)
        x1, y1 = bx + ln * math.cos(a), 5 + ln * math.sin(a)
        w = 13
        d.polygon([(X(bx - w), Y(10)), (X(x1), Y(y1)), (X(bx + w), Y(10))], fill=body)
        d.ellipse(box(x1 - 10, y1 - 10, x1 + 10, y1 + 10), fill=tip)


def wall(d, x0, y0, x1, y1):
    d.rectangle((s(x0), s(y0), s(x1), s(y1)), fill=WALL)
    rows = int((y1 - y0) / 70)
    for r in range(rows + 1):
        y = y0 + r * 70
        d.line([(s(x0), s(y)), (s(x1), s(y))], fill=WALL_D, width=int(s(5)))
        off = 0 if r % 2 == 0 else 80
        for x in range(x0 + off, x1, 160):
            d.line([(s(x), s(y)), (s(x), s(min(y1, y + 70)))], fill=WALL_D, width=int(s(5)))


def water(d, y, gt, alpha=170):
    d.rectangle((s(0), s(y), s(1080), s(1000)), fill=(*SEA, alpha))
    for i in range(12):
        x = i * 100 + (gt * 40) % 100 - 50
        d.arc((s(x), s(y - 15), s(x + 100), s(y + 15)), 0, 180, fill=(255, 255, 255, 90), width=int(s(4)))


def ship(d, cx, cy, sc, col=(230, 80, 80)):
    def P(x, y): return (s(cx + x * sc), s(cy + y * sc))
    d.polygon([P(-260, 0), P(260, 0), P(210, 90), P(-220, 90)], fill=col)
    d.rectangle((*P(-140, -70), *P(60, 0)), fill=(240, 240, 245))
    for i in range(4):
        d.rectangle((*P(-120 + i * 45, -50), *P(-95 + i * 45, -25)), fill=(90, 150, 220))
    d.rectangle((*P(90, -120), *P(130, 0)), fill=(60, 60, 75))
    d.rectangle((*P(-200, -40), *P(-160, 0)), fill=(255, 200, 80))


def anemone(d, cx, cy, sc, gt):
    def P(x, y): return (s(cx + x * sc), s(cy + y * sc))
    d.rounded_rectangle((*P(-60, -20), *P(60, 120)), radius=s(30 * sc), fill=(230, 90, 120))
    for i in range(11):
        a = -math.pi + (i + 0.5) * math.pi / 11
        ln = 110 + 12 * math.sin(gt * 3 + i)
        x1, y1 = ln * math.cos(a) * 0.9, -20 + ln * math.sin(a)
        d.line([P(0, -20), P(x1, y1)], fill=(255, 150, 180), width=int(s(14 * sc)))
        d.ellipse((*P(x1 - 10, y1 - 10), *P(x1 + 10, y1 + 10)), fill=(255, 210, 225))


def blob(d, pts, col):
    d.polygon([(s(x), s(y)) for x, y in pts], fill=col)


def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    sw = 6 * math.sin(gt * 2)
    if kind in ("hook", "outro"):
        starfield(d, gt, 16, 250)
        ship(d, 720, 200, 0.75)
        water(d, 290, gt)
        wall(d, 0, 330, 300, 900)
        k = ease_back((u - 0.05) / 0.3) if kind == "hook" else 1
        if k > 0:
            slug(d, 650, 560 + sw, 1.2 * min(1, k), gt, ORANGE, PURPLE)
            slug(d, 160, 500, 0.45 * min(1, k), gt + 1, PINK, YELLOW)
            slug(d, 180, 700, 0.4 * min(1, k), gt + 2, SKY_BLUE, ORANGE, flip=True)
        k2 = ease_back((u - 0.25) / 0.3) if kind == "hook" else 1
        if k2 > 0: pill(d, 640, 760, 560, 100, "PORTO NA ITÁLIA", 54, k=k2)
        paste_crow(img, s(900), s(900) + bob, s(220), gt, angle=tilt, flip=True)
    elif kind == "muro":
        wall(d, 40, 120, 1040, 700)
        water(d, 620, gt, 140)
        rnd = random.Random(4)
        spots = [(rnd.randint(160, 920), rnd.randint(170, 600)) for _ in range(34)]
        n = int(34 * ease_out(min(1, max(0, (u - 0.05) / 0.6))))
        for i in range(n):
            x, y = spots[i]; b, t = SLUG_COLS[i % len(SLUG_COLS)]
            slug(d, x, y, 0.22, gt + i, b, t, flip=i % 2 == 0, n_cer=6)
        if n > 0: pill(d, 540, 760, 460, 100, f"{n} ESPÉCIES", 60)
        k = ease_back((u - 0.6) / 0.3)
        if k > 0: pill(d, 540, 885, 560, 90, "24 NUDIBRÂNQUIOS", 50, bg=SKY_BLUE, k=k)
        paste_crow(img, s(150), s(880) + bob, s(170), gt, angle=tilt * 0.5)
    elif kind == "nova":
        starfield(d, gt, 14, 900, seed=5)
        water(d, 700, gt, 120)
        k = ease_back((u - 0.05) / 0.3)
        if k > 0: slug(d, 560, 420 + sw, 1.6 * min(1, k), gt, (235, 170, 120), (250, 230, 200), stripe=True, n_cer=11)
        k2 = ease_back((u - 0.35) / 0.3)
        if k2 > 0:
            d.line([(s(300), s(560)), (s(780), s(560))], fill=YELLOW, width=int(s(6)))
            ctext(d, s(540), s(610), "listra branca", s(46), YELLOW)
            pill(d, 540, 160, 520, 100, "ESPÉCIE NOVA!", 60, k=k2)
        paste_crow(img, s(900), s(900) + bob, s(180), gt, angle=tilt * 0.5, flip=True)
    elif kind == "brasil":
        d.rectangle((s(0), s(200), s(1080), s(760)), fill=(*SEA_D, 150))
        blob(d, [(80, 380), (200, 330), (310, 380), (330, 480), (270, 620), (190, 700), (150, 600), (90, 500)], GREEN)
        ctext(d, s(205), s(520), "BRASIL", s(40), DARKT)
        blob(d, [(640, 230), (980, 215), (1010, 300), (900, 330), (760, 320), (650, 300)], SKY_BLUE)
        ctext(d, s(820), s(380), "MEDITERRÂNEO", s(36), WHITE)
        k = ease_out(min(1, max(0, (u - 0.1) / 0.5)))
        x0, y0, x1, y1 = 330, 430, 780, 260
        pts = [(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t - 160 * math.sin(math.pi * t)) for t in [i / 30 for i in range(31)]]
        m = int(30 * k)
        for i in range(0, m, 2):
            d.line([(s(pts[i][0]), s(pts[i][1])), (s(pts[i + 1][0]), s(pts[i + 1][1]))], fill=YELLOW, width=int(s(8)))
        px, py = pts[m]
        slug(d, px, py - 30, 0.35, gt, (200, 140, 100), SKY_BLUE, n_cer=8)
        k2 = ease_back((u - 0.55) / 0.3)
        if k2 > 0: pill(d, 540, 850, 520, 100, "1º REGISTRO", 60, k=k2)
        paste_crow(img, s(920), s(620) + bob, s(170), gt, angle=tilt * 0.5, flip=True)
    elif kind == "carona":
        starfield(d, gt, 12, 200, seed=7)
        water(d, 400, gt)
        k = ease_out(min(1, max(0, (u - 0.0) / 0.7)))
        sx = 1300 - 760 * k
        ship(d, sx, 330, 1.0, col=(80, 160, 230))
        for i, (dx, dy, c) in enumerate(((-150, 430, 0), (-30, 440, 1), (90, 425, 2))):
            b, t = SLUG_COLS[c]
            slug(d, sx + dx, dy, 0.25, gt + i, b, t, n_cer=6)
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0: pill(d, 540, 680, 560, 100, "9 ESPÉCIES DE FORA", 52, k=k2)
        paste_crow(img, s(170), s(880) + bob, s(180), gt, angle=tilt * 0.5)
    elif kind == "ferrao":
        starfield(d, gt, 14, 900, seed=9)
        anemone(d, 260, 470, 1.2, gt)
        slug(d, 700, 520 + sw, 1.0, gt, (240, 240, 250), ORANGE, flip=True, n_cer=10)
        k = ease_out(min(1, max(0, (u - 0.2) / 0.5)))
        for i in range(6):
            t = (k + i / 6) % 1 if k >= 1 else k * (i + 1) / 6
            x = 340 + 380 * t; y = 420 - 60 * math.sin(math.pi * t)
            star(d, s(x), s(y), s(18), (255, 214, 102, 230))
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0: pill(d, 540, 800, 620, 100, "VIRA ARMA DE DEFESA", 50, k=k2)
        paste_crow(img, s(930), s(910) + bob, s(160), gt, angle=tilt * 0.5, flip=True)
    elif kind == "cores":
        starfield(d, gt, 14, 900, seed=11)
        pos = [(300, 230), (760, 260), (300, 500), (760, 520), (530, 700)]
        for i, (x, y) in enumerate(pos):
            k = ease_back((u - 0.05 - i * 0.1) / 0.3)
            if k <= 0: continue
            b, t = SLUG_COLS[i]
            slug(d, x, y + sw * 0.5, 0.75 * min(1, k), gt + i, b, t, flip=i % 2 == 1)
        k2 = ease_back((u - 0.55) / 0.3)
        if k2 > 0: pill(d, 540, 120, 520, 100, "NÃO ME COMA!", 62, bg=RED, fg=WHITE, k=k2)
        k3 = ease_back((u - 0.7) / 0.3)
        if k3 > 0: pill(d, 540, 880, 480, 90, "≈ 3 MIL ESPÉCIES", 50, k=k3)
        paste_crow(img, s(140), s(900) + bob, s(150), gt, angle=tilt * 0.5)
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
