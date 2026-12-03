"""Guepardo (Dia Internacional do Guepardo, 04/12) — 03/12/2026, baseado em make_leao.py (mesmo corvo, fundo roxo, 6 fatos)."""
import math, sys, os, random
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, sun, lerp

RED = (240, 80, 70); DARKT = (40, 30, 70)
GOLD = (232, 176, 80); GOLD2 = (206, 146, 60); BELLY = (250, 230, 190); SPOT = (45, 32, 28)
GRASS = (150, 170, 70); SAV = (214, 176, 90); SAV2 = (190, 150, 70)
SILVER = (205, 208, 215); CUBC = (120, 110, 100); BADGER = (40, 36, 40)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="Amanhã é o Dia do Guepardo!",
         body="O animal terrestre mais rápido do planeta. Vem ver 6 fatos!"),
    dict(kind="veloc", dur=5.0, label="FATO 01 / 06", title="0 a quase 100 km/h",
         body="Em cerca de 3 segundos. Mais rápido que a maioria dos carros!"),
    dict(kind="folego", dur=5.0, label="FATO 02 / 06", title="Fôlego curto",
         body="Uma corrida na velocidade máxima dura só uns 20 a 30 segundos."),
    dict(kind="rugir", dur=5.0, label="FATO 03 / 06", title="Ele não ruge!",
         body="O guepardo ronrona e solta um som que parece piado de passarinho."),
    dict(kind="lagrimas", dur=5.0, label="FATO 04 / 06", title="As \"lágrimas\" pretas",
         body="As listras sob os olhos podem diminuir o brilho do sol na caça."),
    dict(kind="cauda", dur=5.0, label="FATO 05 / 06", title="Cauda = leme",
         body="Ela equilibra o corpo e ajuda nas curvas fechadas em plena corrida."),
    dict(kind="filhote", dur=5.0, label="FATO 06 / 06", title="Filhote disfarçado",
         body="Uma \"juba\" prateada nas costas camufla e pode imitar o texugo-do-mel."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual fato te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES

def s(v): return v * S2

def cheetah(d, x, y, Lg, gt, flip=False, run=0.0, cub=False, tail_curve=0.0, hl_tail=False):
    """guepardo de lado, desenho original; x,y = centro do corpo; Lg ~ comprimento; run 0..1 = galope."""
    k = -1 if flip else 1
    u = Lg / 500.0
    P = lambda dx, dy: (s(x + k * dx * u), s(y + dy * u))
    def E_(cx, cy, rx, ry, fill):
        a, b = P(cx - rx, cy - ry), P(cx + rx, cy + ry)
        d.ellipse((min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1])), fill=fill)
    col = CUBC if cub else GOLD
    ph = gt * 9
    bh = 52
    # cauda longa com anéis (curva para cima ou para o lado)
    sw = math.sin(gt * 2.0) * 10 * (1 - run) + tail_curve
    n = 14
    pts = []
    for i in range(n):
        t = i / (n - 1)
        pts.append((-210 - 220 * t, -5 + 40 * t ** 1.3 * (1 - abs(tail_curve) / 120) - sw * t * t - 70 * t ** 2 * run))
    if hl_tail:
        for (px, py) in pts: E_(px, py, 22, 22, YELLOW)
    for i, (px, py) in enumerate(pts):
        r = 12 - 3 * i / n
        E_(px, py, r, r, SPOT if (i >= n - 5 and i % 2 == 0) else col)
    E_(pts[-1][0], pts[-1][1], 12, 12, (250, 250, 250) if not cub else SPOT)
    # patas longas e finas
    legs = [(-150, 0.0), (-110, 2.2), (120, 1.1), (160, 3.3)]
    for lx, off in legs:
        a = math.sin(ph + off) * 0.7 * run
        L1 = (bh + 140) * u
        x0, y0 = s(x + k * lx * u), s(y + 10 * u)
        x1 = x0 + k * s(math.sin(a) * L1 / u * u) ; y1 = y0 + s(math.cos(a) * L1)
        c = GOLD2 if lx in (-110, 160) else col
        d.line([(x0, y0), (x1, y1)], fill=c, width=int(s(30 * u)))
        d.ellipse((x1 - s(18 * u), y1 - s(10 * u), x1 + s(18 * u), y1 + s(12 * u)), fill=c)
    # corpo esguio
    E_(0, 0, 230, bh, col)
    E_(20, bh * 0.45, 170, bh * 0.45, BELLY if not cub else (150, 140, 130))
    # peito mais alto
    E_(150, -10, 90, bh + 8, col)
    rnd = random.Random(5)
    if not cub:
        for i in range(34):
            rx, ry = rnd.uniform(-210, 220), rnd.uniform(-bh * 0.8, bh * 0.4)
            E_(rx, ry, 7, 7, SPOT)
    else:
        # manto prateado nas costas
        for i in range(16):
            mx = -200 + i * 26
            E_(mx, -bh * 0.85, 26, 24, SILVER)
        E_(0, -bh * 0.75, 220, 22, SILVER)
    # cabeça pequena e redonda
    hx, hy = 290, -60
    hr = 1.25 if cub else 1.0
    E_(hx - 40, hy + 20, 60, 50, col)  # pescoço
    if cub:
        E_(hx - 40, hy - 25, 50, 30, SILVER)
    for ex in (-34, 22):
        E_(hx + ex * hr, hy - 50 * hr, 16 * hr, 16 * hr, col); E_(hx + ex * hr, hy - 48 * hr, 8 * hr, 8 * hr, SPOT)
    E_(hx, hy, 60 * hr, 52 * hr, col)
    E_(hx + 42 * hr, hy + 18 * hr, 30 * hr, 22 * hr, BELLY if not cub else (170, 160, 150))
    E_(hx + 64 * hr, hy + 6 * hr, 10 * hr, 8 * hr, SPOT)
    ex, ey = hx + 22 * hr, hy - 12 * hr
    E_(ex, ey, 11 * hr, 11 * hr, (240, 180, 60)); E_(ex + 2, ey, 5 * hr, 8 * hr, (20, 20, 20))
    # "lágrima" preta
    d.line([P(ex + 4 * hr, ey + 8 * hr), P(ex + 18 * hr, ey + 30 * hr), P(ex + 34 * hr, ey + 44 * hr)], fill=SPOT, width=int(s(7 * u * hr)))
    if not cub:
        for i in range(5):
            E_(hx - 30 + rnd.uniform(-15, 15), hy - 20 + rnd.uniform(-15, 20), 5, 5, SPOT)

