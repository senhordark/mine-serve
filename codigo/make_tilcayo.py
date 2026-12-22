"""Gato selvagem novo da Bolívia (Leopardus tilcayo) — 22/12/2026, baseado em make_gato.py (mesmo corvo, fundo roxo).
Fontes: National Geographic (17/09/2026), Mongabay (25/09/2026), Al Jazeera/Reuters (18/09/2026),
Discover Wildlife (17/09/2026), Folhapress/Bem Paraná (17/09/2026), Newsweek (09/12/2026, espécies de 2026)."""
import math, sys, os, random
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
import make_gato as G
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext
from make_gato import s, cat, pill, paw, person, heart, RED, DARKT, CAT, CAT2

TIL = (200, 165, 115); TIL2 = (110, 75, 45)      # marrom claro com rosetas escuras
PAMPA = (200, 190, 170); PAMPA2 = (150, 120, 95)
GREEN = (60, 150, 90); GREEN2 = (40, 110, 70); FOG = (235, 235, 250)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="Gato selvagem NOVO!",
         body="O 1º felino novo em mais de 100 anos: uma das descobertas de 2026."),
    dict(kind="ano", dur=5.0, label="FATO 01 / 06", title="O último foi em 1923",
         body="Antes dele, o último gato selvagem novo foi um gato-dos-pampas do Uruguai."),
    dict(kind="tamanho", dur=5.0, label="FATO 02 / 06", title="Menor que um gato de casa",
         body="Pesa só uns 1,4 kg. O corpo mede cerca de 45 cm."),
    dict(kind="nuvens", dur=5.0, label="FATO 03 / 06", title="Mora nas nuvens",
         body="Vive nas florestas de nuvens (Yungas) da Bolívia, nos Andes."),
    dict(kind="dna", dur=5.0, label="FATO 04 / 06", title="Descoberto pelo DNA",
         body="Genoma de 38 felinos, até de crânios de museu. Com um geneticista brasileiro."),
    dict(kind="nome", dur=5.0, label="FATO 05 / 06", title="Leopardus tilcayo",
         body="“Tilcayo” é o nome que os moradores já usavam. Não tem significado conhecido."),
    dict(kind="galinha", dur=5.0, label="FATO 06 / 06", title="Fujão das galinhas",
         body="O único vivo conhecido foi achado filhote. Correu atrás de galinhas e foi para um abrigo."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual curiosidade te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = G.SCENES = SCENES

def til(d, x, y, Lg, gt, **kw):
    cat(d, x, y, Lg, gt, col=TIL, col2=TIL2, spots=True, **kw)

def sparkles(d, gt, pts):
    for i, (sx, sy, r) in enumerate(pts):
        kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
        star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))

def tree(d, x, y, h, col=GREEN):
    d.rectangle((s(x - 10), s(y - h * 0.3), s(x + 10), s(y)), fill=(90, 60, 40))
    for j in range(3):
        w = h * (0.45 - j * 0.1); yy = y - h * 0.25 - j * h * 0.22
        d.polygon([(s(x - w), s(yy)), (s(x + w), s(yy)), (s(x), s(yy - h * 0.4))], fill=col)

def chicken(d, x, y, sc, gt, flip=False):
    k = -1 if flip else 1
    hop = abs(math.sin(gt * 8 + x)) * 14 * sc
    y = y - hop
    d.ellipse((s(x - 55 * sc), s(y - 40 * sc), s(x + 55 * sc), s(y + 40 * sc)), fill=(250, 250, 245))
    hx = x + k * 45 * sc
    d.ellipse((s(hx - 25 * sc), s(y - 80 * sc), s(hx + 25 * sc), s(y - 30 * sc)), fill=(250, 250, 245))
    d.polygon([(s(hx - 12 * sc), s(y - 78 * sc)), (s(hx + 12 * sc), s(y - 78 * sc)), (s(hx), s(y - 100 * sc))], fill=RED)
    d.polygon([(s(hx + k * 22 * sc), s(y - 62 * sc)), (s(hx + k * 22 * sc), s(y - 48 * sc)), (s(hx + k * 40 * sc), s(y - 55 * sc))], fill=(250, 180, 60))
    d.ellipse((s(hx + k * 6 * sc - 5), s(y - 65 * sc - 5), s(hx + k * 6 * sc + 5), s(y - 65 * sc + 5)), fill=DARKT)
    for lx in (-15, 15):
        d.line([(s(x + lx * sc), s(y + 35 * sc)), (s(x + lx * sc), s(y + 75 * sc + hop))], fill=(250, 180, 60), width=int(s(6)))

