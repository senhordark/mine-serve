"""Dia Nacional do Samba (02/12/2026) — baseado em make_terra.py (mesmo corvo, fundo roxo, 6 fatos)."""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp

RED = (240, 80, 70); ORANGE = (255, 150, 60); BLUE = (60, 130, 230); DARKT = (40, 30, 70)
GREEN = (60, 180, 110); WOOD = (170, 110, 60); CREAM = (252, 248, 236); PAPER = (245, 240, 255)
SEA = (50, 120, 220); LAND = (90, 190, 110)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="Hoje é Dia do Samba! 6 fatos sobre ele",
         body="Todo mundo tá celebrando. Mas você conhece essa história?"),
    dict(kind="data", dur=5.0, label="FATO 01 / 06", title="A data nasceu em Salvador",
         body="Homenageia o compositor Ary Barroso e é ligada à 1ª visita dele à Bahia."),
    dict(kind="registro", dur=5.0, label="FATO 02 / 06", title="1º samba registrado: 1916",
         body="\"Pelo Telefone\" foi registrado na Biblioteca Nacional, no Rio."),
    dict(kind="casa", dur=5.0, label="FATO 03 / 06", title="Nasceu numa roda de samba",
         body="Na casa da Tia Ciata, perto da Praça Onze, no centro do Rio."),
    dict(kind="escola", dur=5.0, label="FATO 04 / 06", title="1ª escola de samba: 1928",
         body="A Deixa Falar, criada no bairro do Estácio, no Rio."),
    dict(kind="patrimonio", dur=5.0, label="FATO 05 / 06", title="Patrimônio da humanidade",
         body="O samba de roda do Recôncavo Baiano foi reconhecido pela UNESCO em 2005."),
    dict(kind="trem", dur=5.0, label="FATO 06 / 06", title="Tem até Trem do Samba",
         body="Sai da Central do Brasil com uma roda em cada vagão, em homenagem a Paulo da Portela."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual fato te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES

def s(v): return v * S2

def pill(d, cx, cy, w, h, text, size, bg=YELLOW, fg=DARKT, k=1.0):
    k = min(1, k)
    d.rounded_rectangle((s(cx - w / 2 * k), s(cy - h / 2 * k), s(cx + w / 2 * k), s(cy + h / 2 * k)), radius=s(h / 2 * k), fill=bg)
    if k > 0.6: ctext(d, s(cx), s(cy - size * 0.62 * k), text, s(size * k), fg)

def note(d, x, y, sz, col=WHITE, a=255):
    c = col[:3] + (a,)
    d.ellipse((s(x - sz * 0.6), s(y - sz * 0.42), s(x + sz * 0.6), s(y + sz * 0.42)), fill=c)
    d.line([(s(x + sz * 0.52), s(y)), (s(x + sz * 0.52), s(y - sz * 2.2))], fill=c, width=int(s(sz * 0.22)))
    d.line([(s(x + sz * 0.52), s(y - sz * 2.2)), (s(x + sz * 1.3), s(y - sz * 1.6))], fill=c, width=int(s(sz * 0.22)))

def notes_rising(d, x, y, gt, n=4, spread=160, col=WHITE):
    for i in range(n):
        p = (gt * 0.45 + i / n) % 1
        nx = x + math.sin(p * 6 + i) * spread * 0.4 + (i - n / 2) * spread / n
        note(d, nx, y - 300 * p, 26 + 8 * (i % 2), col, int(255 * (1 - p)))

def pandeiro(d, cx, cy, r, gt):
    d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), fill=WOOD)
    d.ellipse((s(cx - r * 0.84), s(cy - r * 0.84), s(cx + r * 0.84), s(cy + r * 0.84)), fill=CREAM)
    for i in range(5):
        a = i * 2 * math.pi / 5 + 0.3
        jx, jy = cx + math.cos(a) * r * 0.92, cy + math.sin(a) * r * 0.92
        sh = math.sin(gt * 14 + i) * 3
        d.ellipse((s(jx - 18 + sh), s(jy - 10), s(jx + 18 + sh), s(jy + 10)), fill=(220, 220, 230), outline=(150, 150, 160), width=int(s(3)))

