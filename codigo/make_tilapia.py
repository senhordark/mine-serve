"""Tilápia de estimação viralizou (24/12/2026) — baseado em make_peixe.py
(mesmo corvo, fundo roxo, 6 fatos). Voz ElevenLabs."""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp

DARKT = (40, 30, 70)
FISH = (120, 135, 150); FISH2 = (80, 92, 108); BELLY = (215, 220, 225); FIN = (170, 95, 105)
WAT = (60, 140, 190); WAT2 = (25, 70, 120); SAND = (170, 150, 110); SAND2 = (130, 110, 80)
STONE = (225, 195, 135); STONE2 = (180, 145, 90); RED = (240, 90, 90); GREEN = (110, 200, 120)
EGG = (255, 200, 80); SKIN = (235, 180, 150); BLUE = (90, 170, 240)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="Tilápia de estimação viralizou! 6 fatos",
         body="O peixe mais criado do Brasil tem uma história incrível."),
    dict(kind="boca", dur=5.0, label="FATO 01 / 06", title="Ovos dentro da boca",
         body="A mãe guarda os ovos na boca e quase não come enquanto cuida deles."),
    dict(kind="egito", dur=5.0, label="FATO 02 / 06", title="Criada há 4 mil anos",
         body="Um túmulo do Egito antigo já mostra tilápias em tanques."),
    dict(kind="mapa", dur=5.0, label="FATO 03 / 06", title="Chegou ao Brasil em 1971",
         body="Veio da África para o Nordeste, com pesquisas feitas no Ceará."),
    dict(kind="pizza", dur=5.0, label="FATO 04 / 06", title="O peixe nº 1 do Brasil",
         body="Cerca de 68% de todo o peixe de criação do país é tilápia."),
    dict(kind="pele", dur=5.0, label="FATO 05 / 06", title="Pele que vira curativo",
         body="Pesquisadores da UFC criaram um curativo para queimaduras com a pele dela."),
    dict(kind="forte", dur=5.0, label="FATO 06 / 06", title="Super resistente",
         body="Aguenta água com pouco oxigênio e até mudanças no sal da água."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual fato te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES

def s(v): return v * S2

def pill(d, cx, cy, w, h, text, size, bg=YELLOW, fg=DARKT, k=1.0):
    k = min(1, k)
    d.rounded_rectangle((s(cx - w / 2 * k), s(cy - h / 2 * k), s(cx + w / 2 * k), s(cy + h / 2 * k)), radius=s(h / 2 * k), fill=bg)
    if k > 0.6: ctext(d, s(cx), s(cy - size * 0.62 * k), text, s(size * k), fg)

def box(d, x0, y0, x1, y1, col, col2, n=24):
    for i in range(n):
        c = lerp(col, col2, i / (n - 1))
        ya = y0 + (y1 - y0) * i / n; yb = y0 + (y1 - y0) * (i + 1) / n + 1
        d.rectangle((s(x0), s(ya), s(x1), s(yb)), fill=c + (255,))

def river(d, gt, top=120, bot=1000):
    box(d, 40, top, 1040, bot, WAT, WAT2)
    for i in range(5):
        y = top + 40 + i * 60
        for k in range(6):
            x = 80 + k * 170 + (gt * 40 + i * 50) % 170
            if x < 1000:
                d.arc((s(x), s(y), s(x + 80), s(y + 24)), 200, 340, fill=(255, 255, 255, 60), width=int(s(4)))
    d.rounded_rectangle((s(40), s(bot - 110), s(1040), s(bot)), radius=s(20), fill=SAND)
    for i in range(14):
        x = 70 + (i * 73) % 950; y = bot - 80 + (i * 29) % 60
        d.ellipse((s(x - 16), s(y - 10), s(x + 16), s(y + 10)), fill=SAND2)

def bubbles(d, gt, x0, y0, n=6):
    for i in range(n):
        p_ = (gt * 0.5 + i / n) % 1
        x = x0 + math.sin(gt * 2 + i) * 14 + i * 9; y = y0 - p_ * 260; r = 8 + i % 3 * 4
        d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), outline=(255, 255, 255, int(200 * (1 - p_))), width=int(s(3)))

