"""Réveillon: a bola de cristal da virada em Nova York (31/12/2026) — baseado em make_bolhas.py (mesmo corvo, fundo roxo).
Fontes: Times Square Alliance (história da bola), 6sqft e ABC7 (bola 2027, 28/12/2026), TIME, NBC New York (confete, 2025),
AP/Scripps (confete, 2023). Voz reserva Piper Jeff."""
import math, sys, os, random
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
import make_luzes as Z
import make_fogos as F
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp
from make_luzes import pill, box, DARKT, NIGHT, NIGHT2
from make_fogos import show, RED, GOLD, BLUE

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA: VIRADA 2027", title="6 curiosidades sobre a bola da virada de Nova York",
         body="Meia-noite lá = 2h em Brasília."),
    dict(kind="primeira", dur=5.0, label="FATO 01 / 06", title="A 1ª bola foi em 1907",
         body="Ferro e madeira, 1,5 m de largura, uns 317 kg e 100 lâmpadas de 25 watts."),
    dict(kind="navios", dur=5.0, label="FATO 02 / 06", title="Ideia dos marinheiros",
         body="As \"bolas do tempo\" (Greenwich, 1833) desciam todo dia na mesma hora pros navios acertarem o relógio."),
    dict(kind="guerra", dur=5.0, label="FATO 03 / 06", title="1942 e 1943: sem bola",
         body="Por causa da guerra, a bola não desceu. A multidão fez um minuto de silêncio."),
    dict(kind="tamanho", dur=5.0, label="FATO 04 / 06", title="A maior da história",
         body="Desde 2025: 3,8 m de diâmetro e 5,6 toneladas."),
    dict(kind="cristais", dur=5.0, label="FATO 05 / 06", title="Mais de 5 mil cristais redondos",
         body="Em 3 tamanhos. Os cristais de 2027 celebram amor, amizade e aventura."),
    dict(kind="confete", dur=5.0, label="FATO 06 / 06", title="Mais de 1 tonelada de confete",
         body="Cerca de 1.360 kg de papel, jogados à mão por mais de 100 voluntários nos prédios."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual curiosidade te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = Z.SCENES = F.SCENES = SCENES

def s(v): return v * S2
PALS = [(255, 90, 140), (120, 200, 255), (255, 220, 100), (170, 120, 255), (110, 240, 190), (255, 150, 80)]

def bg(d):
    box(d, 40, 160, 1040, 1000, NIGHT, NIGHT2)

def building(d, x0, x1, top, bot=1000, col=(40, 30, 80), lit=(255, 225, 140, 200), seed=1):
    d.rectangle((s(x0), s(top), s(x1), s(bot)), fill=col)
    rnd = random.Random(seed)
    for yy in range(int(top) + 20, int(bot) - 20, 38):
        for xx in range(int(x0) + 14, int(x1) - 20, 30):
            if rnd.random() < 0.55:
                d.rectangle((s(xx), s(yy), s(xx + 14), s(yy + 20)), fill=lit)

def ball(d, cx, cy, R, gt, dim=False, tri=False, nring=9, glow=True):
    if glow and not dim:
        for k in range(5, 0, -1):
            rr = R + k * 14
            d.ellipse((s(cx - rr), s(cy - rr), s(cx + rr), s(cy + rr)), fill=(255, 255, 255, 10 + 6 * (5 - k)))
    d.ellipse((s(cx - R), s(cy - R), s(cx + R), s(cy + R)), fill=(60, 60, 90) if dim else (230, 235, 255))
    # cristais redondos em anéis
    for i in range(nring):
        lat = -math.pi / 2 + math.pi * (i + 0.5) / nring
        ry = R * math.sin(lat); rx = R * math.cos(lat)
        n = max(4, int(18 * math.cos(lat)) + 2)
        for j in range(n):
            lon = 2 * math.pi * j / n + gt * 0.6 + i * 0.3
            if math.cos(lon) < 0: continue
            x = cx + rx * math.sin(lon); y = cy + ry
            r = R / nring * 0.55 * (0.45 + 0.55 * math.cos(lon)) * (0.6 + 0.4 * math.cos(lat))
            if dim: c = (90, 90, 120, 255)
            else:
                c0 = PALS[(i + j + int(gt * 2)) % len(PALS)]
                c = (*c0, 255)
            if tri:
                d.polygon([(s(x), s(y - r)), (s(x + r), s(y + r * 0.8)), (s(x - r), s(y + r * 0.8))], fill=c)
            else:
                d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=c)
    if not dim:
        d.ellipse((s(cx - R * 0.55), s(cy - R * 0.7), s(cx - R * 0.15), s(cy - R * 0.35)), fill=(255, 255, 255, 150))

