"""Vídeo LONGO (22/12/2026): começou o verão + a cigarra de Goiás que canta na seca (Ariasa iporaensis, UEG)
e 15 curiosidades sobre as cigarras. Base: make_avesdino.py / make_longo.py. Desenhos originais com PIL.
Uso: python3 make_cigarra.py durs d0,...,d16 [preview | i,j,...]"""
import math, sys, os
from PIL import Image, ImageDraw
import make_longo as ML
import make_corvo as C
import make_lua as L
import make_elnino as E
import make_peixe as P
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp
from make_peixe import s, pill, box
from make_rubin import starfield

N = 15
def F(i, kind, num, title, body):
    return dict(kind=kind, dur=20.0, label=f"FATO {i:02d} / {N}", title=title, body=body, num=num)

SCENES = [
    dict(kind="hook", dur=15.0, label="EM ALTA", title="Começou o verão!",
         body="E uma cigarra de Goiás chama atenção: ela canta justamente na seca.", num=""),
    F(1, "macho", "SÓ OS MACHOS", "Só os machos cantam", "Duas membranas na barriga vibram. A barriga oca vira caixa de som."),
    F(2, "barulho", "~120 dB", "Barulho de show", "Uma cigarra da Austrália chega perto de 120 decibéis, bem de perto."),
    F(3, "subterra", "SOB A TERRA", "Uma vida enterrada", "O filhote vive no solo, chupando a seiva das raízes."),
    F(4, "periodica", "13 OU 17 ANOS", "Anos debaixo da terra", "Nos EUA, cigarras saem juntas a cada 13 ou 17 anos."),
    F(5, "primos", "NÚMEROS PRIMOS", "Cigarras matemáticas?", "13 e 17 são primos. Uma hipótese: fugir do ritmo dos predadores."),
    F(6, "dupla", "1803 → 2245", "Encontro raro em 2024", "Um grupo de 13 e outro de 17 anos saíram juntos. Próximo: 2245!"),
    F(7, "casca", "CASQUINHA", "A casquinha no tronco", "Não é cigarra morta: é a pele que o filhote deixou na muda."),
    F(8, "mito", "MITO", "Canta até estourar?", "Lenda! A casca aberta é só a troca de pele (exúvia)."),
    F(9, "xixi", "XIXI EM JATO", "Xixi em jato", "Raro em inseto tão pequeno: a maioria solta só gotinhas."),
    F(10, "asa", "ASA ANTIBACTÉRIA", "Asas que rasgam bactérias", "Pontinhas minúsculas na asa esticam e rompem certas bactérias."),
    F(11, "suor", "ELA SUA!", "Cigarras que suam", "No deserto, soltam água por poros e seguem ativas no calor extremo."),
    F(12, "inofensiva", "NÃO PICA", "Barulhenta, mas inofensiva", "Sem ferrão e sem mordida: a boca é um canudinho para seiva."),
    F(13, "cafe", "CAFEZAL", "A cigarra do cafeeiro", "Os filhotes sugam as raízes do pé de café: é uma praga no Brasil."),
    F(14, "gigante", "≈ 18–20 CM", "Uma cigarra gigante", "No sudeste da Ásia: 18 a 20 cm de asa aberta, corpo de ~7 cm."),
    F(15, "especies", "3 MIL+", "Mais de 3 mil tipos", "E ainda surgem novas, como a Ariasa iporaensis, de Goiás."),
    dict(kind="outro", dur=6.0, label="E AÍ?", title="Qual te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!", num=""),
]

BODY = (70, 95, 60); BODY2 = (45, 60, 40); EYE = (200, 60, 50); WING = (210, 240, 255, 110); VEIN = (60, 90, 70, 200)
BARK = (110, 75, 50); BARK2 = (80, 52, 35); LEAF = (70, 150, 80); LEAF2 = (50, 115, 60)
SOIL = (105, 70, 45); SOIL2 = (70, 45, 30); SKY = (120, 180, 235); SHELL = (185, 130, 70); SHELL2 = (140, 95, 50)
SUN = (255, 214, 102); RED = (230, 70, 60); BLUE = (110, 190, 255)

def P_(cx, cy, sc, x, y, a=0.0):
    ca, sa = math.cos(a), math.sin(a)
    return (s(cx + (x * ca - y * sa) * sc), s(cy + (x * sa + y * ca) * sc))

