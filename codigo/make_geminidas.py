"""Chuva de meteoros Gemínidas (30/11/2026) — baseado em make_venus.py (mesmo corvo, fundo roxo, 6 fatos)."""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, sun, thermo, lerp

RED = (240, 80, 70); ORANGE = (255, 150, 60); DARKT = (40, 30, 70)
ROCK = (120, 110, 130); ROCK2 = (90, 80, 100); NIGHT = (25, 18, 60)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="Gemínidas: 6 fatos!",
         body="Uma das melhores chuvas de meteoros do ano chega em dezembro."),
    dict(kind="asteroide", dur=5.0, label="FATO 01 / 06", title="Vem de um asteroide",
         body="Quase todas vêm de cometas. Esta vem do asteroide 3200 Phaethon."),
    dict(kind="taxa", dur=5.0, label="FATO 02 / 06", title="Até 120 meteoros por hora",
         body="No auge, com céu perfeito e bem escuro."),
    dict(kind="veloc", dur=5.0, label="FATO 03 / 06", title="Mais de 100 mil km/h",
         body="Cerca de 35 km por segundo: cruzaria o Brasil em uns 2 minutos."),
    dict(kind="quente", dur=5.0, label="FATO 04 / 06", title="Um asteroide que torra",
         body="Ele chega tão perto do Sol que a superfície passa de 700 °C."),
    dict(kind="mito", dur=5.0, label="FATO 05 / 06", title="Nome de mito grego",
         body="Faetonte, filho do deus Sol, perdeu o controle da carruagem do pai."),
    dict(kind="pico", dur=5.0, label="FATO 06 / 06", title="Pico: 13 para 14 de dezembro",
         body="Lua fina se põe cedo. Melhor horário: depois da meia-noite."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual fato te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES

def s(v): return v * S2

def pill(d, cx, cy, w, h, text, size, bg=YELLOW, fg=DARKT, k=1.0):
    k = min(1, k)
    d.rounded_rectangle((s(cx - w / 2 * k), s(cy - h / 2 * k), s(cx + w / 2 * k), s(cy + h / 2 * k)), radius=s(h / 2 * k), fill=bg)
    if k > 0.6: ctext(d, s(cx), s(cy - size * 0.62 * k), text, s(size * k), fg)

def meteor(d, x, y, ang, ln, a=1.0, w=10):
    """cabeça em (x,y), cauda para trás no ângulo ang (graus)."""
    dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    n = 8
    for k in range(n):
        f0, f1 = k / n, (k + 1) / n
        al = int(255 * a * (1 - f0) ** 1.5)
        d.line([(s(x - dx * ln * f0), s(y - dy * ln * f0)), (s(x - dx * ln * f1), s(y - dy * ln * f1))],
               fill=(255, 245, 200, al), width=int(s(max(2, w * (1 - f0)))))
    r = w * 0.9
    d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=(255, 255, 240, int(255 * a)))

def shower(d, gt, rx, ry, n=10, speed=0.9, spread=1.0, box=(40, 60, 1040, 1000)):
    """meteoros saindo de um ponto radiante (rx, ry)."""
    for i in range(n):
        ang = (i * 137.5) % 360
        p = (gt * speed + i * 0.37) % 1
        if p > 0.55: continue
        q = p / 0.55
        dist = (120 + 380 * q) * spread
        x, y = rx + math.cos(math.radians(ang)) * dist, ry + math.sin(math.radians(ang)) * dist
        if not (box[0] < x < box[2] and box[1] < y < box[3]): continue
        meteor(d, x, y, ang, 90 + 120 * q, a=math.sin(q * math.pi), w=8)

def night(d, x0=40, y0=160, x1=1040, y1=1000, r=40):
    d.rounded_rectangle((s(x0), s(y0), s(x1), s(y1)), radius=s(r), fill=NIGHT + (220,))
    for i in range(40):
        sx = x0 + 20 + (i * 211) % (x1 - x0 - 40); sy = y0 + 20 + (i * 97) % (y1 - y0 - 40)
        rr = 2 + (i % 3)
        d.ellipse((s(sx - rr), s(sy - rr), s(sx + rr), s(sy + rr)), fill=(255, 255, 255, 120 + (i % 4) * 30))

def rock(d, cx, cy, r, gt, rot=0.0):
    pts = []
    for k in range(11):
        a = k * 2 * math.pi / 11 + rot
        rr = r * (0.78 + 0.22 * math.sin(k * 2.3 + 1))
        pts.append((s(cx + math.cos(a) * rr), s(cy + math.sin(a) * rr * 0.85)))
    d.polygon(pts, fill=ROCK)
    for (mx, my, mr) in [(-0.3, -0.2, 0.18), (0.25, 0.15, 0.14), (0.05, -0.4, 0.1), (-0.1, 0.35, 0.12)]:
        d.ellipse((s(cx + (mx - mr) * r), s(cy + (my - mr) * r), s(cx + (mx + mr) * r), s(cy + (my + mr) * r)), fill=ROCK2)

