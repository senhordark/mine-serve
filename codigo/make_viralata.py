"""Vira-lata (PetCenso 2026: SRD lidera pelo 10º ano) — 04/12/2026, baseado em make_guepardo.py (mesmo corvo, fundo roxo, 6 fatos)."""
import math, sys, os, random
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp

RED = (240, 80, 70); DARKT = (40, 30, 70); GREEN = (110, 200, 120)
CARA = (214, 150, 80); CARA2 = (186, 120, 58); CREAM = (250, 225, 185); NOSE = (45, 32, 28)
GRASS = (120, 170, 90); CATG = (150, 150, 160); CANB = (150, 170, 185); CAND = (110, 130, 145)
NOTE = (170, 210, 190); NOTE2 = (110, 170, 150)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="O vira-lata é campeão de novo!",
         body="Saiu o PetCenso 2026. Vem ver 6 fatos sobre ele!"),
    dict(kind="censo", dur=5.0, label="FATO 01 / 06", title="63% dos pets",
         body="Os vira-latas lideram o censo pelo 10º ano seguido."),
    dict(kind="gatos", dur=5.0, label="FATO 02 / 06", title="Gatos: 94% sem raça",
         body="E nos cães o vira-lata (46%) deixa a 2ª colocada (16,5%) bem para trás."),
    dict(kind="lata", dur=5.0, label="FATO 03 / 06", title="De onde vem o nome?",
         body="De cães que viravam latas de lixo atrás de comida."),
    dict(kind="nota", dur=5.0, label="FATO 04 / 06", title="Quase na nota de R$ 200",
         body="Em 2020, uma petição pelo caramelo passou de 50 mil assinaturas em 1 semana."),
    dict(kind="comport", dur=5.0, label="FATO 05 / 06", title="Raça não é destino",
         body="Estudo com mais de 18 mil cães: a raça explica só 9% do comportamento."),
    dict(kind="saude", dur=5.0, label="FATO 06 / 06", title="Ponto pro vira-lata",
         body="De 24 doenças hereditárias, 10 eram mais comuns nos cães de raça. Nos vira-latas, 1."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual fato te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES

def s(v): return v * S2

def dog(d, x, y, Lg, gt, flip=False, run=0.0, col=CARA, col2=CARA2, sniff=False):
    """vira-lata caramelo de lado, desenho original; x,y = centro do corpo; Lg ~ comprimento."""
    k = -1 if flip else 1
    u = Lg / 400.0
    P = lambda dx, dy: (s(x + k * dx * u), s(y + dy * u))
    def E_(cx, cy, rx, ry, fill):
        a, b = P(cx - rx, cy - ry), P(cx + rx, cy + ry)
        d.ellipse((min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1])), fill=fill)
    ph = gt * 10
    # cauda curvada para cima, abanando
    wag = math.sin(gt * (14 if not run else 6)) * 18
    pts = [(-150 - 40 * t - wag * t * t, -20 - 110 * t + 30 * t * t) for t in [i / 9 for i in range(10)]]
    for i, (px, py) in enumerate(pts):
        r = 16 - 6 * i / 9
        E_(px, py, r, r, col)
    E_(pts[-1][0], pts[-1][1], 10, 10, CREAM)
    # patas
    for lx, off, c in [(-120, 0.0, col2), (-85, 2.2, col), (95, 1.1, col2), (130, 3.3, col)]:
        a = math.sin(ph + off) * 0.6 * run
        L1 = 120 * u
        x0, y0 = s(x + k * lx * u), s(y + 20 * u)
        x1 = x0 + k * s(math.sin(a) * L1); y1 = y0 + s(math.cos(a) * L1)
        d.line([(x0, y0), (x1, y1)], fill=c, width=int(s(30 * u)))
        d.ellipse((x1 - s(18 * u), y1 - s(10 * u), x1 + s(20 * u), y1 + s(12 * u)), fill=CREAM)
    # corpo
    E_(0, 0, 175, 62, col)
    E_(20, 30, 130, 30, CREAM)
    # pescoço e cabeça
    hy = 40 if sniff else -80
    hx = 175 if sniff else 165
    E_(130, -20 + (30 if sniff else 0), 60, 62, col)
    E_(hx, hy, 62, 56, col)
    E_(hx + 62, hy + 18, 42, 28, CREAM)          # focinho
    E_(hx + 98, hy + 8, 13, 11, NOSE)             # nariz
    d.line([P(hx + 70, hy + 34), P(hx + 92, hy + 30)], fill=NOSE, width=int(s(5 * u)))
    blink = (gt % 3.1) < 0.12
    ex, ey = hx + 22, hy - 14
    if blink:
        d.line([P(ex - 9, ey), P(ex + 9, ey)], fill=NOSE, width=int(s(5 * u)))
    else:
        E_(ex, ey, 10, 11, NOSE); E_(ex + 3, ey - 4, 3.5, 3.5, WHITE)
    # orelha caída (a cara de vira-lata)
    ea = math.sin(gt * 3) * 6
    d.polygon([P(hx - 30, hy - 40), P(hx + 10, hy - 52), P(hx - 10 + ea, hy + 20), P(hx - 40 + ea, hy + 8)], fill=col2)
    if run:
        E_(hx + 78, hy + 52, 11, 16, (240, 110, 120))   # língua de fora

