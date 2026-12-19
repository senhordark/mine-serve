"""Vídeo LONGO (19/12/2026): dinossauro novo da Mongólia (Vividavenatrix, PNAS 14/12/2026) e
15 curiosidades que mostram que as aves são dinossauros. Base: make_longo.py + desenhos de make_dino.py.
Uso: python3 make_avesdino.py durs d0,...,d16 [preview | i,j,...]"""
import math, sys, os
from PIL import Image, ImageDraw
import make_longo as ML
import make_dino as MD
import make_corvo as C
import make_lua as L
import make_elnino as E
import make_peixe as P
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp
from make_peixe import s, pill, box
from make_rubin import starfield
from make_dino import dino, dunes, bone, skeleton, SAND, SAND_D, BONE, BONE_D, RED, SKY_BLUE

N = 15
def F(i, kind, num, title, body):
    return dict(kind=kind, dur=20.0, label=f"FATO {i:02d} / {N}", title=title, body=body, num=num)

SCENES = [
    dict(kind="hook", dur=15.0, label="EM ALTA", title="Dinossauro novo na Mongólia!",
         body="Parente das aves, ele mexeu com a história de como elas surgiram.", num=""),
    F(1, "aves", "AVES = DINOS", "Aves são dinossauros", "Vieram dos dinossauros caçadores de duas patas, o grupo do tiranossauro."),
    F(2, "fossil", "1861", "Metade ave, metade réptil", "Archaeopteryx (Alemanha): penas, mas também dentes e cauda de ossos."),
    F(3, "penugem", "1996", "Dinossauro com penugem", "Sinosauropteryx (China): o 1º dinossauro não-ave com algo parecido com penas."),
    F(4, "raptor", "≈ UM PERU", "O raptor tinha penas", "Velociraptor: marcas de penas no osso do braço (estudo de 2007)."),
    F(5, "cor", "2010", "A cor de um dinossauro", "Bolinhas de cor nas penas fósseis: cauda com anéis laranja e brancos."),
    F(6, "quatroasas", "4 ASAS", "Dinossauro de 4 asas", "Microraptor: penas nos braços e nas pernas. Preto com brilho azulado."),
    F(7, "ar", "OSSOS COM AR", "Ossos com ar por dentro", "Muitos terópodes tinham bolsas de ar, como as aves de hoje."),
    F(8, "furcula", "OSSO DA SORTE", "O osso da sorte", "A fúrcula já existia em muitos dinossauros, até no tiranossauro."),
    F(9, "ninho", "CHOCANDO", "Chocando como galinha", "Citipati, Mongólia: o \"ladrão de ovos\" cuidava do próprio ninho."),
    F(10, "parentes", "PARENTES", "Primo do tiranossauro", "Proteínas do T. rex ficaram mais perto das da galinha que das do jacaré."),
    F(11, "asteroide", "66 MILHÕES", "O asteroide e as aves", "Cratera de Chicxulub (México), 150-200 km. Algumas aves sobreviveram."),
    F(12, "especies", "11 MIL+", "Mais dinos que mamíferos", "Mais de 11 mil espécies de aves: quase o dobro das de mamíferos."),
    F(13, "beijaflor", "< 2 GRAMAS", "O menor dinossauro vivo", "Beija-flor-abelha, de Cuba: menos de 6 cm, mais leve que uma moeda."),
    F(14, "avestruz", "≈ 2,75 M", "O maior dinossauro vivo", "Avestruz: pode passar de 150 kg e bota o maior ovo entre as aves."),
    F(15, "quadril", "QUADRIL", "A pegadinha do quadril", "Aves vieram do grupo \"quadril de lagarto\". Parente vivo mais próximo: crocodilo!"),
    dict(kind="outro", dur=6.0, label="E AÍ?", title="Qual te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!", num=""),
]

BIRD = (70, 90, 150); BIRD2 = (45, 60, 110); ORANGE = (240, 140, 60); EGG = (245, 238, 220)
GROUND = (90, 70, 110); STONE = (190, 175, 150); STONE2 = (150, 135, 115)