def cheetah_face(d, cx, cy, R, gt, hl=0.0, mouth_open=0.0):
    """rosto de frente, original, com as 'lágrimas' pretas; hl 0..1 destaca as listras."""
    for ex in (-1, 1):
        d.ellipse((s(cx + ex * R * 0.62 - R * 0.2), s(cy - R * 0.95), s(cx + ex * R * 0.62 + R * 0.2), s(cy - R * 0.55)), fill=GOLD)
        d.ellipse((s(cx + ex * R * 0.62 - R * 0.1), s(cy - R * 0.86), s(cx + ex * R * 0.62 + R * 0.1), s(cy - R * 0.64)), fill=SPOT)
    d.ellipse((s(cx - R * 0.85), s(cy - R * 0.8), s(cx + R * 0.85), s(cy + R * 0.85)), fill=GOLD)
    rnd = random.Random(11)
    for i in range(16):
        a = rnd.uniform(0, 2 * math.pi); rr = rnd.uniform(0.45, 0.75)
        px, py = cx + math.cos(a) * R * rr, cy - R * 0.15 + math.sin(a) * R * rr * 0.6
        if py < cy - R * 0.25 or abs(px - cx) > R * 0.5:
            d.ellipse((s(px - R * 0.035), s(py - R * 0.035), s(px + R * 0.035), s(py + R * 0.035)), fill=SPOT)
    d.ellipse((s(cx - R * 0.45), s(cy + R * 0.05), s(cx + R * 0.45), s(cy + R * 0.7)), fill=BELLY)
    blink = (gt % 3.4) < 0.12
    for ex in (-1, 1):
        x0 = cx + ex * R * 0.32; y0 = cy - R * 0.2
        if blink:
            d.line([(s(x0 - R * 0.13), s(y0)), (s(x0 + R * 0.13), s(y0))], fill=SPOT, width=int(s(6)))
        else:
            d.ellipse((s(x0 - R * 0.14), s(y0 - R * 0.11), s(x0 + R * 0.14), s(y0 + R * 0.11)), fill=(255, 236, 170), outline=SPOT, width=int(s(4)))
            d.ellipse((s(x0 - R * 0.05), s(y0 - R * 0.1), s(x0 + R * 0.05), s(y0 + R * 0.1)), fill=(20, 20, 20))
            d.ellipse((s(x0 + R * 0.03), s(y0 - R * 0.07), s(x0 + R * 0.07), s(y0 - R * 0.03)), fill=(255, 255, 255))
        # lágrima: do canto do olho até a boca
        pts = [(s(x0 - ex * R * 0.08), s(y0 + R * 0.1)), (s(x0 - ex * R * 0.06), s(y0 + R * 0.35)), (s(x0 - ex * R * 0.16), s(y0 + R * 0.62))]
        if hl > 0:
            d.line(pts, fill=(255, 214, 102, int(200 * hl)), width=int(s(R * 0.12)))
        d.line(pts, fill=SPOT, width=int(s(R * 0.06)))
    d.polygon([(s(cx - R * 0.12), s(cy + R * 0.08)), (s(cx + R * 0.12), s(cy + R * 0.08)), (s(cx), s(cy + R * 0.24))], fill=SPOT)
    d.line([(s(cx), s(cy + R * 0.24)), (s(cx), s(cy + R * 0.36))], fill=SPOT, width=int(s(4)))
    if mouth_open > 0:
        mh = R * 0.18 * mouth_open
        d.ellipse((s(cx - R * 0.12), s(cy + R * 0.38), s(cx + R * 0.12), s(cy + R * 0.38 + mh)), fill=(120, 40, 50))