def dog_face(d, cx, cy, R, gt, col=CARA):
    """rosto de frente, original."""
    ea = math.sin(gt * 3) * 0.05
    for ex in (-1, 1):
        d.polygon([(s(cx + ex * R * 0.55), s(cy - R * 0.75)), (s(cx + ex * R * 0.95), s(cy - R * 0.55)),
                   (s(cx + ex * R * (0.95 + ea)), s(cy + R * 0.15)), (s(cx + ex * R * 0.7), s(cy + R * 0.1))], fill=CARA2)
    d.ellipse((s(cx - R * 0.75), s(cy - R * 0.85), s(cx + R * 0.75), s(cy + R * 0.7)), fill=col)
    d.ellipse((s(cx - R * 0.42), s(cy - R * 0.05), s(cx + R * 0.42), s(cy + R * 0.62)), fill=CREAM)
    blink = (gt % 3.3) < 0.12
    for ex in (-1, 1):
        x0, y0 = cx + ex * R * 0.3, cy - R * 0.25
        if blink:
            d.line([(s(x0 - R * 0.1), s(y0)), (s(x0 + R * 0.1), s(y0))], fill=NOSE, width=int(s(6)))
        else:
            d.ellipse((s(x0 - R * 0.1), s(y0 - R * 0.11), s(x0 + R * 0.1), s(y0 + R * 0.11)), fill=NOSE)
            d.ellipse((s(x0 + R * 0.01), s(y0 - R * 0.08), s(x0 + R * 0.05), s(y0 - R * 0.04)), fill=WHITE)
    d.ellipse((s(cx - R * 0.14), s(cy + R * 0.08), s(cx + R * 0.14), s(cy + R * 0.25)), fill=NOSE)
    d.line([(s(cx), s(cy + R * 0.25)), (s(cx), s(cy + R * 0.38))], fill=NOSE, width=int(s(4)))
    d.arc((s(cx - R * 0.2), s(cy + R * 0.25), s(cx), s(cy + R * 0.45)), 0, 180, fill=NOSE, width=int(s(4)))
    d.arc((s(cx), s(cy + R * 0.25), s(cx + R * 0.2), s(cy + R * 0.45)), 0, 180, fill=NOSE, width=int(s(4)))
    tl = 0.5 + 0.5 * abs(math.sin(gt * 5))
    d.ellipse((s(cx - R * 0.09), s(cy + R * 0.4), s(cx + R * 0.09), s(cy + R * (0.45 + 0.18 * tl))), fill=(240, 110, 120))

