"""Vídeo LONGO (~6 min): Retrospectiva da ciência 2026 — 15 curiosidades (16/12/2026).
Baseado em make_solsticio.py; reaproveita ilustrações dos curtos (tianwen, rubin, roman, peixe,
albatroz, vespa, morcego, escorpiao, floresta) e desenha as novas (Lua, recorde, Sol, robôs, peixe-mão, grilo).
Uso: python3 make_retro.py durs d0,...,d16 [preview | i,j,...]"""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
import make_peixe as P
import make_geminidas as G
import make_tianwen as TW, make_rubin as RB, make_roman as RM, make_albatroz as AB, make_vespa as VS
import make_morcego as MC, make_escorpiao as ES, make_floresta as FL
P_ILL = P.illustration
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, LH, LY, S2, star)
from make import ease_out, ease_back
from make_elnino import ctext, lerp, sun, BLUE, SAND
from make_geminidas import s, pill, night, RED, NIGHT, DARKT

N_FATOS = 15
def F(i, kind, num, title, body):
    return dict(kind=kind, dur=20.0, label=f"FATO {i:02d} / {N_FATOS}", title=title, body=body, num=num)

SCENES = [
    dict(kind="hook", dur=15.0, label="EM ALTA", title="Retrospectiva da ciência 2026",
         body="A revista Nature escolheu as imagens que marcaram o ano!", num=""),
    F(1, "volta", "ABRIL 2026", "Gente de volta à Lua", "Artemis II: 4 astronautas, quase 10 dias e mais de 7 mil fotos."),
    F(2, "recorde", "406 MIL km", "Recorde de distância", "O mais longe que humanos já foram. O recorde anterior era de 1970."),
    F(3, "tw:coleta", "", "Pedaço da quase-lua", "Sonda chinesa Tianwen-2 tocou o asteroide de uns 20 a 30 metros."),
    F(4, "rb:camera", "", "A maior câmera do mundo", "Observatório Vera Rubin, no Chile: 10 anos filmando o céu do sul."),
    F(5, "rm:centro", "", "Novo telescópio espacial", "Roman, da NASA: lançado em agosto, primeiras fotos em dezembro."),
    F(6, "sol", "19 km", "Ondas no Sol!", "Telescópio Inouye, no Havaí: a 1ª vez que essas ondas foram vistas no Sol."),
    F(7, "robos", "2.056 ROBÔS", "Olimpíada de robôs", "Jogos Mundiais de Robôs Humanoides, em Pequim: 666 equipes."),
    F(8, "px:hook", "", "Um peixe de 130 anos", "Blue sucker, rio Missouri (EUA). Achavam que vivia uns 40 anos."),
    F(9, "ab:anel", "", "Ave de 75 anos voltou", "Wisdom, a ave selvagem mais velha conhecida, voltou ao Atol Midway."),
    F(10, "vs:cerebro", "", "Vespas que veem rostos", "Neurônios que reagem a rostos de frente, num cérebro minúsculo."),
    F(11, "mc:museu", "", "Morcego novo no Brasil", "Um morcego-cara-de-cachorro da Mata Atlântica, antes confundido."),
    F(12, "es:altura", "", "Escorpião dos vulcões", "Achado no Chile, a quase 4.000 m. Mede só 3 a 4 cm."),
    F(13, "fl:tamanho", "", "Floresta no fundo do mar", "Abrolhos (BA/ES): 14.500 km² de algas marrons."),
    F(14, "peixemao", "~100 ADULTOS", "O peixe que anda", "Peixe-mão-vermelho, da Tasmânia: filhotes nasceram em laboratório."),
    F(15, "grilo", "ESPÉCIE NOVA?", "Grilo com armadura", "Angola: ele pode esguichar o próprio sangue para se defender!"),
    dict(kind="outro", dur=6.0, label="E AÍ?", title="Qual foi a sua favorita?",
         body="Comenta aqui e segue pra mais curiosidades!", num=""),
]
L.SCENES = C.SCENES = E.SCENES = P.SCENES = G.SCENES = SCENES
BORROW = {"tw": TW, "rb": RB, "rm": RM, "px": None, "ab": AB, "vs": VS, "mc": MC, "es": ES, "fl": FL}