def ground(d, y=820):
    d.rounded_rectangle((s(40), s(y), s(1040), s(y + 30)), radius=s(15), fill=GROUND)

def bird(d, cx, cy, sc, gt, col=BIRD, col2=BIRD2, flap=True, beak=(255, 200, 80)):
    """Ave genérica de perfil (olhando à direita)."""
    def P_(x, y): return (s(cx + x * sc), s(cy + y * sc))
    d.ellipse((*P_(-70, -45), *P_(70, 45)), fill=col)
    d.polygon([P_(-60, -10), P_(-140, -30), P_(-140, 20), P_(-60, 15)], fill=col2)
    d.ellipse((*P_(40, -85), *P_(105, -25)), fill=col)
    d.polygon([P_(100, -62), P_(145, -50), P_(100, -42)], fill=beak)
    d.ellipse((*P_(70, -70), *P_(86, -54)), fill=WHITE); d.ellipse((*P_(75, -65), *P_(84, -56)), fill=(10, 10, 10))
    a = math.sin(gt * 8) * 35 if flap else 0
    d.polygon([P_(-30, -10), P_(40, -10), P_(-40, -80 - a)], fill=col2)
    for k in (-10, 15):
        d.line([P_(k, 40), P_(k, 85)], fill=(230, 170, 60), width=max(1, int(s(7 * sc))))
        d.line([P_(k, 85), P_(k + 22, 88)], fill=(230, 170, 60), width=max(1, int(s(6 * sc))))

def egg(d, cx, cy, r, col=EGG):
    d.ellipse((s(cx - r * 0.75), s(cy - r), s(cx + r * 0.75), s(cy + r * 0.8)), fill=col, outline=(200, 190, 170), width=int(s(3)))

def wishbone(d, cx, cy, sc, col=BONE):
    bone(d, cx, cy + 150 * sc, cx - 130 * sc, cy - 120 * sc, 22 * sc, col)
    bone(d, cx, cy + 150 * sc, cx + 130 * sc, cy - 120 * sc, 22 * sc, col)
    d.ellipse((s(cx - 34 * sc), s(cy + 120 * sc), s(cx + 34 * sc), s(cy + 185 * sc)), fill=col)

def asteroid(d, cx, cy, r, gt):
    for k in range(10):
        t = k / 10
        d.ellipse((s(cx - r * (1 - t) * 0.8 - 120 * t * 3), s(cy - r * (1 - t) * 0.8 - 120 * t * 3),
                   s(cx + r * (1 - t) * 0.8 - 120 * t * 3), s(cy + r * (1 - t) * 0.8 - 120 * t * 3)),
                  fill=(255, 150 + int(80 * t), 60, int(160 * (1 - t))))
    d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), fill=(120, 100, 90))
    for (dx, dy, rr) in ((-0.3, -0.2, 0.25), (0.35, 0.1, 0.18), (-0.05, 0.4, 0.15)):
        d.ellipse((s(cx + dx * r - rr * r), s(cy + dy * r - rr * r), s(cx + dx * r + rr * r), s(cy + dy * r + rr * r)), fill=(90, 75, 70))

def hummingbird(d, cx, cy, sc, gt):
    def P_(x, y): return (s(cx + x * sc), s(cy + y * sc))
    d.ellipse((*P_(-60, -25), *P_(50, 25)), fill=(60, 170, 120))
    d.polygon([P_(-50, 0), P_(-110, -15), P_(-110, 15)], fill=(40, 120, 90))
    d.ellipse((*P_(30, -50), *P_(80, 0)), fill=(220, 60, 90))
    d.line([P_(78, -25), P_(150, -20)], fill=(40, 40, 40), width=max(1, int(s(5 * sc))))
    d.ellipse((*P_(55, -38), *P_(67, -26)), fill=(10, 10, 10))
    a = math.sin(gt * 40) * 60
    d.polygon([P_(-20, -10), P_(20, -10), P_(-10, -90 - a * 0.5)], fill=(200, 230, 255, 170))
    d.polygon([P_(-20, 0), P_(20, 0), P_(-5, 70 + a * 0.3)], fill=(200, 230, 255, 120))