def cat_face(d, cx, cy, R, gt, col=CATG):
    for ex in (-1, 1):
        d.polygon([(s(cx + ex * R * 0.2), s(cy - R * 0.6)), (s(cx + ex * R * 0.75), s(cy - R * 1.05)), (s(cx + ex * R * 0.72), s(cy - R * 0.25))], fill=col)
    d.ellipse((s(cx - R * 0.8), s(cy - R * 0.75), s(cx + R * 0.8), s(cy + R * 0.65)), fill=col)
    for i in range(3):
        d.line([(s(cx - R * 0.15 + i * R * 0.15), s(cy - R * 0.72)), (s(cx - R * 0.15 + i * R * 0.15), s(cy - R * 0.5))], fill=(110, 110, 120), width=int(s(8)))
    blink = (gt % 2.9) < 0.12
    for ex in (-1, 1):
        x0, y0 = cx + ex * R * 0.32, cy - R * 0.15
        if blink:
            d.line([(s(x0 - R * 0.12), s(y0)), (s(x0 + R * 0.12), s(y0))], fill=NOSE, width=int(s(6)))
        else:
            d.ellipse((s(x0 - R * 0.14), s(y0 - R * 0.12), s(x0 + R * 0.14), s(y0 + R * 0.12)), fill=(190, 220, 110))
            d.ellipse((s(x0 - R * 0.04), s(y0 - R * 0.11), s(x0 + R * 0.04), s(y0 + R * 0.11)), fill=NOSE)
    d.polygon([(s(cx - R * 0.08), s(cy + R * 0.1)), (s(cx + R * 0.08), s(cy + R * 0.1)), (s(cx), s(cy + R * 0.2))], fill=(240, 130, 150))
    for ex in (-1, 1):
        for j in (-1, 0, 1):
            d.line([(s(cx + ex * R * 0.2), s(cy + R * 0.22)), (s(cx + ex * R * 0.85), s(cy + R * (0.18 + 0.1 * j)))], fill=(235, 235, 240), width=int(s(3)))

def pill(d, cx, cy, w, h, text, size, bg=YELLOW, fg=DARKT, k=1.0):
    k = min(1, k)
    d.rounded_rectangle((s(cx - w / 2 * k), s(cy - h / 2 * k), s(cx + w / 2 * k), s(cy + h / 2 * k)), radius=s(h / 2 * k), fill=bg)
    if k > 0.6: ctext(d, s(cx), s(cy - size * 0.62 * k), text, s(size * k), fg)

def ground(d, gt):
    d.chord((s(-200), s(840), s(1280), s(1320)), 180, 360, fill=GRASS + (200,))