SPACE1, SPACE2 = (20, 18, 50), (45, 30, 90)
EARTHC = (60, 130, 220); LAND = (80, 175, 95)

def space(d, gt, x0=40, y0=200, x1=1040, y1=1000):
    n = 12
    for i in range(n):
        ya = y0 + (y1 - y0) * i / n; yb = y0 + (y1 - y0) * (i + 1) / n
        d.rectangle((s(x0), s(ya), s(x1), s(yb + 1)), fill=lerp(SPACE1, SPACE2, i / (n - 1)))
    for i in range(30):
        x = x0 + 20 + (i * 397) % (x1 - x0 - 40); y = y0 + 20 + (i * 211) % (y1 - y0 - 40)
        k = 0.5 + 0.5 * math.sin(gt * 2.5 + i * 1.7); r = 2 + (i % 3) * 2
        d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=(255, 255, 255, int(80 + 140 * k)))

def frame_mask(img, box=(40, 200, 1040, 1000)):
    m = Image.new("L", img.size, 0); ImageDraw.Draw(m).rounded_rectangle(tuple(s(v) for v in box), radius=s(40), fill=255)
    out = Image.new("RGBA", img.size, (0, 0, 0, 0)); out.paste(img, (0, 0), m); return out

def earth(d, cx, cy, r):
    d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), fill=EARTHC)
    d.ellipse((s(cx - r * 0.5), s(cy - r * 0.6), s(cx + r * 0.1), s(cy - r * 0.05)), fill=LAND)
    d.ellipse((s(cx + r * 0.05), s(cy + r * 0.1), s(cx + r * 0.55), s(cy + r * 0.6)), fill=LAND)

def capsule(d, cx, cy, sc=1.0, ang=0.0):
    ca, sa = math.cos(ang), math.sin(ang)
    def P_(x, y): return (s(cx + (x * ca - y * sa) * sc), s(cy + (x * sa + y * ca) * sc))
    d.polygon([P_(-30, -40), P_(30, -40), P_(55, 40), P_(-55, 40)], fill=(235, 235, 245))
    d.polygon([P_(-55, 40), P_(55, 40), P_(50, 95), P_(-50, 95)], fill=(170, 175, 190))
    d.polygon([P_(-50, 95), P_(-140, 85), P_(-140, 105), P_(-50, 105)], fill=(70, 90, 170))
    d.polygon([P_(50, 95), P_(140, 85), P_(140, 105), P_(50, 105)], fill=(70, 90, 170))
    x, y = P_(0, 0); r = s(12 * sc)
    d.ellipse((x - r, y - r, x + r, y + r), fill=(60, 120, 200))

def robot(d, x, y, sc, gt, ph=0.0, col=(210, 215, 230)):
    w = math.sin(gt * 9 + ph)
    dk = (120, 125, 150)
    # pernas
    for side in (-1, 1):
        a = w * 0.6 * side
        hx, hy = x + side * 14 * sc, y - 120 * sc
        kx, ky = hx + math.sin(a) * 60 * sc, hy + math.cos(a) * 60 * sc
        fx, fy = kx + math.sin(a - 0.4 * side * (w > 0)) * 60 * sc, ky + 60 * sc
        d.line([(s(hx), s(hy)), (s(kx), s(ky)), (s(fx), s(fy))], fill=dk, width=int(s(20 * sc)), joint="curve")
    d.rounded_rectangle((s(x - 40 * sc), s(y - 230 * sc), s(x + 40 * sc), s(y - 110 * sc)), radius=s(16 * sc), fill=col)
    d.rounded_rectangle((s(x - 18 * sc), s(y - 200 * sc), s(x + 18 * sc), s(y - 170 * sc)), radius=s(6 * sc), fill=(90, 200, 255))
    for side in (-1, 1):
        a = -w * 0.8 * side
        sx, sy = x + side * 44 * sc, y - 215 * sc
        d.line([(s(sx), s(sy)), (s(sx + math.sin(a) * 70 * sc), s(sy + math.cos(a) * 70 * sc))], fill=dk, width=int(s(16 * sc)))
    d.rounded_rectangle((s(x - 32 * sc), s(y - 300 * sc), s(x + 32 * sc), s(y - 238 * sc)), radius=s(18 * sc), fill=col)
    d.rounded_rectangle((s(x - 24 * sc), s(y - 285 * sc), s(x + 24 * sc), s(y - 262 * sc)), radius=s(10 * sc), fill=(30, 30, 50))
    for ex in (-10, 10):
        d.ellipse((s(x + ex * sc - 5 * sc), s(y - 279 * sc), s(x + ex * sc + 5 * sc), s(y - 269 * sc)), fill=(90, 230, 255))

