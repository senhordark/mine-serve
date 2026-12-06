"""25 sinais de rádio misteriosos (SETI/Allen Telescope Array, ponto antissolar) — 06/12/2026, baseado em make_tardigrado.py."""
import math, sys, os, random
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, sun

RED = (240, 80, 70); DARKT = (40, 30, 70)
GREY = (205, 210, 225); GREY2 = (140, 145, 170); DGREY = (90, 95, 120)
GREEN = (110, 220, 140); CYAN = (110, 220, 255); EARTHB = (70, 140, 220); EARTHG = (90, 180, 110)
PAPER = (245, 240, 225)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="25 sinais misteriosos do espaço!",
         body="Será que são ETs? Vem ver 6 fatos sobre a caça aos extraterrestres!"),
    dict(kind="funil", dur=5.0, label="FATO 01 / 06", title="Só 25 entre 169 milhões",
         body="Quase 170 milhões de sinais filtrados. A origem dos 25 é um mistério."),
    dict(kind="oposto", dur=5.0, label="FATO 02 / 06", title="Do lado oposto ao Sol",
         body="De lá, outro planeta conseguiria ver a Terra passando na frente do Sol."),
    dict(kind="uau", dur=5.0, label="FATO 03 / 06", title="O sinal do \"Uau!\"",
         body="Em 1977, durou 72 segundos. O astrônomo escreveu \"Uau!\" no papel. Nunca mais se repetiu."),
    dict(kind="mensagem", dur=5.0, label="FATO 04 / 06", title="Um recado para as estrelas",
         body="Enviado em 1974, vai levar uns 25 mil anos para chegar ao destino."),
    dict(kind="pulsar", dur=5.0, label="FATO 05 / 06", title="\"Homenzinhos verdes\"",
         body="O 1º pulsar, de 1967, piscava tão certinho que ganhou esse apelido."),
    dict(kind="micro", dur=5.0, label="FATO 06 / 06", title="O culpado: um micro-ondas!",
         body="Na Austrália, sinais estranhos vinham de um forno aberto antes da hora."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual fato te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES

def s(v): return v * S2

def pill(d, cx, cy, w, h, text, size, bg=YELLOW, fg=DARKT, k=1.0):
    k = min(1, k)
    d.rounded_rectangle((s(cx - w / 2 * k), s(cy - h / 2 * k), s(cx + w / 2 * k), s(cy + h / 2 * k)), radius=s(h / 2 * k), fill=bg)
    if k > 0.6: ctext(d, s(cx), s(cy - size * 0.62 * k), text, s(size * k), fg)

def dish(d, x, y, sc=1.0, aim=-35):
    """antena parabólica: x,y = base; aim = ângulo (graus) para onde aponta (0 = direita, -90 = cima)."""
    a = math.radians(aim)
    d.polygon([(s(x - 70 * sc), s(y)), (s(x + 70 * sc), s(y)), (s(x + 18 * sc), s(y - 170 * sc)), (s(x - 18 * sc), s(y - 170 * sc))], fill=GREY2)
    cx, cy = x, y - 190 * sc
    ux, uy = math.cos(a), math.sin(a); px, py = -uy, ux
    R = 150 * sc
    pts = []
    for i in range(21):
        t = -1 + i / 10
        pts.append((s(cx + px * R * t + ux * R * 0.45 * t * t), s(cy + py * R * t + uy * R * 0.45 * t * t)))
    pts += [(s(cx + px * R + ux * R * 0.25), s(cy + py * R + uy * R * 0.25)), (s(cx - px * R + ux * R * 0.25), s(cy - py * R + uy * R * 0.25))]
    d.polygon(pts[:21] + pts[21:][::-1], fill=GREY)
    d.line(pts[:21], fill=WHITE, width=int(s(8 * sc)))
    fx, fy = cx + ux * R * 0.9, cy + uy * R * 0.9
    d.line([(s(cx + px * R * 0.7 + ux * R * 0.3), s(cy + py * R * 0.7 + uy * R * 0.3)), (s(fx), s(fy))], fill=DGREY, width=int(s(6 * sc)))
    d.line([(s(cx - px * R * 0.7 + ux * R * 0.3), s(cy - py * R * 0.7 + uy * R * 0.3)), (s(fx), s(fy))], fill=DGREY, width=int(s(6 * sc)))
    d.ellipse((s(fx - 14 * sc), s(fy - 14 * sc), s(fx + 14 * sc), s(fy + 14 * sc)), fill=YELLOW)
    return fx, fy

def waves(d, x0, y0, x1, y1, gt, col=CYAN, n=4, amp=18, rev=False):
    """ondas de rádio viajando de (x0,y0) para (x1,y1)."""
    L_ = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / L_, (y1 - y0) / L_; px, py = -uy, ux
    for i in range(n):
        ph = (gt * 0.5 + i / n) % 1
        if rev: ph = 1 - ph
        cx, cy = x0 + ux * L_ * ph, y0 + uy * L_ * ph
        pts = []
        for j in range(13):
            t = (j - 6) / 6
            off = math.sin(t * 9 + gt * 8) * amp
            pts.append((s(cx + ux * t * 60 + px * off), s(cy + uy * t * 60 + py * off)))
        d.line(pts, fill=col + (int(255 * (1 - abs(ph - 0.5))),), width=int(s(7)))

def starfield(d, gt, seed=5, n=30, ymax=1000):
    rnd = random.Random(seed)
    for i in range(n):
        px, py = rnd.uniform(0, 1080), rnd.uniform(0, ymax)
        kk = 0.5 + 0.5 * math.sin(gt * 2 + i)
        d.ellipse((s(px - 3), s(py - 3), s(px + 3), s(py + 3)), fill=(255, 255, 255, int(110 + 130 * kk)))

def ground(d, top=930):
    d.rectangle((0, s(top), s(1080), s(1060)), fill=(60, 45, 110))
    d.ellipse((s(-200), s(top - 40), s(700), s(top + 80)), fill=(60, 45, 110))
    d.ellipse((s(400), s(top - 25), s(1300), s(top + 80)), fill=(60, 45, 110))

def microwave(d, x, y, w, h, door, gt):
    d.rounded_rectangle((s(x), s(y), s(x + w), s(y + h)), radius=s(20), fill=(235, 235, 245))
    d.rounded_rectangle((s(x + 20), s(y + 20), s(x + w * 0.7), s(y + h - 20)), radius=s(12), fill=(50, 45, 70))
    if door > 0:
        d.ellipse((s(x + w * 0.35 - 40), s(y + h - 90), s(x + w * 0.35 + 40), s(y + h - 40)), fill=(255, 220, 150, 200))
    # porta abrindo (perspectiva)
    if door > 0:
        dw = w * 0.7 * (1 - door * 0.75)
        d.polygon([(s(x + 20 - dw * 0.1 * door), s(y + 10 - 30 * door)), (s(x + 20 - dw), s(y + 10 - 60 * door)),
                   (s(x + 20 - dw), s(y + h - 10 + 60 * door)), (s(x + 20 - dw * 0.1 * door), s(y + h - 10 + 30 * door))], fill=(200, 205, 220))
    for i in range(4):
        d.ellipse((s(x + w * 0.85 - 14), s(y + 40 + i * 50), s(x + w * 0.85 + 14), s(y + 68 + i * 50)), fill=GREY2)

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        starfield(d, gt, 2, 25, 700)
        ground(d)
        fx, fy = dish(d, 380, 930, 1.3, -40)
        if kind == "hook":
            waves(d, 980, 120, fx, fy, gt, rev=False)
            k = ease_back((u - 0.2) / 0.3)
            if k > 0: pill(d, 760, 330, 300, 110, "ETs?", 70, bg=RED, fg=WHITE, k=k)
            paste_crow(img, s(880), s(720) + bob, s(250), gt, angle=tilt, flip=True)
        else:
            waves(d, 980, 160, fx, fy, gt)
            paste_crow(img, s(860), s(600) + bob, s(280), gt, angle=tilt, flip=True)
        for i, (sx, sy, r) in enumerate([(150, 110, 24), (980, 90, 18), (560, 70, 16)]):
            kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
            star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))
    elif kind == "funil":
        # muitos pontinhos caindo num funil; poucos saem embaixo
        d.polygon([(s(170), s(330)), (s(910), s(330)), (s(600), s(680)), (s(480), s(680))], fill=(255, 255, 255, 60), outline=WHITE)
        d.rectangle((s(480), s(680), s(600), s(760)), fill=(255, 255, 255, 60))
        rnd = random.Random(1)
        for i in range(120):
            ph = (gt * 0.35 + rnd.random()) % 1
            x = rnd.uniform(180, 900); y = 150 + ph * 220
            d.ellipse((s(x - 7), s(y - 7), s(x + 7), s(y + 7)), fill=(CYAN if i % 3 else GREEN) + (210,))
        for i in range(5):
            ph = (gt * 0.6 + i / 5) % 1
            y = 770 + ph * 100
            d.ellipse((s(540 - 13), s(y - 13), s(540 + 13), s(y + 13)), fill=YELLOW)
        p = ease_out(min(1, max(0, (u - 0.05) / 0.4)))
        k = ease_back((u - 0.05) / 0.3)
        if k > 0: pill(d, 540, 250, 620, 100, f"{int(169 * p)} MILHÕES", 62, k=k)
        k2 = ease_back((u - 0.45) / 0.3)
        if k2 > 0: pill(d, 540, 950, 280, 120, "25", 90, bg=RED, fg=WHITE, k=k2)
        paste_crow(img, s(900), s(760) + bob, s(200), gt, angle=tilt * 0.5, flip=True)
    elif kind == "oposto":
        starfield(d, gt, 9, 25)
        sun(d, 150, 460, 85, gt)
        # Terra no meio, antena apontando para a direita
        ex, ey = 470, 460
        d.ellipse((s(ex - 75), s(ey - 75), s(ex + 75), s(ey + 75)), fill=EARTHB)
        d.ellipse((s(ex - 50), s(ey - 40), s(ex + 5), s(ey + 10)), fill=EARTHG)
        d.ellipse((s(ex + 10), s(ey + 15), s(ex + 50), s(ey + 50)), fill=EARTHG)
        # linha tracejada até o outro planeta
        p = ease_out(min(1, max(0, (u - 0.1) / 0.4)))
        x_end = 560 + (830 - 560) * p
        x = 560
        while x < x_end:
            d.line([(s(x), s(ey)), (s(min(x + 26, x_end)), s(ey))], fill=YELLOW, width=int(s(8))); x += 46
        if p > 0.95:
            px_, py_ = 930, ey
            d.ellipse((s(px_ - 70), s(py_ - 70), s(px_ + 70), s(py_ + 70)), fill=(170, 120, 230))
            d.arc((s(px_ - 120), s(py_ - 30), s(px_ + 120), s(py_ + 30)), 200, 340, fill=(230, 200, 255), width=int(s(8)))
            d.arc((s(px_ - 120), s(py_ - 30), s(px_ + 120), s(py_ + 30)), 20, 160, fill=(230, 200, 255), width=int(s(8)))
            ctext(d, s(px_), s(py_ - 160), "?", s(90), WHITE)
        # Terra passando na frente do Sol (visto de lá): mini quadro
        k = ease_back((u - 0.5) / 0.3)
        if k > 0:
            bx, by = 540, 790
            d.rounded_rectangle((s(bx - 230 * k), s(by - 110 * k), s(bx + 230 * k), s(by + 110 * k)), radius=s(30), fill=(20, 15, 50, 200), outline=WHITE, width=int(s(4)))
            if k > 0.9:
                d.ellipse((s(bx - 80), s(by - 80), s(bx + 80), s(by + 80)), fill=(255, 200, 70))
                tx = bx - 120 + ((lt * 60) % 240)
                d.ellipse((s(tx - 16), s(by - 16), s(tx + 16), s(by + 16)), fill=(20, 15, 50))
        paste_crow(img, s(170), s(820) + bob, s(190), gt, angle=tilt * 0.5)
    elif kind == "uau":
        # folha impressa com colunas de caracteres e um círculo vermelho
        k0 = ease_out(min(1, lt / 0.5))
        px0, py0, px1, py1 = 170, 120, 780, 900
        d.rounded_rectangle((s(px0), s(py0 + (1 - k0) * 200), s(px1), s(py1)), radius=s(14), fill=PAPER)
        rnd = random.Random(4)
        chars = "1 1 2 1 1 3 1 1 2 1".split()
        for r in range(13):
            y = py0 + 50 + r * 58
            for c in range(7):
                x = px0 + 50 + c * 80
                ch = str(rnd.choice([1, 1, 1, 2, 1, 3, 1]))
                if c == 4 and 4 <= r <= 9: ch = "ABCDEF"[r - 4] if r != 6 else "Z"
                ctext(d, s(x), s(y), ch, s(40), (70, 70, 90))
        p = ease_out(min(1, max(0, (u - 0.2) / 0.35)))
        if p > 0:
            d.arc((s(px0 + 335), s(py0 + 210), s(px0 + 445), s(py0 + 620)), -90, -90 + 360 * p, fill=RED, width=int(s(9)))
        k = ease_back((u - 0.45) / 0.3)
        if k > 0: pill(d, 700, 170, 300, 120, "Uau!", 80, bg=RED, fg=WHITE, k=k)
        k2 = ease_back((u - 0.6) / 0.3)
        if k2 > 0: pill(d, 470, 980, 460, 110, "72 SEGUNDOS", 60, k=k2)
        paste_crow(img, s(920), s(640) + bob, s(220), gt, angle=tilt * 0.5, flip=True)
    elif kind == "mensagem":
        starfield(d, gt, 11, 25)
        ground(d)
        fx, fy = dish(d, 260, 930, 1.1, -45)
        # aglomerado de estrelas no canto superior direito
        rnd = random.Random(13)
        for i in range(60):
            a = rnd.uniform(0, 6.28); rr = abs(rnd.gauss(0, 55))
            x, y = 880 + math.cos(a) * rr, 170 + math.sin(a) * rr
            r = rnd.uniform(3, 8)
            d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=(255, 245, 200, 230))
        # bloquinhos (pixels da mensagem) viajando
        for i in range(8):
            ph = (gt * 0.3 + i / 8) % 1
            x = fx + (850 - fx) * ph; y = fy + (200 - fy) * ph
            for a_ in range(2):
                for b_ in range(2):
                    if (i + a_ + b_) % 2 == 0:
                        d.rectangle((s(x + a_ * 22), s(y + b_ * 22), s(x + a_ * 22 + 18), s(y + b_ * 22 + 18)), fill=GREEN + (230,))
        k = ease_back((u - 0.4) / 0.3)
        if k > 0: pill(d, 640, 620, 560, 110, "25 MIL ANOS", 64, bg=RED, fg=WHITE, k=k)
        k2 = ease_back((u - 0.15) / 0.3)
        if k2 > 0: pill(d, 640, 470, 260, 90, "1974", 54, k=k2)
        paste_crow(img, s(920), s(830) + bob, s(190), gt, angle=tilt * 0.5, flip=True)
    elif kind == "pulsar":
        starfield(d, gt, 17, 25, 700)
        cx, cy = 540, 400
        a = gt * 3.2
        for sgn in (1, -1):
            ax, ay = math.cos(a) * sgn, math.sin(a) * 0.45 * sgn
            d.polygon([(s(cx), s(cy)), (s(cx + ax * 460 - ay * 60), s(cy + ay * 460 + ax * 60)),
                       (s(cx + ax * 460 + ay * 60), s(cy + ay * 460 - ax * 60))], fill=(150, 230, 255, 120))
        d.ellipse((s(cx - 60), s(cy - 60), s(cx + 60), s(cy + 60)), fill=(220, 245, 255))
        d.ellipse((s(cx - 40), s(cy - 40), s(cx + 40), s(cy + 40)), fill=WHITE)
        # gráfico de pulsos regulares
        gy = 800
        d.rounded_rectangle((s(120), s(gy - 120), s(960), s(gy + 60)), radius=s(24), fill=(20, 15, 50, 180))
        pts = []
        off = (gt * 160) % 160
        for x in range(140, 941, 4):
            v = 0
            ph = ((x + off) % 160)
            if 70 < ph < 90: v = 90 * math.sin((ph - 70) / 20 * math.pi)
            pts.append((s(x), s(gy + 20 - v)))
        d.line(pts, fill=GREEN, width=int(s(7)))
        k = ease_back((u - 0.35) / 0.3)
        if k > 0: pill(d, 540, 960, 520, 110, "TIC... TIC... TIC", 56, bg=GREEN, fg=DARKT, k=k)
        paste_crow(img, s(160), s(330) + bob, s(190), gt, angle=tilt * 0.5)
    elif kind == "micro":
        ground(d, 950)
        dish(d, 300, 950, 1.0, -60)
        door = min(1, max(0, (u - 0.15) / 0.25))
        microwave(d, 620, 640, 330, 230, door, gt)
        if door > 0.5:
            waves(d, 700, 640, 330, 400, gt, col=(255, 210, 120), n=3, amp=16)
        k = ease_back((u - 0.4) / 0.3)
        if k > 0: pill(d, 640, 180, 520, 110, "MICRO-ONDAS!", 62, bg=RED, fg=WHITE, k=k)
        paste_crow(img, s(900), s(470) + bob, s(180), gt, angle=tilt * 0.5, flip=True)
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