def trash_can(d, x, y, sc, ang=0.0):
    """lata de lixo, pode estar tombada (ang em graus)."""
    img = Image.new("RGBA", (int(s(260 * sc)), int(s(300 * sc))), (0, 0, 0, 0)); dd = ImageDraw.Draw(img)
    w_, h_ = img.size
    dd.rounded_rectangle((w_ * 0.1, h_ * 0.15, w_ * 0.9, h_ * 0.98), radius=int(w_ * 0.06), fill=CANB)
    for i in range(4):
        xx = w_ * (0.22 + i * 0.19)
        dd.line([(xx, h_ * 0.22), (xx, h_ * 0.92)], fill=CAND, width=int(w_ * 0.04))
    dd.rounded_rectangle((w_ * 0.04, h_ * 0.07, w_ * 0.96, h_ * 0.17), radius=int(w_ * 0.04), fill=CAND)
    dd.rounded_rectangle((w_ * 0.42, h_ * 0.0, w_ * 0.58, h_ * 0.08), radius=int(w_ * 0.03), fill=CAND)
    img = img.rotate(ang, expand=True, resample=Image.BICUBIC)
    return img, (int(s(x) - img.width / 2), int(s(y) - img.height / 2))

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        ground(d, gt)
        if kind == "hook":
            dog(d, 420, 660 + math.sin(gt * 10) * 10, 380, gt, run=1.0)
            k = ease_back((u - 0.2) / 0.3)
            if k > 0: pill(d, 340, 200, 560, 110, "PETCENSO 2026", 56, bg=RED, fg=WHITE, k=k)
            paste_crow(img, s(900), s(330) + bob, s(240), gt, angle=tilt, flip=True)
        else:
            dog_face(d, 400, 620, 260, gt)
            paste_crow(img, s(880), s(400) + bob, s(280), gt, angle=tilt, flip=True)
        for i, (sx, sy, r) in enumerate([(150, 110, 24), (980, 110, 18), (620, 70, 16)]):
            kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
            star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))
    elif kind == "censo":
        # pizza: 63% vira-lata
        cx, cy, r = 540, 420, 250
        p = ease_out(min(1, max(0, (u - 0.05) / 0.5)))
        d.ellipse((s(cx - r - 12), s(cy - r - 12), s(cx + r + 12), s(cy + r + 12)), fill=WHITE)
        d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), fill=(90, 70, 150))
        if p > 0.01:
            d.pieslice((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), -90, -90 + 360 * 0.63 * p, fill=CARA)
        ctext(d, s(cx), s(cy - 90), f"{int(63 * p)}%", s(150), WHITE)
        ctext(d, s(cx), s(cy + 70), "vira-latas", s(50), WHITE)
        dog(d, 300, 830, 260, gt)
        k = ease_back((u - 0.5) / 0.3)
        if k > 0: pill(d, 760, 830, 360, 110, "10º ANO", 64, bg=RED, fg=WHITE, k=k)
        paste_crow(img, s(140), s(160) + bob, s(150), gt, angle=tilt * 0.5)
    elif kind == "gatos":
        cat_face(d, 300, 330, 190, gt)
        k = ease_back((u - 0.15) / 0.3)
        if k > 0: pill(d, 760, 330, 340, 130, "94%", 90, k=k)
        # barras dos cães
        p = ease_out(min(1, max(0, (u - 0.35) / 0.45)))
        bars = [("Vira-lata", 46.3, CARA), ("2ª raça", 16.5, (150, 140, 200))]
        for i, (nm, v, c) in enumerate(bars):
            y0 = 640 + i * 150
            ctext(d, s(200), s(y0 - 10), nm, s(44), WHITE)
            d.rounded_rectangle((s(330), s(y0 - 35), s(330 + 600), s(y0 + 35)), radius=s(35), fill=(255, 255, 255, 40))
            wv = 600 * v / 50 * p
            if wv > 70: d.rounded_rectangle((s(330), s(y0 - 35), s(330 + wv), s(y0 + 35)), radius=s(35), fill=c)
            if p > 0.5: ctext(d, s(330 + wv + 80 if wv < 480 else 330 + wv - 90), s(y0 - 26), f"{v:.1f}%".replace(".", ",").replace(",0%", "%"), s(44), WHITE)
        paste_crow(img, s(940), s(980) + bob, s(130), gt, angle=tilt * 0.5, flip=True)
    elif kind == "lata":
        ground(d, gt)
        ang = 0 if u < 0.35 else min(80, (u - 0.35) / 0.15 * 80)
        can, pos = trash_can(d, 700, 720 if ang < 40 else 760, 1.3, ang)
        img.alpha_composite(can, pos)
        if ang >= 80:
            rnd = random.Random(4)
            for i in range(6):
                ox, oy = 520 - i * 40 + rnd.uniform(-20, 20), 820 + rnd.uniform(-10, 20)
                d.ellipse((s(ox - 22), s(oy - 14), s(ox + 22), s(oy + 14)), fill=[(240, 200, 90), (200, 120, 90), (230, 230, 230)][i % 3])
        dog(d, 300, 700, 300, gt, sniff=ang >= 60)
        k = ease_back((u - 0.55) / 0.3)
        if k > 0: pill(d, 540, 180, 520, 110, "VIRA + LATA", 64, bg=RED, fg=WHITE, k=k)
        paste_crow(img, s(930), s(330) + bob, s(140), gt, angle=tilt * 0.5, flip=True)
    elif kind == "nota":
        # cédula genérica (desenho simples, não é reprodução da nota real)
        k0 = ease_out(min(1, lt / 0.5))
        x0, y0, x1, y1 = 140, 230, 940, 620
        d.rounded_rectangle((s(x0), s(y0), s(x1), s(y1)), radius=s(30), fill=NOTE)
        d.rounded_rectangle((s(x0 + 20), s(y0 + 20), s(x1 - 20), s(y1 - 20)), radius=s(22), outline=NOTE2, width=int(s(8)))
        ctext(d, s(x0 + 130), s(y0 + 40), "200", s(90), NOTE2)
        ctext(d, s(x0 + 130), s(y1 - 140), "200", s(90), NOTE2)
        d.ellipse((s(560), s(270), s(880), s(590)), fill=(200, 230, 215))
        dog_face(d, 720, 440, 120 * k0, gt)
        # assinaturas subindo
        p = ease_out(min(1, max(0, (u - 0.3) / 0.5)))
        for i in range(5):
            yy = 900 - i * 34
            if p * 5 > i:
                d.rounded_rectangle((s(250), s(yy), s(830), s(yy + 22)), radius=s(10), fill=(255, 255, 255, 200))
                d.line([(s(280), s(yy + 11)), (s(360), s(yy + 4)), (s(420), s(yy + 16))], fill=(60, 60, 140), width=int(s(4)))
        k = ease_back((u - 0.45) / 0.3)
        if k > 0: pill(d, 540, 1000, 720, 100, "+50 MIL ASSINATURAS", 52, bg=RED, fg=WHITE, k=k)
        paste_crow(img, s(940), s(800) + bob, s(130), gt, angle=tilt * 0.5, flip=True)
    elif kind == "comport":
        cx, cy, r = 360, 420, 230
        p = ease_out(min(1, max(0, (u - 0.1) / 0.45)))
        d.ellipse((s(cx - r - 12), s(cy - r - 12), s(cx + r + 12), s(cy + r + 12)), fill=WHITE)
        d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), fill=(90, 70, 150))
        if p > 0.01:
            d.pieslice((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), -90, -90 + 360 * 0.09 * p, fill=YELLOW)
        ctext(d, s(cx), s(cy - 80), f"{int(9 * p)}%", s(150), WHITE)
        ctext(d, s(cx), s(cy + 70), "raça", s(50), YELLOW)
        # DNA
        for i in range(16):
            yy = 200 + i * 30; ph = gt * 2 + i * 0.5
            xa, xb = 830 + math.sin(ph) * 80, 830 - math.sin(ph) * 80
            d.line([(s(xa), s(yy)), (s(xb), s(yy))], fill=(255, 255, 255, 120), width=int(s(5)))
            d.ellipse((s(xa - 12), s(yy - 12), s(xa + 12), s(yy + 12)), fill=CARA)
            d.ellipse((s(xb - 12), s(yy - 12), s(xb + 12), s(yy + 12)), fill=(150, 200, 255))
        k = ease_back((u - 0.45) / 0.3)
        if k > 0: pill(d, 540, 790, 640, 100, "CADA CÃO É ÚNICO", 56, bg=RED, fg=WHITE, k=k)
        dog(d, 360, 980, 200, gt)
        paste_crow(img, s(860), s(960) + bob, s(140), gt, angle=tilt * 0.5, flip=True)
    elif kind == "saude":
        p = ease_out(min(1, max(0, (u - 0.1) / 0.45)))
        base = 820
        cols = [("de raça", 10, (150, 140, 200), 300), ("vira-lata", 1, CARA, 780)]
        for nm, v, c, x in cols:
            hgt = 52 * v * p
            d.rounded_rectangle((s(x - 110), s(base - max(20, hgt)), s(x + 110), s(base)), radius=s(20), fill=c)
            ctext(d, s(x), s(base - max(20, hgt) - 130), str(int(round(v * p))) if p > 0.05 else "0", s(110), WHITE)
            ctext(d, s(x), s(base + 20), nm, s(50), WHITE)
        dog_face(d, 780, 560, 90, gt)
        k = ease_back((u - 0.5) / 0.3)
        if k > 0: pill(d, 540, 1000, 560, 100, "DE 24 DOENÇAS", 58, k=k)
        paste_crow(img, s(560), s(170) + bob, s(140), gt, angle=tilt * 0.5)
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