def ostrich(d, cx, base, sc, gt):
    def P_(x, y): return (s(cx + x * sc), s(base + y * sc))
    st = math.sin(gt * 3) * 10
    for k, ph in ((-20, 0), (25, 3.1)):
        o = math.sin(gt * 3 + ph) * 12
        d.line([P_(k, -330), P_(k + 10 + o, -160)], fill=(235, 180, 160), width=int(s(16 * sc)))
        d.line([P_(k + 10 + o, -160), P_(k + o, 0)], fill=(235, 180, 160), width=int(s(13 * sc)))
        d.line([P_(k + o, 0), P_(k + 40 + o, 0)], fill=(235, 180, 160), width=int(s(12 * sc)))
    d.ellipse((*P_(-130, -470), *P_(110, -300)), fill=(40, 35, 40))
    d.polygon([P_(-120, -420), P_(-190, -460), P_(-160, -360)], fill=(250, 250, 245))
    d.line([P_(70, -430), P_(100, -640)], fill=(235, 180, 160), width=int(s(22 * sc)))
    d.ellipse((*P_(70, -700), *P_(140, -630)), fill=(235, 180, 160))
    d.polygon([P_(132, -672), P_(178, -660), P_(132, -648)], fill=(220, 150, 120))
    d.ellipse((*P_(100, -685), *P_(116, -669)), fill=(10, 10, 10))

def croc(d, cx, cy, sc, gt):
    def P_(x, y): return (s(cx + x * sc), s(cy + y * sc))
    G = (80, 140, 80); G2 = (55, 105, 60)
    d.polygon([P_(-260, 0), P_(-120, -40), P_(120, -45), P_(260, -20), P_(260, 15), P_(120, 30), P_(-120, 30)], fill=G)
    jaw = 10 + 8 * math.sin(gt * 2)
    d.polygon([P_(120, 0), P_(300, -10), P_(300, 5)], fill=G2)
    d.polygon([P_(120, 10), P_(300, 10 + jaw), P_(290, 22 + jaw)], fill=G2)
    for k in range(6):
        d.polygon([P_(-150 + k * 50, -38), P_(-130 + k * 50, -60), P_(-110 + k * 50, -40)], fill=G2)
    d.ellipse((*P_(140, -45), *P_(165, -20)), fill=(250, 220, 80))
    for k in (-120, 60):
        d.line([P_(k, 25), P_(k + 20, 70)], fill=G2, width=int(s(16 * sc)))

def hip(d, cx, cy, sc, lagarto, col=BONE):
    """Esquema simples de quadril: ílio + púbis (para frente = lagarto; para trás = ave) + ísquio."""
    d.rounded_rectangle((s(cx - 120 * sc), s(cy - 60 * sc), s(cx + 120 * sc), s(cy)), radius=s(25 * sc), fill=col)
    pub_end = (cx + 110 * sc, cy + 170 * sc) if lagarto else (cx - 120 * sc, cy + 180 * sc)
    bone(d, cx + 20 * sc, cy, pub_end[0], pub_end[1], 18 * sc, (255, 200, 90))
    bone(d, cx - 20 * sc, cy, cx - 100 * sc, cy + 160 * sc, 18 * sc, col)

