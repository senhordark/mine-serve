"""Vídeo LONGO (25/12/2026): onda de calor no Natal (até 7°C acima da média) + 15 curiosidades sobre o calor.
Base: make_cigarra.py / make_longo.py. Desenhos originais com PIL.
Uso: python3 make_calor.py durs d0,...,d16 [preview | i,j,...]"""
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

N = 15
def F(i, kind, num, title, body):
    return dict(kind=kind, dur=20.0, label=f"FATO {i:02d} / {N}", title=title, body=body, num=num)

SCENES = [
    dict(kind="hook", dur=15.0, label="EM ALTA", title="Onda de calor no Natal!",
         body="Máximas até 7°C acima da média em 15 estados e no DF.", num=""),
    F(1, "onda", "5 DIAS · +5°C", "O que é onda de calor?", "Para o INMET: máximas 5°C acima da média por 5 dias seguidos."),
    F(2, "mundo", "56,7°C", "O recorde do planeta", "Vale da Morte (EUA), em 10 de julho de 1913."),
    F(3, "brasil", "44,8°C", "O recorde do Brasil", "Araçuaí (MG), em 19 de novembro de 2023."),
    F(4, "satelite", "70,7°C", "Chão mais quente que o ar", "Satélite mediu 70,7°C no chão do deserto de Lut, no Irã (2005)."),
    F(5, "ano", "2024", "O ano mais quente", "O recorde até agora. E 2026 pode igualar ou bater."),
    F(6, "ilha", "ATÉ ~4°C", "Ilhas de calor", "A cidade pode ficar uns 4°C mais quente que o campo."),
    F(7, "torre", "+ MILÍMETROS", "A torre que cresce", "Torre Eiffel: o topo se desloca uns 15 cm num dia de sol."),
    F(8, "ovo", "~60°C", "Ovo na calçada?", "A clara começa a cozinhar perto de 60°C. A calçada quase nunca chega."),
    F(9, "formiga", "SOLO ~70°C", "A formiga prateada", "No Saara, sai ao meio-dia. Os pelos refletem o sol."),
    F(10, "camelo", "34 → 40°C+", "O camelo deixa esquentar", "O corpo esquenta de dia: ele sua menos e poupa água."),
    F(11, "elefante", "ORELHAS", "Orelhas que refrescam", "Cheias de vasos de sangue: o elefante abana pra esfriar."),
    F(12, "cachorro", "SUOR NAS PATAS", "Cachorro quase não sua", "O suor sai pelas patas. Ele se refresca ofegando."),
    F(13, "canguru", "LAMBIDA", "O truque do canguru", "Lambe os braços: a saliva evapora e esfria o sangue."),
    F(14, "venus", "~465°C", "Vênus, o planeta forno", "Mais quente que Mercúrio, mesmo mais longe do Sol."),
    F(15, "suor", "2 A 4 MILHÕES", "Glândulas de suor", "Espalhadas pela pele: o suor esfria quando evapora."),
    dict(kind="outro", dur=6.0, label="E AÍ?", title="Qual te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!", num=""),
]

SUN = (255, 214, 102); RED = (235, 70, 55); ORANGE = (255, 150, 60); BLUE = (110, 190, 255)
SKY = (255, 170, 90); SKY2 = (255, 220, 140); SAND = (230, 185, 115); SAND2 = (200, 150, 85)
GRAY = (120, 120, 135); DARK = (50, 45, 70); GREEN = (80, 160, 90); GREEN2 = (55, 120, 65)

def sun(d, x, y, r, gt, col=SUN):
    for k in range(12):
        a = gt * 0.5 + k * math.pi / 6
        d.line([(s(x + math.cos(a) * (r + 15)), s(y + math.sin(a) * (r + 15))),
                (s(x + math.cos(a) * (r + 50)), s(y + math.sin(a) * (r + 50)))], fill=col + (200,), width=int(s(8)))
    d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=col)