def cicada(d, cx, cy, sc, gt=0.0, ang=0.0, body=BODY, body2=BODY2, wings=True, shell=False, buzz=0.0):
    """Cigarra vista de cima, cabeça para cima (ang em radianos gira o desenho)."""
    q = lambda x, y: P_(cx, cy, sc, x, y, ang)
    sw = abs(math.sin(ang)) > 0.7
    def el(x0, y0, x1, y1, **kw):
        mx, my = q((x0 + x1) / 2, (y0 + y1) / 2); rx, ry = s(abs(x1 - x0) / 2 * sc), s(abs(y1 - y0) / 2 * sc)
        if sw: rx, ry = ry, rx
        d.ellipse((mx - rx, my - ry, mx + rx, my + ry), **kw)
    j = math.sin(gt * 40) * buzz
    if wings and not shell:
        for side in (-1, 1):
            pts = [q(side * 20, -40), q(side * (95 + j), 60), q(side * (85 + j), 190), q(side * 40, 210), q(side * 10, 40)]
            d.polygon(pts, fill=WING, outline=VEIN)
            d.line([q(side * 18, -20), q(side * 70, 180)], fill=VEIN, width=max(1, int(s(3 * sc))))
            d.line([q(side * 30, 20), q(side * 88, 120)], fill=VEIN, width=max(1, int(s(2 * sc))))
    c1, c2 = (SHELL, SHELL2) if shell else (body, body2)
    d.polygon([q(-38, 10), q(38, 10), q(30, 130), q(0, 160), q(-30, 130)], fill=c2)  # abdômen
    for k in range(4):
        y = 40 + k * 25
        d.line([q(-32 + k * 2, y), q(32 - k * 2, y)], fill=c1, width=max(1, int(s(4 * sc))))
    el(-45, -45, 45, 35, fill=c1)  # tórax
    d.polygon([q(-55, -70), q(55, -70), q(40, -40), q(-40, -40)], fill=c2)  # cabeça larga
    for side in (-1, 1):
        ex, ey = side * 58, -62
        el(ex - 16, ey - 14, ex + 16, ey + 14, fill=(SHELL2 if shell else EYE))
    if shell:
        d.line([q(0, -40), q(0, 30)], fill=(60, 40, 25), width=max(2, int(s(10 * sc))))  # fenda nas costas
    else:
        d.polygon([q(-10, -32), q(10, -32), q(0, -10)], fill=(140, 200, 120))

def soundwaves(d, x, y, gt, n=3, col=WHITE, r0=40, step=45, side=1):
    for k in range(n):
        r = r0 + k * step + (gt * 60) % step
        a = int(220 * (1 - (r - r0) / (n * step)))
        if side > 0: d.arc((s(x - r), s(y - r), s(x + r), s(y + r)), -45, 45, fill=col + (max(0, a),), width=int(s(8)))
        else: d.arc((s(x - r), s(y - r), s(x + r), s(y + r)), 135, 225, fill=col + (max(0, a),), width=int(s(8)))

def trunk(d, x0, x1, top=40, bot=1000):
    box(d, x0, top, x1, bot, BARK, BARK2, n=12)
    for i in range(7):
        y = top + 40 + i * 130
        d.line([(s(x0 + 20), s(y)), (s(x0 + 40), s(y + 70))], fill=BARK2, width=int(s(6)))
        d.line([(s(x1 - 30), s(y + 50)), (s(x1 - 50), s(y + 120))], fill=BARK2, width=int(s(6)))

def sun(d, x, y, r, gt):
    for k in range(12):
        a = gt * 0.5 + k * math.pi / 6
        d.line([(s(x + math.cos(a) * (r + 15)), s(y + math.sin(a) * (r + 15))),
                (s(x + math.cos(a) * (r + 50)), s(y + math.sin(a) * (r + 50)))], fill=SUN + (200,), width=int(s(8)))
    d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=SUN)

def soil(d, top=520, bot=1000):
    box(d, 40, top, 1040, bot, SOIL, SOIL2, n=16)
    for i in range(25):
        x = 60 + (i * 137) % 960; y = top + 30 + (i * 71) % (bot - top - 50)
        d.ellipse((s(x - 6), s(y - 4), s(x + 6), s(y + 4)), fill=(130, 95, 65))

