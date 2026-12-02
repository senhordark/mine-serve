"""Sonda BepiColombo chega a Mercúrio (02/12/2026) — baseado em make_venus.py (mesmo corvo, fundo roxo, 6 fatos)."""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, sun, thermo, lerp

RED = (240, 80, 70); BLUE = (70, 140, 240); ICE = (190, 235, 255)
MER = (168, 160, 158); MER2 = (128, 120, 120); MER3 = (198, 190, 186); DARKT = (40, 30, 70)
GOLD = (230, 180, 70); PANEL = (60, 90, 190)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="Sonda chegou em Mercúrio! 6 fatos",
         body="Depois de 8 anos de viagem."),
    dict(kind="viagem", dur=5.0, label="FATO 01 / 06", title="8 anos de viagem",
         body="Lançada em outubro de 2018, entrou na órbita em 21 de novembro de 2026."),
    dict(kind="frear", dur=5.0, label="FATO 02 / 06", title="Ela precisou frear",
         body="9 passagens por planetas: 1 pela Terra, 2 por Vênus e 6 por Mercúrio."),
    dict(kind="duas", dur=5.0, label="FATO 03 / 06", title="Duas sondas em uma",
         body="Uma europeia e uma japonesa. Elas se separam em 9 e 10 de dezembro."),
    dict(kind="nome", dur=5.0, label="FATO 04 / 06", title="Nome de um matemático",
         body="Giuseppe \"Bepi\" Colombo, da Itália."),
    dict(kind="extremos", dur=5.0, label="FATO 05 / 06", title="Calor e frio extremos",
         body="De 430 °C de dia a -180 °C à noite."),
    dict(kind="gelo", dur=5.0, label="FATO 06 / 06", title="Gelo perto do Sol!",
         body="No fundo de crateras dos polos, onde a luz do Sol nunca chega."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual fato te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES

def s(v): return v * S2

CRATERS = [(-0.35, -0.3, 0.18), (0.3, -0.45, 0.12), (0.4, 0.2, 0.2), (-0.15, 0.4, 0.14), (-0.55, 0.15, 0.1),
           (0.05, -0.05, 0.09), (0.6, -0.1, 0.08), (-0.3, 0.7, 0.08)]

def mercury(d, cx, cy, r, night=None):
    d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), fill=MER)
    for (dx, dy, rr) in CRATERS:
        x, y, q = cx + dx * r, cy + dy * r, rr * r
        d.ellipse((s(x - q), s(y - q), s(x + q), s(y + q)), fill=MER2)
        d.ellipse((s(x - q * 0.75), s(y - q * 0.6), s(x + q * 0.85), s(y + q * 0.9)), fill=MER3)
        d.ellipse((s(x - q * 0.7), s(y - q * 0.7), s(x + q * 0.7), s(y + q * 0.7)), fill=MER2)
    d.ellipse((s(cx - r * 0.6), s(cy - r * 0.8), s(cx - r * 0.15), s(cy - r * 0.5)), fill=(255, 255, 255, 50))
    if night == "right":
        d.pieslice((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), -90, 90, fill=(20, 15, 50, 190))

def probe(d, cx, cy, sc=1.0, col=(225, 225, 235), panels=True, pcol=PANEL):
    w, h = 70 * sc, 60 * sc
    if panels:
        for sgn in (-1, 1):
            x0 = cx + sgn * (w + 10 * sc); x1 = cx + sgn * (w + 150 * sc)
            d.rectangle((s(min(x0, x1)), s(cy - 30 * sc), s(max(x0, x1)), s(cy + 30 * sc)), fill=pcol)
            for k in range(1, 4):
                xx = x0 + (x1 - x0) * k / 4
                d.line([(s(xx), s(cy - 30 * sc)), (s(xx), s(cy + 30 * sc))], fill=(30, 50, 120), width=int(s(3 * sc) + 1))
            d.line([(s(cx + sgn * w), s(cy)), (s(x0), s(cy))], fill=(200, 200, 210), width=int(s(6 * sc) + 1))
    d.rounded_rectangle((s(cx - w), s(cy - h), s(cx + w), s(cy + h)), radius=s(10 * sc), fill=GOLD)
    d.rounded_rectangle((s(cx - w * 0.8), s(cy - h * 0.8), s(cx + w * 0.8), s(cy + h * 0.8)), radius=s(8 * sc), fill=col)
    d.ellipse((s(cx - 28 * sc), s(cy - h - 40 * sc), s(cx + 28 * sc), s(cy - h + 6 * sc)), fill=(240, 240, 250))

