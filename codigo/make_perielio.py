"""Periélio 2027 (Terra no ponto mais perto do Sol, sáb 02/01 às 23h33 de Brasília) — base make_quadrantidas.py.
Fontes: Exame (01/01/2027), Catraca Livre (31/12/2026), EarthSky, National Geographic, OKDiario.
Uso: python3 make_perielio.py durs d0,...,d7 [preview | i,j,...]"""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
import make_geminidas as G
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp
from make_geminidas import s, pill, night, NIGHT, DARKT, RED, ORANGE

SUN = (255, 210, 90); BLUE = (110, 190, 255); ICE = (225, 240, 255)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="A Terra no ponto mais perto do Sol!",
         body="Neste sábado (2/1) é o periélio. Mas não é isso que causa o calor!"),
    dict(kind="perto", dur=5.0, label="FATO 01 / 06", title="147 milhões de km",
         body="Sábado, 2 de janeiro, às 23h33 (Brasília): o ponto mais perto do Sol no ano."),
    dict(kind="julho", dur=5.0, label="FATO 02 / 06", title="Diferença de só 3%",
         body="Em 5 de julho (afélio), a Terra fica a ~152 milhões de km: só ~5 milhões a mais."),
    dict(kind="luz", dur=5.0, label="FATO 03 / 06", title="Quase 7% mais luz",
         body="Agora a Terra recebe quase 7% mais energia do Sol do que em julho."),
    dict(kind="eixo", dur=5.0, label="FATO 04 / 06", title="Quem manda é a inclinação",
         body="O eixo da Terra é inclinado ~23,4°. Prova: no norte, agora é inverno!"),
    dict(kind="veloc", dur=5.0, label="FATO 05 / 06", title="Mais rápida: 30,3 km/s",
         body="Perto do Sol, a Terra acelera: mais de 100 mil km/h, ~1 km/s a mais que em julho."),
    dict(kind="tamanho", dur=5.0, label="FATO 06 / 06", title="Sol um pouquinho maior",
         body="A diferença é pequena demais pro olho notar. Nunca olhe direto pro Sol!"),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual curiosidade te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = G.SCENES = SCENES


def sun(d, x, y, r, gt, col=SUN, rays=True):
    d.ellipse((s(x - r * 1.5), s(y - r * 1.5), s(x + r * 1.5), s(y + r * 1.5)), fill=col + (40,))
    if rays:
        for k in range(12):
            a = gt * 0.5 + k * math.pi / 6
            d.line([(s(x + math.cos(a) * (r + 14)), s(y + math.sin(a) * (r + 14))),
                    (s(x + math.cos(a) * (r + 46)), s(y + math.sin(a) * (r + 46)))], fill=col + (210,), width=int(s(8)))
    d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=col)


def earth(d, x, y, r, gt=0):
    d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=(50, 120, 220))
    for dx, dy, rr in [(-0.35, -0.3, 0.32), (0.3, 0.1, 0.38), (-0.1, 0.45, 0.22), (0.45, -0.45, 0.18)]:
        ox = ((dx + gt * 0.05 + 1.2) % 2.4) - 1.2
        if abs(ox) < 0.85:
            d.ellipse((s(x + ox * r - rr * r), s(y + dy * r - rr * r * 0.8), s(x + ox * r + rr * r), s(y + dy * r + rr * r * 0.8)), fill=(90, 180, 100))
    d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), outline=(200, 230, 255, 160), width=int(s(4)))


def orbit(d, cx, cy, a, b):
    d.ellipse((s(cx - a), s(cy - b), s(cx + a), s(cy + b)), outline=(255, 255, 255, 120), width=int(s(4)))