def fish(d, cx, cy, sc, gt, flip=False, col=FISH, col2=FISH2, swim=True, mouth_open=0.0, eggs=False, badge=None):
    """Tilápia: corpo alto e oval, listras verticais, nadadeira dorsal longa com espinhos, cauda reta.
    sc=1 -> ~400 px de comprimento."""
    f = -1 if flip else 1
    wob = math.sin(gt * 6) * 8 if swim else 0
    X = lambda v: s(cx + f * v * sc); Y = lambda v: s(cy + v * sc)
    # cauda (reta, levemente arredondada)
    d.polygon([(X(-150), Y(0)), (X(-215), Y(-62 + wob)), (X(-225), Y(0)), (X(-215), Y(62 + wob))], fill=FIN)
    # dorsal longa com espinhos
    dp = [(X(-130), Y(-62))]
    for k in range(9):
        x = -120 + k * 26
        dp += [(X(x), Y(-112 + (k % 2) * 8)), (X(x + 13), Y(-92))]
    dp += [(X(110), Y(-72))]
    d.polygon(dp, fill=FIN)
    # anal
    d.polygon([(X(-120), Y(55)), (X(-60), Y(98 + wob * 0.4)), (X(-10), Y(62))], fill=FIN)
    # corpo
    pts = []
    for k in range(41):
        t = k / 40; x = -160 + t * 350
        hh = 95 * math.sin(math.pi * (0.06 + 0.86 * t)) ** 0.7
        pts.append((X(x), Y(-hh)))
    for k in range(40, -1, -1):
        t = k / 40; x = -160 + t * 350
        hh = 82 * math.sin(math.pi * (0.06 + 0.86 * t)) ** 0.7
        pts.append((X(x), Y(hh)))
    d.polygon(pts, fill=col)
    # listras verticais
    for k in range(6):
        x = -110 + k * 40
        d.line([(X(x), Y(-70)), (X(x - 6), Y(60))], fill=col2 + (170,), width=int(s(12 * sc)))
    # barriga
    bp = []
    for k in range(31):
        t = k / 30; x = -130 + t * 290
        bp.append((X(x), Y(30 + 30 * math.sin(math.pi * t) * 0.5)))
    for k in range(30, -1, -1):
        t = k / 30; x = -130 + t * 290
        bp.append((X(x), Y(30 + 50 * math.sin(math.pi * t))))
    d.polygon(bp, fill=BELLY)
    # peitoral
    d.polygon([(X(80), Y(10)), (X(30), Y(55 + wob * 0.5)), (X(40), Y(5))], fill=FIN)
    # opérculo
    d.arc((min(X(70), X(150)), Y(-60), max(X(70), X(150)), Y(60)), 300 if f > 0 else 180, 60 if f > 0 else 240, fill=col2, width=int(s(5 * sc)))
    # olho
    d.ellipse((min(X(135), X(163)), Y(-40), max(X(135), X(163)), Y(-12)), fill=(255, 255, 255))
    d.ellipse((min(X(143), X(159)), Y(-34), max(X(143), X(159)), Y(-18)), fill=(15, 15, 25))
    # boca
    mo = 6 + 34 * mouth_open
    d.ellipse((min(X(170), X(200)), Y(-4 - mo / 2), max(X(170), X(200)), Y(-4 + mo / 2)), fill=(90, 40, 50))
    if eggs and mouth_open > 0.3:
        for k in range(5):
            ex = 180 + (k % 3) * 7 - 7; ey = -4 + (k - 2) * 5
            d.ellipse((min(X(ex - 6), X(ex + 6)), Y(ey - 6), max(X(ex - 6), X(ex + 6)), Y(ey + 6)), fill=EGG)
    if badge:
        pill(d, cx + f * 20 * sc, cy - 160 * sc, 150 * max(sc, 0.6), 64 * max(sc, 0.6), badge, 40 * max(sc, 0.6))

def otolith(d, cx, cy, r, rings, col=STONE):
    d.ellipse((s(cx - r * 1.25), s(cy - r), s(cx + r * 1.25), s(cy + r)), fill=col)
    for k in range(1, rings + 1):
        rr = r * k / (rings + 1)
        d.ellipse((s(cx - rr * 1.25), s(cy - rr), s(cx + rr * 1.25), s(cy + rr)), outline=STONE2, width=int(s(3)))