def numpill(d, sc, u, x=540, y=280):
    k = ease_back((u - 0.15) / 0.12)
    if k > 0 and sc.get("num"):
        txt = sc["num"]; w = max(360, 46 * len(txt) + 90)
        pill(d, x, y, w, 120, txt, 70, k=k)

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    sc = next(x for x in SCENES if x["kind"] == kind)
    g = max(0.01, ease_back(min(1, lt / 1.2)))
    def kk(t0): return ease_back((lt - t0) / 0.6)
    crow = (930, 870, 220); flip = True
    if kind == "hook":
        starfield(d, gt, 14, 400, seed=3)
        d.ellipse((s(780), s(80), s(940), s(240)), fill=(255, 214, 102, 220))
        dunes(d, 640, gt)
        dino(d, 260 + 160 * ease_out(min(1, lt / 6)), 470, 1.0, gt, arm=0.6)
        if kk(1.5) > 0: pill(d, 540, 940, 560, 100, "ESPÉCIE NOVA", 58, k=kk(1.5))
        if lt > 6: pill(d, 440, 200, 760, 110, "AVES = DINOSSAUROS", 54, bg=WHITE, k=kk(6))
        crow = (900, 420, 240)
    elif kind == "outro":
        starfield(d, gt, 14, 400, seed=7); dunes(d, 700, gt)
        dino(d, 120 + (gt * 60) % 900, 530, 0.8, gt)
        for k in range(3):
            bird(d, 200 + k * 230 + (gt * 40) % 120, 400 + 30 * math.sin(gt + k), 0.55, gt + k)
        crow = (880, 860, 260)
    elif kind == "aves":
        starfield(d, gt, 10, 900, seed=21); ground(d)
        dino(d, 280, 640, 0.85 * g, gt * 0.5)
        if kk(1.2) > 0:
            k = min(1, kk(1.2))
            d.line([(s(470), s(600)), (s(470 + 120 * k), s(600))], fill=YELLOW, width=int(s(12)))
            d.polygon([(s(470 + 120 * k), s(575)), (s(510 + 120 * k), s(600)), (s(470 + 120 * k), s(625))], fill=YELLOW)
        if kk(2.0) > 0: bird(d, 790, 700, 1.1 * min(1, kk(2.0)), gt)
        crow = (930, 400, 200)
    elif kind == "fossil":
        starfield(d, gt, 10, 900, seed=23)
        d.rounded_rectangle((s(140), s(380), s(940), s(900)), radius=s(30), fill=STONE)
        for i in range(8):
            d.line([(s(160 + i * 100), s(400)), (s(200 + i * 100), s(880))], fill=STONE2, width=int(s(4)))
        k = ease_out(min(1, lt / 2.5))
        skeleton(d, 560, 640, 0.75, k)
        if k > 0.6:
            for j in range(7):  # penas da asa
                a = -0.9 + j * 0.18
                d.line([(s(600), s(560)), (s(600 + math.cos(a) * 230), s(560 + math.sin(a) * 230))], fill=(120, 105, 90), width=int(s(10)))
        crow = (930, 880, 200)
    elif kind == "penugem":
        starfield(d, gt, 10, 900, seed=25); ground(d)
        dino(d, 520, 640, 1.0 * g, gt * 0.4, col=(200, 130, 80), dark=(150, 90, 55))
        for i in range(40):
            a = i / 40 * 2 * math.pi; r = 100 + 8 * math.sin(gt * 3 + i)
            x = 520 + math.cos(a) * r; y = 640 + math.sin(a) * r * 0.7
            d.line([(s(x), s(y)), (s(x + math.cos(a) * 22), s(y + math.sin(a) * 22))], fill=(240, 180, 120, int(220 * min(1, g))), width=int(s(5)))
    elif kind == "raptor":
        starfield(d, gt, 10, 900, seed=27); ground(d, 800)
        dino(d, 330, 630, 0.75 * g, gt * 0.5, col=(150, 120, 90), dark=(110, 85, 60))
        if kk(1.5) > 0:
            q = min(1, kk(1.5)); cx, cy = 760, 690
            d.ellipse((s(cx - 110 * q), s(cy - 80 * q), s(cx + 110 * q), s(cy + 80 * q)), fill=(120, 90, 70))
            for j in range(7):
                a = math.pi + j * 0.25
                d.ellipse((s(cx - 160 * q + math.cos(a) * 30), s(cy - 140 * q + math.sin(a) * 60 * q), s(cx - 60 * q), s(cy + 20 * q)), fill=(100, 70, 50))
            d.ellipse((s(cx + 70 * q), s(cy - 170 * q), s(cx + 130 * q), s(cy - 100 * q)), fill=(180, 200, 230))
            d.polygon([(s(cx + 120 * q), s(cy - 140 * q)), (s(cx + 150 * q), s(cy - 130 * q)), (s(cx + 120 * q), s(cy - 120 * q))], fill=(240, 190, 80))
            d.ellipse((s(cx + 100 * q), s(cy - 130 * q), s(cx + 125 * q), s(cy - 85 * q)), fill=(220, 50, 50))
            for k in (-30, 30):
                d.line([(s(cx + k), s(cy + 60 * q)), (s(cx + k), s(800))], fill=(200, 150, 80), width=int(s(8)))
        if kk(3) > 0: pill(d, 540, 940, 520, 90, "do mesmo tamanho", 44, bg=SKY_BLUE, k=kk(3))
    elif kind == "cor":
        starfield(d, gt, 10, 900, seed=29); ground(d)
        dino(d, 600, 620, 0.95 * g, gt * 0.4, col=(225, 140, 70), dark=(170, 100, 50))
        for i in range(6):  # anéis na cauda
            t = 0.15 + i * 0.13
            x = 600 - 95 - 260 * t; y = 620 - 30 - 50 * t
            d.ellipse((s(x - 16), s(y - 22), s(x + 16), s(y + 22)), fill=(250, 245, 235))
        if kk(1.5) > 0:
            q = min(1, kk(1.5))
            d.ellipse((s(180 - 110 * q), s(450 - 110 * q), s(180 + 110 * q), s(450 + 110 * q)), fill=(30, 30, 50), outline=WHITE, width=int(s(8)))
            for j in range(9):
                a = j * 2.4; r = 60 * q * ((j % 3) + 1) / 3
                d.ellipse((s(180 + math.cos(a) * r - 10), s(450 + math.sin(a) * r - 6), s(180 + math.cos(a) * r + 10), s(450 + math.sin(a) * r + 6)), fill=ORANGE)
            d.line([(s(260), s(530)), (s(330), s(600))], fill=WHITE, width=int(s(14)))
    elif kind == "quatroasas":
        starfield(d, gt, 18, 900, seed=31)
        cx, cy = 520, 600 + 30 * math.sin(gt * 1.5); q = g
        BLK = (25, 25, 35); IRI = (80, 120, 220, 160)
        for (ax, ay, ln) in ((40, -10, 260), (-60, 20, 220)):
            for j in range(7):
                a = -1.9 + j * 0.13 if ln == 260 else 1.9 - j * 0.13
                d.line([(s(cx + ax), s(cy + ay)), (s(cx + ax + math.cos(a) * ln * q), s(cy + ay + math.sin(a) * ln * q))], fill=BLK, width=int(s(16)))
                d.line([(s(cx + ax), s(cy + ay)), (s(cx + ax + math.cos(a) * ln * q * 0.9), s(cy + ay + math.sin(a) * ln * q * 0.9))], fill=IRI, width=int(s(4)))
        for (ax, ay, ln) in ((40, 10, 240), (-60, 30, 200)):
            for j in range(7):
                a = 1.6 + j * 0.13
                d.line([(s(cx + ax), s(cy + ay)), (s(cx + ax - math.cos(a) * ln * q), s(cy + ay + math.sin(a) * ln * q))], fill=BLK, width=int(s(14)))
        d.ellipse((s(cx - 120 * q), s(cy - 40 * q), s(cx + 120 * q), s(cy + 40 * q)), fill=BLK)
        d.polygon([(s(cx - 100), s(cy)), (s(cx - 360 * q), s(cy - 20)), (s(cx - 360 * q), s(cy + 20))], fill=BLK)
        d.ellipse((s(cx + 100 * q), s(cy - 60 * q), s(cx + 170 * q), s(cy)), fill=BLK)
        d.ellipse((s(cx + 140 * q), s(cy - 45 * q), s(cx + 155 * q), s(cy - 30 * q)), fill=YELLOW)
    elif kind == "ar":
        starfield(d, gt, 10, 900, seed=33)
        d.rounded_rectangle((s(180), s(520), s(900), s(700)), radius=s(80), fill=BONE, outline=BONE_D, width=int(s(6)))
        d.rounded_rectangle((s(240), s(560), s(840), s(660)), radius=s(50), fill=(60, 50, 80))
        for i in range(8):
            t = (gt * 0.4 + i / 8) % 1
            x = 260 + 560 * t; y = 610 + 25 * math.sin(gt * 3 + i)
            d.ellipse((s(x - 18), s(y - 18), s(x + 18), s(y + 18)), outline=SKY_BLUE, width=int(s(5)))
        if kk(2) > 0: pill(d, 540, 860, 420, 90, "ar por dentro", 46, bg=SKY_BLUE, k=kk(2))
    elif kind == "furcula":
        starfield(d, gt, 10, 900, seed=35)
        wishbone(d, 520, 600, 1.4 * g)
        if kk(1.5) > 0:
            for j in range(5):
                a = gt * 1.5 + j * 1.25
                C.star(d, s(520 + math.cos(a) * 280), s(560 + math.sin(a) * 200), s(22), YELLOW)
    elif kind == "ninho":
        starfield(d, gt, 10, 900, seed=37); ground(d, 860)
        d.ellipse((s(220), s(720), s(840), s(880)), fill=(150, 110, 70))
        for j in range(7):
            egg(d, 300 + j * 75, 760 + (j % 2) * 15, 38)
        if lt > 1.0:
            q = min(1, kk(1.0))
            d.ellipse((s(530 - 230 * q), s(560), s(530 + 230 * q), s(780)), fill=(110, 110, 150))
            for j in range(9):  # braços abertos com penas
                d.line([(s(330 + j * 45), s(620)), (s(300 + j * 50), s(760))], fill=(80, 80, 120), width=int(s(14)))
            d.line([(s(700), s(600)), (s(780), s(470))], fill=(110, 110, 150), width=int(s(40)))
            d.ellipse((s(745), s(410), s(830), s(490)), fill=(110, 110, 150))
            d.polygon([(s(815), s(440)), (s(860), s(455)), (s(815), s(470))], fill=(240, 190, 80))
            d.ellipse((s(780), s(430), s(798), s(448)), fill=WHITE)
    elif kind == "parentes":
        starfield(d, gt, 10, 900, seed=39); ground(d)
        dino(d, 330, 560, 1.15 * g, gt * 0.3, col=(110, 130, 90), dark=(80, 95, 65), arm=0.5)
        if kk(1.5) > 0:
            q = min(1, kk(1.5))
            bird(d, 800, 740, 0.9 * q, gt, col=(245, 240, 230), col2=(220, 210, 200))
            d.polygon([(s(850), s(680)), (s(870), s(640)), (s(890), s(680))], fill=(230, 50, 50))
        if kk(2.5) > 0:
            d.arc((s(330), s(330), s(800), s(700)), 200, 340, fill=YELLOW, width=int(s(8)))
        crow = (930, 330, 180)
    elif kind == "asteroide":
        starfield(d, gt, 26, 700, seed=41)
        k = ease_out(min(1, lt / 3.0))
        d.rectangle((s(40), s(820), s(1040), s(1000)), fill=(120, 90, 70))
        if k < 1:
            asteroid(d, 300 + 260 * k, 300 + 480 * k, 80, gt)
        else:
            d.ellipse((s(330), s(790), s(790), s(860)), fill=(70, 50, 40))
            fl = max(0, 1 - (lt - 3) / 1.5)
            if fl > 0: d.ellipse((s(560 - 400 * (1 - fl)), s(820 - 300 * (1 - fl)), s(560 + 400 * (1 - fl)), s(820 + 100)), fill=(255, 200, 100, int(200 * fl)))
            if lt > 4.5:
                q = min(1, kk(4.5))
                bird(d, 280, 520, 0.6 * q, gt); bird(d, 760, 450, 0.5 * q, gt + 1)
    elif kind == "especies":
        starfield(d, gt, 10, 900, seed=43)
        k = ease_out(min(1, lt / 2.5))
        d.rounded_rectangle((s(200), s(860 - 460 * k), s(440), s(860)), radius=s(20), fill=YELLOW)
        d.rounded_rectangle((s(640), s(860 - 280 * k), s(880), s(860)), radius=s(20), fill=SKY_BLUE)
        bird(d, 320, 380 - 460 * k + 460, 0.55, gt, flap=False) if k > 0.95 else None
        if k > 0.95:
            ctext(d, s(320), s(870), "AVES", s(50), WHITE); ctext(d, s(760), s(870), "MAMÍFEROS", s(50), WHITE)
            ctext(d, s(320), s(560), "11 mil+", s(54), (40, 30, 70)); ctext(d, s(760), s(720), "~6,8 mil", s(50), (40, 30, 70))
        crow = (930, 420, 180)
    elif kind == "beijaflor":
        starfield(d, gt, 10, 900, seed=45)
        for j in range(6):  # flor
            a = j / 6 * 2 * math.pi
            d.ellipse((s(300 + math.cos(a) * 60 - 50), s(700 + math.sin(a) * 60 - 50), s(300 + math.cos(a) * 60 + 50), s(700 + math.sin(a) * 60 + 50)), fill=(240, 110, 160))
        d.ellipse((s(265), s(665), s(335), s(735)), fill=YELLOW)
        d.line([(s(300), s(760)), (s(300), s(980))], fill=(80, 160, 80), width=int(s(12)))
        hummingbird(d, 560, 560 + 15 * math.sin(gt * 3), 1.3 * g, gt)
        if kk(2) > 0:
            q = min(1, kk(2))
            d.ellipse((s(760 - 80 * q), s(780 - 80 * q), s(760 + 80 * q), s(780 + 80 * q)), fill=(210, 180, 90), outline=(170, 140, 60), width=int(s(8)))
            ctext(d, s(760), s(740), "R$", s(50 * q), (150, 120, 50))
    elif kind == "avestruz":
        starfield(d, gt, 10, 900, seed=47); ground(d, 900)
        ostrich(d, 430, 900, 0.8 * g, gt)
        d.line([(s(780), s(900)), (s(780), s(330))], fill=YELLOW, width=int(s(6)))
        for y in range(330, 901, 57):
            d.line([(s(765), s(y)), (s(795), s(y))], fill=YELLOW, width=int(s(4)))
        if kk(2) > 0:
            q = min(1, kk(2)); egg(d, 640, 840, 60 * q); egg(d, 700, 870, 20 * q)
        crow = (940, 600, 180)
    elif kind == "quadril":
        starfield(d, gt, 10, 900, seed=49)
        hip(d, 300, 420, 0.9 * g, True); hip(d, 780, 420, 0.9 * g, False)
        if kk(1) > 0:
            pill(d, 300, 680, 380, 80, "quadril de lagarto", 36, bg=SKY_BLUE, k=kk(1))
            pill(d, 780, 680, 340, 80, "quadril de ave", 36, bg=WHITE, k=kk(1))
        if lt > 4:
            croc(d, 520, 880, 0.9 * min(1, kk(4)), gt)
        crow = (940, 260, 160)
    if kind not in ("hook", "outro"):
        numpill(d, sc, u, x=480, y=240)
    paste_crow(img, s(crow[0]), s(crow[1]) + bob, s(crow[2]), gt, angle=tilt * 0.5, flip=flip)
    return img.resize((W, LH), Image.LANCZOS)

ML.SCENES = L.SCENES = C.SCENES = E.SCENES = P.SCENES = MD.SCENES = SCENES
ML.N_FATOS = N
ML.illustration = L.illustration = C.illustration = E.illustration = P.illustration = MD.illustration = illustration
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