def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    night(d)
    if kind in ("hook", "outro"):
        sun(d, 700, 420, 150, gt)
        a = gt * 0.35
        earth(d, 700 + math.cos(a) * 300, 420 + math.sin(a) * 120, 50, gt)
        k = ease_back((u - 0.1) / 0.3) if kind == "hook" else 1
        if k > 0: pill(d, 740, 760, 420, 120, "PERIÉLIO", 76, k=k)
        paste_crow(img, s(250), s(760) + bob, s(420), gt, angle=tilt)
    elif kind == "perto":
        cx, cy = 560, 520
        orbit(d, cx, cy, 420, 230)
        sun(d, cx - 150, cy, 85, gt)
        earth(d, cx - 420, cy, 42, gt)
        k = ease_out(min(1, u / 0.5))
        x0, x1 = cx - 390, cx - 150 - 100
        d.line([(s(x0), s(cy + 90)), (s(x0 + (x1 - x0) * k), s(cy + 90))], fill=YELLOW, width=int(s(8)))
        k2 = ease_back((u - 0.3) / 0.3)
        if k2 > 0: pill(d, 420, 290, 480, 110, "147 mi km", 72, k=k2)
        k3 = ease_back((u - 0.5) / 0.3)
        if k3 > 0: pill(d, 470, 790, 520, 100, "SÁB 2/1 · 23h33", 58, bg=RED, fg=WHITE, k=k3)
        paste_crow(img, s(900), s(860) + bob, s(230), gt, angle=tilt * 0.5, flip=True)
    elif kind == "julho":
        cx, cy = 540, 500
        orbit(d, cx, cy, 420, 230)
        sun(d, cx - 150, cy, 85, gt)
        earth(d, cx - 420, cy, 40, gt)
        k = ease_back((u - 0.15) / 0.3)
        if k > 0: earth(d, cx + 420, cy, 40 * min(1, k), gt)
        ctext(d, s(cx - 420), s(cy + 60), "JAN", s(40), WHITE)
        if k > 0.6: ctext(d, s(cx + 420), s(cy + 60), "JUL", s(40), WHITE)
        k2 = ease_back((u - 0.3) / 0.3)
        if k2 > 0:
            pill(d, 300, 760, 360, 100, "147 mi km", 56, bg=WHITE, k=k2)
            pill(d, 720, 760, 360, 100, "152 mi km", 56, bg=WHITE, k=k2)
        k3 = ease_back((u - 0.55) / 0.3)
        if k3 > 0: pill(d, 540, 270, 380, 110, "SÓ 3%", 76, bg=RED, fg=WHITE, k=k3)
        paste_crow(img, s(920), s(900) + bob, s(190), gt, angle=tilt * 0.5, flip=True)
    elif kind == "luz":
        sun(d, 230, 430, 130, gt)
        for k in range(5):
            y = 330 + k * 50
            ph = (gt * 0.8 + k * 0.2) % 1
            x = 400 + 280 * ph
            d.line([(s(x), s(y)), (s(x + 70), s(y))], fill=SUN + (200,), width=int(s(8)))
        earth(d, 790, 430, 80, gt)
        k = ease_out(min(1, u / 0.5))
        base = 900; hj, hjl = 260 * k, 243 * k
        d.rounded_rectangle((s(380), s(base - hjl), s(520), s(base)), radius=s(16), fill=(200, 190, 255))
        d.rounded_rectangle((s(580), s(base - hj), s(720), s(base)), radius=s(16), fill=YELLOW)
        ctext(d, s(450), s(base + 10), "JUL", s(38), WHITE)
        ctext(d, s(650), s(base + 10), "JAN", s(38), WHITE)
        k2 = ease_back((u - 0.45) / 0.3)
        if k2 > 0: pill(d, 650, 560, 260, 100, "+7%", 72, bg=RED, fg=WHITE, k=k2)
        paste_crow(img, s(900), s(860) + bob, s(220), gt, angle=tilt * 0.5, flip=True)
    elif kind == "eixo":
        sun(d, 170, 470, 90, gt)
        ex, ey, r = 580, 540, 160
        earth(d, ex, ey, r, gt)
        # metade norte mais fria (inverno), sul mais quente (verão) — luz vem da esquerda
        ang = math.radians(23.4)
        ax, ay = math.sin(ang), -math.cos(ang)
        d.line([(s(ex - ax * (r + 90)), s(ey - ay * (r + 90))), (s(ex + ax * (r + 90)), s(ey + ay * (r + 90)))], fill=WHITE, width=int(s(8)))
        # inclinação aponta o polo norte pra longe do Sol (pra direita)
        d.line([(s(ex), s(ey - r - 90)), (s(ex), s(ey + r + 90))], fill=(255, 255, 255, 90), width=int(s(4)))
        k = ease_back((u - 0.2) / 0.3)
        if k > 0: pill(d, 900, 560, 240, 100, "23,4°", 62, k=k)
        k2 = ease_back((u - 0.45) / 0.3)
        if k2 > 0:
            pill(d, 560, 270, 420, 90, "NORTE: INVERNO", 48, bg=ICE, k=k2)
            pill(d, 600, 830, 360, 90, "SUL: VERÃO", 50, bg=ORANGE, fg=WHITE, k=k2)
        paste_crow(img, s(190), s(880) + bob, s(220), gt, angle=tilt * 0.5)
    elif kind == "veloc":
        cx, cy = 540, 470
        orbit(d, cx, cy, 420, 200)
        sun(d, cx - 150, cy, 80, gt)
        a = math.pi + math.sin(gt * 1.6) * 0.25
        ex, ey = cx + math.cos(a) * 420, cy + math.sin(a) * 200
        for k in range(4):
            yy = ey - 30 + k * 20
            d.line([(s(ex + 50), s(yy)), (s(ex + 50 + 60 + k * 15), s(yy))], fill=(255, 255, 255, 150), width=int(s(5)))
        earth(d, ex, ey, 44, gt)
        # velocímetro
        vx, vy, vr = 540, 820, 130
        d.pieslice((s(vx - vr), s(vy - vr), s(vx + vr), s(vy + vr)), 180, 360, fill=(245, 240, 255))
        k = ease_out(min(1, u / 0.6))
        ang = math.radians(180 + 160 * k)
        d.line([(s(vx), s(vy)), (s(vx + math.cos(ang) * (vr - 20)), s(vy + math.sin(ang) * (vr - 20)))], fill=RED, width=int(s(10)))
        d.ellipse((s(vx - 14), s(vy - 14), s(vx + 14), s(vy + 14)), fill=DARKT)
        k2 = ease_back((u - 0.3) / 0.3)
        if k2 > 0: pill(d, 540, 235, 400, 110, "30,3 km/s", 72, k=k2)
        k3 = ease_back((u - 0.55) / 0.3)
        if k3 > 0: pill(d, 540, 920, 440, 90, "+100 mil km/h", 52, bg=RED, fg=WHITE, k=k3)
        paste_crow(img, s(900), s(880) + bob, s(210), gt, angle=tilt * 0.5, flip=True)
    elif kind == "tamanho":
        k = ease_back((u - 0.05) / 0.3)
        if k > 0:
            sun(d, 300, 490, 130 * min(1, k), gt, rays=False)
            sun(d, 780, 490, 126 * min(1, k), gt, rays=False)
        ctext(d, s(300), s(690), "JANEIRO", s(44), WHITE)
        ctext(d, s(780), s(690), "JULHO", s(44), WHITE)
        k2 = ease_back((u - 0.35) / 0.3)
        if k2 > 0: pill(d, 540, 250, 460, 100, "QUASE IGUAL", 62, k=k2)
        k3 = ease_back((u - 0.55) / 0.3)
        if k3 > 0: pill(d, 480, 830, 640, 100, "NÃO OLHE PRO SOL!", 56, bg=RED, fg=WHITE, k=k3)
        paste_crow(img, s(930), s(900) + bob, s(180), gt, angle=tilt * 0.5, flip=True)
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
            lt = SCENES[i]["dur"] * 0.8
            ims.append(L.frame_at(SCENES[i], L.build_text(SCENES[i]), lt, st[i] + lt).resize((540, 960)))
        sh = Image.new("RGB", (540 * 4, 960 * 2)); [sh.paste(im, ((k % 4) * 540, (k // 4) * 960)) for k, im in enumerate(ims)]
        sh.save("outc/sheet.jpg", quality=88)
    else:
        only = [int(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else range(len(SCENES))
        for i in only: C.render_scene(i, st[i])