def dam(d, x0, x1, y0, y1):
    d.polygon([(s(x0), s(y1)), (s(x0 + 50), s(y0)), (s(x1 - 10), s(y0)), (s(x1), s(y1))], fill=CONC)
    for k in range(5):
        y = y0 + (y1 - y0) * (k + 1) / 6
        d.line([(s(x0 + 30), s(y)), (s(x1 - 5), s(y))], fill=CONC2, width=int(s(4)))

def tank(d, gt, x0=110, y0=200, x1=970, y1=940):
    d.rounded_rectangle((s(x0 - 14), s(y0 - 14), s(x1 + 14), s(y1 + 14)), radius=s(30), fill=(200, 220, 240, 120))
    box(d, x0, y0, x1, y1, WAT, WAT2)
    d.rectangle((s(x0), s(y1 - 70), s(x1), s(y1)), fill=SAND)
    for i in range(10):
        x = x0 + 30 + (i * 83) % (x1 - x0 - 60)
        d.ellipse((s(x - 14), s(y1 - 50), s(x + 14), s(y1 - 30)), fill=SAND2)
    for k in range(3):
        bx = x0 + 60 + k * 330
        for j in range(4):
            sw = math.sin(gt * 2 + j + k) * 12
            d.line([(s(bx + j * 10), s(y1 - 60)), (s(bx + j * 10 + sw), s(y1 - 200 - j * 20))], fill=(70, 160, 90), width=int(s(10)))

