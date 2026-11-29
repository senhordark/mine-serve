"""Jacarés (29/11/2026) — baseado em make_venus.py (mesmo corvo, fundo roxo, 6 fatos)."""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, sun, thermo, sea, lerp

RED = (240, 80, 70); BLUE = (70, 140, 240); DBLUE = (40, 80, 170)
CAI = (96, 128, 74); CAI2 = (70, 98, 56); BELLY = (196, 190, 130); DARKT = (40, 30, 70)
ACU = (52, 60, 48); ACU2 = (36, 42, 34); EGG = (245, 238, 220); MUD = (120, 86, 56); WATER = (60, 140, 190)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="O jacaré viralizou! 6 fatos sobre ele",
         body="Ele nadou pertinho dos turistas no Mato Grosso do Sul."),
    dict(kind="ninho", dur=5.0, label="FATO 01 / 06", title="O calor decide o sexo",
         body="Ninho mais quente dá mais machos; mais frio, mais fêmeas."),
    dict(kind="ovo", dur=5.0, label="FATO 02 / 06", title="Eles conversam dentro do ovo",
         body="E a mãe ajuda os filhotes a sair do ninho e chegar na água."),
    dict(kind="dentes", dur=5.0, label="FATO 03 / 06", title="Dente perdido? Nasce outro",
         body="Mais de 70 dentes. Um parente americano troca cada um até 50 vezes."),
    dict(kind="mergulho", dur=5.0, label="FATO 04 / 06", title="Mais de 1 hora sem respirar",
         body="Ele fica debaixo d'água sem precisar subir."),
    dict(kind="pantanal", dur=5.0, label="FATO 05 / 06", title="Milhões no Pantanal",
         body="Em alguns lugares, mais de 100 jacarés por km²."),
    dict(kind="acu", dur=5.0, label="FATO 06 / 06", title="O gigante: jacaré-açu",
         body="Na Amazônia, passa de 4 metros e 400 quilos."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual fato te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES

def s(v): return v * S2

def caiman(d, x, y, Lg, gt, col=CAI, col2=CAI2, flip=False, jaw=0.0):
    """jacaré de lado; x,y = centro do corpo; Lg = comprimento total."""
    k = -1 if flip else 1
    u = Lg / 600.0
    P = lambda dx, dy: (s(x + k * dx * u), s(y + dy * u))
    sw = math.sin(gt * 2.2) * 14
    # cauda
    d.polygon([P(-110, -40), P(-300, -10 + sw * 0.5), P(-330, 0 + sw), P(-300, 12 + sw * 0.5), P(-110, 45)], fill=col)
    for i in range(5):
        tx = -140 - i * 36
        d.polygon([P(tx, -30 + i * 5), P(tx - 14, -52 + i * 6 + sw * i / 6), P(tx - 28, -26 + i * 5)], fill=col2)
    # patas
    for lx in (-80, 90):
        d.polygon([P(lx - 18, 30), P(lx - 30, 78), P(lx + 10, 82), P(lx + 18, 30)], fill=col2)
    # corpo
    d.ellipse((min(P(-150, -55)[0], P(150, 55)[0]), s(y - 55 * u), max(P(-150, -55)[0], P(150, 55)[0]), s(y + 55 * u)), fill=col)
    d.chord((min(P(-140, -20)[0], P(140, 50)[0]), s(y - 20 * u), max(P(-140, -20)[0], P(140, 50)[0]), s(y + 54 * u)), 0, 180, fill=BELLY)
    for i in range(6):
        bx = -110 + i * 42
        d.polygon([P(bx, -48), P(bx + 12, -66), P(bx + 24, -48)], fill=col2)
    # cabeça: mandíbula superior e inferior
    a = jaw * 22
    d.polygon([P(130, -40), P(200, -46), P(300, -26), P(300, -6), P(130, 6)], fill=col)
    ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
    def J(dx, dy):
        rx, ry = dx - 150, dy
        return P(150 + rx * ca - ry * sa * 0, ry + rx * sa)
    d.polygon([J(140, 4), J(296, 2), J(296, 16), J(150, 30)], fill=col2)
    for i in range(6):
        tx = 170 + i * 22
        d.polygon([P(tx, -6), P(tx + 6, 8), P(tx + 12, -6)], fill=WHITE)
    # olho
    d.ellipse((min(P(168, -64)[0], P(200, -34)[0]), s(y - 64 * u), max(P(168, -64)[0], P(200, -34)[0]), s(y - 34 * u)), fill=col)
    ex = P(184, -50)[0]
    d.ellipse((ex - s(10 * u), s(y - 60 * u), ex + s(10 * u), s(y - 40 * u)), fill=(240, 220, 80))
    d.ellipse((ex - s(3 * u), s(y - 58 * u), ex + s(3 * u), s(y - 42 * u)), fill=(20, 20, 20))
    nx = P(290, -30)[0]
    d.ellipse((nx - s(8 * u), s(y - 34 * u), nx + s(8 * u), s(y - 22 * u)), fill=col2)

def head_float(d, x, y, sc, gt, col=CAI):
    """só olhos e focinho na superfície da água."""
    d.rounded_rectangle((s(x - 30 * sc), s(y - 10 * sc), s(x + 110 * sc), s(y + 14 * sc)), radius=s(12 * sc), fill=col)
    for ex in (0, 34):
        d.ellipse((s(x + ex - 15 * sc), s(y - 26 * sc), s(x + ex + 15 * sc), s(y + 4 * sc)), fill=col)
        d.ellipse((s(x + ex - 7 * sc), s(y - 20 * sc), s(x + ex + 7 * sc), s(y - 6 * sc)), fill=(240, 220, 80))
        d.ellipse((s(x + ex - 2 * sc), s(y - 19 * sc), s(x + ex + 2 * sc), s(y - 7 * sc)), fill=(20, 20, 20))
    d.ellipse((s(x + 92 * sc), s(y - 18 * sc), s(x + 116 * sc), s(y)), fill=col)

def pill(d, cx, cy, w, h, text, size, bg=YELLOW, fg=DARKT, k=1.0):
    k = min(1, k)
    d.rounded_rectangle((s(cx - w / 2 * k), s(cy - h / 2 * k), s(cx + w / 2 * k), s(cy + h / 2 * k)), radius=s(h / 2 * k), fill=bg)
    if k > 0.6: ctext(d, s(cx), s(cy - size * 0.62 * k), text, s(size * k), fg)

def bubble(d, x, y, w, h, text, size):
    d.rounded_rectangle((s(x - w / 2), s(y - h / 2), s(x + w / 2), s(y + h / 2)), radius=s(h / 2), fill=WHITE)
    d.polygon([(s(x - 20), s(y + h / 2 - 4)), (s(x + 6), s(y + h / 2 - 4)), (s(x - 30), s(y + h / 2 + 34))], fill=WHITE)
    ctext(d, s(x), s(y - size * 0.62), text, s(size), DARKT)

def egg(d, x, y, r, rot=0.0, crack=False):
    d.ellipse((s(x - r), s(y - r * 1.3), s(x + r), s(y + r * 1.3)), fill=EGG)
    if crack:
        d.line([(s(x - r * 0.8), s(y - r * 0.2)), (s(x - r * 0.3), s(y - r * 0.5)), (s(x), s(y - r * 0.1)),
                (s(x + r * 0.4), s(y - r * 0.5)), (s(x + r * 0.8), s(y - r * 0.2))], fill=(120, 100, 80), width=int(s(5)))

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        d.rectangle((s(0), s(560), lw, lh), fill=(0, 0, 0, 0))
        sea(d, 640, gt, col=WATER + (230,), amp=10)
        # canoa
        cx = 330 + math.sin(gt * 0.6) * 20
        d.polygon([(s(cx - 230), s(600)), (s(cx + 230), s(600)), (s(cx + 170), s(680)), (s(cx - 170), s(680))], fill=(170, 100, 55))
        d.line([(s(cx - 230), s(600)), (s(cx + 230), s(600))], fill=(120, 70, 40), width=int(s(14)))
        # jacaré ao lado
        hx = 640 + 40 * math.sin(gt * 0.5)
        for i in range(3):
            rr = 60 + ((gt * 40 + i * 50) % 150)
            d.ellipse((s(hx + 40 - rr), s(700 - rr * 0.22), s(hx + 40 + rr), s(700 + rr * 0.22)), outline=(220, 240, 255, int(160 * (1 - (rr - 60) / 150))), width=int(s(4)))
        head_float(d, hx, 700, 2.0, gt)
        paste_crow(img, s(330), s(420) + bob, s(420), gt, angle=tilt)
        if kind == "hook":
            k = ease_back((u - 0.2) / 0.3)
            if k > 0: pill(d, 820, 200, 360, 110, "VIRALIZOU!", 64, bg=RED, fg=WHITE, k=k)
        for i, (sx, sy, r) in enumerate([(150, 120, 24), (980, 420, 18), (620, 80, 16)]):
            kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
            star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))
    elif kind == "ninho":
        d.chord((s(140), s(560), s(720), s(1040)), 180, 360, fill=MUD)
        for i in range(14):
            a = math.pi + i * math.pi / 13
            d.line([(s(430 + 300 * math.cos(a)), s(800 + 250 * math.sin(a))), (s(430 + 250 * math.cos(a + 0.2)), s(800 + 210 * math.sin(a + 0.2)))], fill=(160, 130, 70), width=int(s(10)))
        for (ex, ey) in [(330, 730), (430, 700), (530, 730), (380, 780), (480, 780)]:
            egg(d, ex, ey, 42)
        lvl = 0.5 + 0.4 * math.sin(gt * 1.5)
        thermo(d, 860, 140, 560, lvl)
        k1 = ease_back((u - 0.15) / 0.3); k2 = ease_back((u - 0.35) / 0.3)
        if k1 > 0: pill(d, 400, 210, 520, 110, "QUENTE: MACHOS", 56, bg=RED, fg=WHITE, k=k1)
        if k2 > 0: pill(d, 400, 360, 520, 110, "FRIO: FÊMEAS", 56, bg=(120, 180, 250), fg=DARKT, k=k2)
        paste_crow(img, s(860), s(860) + bob, s(300), gt, angle=tilt * 0.5, flip=True)
    elif kind == "ovo":
        sea(d, 860, gt, col=WATER + (220,), amp=10)
        for i, (ex, ey) in enumerate([(220, 520), (420, 560), (620, 520)]):
            w = math.sin(gt * 9 + i * 2) * 6
            egg(d, ex + w, ey, 70, crack=(i == 1))
        k1 = ease_back((u - 0.1) / 0.3); k2 = ease_back((u - 0.3) / 0.3)
        if k1 > 0: bubble(d, 220, 340, 200 * min(1, k1), 100, "oi!", 54)
        if k2 > 0: bubble(d, 620, 340, 230 * min(1, k2), 100, "mãe!", 54)
        # mãe e filhote
        caiman(d, 560, 820, 520, gt)
        bx = 880 - 60 * ease_out(min(1, u / 0.8))
        caiman(d, bx, 900, 150, gt + 1)
        paste_crow(img, s(900), s(330) + bob, s(280), gt, angle=tilt * 0.5, flip=True)
    elif kind == "dentes":
        # boca aberta grande
        cx, cy = 480, 560
        op = 0.5 + 0.5 * math.sin(gt * 1.6)
        top = [(s(cx - 360), s(cy)), (s(cx + 380), s(cy - 40 - 80 * op)), (s(cx + 380), s(cy - 140 - 80 * op)), (s(cx - 300), s(cy - 220))]
        bot = [(s(cx - 360), s(cy + 20)), (s(cx + 380), s(cy + 60 + 80 * op)), (s(cx + 380), s(cy + 150 + 80 * op)), (s(cx - 300), s(cy + 220))]
        d.polygon(top, fill=CAI); d.polygon(bot, fill=CAI2)
        d.polygon([(s(cx - 340), s(cy + 5)), (s(cx + 370), s(cy - 40 - 80 * op)), (s(cx + 370), s(cy + 60 + 80 * op))], fill=(200, 110, 120))
        for i in range(10):
            t = i / 9
            x = cx - 300 + 660 * t
            yt = cy - 10 - (30 + 80 * op) * t
            yb = cy + 30 + (30 + 80 * op) * t
            d.polygon([(s(x - 16), s(yt)), (s(x), s(yt + 44)), (s(x + 16), s(yt))], fill=WHITE)
            if i != 5:
                d.polygon([(s(x - 16), s(yb)), (s(x), s(yb - 44)), (s(x + 16), s(yb))], fill=WHITE)
        # dente novo subindo
        g = ease_out(min(1, max(0, (u - 0.2) / 0.5)))
        x = cx - 300 + 660 * 5 / 9; yb = cy + 30 + (30 + 80 * op) * 5 / 9
        d.polygon([(s(x - 16), s(yb)), (s(x), s(yb - 44 * g)), (s(x + 16), s(yb))], fill=(255, 240, 150))
        k1 = ease_back((u - 0.15) / 0.3); k2 = ease_back((u - 0.4) / 0.3)
        if k1 > 0: pill(d, 300, 900, 380, 110, "+70 dentes", 62, k=k1)
        if k2 > 0: pill(d, 700, 250, 420, 110, "até 50 trocas", 58, bg=(245, 240, 255), k=k2)
        paste_crow(img, s(880), s(880) + bob, s(280), gt, angle=tilt * 0.5, flip=True)
    elif kind == "mergulho":
        d.rectangle((s(40), s(200), s(1040), s(1040)), fill=(40, 110, 170, 170))
        for k2 in range(5):
            d.rectangle((s(40), s(200 + k2 * 168), s(1040), s(368 + k2 * 168)), fill=(10, 30, 70, 20 + k2 * 18))
        sea(d, 200, gt, col=(130, 200, 240, 200), amp=10, y1=214)
        for i in range(6):
            p = (gt * 0.25 + i * 0.17) % 1
            bx = 760 + 20 * math.sin(gt * 2 + i); by = 640 - 420 * p
            d.ellipse((s(bx - 9), s(by - 9), s(bx + 9), s(by + 9)), outline=(220, 240, 255, int(200 * (1 - p))), width=int(s(4)))
        caiman(d, 480, 680 + math.sin(gt) * 10, 640, gt)
        # relógio
        cx, cy, r = 820, 380, 110
        d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), fill=(245, 240, 255))
        a = gt * 2.5
        d.line([(s(cx), s(cy)), (s(cx + 80 * math.sin(a)), s(cy - 80 * math.cos(a)))], fill=DARKT, width=int(s(10)))
        d.line([(s(cx), s(cy)), (s(cx + 50 * math.sin(a / 12)), s(cy - 50 * math.cos(a / 12)))], fill=RED, width=int(s(12)))
        k = ease_back((u - 0.25) / 0.3)
        if k > 0: pill(d, 300, 320, 360, 120, "+1 hora", 76, k=k)
        paste_crow(img, s(190), s(960) + bob, s(220), gt, angle=tilt * 0.5)
    elif kind == "pantanal":
        sea(d, 300, gt, col=WATER + (200,), amp=8)
        for i in range(16):
            row, col_ = divmod(i, 4)
            x = 120 + col_ * 240 + (row % 2) * 110 + 10 * math.sin(gt + i)
            y = 400 + row * 160
            sc = 0.9 + row * 0.25
            if (i * 0.06) < u * 1.2:
                head_float(d, x, y, sc, gt + i)
        k = ease_back((u - 0.3) / 0.3)
        if k > 0: pill(d, 540, 190, 480, 130, "MILHÕES", 86, bg=YELLOW, k=k)
        paste_crow(img, s(920), s(160) + bob, s(220), gt, angle=tilt * 0.5, flip=True)
    elif kind == "acu":
        g = ease_out(min(1, u / 0.6))
        caiman(d, 520, 620, 300 + 560 * g, gt, col=ACU, col2=ACU2)
        # régua
        y = 900
        d.rounded_rectangle((s(100), s(y), s(980), s(y + 40)), radius=s(10), fill=YELLOW)
        for i in range(5):
            x = 100 + i * 220
            d.line([(s(x), s(y)), (s(x), s(y + 40))], fill=DARKT, width=int(s(6)))
            ctext(d, s(x), s(y + 50), f"{i} m", s(40), WHITE)
        k1 = ease_back((u - 0.35) / 0.3); k2 = ease_back((u - 0.5) / 0.3)
        if k1 > 0: pill(d, 300, 220, 360, 120, "+4 m", 80, k=k1)
        if k2 > 0: pill(d, 720, 220, 380, 120, "+400 kg", 76, bg=RED, fg=WHITE, k=k2)
        paste_crow(img, s(920), s(420) + bob, s(220), gt, angle=tilt * 0.5, flip=True)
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