def pole(d, cx, top, bot):
    d.rectangle((s(cx - 9), s(top), s(cx + 9), s(bot)), fill=(200, 200, 215))
    d.ellipse((s(cx - 14), s(top - 14), s(cx + 14), s(top + 14)), fill=(240, 240, 250))

def oldball(d, cx, cy, R, gt):
    d.ellipse((s(cx - R), s(cy - R), s(cx + R), s(cy + R)), fill=(95, 70, 50), outline=(60, 45, 35), width=int(s(8)))
    for a in range(0, 180, 30):
        d.arc((s(cx - R * abs(math.cos(math.radians(a)))), s(cy - R), s(cx + R * abs(math.cos(math.radians(a)))), s(cy + R)), 90, 270, fill=(60, 45, 35), width=int(s(5)))
        d.arc((s(cx - R * abs(math.cos(math.radians(a)))), s(cy - R), s(cx + R * abs(math.cos(math.radians(a)))), s(cy + R)), -90, 90, fill=(60, 45, 35), width=int(s(5)))
    d.line([(s(cx - R), s(cy)), (s(cx + R), s(cy))], fill=(60, 45, 35), width=int(s(6)))
    rnd = random.Random(7)
    for k in range(40):
        a = rnd.random() * 2 * math.pi; rr = R * math.sqrt(rnd.random()) * 0.92
        x, y = cx + rr * math.cos(a), cy + rr * math.sin(a)
        on = 0.6 + 0.4 * math.sin(gt * 5 + k)
        d.ellipse((s(x - 9), s(y - 9), s(x + 9), s(y + 9)), fill=(255, int(220 * on + 30), 120, 255))

def ship(d, x, y, sc=1.0, gt=0):
    q = lambda v: s(v * sc)
    d.polygon([(s(x) - q(170), s(y)), (s(x) + q(170), s(y)), (s(x) + q(120), s(y) + q(70)), (s(x) - q(120), s(y) + q(70))], fill=(120, 70, 40))
    d.rectangle((s(x) - q(6), s(y) - q(230), s(x) + q(6), s(y)), fill=(90, 60, 40))
    d.polygon([(s(x) + q(10), s(y) - q(220)), (s(x) + q(130), s(y) - q(40)), (s(x) + q(10), s(y) - q(40))], fill=(240, 235, 220))
    d.polygon([(s(x) - q(10), s(y) - q(190)), (s(x) - q(110), s(y) - q(40)), (s(x) - q(10), s(y) - q(40))], fill=(225, 220, 205))

def clock(d, cx, cy, R, gt, hh=1, mm=0):
    d.ellipse((s(cx - R), s(cy - R), s(cx + R), s(cy + R)), fill=(255, 255, 255), outline=DARKT, width=int(s(8)))
    for k in range(12):
        a = math.radians(k * 30)
        d.line([(s(cx + math.sin(a) * R * 0.8), s(cy - math.cos(a) * R * 0.8)), (s(cx + math.sin(a) * R * 0.92), s(cy - math.cos(a) * R * 0.92))], fill=DARKT, width=int(s(5)))
    a = math.radians(hh * 30 + mm * 0.5); d.line([(s(cx), s(cy)), (s(cx + math.sin(a) * R * 0.5), s(cy - math.cos(a) * R * 0.5))], fill=DARKT, width=int(s(10)))
    a = math.radians(mm * 6); d.line([(s(cx), s(cy)), (s(cx + math.sin(a) * R * 0.75), s(cy - math.cos(a) * R * 0.75))], fill=DARKT, width=int(s(7)))
    a = math.radians((gt * 60) % 360); d.line([(s(cx), s(cy)), (s(cx + math.sin(a) * R * 0.8), s(cy - math.cos(a) * R * 0.8))], fill=RED, width=int(s(3)))

def heart(d, cx, cy, r, col):
    d.ellipse((s(cx - r), s(cy - r * 0.8), s(cx), s(cy + r * 0.2)), fill=col)
    d.ellipse((s(cx), s(cy - r * 0.8), s(cx + r), s(cy + r * 0.2)), fill=col)
    d.polygon([(s(cx - r * 0.97), s(cy - 0.1 * r)), (s(cx + r * 0.97), s(cy - 0.1 * r)), (s(cx), s(cy + r))], fill=col)