def handfish(d, cx, cy, sc, gt, flip=False):
    f = -1 if flip else 1
    R1, R2 = (225, 60, 55), (180, 35, 40)
    step = math.sin(gt * 3)
    # corpo
    d.ellipse((s(cx - 110 * sc), s(cy - 70 * sc), s(cx + 90 * sc), s(cy + 60 * sc)), fill=R1)
    d.polygon([(s(cx - f * 90 * sc), s(cy - 20 * sc)), (s(cx - f * 190 * sc), s(cy - 60 * sc)), (s(cx - f * 190 * sc), s(cy + 40 * sc)), (s(cx - f * 90 * sc), s(cy + 20 * sc))], fill=R2)
    # crista (barbatana dorsal)
    d.polygon([(s(cx - 60 * sc), s(cy - 60 * sc)), (s(cx - 10 * sc), s(cy - 120 * sc)), (s(cx + 40 * sc), s(cy - 66 * sc))], fill=R2)
    for k in range(10):
        px = cx - 80 * sc + k * 18 * sc; py = cy - 30 * sc + (k % 3) * 18 * sc
        d.ellipse((s(px - 5 * sc), s(py - 5 * sc), s(px + 5 * sc), s(py + 5 * sc)), fill=(250, 140, 120))
    # olho e boca
    ex = cx + f * 50 * sc
    d.ellipse((s(ex - 14 * sc), s(cy - 34 * sc), s(ex + 14 * sc), s(cy - 6 * sc)), fill=WHITE)
    d.ellipse((s(ex - 6 * sc), s(cy - 26 * sc), s(ex + 6 * sc), s(cy - 14 * sc)), fill=(30, 20, 30))
    d.arc((s(cx + f * 60 * sc - 20 * sc), s(cy + 0 * sc), s(cx + f * 60 * sc + 20 * sc), s(cy + 28 * sc)), 200 if flip else -20, 340 if flip else 160, fill=(120, 20, 30), width=int(s(4 * sc)))
    # "mãos" (nadadeiras peitorais) que andam
    for j, ph in enumerate((0, math.pi)):
        a = math.sin(gt * 3 + ph)
        hx = cx + (-20 + j * 50) * sc; hy = cy + 50 * sc
        fx = hx + a * 30 * sc; fy = cy + 110 * sc
        d.line([(s(hx), s(hy)), (s(fx), s(fy))], fill=R2, width=int(s(18 * sc)))
        for t in (-1, 0, 1):
            d.line([(s(fx), s(fy)), (s(fx + t * 14 * sc), s(fy + 18 * sc))], fill=R2, width=int(s(8 * sc)))