def thermo(d, x, y, h, lvl, col=RED):
    """Termômetro: x centro, y topo, h altura, lvl 0..1."""
    w = 44
    d.rounded_rectangle((s(x - w / 2), s(y), s(x + w / 2), s(y + h)), radius=s(w / 2), fill=WHITE)
    d.ellipse((s(x - 45), s(y + h - 30), s(x + 45), s(y + h + 60)), fill=WHITE)
    d.ellipse((s(x - 33), s(y + h - 18), s(x + 33), s(y + h + 48)), fill=col)
    top = y + h - (h - 20) * max(0, min(1, lvl))
    d.rounded_rectangle((s(x - 12), s(top), s(x + 12), s(y + h + 10)), radius=s(12), fill=col)
    for k in range(6):
        yy = y + 30 + k * (h - 60) / 5
        d.line([(s(x + 24), s(yy)), (s(x + 42), s(yy))], fill=WHITE, width=int(s(5)))

def heatwaves(d, x0, x1, y, gt, n=4, col=WHITE, amp=14, length=120):
    for k in range(n):
        x = x0 + (x1 - x0) * (k + 0.5) / n
        pts = [(s(x + amp * math.sin(t * 0.12 + gt * 4 + k)), s(y - t)) for t in range(0, length, 6)]
        a = 170
        d.line(pts, fill=col + (a,), width=int(s(7)))

def desert(d, top=200, bot=1000, gt=0):
    box(d, 40, top, 1040, bot - 300, SKY2, SKY, n=16)
    box(d, 40, bot - 300, 1040, bot, SAND, SAND2, n=12)
    for k in range(3):
        cx = 250 + k * 290
        d.ellipse((s(cx - 210), s(bot - 340 + k * 20), s(cx + 210), s(bot - 200 + k * 20)), fill=SAND)