def pill(d, cx, cy, w, h, text, size, bg=YELLOW, fg=DARKT, k=1.0):
    k = min(1, k)
    d.rounded_rectangle((s(cx - w / 2 * k), s(cy - h / 2 * k), s(cx + w / 2 * k), s(cy + h / 2 * k)), radius=s(h / 2 * k), fill=bg)
    if k > 0.6: ctext(d, s(cx), s(cy - size * 0.62 * k), text, s(size * k), fg)

def grass(d, y, gt, col=SAV, col2=SAV2, n=40):
    d.rectangle((0, s(y), s(1080), s(1100)), fill=col)
    rnd = random.Random(3)
    for i in range(n):
        gx = rnd.uniform(0, 1080); h_ = rnd.uniform(50, 110); sw = math.sin(gt * 1.6 + i) * 8
        d.polygon([(s(gx - 10), s(y + 10)), (s(gx + 10), s(y + 10)), (s(gx + sw), s(y - h_))], fill=col2 if i % 2 else col)

def speed_lines(d, x, y, gt, n=5, L_=160):
    for i in range(n):
        yy = y + i * 40 - n * 20; off = (gt * 900 + i * 70) % 120
        d.line([(s(x - L_ - off), s(yy)), (s(x - off), s(yy))], fill=(255, 255, 255, 170), width=int(s(8)))

def gauge(d, cx, cy, r, val, vmax=100):
    d.pieslice((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), 180, 360, fill=(255, 255, 255, 235))
    d.pieslice((s(cx - r * 0.82), s(cy - r * 0.82), s(cx + r * 0.82), s(cy + r * 0.82)), 180, 360, fill=(60, 40, 110))
    for i in range(11):
        a = math.pi + math.pi * i / 10
        d.line([(s(cx + math.cos(a) * r * 0.7), s(cy + math.sin(a) * r * 0.7)), (s(cx + math.cos(a) * r * 0.8), s(cy + math.sin(a) * r * 0.8))], fill=WHITE, width=int(s(5)))
    a = math.pi + math.pi * min(1, val / vmax)
    d.line([(s(cx), s(cy)), (s(cx + math.cos(a) * r * 0.75), s(cy + math.sin(a) * r * 0.75))], fill=RED, width=int(s(12)))
    d.ellipse((s(cx - 20), s(cy - 20), s(cx + 20), s(cy + 20)), fill=RED)
    ctext(d, s(cx), s(cy - r * 0.48), f"{int(val)}", s(r * 0.34), YELLOW)
    ctext(d, s(cx), s(cy + 18), "km/h", s(44), WHITE)