def surdo(d, cx, cy, w, h, col=RED):
    d.rectangle((s(cx - w / 2), s(cy - h / 2), s(cx + w / 2), s(cy + h / 2)), fill=col)
    for i in range(5):
        x0 = cx - w / 2 + i * w / 4
        d.line([(s(x0), s(cy - h / 2)), (s(x0 + w / 8), s(cy + h / 2))], fill=(255, 220, 120), width=int(s(5)))
    d.ellipse((s(cx - w / 2), s(cy - h / 2 - w * 0.15), s(cx + w / 2), s(cy - h / 2 + w * 0.15)), fill=CREAM, outline=(200, 200, 210), width=int(s(5)))

def calendar(d, x, y, w, h, top, big):
    d.rounded_rectangle((s(x), s(y), s(x + w), s(y + h)), radius=s(30), fill=PAPER)
    d.rounded_rectangle((s(x), s(y), s(x + w), s(y + 120)), radius=s(30), fill=RED)
    d.rectangle((s(x), s(y + 80), s(x + w), s(y + 120)), fill=RED)
    ctext(d, s(x + w / 2), s(y + 22), top, s(66), WHITE)
    ctext(d, s(x + w / 2), s(y + 150), big, s(220), DARKT)

def house(d, x, y, w, h):
    d.rectangle((s(x), s(y), s(x + w), s(y + h)), fill=(250, 210, 140))
    d.polygon([(s(x - 40), s(y)), (s(x + w / 2), s(y - h * 0.55)), (s(x + w + 40), s(y))], fill=(200, 90, 60))
    d.rounded_rectangle((s(x + w * 0.38), s(y + h * 0.45), s(x + w * 0.62), s(y + h)), radius=s(14), fill=(120, 70, 40))
    for wx in (x + w * 0.1, x + w * 0.72):
        d.rectangle((s(wx), s(y + h * 0.25), s(wx + w * 0.18), s(y + h * 0.5)), fill=(140, 200, 240))
        d.line([(s(wx + w * 0.09), s(y + h * 0.25)), (s(wx + w * 0.09), s(y + h * 0.5))], fill=WHITE, width=int(s(4)))

def globe(d, cx, cy, r, gt):
    d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), fill=SEA)
    sh = (gt * 0.08) % 1
    for (ax, ay, aw, ah) in [(-0.5, -0.35, 0.45, 0.3), (0.1, -0.1, 0.35, 0.5), (-0.3, 0.35, 0.3, 0.25), (0.45, -0.5, 0.25, 0.18)]:
        x = cx + ((ax + sh * 2 + 1) % 2 - 1) * r
        if abs(x - cx) + aw * r * 0.5 < r * 0.95:
            d.ellipse((s(x - aw * r / 2), s(cy + ay * r - ah * r / 2), s(x + aw * r / 2), s(cy + ay * r + ah * r / 2)), fill=LAND)
    for k in (-0.5, 0, 0.5):
        d.line([(s(cx - r * math.sqrt(1 - k * k)), s(cy + k * r)), (s(cx + r * math.sqrt(1 - k * k)), s(cy + k * r))], fill=(255, 255, 255, 70), width=int(s(3)))
    d.ellipse((s(cx - r * 0.45), s(cy - r), s(cx + r * 0.45), s(cy + r)), outline=(255, 255, 255, 70), width=int(s(3)))