def cricket(d, cx, cy, sc, gt, squirt=0.0):
    B1, B2 = (120, 140, 60), (80, 95, 40)
    # pernas
    for j, (lx, ang) in enumerate(((-90, 0.5), (-20, 0.2), (60, -0.3))):
        w = math.sin(gt * 4 + j) * 0.1
        x0, y0 = cx + lx * sc, cy + 30 * sc
        x1, y1 = x0 + math.sin(ang + w) * 80 * sc, y0 + 70 * sc
        d.line([(s(x0), s(y0)), (s(x1), s(y1)), (s(x1 - 30 * sc), s(y1 + 40 * sc))], fill=B2, width=int(s(14 * sc)), joint="curve")
    # perna traseira grande
    d.line([(s(cx - 120 * sc), s(cy + 10 * sc)), (s(cx - 210 * sc), s(cy - 70 * sc)), (s(cx - 250 * sc), s(cy + 100 * sc))], fill=B2, width=int(s(22 * sc)), joint="curve")
    # abdômen e tórax
    d.ellipse((s(cx - 190 * sc), s(cy - 70 * sc), s(cx + 10 * sc), s(cy + 70 * sc)), fill=B1)
    for k in range(4):
        x = cx - 160 * sc + k * 40 * sc
        d.arc((s(x - 20 * sc), s(cy - 70 * sc), s(x + 20 * sc), s(cy + 70 * sc)), 250, 290, fill=B2, width=int(s(6 * sc)))
    d.rounded_rectangle((s(cx - 20 * sc), s(cy - 80 * sc), s(cx + 110 * sc), s(cy + 50 * sc)), radius=s(40 * sc), fill=(150, 165, 75))
    # espinhos da armadura
    for k in range(6):
        x = cx - 5 * sc + k * 20 * sc
        d.polygon([(s(x - 9 * sc), s(cy - 74 * sc)), (s(x), s(cy - 120 * sc)), (s(x + 9 * sc), s(cy - 74 * sc))], fill=(200, 120, 60))
    # cabeça, olho, antenas
    d.ellipse((s(cx + 90 * sc), s(cy - 55 * sc), s(cx + 180 * sc), s(cy + 35 * sc)), fill=B1)
    d.ellipse((s(cx + 135 * sc), s(cy - 35 * sc), s(cx + 160 * sc), s(cy - 10 * sc)), fill=(30, 25, 30))
    for k, a in enumerate((-0.9, -0.6)):
        w = math.sin(gt * 2 + k) * 0.1
        d.line([(s(cx + 160 * sc), s(cy - 40 * sc)), (s(cx + 160 * sc + math.cos(a + w) * 260 * sc), s(cy - 40 * sc + math.sin(a + w) * 260 * sc))], fill=B2, width=int(s(5 * sc)))
    # esguicho de "sangue" (hemolinfa amarelada)
    if squirt > 0:
        for k in range(10):
            ph = (gt * 1.6 + k / 10) % 1
            x = cx + 40 * sc + ph * 260 * sc * squirt; y = cy - 90 * sc - math.sin(ph * math.pi) * 160 * sc
            r = (10 - ph * 5) * sc
            d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=(240, 200, 60, int(240 * (1 - ph))))