def person(d, x, base, h, col=(250, 210, 120)):
    hr = h * 0.12
    d.ellipse((s(x - hr), s(base - h), s(x + hr), s(base - h + 2 * hr)), fill=col)
    d.rounded_rectangle((s(x - h * 0.14), s(base - h + 2.2 * hr), s(x + h * 0.14), s(base - h * 0.42)), radius=s(10), fill=col)
    d.line([(s(x - h * 0.07), s(base - h * 0.45)), (s(x - h * 0.09), s(base))], fill=col, width=int(s(h * 0.07)))
    d.line([(s(x + h * 0.07), s(base - h * 0.45)), (s(x + h * 0.09), s(base))], fill=col, width=int(s(h * 0.07)))

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        bg(d)
        show(d, gt, [(220, 300), (880, 260)], R=130)
        building(d, 40, 230, 560, seed=2); building(d, 850, 1040, 520, seed=3)
        building(d, 560, 760, 640, col=(55, 40, 100), seed=4)
        pole(d, 660, 300, 640)
        p = ease_out(min(1, u / 0.9)) if kind == "hook" else 1
        by = 340 + 200 * p
        ball(d, 660, by, 110, gt)
        k = ease_back((u - 0.5) / 0.3) if kind == "hook" else 1
        if k > 0: pill(d, 660, 230, 280, 110, "2027", 84, k=k)
        paste_crow(img, s(300), s(800) + bob, s(400), gt, angle=tilt)
    elif kind == "primeira":
        bg(d)
        building(d, 140, 460, 620, seed=5)
        pole(d, 300, 300, 620)
        oldball(d, 300, 470, 120, gt)
        k = ease_back((u - 0.1) / 0.3)
        if k > 0: pill(d, 750, 330, 320, 130, "1907", 96, k=k)
        k2 = ease_back((u - 0.35) / 0.3)
        if k2 > 0: pill(d, 750, 500, 380, 110, "~317 kg", 72, bg=RED, fg=WHITE, k=k2)
        k3 = ease_back((u - 0.55) / 0.3)
        if k3 > 0: pill(d, 750, 650, 420, 100, "100 lâmpadas", 60, k=k3)
        paste_crow(img, s(820), s(880) + bob, s(210), gt, angle=tilt * 0.5, flip=True)
    elif kind == "navios":
        bg(d)
        # mar
        d.rectangle((s(40), s(780), s(1040), s(1000)), fill=(40, 70, 140))
        for k in range(6):
            x = 60 + k * 170 + (gt * 40) % 170
            d.arc((s(x), s(790), s(x + 90), s(830)), 200, 340, fill=(150, 190, 255), width=int(s(5)))
        # torre do observatório com bola do tempo
        d.rectangle((s(120), s(520), s(360), s(780)), fill=(170, 150, 130))
        d.polygon([(s(110), s(520)), (s(370), s(520)), (s(240), s(450))], fill=(130, 110, 95))
        pole(d, 240, 230, 450)
        t = (gt * 0.35) % 1
        by = 260 + 150 * ease_out(min(1, t / 0.4))
        d.ellipse((s(240 - 45), s(by - 45), s(240 + 45), s(by + 45)), fill=(220, 60, 60))
        ship(d, 720, 760, sc=1.0, gt=gt)
        clock(d, 760, 360, 105, gt, hh=1, mm=0)
        k = ease_back((u - 0.3) / 0.3)
        if k > 0: pill(d, 760, 530, 300, 100, "1833", 66, k=k)
        paste_crow(img, s(490), s(620) + bob, s(190), gt, angle=tilt * 0.5)
    elif kind == "guerra":
        bg(d)
        building(d, 80, 320, 560, col=(30, 25, 55), lit=(90, 80, 110, 160), seed=6)
        building(d, 760, 1000, 520, col=(30, 25, 55), lit=(90, 80, 110, 160), seed=7)
        pole(d, 540, 280, 560)
        ball(d, 540, 340, 90, gt, dim=True)
        # X vermelho
        k = ease_back((u - 0.15) / 0.3)
        if k > 0:
            w_ = 120 * k
            d.line([(s(540 - w_), s(340 - w_)), (s(540 + w_), s(340 + w_))], fill=RED, width=int(s(22)))
            d.line([(s(540 - w_), s(340 + w_)), (s(540 + w_), s(340 - w_))], fill=RED, width=int(s(22)))
        k2 = ease_back((u - 0.35) / 0.3)
        if k2 > 0: pill(d, 540, 660, 460, 110, "1942 · 1943", 72, k=k2)
        k3 = ease_back((u - 0.55) / 0.3)
        if k3 > 0: pill(d, 540, 800, 520, 100, "1 MINUTO DE SILÊNCIO", 46, bg=RED, fg=WHITE, k=k3)
        for i, x in enumerate(range(120, 980, 70)):
            if abs(x - 540) < 300: continue
            person(d, x, 990, 120 + 15 * (i % 3), col=(120, 100, 160))
        paste_crow(img, s(880), s(310) + bob, s(180), gt, angle=tilt * 0.5, flip=True)
    elif kind == "tamanho":
        bg(d)
        R = 260
        ball(d, 420, 600, R, gt)
        # régua
        d.line([(s(420 - R), s(900)), (s(420 + R), s(900))], fill=YELLOW, width=int(s(8)))
        for x in (420 - R, 420 + R):
            d.line([(s(x), s(880)), (s(x), s(920))], fill=YELLOW, width=int(s(8)))
        k = ease_back((u - 0.15) / 0.3)
        if k > 0: pill(d, 420, 960, 260, 80, "3,8 m", 54, k=k)
        person(d, 790, 900, 150)
        k2 = ease_back((u - 0.4) / 0.3)
        if k2 > 0: pill(d, 830, 450, 300, 110, "5,6 t", 80, bg=RED, fg=WHITE, k=k2)
        k3 = ease_back((u - 0.6) / 0.3)
        if k3 > 0: pill(d, 830, 590, 300, 90, "RECORDE", 52, k=k3)
        paste_crow(img, s(900), s(800) + bob, s(170), gt, angle=tilt * 0.5, flip=True)
    elif kind == "cristais":
        bg(d)
        ball(d, 360, 560, 240, gt, nring=11)
        icons = [("AMOR", RED), ("AMIZADE", BLUE), ("AVENTURA", GOLD)]
        for i, (txt, col) in enumerate(icons):
            k = ease_back((u - 0.15 - 0.18 * i) / 0.3)
            if k <= 0: continue
            y = 360 + i * 190
            if i == 0: heart(d, 690, y, 46 * k, col)
            elif i == 1:
                d.ellipse((s(660 - 38 * k), s(y - 38 * k), s(660 + 14 * k), s(y + 14 * k)), fill=col)
                d.ellipse((s(700 - 14 * k), s(y - 38 * k), s(700 + 38 * k), s(y + 14 * k)), fill=col)
                d.rectangle((s(640), s(y + 20), s(720), s(y + 46)), fill=col)
            else:
                d.polygon([(s(690), s(y - 46 * k)), (s(690 + 50 * k), s(y + 40 * k)), (s(690 - 50 * k), s(y + 40 * k))], fill=col)
            ctext(d, s(880), s(y - 30), txt, s(52), WHITE)
        k = ease_back((u - 0.05) / 0.3)
        if k > 0: pill(d, 360, 880, 380, 100, "5.000+", 70, k=k)
        paste_crow(img, s(870), s(880) + bob, s(180), gt, angle=tilt * 0.5, flip=True)
    elif kind == "confete":
        bg(d)
        building(d, 40, 300, 360, seed=8); building(d, 780, 1040, 330, seed=9)
        # voluntários nas janelas jogando
        rnd = random.Random(11)
        for i in range(140):
            x0 = rnd.choice([300, 780]) + rnd.uniform(-20, 20)
            vx = (rnd.uniform(40, 260)) * (1 if x0 < 540 else -1)
            ph = rnd.random()
            t = (gt * 0.25 + ph) % 1
            x = x0 + vx * t + 30 * math.sin(gt * 3 + i)
            y = 360 + rnd.uniform(0, 200) + 620 * t
            if y > 990: continue
            c = PALS[i % len(PALS)]
            a = gt * 4 + i
            w_, h_ = 14, 9
            d.polygon([(s(x + w_ * math.cos(a)), s(y + h_ * math.sin(a))), (s(x - h_ * math.sin(a)), s(y + w_ * math.cos(a))),
                       (s(x - w_ * math.cos(a)), s(y - h_ * math.sin(a))), (s(x + h_ * math.sin(a)), s(y - w_ * math.cos(a)))], fill=(*c, 240))
        for x in (230, 270, 820, 860):
            person(d, x, 470, 90)
        k = ease_back((u - 0.15) / 0.3)
        if k > 0: pill(d, 540, 300, 380, 120, "1.360 kg", 80, bg=RED, fg=WHITE, k=k)
        k2 = ease_back((u - 0.4) / 0.3)
        if k2 > 0: pill(d, 540, 450, 440, 100, "100+ voluntários", 54, k=k2)
        k3 = ease_back((u - 0.6) / 0.3)
        if k3 > 0: pill(d, 540, 580, 320, 90, "À MÃO", 56, k=k3)
        paste_crow(img, s(540), s(880) + bob, s(200), gt, angle=tilt * 0.5)
    return img.resize((W, LH), Image.LANCZOS)
L.illustration = C.illustration = E.illustration = Z.illustration = F.illustration = illustration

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