def train(d, x0, y, gt, cars=3):
    cw, ch = 300, 170
    for c in range(cars):
        x = x0 + c * (cw + 20)
        d.rounded_rectangle((s(x), s(y), s(x + cw), s(y + ch)), radius=s(26), fill=(200, 205, 220) if c else (250, 200, 60))
        d.rectangle((s(x), s(y + ch - 40), s(x + cw), s(y + ch - 24)), fill=RED)
        for wn in range(3):
            d.rounded_rectangle((s(x + 22 + wn * 92), s(y + 28), s(x + 92 + wn * 92), s(y + 88)), radius=s(10), fill=(140, 200, 240))
        for wx in (x + 60, x + cw - 60):
            d.ellipse((s(wx - 28), s(y + ch - 18), s(wx + 28), s(y + ch + 38)), fill=(40, 40, 50))
        if c: d.rectangle((s(x - 20), s(y + ch - 70), s(x), s(y + ch - 55)), fill=(90, 90, 100))
        notes_rising(d, x + cw / 2, y - 10, gt + c * 0.7, n=2, spread=120, col=YELLOW if c % 2 else WHITE)
    d.rectangle((s(0), s(y + ch + 38), s(W), s(y + ch + 50)), fill=(120, 110, 140))
    for i in range(14):
        tx = (i * 90 - gt * 200) % (W + 90) - 45
        d.rectangle((s(tx), s(y + ch + 50), s(tx + 40), s(y + ch + 64)), fill=(90, 70, 60))

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        sw = math.sin(gt * 4) * 0.08
        pandeiro(d, 760 + 20 * math.sin(gt * 4), 420, 170, gt)
        surdo(d, 820, 760, 260, 200)
        notes_rising(d, 760, 260, gt, n=4, spread=320, col=YELLOW)
        paste_crow(img, s(300), s(640) + bob, s(560), gt, angle=tilt)
        for i, (sx, sy, r) in enumerate([(150, 140, 26), (980, 140, 18), (110, 420, 18), (520, 80, 16)]):
            kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
            star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))
    elif kind == "data":
        k0 = ease_back(u / 0.3)
        if k0 > 0: calendar(d, 100, 170, 440, 460, "DEZEMBRO", "2")
        k1 = ease_back((u - 0.25) / 0.3)
        if k1 > 0:
            # alfinete de mapa
            px, py = 800, 300
            d.ellipse((s(px - 70 * k1), s(py - 70 * k1), s(px + 70 * k1), s(py + 70 * k1)), fill=RED)
            d.polygon([(s(px - 55 * k1), s(py + 40 * k1)), (s(px), s(py + 160 * k1)), (s(px + 55 * k1), s(py + 40 * k1))], fill=RED)
            d.ellipse((s(px - 26 * k1), s(py - 26 * k1), s(px + 26 * k1), s(py + 26 * k1)), fill=WHITE)
        k2 = ease_back((u - 0.45) / 0.3)
        if k2 > 0: pill(d, 800, 560, 400, 120, "Salvador", 74, k=k2)
        notes_rising(d, 560, 860, gt, n=3, spread=260)
        paste_crow(img, s(820), s(900) + bob, s(300), gt, angle=tilt * 0.5, flip=True)
    elif kind == "registro":
        # documento antigo
        d.rounded_rectangle((s(100), s(150), s(560), s(830)), radius=s(20), fill=(245, 230, 190))
        ctext(d, s(330), s(190), "REGISTRO", s(54), (110, 70, 40))
        n = int(6 * min(1, u / 0.6))
        for i in range(5):
            y = 330 + i * 70
            for j in range(5):
                d.line([(s(140), s(y + j * 10 - 20)), (s(520), s(y + j * 10 - 20))], fill=(150, 120, 90), width=int(s(2)))
            if i < n:
                for q in range(4):
                    nx = 180 + q * 90 + (i % 2) * 30
                    ny = y - 10 + ((q + i) % 3) * 10
                    d.ellipse((s(nx - 14), s(ny - 10), s(nx + 14), s(ny + 10)), fill=(60, 40, 30))
                    d.line([(s(nx + 12), s(ny)), (s(nx + 12), s(ny - 45))], fill=(60, 40, 30), width=int(s(4)))
        k = ease_back((u - 0.4) / 0.3)
        if k > 0:
            cx, cy, r = 450, 720, 80 * min(1, k)
            d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), outline=RED, width=int(s(10)))
            if k > 0.6: ctext(d, s(cx), s(cy - 30), "1916", s(46), RED)
        # telefone antigo genérico
        tx, ty = 820, 380
        ring = math.sin(gt * 25) * 6 if (gt % 2) < 0.8 else 0
        d.rounded_rectangle((s(tx - 140), s(ty), s(tx + 140), s(ty + 170)), radius=s(30), fill=(50, 40, 70))
        d.ellipse((s(tx - 60), s(ty + 25), s(tx + 60), s(ty + 145)), fill=PAPER)
        d.ellipse((s(tx - 20), s(ty + 65), s(tx + 20), s(ty + 105)), fill=(50, 40, 70))
        d.rounded_rectangle((s(tx - 170 + ring), s(ty - 70), s(tx + 170 + ring), s(ty - 20)), radius=s(25), fill=(50, 40, 70))
        for side in (-1, 1):
            d.ellipse((s(tx + side * 150 - 45 + ring), s(ty - 90), s(tx + side * 150 + 45 + ring), s(ty)), fill=(50, 40, 70))
        notes_rising(d, 820, 360, gt, n=3, spread=220, col=YELLOW)
        paste_crow(img, s(840), s(920) + bob, s(280), gt, angle=tilt * 0.5, flip=True)
    elif kind == "casa":
        house(d, 120, 350, 460, 380)
        k = ease_back((u - 0.15) / 0.3)
        if k > 0:
            pandeiro(d, 700, 640, 90 * min(1, k), gt)
            surdo(d, 900, 650, 150 * min(1, k), 130 * min(1, k), col=GREEN)
        notes_rising(d, 350, 300, gt, n=5, spread=420, col=YELLOW)
        k2 = ease_back((u - 0.4) / 0.3)
        if k2 > 0: pill(d, 780, 230, 470, 110, "roda de samba", 54, k=k2)
        paste_crow(img, s(330), s(950) + bob, s(280), gt, angle=tilt * 0.5)
    elif kind == "escola":
        # estandarte
        sw = math.sin(gt * 2) * 10
        d.line([(s(300), s(140)), (s(300), s(860))], fill=(200, 170, 90), width=int(s(14)))
        d.line([(s(150), s(190)), (s(450), s(190))], fill=(200, 170, 90), width=int(s(12)))
        d.polygon([(s(165), s(200)), (s(435), s(200)), (s(435 + sw), s(620)), (s(300 + sw), s(700)), (s(165 + sw), s(620))], fill=(90, 160, 230))
        star(d, s(300 + sw * 0.6), s(400), s(90), (255, 214, 102, 255))
        k1 = ease_back((u - 0.15) / 0.3); k2 = ease_back((u - 0.4) / 0.3)
        if k1 > 0: pill(d, 800, 230, 320, 130, "1928", 86, k=k1)
        if k2 > 0: pill(d, 800, 420, 360, 110, "Estácio", 66, bg=PAPER, k=k2)
        notes_rising(d, 760, 720, gt, n=3, spread=260)
        paste_crow(img, s(840), s(930) + bob, s(280), gt, angle=tilt * 0.5, flip=True)
    elif kind == "patrimonio":
        globe(d, 400, 520, 260, gt)
        # medalha
        k = ease_back((u - 0.2) / 0.3)
        if k > 0:
            mx, my, r = 820, 360, 130 * min(1, k)
            d.polygon([(s(mx - 70), s(my - 260)), (s(mx - 10), s(my - 260)), (s(mx + 30), s(my - r * 0.6)), (s(mx - 30), s(my - r * 0.6))], fill=RED)
            d.polygon([(s(mx + 70), s(my - 260)), (s(mx + 10), s(my - 260)), (s(mx - 30), s(my - r * 0.6)), (s(mx + 30), s(my - r * 0.6))], fill=BLUE)
            d.ellipse((s(mx - r), s(my - r), s(mx + r), s(my + r)), fill=(240, 195, 70))
            d.ellipse((s(mx - r * 0.78), s(my - r * 0.78), s(mx + r * 0.78), s(my + r * 0.78)), fill=(255, 220, 110))
            star(d, s(mx), s(my), s(r * 0.55), (240, 170, 40, 255))
        k2 = ease_back((u - 0.45) / 0.3)
        if k2 > 0: pill(d, 820, 590, 300, 120, "2005", 80, bg=PAPER, k=k2)
        notes_rising(d, 400, 300, gt, n=3, spread=300, col=YELLOW)
        paste_crow(img, s(840), s(940) + bob, s(260), gt, angle=tilt * 0.5, flip=True)
    elif kind == "trem":
        x0 = 1100 - ease_out(min(1, u / 0.5)) * 1000
        train(d, x0, 600, gt)
        k = ease_back((u - 0.35) / 0.3)
        if k > 0: pill(d, 540, 330, 560, 120, "1 roda por vagão", 60, k=k)
        paste_crow(img, s(200), s(960) + bob, s(260), gt, angle=tilt * 0.5)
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
