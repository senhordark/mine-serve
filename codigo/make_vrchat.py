"""VRChat bate recorde na Steam no Natal (26/12/2026) — 6 curiosidades. Base: make_steam.py.
Ilustrações genéricas e originais (óculos de realidade virtual genérico, monitor, celular, relógios,
servidores, escudo) — sem logos, avatares ou imagens do jogo. O nome "VRChat" aparece só escrito."""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
import make_dunesday as DN
import make_jogoano as JG
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp
from make_rubin import pill, starfield, s, phone
from make_dunesday import P, GOLD, GREEN, RED, PINK, BLUE, DARK
from make_jogoano import controller, calendar as _cal
from make_fogos import burst


def calendar(d, cx, cy, w, h, top, big, col=RED):
    _cal(d, cx, cy, w, h, "", big, col=col)
    if w > 150: ctext(d, s(cx), s(cy - h / 2 + 12), top, s(40), WHITE)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="VRChat bateu recorde no Natal!",
         body="6 curiosidades sobre o mundo virtual que lota na virada do ano"),
    dict(kind="contador", dur=5.0, label="FATO 01 / 06", title="89.979 ao mesmo tempo",
         body="Novo recorde do VRChat na Steam em 26/12/2026: faltaram só 21 pra 90 mil."),
    dict(kind="cal", dur=5.0, label="FATO 02 / 06", title="Quase 10 anos de estrada",
         body="Lançado em 2014 para os primeiros óculos de RV, chegou à Steam em 2017."),
    dict(kind="aparelhos", dur=5.0, label="FATO 03 / 06", title="Não precisa de óculos",
         body="Dá pra entrar pelo computador e até pelo celular (Android e iPhone)."),
    dict(kind="total", dur=5.0, label="FATO 04 / 06", title="Quase 150 mil na virada",
         body="Somando todos os aparelhos: 148.886 pessoas juntas na virada de 2025 pra 2026."),
    dict(kind="relogios", dur=5.0, label="FATO 05 / 06", title="Várias meias-noites",
         body="A festa de Ano Novo dura 24 horas: a contagem se repete a cada fuso horário."),
    dict(kind="ataque", dur=5.0, label="FATO 06 / 06", title="\"Ataque\" que não era",
         body="Na virada pra 2021, 40 mil pessoas entraram e a segurança achou que era um ataque."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual curiosidade te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = DN.SCENES = JG.SCENES = SCENES

LENS = (120, 200, 255)


def headset(d, cx, cy, sc, gt, col=(235, 235, 245)):
    w, h = 360 * sc, 190 * sc
    # alça
    d.rounded_rectangle((s(cx - w / 2 - 40 * sc), s(cy - 22 * sc), s(cx + w / 2 + 40 * sc), s(cy + 22 * sc)), radius=s(20 * sc), fill=(60, 50, 90))
    d.rounded_rectangle((s(cx - w / 2), s(cy - h / 2), s(cx + w / 2), s(cy + h / 2)), radius=s(60 * sc), fill=col)
    d.rounded_rectangle((s(cx - w / 2 + 22 * sc), s(cy - h / 2 + 22 * sc), s(cx + w / 2 - 22 * sc), s(cy + h / 2 - 22 * sc)), radius=s(45 * sc), fill=(40, 30, 70))
    k = 0.5 + 0.5 * math.sin(gt * 3)
    for sgn in (-1, 1):
        x = cx + sgn * 80 * sc; r = 52 * sc
        d.ellipse((s(x - r), s(cy - r), s(x + r), s(cy + r)), fill=lerp(LENS, (200, 160, 255), k))
        d.ellipse((s(x - r * 0.5 - 10 * sc), s(cy - r * 0.6), s(x - r * 0.1), s(cy - r * 0.2)), fill=(255, 255, 255, 170))
    # nariz
    d.polygon(P([(cx - 35 * sc, cy + h / 2), (cx, cy + h / 2 - 45 * sc), (cx + 35 * sc, cy + h / 2)]), fill=(40, 30, 70))


def monitor(d, cx, cy, sc):
    w, h = 300 * sc, 200 * sc
    d.rounded_rectangle((s(cx - w / 2), s(cy - h / 2), s(cx + w / 2), s(cy + h / 2)), radius=s(14 * sc), fill=(30, 30, 50))
    d.rounded_rectangle((s(cx - w / 2 + 12 * sc), s(cy - h / 2 + 12 * sc), s(cx + w / 2 - 12 * sc), s(cy + h / 2 - 12 * sc)), radius=s(8 * sc), fill=(150, 110, 230))
    d.rectangle((s(cx - 18 * sc), s(cy + h / 2), s(cx + 18 * sc), s(cy + h / 2 + 50 * sc)), fill=(30, 30, 50))
    d.rounded_rectangle((s(cx - 90 * sc), s(cy + h / 2 + 45 * sc), s(cx + 90 * sc), s(cy + h / 2 + 65 * sc)), radius=s(8 * sc), fill=(30, 30, 50))
    # bonequinhos genéricos na tela
    for i, col in enumerate([GOLD, GREEN, PINK]):
        x = cx - 80 * sc + i * 80 * sc; y = cy + 10 * sc
        d.ellipse((s(x - 18 * sc), s(y - 55 * sc), s(x + 18 * sc), s(y - 19 * sc)), fill=col)
        d.rounded_rectangle((s(x - 24 * sc), s(y - 15 * sc), s(x + 24 * sc), s(y + 45 * sc)), radius=s(12 * sc), fill=col)


def people(d, x0, y0, cols, rows, gap, gt, n=None, sc=1.0):
    c = 0
    palette = [GOLD, GREEN, PINK, BLUE, (255, 160, 60), (150, 210, 255)]
    for j in range(rows):
        for i in range(cols):
            if n is not None and c >= n: return
            x = x0 + i * gap; y = y0 + j * gap * 1.25 + 4 * math.sin(gt * 4 + c)
            col = palette[c % len(palette)]
            d.ellipse((s(x - 13 * sc), s(y - 34 * sc), s(x + 13 * sc), s(y - 8 * sc)), fill=col)
            d.rounded_rectangle((s(x - 17 * sc), s(y - 5 * sc), s(x + 17 * sc), s(y + 34 * sc)), radius=s(9 * sc), fill=col)
            c += 1


def clock(d, cx, cy, r, ang_k, col=WHITE):
    d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), fill=col)
    d.ellipse((s(cx - r + 8), s(cy - r + 8), s(cx + r - 8), s(cy + r - 8)), fill=(250, 245, 255))
    for i in range(12):
        a = i * math.pi / 6
        d.ellipse((s(cx + (r - 20) * math.sin(a) - 4), s(cy - (r - 20) * math.cos(a) - 4), s(cx + (r - 20) * math.sin(a) + 4), s(cy - (r - 20) * math.cos(a) + 4)), fill=DARK)
    # ponteiros chegando na meia-noite
    am = -math.pi * 0.5 * (1 - ang_k)
    d.line([(s(cx), s(cy)), (s(cx + r * 0.75 * math.sin(am)), s(cy - r * 0.75 * math.cos(am)))], fill=DARK, width=int(s(8)))
    d.line([(s(cx), s(cy)), (s(cx + r * 0.5 * math.sin(am / 12)), s(cy - r * 0.5 * math.cos(am / 12)))], fill=DARK, width=int(s(11)))
    d.ellipse((s(cx - 10), s(cy - 10), s(cx + 10), s(cy + 10)), fill=RED)