def city(d, x0, x1, base, gt, col=GRAY, col2=DARK):
    hs = [260, 380, 220, 320, 440, 280, 340]
    n = len(hs); w = (x1 - x0) / n
    for i, h in enumerate(hs):
        xa = x0 + i * w + 6; xb = xa + w - 12
        d.rectangle((s(xa), s(base - h), s(xb), s(base)), fill=col if i % 2 else col2)
        for r in range(int(h // 60)):
            for c in range(2):
                wx = xa + 14 + c * (w - 12) / 2; wy = base - h + 20 + r * 60
                d.rectangle((s(wx), s(wy), s(wx + 22), s(wy + 30)), fill=(255, 230, 150, 200))

def tree(d, x, base, sc=1.0):
    d.rectangle((s(x - 12 * sc), s(base - 120 * sc), s(x + 12 * sc), s(base)), fill=(110, 75, 50))
    d.ellipse((s(x - 70 * sc), s(base - 230 * sc), s(x + 70 * sc), s(base - 90 * sc)), fill=GREEN)
    d.ellipse((s(x - 40 * sc), s(base - 260 * sc), s(x + 50 * sc), s(base - 160 * sc)), fill=GREEN2)

def numpill(d, sc, u, x=540, y=280):
    k = ease_back((u - 0.15) / 0.12)
    if k > 0 and sc.get("num"):
        txt = sc["num"]; w = max(360, 44 * len(txt) + 90)
        pill(d, x, y, w, 120, txt, 66, k=k)

def ant(d, cx, cy, sc, gt, col=(200, 205, 215)):
    lg = math.sin(gt * 14) * 10
    for k in range(3):
        x = cx - 40 * sc + k * 40 * sc
        for side in (-1, 1):
            d.line([(s(x), s(cy)), (s(x + (lg if k % 2 else -lg) * sc), s(cy + side * 70 * sc))], fill=col, width=int(s(7 * sc)))
    d.ellipse((s(cx - 150 * sc), s(cy - 40 * sc), s(cx - 50 * sc), s(cy + 40 * sc)), fill=col)
    d.ellipse((s(cx - 55 * sc), s(cy - 25 * sc), s(cx + 35 * sc), s(cy + 25 * sc)), fill=col)
    d.ellipse((s(cx + 30 * sc), s(cy - 35 * sc), s(cx + 100 * sc), s(cy + 35 * sc)), fill=col)
    for side in (-1, 1):
        d.line([(s(cx + 90 * sc), s(cy + side * 10 * sc)), (s(cx + 150 * sc), s(cy + side * 60 * sc))], fill=col, width=int(s(5 * sc)))
    d.ellipse((s(cx + 70 * sc), s(cy - 22 * sc), s(cx + 86 * sc), s(cy - 6 * sc)), fill=(40, 40, 50))

def camel(d, cx, base, sc, gt):
    c = (205, 160, 100); c2 = (170, 125, 75)
    step = math.sin(gt * 3) * 15
    for k, dx in enumerate((-120, -80, 90, 130)):
        d.line([(s(cx + dx * sc), s(base - 200 * sc)), (s(cx + (dx + (step if k % 2 else -step)) * sc), s(base))], fill=c2, width=int(s(22 * sc)))
    d.ellipse((s(cx - 180 * sc), s(base - 330 * sc), s(cx + 180 * sc), s(base - 170 * sc)), fill=c)
    d.ellipse((s(cx - 90 * sc), s(base - 410 * sc), s(cx + 50 * sc), s(base - 260 * sc)), fill=c)
    d.line([(s(cx + 160 * sc), s(base - 260 * sc)), (s(cx + 230 * sc), s(base - 430 * sc))], fill=c, width=int(s(45 * sc)))
    d.ellipse((s(cx + 200 * sc), s(base - 470 * sc), s(cx + 300 * sc), s(base - 410 * sc)), fill=c)
    d.ellipse((s(cx + 240 * sc), s(base - 460 * sc), s(cx + 256 * sc), s(base - 444 * sc)), fill=(40, 30, 30))

def elephant(d, cx, cy, sc, gt):
    c = (150, 150, 165); c2 = (120, 120, 140)
    fl = math.sin(gt * 4) * 25
    for side in (-1, 1):
        d.ellipse((s(cx + side * 60 * sc - 150 * sc + side * fl * sc * 0.3), s(cy - 170 * sc), s(cx + side * 60 * sc + 150 * sc + side * fl * sc), s(cy + 170 * sc)), fill=c2)
        for k in range(4):
            x = cx + side * 150 * sc
            d.arc((s(x - (60 + k * 20) * sc), s(cy - (90 - k * 10) * sc), s(x + (60 + k * 20) * sc), s(cy + (90 - k * 10) * sc)), 200 if side < 0 else -20, 340 if side < 0 else 120, fill=(220, 90, 90, 160), width=int(s(4)))
    d.ellipse((s(cx - 110 * sc), s(cy - 130 * sc), s(cx + 110 * sc), s(cy + 110 * sc)), fill=c)
    d.line([(s(cx), s(cy + 60 * sc)), (s(cx + 10 * sc), s(cy + 220 * sc)), (s(cx + 50 * sc), s(cy + 260 * sc))], fill=c, width=int(s(45 * sc)), joint="curve")
    for side in (-1, 1):
        d.ellipse((s(cx + side * 50 * sc - 12 * sc), s(cy - 40 * sc), s(cx + side * 50 * sc + 12 * sc), s(cy - 16 * sc)), fill=(30, 30, 40))
        d.polygon([(s(cx + side * 40 * sc), s(cy + 70 * sc)), (s(cx + side * 70 * sc), s(cy + 150 * sc)), (s(cx + side * 55 * sc), s(cy + 75 * sc))], fill=(250, 245, 230))

def dog(d, cx, cy, sc, gt):
    c = (215, 160, 90); c2 = (170, 115, 60)
    d.ellipse((s(cx - 170 * sc), s(cy - 60 * sc), s(cx + 120 * sc), s(cy + 110 * sc)), fill=c)
    for dx in (-130, -60, 40, 90):
        d.rounded_rectangle((s(cx + (dx - 18) * sc), s(cy + 60 * sc), s(cx + (dx + 18) * sc), s(cy + 220 * sc)), radius=s(14 * sc), fill=c)
        d.ellipse((s(cx + (dx - 26) * sc), s(cy + 200 * sc), s(cx + (dx + 26) * sc), s(cy + 240 * sc)), fill=(240, 150, 160))
    d.ellipse((s(cx + 60 * sc), s(cy - 190 * sc), s(cx + 230 * sc), s(cy - 30 * sc)), fill=c)
    d.ellipse((s(cx + 180 * sc), s(cy - 110 * sc), s(cx + 270 * sc), s(cy - 40 * sc)), fill=c2)
    d.ellipse((s(cx + 245 * sc), s(cy - 105 * sc), s(cx + 275 * sc), s(cy - 80 * sc)), fill=(40, 30, 30))
    d.ellipse((s(cx + 60 * sc), s(cy - 200 * sc), s(cx + 120 * sc), s(cy - 80 * sc)), fill=c2)
    d.ellipse((s(cx + 160 * sc), s(cy - 150 * sc), s(cx + 180 * sc), s(cy - 130 * sc)), fill=(40, 30, 30))
    tl = 60 + 15 * math.sin(gt * 10)
    d.rounded_rectangle((s(cx + 200 * sc), s(cy - 60 * sc), s(cx + 235 * sc), s(cy + (-60 + tl) * sc)), radius=s(16 * sc), fill=(240, 110, 130))
    d.line([(s(cx - 160 * sc), s(cy - 20 * sc)), (s(cx - 230 * sc), s(cy - 110 * sc + math.sin(gt * 8) * 20))], fill=c, width=int(s(20 * sc)))

def kangaroo(d, cx, base, sc, gt):
    c = (190, 120, 75); c2 = (160, 95, 55)
    d.line([(s(cx - 60 * sc), s(base - 80 * sc)), (s(cx - 260 * sc), s(base - 20 * sc))], fill=c2, width=int(s(40 * sc)))
    d.ellipse((s(cx - 110 * sc), s(base - 400 * sc), s(cx + 90 * sc), s(base - 60 * sc)), fill=c)
    d.ellipse((s(cx - 120 * sc), s(base - 130 * sc), s(cx + 60 * sc), s(base)), fill=c2)
    d.rounded_rectangle((s(cx - 20 * sc), s(base - 30 * sc), s(cx + 140 * sc), s(base)), radius=s(14 * sc), fill=c2)
    d.ellipse((s(cx - 40 * sc), s(base - 540 * sc), s(cx + 100 * sc), s(base - 400 * sc)), fill=c)
    d.ellipse((s(cx + 60 * sc), s(base - 490 * sc), s(cx + 150 * sc), s(base - 430 * sc)), fill=c)
    for dx in (-30, 30):
        d.polygon([(s(cx + dx * sc), s(base - 520 * sc)), (s(cx + (dx - 20) * sc), s(base - 620 * sc)), (s(cx + (dx + 25) * sc), s(base - 530 * sc))], fill=c2)
    d.ellipse((s(cx + 40 * sc), s(base - 495 * sc), s(cx + 58 * sc), s(base - 477 * sc)), fill=(30, 20, 20))
    # braço levantado até a boca + gotinhas
    d.line([(s(cx + 40 * sc), s(base - 330 * sc)), (s(cx + 150 * sc), s(base - 380 * sc)), (s(cx + 140 * sc), s(base - 450 * sc))], fill=c2, width=int(s(28 * sc)), joint="curve")
    d.ellipse((s(cx + 140 * sc), s(base - 450 * sc), s(cx + 160 * sc), s(base - 425 * sc)), fill=(240, 110, 130))
    for k in range(3):
        y = base - 380 * sc + ((gt * 80 + k * 40) % 120) * sc
        d.ellipse((s(cx + 175 * sc), s(y), s(cx + 195 * sc), s(y + 28 * sc)), fill=BLUE + (200,))

def tower(d, cx, base, h, lean, col=(150, 110, 80)):
    top = (cx + lean, base - h)
    for side in (-1, 1):
        d.line([(s(cx + side * 220), s(base)), (s(cx + side * 70 + lean * 0.4), s(base - h * 0.45)), (s(top[0] + side * 8), s(top[1] + 40))], fill=col, width=int(s(18)), joint="curve")
    d.arc((s(cx - 150), s(base - 160), s(cx + 150), s(base + 120)), 180, 360, fill=col, width=int(s(14)))
    for f, w in ((0.25, 300), (0.45, 170)):
        y = base - h * f
        d.rectangle((s(cx - w / 2 + lean * f), s(y - 12), s(cx + w / 2 + lean * f), s(y + 12)), fill=col)
    for k in range(10):
        y = base - h * 0.45 - k * h * 0.05
        x = cx + lean * (0.45 + k * 0.05)
        d.line([(s(x - 40 + k * 3), s(y)), (s(x + 40 - k * 3), s(y - h * 0.05))], fill=col, width=int(s(5)))
    d.line([(s(top[0]), s(top[1] + 40)), (s(top[0]), s(top[1] - 40))], fill=col, width=int(s(8)))

def sweat_drop(d, x, y, r, col=BLUE):
    d.polygon([(s(x), s(y - 2.2 * r)), (s(x - r * 0.9), s(y - 0.3 * r)), (s(x + r * 0.9), s(y - 0.3 * r))], fill=col)
    d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=col)

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    sc = next(x for x in SCENES if x["kind"] == kind)
    g = max(0.01, ease_back(min(1, lt / 1.2)))
    def kk(t0): return ease_back((lt - t0) / 0.6)
    crow = (930, 870, 220); flip = True
    if kind == "hook":
        box(d, 40, 200, 1040, 1000, SKY2, SKY, n=16)
        sun(d, 800, 330, 110 * g, gt, col=(255, 190, 80))
        city(d, 60, 760, 1000, gt)
        heatwaves(d, 80, 740, 620, gt, n=6)
        thermo(d, 200, 260, 380, 0.4 + 0.5 * min(1, lt / 4))
        if kk(1.5) > 0: pill(d, 640, 640, 360, 110, "+7°C", 70, bg=RED, fg=WHITE, k=kk(1.5))
        if lt > 5: pill(d, 640, 790, 560, 96, "NATAL QUENTE", 52, bg=WHITE, k=kk(5))
        crow = (920, 860, 200)
    elif kind == "outro":
        box(d, 40, 400, 1040, 1000, SKY2, SKY, n=16)
        sun(d, 300, 560, 90, gt, col=(255, 190, 80))
        thermo(d, 560, 470, 360, 0.8 + 0.1 * math.sin(gt * 2))
        heatwaves(d, 100, 500, 960, gt, n=4)
        crow = (820, 800, 260)
    elif kind == "onda":
        days = ["SEG", "TER", "QUA", "QUI", "SEX"]
        for i, dd in enumerate(days):
            k = kk(1.0 + i * 0.6)
            if k <= 0: continue
            x = 160 + i * 190; y = 560
            d.rounded_rectangle((s(x - 80 * k), s(y - 110 * k), s(x + 80 * k), s(y + 200 * k)), radius=s(20), fill=WHITE)
            d.rectangle((s(x - 80 * k), s(y - 110 * k), s(x + 80 * k), s(y - 50 * k)), fill=RED)
            if k > 0.6:
                ctext(d, s(x), s(y - 106), dd, s(40), WHITE)
                thermo(d, x, y - 20, 140, 0.9, col=RED) if k > 0.9 else None
        if lt > 5:
            pill(d, 540, 920, 560, 100, "+5°C POR 5 DIAS", 54, bg=WHITE, k=kk(5))
        crow = (930, 360, 150)
    elif kind == "mundo":
        desert(d)
        sun(d, 820, 360, 90, gt)
        heatwaves(d, 100, 1000, 800, gt, n=7)
        thermo(d, 300, 380, 420, 0.2 + 0.78 * min(1, lt / 3))
        if lt > 3.5: pill(d, 660, 640, 420, 100, "VALE DA MORTE", 50, bg=WHITE, k=kk(3.5))
        if lt > 6: pill(d, 660, 770, 260, 90, "1913", 56, k=kk(6))
        crow = (930, 870, 180)
    elif kind == "brasil":
        box(d, 40, 200, 1040, 1000, SKY2, SKY, n=16)
        for k, (x, w, h) in enumerate(((250, 420, 260), (560, 500, 330), (830, 420, 240))):
            d.chord((s(x - w / 2), s(1000 - h), s(x + w / 2), s(1000 + h)), 180, 360, fill=GREEN2 if k % 2 else (150, 140, 80))
        sun(d, 820, 360, 80, gt)
        thermo(d, 300, 360, 400, 0.15 + 0.7 * min(1, lt / 3))
        if lt > 3.5: pill(d, 640, 640, 520, 100, "MINAS GERAIS", 52, bg=WHITE, k=kk(3.5))
        if lt > 6: pill(d, 640, 770, 260, 90, "2023", 56, k=kk(6))
        crow = (930, 880, 170)
    elif kind == "satelite":
        box(d, 40, 200, 1040, 560, (25, 25, 60), (60, 50, 110), n=12)
        for i in range(30):
            x = 60 + (i * 131) % 960; y = 220 + (i * 53) % 320
            d.ellipse((s(x - 3), s(y - 3), s(x + 3), s(y + 3)), fill=(255, 255, 255, 180))
        box(d, 40, 560, 1040, 1000, SAND, (210, 120, 70), n=12)
        sx = 300 + 200 * math.sin(gt * 0.4)
        d.polygon([(s(sx - 30), s(380)), (s(sx + 30), s(380)), (s(sx + 200), s(820)), (s(sx - 200), s(820))], fill=(255, 230, 120, 70))
        d.rectangle((s(sx - 40), s(330), s(sx + 40), s(400)), fill=(200, 200, 210))
        for side in (-1, 1):
            xa, xb = sorted((sx + side * 50, sx + side * 170)); d.rectangle((s(xa), s(345), s(xb), s(385)), fill=(70, 110, 200))
        heatwaves(d, 100, 1000, 980, gt, n=7, col=(255, 240, 200))
        if lt > 3: pill(d, 640, 900, 440, 96, "CHÃO, NÃO AR", 50, bg=WHITE, k=kk(3))
        crow = (930, 640, 150)
    elif kind == "ano":
        vals = [0.40, 0.67, 0.73, 0.53, 0.60, 0.77, 0.93, 0.76]
        labs = ["2018", "", "2020", "", "2022", "", "2024", ""]
        for i, v in enumerate(vals):
            k = min(1, max(0, (lt - 0.6 - i * 0.35) / 0.8))
            x = 120 + i * 112; hh = 560 * v * ease_out(k)
            col = RED if i == 6 else ORANGE
            d.rounded_rectangle((s(x - 40), s(960 - hh), s(x + 40), s(960)), radius=s(14), fill=col)
            if labs[i] and k > 0.5: ctext(d, s(x), s(970), labs[i], s(32), WHITE)
        if lt > 5: pill(d, 760, 385, 300, 80, "RECORDE", 44, bg=WHITE, k=kk(5))
        if lt > 8: pill(d, 540, 900, 480, 80, "2026: pode bater?", 42, bg=WHITE, k=kk(8))
        crow = (960, 400, 130)
    elif kind == "ilha":
        box(d, 40, 200, 1040, 1000, SKY2, SKY, n=16)
        d.rectangle((s(540), s(820), s(1040), s(1000)), fill=GREEN)
        city(d, 60, 540, 1000, gt)
        for x in (640, 760, 900): tree(d, x, 900, 0.9)
        heatwaves(d, 80, 520, 600, gt, n=5)
        if lt > 3:
            pill(d, 300, 400, 240, 90, "+4°C", 56, bg=RED, fg=WHITE, k=kk(3))
            pill(d, 780, 520, 260, 90, "CAMPO", 50, bg=WHITE, k=kk(3.5))
        crow = (950, 380, 140)
    elif kind == "torre":
        box(d, 40, 200, 1040, 1000, SKY2, SKY, n=16)
        sun(d, 180, 360, 70, gt)
        lean = 25 * (0.5 + 0.5 * math.sin(gt * 0.8))
        tower(d, 560, 1000, 700, lean)
        if lt > 3:
            k = kk(3)
            d.line([(s(800), s(300)), (s(800), s(340))], fill=YELLOW, width=int(s(8)))
            pill(d, 850, 450, 300, 90, "~15 cm", 52, bg=WHITE, k=k)
        crow = (930, 880, 150)
    elif kind == "ovo":
        box(d, 40, 200, 1040, 700, SKY2, SKY, n=12)
        sun(d, 840, 340, 80, gt)
        box(d, 40, 700, 1040, 1000, (170, 170, 175), (140, 140, 150), n=8)
        for x in range(40, 1040, 200): d.line([(s(x), s(700)), (s(x - 60), s(1000))], fill=(120, 120, 130), width=int(s(5)))
        k = g
        d.ellipse((s(420 - 160 * k), s(800 - 90 * k), s(420 + 160 * k), s(800 + 90 * k)), fill=(250, 250, 245, 230))
        d.ellipse((s(400 - 60 * k), s(780 - 50 * k), s(400 + 60 * k), s(780 + 50 * k)), fill=(255, 190, 40))
        if lt > 4:
            kx = kk(4)
            d.line([(s(600), s(500)), (s(600 + 160 * kx), s(500 + 160 * kx))], fill=RED, width=int(s(22)))
            d.line([(s(760), s(500)), (s(760 - 160 * kx), s(500 + 160 * kx))], fill=RED, width=int(s(22)))
        if lt > 6: pill(d, 300, 470, 300, 90, "MITO", 56, bg=WHITE, k=kk(6))
        crow = (930, 880, 160)
    elif kind == "formiga":
        desert(d)
        sun(d, 540, 330, 90, gt)
        heatwaves(d, 100, 1000, 980, gt, n=7)
        x = 200 + (lt * 40) % 500
        ant(d, x, 830, 1.3 * g, gt)
        for k in range(5):
            a = gt * 2 + k
            d.line([(s(x - 40 + k * 30), s(780)), (s(x - 40 + k * 30 + 20 * math.cos(a)), s(720))], fill=(255, 255, 255, 160), width=int(s(4)))
        crow = (930, 560, 150)
    elif kind == "camelo":
        desert(d)
        sun(d, 840, 330, 80, gt)
        camel(d, 420, 960, 1.0 * g, gt)
        thermo(d, 870, 500, 300, 0.4 + 0.4 * (0.5 + 0.5 * math.sin(gt * 0.8)))
        crow = (160, 400, 130); flip = False
    elif kind == "elefante":
        box(d, 40, 200, 1040, 1000, SKY2, (200, 170, 90), n=16)
        sun(d, 880, 330, 70, gt)
        elephant(d, 480, 620, 1.2 * g, gt)
        for k in range(3):
            r = 60 + k * 40 + (gt * 50) % 40
            d.arc((s(120 - r), s(560 - r), s(120 + r), s(560 + r)), 150, 210, fill=BLUE + (180,), width=int(s(7)))
        crow = (930, 880, 150)
    elif kind == "cachorro":
        box(d, 40, 200, 1040, 1000, SKY2, SKY, n=16)
        d.rectangle((s(40), s(880), s(1040), s(1000)), fill=GREEN)
        sun(d, 860, 340, 70, gt)
        dog(d, 420, 640, 1.1 * g, gt)
        if lt > 3:
            for k, dx in enumerate((-130, -60, 40, 90)):
                sweat_drop(d, 420 + dx * 1.1 + 30, 920 + 10 * math.sin(gt * 3 + k), 12)
        crow = (930, 880, 150)
    elif kind == "canguru":
        desert(d)
        sun(d, 840, 330, 70, gt)
        kangaroo(d, 400, 960, 1.0 * g, gt)
        crow = (930, 880, 150)
    elif kind == "venus":
        box(d, 40, 200, 1040, 1000, (20, 15, 45), (40, 20, 70), n=12)
        for i in range(30):
            x = 60 + (i * 131) % 960; y = 220 + (i * 53) % 760
            d.ellipse((s(x - 3), s(y - 3), s(x + 3), s(y + 3)), fill=(255, 255, 255, 160))
        sun(d, 40, 600, 150, gt)
        d.ellipse((s(300), s(560), s(360), s(620)), fill=(150, 140, 140))
        r = 190 * g
        d.ellipse((s(650 - r), s(620 - r), s(650 + r), s(620 + r)), fill=(230, 170, 80))
        for k in range(5):
            y = 620 - r + (k + 1) * r * 2 / 6
            d.arc((s(650 - r), s(y - 30), s(650 + r), s(y + 30)), 0, 180, fill=(255, 210, 130, 180), width=int(s(10)))
        if lt > 3:
            pill(d, 330, 700, 260, 70, "Mercúrio", 40, bg=WHITE, k=kk(3))
            pill(d, 650, 880, 240, 80, "Vênus", 48, bg=WHITE, k=kk(3.5))
        crow = (930, 380, 130)
    elif kind == "suor":
        box(d, 40, 200, 1040, 1000, (250, 200, 160), (230, 170, 130), n=12)
        for i in range(10):
            x = 100 + i * 95
            d.line([(s(x), s(1000)), (s(x), s(800))], fill=(200, 140, 110), width=int(s(10)))
            y = 790 - ((gt * 50 + i * 37) % 300)
            sweat_drop(d, x, y, 14)
            if y < 600:
                a = int(200 * (y - 490) / 110) if y > 490 else 0
                d.arc((s(x - 30), s(y - 60), s(x + 30), s(y)), 200, 340, fill=(255, 255, 255, max(0, a)), width=int(s(5)))
        if lt > 4: pill(d, 540, 420, 520, 90, "EVAPORA = ESFRIA", 48, bg=WHITE, k=kk(4))
        crow = (930, 880, 130)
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