def badger(d, x, y, sc, flip=False):
    k = -1 if flip else 1
    P = lambda dx, dy: (s(x + k * dx * sc), s(y + dy * sc))
    def E_(cx, cy, rx, ry, fill):
        a, b = P(cx - rx, cy - ry), P(cx + rx, cy + ry)
        d.ellipse((min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1])), fill=fill)
    for lx in (-80, -40, 50, 90):
        E_(lx, 60, 18, 30, BADGER)
    E_(0, 0, 130, 65, BADGER)
    E_(-145, -10, 30, 14, BADGER)
    E_(120, 10, 55, 45, BADGER)
    E_(-10, -45, 130, 26, SILVER)       # faixa prateada nas costas
    E_(110, -20, 45, 22, SILVER)
    E_(150, 15, 8, 8, (240, 240, 240))

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        d.chord((s(-200), s(820), s(1280), s(1300)), 180, 360, fill=GRASS + (200,))
        if kind == "hook":
            speed_lines(d, 230, 640, gt)
            cheetah(d, 470, 650 + math.sin(gt * 9) * 12, 420, gt, run=1.0)
            k = ease_back((u - 0.2) / 0.3)
            if k > 0: pill(d, 340, 200, 580, 110, "4 DE DEZEMBRO", 58, bg=RED, fg=WHITE, k=k)
            paste_crow(img, s(900), s(330) + bob, s(240), gt, angle=tilt, flip=True)
        else:
            cheetah(d, 420, 720, 440, gt)
            paste_crow(img, s(880), s(380) + bob, s(300), gt, angle=tilt, flip=True)
        for i, (sx, sy, r) in enumerate([(150, 110, 24), (980, 110, 18), (620, 70, 16)]):
            kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
            star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))
    elif kind == "veloc":
        p = ease_out(min(1, max(0, (u - 0.1) / 0.45)))
        gauge(d, 540, 420, 300, 98 * p)
        grass(d, 820, gt, n=30)
        speed_lines(d, 300, 720, gt, n=4)
        cheetah(d, 520, 700 + math.sin(gt * 9) * 10, 300, gt, run=1.0)
        k = ease_back((u - 0.55) / 0.3)
        if k > 0: pill(d, 540, 960, 480, 100, "~3 SEGUNDOS", 60, bg=RED, fg=WHITE, k=k)
        paste_crow(img, s(140), s(180) + bob, s(160), gt, angle=tilt * 0.5)
    elif kind == "folego":
        # cronômetro esvaziando
        cx, cy, r = 540, 400, 220
        p = min(1, u / 0.85)
        d.ellipse((s(cx - r - 14), s(cy - r - 14), s(cx + r + 14), s(cy + r + 14)), fill=WHITE)
        d.rectangle((s(cx - 30), s(cy - r - 70), s(cx + 30), s(cy - r - 10)), fill=WHITE)
        d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), fill=(60, 40, 110))
        d.pieslice((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), -90 + 360 * p, 270, fill=lerp((110, 200, 110), RED, p))
        secs = int(30 * (1 - p))
        ctext(d, s(cx), s(cy - 80), f"{secs}s", s(140), WHITE)
        tired = p > 0.75
        cheetah(d, 480, 800, 300, gt, run=0.0 if tired else 1.0)
        if tired:
            for i in range(3):
                yy = 640 - ((gt * 80 + i * 40) % 120)
                d.ellipse((s(700 + i * 30 - 12), s(yy - 12), s(700 + i * 30 + 12), s(yy + 12)), fill=(200, 230, 255, 200))
        k = ease_back((u - 0.3) / 0.3)
        if k > 0: pill(d, 540, 990, 440, 100, "20 A 30 s", 60, k=k)
        paste_crow(img, s(900), s(170) + bob, s(150), gt, angle=tilt * 0.5, flip=True)
    elif kind == "rugir":
        cheetah_face(d, 540, 560, 280, gt, mouth_open=0.5 + 0.5 * abs(math.sin(gt * 6)))
        # "ROAR" riscado
        k = ease_back((u - 0.1) / 0.3)
        if k > 0:
            pill(d, 260, 170, 400, 100, "RUGIDO", 54, bg=WHITE, fg=DARKT, k=k)
            if k > 0.8:
                d.line([(s(70), s(220)), (s(450), s(120))], fill=RED, width=int(s(14)))
                d.line([(s(70), s(120)), (s(450), s(220))], fill=RED, width=int(s(14)))
        k2 = ease_back((u - 0.35) / 0.3)
        if k2 > 0:
            pill(d, 810, 170, 380, 100, "PIU! PIU!", 56, k=k2)
            for i in range(3):
                nx = 760 + i * 80; ny = 330 - ((gt * 60 + i * 30) % 60)
                d.ellipse((s(nx - 16), s(ny - 12), s(nx + 16), s(ny + 12)), fill=YELLOW)
                d.line([(s(nx + 14), s(ny)), (s(nx + 14), s(ny - 60))], fill=YELLOW, width=int(s(6)))
        k3 = ease_back((u - 0.6) / 0.3)
        if k3 > 0: pill(d, 540, 990, 480, 100, "E RONRONA", 58, bg=RED, fg=WHITE, k=k3)
        paste_crow(img, s(140), s(760) + bob, s(160), gt, angle=tilt * 0.5)
    elif kind == "lagrimas":
        sun(d, 900, 150, 80, gt)
        hl = ease_out(min(1, max(0, (u - 0.25) / 0.3))) * (0.6 + 0.4 * math.sin(gt * 5))
        cheetah_face(d, 520, 560, 320, gt, hl=hl)
        k = ease_back((u - 0.5) / 0.3)
        if k > 0: pill(d, 540, 1000, 520, 100, "MENOS BRILHO", 60, k=k)
        paste_crow(img, s(140), s(200) + bob, s(150), gt, angle=tilt * 0.5)
    elif kind == "cauda":
        grass(d, 860, gt, n=30)
        # trajetória em curva
        pts = [(s(150 + 780 * t), s(820 - 520 * math.sin(math.pi * t) * 0.9)) for t in [i / 30 for i in range(31)]]
        g = ease_out(min(1, u / 0.7))
        n = max(2, int(31 * g))
        for i in range(0, n - 1, 2):
            d.line([pts[i], pts[i + 1]], fill=(255, 255, 255, 200), width=int(s(10)))
        if n >= 3:
            ax, ay = pts[n - 1]; bx, by = pts[n - 3]
            ang = math.atan2(ay - by, ax - bx)
            tip = [(ax + math.cos(ang) * s(30), ay + math.sin(ang) * s(30)),
                   (ax + math.cos(ang + 2.4) * s(30), ay + math.sin(ang + 2.4) * s(30)),
                   (ax + math.cos(ang - 2.4) * s(30), ay + math.sin(ang - 2.4) * s(30))]
            d.polygon(tip, fill=WHITE)
        hl = (u > 0.35) and (math.sin(gt * 6) > -0.3)
        cheetah(d, 520, 640 + math.sin(gt * 9) * 8, 340, gt, run=1.0, tail_curve=60 * math.sin(gt * 2), hl_tail=hl)
        k = ease_back((u - 0.4) / 0.3)
        if k > 0: pill(d, 540, 990, 460, 100, "CAUDA = LEME", 60, k=k)
        paste_crow(img, s(920), s(160) + bob, s(150), gt, angle=tilt * 0.5, flip=True)
    elif kind == "filhote":
        d.chord((s(-200), s(820), s(1280), s(1300)), 180, 360, fill=GRASS + (200,))
        cheetah(d, 330, 400, 300, gt, cub=True)
        k = ease_back((u - 0.3) / 0.3)
        if k > 0:
            ctext(d, s(540), s(560), "≈", s(120 * min(1, k)), YELLOW)
            badger(d, 640, 780, 1.1 * min(1, k), gt)
            if k > 0.6: ctext(d, s(640), s(920), "texugo-do-mel", s(46), WHITE)
        k2 = ease_back((u - 0.1) / 0.3)
        if k2 > 0: pill(d, 540, 130, 640, 100, "MANTO PRATEADO", 54, k=k2)
        paste_crow(img, s(150), s(800) + bob, s(150), gt, angle=tilt * 0.5)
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