def pill(d, cx, cy, w, h, text, size, bg=YELLOW, fg=DARKT, k=1.0):
    k = min(1, k)
    d.rounded_rectangle((s(cx - w / 2 * k), s(cy - h / 2 * k), s(cx + w / 2 * k), s(cy + h / 2 * k)), radius=s(h / 2 * k), fill=bg)
    if k > 0.6: ctext(d, s(cx), s(cy - size * 0.62 * k), text, s(size * k), fg)

def twinkles(d, gt, pts):
    for i, (sx, sy, r) in enumerate(pts):
        kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
        star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        d.ellipse((s(620 - 330), s(360 - 120), s(620 + 330), s(360 + 120)), outline=(255, 255, 255, 110), width=int(s(5)))
        a = gt * 0.7
        px, py = 620 + 330 * math.cos(a), 360 + 120 * math.sin(a)
        if math.sin(a) < 0: probe(d, px, py, 0.45)  # sonda atrás do planeta
        mercury(d, 620, 360, 240)
        if math.sin(a) >= 0: probe(d, px, py, 0.45)
        paste_crow(img, s(290), s(700) + bob, s(560), gt, angle=tilt)
        twinkles(d, gt, [(120, 120, 26), (1000, 800, 20), (90, 420, 18), (480, 60, 16)])
    elif kind == "viagem":
        # Terra embaixo à esquerda, Mercúrio em cima à direita, trajeto em espiral pontilhado
        d.ellipse((s(60), s(700), s(260), s(900)), fill=BLUE)
        d.ellipse((s(110), s(740), s(190), s(800)), fill=(90, 190, 110))
        d.ellipse((s(170), s(820), s(230), s(860)), fill=(90, 190, 110))
        mercury(d, 880, 220, 110)
        pts = []
        for i in range(120):
            t = i / 119
            ang = t * 4.2 * math.pi
            rad = 330 * (1 - t) + 40 * t
            x = 160 + (880 - 160) * t + math.cos(ang) * rad * 0.35
            y = 800 + (220 - 800) * t + math.sin(ang) * rad * 0.25
            pts.append((x, y))
        for i in range(0, 120, 4):
            x, y = pts[i]
            d.ellipse((s(x - 6), s(y - 6), s(x + 6), s(y + 6)), fill=(255, 255, 255, 150))
        p = ease_out(min(1, u / 0.85)); x, y = pts[min(119, int(p * 119))]
        probe(d, x, y, 0.4)
        k1 = ease_back((u - 0.05) / 0.3); k2 = ease_back((u - 0.55) / 0.3)
        if k1 > 0: pill(d, 280, 560, 260, 100, "2018", 66, bg=(245, 240, 255), k=k1)
        if k2 > 0: pill(d, 720, 420, 260, 100, "2026", 66, k=k2)
        paste_crow(img, s(820), s(810) + bob, s(330), gt, angle=tilt * 0.5, flip=True)
    elif kind == "frear":
        sun(d, 140, 200, 90, gt)
        # sonda com "paraquedas" de freio desenhado como seta contrária
        probe(d, 620, 330, 0.55)
        for i in range(3):
            yy = 300 + i * 30; ph = (gt * 2 + i * 0.3) % 1
            d.line([(s(320 + 40 * ph), s(yy)), (s(420 + 40 * ph), s(yy))], fill=(255, 255, 255, int(200 * (1 - ph))), width=int(s(8)))
        # 9 bolinhas das passagens
        cols = [BLUE] + [(238, 196, 120)] * 2 + [MER] * 6
        n = int(min(9, 1 + u / 0.75 * 9))
        for i in range(9):
            cx = 140 + i * 100; cy = 620
            if i < n:
                d.ellipse((s(cx - 38), s(cy - 38), s(cx + 38), s(cy + 38)), fill=cols[i])
                ctext(d, s(cx), s(cy - 26), str(i + 1), s(42), DARKT)
            else:
                d.ellipse((s(cx - 38), s(cy - 38), s(cx + 38), s(cy + 38)), outline=(255, 255, 255, 120), width=int(s(5)))
        ctext(d, s(140), s(680), "Terra", s(34), WHITE)
        ctext(d, s(290), s(680), "Vênus", s(34), WHITE)
        ctext(d, s(690), s(680), "Mercúrio", s(34), WHITE)
        k = ease_back((u - 0.5) / 0.3)
        if k > 0: pill(d, 360, 860, 500, 110, "9 passagens", 66, k=k)
        paste_crow(img, s(850), s(850) + bob, s(320), gt, angle=tilt * 0.5, flip=True)
    elif kind == "duas":
        sep = ease_out(max(0, min(1, (u - 0.25) / 0.5)))
        mercury(d, 540, 1150, 420)
        # duas sondas que se separam
        probe(d, 540 - 230 * sep, 360 - 40 * sep, 0.6, pcol=PANEL)
        probe(d, 540 + 230 * sep, 520 + 40 * sep, 0.45, col=(240, 240, 245), pcol=(70, 70, 90))
        if sep > 0.6:
            a = min(1, (sep - 0.6) / 0.4)
            pill(d, 300, 160, 300, 80, "europeia", 46, bg=(245, 240, 255), k=a)
            pill(d, 790, 700, 300, 80, "japonesa", 46, k=a)
        paste_crow(img, s(200), s(720) + bob, s(300), gt, angle=tilt * 0.5)
    elif kind == "nome":
        # quadro-negro com contas e órbitas
        d.rounded_rectangle((s(70), s(140), s(1010), s(700)), radius=s(24), fill=(140, 95, 60))
        d.rounded_rectangle((s(100), s(170), s(980), s(670)), radius=s(14), fill=(35, 70, 55))
        chalk = (235, 240, 230)
        d.ellipse((s(520), s(290), s(600), s(370)), fill=(255, 210, 90))
        d.ellipse((s(370), s(220), s(750), s(440)), outline=chalk, width=int(s(5)))
        d.ellipse((s(440), s(260), s(680), s(400)), outline=chalk, width=int(s(5)))
        p = (gt * 0.5) % 1; a = p * 2 * math.pi
        d.ellipse((s(560 + 190 * math.cos(a) - 14), s(330 + 110 * math.sin(a) - 14), s(560 + 190 * math.cos(a) + 14), s(330 + 110 * math.sin(a) + 14)), fill=YELLOW)
        txt = ["1ª passagem", "2ª passagem!"]
        shown = ease_out(min(1, u / 0.7))
        for i, t in enumerate(txt):
            if shown > i * 0.45: ctext(d, s(540), s(480 + i * 85), t, s(54), chalk)
        k = ease_back((u - 0.35) / 0.3)
        if k > 0: pill(d, 540, 820, 320, 110, "Bepi", 80, k=k)
        paste_crow(img, s(880), s(860) + bob, s(300), gt, angle=tilt * 0.5, flip=True)
    elif kind == "extremos":
        mercury(d, 360, 460, 260, night="right")
        sun(d, 60, 160, 70, gt)
        lvl = 0.5 + 0.45 * math.sin(gt * 1.6)
        thermo(d, 850, 140, 600, lvl)
        k1 = ease_back((u - 0.1) / 0.3); k2 = ease_back((u - 0.4) / 0.3)
        if k1 > 0: pill(d, 270, 820, 340, 110, "430 °C", 74, bg=RED, fg=WHITE, k=k1)
        if k2 > 0: pill(d, 660, 820, 340, 110, "-180 °C", 74, bg=ICE, k=k2)
        paste_crow(img, s(900), s(860) + bob, s(260), gt, angle=tilt * 0.5, flip=True)
    elif kind == "gelo":
        sun(d, 980, 120, 70, gt)
        # chão do polo e cratera
        d.polygon([(0, s(480)), (lw, s(430)), (lw, s(1000)), (0, s(1000))], fill=MER)
        d.ellipse((s(140), s(470), s(760), s(760)), fill=MER2)
        d.ellipse((s(180), s(510), s(720), s(740)), fill=(40, 35, 60))
        # raios de sol batendo só na borda
        for i in range(4):
            y0 = 200 + i * 50
            d.line([(s(930), s(y0)), (s(760 - i * 30), s(440 + i * 15))], fill=(255, 230, 120, 170), width=int(s(10)))
        # gelo no fundo
        grow = ease_out(min(1, u / 0.6))
        for j, (ix, iy, r) in enumerate([(320, 640, 40), (420, 670, 55), (540, 640, 45), (620, 680, 30), (250, 680, 26)]):
            rr = r * grow
            d.polygon([(s(ix), s(iy - rr * 1.4)), (s(ix + rr), s(iy)), (s(ix), s(iy + rr * 0.6)), (s(ix - rr), s(iy))], fill=ICE)
            if (gt * 2 + j) % 1 < 0.2: star(d, s(ix), s(iy - rr * 0.5), s(16), (255, 255, 255, 230))
        k = ease_back((u - 0.4) / 0.3)
        if k > 0: pill(d, 450, 300, 300, 110, "GELO!", 74, bg=ICE, k=k)
        paste_crow(img, s(880), s(830) + bob, s(300), gt, angle=tilt * 0.5, flip=True)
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