def comet(d, cx, cy, r):
    for k in range(10):
        f = k / 10
        d.ellipse((s(cx + 40 + f * 260 - r * (1 - f)), s(cy - r * (1 - f * 0.6) - f * 30), s(cx + 40 + f * 260 + r * (1 - f)), s(cy + r * (1 - f * 0.6) - f * 30)),
                  fill=(150, 220, 255, int(120 * (1 - f))))
    d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), fill=(210, 240, 255))

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        night(d)
        shower(d, gt, 700, 260, n=14, speed=0.7)
        d.polygon([(s(40), s(860)), (s(300), s(760)), (s(620), s(830)), (s(1040), s(740)), (s(1040), s(960)),
                   (s(1000), s(1000)), (s(80), s(1000)), (s(40), s(960))], fill=(20, 12, 45))
        paste_crow(img, s(300), s(690) + bob, s(560), gt, angle=tilt)
    elif kind == "asteroide":
        night(d)
        # esquerda: asteroide com rastro de poeira; direita: cometa riscado
        for k in range(12):
            p = (gt * 0.4 + k * 0.083) % 1
            px, py = 330 + 260 * p, 380 - 120 * p
            rr = 10 * (1 - p) + 3
            d.ellipse((s(px - rr), s(py - rr), s(px + rr), s(py + rr)), fill=(220, 210, 190, int(200 * (1 - p))))
        rock(d, 300, 400, 150, gt, rot=gt * 0.2)
        k1 = ease_back((u - 0.1) / 0.3)
        if k1 > 0: pill(d, 300, 640, 420, 110, "ASTEROIDE", 64, k=k1)
        comet(d, 720, 260, 50)
        k2 = ease_out((u - 0.35) / 0.25)
        if k2 > 0:
            d.line([(s(650), s(180)), (s(650 + 360 * k2), s(180 + 160 * k2))], fill=RED, width=int(s(22)))
            d.line([(s(1010), s(180)), (s(1010 - 360 * k2), s(180 + 160 * k2))], fill=RED, width=int(s(22)))
        k3 = ease_back((u - 0.45) / 0.3)
        if k3 > 0: pill(d, 820, 430, 330, 100, "COMETA", 60, bg=(245, 240, 255), k=k3)
        paste_crow(img, s(820), s(800) + bob, s(330), gt, angle=tilt * 0.5, flip=True)
    elif kind == "taxa":
        night(d)
        shower(d, gt, 540, 150, n=18, speed=1.2, spread=1.3)
        cnt = int(120 * ease_out(min(1, u / 0.75)))
        d.rounded_rectangle((s(250), s(360), s(830), s(640)), radius=s(40), fill=(255, 255, 255, 235))
        ctext(d, s(540), s(370), str(cnt), s(180), DARKT)
        ctext(d, s(540), s(575), "meteoros / hora", s(44), (110, 90, 160))
        paste_crow(img, s(250), s(830) + bob, s(320), gt, angle=tilt * 0.5)
    elif kind == "veloc":
        night(d)
        # mapa simplificado do Brasil (forma livre) com meteoro cruzando
        br = [(300, 360), (400, 330), (470, 350), (520, 320), (580, 360), (640, 380), (700, 420), (790, 450), (840, 500),
              (820, 560), (760, 630), (720, 710), (660, 790), (600, 830), (540, 910), (500, 950), (470, 890), (440, 820),
              (470, 760), (420, 710), (380, 650), (330, 620), (260, 590), (230, 530), (280, 500), (270, 430)]
        d.polygon([(s(x), s(y)) for x, y in br], fill=(80, 190, 120, 200))
        p = (gt * 0.55) % 1
        mx, my = -100 + 1300 * p, 380 + 500 * p
        meteor(d, mx, my, math.degrees(math.atan2(500, 1300)), 420, a=1.0, w=16)
        k = ease_back((u - 0.2) / 0.3)
        if k > 0: pill(d, 540, 250, 460, 120, "35 km/s", 86, k=k)
        k2 = ease_back((u - 0.45) / 0.3)
        if k2 > 0: pill(d, 780, 880, 380, 100, "~2 min", 66, bg=(245, 240, 255), k=k2)
        paste_crow(img, s(230), s(850) + bob, s(300), gt, angle=tilt * 0.5)
    elif kind == "quente":
        night(d)
        sun(d, 180, 380, 150, gt, col=(255, 190, 70))
        rock(d, 520, 440, 90, gt, rot=gt * 0.3)
        # lado virado pro Sol em brasa
        d.ellipse((s(440), s(380), s(520), s(500)), fill=(255, 120, 60, 170))
        for i in range(6):
            a = math.pi + (i - 2.5) * 0.25
            d.line([(s(520 + math.cos(a) * 110), s(440 + math.sin(a) * 110)), (s(520 + math.cos(a) * 140), s(440 + math.sin(a) * 140))],
                   fill=(255, 130, 60, 200), width=int(s(8)))
        lvl = 0.2 + 0.75 * ease_out(min(1, u / 0.7))
        thermo(d, 870, 140, 560, lvl)
        k = ease_back((u - 0.25) / 0.3)
        if k > 0: pill(d, 560, 740, 400, 120, "+700 °C", 86, bg=RED, fg=WHITE, k=k)
        paste_crow(img, s(860), s(870) + bob, s(280), gt, angle=tilt * 0.5, flip=True)
    elif kind == "mito":
        night(d)
        sun(d, 780, 260, 100, gt)
        # carruagem desgovernada: caixa + roda girando, caindo em diagonal com chamas
        fall = ease_out(min(1, u / 0.8))
        cx, cy = 360 + 120 * fall, 360 + 260 * fall
        ang = -10 - 25 * fall
        def rot(px, py):
            a = math.radians(ang)
            return (s(cx + px * math.cos(a) - py * math.sin(a)), s(cy + px * math.sin(a) + py * math.cos(a)))
        for i in range(7):
            fx = -170 - i * 35 + 10 * math.sin(gt * 9 + i); fy = -40 + 15 * math.sin(gt * 7 + i)
            rr = 40 - i * 4
            px, py = rot(fx, fy)
            d.ellipse((px - s(rr), py - s(rr), px + s(rr), py + s(rr)), fill=(255, 140 + i * 12, 50, 200 - i * 22))
        d.line([rot(100, 20), rot(260, -10)], fill=(200, 140, 50), width=int(s(14)))
        d.polygon([rot(-120, -40), rot(-120, 40), rot(110, 40), rot(140, -120), rot(90, -120), rot(60, -40)], fill=(240, 190, 70))
        d.polygon([rot(-100, -20), rot(-100, 25), rot(95, 25), rot(110, -90)], fill=(210, 150, 50))
        wx, wy = rot(-10, 60)
        d.ellipse((wx - s(80), wy - s(80), wx + s(80), wy + s(80)), outline=(255, 220, 120), width=int(s(16)))
        for k2 in range(4):
            a = gt * 4 + k2 * math.pi / 4
            d.line([(wx - s(70) * math.cos(a), wy - s(70) * math.sin(a)), (wx + s(70) * math.cos(a), wy + s(70) * math.sin(a))],
                   fill=(255, 220, 120), width=int(s(8)))
        k = ease_back((u - 0.3) / 0.3)
        if k > 0: pill(d, 760, 500, 420, 110, "MITO GREGO", 62, k=k)
        paste_crow(img, s(840), s(850) + bob, s(300), gt, angle=tilt * 0.5, flip=True)
    elif kind == "pico":
        night(d)
        shower(d, gt, 560, 200, n=10, speed=0.8)
        # lua fina se pondo
        mset = ease_out(min(1, u / 0.9))
        mx, my = 160, 560 + 180 * mset
        d.ellipse((s(mx - 60), s(my - 60), s(mx + 60), s(my + 60)), fill=(250, 244, 225))
        d.ellipse((s(mx - 40), s(my - 66), s(mx + 80), s(my + 54)), fill=NIGHT)
        d.rectangle((s(40), s(760), s(1040), s(1000)), fill=(20, 12, 45))
        # calendário
        k = ease_back((u - 0.1) / 0.3)
        if k > 0:
            cw, ch = 360 * k, 300 * k; cx, cy = 560, 480
            d.rounded_rectangle((s(cx - cw / 2), s(cy - ch / 2), s(cx + cw / 2), s(cy + ch / 2)), radius=s(30 * k), fill=(255, 255, 255))
            d.rounded_rectangle((s(cx - cw / 2), s(cy - ch / 2), s(cx + cw / 2), s(cy - ch / 2 + 80 * k)), radius=s(30 * k), fill=RED)
            if k > 0.6:
                ctext(d, s(cx), s(cy - ch / 2 + 10 * k), "DEZEMBRO", s(48 * k), WHITE)
                ctext(d, s(cx), s(cy - 50 * k), "13 → 14", s(100 * k), DARKT)
        k2 = ease_back((u - 0.4) / 0.3)
        if k2 > 0: pill(d, 560, 850, 380, 110, "00h → 2h", 66, k=k2)
        paste_crow(img, s(900), s(820) + bob, s(280), gt, angle=tilt * 0.5, flip=True)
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