def server(d, cx, cy, w, h, gt, alarm):
    d.rounded_rectangle((s(cx - w / 2), s(cy - h / 2), s(cx + w / 2), s(cy + h / 2)), radius=s(14), fill=(50, 45, 80))
    for j in range(4):
        y = cy - h / 2 + 30 + j * (h - 40) / 4
        d.rounded_rectangle((s(cx - w / 2 + 16), s(y), s(cx + w / 2 - 16), s(y + (h - 40) / 4 - 14)), radius=s(8), fill=(80, 75, 120))
        on = (math.sin(gt * 10 + j * 2 + cx) > 0)
        led = RED if alarm else GREEN
        if on or alarm: d.ellipse((s(cx + w / 2 - 50), s(y + 10), s(cx + w / 2 - 30), s(y + 30)), fill=led)


def shield(d, cx, cy, sc, col=RED):
    pts = [(cx - 120 * sc, cy - 130 * sc), (cx + 120 * sc, cy - 130 * sc), (cx + 120 * sc, cy + 10 * sc), (cx, cy + 150 * sc), (cx - 120 * sc, cy + 10 * sc)]
    d.polygon(P(pts), fill=col)
    d.rounded_rectangle((s(cx - 16 * sc), s(cy - 90 * sc), s(cx + 16 * sc), s(cy + 30 * sc)), radius=s(10 * sc), fill=WHITE)
    d.ellipse((s(cx - 18 * sc), s(cy + 50 * sc), s(cx + 18 * sc), s(cy + 86 * sc)), fill=WHITE)