def helix(d, cx, y0, y1, gt, amp=90):
    n = 26
    for i in range(n):
        t = i / (n - 1); y = y0 + (y1 - y0) * t; a = t * 4 * math.pi + gt * 1.5
        x1, x2 = cx + amp * math.sin(a), cx - amp * math.sin(a)
        if i % 2 == 0:
            d.line([(s(x1), s(y)), (s(x2), s(y))], fill=(255, 255, 255, 120), width=int(s(5)))
        z = math.cos(a)
        d.ellipse((s(x1 - 13), s(y - 13), s(x1 + 13), s(y + 13)), fill=(120, 200, 255) if z > 0 else (80, 140, 200))
        d.ellipse((s(x2 - 13), s(y - 13), s(x2 + 13), s(y + 13)), fill=(255, 150, 120) if z < 0 else (200, 100, 90))

def skull(d, x, y, r):
    bone = (240, 232, 210)
    for ex in (-0.6, 0.6):
        d.polygon([(s(x + ex * r - r * 0.3), s(y - r * 0.5)), (s(x + ex * r + r * 0.3), s(y - r * 0.5)), (s(x + ex * r * 1.15), s(y - r * 1.15))], fill=bone)
    d.ellipse((s(x - r), s(y - r * 0.8), s(x + r), s(y + r * 0.7)), fill=bone)
    d.rounded_rectangle((s(x - r * 0.55), s(y + r * 0.3), s(x + r * 0.55), s(y + r * 0.95)), radius=s(r * 0.2), fill=bone)
    for ex in (-0.42, 0.42):
        d.ellipse((s(x + ex * r - r * 0.28), s(y - r * 0.25), s(x + ex * r + r * 0.28), s(y + r * 0.25)), fill=(60, 45, 70))
    d.polygon([(s(x - r * 0.1), s(y + r * 0.35)), (s(x + r * 0.1), s(y + r * 0.35)), (s(x), s(y + r * 0.5))], fill=(60, 45, 70))
    for i in range(4):
        tx = x - r * 0.36 + i * r * 0.24
        d.line([(s(tx), s(y + r * 0.7)), (s(tx), s(y + r * 0.92))], fill=(180, 170, 150), width=int(s(3)))