def roots(d, x, top, depth=380, col=(200, 170, 120)):
    for k, dx in enumerate((-160, -80, 0, 70, 150)):
        pts = [(x + dx * t + 25 * math.sin(t * 5 + k), top + depth * t * (0.7 + 0.1 * k)) for t in [i / 10 for i in range(11)]]
        d.line([(s(a), s(b)) for a, b in pts], fill=col, width=int(s(10 - k)))

def nymph(d, cx, cy, sc, gt, col=SHELL, col2=SHELL2):
    q = lambda x, y: P_(cx, cy, sc, x, y)
    d.ellipse((*q(-40, -30), *q(40, 110)), fill=col2)
    d.ellipse((*q(-45, -70), *q(45, 10)), fill=col)
    for side in (-1, 1):
        for k in range(3):
            y = -30 + k * 30
            d.line([q(side * 38, y), q(side * (75 + 8 * math.sin(gt * 3 + k)), y + 25)], fill=col2, width=int(s(8 * sc)))
        d.ellipse((*q(side * 40 - 12, -70), *q(side * 40 + 12, -48)), fill=(90, 60, 30))

def numpill(d, sc, u, x=540, y=280):
    k = ease_back((u - 0.15) / 0.12)
    if k > 0 and sc.get("num"):
        txt = sc["num"]; w = max(360, 44 * len(txt) + 90)
        pill(d, x, y, w, 120, txt, 66, k=k)

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    sc = next(x for x in SCENES if x["kind"] == kind)
    g = max(0.01, ease_back(min(1, lt / 1.2)))
    def kk(t0): return ease_back((lt - t0) / 0.6)
    crow = (930, 870, 220); flip = True
    if kind == "hook":
        sun(d, 840, 170, 80, gt)
        trunk(d, 120, 360, 60, 1000)
        cicada(d, 240, 520, 1.1 * g, gt, buzz=4)
        soundwaves(d, 380, 470, gt, n=3, col=YELLOW)
        if kk(1.5) > 0: pill(d, 700, 620, 420, 100, "VERÃO!", 60, k=kk(1.5))
        if lt > 5: pill(d, 640, 780, 560, 100, "CANTA NA SECA", 52, bg=WHITE, k=kk(5))
        crow = (900, 420, 220)
    elif kind == "outro":
        sun(d, 860, 520, 70, gt)
        trunk(d, 140, 340, 400, 1000)
        for k in range(3):
            cicada(d, 240, 500 + k * 190, 0.5, gt + k, buzz=3)
            soundwaves(d, 330, 480 + k * 190, gt + k * 0.3, n=2, col=YELLOW, r0=30, step=35)
        crow = (820, 800, 260)
    elif kind == "macho":
        cicada(d, 400, 560, 1.7 * g, gt, buzz=2)
        p = 0.5 + 0.5 * math.sin(gt * 18)
        for side in (-1, 1):
            x, y = 400 + side * 60, 640
            d.ellipse((s(x - 24 - 6 * p), s(y - 24 - 6 * p), s(x + 24 + 6 * p), s(y + 24 + 6 * p)), outline=YELLOW, width=int(s(8)))
        soundwaves(d, 600, 650, gt, n=4, col=YELLOW)
        soundwaves(d, 200, 650, gt, n=4, col=YELLOW, side=-1)
        if kk(2) > 0: pill(d, 400, 930, 420, 80, "membranas vibram", 40, bg=WHITE, k=kk(2))
    elif kind == "barulho":
        cicada(d, 250, 600, 1.1 * g, gt, buzz=5)
        soundwaves(d, 360, 600, gt, n=4, col=YELLOW)
        lv = min(1, lt / 5)
        for i in range(10):
            on = i < int(10 * lv * (0.92 + 0.08 * math.sin(gt * 9)))
            col = lerp((90, 220, 120), RED, i / 9) if on else (80, 70, 110)
            d.rounded_rectangle((s(560 + i * 34), s(820 - i * 50), s(588 + i * 34), s(840)), radius=s(6), fill=col)
        if kk(3) > 0: pill(d, 720, 930, 420, 80, "show de rock", 42, bg=WHITE, k=kk(3))
        crow = (930, 380, 180)
    elif kind == "subterra":
        box(d, 40, 380, 1040, 520, SKY, (170, 210, 240), n=8)
        d.ellipse((s(360), s(330), s(720), s(560)), fill=LEAF)
        d.rectangle((s(520), s(470), s(560), s(530)), fill=BARK)
        soil(d, 520, 1000)
        roots(d, 540, 520, 420)
        nymph(d, 680, 800, 0.9 * g, gt)
        d.line([(s(650), s(760)), (s(620), s(720))], fill=YELLOW, width=int(s(6)))
        crow = (930, 420, 180)
    elif kind == "periodica":
        box(d, 40, 380, 1040, 640, SKY, (170, 210, 240), n=8)
        soil(d, 640, 1000)
        n = int(min(1, lt / 6) * 12)
        for i in range(n):
            x = 100 + (i * 173) % 860; y = 450 + (i * 97) % 160
            cicada(d, x, y, 0.32, gt + i, ang=(i % 5 - 2) * 0.3, buzz=2)
        for i in range(8):
            x = 100 + i * 120
            d.ellipse((s(x - 18), s(660), s(x + 18), s(680)), fill=(40, 25, 15))
        if kk(1) > 0: pill(d, 300, 820, 220, 110, "13", 72, bg=WHITE, k=kk(1))
        if kk(1.6) > 0: pill(d, 640, 820, 220, 110, "17", 72, bg=WHITE, k=kk(1.6))
        crow = (930, 860, 170)
    elif kind == "primos":
        for i in range(20):
            n = i + 1; x = 140 + (i % 5) * 160; y = 420 + (i // 5) * 140
            hot = n in (13, 17)
            k = min(1, max(0, (lt - 0.1 * i) / 0.4))
            if k <= 0: continue
            bg = YELLOW if (hot and lt > 3) else (90, 70, 140)
            d.rounded_rectangle((s(x - 60), s(y - 55), s(x + 60), s(y + 55)), radius=s(20), fill=bg)
            ctext(d, s(x), s(y - 32), str(n), s(52), (30, 20, 50) if (hot and lt > 3) else WHITE)
        if lt > 3: cicada(d, 900, 900, 0.45, gt, ang=0.4, buzz=2)
        crow = (930, 300, 160)
    elif kind == "dupla":
        d.line([(s(110), s(760)), (s(970), s(760))], fill=WHITE, width=int(s(8)))
        for x, yr, t0 in ((170, "1803", 0.5), (540, "2024", 1.5), (910, "2245", 2.5)):
            if kk(t0) > 0:
                d.ellipse((s(x - 20), s(740), s(x + 20), s(780)), fill=YELLOW)
                pill(d, x, 850, 220, 90, yr, 56, bg=WHITE, k=kk(t0))
        cicada(d, 420, 540, 0.75 * g, gt, body=(70, 95, 60), buzz=3)
        cicada(d, 660, 540, 0.75 * g, gt + 1, body=(40, 40, 50), body2=(25, 25, 30), buzz=3)
        ctext(d, s(420), s(350), "13", s(60), YELLOW); ctext(d, s(660), s(350), "17", s(60), YELLOW)
        crow = (930, 420, 160)
    elif kind == "casca":
        trunk(d, 300, 640, 330, 1000)
        cicada(d, 470, 760, 0.8 * g, gt, shell=True)
        if lt > 3:
            cicada(d, 470, 470, 0.65 * min(1, kk(3)), gt, buzz=1)
            d.line([(s(470), s(670)), (s(470), s(600))], fill=YELLOW, width=int(s(8)))
            d.polygon([(s(445), s(610)), (s(495), s(610)), (s(470), s(575))], fill=YELLOW)
        if kk(1) > 0: pill(d, 800, 760, 300, 80, "pele velha", 42, bg=WHITE, k=kk(1))
    elif kind == "mito":
        cicada(d, 400, 620, 1.2 * g, gt, shell=True)
        for k in range(10):
            a = k * math.pi / 5 + 0.3
            r1, r2 = 190, 260 + 20 * math.sin(gt * 4 + k)
            d.line([(s(400 + math.cos(a) * r1), s(620 + math.sin(a) * r1)), (s(400 + math.cos(a) * r2), s(620 + math.sin(a) * r2))],
                   fill=(255, 160, 60, 180), width=int(s(10)))
        if lt > 3:
            k = min(1, kk(3))
            d.line([(s(150), s(380)), (s(150 + 500 * k), s(380 + 480 * k))], fill=RED, width=int(s(24)))
            d.line([(s(650), s(380)), (s(650 - 500 * k), s(380 + 480 * k))], fill=RED, width=int(s(24)))
        crow = (930, 860, 200)
    elif kind == "xixi":
        d.line([(s(60), s(420)), (s(700), s(470))], fill=BARK, width=int(s(40)))
        for i in range(3):
            d.ellipse((s(120 + i * 200), s(360), s(220 + i * 200), s(410)), fill=LEAF)
        cicada(d, 420, 380, 0.7 * g, gt, ang=math.pi / 2)
        if lt > 1.5:
            for k in range(14):
                t = ((gt * 1.2 + k / 14) % 1)
                x = 300 - 200 * t; y = 470 + 420 * t * t
                d.ellipse((s(x - 9), s(y - 9), s(x + 9), s(y + 9)), fill=BLUE + (220,))
        if kk(2) > 0: pill(d, 700, 760, 380, 80, "jato, não gota", 42, bg=WHITE, k=kk(2))
        crow = (930, 880, 180)
    elif kind == "asa":
        d.rounded_rectangle((s(120), s(380), s(960), s(940)), radius=s(40), fill=(200, 235, 250, 90), outline=WHITE, width=int(s(6)))
        for r in range(7):
            for c in range(11):
                x = 170 + c * 72 + (r % 2) * 36; y = 430 + r * 72
                d.ellipse((s(x - 16), s(y - 16), s(x + 16), s(y + 16)), fill=(120, 170, 200))
                d.ellipse((s(x - 8), s(y - 12), s(x + 4), s(y - 2)), fill=(230, 245, 255))
        bx = 540; by = 300 + min(1, lt / 4) * 300
        burst = lt > 4.5
        col = (120, 220, 120) if not burst else (120, 220, 120, 120)
        d.rounded_rectangle((s(bx - 90), s(by - 40), s(bx + 90), s(by + 40)), radius=s(40), fill=col)
        if burst:
            for k in range(8):
                a = k * math.pi / 4
                d.line([(s(bx + math.cos(a) * 60), s(by + math.sin(a) * 40)), (s(bx + math.cos(a) * 130), s(by + math.sin(a) * 90))],
                       fill=(120, 220, 120, 200), width=int(s(8)))
        crow = (930, 300, 150)
    elif kind == "suor":
        box(d, 40, 380, 1040, 760, (250, 190, 120), (240, 150, 90), n=10)
        sun(d, 820, 470, 75, gt)
        box(d, 40, 760, 1040, 1000, (225, 180, 110), (200, 150, 90), n=8)
        d.rounded_rectangle((s(220), s(560), s(270), s(900)), radius=s(20), fill=(80, 150, 90))
        d.rounded_rectangle((s(150), s(640), s(220), s(680)), radius=s(15), fill=(80, 150, 90))
        cicada(d, 420, 700, 0.9 * g, gt, buzz=2)
        for k in range(5):
            t = (gt * 0.7 + k / 5) % 1
            x = 340 + k * 40; y = 640 + 120 * t
            d.ellipse((s(x - 10), s(y - 14), s(x + 10), s(y + 14)), fill=BLUE + (int(230 * (1 - t)),))
        crow = (930, 870, 170)
    elif kind == "inofensiva":
        d.line([(s(60), s(520)), (s(760), s(560))], fill=BARK, width=int(s(50)))
        cicada(d, 420, 440, 0.8 * g, gt, ang=math.pi / 2)
        d.line([(s(330), s(470)), (s(300), s(520))], fill=(60, 40, 25), width=int(s(10)))
        if lt > 2.5:
            k = min(1, kk(2.5))
            d.ellipse((s(560 - 120 * k), s(780 - 120 * k), s(560 + 120 * k), s(780 + 120 * k)), fill=(90, 200, 120))
            if k > 0.6:
                d.line([(s(500), s(780)), (s(545), s(830)), (s(630), s(720))], fill=WHITE, width=int(s(22)))
        crow = (930, 860, 180)
    elif kind == "cafe":
        box(d, 40, 380, 1040, 620, SKY, (170, 210, 240), n=8)
        for cx in (300, 700):
            d.rectangle((s(cx - 12), s(420), s(cx + 12), s(620)), fill=BARK)
            for k in range(6):
                y = 410 + k * 35; w = 60 + k * 18
                d.ellipse((s(cx - w), s(y - 20), s(cx + w), s(y + 20)), fill=LEAF if k % 2 else LEAF2)
                for j in (-1, 1):
                    d.ellipse((s(cx + j * w * 0.6 - 10), s(y + 8), s(cx + j * w * 0.6 + 10), s(y + 28)), fill=(200, 40, 40))
        soil(d, 620, 1000)
        roots(d, 300, 620, 300); roots(d, 700, 620, 300)
        nymph(d, 500, 860, 0.6 * g, gt)
        crow = (930, 860, 160)
    elif kind == "gigante":
        sp = 1.0 + 0.0 * gt
        cicada(d, 540, 560, 1.9 * g, gt, body=(60, 80, 55), buzz=1)
        k = min(1, max(0, (lt - 2) / 1.5))
        if k > 0:
            x0, x1 = 360, 360 + 360 * k
            d.line([(s(x0), s(900)), (s(x1), s(900))], fill=YELLOW, width=int(s(10)))
            for i in range(int(20 * k) + 1):
                x = x0 + i * 18
                d.line([(s(x), s(880 if i % 5 else 865)), (s(x), s(900))], fill=YELLOW, width=int(s(4)))
        if lt > 3.5: pill(d, 540, 980, 300, 70, "≈ 20 cm", 44, bg=WHITE, k=kk(3.5))
        crow = (930, 860, 150)
    elif kind == "especies":
        cols = [(70, 95, 60), (40, 40, 50), (120, 90, 50), (60, 110, 120), (130, 70, 60), (90, 90, 40)]
        n = int(min(1, lt / 5) * 24)
        for i in range(n):
            x = 140 + (i % 6) * 160; y = 420 + (i // 6) * 140
            c = cols[(i * 7) % 6]
            cicada(d, x, y, 0.33, gt + i, body=c, body2=tuple(int(v * 0.7) for v in c), ang=0.15 * math.sin(i))
        if lt > 6:
            k = min(1, kk(6))
            d.ellipse((s(540 - 90 * k), s(560 - 90 * k), s(540 + 90 * k), s(560 + 90 * k)), outline=YELLOW, width=int(s(10)))
            pill(d, 540, 940, 380, 80, "nova: Goiás", 44, bg=WHITE, k=k)
        crow = (930, 300, 150)
    if kind not in ("hook", "outro"):
        numpill(d, sc, u, x=480, y=240)
    paste_crow(img, s(crow[0]), s(crow[1]) + bob, s(crow[2]), gt, angle=tilt * 0.5, flip=flip)
    return img.resize((W, LH), Image.LANCZOS)

ML.SCENES = L.SCENES = C.SCENES = E.SCENES = P.SCENES = SCENES
ML.N_FATOS = N
ML.illustration = L.illustration = C.illustration = E.illustration = P.illustration = illustration
L.frame_at = C.frame_at = ML.frame_at
frame_at = ML.frame_at

if __name__ == "__main__":
    os.makedirs("outc", exist_ok=True)
    if len(sys.argv) > 2 and sys.argv[1] == "durs":
        for sc, d_ in zip(SCENES, [float(x) for x in sys.argv[2].split(",")]): sc["dur"] = d_
        sys.argv = sys.argv[:1] + sys.argv[3:]
    st = C.starts()
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        ims = []
        for i in range(len(SCENES)):
            lt = min(SCENES[i]["dur"] * 0.6, 9.0)
            ims.append(frame_at(SCENES[i], L.build_text(SCENES[i]), lt, st[i] + lt).resize((360, 640)))
        cols = 6; rows = math.ceil(len(ims) / cols)
        sh = Image.new("RGB", (360 * cols, 640 * rows)); [sh.paste(im, ((k % cols) * 360, (k // cols) * 640)) for k, im in enumerate(ims)]
        sh.save("outc/sheet.jpg", quality=85)
    else:
        only = [int(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else range(len(SCENES))
        for i in only: C.render_scene(i, st[i])