def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        starfield(d, gt, 26, 900)
        headset(d, 560, 300, 1.15, gt)
        controller(d, 840, 760, 0.55, gt)
        paste_crow(img, s(300), s(800) + bob, s(400), gt, angle=tilt)
        for i, (sx, sy, r) in enumerate([(120, 120, 22), (980, 110, 16), (1010, 560, 18)]):
            kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
            star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))
    elif kind == "contador":
        starfield(d, gt, 14, 900, seed=5)
        g = ease_out(min(1, u / 0.55))
        v = int(89979 * g)
        ctext(d, s(540), s(150), f"{v:,}".replace(",", "."), s(150), GOLD)
        ctext(d, s(540), s(330), "pessoas ao mesmo tempo", s(50), WHITE)
        people(d, 150, 470, 12, 3, 70, gt, n=int(36 * g), sc=0.9)
        k = ease_back((u - 0.55) / 0.3)
        if k > 0: pill(d, 460, 820, 720, 120, "RECORDE NA STEAM", 58, k=k)
        paste_crow(img, s(940), s(880) + bob, s(170), gt, angle=tilt * 0.5, flip=True)
    elif kind == "cal":
        starfield(d, gt, 14, 900, seed=9)
        k1 = ease_back(u / 0.3); k2 = ease_back((u - 0.4) / 0.3)
        if k1 > 0: calendar(d, 280, 340, 300 * min(1, k1), 320 * min(1, k1), "JAN", "2014", col=BLUE)
        g = ease_out(min(1, max(0, (u - 0.3) / 0.3)))
        if g > 0:
            d.line([(s(450), s(340)), (s(450 + 180 * g), s(340))], fill=GOLD, width=int(s(14)))
            if g > 0.95: d.polygon(P([(640, 310), (640, 370), (675, 340)]), fill=GOLD)
        if k2 > 0: calendar(d, 800, 340, 300 * min(1, k2), 320 * min(1, k2), "FEV", "2017", col=GREEN)
        k3 = ease_back((u - 0.55) / 0.3)
        if k3 > 0: headset(d, 440, 720, 0.75 * max(0.3, min(1, k3)), gt)
        paste_crow(img, s(900), s(880) + bob, s(180), gt, angle=tilt * 0.5, flip=True)
    elif kind == "aparelhos":
        starfield(d, gt, 14, 900, seed=11)
        k1 = ease_back(u / 0.3); k2 = ease_back((u - 0.2) / 0.3); k3 = ease_back((u - 0.4) / 0.3)
        if k1 > 0:
            headset(d, 230, 300, 0.6 * max(0.3, min(1, k1)), gt)
            ctext(d, s(230), s(420), "óculos", s(44), WHITE)
        if k2 > 0:
            monitor(d, 560, 280, 0.9 * max(0.3, min(1, k2)))
            ctext(d, s(560), s(420), "computador", s(44), WHITE)
        if k3 > 0:
            phone(d, 880, 290, 1.1 * max(0.3, min(1, k3)))
            ctext(d, s(880), s(420), "celular", s(44), WHITE)
        k4 = ease_back((u - 0.6) / 0.3)
        if k4 > 0: pill(d, 450, 640, 700, 120, "ÓCULOS É OPCIONAL", 58, bg=GREEN, k=k4)
        paste_crow(img, s(930), s(880) + bob, s(180), gt, angle=tilt * 0.5, flip=True)
    elif kind == "total":
        starfield(d, gt, 14, 900, seed=13)
        base = 720; g = ease_out(min(1, u / 0.6))
        for i, (v, col, lab) in enumerate([(90, (150, 210, 255), "só Steam"), (149, GOLD, "tudo junto")]):
            x = 330 + i * 360; hh = v * 2.6 * (g if i else min(1, u / 0.25))
            d.rounded_rectangle((s(x - 115), s(base - hh), s(x + 115), s(base)), radius=s(16), fill=col)
            ctext(d, s(x), s(base - hh - 72), f"{v} mil", s(60), WHITE)
            ctext(d, s(x), s(base + 25), lab, s(46), (235, 225, 245))
        d.line([(s(150), s(base)), (s(900), s(base))], fill=WHITE, width=int(s(6)))
        k = ease_back((u - 0.55) / 0.3)
        if k > 0: pill(d, 480, 880, 700, 110, "VIRADA 2025 → 2026", 54, k=k)
        paste_crow(img, s(960), s(880) + bob, s(160), gt, angle=tilt * 0.5, flip=True)
    elif kind == "relogios":
        starfield(d, gt, 14, 900, seed=15)
        for i in range(4):
            x = 170 + i * 250; t0 = 0.08 + i * 0.17
            kk = min(1, max(0, (u - t0) / 0.15))
            clock(d, x, 420, 95, kk)
            ctext(d, s(x), s(535), ["fuso 1", "fuso 2", "fuso 3", "fuso 4"][i], s(40), WHITE)
            if kk >= 1:
                age = ((u - t0 - 0.15) * dur) / 1.6
                if 0 < age < 1: burst(d, x, 220, 120, age, [RED, GOLD, GREEN, PINK][i], seed=i)
        k = ease_back((u - 0.55) / 0.3)
        if k > 0: pill(d, 450, 720, 620, 120, "FESTA DE 24 HORAS", 60, k=k)
        paste_crow(img, s(940), s(890) + bob, s(170), gt, angle=tilt * 0.5, flip=True)
    elif kind == "ataque":
        starfield(d, gt, 14, 900, seed=17)
        alarm = u > 0.4
        for i in range(3):
            server(d, 190 + i * 190, 400, 150, 300, gt, alarm)
        k = ease_back((u - 0.4) / 0.25)
        if k > 0:
            sh = 0.9 * min(1, k) * (1 + 0.05 * math.sin(gt * 10))
            shield(d, 840, 380, sh)
        k2 = ease_back((u - 0.15) / 0.25)
        if k2 > 0: pill(d, 340, 660, 480, 110, "40 MIL", 64, bg=BLUE, fg=WHITE, k=k2)
        k3 = ease_back((u - 0.6) / 0.25)
        if k3 > 0: pill(d, 460, 800, 640, 110, "SISTEMA DESLIGOU", 56, bg=RED, fg=WHITE, k=k3)
        paste_crow(img, s(950), s(890) + bob, s(160), gt, angle=tilt * 0.5, flip=True)
    return img.resize((W, LH), Image.LANCZOS)
L.illustration = C.illustration = E.illustration = DN.illustration = JG.illustration = illustration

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
