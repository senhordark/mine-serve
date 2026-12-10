"""Vídeo LONGO (~6 min): Gemínidas + 15 curiosidades sobre meteoros (10/12/2026).
Baseado em make_longo.py + make_geminidas.py.
Uso: python3 make_meteoros.py durs d0,...,d16 [preview | i,j,...]"""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
import make_peixe as P
import make_geminidas as G
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, LH, LY, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp, sun, thermo
from make_geminidas import s, pill, meteor, shower, night, rock, comet, RED, NIGHT, DARKT

N_FATOS = 15
def F(i, kind, num, title, body):
    return dict(kind=kind, dur=20.0, label=f"FATO {i:02d} / {N_FATOS}", title=title, body=body, num=num)

SCENES = [
    dict(kind="hook", dur=15.0, label="EM ALTA", title="15 curiosidades sobre meteoros",
         body="Gemínidas: a chuva de meteoros mais forte do ano é neste fim de semana!", num=""),
    F(1, "pico", "100+ / HORA", "Pico: 13 → 14 de dezembro", "No Brasil se vê menos. Melhor: depois da meia-noite, olhando ao nordeste."),
    F(2, "nome", "GÊMEOS", "O nome vem de Gêmeos", "Os meteoros parecem sair de um ponto perto da estrela Castor."),
    F(3, "nova", "1862", "Uma chuva novinha", "Começou com 10 a 20 meteoros por hora. Hoje é a campeã do ano."),
    F(4, "asteroide", "ASTEROIDE", "Vem de um asteroide", "Quase todas vêm de cometas. Esta vem do asteroide 3200 Faetonte."),
    F(5, "quente", "+700 °C", "Um asteroide que torra", "Passa mais perto do Sol que Mercúrio. As rochas racham e soltam poeira."),
    F(6, "grao", "GRÃO DE AREIA", "Não é uma estrela!", "Em geral, é só um grãozinho do tamanho de um grão de areia."),
    F(7, "veloc", "35 km/s", "Mais de 120 mil km/h", "E ainda são lentos: os meteoros de agosto chegam a 59 km/s."),
    F(8, "altura", "~100 km", "Brilha a 100 km de altura", "O ar esquenta e brilha. A maioria some antes dos 80 km."),
    F(9, "poeira", "5.200 t / ANO", "Poeira do espaço no chão", "Estudo de quase 20 anos na neve da Antártida (CNRS, 2021)."),
    F(10, "bola", "BRILHO DE VÊNUS", "Bola de fogo", "Meteoro tão brilhante quanto Vênus, ou mais. As Gemínidas têm muitas!"),
    F(11, "leonidas", "1833", "A tempestade de 1833", "Leônidas: dezenas de milhares de meteoros por hora nos EUA."),
    F(12, "russia", "~20 m", "Mais brilhante que o Sol", "Chelyabinsk, Rússia, 2013: a onda de choque quebrou janelas."),
    F(13, "hoba", "~60 t", "O maior meteorito", "Hoba, na Namíbia: ferro e níquel. Nunca saiu do lugar onde caiu."),
    F(14, "bendego", "+5 t", "O gigante da Bahia", "Bendegó, achado em 1784. Resistiu ao incêndio do Museu Nacional (2018)."),
    F(15, "marte", "CENTENAS", "Pedras de Marte e da Lua", "Arrancadas por impactos, cruzaram o espaço e caíram na Terra."),
    dict(kind="outro", dur=6.0, label="E AÍ?", title="Qual te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!", num=""),
]
L.SCENES = C.SCENES = E.SCENES = P.SCENES = G.SCENES = SCENES

GROUND = (20, 12, 45)
def hills(d, y=860):
    d.polygon([(s(40), s(y)), (s(300), s(y - 100)), (s(620), s(y - 30)), (s(1040), s(y - 120)), (s(1040), s(960)),
               (s(1000), s(1000)), (s(80), s(1000)), (s(40), s(960))], fill=GROUND)