def polaroid(img, d, cx, cy, w, h, ang, drawfn, gt, k=1.0):
    sub = Image.new("RGBA", (int(s(w)), int(s(h))), (0, 0, 0, 0)); sd = ImageDraw.Draw(sub, "RGBA")
    sd.rounded_rectangle((0, 0, s(w), s(h)), radius=s(12), fill=(250, 248, 240))
    drawfn(sub, sd, w, h, gt)
    if k < 0.999: sub = sub.resize((max(1, int(sub.width * k)), max(1, int(sub.height * k))), Image.BILINEAR)
    sub = sub.rotate(ang, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(sub, (int(s(cx) - sub.width / 2), int(s(cy) - sub.height / 2)))

def mini(kind):
    def fn(sub, sd, w, h, gt):
        x0, y0, x1, y1 = 16, 16, w - 16, h - 60
        if kind == "lua":
            sd.rectangle((s(x0), s(y0), s(x1), s(y1)), fill=SPACE1)
            L.paste_moon(sub, s((x0 + x1) / 2), s((y0 + y1) / 2), s(70), glow=False)
            lab = "LUA"
        elif kind == "sol":
            sd.rectangle((s(x0), s(y0), s(x1), s(y1)), fill=(250, 140, 40))
            for k in range(4):
                y = y0 + 30 + k * 45
                pts = [(s(x0 + t * 6), s(y + 12 * math.sin(t * 0.5 + gt * 2 + k))) for t in range(int((x1 - x0) / 6) + 1)]
                sd.line(pts, fill=(255, 220, 120), width=int(s(6)))
            lab = "SOL"
        elif kind == "robo":
            sd.rectangle((s(x0), s(y0), s(x1), s(y1)), fill=(120, 190, 240))
            robot(sd, (x0 + x1) / 2, y1 - 10, 0.55, gt)
            lab = "ROBÔS"
        else:
            sd.rectangle((s(x0), s(y0), s(x1), s(y1)), fill=(30, 90, 140))
            handfish(sd, (x0 + x1) / 2, (y0 + y1) / 2, 0.55, gt)
            lab = "PEIXE RARO"
        ctext(sd, s(w / 2), s(h - 52), lab, s(30), DARKT)
    return fn

def illustration(kind, lt, dur, gt):
    if ":" in kind:
        mod = BORROW[kind.split(":")[0]]
        if mod is None: return P_ILL(kind.split(":")[1], lt, dur, gt)
        return mod.illustration(kind.split(":")[1], lt, dur, gt)
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    sc = next(x for x in SCENES if x["kind"] == kind)
    g = max(0.01, ease_back(min(1, lt / 1.2)))
    crow = (900, 860, 240)
    if kind in ("hook", "outro"):
        items = [("lua", 280, 380, -8), ("sol", 760, 360, 7), ("robo", 300, 760, 6), ("peixe", 780, 760, -6)]
        for i, (kd, x, y, a) in enumerate(items):
            k = ease_back((lt - 0.3 - i * 0.35) / 0.5) if kind == "hook" else 1
            if k <= 0: continue
            polaroid(img, d, x, y, 330, 330, a + math.sin(gt + i) * 2, mini(kd), gt, k=max(0.05, k))
        if kind == "hook":
            k = ease_back((lt - 2.0) / 0.6)
            if k > 0: pill(d, 540, 570, 420, 120, "2026", 84, k=k)
        crow = (940, 560, 190) if kind == "hook" else (540, 580, 420)
    elif kind == "volta":
        space(d, gt)
        earth(d, 220, 800, 110)
        L.paste_moon(img, s(780), s(420), s(150 * g), glow=True)
        # trajetória em oito
        pts = []
        for k in range(121):
            t = k / 120 * 2 * math.pi
            x = 500 + 330 * math.sin(t); y = 610 - 250 * math.sin(t) * math.cos(t) - 0 * t
            pts.append((x, y))
        p = ease_out(min(1, u / 0.7)); n = max(2, int(len(pts) * p))
        for k in range(0, n - 1, 2):
            d.line([(s(pts[k][0]), s(pts[k][1])), (s(pts[k + 1][0]), s(pts[k + 1][1]))], fill=(255, 255, 255, 200), width=int(s(5)))
        cx, cy = pts[n - 1]
        capsule(d, cx, cy, 0.4, ang=gt * 0.3)
        k = ease_back((u - 0.2) / 0.12)
        if k > 0: pill(d, 300, 290, 420, 110, "ABRIL 2026", 62, k=k)
        k2 = ease_back((u - 0.55) / 0.12)
        if k2 > 0: pill(d, 760, 900, 420, 100, "+ 7 MIL FOTOS", 54, bg=WHITE, k=k2)
        crow = (930, 960, 200)
    elif kind == "recorde":
        space(d, gt)
        earth(d, 170, 600, 100)
        L.paste_moon(img, s(800), s(600), s(80), glow=False)
        p = ease_out(min(1, u / 0.6))
        x = 280 + 700 * p
        d.line([(s(280), s(600)), (s(x), s(600))], fill=(255, 255, 255, 120), width=int(s(4)))
        capsule(d, x, 600 - 140, 0.45, ang=0.3 * math.sin(gt))
        for k, (xx, lab, col) in enumerate(((930, "1970", (180, 190, 220)), (975, "2026", YELLOW))):
            if p > 0.8:
                d.line([(s(xx), s(700)), (s(xx), s(760))], fill=col, width=int(s(6)))
                ctext(d, s(xx - 10), s(770 + k * 50), lab, s(36), col)
        k = ease_back((u - 0.4) / 0.12)
        if k > 0: pill(d, 480, 300, 480, 120, "406 MIL km", 72, k=k)
        crow = (300, 900, 220)
    elif kind == "sol":
        n = 14
        for i in range(n):
            ya = 200 + 800 * i / n; yb = 200 + 800 * (i + 1) / n
            d.rectangle((s(40), s(ya), s(1040), s(yb + 1)), fill=lerp((255, 190, 60), (200, 70, 20), i / (n - 1)))
        # ondas que se enrolam (instabilidade)
        for row in range(5):
            y = 330 + row * 130
            for c in range(6):
                x = 40 + c * 190 + ((gt * 40 + row * 60) % 190)
                h = 40 + 15 * math.sin(gt * 2 + c + row)
                d.arc((s(x - 60), s(y - h), s(x + 60), s(y + h)), 180, 360, fill=(255, 235, 150, 220), width=int(s(10)))
                d.arc((s(x + 20), s(y - h - 30), s(x + 70), s(y - h + 20)), 90, 360, fill=(255, 235, 150, 220), width=int(s(8)))
        img = frame_mask(img); d = ImageDraw.Draw(img, "RGBA")
        k = ease_back((u - 0.3) / 0.12)
        if k > 0: pill(d, 540, 880, 520, 110, "1ª VEZ NO SOL", 60, bg=WHITE, k=k)
        crow = (920, 300, 220)
    elif kind == "robos":
        sky_ = [(120, 190, 240), (180, 220, 250)]
        for i in range(10):
            ya = 200 + 500 * i / 10; d.rectangle((s(40), s(ya), s(1040), s(ya + 51)), fill=lerp(sky_[0], sky_[1], i / 9))
        d.rectangle((s(40), s(700), s(1040), s(1000)), fill=(200, 90, 70))
        for k in range(4): d.line([(s(40), s(740 + k * 70)), (s(1040), s(740 + k * 70))], fill=(255, 255, 255, 180), width=int(s(4)))
        for k in range(10):
            col = WHITE if k % 2 == 0 else (30, 30, 40)
            d.rectangle((s(900), s(700 + k * 30), s(930), s(730 + k * 30)), fill=col)
        p = u
        for j in range(3):
            x = 130 + 680 * min(1, p * (1.15 - j * 0.2)) ; y = 790 + j * 75
            robot(d, x, y, 0.55, gt, ph=j * 1.3, col=[(210, 215, 230), (250, 210, 120), (170, 230, 200)][j])
        img = frame_mask(img); d = ImageDraw.Draw(img, "RGBA")
        k = ease_back((u - 0.2) / 0.12)
        if k > 0: pill(d, 540, 300, 520, 120, "2.056 ROBÔS", 72, k=k)
        k2 = ease_back((u - 0.5) / 0.12)
        if k2 > 0: pill(d, 540, 440, 400, 90, "666 equipes", 50, bg=WHITE, k=k2)
        crow = (930, 560, 200)
    elif kind == "peixemao":
        n = 12
        for i in range(n):
            ya = 200 + 800 * i / n; yb = 200 + 800 * (i + 1) / n
            d.rectangle((s(40), s(ya), s(1040), s(yb + 1)), fill=lerp((40, 120, 170), (15, 50, 90), i / (n - 1)))
        d.polygon([(s(40), s(820)), (s(400), s(790)), (s(1040), s(830)), (s(1040), s(1000)), (s(40), s(1000))], fill=(190, 170, 120))
        for i in range(8):
            ph = (gt * 0.25 + i * 0.13) % 1
            x = 80 + i * 120; y = 780 - ph * 560
            d.ellipse((s(x - 7), s(y - 7), s(x + 7), s(y + 7)), outline=(220, 240, 255, int(200 * (1 - ph))), width=int(s(3)))
        x = 300 + 400 * u
        handfish(d, x, 690, 1.3, gt)
        img = frame_mask(img); d = ImageDraw.Draw(img, "RGBA")
        k = ease_back((u - 0.25) / 0.12)
        if k > 0: pill(d, 540, 300, 520, 120, "~100 ADULTOS", 66, k=k)
        crow = (930, 450, 200)
    elif kind == "grilo":
        n = 12
        for i in range(n):
            ya = 200 + 800 * i / n; yb = 200 + 800 * (i + 1) / n
            d.rectangle((s(40), s(ya), s(1040), s(yb + 1)), fill=lerp((250, 200, 120), (240, 150, 80), i / (n - 1)))
        d.rectangle((s(40), s(780), s(1040), s(1000)), fill=(170, 120, 70))
        for i in range(6):
            x = 80 + i * 180
            d.polygon([(s(x), s(790)), (s(x + 20), s(700 - (i % 3) * 40)), (s(x + 40), s(790))], fill=(150, 160, 70))
        cricket(d, 460, 660, 1.25, gt, squirt=ease_out((u - 0.5) / 0.15) if u > 0.5 else 0)
        img = frame_mask(img); d = ImageDraw.Draw(img, "RGBA")
        k = ease_back((u - 0.2) / 0.12)
        if k > 0: pill(d, 540, 290, 560, 120, "ESPÉCIE NOVA?", 64, k=k)
        crow = (930, 920, 190)
    paste_crow(img, s(crow[0]), s(crow[1]) + bob, s(crow[2]), gt, angle=tilt * 0.5, flip=True)
    return img.resize((W, LH), Image.LANCZOS)
L.illustration = C.illustration = E.illustration = P.illustration = G.illustration = illustration

def frame_at(sc, sprites, lt, gt):
    fr = L.BG.copy(); fr.alpha_composite(L.rays(gt))
    dur = sc["dur"]; last = sc is SCENES[-1]
    out = 0 if last else ease_out((lt - (dur - 0.35)) / 0.35)
    ill = illustration(sc["kind"], lt, dur, gt)
    p = ease_back(lt / 0.55); a = min(1, lt / 0.3) * (1 - out)
    if p < 0.999: ill = ill.resize((max(1, int(W * p)), max(1, int(LH * p))), Image.BILINEAR)
    fr.alpha_composite(L.with_alpha(ill, a), (int((W - ill.width) / 2), int(LY + (LH - ill.height) / 2)))
    L.draw_parts(fr, gt)
    y = 290; gaps = [28, 30]
    for i, sp in enumerate(sprites):
        e = ease_out((lt - 0.08 - i * 0.13) / 0.5)
        al = e * (1 - out); dy = (1 - e) * 70 - out * 40
        if al > 0.01: fr.alpha_composite(L.with_alpha(sp, al), (70, int(y + dy)))
        y += sp.height + (gaps[i] if i < len(gaps) else 0)
    idx = SCENES.index(sc); d = ImageDraw.Draw(fr)
    if 1 <= idx <= N_FATOS:
        step = 940 / N_FATOS; sw = step - 6
        for k in range(N_FATOS):
            x0 = 70 + k * step
            d.rounded_rectangle((x0, 225, x0 + sw, 233), radius=4, fill=(255, 255, 255, 60))
            fw = sw if k + 1 < idx else (sw * min(1, lt / dur) if k + 1 == idx else 0)
            if fw > 0: d.rounded_rectangle((x0, 225, x0 + fw, 233), radius=4, fill=YELLOW)
    return fr.convert("RGB")
L.frame_at = C.frame_at = frame_at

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
