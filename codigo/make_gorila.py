"""Gorilas (escada viva para driblar cerca elétrica viralizou) — 06/12/2026, baseado em make_preguica.py."""
import math, sys, os, random
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext

RED = (240, 80, 70); DARKT = (40, 30, 70)
FUR = (52, 50, 62); FUR2 = (38, 36, 46); FACE = (92, 84, 96); SILVER = (200, 202, 215)
LEAF = (90, 175, 95); LEAF2 = (60, 135, 70); BARK = (110, 75, 50); BARK2 = (85, 55, 38)
ROCK = (130, 125, 140); ROCK2 = (105, 100, 118)
WATER = (70, 140, 220); WATER2 = (120, 185, 240); SKIN = (225, 190, 160)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="Gorilas montaram uma escada viva!",
         body="Pra driblar uma cerca elétrica. Vem ver 6 fatos!"),
    dict(kind="escada", dur=5.0, label="FATO 01 / 06", title="Escada de gorila",
         body="Uma virou plataforma e a irmã subiu nas costas dela até um galho a 4,5 m."),
    dict(kind="dna", dur=5.0, label="FATO 02 / 06", title="Quase nossos irmãos",
         body="Cerca de 98% do DNA dos gorilas é igual ao nosso."),
    dict(kind="prata", dur=5.0, label="FATO 03 / 06", title="Costas prateadas",
         body="Por volta dos 14 anos, os machos ganham pelos brancos nas costas."),
    dict(kind="ninho", dur=5.0, label="FATO 04 / 06", title="Cama nova toda noite",
         body="Antes de escurecer, cada gorila monta sua cama de folhas e galhos."),
    dict(kind="peito", dur=5.0, label="FATO 05 / 06", title="Tambor no peito",
         body="O som é ouvido a mais de 1 km. Quanto maior o gorila, mais grave."),
    dict(kind="bengala", dur=5.0, label="FATO 06 / 06", title="Gorila com bengala",
         body="Em 2004, no Congo, uma gorila mediu a fundura da água com um galho."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual fato te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES

def s(v): return v * S2

def ell(d, cx, cy, rx, ry, fill):
    d.ellipse((s(cx - rx), s(cy - ry), s(cx + rx), s(cy + ry)), fill=fill)

def limb(d, x0, y0, x1, y1, w, col):
    d.line([(s(x0), s(y0)), (s(x1), s(y1))], fill=col, width=int(s(w)))
    ell(d, x0, y0, w / 2, w / 2, col); ell(d, x1, y1, w / 2, w / 2, col)

def ghead(d, x, y, sc, gt, fur=FUR, open_mouth=False, look=0.0):
    """cabeça de gorila de frente (desenho original e simples)."""
    ell(d, x, y - 30 * sc, 58 * sc, 62 * sc, fur)          # crista
    ell(d, x, y, 75 * sc, 68 * sc, fur)
    ell(d, x, y + 14 * sc, 54 * sc, 50 * sc, FACE)          # rosto
    d.rounded_rectangle((s(x - 58 * sc), s(y - 22 * sc), s(x + 58 * sc), s(y - 4 * sc)), radius=s(9 * sc), fill=FUR2)  # sobrancelha
    blink = (gt % 3.7) < 0.12
    for k in (-1, 1):
        ex = x + k * 24 * sc + look * 5 * sc
        if blink:
            d.line([(s(ex - 8 * sc), s(y + 4 * sc)), (s(ex + 8 * sc), s(y + 4 * sc))], fill=(20, 15, 15), width=int(max(2, s(4 * sc))))
        else:
            ell(d, ex, y + 4 * sc, 8 * sc, 8 * sc, (25, 18, 18))
            ell(d, ex + 2.5 * sc, y + 1.5 * sc, 2.6 * sc, 2.6 * sc, (255, 255, 255))
    ell(d, x, y + 26 * sc, 26 * sc, 15 * sc, (70, 62, 74))  # nariz
    for k in (-1, 1): ell(d, x + k * 9 * sc, y + 28 * sc, 5 * sc, 5 * sc, (30, 25, 30))
    if open_mouth:
        ell(d, x, y + 50 * sc, 18 * sc, 12 * sc, (60, 25, 35))
    else:
        d.arc((s(x - 18 * sc), s(y + 36 * sc), s(x + 18 * sc), s(y + 54 * sc)), 20, 160, fill=(40, 30, 35), width=int(max(2, s(4 * sc))))

def gorilla(d, x, y, sc, gt, fur=FUR, fur2=FUR2, arms="down", silver=0.0, open_mouth=False, belly_y=None):
    """gorila de pé/sentado, corpo centrado em (x, y). arms: down | up | chest(fase) | stick."""
    for k in (-1, 1):  # pernas
        limb(d, x + k * 55 * sc, y + 100 * sc, x + k * 75 * sc, y + 185 * sc, 50 * sc, fur2)
        ell(d, x + k * 85 * sc, y + 200 * sc, 38 * sc, 18 * sc, fur2)
    ell(d, x, y + 20 * sc, 125 * sc, 140 * sc, fur)
    if silver > 0:
        col = tuple(int(a + (b - a) * silver) for a, b in zip(fur, SILVER))
        ell(d, x, y - 20 * sc, 95 * sc * (0.5 + 0.5 * silver), 60 * sc, col)
        ell(d, x, y + 25 * sc, 70 * sc, 85 * sc, fur)
    ell(d, x, y + 40 * sc, 70 * sc, 80 * sc, (70, 66, 80))   # peito
    if arms == "down":
        for k in (-1, 1):
            limb(d, x + k * 100 * sc, y - 40 * sc, x + k * 135 * sc, y + 160 * sc, 52 * sc, fur2)
    elif arms == "up":
        for k in (-1, 1):
            limb(d, x + k * 100 * sc, y - 40 * sc, x + k * 170 * sc, y - 190 * sc, 52 * sc, fur2)
    elif arms.startswith("chest"):
        ph = math.sin(gt * 14)
        for k in (-1, 1):
            hit = (ph * k) > 0
            hx = x + k * (30 if hit else 95) * sc
            hy = y + 10 * sc
            limb(d, x + k * 100 * sc, y - 40 * sc, x + k * 160 * sc, y + 40 * sc, 50 * sc, fur2)
            limb(d, x + k * 160 * sc, y + 40 * sc, hx, hy, 46 * sc, fur2)
            ell(d, hx, hy, 30 * sc, 30 * sc, (60, 56, 70))
    elif arms == "stick":
        limb(d, x - 100 * sc, y - 40 * sc, x - 135 * sc, y + 160 * sc, 52 * sc, fur2)
        limb(d, x + 100 * sc, y - 40 * sc, x + 180 * sc, y + 20 * sc, 52 * sc, fur2)
    ghead(d, x, y - 150 * sc, sc, gt, fur, open_mouth=open_mouth)

def gorilla_quad(d, x, y, sc, gt, fur=FUR, fur2=FUR2, face_right=True):
    """gorila de quatro (de lado), costas retas como plataforma; (x, y) = meio das costas."""
    k = 1 if face_right else -1
    for dx in (-95, -55, 60, 100):  # pernas/braços
        limb(d, x + dx * sc * k, y + 40 * sc, x + dx * sc * k + 6 * k, y + 150 * sc, 46 * sc, fur2)
    ell(d, x, y + 40 * sc, 150 * sc, 75 * sc, fur)
    d.rectangle((s(x - 130 * sc), s(y - 20 * sc), s(x + 130 * sc), s(y + 30 * sc)), fill=fur)
    hx = x + 165 * sc * k
    ell(d, hx, y + 25 * sc, 55 * sc, 52 * sc, fur)
    ell(d, hx + 16 * sc * k, y + 38 * sc, 38 * sc, 32 * sc, FACE)
    d.rounded_rectangle((s(hx - 30 * sc), s(y + 4 * sc), s(hx + 44 * sc), s(y + 16 * sc)), radius=s(5 * sc), fill=FUR2)
    ell(d, hx + 22 * sc * k, y + 24 * sc, 6 * sc, 6 * sc, (25, 18, 18))
    ell(d, hx + 40 * sc * k, y + 46 * sc, 6 * sc, 5 * sc, (30, 25, 30))

def leaf(d, cx, cy, r, ang=0.0, col=LEAF):
    pts = []
    for t in range(0, 41):
        a = t / 40 * math.pi
        pts.append((-r + 2 * r * t / 40, math.sin(a) * r * 0.45))
    pts += [(px, -py) for px, py in reversed(pts)]
    ca, sa = math.cos(ang), math.sin(ang)
    d.polygon([(s(cx + px * ca - py * sa), s(cy + px * sa + py * ca)) for px, py in pts], fill=col)

def pill(d, cx, cy, w, h, text, size, bg=YELLOW, fg=DARKT, k=1.0):
    k = min(1, k)
    d.rounded_rectangle((s(cx - w / 2 * k), s(cy - h / 2 * k), s(cx + w / 2 * k), s(cy + h / 2 * k)), radius=s(h / 2 * k), fill=bg)
    if k > 0.6: ctext(d, s(cx), s(cy - size * 0.62 * k), text, s(size * k), fg)

def bolt(d, x, y, sz, col=YELLOW):
    pts = [(0, -1), (0.45, -1), (0.1, -0.1), (0.5, -0.1), (-0.2, 1), (0.05, 0.15), (-0.35, 0.15)]
    d.polygon([(s(x + px * sz), s(y + py * sz)) for px, py in pts], fill=col)

def fence(d, x0, x1, y0, y1, gt):
    for px in range(int(x0), int(x1) + 1, int((x1 - x0) / 3)):
        d.rectangle((s(px - 7), s(y0), s(px + 7), s(y1)), fill=(170, 160, 150))
    for j, yy in enumerate((y0 + 25, y0 + 65, y0 + 105)):
        d.line([(s(x0), s(yy)), (s(x1), s(yy))], fill=(220, 220, 230), width=int(s(5)))
    if (gt * 3) % 1 < 0.5:
        bolt(d, (x0 + x1) / 2, y0 - 50, 40)

def tree(d, x, top, bottom, gt):
    d.rectangle((s(x - 60), s(top), s(x + 60), s(bottom)), fill=BARK)
    for yy in range(int(top) + 40, int(bottom) - 40, 110):
        d.arc((s(x - 45), s(yy), s(x + 45), s(yy + 55)), 200, 340, fill=BARK2, width=int(s(6)))

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "escada"):
        # árvore com cerca elétrica no tronco, pedra, uma gorila de quatro e a outra em pé nas costas dela
        tree(d, 820, 60, 960, gt)
        d.line([(s(820), s(380)), (s(400), s(340))], fill=BARK, width=int(s(34)))
        for i, lx in enumerate(range(410, 820, 70)):
            ell(d, lx, 315 + (i % 2) * 20 + i * 3, 42, 24, LEAF if i % 2 else LEAF2)
        fence(d, 700, 940, 700, 960, gt)
        d.rectangle((0, s(960), s(1080), s(1180)), fill=(95, 140, 70))
        d.polygon([(s(180), s(960)), (s(250), s(820)), (s(520), s(800)), (s(590), s(960))], fill=ROCK)
        d.polygon([(s(250), s(820)), (s(520), s(800)), (s(470), s(850)), (s(290), s(860))], fill=ROCK2)
        p = ease_out(min(1, max(0, (u - 0.1) / 0.5)))
        gorilla_quad(d, 370, 680, 0.9, gt, face_right=False)
        # gorila em pé nas costas (pés sobre as costas), braços pra cima alcançando o galho
        gorilla(d, 380, 520 - 12 * p, 0.75, gt, arms="up" if p > 0.4 else "down")
        if kind == "escada":
            # régua de altura
            d.line([(s(130), s(960)), (s(130), s(170))], fill=YELLOW, width=int(s(10)))
            d.line([(s(100), s(170)), (s(160), s(170))], fill=YELLOW, width=int(s(10)))
            k = ease_back((u - 0.55) / 0.3)
            if k > 0: pill(d, 560, 985, 420, 100, "4,5 METROS", 62, bg=RED, fg=WHITE, k=k)
        else:
            k = ease_back((u - 0.2) / 0.3)
            if k > 0: pill(d, 540, 985, 560, 100, "ESCADA VIVA!", 64, bg=RED, fg=WHITE, k=k)
            paste_crow(img, s(960), s(560) + bob, s(200), gt, angle=tilt, flip=True)
            for i, (sx, sy, r) in enumerate([(150, 110, 24), (1000, 60, 18), (330, 60, 16)]):
                kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
                star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))
    elif kind == "outro":
        gorilla(d, 400, 560, 1.25, gt, arms="up")
        paste_crow(img, s(880), s(380) + bob, s(280), gt, angle=tilt, flip=True)
        for i, (sx, sy, r) in enumerate([(150, 110, 24), (980, 90, 18), (720, 60, 16)]):
            kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
            star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))
    elif kind == "dna":
        # pessoa genérica (silhueta simples) + gorila + hélice de DNA no meio
        px, py = 220, 520
        ell(d, px, py - 230, 55, 60, SKIN)
        d.rounded_rectangle((s(px - 75), s(py - 160), s(px + 75), s(py + 120)), radius=s(40), fill=(90, 150, 230))
        for k in (-1, 1):
            limb(d, px + k * 40, py + 110, px + k * 50, py + 300, 44, (60, 70, 120))
            limb(d, px + k * 80, py - 130, px + k * 105, py + 70, 36, SKIN)
        gorilla(d, 860, 540, 0.95, gt)
        p = min(1, max(0, (u - 0.05) / 0.6))
        n = 22
        for i in range(n):
            if i / n > p: break
            yy = 220 + i * 30
            a = i * 0.55 + gt * 2
            x1, x2 = 540 + 80 * math.sin(a), 540 - 80 * math.sin(a)
            d.line([(s(x1), s(yy)), (s(x2), s(yy))], fill=(255, 255, 255, 120), width=int(s(5)))
            ell(d, x1, yy, 12, 12, YELLOW); ell(d, x2, yy, 12, 12, (140, 200, 255))
        k = ease_back((u - 0.55) / 0.3)
        if k > 0: pill(d, 540, 975, 360, 120, "98%", 90, bg=RED, fg=WHITE, k=k)
        paste_crow(img, s(540), s(130) + bob, s(150), gt, angle=tilt * 0.5)
    elif kind == "prata":
        p = min(1, max(0, (u - 0.1) / 0.55))
        gorilla(d, 430, 560, 1.25, gt, silver=ease_out(p))
        # contador de idade
        d.ellipse((s(760), s(230), s(1040), s(510)), fill=(255, 255, 255, 40), outline=(255, 255, 255, 200), width=int(s(8)))
        ctext(d, s(900), s(270), f"{int(14 * ease_out(p))}", s(140), WHITE)
        ctext(d, s(900), s(440), "ANOS", s(50), YELLOW)
        k = ease_back((u - 0.6) / 0.3)
        if k > 0: pill(d, 540, 985, 600, 100, "COSTAS PRATEADAS", 56, bg=RED, fg=WHITE, k=k)
        paste_crow(img, s(920), s(760) + bob, s(190), gt, angle=tilt * 0.5, flip=True)
    elif kind == "ninho":
        # céu de entardecer -> noite, lua, gorila deitado num ninho de folhas
        ell(d, 860, 200, 80, 80, (250, 240, 200))
        rnd = random.Random(4)
        for i in range(10):
            star(d, s(rnd.uniform(80, 1000)), s(rnd.uniform(60, 400)), s(10 + 6 * math.sin(gt * 3 + i)), (255, 240, 180, 200))
        d.rectangle((0, s(900), s(1080), s(1180)), fill=(70, 110, 60))
        p = min(1, max(0, (u - 0.05) / 0.5))
        # ninho: folhas aparecendo em volta
        nl = int(26 * p)
        for i in range(nl):
            a = math.pi * (i / 25)
            lx = 500 - 330 * math.cos(a); ly = 820 + 70 * math.sin(a) - 20
            leaf(d, lx, ly, 70, ang=a + 1.2, col=LEAF if i % 2 else LEAF2)
        ell(d, 500, 860, 360, 80, BARK2)
        for i in range(8):
            d.line([(s(170 + i * 85), s(820)), (s(230 + i * 85), s(900))], fill=BARK, width=int(s(12)))
        # gorila deitado: corpo + cabeça de olhos fechados
        ell(d, 470, 760, 230, 95, FUR)
        ell(d, 470, 780, 140, 60, (70, 66, 80))
        hx, hy = 700, 720
        ell(d, hx, hy, 72, 66, FUR); ell(d, hx, hy + 14, 52, 46, FACE)
        d.rounded_rectangle((s(hx - 55), s(hy - 20), s(hx + 55), s(hy - 4)), radius=s(8), fill=FUR2)
        for k in (-1, 1):
            d.arc((s(hx + k * 24 - 10), s(hy), s(hx + k * 24 + 10), s(hy + 14)), 0, 180, fill=(25, 18, 18), width=int(s(4)))
        ell(d, hx, hy + 26, 24, 14, (70, 62, 74))
        zz = (gt * 0.8) % 1
        ctext(d, s(800 + 60 * zz), s(560 - 120 * zz), "Z", s(70), (255, 255, 255, int(255 * (1 - zz))))
        k = ease_back((u - 0.55) / 0.3)
        if k > 0: pill(d, 540, 985, 560, 100, "CAMA DE FOLHAS", 60, bg=RED, fg=WHITE, k=k)
        paste_crow(img, s(160), s(460) + bob, s(170), gt, angle=tilt * 0.5)
    elif kind == "peito":
        gorilla(d, 380, 600, 1.15, gt, arms="chest", open_mouth=True)
        for i in range(4):
            rr = ((gt * 260 + i * 110) % 440)
            al = int(max(0, 230 - rr * 0.5))
            d.arc((s(380 - 120 - rr), s(560 - 120 - rr), s(380 + 120 + rr), s(560 + 120 + rr)), -50, 50,
                  fill=(255, 209, 102, al), width=int(s(10)))
        k = ease_back((u - 0.4) / 0.3)
        if k > 0: pill(d, 860, 330, 340, 120, "+1 KM", 80, bg=RED, fg=WHITE, k=k)
        k2 = ease_back((u - 0.6) / 0.3)
        if k2 > 0: pill(d, 540, 985, 640, 100, "MAIOR = MAIS GRAVE", 54, k=k2)
        paste_crow(img, s(900), s(700) + bob, s(190), gt, angle=tilt * 0.5, flip=True)
    elif kind == "bengala":
        p = ease_out(min(1, max(0, (u - 0.05) / 0.5)))
        gx = 300 + 60 * p
        gorilla(d, gx, 560, 0.95, gt, arms="stick")
        d.rectangle((0, s(700), s(1080), s(1180)), fill=WATER)
        for j in range(4):
            yy = 740 + j * 110
            pts = [(s(x), s(yy + math.sin(x / 70 + gt * 2 + j) * 12)) for x in range(0, 1081, 20)]
            d.line(pts, fill=WATER2, width=int(s(8)))
        sx = gx + 185; sy0 = 520
        dip = 20 * math.sin(gt * 2)
        d.line([(s(sx), s(sy0)), (s(sx + 30), s(1020 + dip))], fill=BARK, width=int(s(16)))
        # marcas de profundidade
        for m in range(3):
            yy = 780 + m * 80
            d.line([(s(sx + 45), s(yy)), (s(sx + 90), s(yy))], fill=YELLOW, width=int(s(8)))
        ctext(d, s(sx + 190), s(830), "?", s(120), YELLOW)
        k = ease_back((u - 0.55) / 0.3)
        if k > 0: pill(d, 540, 200, 560, 110, "1ª VEZ: 2004", 66, bg=RED, fg=WHITE, k=k)
        paste_crow(img, s(930), s(420) + bob, s(180), gt, angle=tilt * 0.5, flip=True)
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
            lt = SCENES[i]["dur"] * 0.85
            ims.append(L.frame_at(SCENES[i], L.build_text(SCENES[i]), lt, st[i] + lt).resize((540, 960)))
        sh = Image.new("RGB", (540 * 4, 960 * 2)); [sh.paste(im, ((k % 4) * 540, (k // 4) * 960)) for k, im in enumerate(ims)]
        sh.save("outc/sheet.jpg", quality=88)
    else:
        only = [int(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else range(len(SCENES))
        for i in only: C.render_scene(i, st[i])