def starpt(d, x, y, r, a=255):
    d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=(255, 250, 220, a))
    d.ellipse((s(x - r * 2.2), s(y - r * 2.2), s(x + r * 2.2), s(y + r * 2.2)), fill=(255, 250, 220, a // 5))

def meteorite(d, cx, cy, w, h, col=(95, 95, 110), col2=(70, 70, 85)):
    pts = [(cx - w * 0.5, cy + h * 0.1), (cx - w * 0.42, cy - h * 0.35), (cx - w * 0.1, cy - h * 0.5), (cx + w * 0.3, cy - h * 0.42),
           (cx + w * 0.5, cy - h * 0.05), (cx + w * 0.42, cy + h * 0.45), (cx - w * 0.38, cy + h * 0.5)]
    d.polygon([(s(x), s(y)) for x, y in pts], fill=col)
    for (mx, my, mr) in [(-0.2, -0.1, 0.08), (0.15, 0.1, 0.06), (0.25, -0.25, 0.05), (-0.05, 0.25, 0.07)]:
        d.ellipse((s(cx + mx * w - mr * h), s(cy + my * h - mr * h), s(cx + mx * w + mr * h), s(cy + my * h + mr * h)), fill=col2)
    d.line([(s(cx - w * 0.3), s(cy - h * 0.3)), (s(cx + w * 0.2), s(cy - h * 0.35))], fill=(170, 175, 190), width=int(s(8)))

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    sc = next(x for x in SCENES if x["kind"] == kind)
    g = max(0.01, ease_back(min(1, lt / 1.2)))
    crow = (900, 860, 240)
    if kind in ("hook", "outro"):
        night(d, 40, 200, 1040, 1000)
        shower(d, gt, 700, 330, n=16, speed=0.7, box=(40, 200, 1040, 1000))
        hills(d)
        if kind == "hook":
            k = ease_back((lt - 1.0) / 0.6)
            if k > 0: pill(d, 400, 330, 560, 120, "13 → 14 DEZ", 74, k=k)
            if lt > 5:
                pill(d, 520, 560, 600, 110, "GEMÍNIDAS", 66, bg=WHITE, k=ease_back((lt - 5) / 0.6))
        crow = (300, 760, 480)
        if kind == "outro": crow = (540, 700, 520)
    elif kind == "pico":
        night(d, 40, 200, 1040, 1000)
        shower(d, gt, 620, 380, n=10, speed=0.8, box=(40, 200, 1040, 1000))
        mset = ease_out(min(1, u / 0.9)); mx, my = 170, 620 + 160 * mset
        d.ellipse((s(mx - 60), s(my - 60), s(mx + 60), s(my + 60)), fill=(250, 244, 225))
        d.ellipse((s(mx - 40), s(my - 66), s(mx + 80), s(my + 54)), fill=NIGHT)
        d.rectangle((s(40), s(800), s(1040), s(1000)), fill=GROUND)
        k = ease_back((u - 0.1) / 0.3)
        if k > 0:
            cw, ch = 360 * k, 280 * k; cx, cy = 560, 560
            d.rounded_rectangle((s(cx - cw / 2), s(cy - ch / 2), s(cx + cw / 2), s(cy + ch / 2)), radius=s(30 * k), fill=(255, 255, 255))
            d.rounded_rectangle((s(cx - cw / 2), s(cy - ch / 2), s(cx + cw / 2), s(cy - ch / 2 + 80 * k)), radius=s(30 * k), fill=RED)
            if k > 0.6:
                ctext(d, s(cx), s(cy - ch / 2 + 10 * k), "DEZEMBRO", s(48 * k), WHITE)
                ctext(d, s(cx), s(cy - 40 * k), "13 → 14", s(100 * k), DARKT)
        k2 = ease_back((u - 0.4) / 0.3)
        if k2 > 0: pill(d, 420, 900, 420, 100, "APÓS 0h · NE", 60, k=k2)
    elif kind == "nome":
        night(d, 40, 200, 1040, 1000)
        pts = [(420, 520), (470, 610), (500, 720), (480, 850), (600, 500), (630, 610), (670, 720), (690, 860)]
        lines = [(0, 1), (1, 2), (2, 3), (4, 5), (5, 6), (6, 7), (0, 4), (1, 5)]
        a = int(200 * min(1, u / 0.3))
        for i, j in lines:
            d.line([(s(pts[i][0]), s(pts[i][1])), (s(pts[j][0]), s(pts[j][1]))], fill=(180, 200, 255, a // 2), width=int(s(4)))
        for k_, (x, y) in enumerate(pts[:8]):
            starpt(d, x, y, 14 if k_ == 0 else 8, a)
        if u > 0.25:
            shower(d, gt, 420, 520, n=12, speed=0.8, box=(40, 200, 1040, 1000))
            k = ease_back((u - 0.25) / 0.3)
            if k > 0: pill(d, 240, 520, 280, 90, "CASTOR", 54, bg=WHITE, k=k)
    elif kind == "nova":
        night(d, 40, 200, 1040, 1000)
        vals = [("1862", 15), ("1900", 40), ("1950", 80), ("HOJE", 140)]
        for i, (lab, v) in enumerate(vals):
            x = 220 + i * 190; hgt = v * 3.6 * ease_out(min(1, (u - i * 0.1) / 0.35))
            if hgt > 2:
                d.rounded_rectangle((s(x - 60), s(880 - hgt), s(x + 60), s(880)), radius=s(16), fill=YELLOW if i == 3 else (190, 170, 255))
            ctext(d, s(x), s(900), lab, s(44), WHITE)
        shower(d, gt, 800, 300, n=6, speed=0.9, box=(40, 200, 1040, 1000))
    elif kind == "asteroide":
        night(d, 40, 200, 1040, 1000)
        for k in range(12):
            p = (gt * 0.4 + k * 0.083) % 1
            px, py = 330 + 260 * p, 560 - 120 * p; rr = 10 * (1 - p) + 3
            d.ellipse((s(px - rr), s(py - rr), s(px + rr), s(py + rr)), fill=(220, 210, 190, int(200 * (1 - p))))
        rock(d, 300, 580, 150 * g, gt, rot=gt * 0.2)
        comet(d, 700, 460, 50)
        k2 = ease_out((u - 0.35) / 0.25)
        if k2 > 0:
            d.line([(s(640), s(380)), (s(640 + 360 * k2), s(380 + 160 * k2))], fill=RED, width=int(s(22)))
            d.line([(s(1000), s(380)), (s(1000 - 360 * k2), s(380 + 160 * k2))], fill=RED, width=int(s(22)))
        k3 = ease_back((u - 0.45) / 0.3)
        if k3 > 0: pill(d, 800, 640, 330, 100, "COMETA", 60, bg=(245, 240, 255), k=k3)
    elif kind == "quente":
        night(d, 40, 200, 1040, 1000)
        sun(d, 190, 560, 140, gt, col=(255, 190, 70))
        rock(d, 540, 600, 90 * g, gt, rot=gt * 0.3)
        d.ellipse((s(460), s(540), s(540), s(660)), fill=(255, 120, 60, 170))
        for k in range(8):
            p = (gt * 0.5 + k * 0.125) % 1
            px, py = 620 + 200 * p, 600 + 60 * math.sin(k) * p
            d.ellipse((s(px - 6), s(py - 6), s(px + 6), s(py + 6)), fill=(230, 210, 190, int(220 * (1 - p))))
        thermo(d, 900, 330, 740, 0.2 + 0.75 * ease_out(min(1, u / 0.7)))
    elif kind == "grao":
        night(d, 40, 200, 1040, 1000)
        p = (gt * 0.5) % 1
        meteor(d, 200 + 600 * p, 380 + 200 * p, math.degrees(math.atan2(200, 600)), 300, a=math.sin(p * math.pi), w=10)
        r = 210 * g; cx, cy = 480, 660
        d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), fill=(240, 235, 255, 60), outline=(230, 230, 240), width=int(s(18)))
        d.line([(s(cx + r * 0.7), s(cy + r * 0.7)), (s(cx + r * 1.25), s(cy + r * 1.25))], fill=(150, 110, 70), width=int(s(34)))
        for (gx, gy, gr) in [(0, 0, 26), (-60, 40, 12), (55, -35, 10), (40, 60, 8), (-50, -55, 9)]:
            d.ellipse((s(cx + gx * g - gr), s(cy + gy * g - gr), s(cx + gx * g + gr), s(cy + gy * g + gr)), fill=(210, 180, 120))
    elif kind == "veloc":
        night(d, 40, 200, 1040, 1000)
        for i in range(3):
            p = (gt * (0.9 + i * 0.3) + i * 0.33) % 1
            mx, my = -100 + 1300 * p, 420 + i * 170 + 120 * p
            meteor(d, mx, my, math.degrees(math.atan2(120, 1300)), 380, a=1.0, w=14 - i * 3)
        k2 = ease_back((u - 0.35) / 0.3)
        if k2 > 0: pill(d, 560, 900, 520, 100, "126 MIL km/h", 64, bg=(245, 240, 255), k=k2)
    elif kind == "altura":
        bands = [(200, (20, 15, 55)), (400, (40, 40, 110)), (600, (70, 90, 170)), (800, (110, 160, 220))]
        for i, (y0, col) in enumerate(bands):
            y1 = bands[i + 1][0] if i + 1 < len(bands) else 920
            d.rectangle((s(40), s(y0), s(1040), s(y1)), fill=col)
        d.rectangle((s(40), s(920), s(1040), s(1000)), fill=(60, 130, 70))
        for y, lab in [(400, "100 km"), (560, "80 km")]:
            d.line([(s(60), s(y)), (s(1020), s(y))], fill=(255, 255, 255, 140), width=int(s(4)))
            ctext(d, s(880), s(y - 60), lab, s(46), WHITE)
        p = min(1, (lt % 3.0) / 2.2)
        mx, my = 300 + 200 * p, 360 + 200 * p
        meteor(d, mx, my, 45, 140, a=math.sin(min(1, p) * math.pi) * 0.9 + 0.1, w=12)
    elif kind == "poeira":
        night(d, 40, 200, 1040, 1000)
        d.rounded_rectangle((s(40), s(800), s(1040), s(1000)), radius=s(30), fill=(235, 240, 250))
        for i in range(40):
            x = 70 + (i * 173) % 940; p = (gt * 0.25 + i * 0.137) % 1; y = 300 + 520 * p
            if y < 800: d.ellipse((s(x - 4), s(y - 4), s(x + 4), s(y + 4)), fill=(255, 220, 160, 200))
        for i in range(int(60 * min(1, u / 0.8))):
            x = 70 + (i * 97) % 940; y = 820 + (i * 53) % 150
            d.ellipse((s(x - 4), s(y - 4), s(x + 4), s(y + 4)), fill=(60, 50, 60))
        k = ease_back((u - 0.4) / 0.3)
        if k > 0: pill(d, 560, 560, 420, 100, "ANTÁRTIDA", 60, bg=WHITE, k=k)
    elif kind == "bola":
        night(d, 40, 200, 1040, 1000)
        hills(d, 900)
        starpt(d, 860, 360, 10)
        ctext(d, s(860), s(390), "Vênus", s(40), SOFT)
        p = (gt * 0.35) % 1
        mx, my = 150 + 650 * p, 380 + 300 * p
        d.ellipse((s(mx - 70), s(my - 70), s(mx + 70), s(my + 70)), fill=(120, 255, 190, 60))
        meteor(d, mx, my, math.degrees(math.atan2(300, 650)), 420, a=1.0, w=30)
    elif kind == "leonidas":
        night(d, 40, 200, 1040, 1000)
        shower(d, gt, 540, 420, n=44, speed=1.1, spread=1.2, box=(40, 200, 1040, 1000))
        for i in range(5):
            x = 140 + i * 180; hh = 90 + (i % 2) * 40
            d.rectangle((s(x), s(1000 - hh), s(x + 110), s(1000)), fill=(15, 10, 35))
            d.polygon([(s(x - 10), s(1000 - hh)), (s(x + 55), s(1000 - hh - 60)), (s(x + 120), s(1000 - hh))], fill=(15, 10, 35))
    elif kind == "russia":
        fl = 0.5 + 0.5 * math.sin(min(math.pi, lt * 1.2))
        d.rounded_rectangle((s(40), s(200), s(1040), s(1000)), radius=s(40), fill=(int(120 + 120 * fl), int(170 + 70 * fl), 240))
        cx, cy = 620, 420
        for i in range(16):
            a = i * math.pi / 8 + gt * 0.2
            d.line([(s(cx), s(cy)), (s(cx + math.cos(a) * 260), s(cy + math.sin(a) * 260))], fill=(255, 255, 230, 120), width=int(s(10)))
        d.ellipse((s(cx - 80), s(cy - 80), s(cx + 80), s(cy + 80)), fill=(255, 255, 240))
        d.line([(s(cx - 30), s(cy - 30)), (s(80), s(240))], fill=(255, 255, 255, 180), width=int(s(40)))
        for i in range(6):
            x = 70 + i * 160; hh = 200 + (i * 47) % 140
            d.rectangle((s(x), s(1000 - hh), s(x + 130), s(1000)), fill=(80, 85, 110))
            for r_ in range(3):
                for c_ in range(2):
                    wx, wy = x + 20 + c_ * 60, 1000 - hh + 25 + r_ * 55
                    d.rectangle((s(wx), s(wy), s(wx + 40), s(wy + 35)), fill=(200, 230, 255))
                    if u > 0.4 and (i + r_ + c_) % 2 == 0:
                        d.line([(s(wx), s(wy)), (s(wx + 40), s(wy + 35))], fill=(60, 60, 80), width=int(s(3)))
                        d.line([(s(wx + 40), s(wy)), (s(wx + 10), s(wy + 35))], fill=(60, 60, 80), width=int(s(3)))
    elif kind == "hoba":
        d.rounded_rectangle((s(40), s(200), s(1040), s(1000)), radius=s(40), fill=(150, 200, 240))
        d.rectangle((s(40), s(720), s(1040), s(1000)), fill=(215, 175, 115))
        sun(d, 880, 340, 60, gt)
        d.ellipse((s(170), s(800), s(770), s(860)), fill=(185, 145, 90))
        meteorite(d, 470, 700, 560 * g, 260 * g)
    elif kind == "bendego":
        d.rounded_rectangle((s(40), s(200), s(1040), s(1000)), radius=s(40), fill=(95, 80, 120))
        for i in range(4):
            x = 130 + i * 250
            d.rectangle((s(x), s(260), s(x + 60), s(1000)), fill=(120, 105, 145))
        d.rounded_rectangle((s(180), s(800), s(780), s(880)), radius=s(14), fill=(200, 190, 210))
        meteorite(d, 480, 700, 480 * g, 230 * g, col=(80, 80, 95), col2=(55, 55, 70))
        k = ease_back((u - 0.3) / 0.3)
        if k > 0: pill(d, 480, 950, 360, 80, "BAHIA · 1784", 48, bg=WHITE, k=k)
    elif kind == "marte":
        night(d, 40, 200, 1040, 1000)
        d.ellipse((s(140), s(380), s(340), s(580)), fill=(210, 100, 60))
        d.ellipse((s(190), s(430), s(240), s(470)), fill=(170, 75, 45))
        d.ellipse((s(620), s(380), s(780), s(540)), fill=(200, 200, 205))
        d.ellipse((s(660), s(420), s(700), s(455)), fill=(160, 160, 170))
        er = 120 * g
        d.ellipse((s(500 - er), s(820 - er), s(500 + er), s(820 + er)), fill=(60, 130, 220))
        d.ellipse((s(450), s(780), s(540), s(840)), fill=(80, 170, 90))
        for (x0, y0) in [(300, 560), (660, 530)]:
            p = (gt * 0.4 + (0.5 if x0 > 400 else 0)) % 1
            mx, my = x0 + (500 - x0) * p, y0 + (800 - y0) * p
            ang = math.degrees(math.atan2(800 - y0, 500 - x0))
            meteor(d, mx, my, ang, 120, a=1.0, w=10)
    if kind not in ("hook", "outro"):
        numpill(d, sc, u, x=480, y=280)
    paste_crow(img, s(crow[0]), s(crow[1]) + bob, s(crow[2]), gt, angle=tilt * 0.5, flip=True)
    return img.resize((W, LH), Image.LANCZOS)
L.illustration = C.illustration = E.illustration = P.illustration = G.illustration = illustration

def numpill(d, sc, u, x=540, y=290):
    k = ease_back((u - 0.15) / 0.12)
    if k > 0 and sc.get("num"):
        txt = sc["num"]; w = max(360, 46 * len(txt) + 90)
        pill(d, x, y, w, 120, txt, 70, k=k)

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