def bubble(d, x, y, w, h, text, size):
    d.rounded_rectangle((s(x - w / 2), s(y - h / 2), s(x + w / 2), s(y + h / 2)), radius=s(40), fill=WHITE)
    d.polygon([(s(x - 80), s(y + h / 2 - 2)), (s(x - 20), s(y + h / 2 - 2)), (s(x - 120), s(y + h / 2 + 60))], fill=WHITE)
    ctext(d, s(x), s(y - size * 0.62), text, s(size), DARKT)

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind == "hook":
        d.ellipse((s(160), s(220), s(920), s(780)), fill=(255, 255, 255, 30))
        til(d, 520, 520, 460, gt, walk=0.8)
        k = ease_back((u - 0.35) / 0.3)
        if k > 0: pill(d, 540, 850, 640, 115, "1º EM +100 ANOS", 66, bg=RED, fg=WHITE, k=k)
        k2 = ease_back((u - 0.15) / 0.3)
        if k2 > 0: pill(d, 830, 200, 280, 100, "NOVO!", 62, k=k2)
        paste_crow(img, s(170), s(240) + bob, s(220), gt, angle=tilt)
        sparkles(d, gt, [(130, 520, 22), (960, 470, 20), (560, 130, 16), (900, 700, 14)])
    elif kind == "ano":
        k = ease_back((u - 0.05) / 0.3)
        for i, (cx, txt, col) in enumerate([(290, "1923", (160, 150, 200)), (790, "2026", RED)]):
            kk = ease_back((u - 0.05 - i * 0.25) / 0.3)
            if kk <= 0: continue
            cw, ch = 340 * kk, 250 * kk; cy = 330
            d.rounded_rectangle((s(cx - cw / 2), s(cy - ch / 2), s(cx + cw / 2), s(cy + ch / 2)), radius=s(28 * kk), fill=WHITE)
            d.rounded_rectangle((s(cx - cw / 2), s(cy - ch / 2), s(cx + cw / 2), s(cy - ch / 2 + 70 * kk)), radius=s(28 * kk), fill=col)
            if kk > 0.6: ctext(d, s(cx), s(cy - 40 * kk), txt, s(110 * kk), DARKT)
        if u > 0.3: ctext(d, s(540), s(290), "→", s(110), YELLOW)
        cat(d, 290, 700, 300, gt, col=PAMPA, col2=PAMPA2, stripes=True, walk=0, sit=True)
        if u > 0.3: til(d, 790, 700, 300, gt, walk=0, sit=True, flip=True)
        ctext(d, s(290), s(900), "Uruguai", s(46), WHITE)
        if u > 0.3: ctext(d, s(790), s(900), "Bolívia", s(46), WHITE)
        k3 = ease_back((u - 0.55) / 0.3)
        if k3 > 0: pill(d, 540, 1000, 420, 95, "103 ANOS", 58, k=k3)
    elif kind == "tamanho":
        d.rectangle((s(40), s(800), s(1040), s(840)), fill=(255, 255, 255, 50))
        cat(d, 300, 560, 460, gt, walk=0, sit=True)
        ctext(d, s(300), s(860), "gato de casa", s(44), WHITE)
        til(d, 770, 650, 300, gt, walk=0.9, flip=True)
        ctext(d, s(770), s(860), "tilcayo", s(44), YELLOW)
        k = ease_out(min(1, max(0, (u - 0.2) / 0.4)))
        if k > 0:
            x0, x1 = 640, 640 + 270 * k
            d.line([(s(x0), s(470)), (s(x1), s(470))], fill=YELLOW, width=int(s(8)))
            for xx in (x0, x1): d.line([(s(xx), s(450)), (s(xx), s(490))], fill=YELLOW, width=int(s(8)))
        k2 = ease_back((u - 0.45) / 0.3)
        if k2 > 0: pill(d, 775, 390, 230, 90, "45 cm", 56, k=k2)
        k3 = ease_back((u - 0.6) / 0.3)
        if k3 > 0: pill(d, 540, 990, 380, 100, "≈ 1,4 kg", 62, bg=RED, fg=WHITE, k=k3)
        paste_crow(img, s(930), s(220) + bob, s(190), gt, angle=tilt * 0.5, flip=True)
    elif kind == "nuvens":
        d.polygon([(s(40), s(760)), (s(330), s(260)), (s(600), s(760))], fill=(110, 95, 160))
        d.polygon([(s(420), s(760)), (s(760), s(200)), (s(1040), s(760))], fill=(95, 80, 145))
        d.polygon([(s(700), s(300)), (s(760), s(200)), (s(820), s(300))], fill=(240, 240, 255))
        for i, x in enumerate(range(80, 1040, 110)):
            tree(d, x, 900 + (i % 2) * 40, 260 + (i % 3) * 40, GREEN if i % 2 else GREEN2)
        for i in range(5):
            fx = (i * 260 + gt * 40) % 1300 - 150
            d.ellipse((s(fx - 180), s(560 + (i % 2) * 70), s(fx + 180), s(680 + (i % 2) * 70)), fill=FOG + (120,))
        til(d, 560, 960, 230, gt, walk=0.6)
        paste_crow(img, s(930), s(960) + bob, s(160), gt, angle=tilt * 0.5, flip=True)
        k = ease_back((u - 0.3) / 0.3)
        if k > 0: pill(d, 540, 140, 520, 100, "BOLÍVIA · ANDES", 54, k=k)
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0: pill(d, 280, 470, 300, 90, "neblina", 52, bg=FOG, k=k2)
    elif kind == "dna":
        helix(d, 260, 300, 990, gt, amp=80)
        skull(d, 760, 420, 150)
        k = ease_back((u - 0.25) / 0.3)
        if k > 0: pill(d, 760, 680, 420, 110, "38 FELINOS", 66, k=k)
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0: pill(d, 760, 830, 440, 95, "+ cientista do BR", 50, bg=(60, 170, 90), fg=WHITE, k=k2)
        paste_crow(img, s(820), s(990) + bob, s(170), gt, angle=tilt * 0.5, flip=True)
    elif kind == "nome":
        person(d, 230, 900, sc=1.5, col=(225, 180, 140))
        d.rectangle((s(150), s(650), s(310), s(675)), fill=(200, 200, 210))
        k = ease_back((u - 0.1) / 0.3)
        if k > 0: bubble(d, 420, 380, 520 * min(1, k), 160, "“tilcayo!”" if k > 0.6 else "", 76)
        til(d, 760, 780, 320, gt, walk=0, sit=True, flip=True)
        k2 = ease_back((u - 0.45) / 0.3)
        if k2 > 0:
            d.ellipse((s(840 - 70 * k2), s(260 - 70 * k2), s(840 + 70 * k2), s(260 + 70 * k2)), fill=YELLOW)
            if k2 > 0.6: ctext(d, s(840), s(260 - 60 * k2), "?", s(100 * k2), DARKT)
        k3 = ease_back((u - 0.6) / 0.3)
        if k3 > 0: pill(d, 540, 1010, 640, 90, "significado: ninguém sabe", 46, bg=RED, fg=WHITE, k=k3)
    elif kind == "galinha":
        d.rectangle((s(40), s(860), s(1040), s(900)), fill=(120, 190, 110, 200))
        cx = 760 - 520 * u
        chicken(d, cx - 160, 780, 1.0, gt, flip=True); chicken(d, cx - 20, 800, 0.85, gt + 1, flip=True)
        til(d, cx + 280, 760, 260, gt, walk=1.4, flip=True)
        for i in range(5):
            fx, fy = cx + 60 + i * 30, 640 - (i % 2) * 40 + math.sin(gt * 5 + i) * 20
            d.ellipse((s(fx - 10), s(fy - 6), s(fx + 10), s(fy + 6)), fill=(255, 255, 255, 200))
        k = ease_back((u - 0.25) / 0.3)
        if k > 0: pill(d, 540, 250, 560, 110, "1 VIVO CONHECIDO", 58, k=k)
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0: pill(d, 540, 400, 420, 95, "foi pro abrigo", 54, bg=RED, fg=WHITE, k=k2)
        paste_crow(img, s(160), s(240) + bob, s(180), gt, angle=tilt * 0.5)
    elif kind == "outro":
        til(d, 400, 660, 440, gt, sit=True, walk=0)
        for i, (px, py) in enumerate([(160, 960), (330, 1010), (500, 960)]):
            paw(d, px, py, 36, col=(255, 255, 255), alpha=160)
        heart(d, 680, 300, 50 + 6 * math.sin(gt * 4))
        paste_crow(img, s(840), s(640) + bob, s(300), gt, angle=tilt, flip=True)
        sparkles(d, gt, [(150, 200, 22), (960, 260, 18), (540, 110, 16)])
    return img.resize((W, LH), Image.LANCZOS)
L.illustration = C.illustration = E.illustration = G.illustration = illustration

if __name__ == "__main__":
    os.makedirs("outc", exist_ok=True)
    if len(sys.argv) > 2 and sys.argv[1] == "durs":
        for sc, d_ in zip(SCENES, [float(x) for x in sys.argv[2].split(",")]): sc["dur"] = d_
        sys.argv = sys.argv[:1] + sys.argv[3:]
    st = C.starts()
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        ims = []
        for i in range(8):
            lt = SCENES[i]["dur"] * 0.85
            ims.append(L.frame_at(SCENES[i], L.build_text(SCENES[i]), lt, st[i] + lt).resize((540, 960)))
        sh = Image.new("RGB", (540 * 4, 960 * 2)); [sh.paste(im, ((k % 4) * 540, (k // 4) * 960)) for k, im in enumerate(ims)]
        sh.save("outc/sheet.jpg", quality=88)
    else:
        only = [int(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else range(len(SCENES))
        for i in only: C.render_scene(i, st[i])