def heart(d, cx, cy, r, col=RED):
    d.ellipse((s(cx - r), s(cy - r), s(cx), s(cy)), fill=col)
    d.ellipse((s(cx), s(cy - r), s(cx + r), s(cy)), fill=col)
    d.polygon([(s(cx - r * 0.97), s(cy - r * 0.35)), (s(cx + r * 0.97), s(cy - r * 0.35)), (s(cx), s(cy + r * 0.95))], fill=col)

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind == "hook":
        tank(d, gt)
        g = ease_back(min(1, u / 0.35))
        fish(d, 500, 540, 1.2 * max(0.01, g), gt, mouth_open=0.5 + 0.5 * math.sin(gt * 5))
        bubbles(d, gt, 780, 480)
        for i in range(3):
            p_ = (gt * 0.4 + i / 3) % 1
            heart(d, 200 + i * 60, 820 - p_ * 400, 26, col=(240, 90, 90, int(255 * (1 - p_))))
        k = ease_back((u - 0.35) / 0.3)
        if k > 0: pill(d, 500, 300, 420, 116, "VIRALIZOU", 70, k=k)
        paste_crow(img, s(920), s(880) + bob, s(240), gt, angle=tilt, flip=True)
    elif kind == "boca":
        tank(d, gt)
        mo = ease_out(min(1, max(0, (u - 0.15) / 0.3)))
        fish(d, 450, 520, 1.35, gt, mouth_open=mo, eggs=True, swim=False)
        k = ease_out(max(0, min(1, (u - 0.35) / 0.35)))
        if k > 0:
            zx, zy, zr = 760, 820, 150 * k
            d.line([(s(450 + 185 * 1.35), s(515)), (s(zx - zr * 0.6), s(zy - zr * 0.7))], fill=WHITE, width=int(s(4)))
            d.ellipse((s(zx - zr), s(zy - zr), s(zx + zr), s(zy + zr)), fill=(90, 40, 50), outline=WHITE, width=int(s(8)))
            for j in range(12):
                a = j * 2.4; rr = 95 * k * math.sqrt((j + 1) / 12)
                ex = zx + math.cos(a) * rr; ey = zy + math.sin(a) * rr
                d.ellipse((s(ex - 22 * k), s(ey - 22 * k), s(ex + 22 * k), s(ey + 22 * k)), fill=EGG, outline=(220, 150, 40), width=int(s(3)))
        k2 = ease_back((u - 0.55) / 0.3)
        if k2 > 0: pill(d, 470, 270, 480, 104, "OVOS NA BOCA", 58, k=k2)
        paste_crow(img, s(180), s(860) + bob, s(200), gt, angle=tilt * 0.5)
    elif kind == "egito":
        box(d, 40, 160, 1040, 1000, (245, 200, 120), (230, 150, 80))
        sx, sy = 820, 300
        d.ellipse((s(sx - 60), s(sy - 60), s(sx + 60), s(sy + 60)), fill=(255, 240, 180))
        for px, pw, ph in ((250, 520, 420), (620, 360, 290)):
            d.polygon([(s(px - pw / 2), s(1000)), (s(px), s(1000 - ph)), (s(px + pw / 2), s(1000))], fill=(215, 160, 90))
            d.polygon([(s(px), s(1000 - ph)), (s(px + pw / 2), s(1000)), (s(px + pw * 0.1), s(1000))], fill=(185, 130, 70))
        k = ease_out(max(0, min(1, (u - 0.1) / 0.35)))
        if k > 0:
            d.rounded_rectangle((s(160), s(330), s(160 + 600 * k), s(700)), radius=s(16), fill=STONE, outline=STONE2, width=int(s(8)))
            if k > 0.9:
                d.rectangle((s(200), s(560), s(720), s(660)), fill=(120, 170, 200))
                for i in range(3):
                    fish(d, 290 + i * 170, 612, 0.28, gt + i, col=(95, 110, 130), col2=(70, 80, 95), swim=False)
                for i in range(4):
                    d.line([(s(210 + i * 140), s(380)), (s(210 + i * 140), s(520))], fill=STONE2, width=int(s(6)))
                    d.ellipse((s(190 + i * 140), s(370), s(230 + i * 140), s(410)), outline=STONE2, width=int(s(6)))
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0: pill(d, 470, 230, 480, 104, "+ DE 4.000 ANOS", 56, k=k2)
        paste_crow(img, s(930), s(820) + bob, s(220), gt, angle=tilt * 0.5, flip=True)
    elif kind == "mapa":
        box(d, 40, 160, 1040, 1000, (40, 110, 170), (25, 70, 130))
        # continentes estilizados (blocos simples, não mapas reais)
        d.polygon([(s(110), s(380)), (s(260), s(330)), (s(380), s(390)), (s(420), s(520)), (s(330), s(760)), (s(230), s(900)), (s(180), s(760)), (s(130), s(560))], fill=(110, 190, 110))
        d.polygon([(s(690), s(300)), (s(860), s(290)), (s(980), s(380)), (s(940), s(520)), (s(900), s(720)), (s(830), s(880)), (s(760), s(700)), (s(720), s(500)), (s(660), s(420))], fill=(210, 170, 100))
        ctext(d, s(250), s(560), "BRASIL", s(44), DARKT)
        ctext(d, s(830), s(560), "ÁFRICA", s(44), DARKT)
        cx_, cy_ = 350, 420
        d.ellipse((s(cx_ - 16), s(cy_ - 16), s(cx_ + 16), s(cy_ + 16)), fill=RED, outline=WHITE, width=int(s(4)))
        p_ = ease_out(min(1, u / 0.6))
        pts = []
        for k in range(41):
            t = k / 40 * p_
            x = 800 + (cx_ - 800) * t; y = 450 + (cy_ - 450) * t - math.sin(math.pi * t) * 180
            pts.append((s(x), s(y)))
        if len(pts) > 1: d.line(pts, fill=WHITE, width=int(s(8)))
        fx, fy = pts[-1][0] / S2, pts[-1][1] / S2
        fish(d, fx, fy - 10, 0.3, gt, flip=True)
        k = ease_back((u - 0.55) / 0.3)
        if k > 0: pill(d, 580, 240, 260, 96, "1971", 62, k=k)
        k2 = ease_back((u - 0.65) / 0.3)
        if k2 > 0: pill(d, 230, 300, 240, 76, "CEARÁ", 42, bg=WHITE, k=k2)
        paste_crow(img, s(940), s(880) + bob, s(190), gt, angle=tilt * 0.5, flip=True)
    elif kind == "pizza":
        cx_, cy_, r = 430, 560, 300
        p_ = ease_out(min(1, u / 0.6))
        d.ellipse((s(cx_ - r), s(cy_ - r), s(cx_ + r), s(cy_ + r)), fill=(150, 150, 175))
        d.pieslice((s(cx_ - r), s(cy_ - r), s(cx_ + r), s(cy_ + r)), -90, -90 + 360 * 0.68 * p_, fill=YELLOW)
        d.ellipse((s(cx_ - 120), s(cy_ - 120), s(cx_ + 120), s(cy_ + 120)), fill=(45, 30, 90))
        ctext(d, s(cx_), s(cy_ - 50), f"{int(68 * p_)}%", s(90), YELLOW)
        k = ease_back((u - 0.55) / 0.3)
        if k > 0:
            pill(d, 840, 380, 300, 90, "TILÁPIA", 50, k=k)
            pill(d, 840, 500, 300, 80, "OUTROS", 44, bg=(150, 150, 175), k=k)
            fish(d, 840, 720, 0.55, gt)
        paste_crow(img, s(900), s(950) + bob, s(170), gt, angle=tilt * 0.5, flip=True)
    elif kind == "pele":
        # braço estilizado com curativo de escamas
        d.rounded_rectangle((s(60), s(520), s(1000), s(780)), radius=s(130), fill=SKIN)
        k = ease_out(max(0, min(1, (u - 0.15) / 0.4)))
        x0 = 260; x1 = x0 + 520 * k
        if k > 0.02:
            d.rounded_rectangle((s(x0), s(540), s(x1), s(760)), radius=s(30), fill=(205, 215, 220), outline=(150, 165, 175), width=int(s(6)))
            for i in range(int(12 * k)):
                for j in range(4):
                    sx = x0 + 22 + i * 42 + (j % 2) * 21; sy = 565 + j * 50
                    if sx + 30 < x1:
                        d.arc((s(sx), s(sy), s(sx + 40), s(sy + 40)), 200, 340, fill=(150, 165, 175), width=int(s(4)))
        d.rounded_rectangle((s(440), s(230), s(600), s(390)), radius=s(24), fill=WHITE)
        d.rectangle((s(500), s(250), s(540), s(370)), fill=RED); d.rectangle((s(460), s(290), s(580), s(330)), fill=RED)
        fish(d, 820, 320, 0.45, gt, flip=True)
        k2 = ease_back((u - 0.55) / 0.3)
        if k2 > 0: pill(d, 520, 900, 460, 100, "CURATIVO", 60, k=k2)
        paste_crow(img, s(160), s(300) + bob, s(200), gt, angle=tilt * 0.5)
    elif kind == "forte":
        tank(d, gt)
        fish(d, 430, 520, 1.1, gt)
        k = ease_back((u - 0.2) / 0.3)
        if k > 0:
            # escudo
            sx, sy, sr = 790, 420, 120 * k
            d.polygon([(s(sx - sr), s(sy - sr * 0.8)), (s(sx), s(sy - sr * 1.05)), (s(sx + sr), s(sy - sr * 0.8)), (s(sx + sr * 0.85), s(sy + sr * 0.4)), (s(sx), s(sy + sr * 1.1)), (s(sx - sr * 0.85), s(sy + sr * 0.4))], fill=GREEN, outline=WHITE)
            d.line([(s(sx - sr * 0.4), s(sy)), (s(sx - sr * 0.05), s(sy + sr * 0.35)), (s(sx + sr * 0.5), s(sy - sr * 0.4))], fill=WHITE, width=int(s(14 * k)))
        k2 = ease_back((u - 0.4) / 0.3)
        if k2 > 0:
            pill(d, 300, 290, 260, 84, "POUCO O₂", 44, bg=WHITE, k=k2)
            pill(d, 300, 820, 220, 84, "SAL", 46, bg=WHITE, k=k2)
        k3 = ease_back((u - 0.6) / 0.3)
        if k3 > 0: pill(d, 640, 820, 380, 84, "SEM PROBLEMA", 44, bg=YELLOW, k=k3)
        bubbles(d, gt, 690, 520, 3)
        paste_crow(img, s(920), s(150) + bob, s(170), gt, angle=tilt * 0.5, flip=True)
    elif kind == "outro":
        tank(d, gt, 110, 300, 970, 1000)
        for i in range(4):
            p_ = (gt * 0.08 + i / 4) % 1
            fish(d, 220 + p_ * 640, 480 + (i % 2) * 220, 0.5, gt + i, flip=i % 2 == 1)
        paste_crow(img, s(860), s(180) + bob, s(300), gt, angle=tilt, flip=True)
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
