"""Sonda chinesa coletou amostra da quase-lua da Terra (09/12/2026) — baseado em make_tucano.py."""
import math, sys, os, random
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, sun, lerp

RED = (240, 80, 70); DARKT = (40, 30, 70); GOLD = (230, 180, 60); PANEL = (60, 110, 210)
ROCK = (120, 110, 105); ROCKD = (85, 78, 75); ROCKL = (160, 150, 140)
EARTHB = (60, 130, 230); EARTHG = (80, 180, 100); GRAY = (200, 200, 215)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="Sonda pegou pedaço da quase-lua da Terra!",
         body="Todo mundo tá falando da missão chinesa Tianwen-2. Bora ver?"),
    dict(kind="coleta", dur=5.0, label="FATO 01 / 06", title="China: 3º país a coletar um asteroide",
         body="Em 5/12/2026 a sonda tocou o Kamoʻoalewa. Antes, só Japão e EUA."),
    dict(kind="quaselua", dur=5.0, label="FATO 02 / 06", title="Uma quase-lua da Terra",
         body="Ele gira em volta do Sol, mas anda tão perto da gente que parece nos rodear."),
    dict(kind="lua", dur=5.0, label="FATO 03 / 06", title="Pode ser um pedaço da Lua",
         body="A luz dele lembra rochas lunares: pode ter sido arrancado por um impacto."),
    dict(kind="tamanho", dur=5.0, label="FATO 04 / 06", title="Só uns 20 metros",
         body="O menor corpo do espaço que já teve amostra recolhida."),
    dict(kind="sozinha", dur=5.0, label="FATO 05 / 06", title="Coleta no piloto automático",
         body="Acompanhou o giro, desceu, tocou com escovas e jatos de gás e subiu."),
    dict(kind="volta", dur=5.0, label="FATO 06 / 06", title="Amostras chegam no fim de 2027",
         body="E depois a sonda segue viagem até um cometa (chegada em 2035)."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual curiosidade te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES

def s(v): return v * S2

def pill(d, cx, cy, w, h, text, size, bg=YELLOW, fg=DARKT, k=1.0):
    k = min(1, k)
    d.rounded_rectangle((s(cx - w / 2 * k), s(cy - h / 2 * k), s(cx + w / 2 * k), s(cy + h / 2 * k)), radius=s(h / 2 * k), fill=bg)
    if k > 0.6: ctext(d, s(cx), s(cy - size * 0.62 * k), text, s(size * k), fg)

def asteroid(d, cx, cy, r, gt, seed=2, rot=True):
    rnd = random.Random(seed); n = 16
    a0 = gt * 0.25 if rot else 0
    rads = [r * (0.82 + 0.25 * rnd.random()) for _ in range(n)]
    pts = [(s(cx + math.cos(a0 + i * 2 * math.pi / n) * rads[i]), s(cy + math.sin(a0 + i * 2 * math.pi / n) * rads[i] * 0.85)) for i in range(n)]
    d.polygon(pts, fill=ROCK)
    pts2 = [(s(cx + math.cos(a0 + i * 2 * math.pi / n) * rads[i] * 0.9 - r * 0.06), s(cy + math.sin(a0 + i * 2 * math.pi / n) * rads[i] * 0.75 - r * 0.08)) for i in range(n)]
    d.polygon(pts2, fill=ROCKL)
    d.polygon([(x, y) for (x, y) in pts2], outline=None)
    for k in range(5):
        aa = a0 + k * 1.3; rr = r * (0.15 + 0.5 * rnd.random())
        cx2, cy2, cr = cx + math.cos(aa) * rr, cy + math.sin(aa) * rr * 0.7, r * (0.08 + 0.08 * rnd.random())
        d.ellipse((s(cx2 - cr), s(cy2 - cr * 0.8), s(cx2 + cr), s(cy2 + cr * 0.8)), fill=ROCKD)

def probe(d, cx, cy, sc=1.0, arm=True, jets=0.0, gt=0.0):
    b = 55 * sc
    for side in (-1, 1):  # painéis solares
        x0 = cx + side * b * 1.1; x1 = cx + side * b * 3.4
        d.rectangle((s(min(x0, x1)), s(cy - b * 0.55), s(max(x0, x1)), s(cy + b * 0.55)), fill=PANEL)
        for j in range(1, 4):
            xx = x0 + (x1 - x0) * j / 4
            d.line([(s(xx), s(cy - b * 0.55)), (s(xx), s(cy + b * 0.55))], fill=(30, 60, 140), width=int(s(3)))
        d.line([(s(cx + side * b), s(cy)), (s(x0), s(cy))], fill=GRAY, width=int(s(6 * sc)))
    d.rectangle((s(cx - b), s(cy - b), s(cx + b), s(cy + b)), fill=GOLD)
    d.rectangle((s(cx - b * 0.6), s(cy - b * 0.6), s(cx + b * 0.6), s(cy + b * 0.6)), outline=(190, 140, 40), width=int(s(4)))
    d.ellipse((s(cx - b * 0.5), s(cy - b * 1.6), s(cx + b * 0.5), s(cy - b * 1.0)), fill=WHITE)  # antena
    d.line([(s(cx), s(cy - b * 1.0)), (s(cx), s(cy - b))], fill=GRAY, width=int(s(5)))
    if arm:
        d.line([(s(cx), s(cy + b)), (s(cx), s(cy + b * 2.2))], fill=GRAY, width=int(s(8 * sc)))
        d.rectangle((s(cx - b * 0.45), s(cy + b * 2.2), s(cx + b * 0.45), s(cy + b * 2.5)), fill=(240, 240, 250))
    if jets > 0:
        for side in (-1, 1):
            for k in range(3):
                ph = (gt * 2.5 + k / 3) % 1
                x = cx + side * b * 0.9 + side * ph * 40 * sc; y = cy + b * 2.5 + ph * 80 * sc
                r = (8 + ph * 20) * sc
                d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=(200, 230, 255, int(200 * (1 - ph) * jets)))

def earth(d, cx, cy, r):
    d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), fill=EARTHB)
    for (mx, my, mr) in [(-0.3, -0.2, 0.35), (0.35, 0.25, 0.3), (0.1, -0.5, 0.18)]:
        d.ellipse((s(cx + (mx - mr) * r), s(cy + (my - mr * 0.7) * r), s(cx + (mx + mr) * r), s(cy + (my + mr * 0.7) * r)), fill=EARTHG)

def twinkle(d, gt, pts=((150, 140, 22), (980, 120, 18), (110, 420, 16), (980, 900, 16), (560, 80, 14))):
    for i, (sx, sy, r) in enumerate(pts):
        kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
        star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        twinkle(d, gt)
        earth(d, 880, 260, 120)
        asteroid(d, 640, 640, 150, gt)
        probe(d, 640, 360 + math.sin(gt * 2) * 10, 0.8)
        if kind == "hook":
            k = ease_back((u - 0.2) / 0.3)
            if k > 0: pill(d, 640, 900, 420, 110, "QUASE-LUA", 60, bg=RED, fg=WHITE, k=k)
        paste_crow(img, s(220), s(620) + bob, s(420), gt, angle=tilt)
    elif kind == "coleta":
        twinkle(d, gt)
        asteroid(d, 520, 820, 300, gt * 0.3, seed=5)
        g = ease_out(min(1, u / 0.45)); up = ease_out(max(0, (u - 0.6) / 0.4))
        py = 160 + 260 * g - 200 * up
        probe(d, 520, py, 1.0)
        if g > 0.95:
            for k in range(8):
                ph = (gt * 1.5 + k / 8) % 1
                a = -math.pi / 2 + (k - 3.5) * 0.25
                x = 520 + math.cos(a) * ph * 160; y = py + 140 + math.sin(a) * -ph * -60 + ph * 20
                d.ellipse((s(x - 7), s(y - 7), s(x + 7), s(y + 7)), fill=(170, 160, 150, int(255 * (1 - ph))))
        k = ease_back((u - 0.45) / 0.3)
        if k > 0: pill(d, 520, 990, 420, 110, "3º PAÍS", 64, k=k)
        paste_crow(img, s(930), s(560) + bob, s(240), gt, angle=tilt * 0.5, flip=True)
    elif kind == "quaselua":
        twinkle(d, gt)
        sun(d, 540, 520, 90, gt)
        R = 330
        d.ellipse((s(540 - R), s(520 - R), s(540 + R), s(520 + R)), outline=(200, 190, 255, 120), width=int(s(4)))
        a = -math.pi / 2 + gt * 0.35
        ex, ey = 540 + math.cos(a) * R, 520 + math.sin(a) * R
        # laço do asteroide em volta da Terra (visto junto com a Terra)
        pts = []
        for j in range(60):
            t = j / 60 * 2 * math.pi
            pts.append((s(ex + math.cos(t) * 95), s(ey + math.sin(t) * 55)))
        d.line(pts + [pts[0]], fill=(255, 214, 102, 150), width=int(s(3)))
        earth(d, ex, ey, 42)
        t = gt * 1.4
        asteroid(d, ex + math.cos(t) * 95, ey + math.sin(t) * 55, 18, gt, rot=False)
        k = ease_back((u - 0.4) / 0.3)
        if k > 0: pill(d, 540, 930, 440, 110, "QUASE-LUA", 64, k=k)
        paste_crow(img, s(950), s(880) + bob, s(200), gt, angle=tilt * 0.5, flip=True)
    elif kind == "lua":
        twinkle(d, gt)
        L.paste_moon(img, s(360), s(560), s(250), glow=True)
        # impacto e pedaço voando
        f = ease_out(min(1, u / 0.7))
        d.ellipse((s(500), s(380), s(560), s(440)), fill=(255, 230, 150, int(255 * (1 - f))))
        for k2 in range(6):
            aa = -0.9 + k2 * 0.12
            x = 530 + math.cos(aa) * 420 * f; y = 410 + math.sin(aa) * 420 * f
            d.ellipse((s(x - 6), s(y - 6), s(x + 6), s(y + 6)), fill=(230, 220, 200, int(200 * (1 - f * 0.5))))
        asteroid(d, 530 + 380 * f, 410 - 300 * f, 45, gt, seed=8)
        k = ease_back((u - 0.4) / 0.3)
        if k > 0: pill(d, 540, 930, 560, 110, "PEDAÇO DA LUA?", 60, k=k)
        paste_crow(img, s(940), s(700) + bob, s(220), gt, angle=tilt * 0.5, flip=True)
    elif kind == "tamanho":
        twinkle(d, gt)
        g = ease_out(min(1, u / 0.5))
        asteroid(d, 420, 520, 230, gt * 0.2, seed=3)
        y = 830
        d.line([(s(190), s(y)), (s(190 + 460 * g), s(y))], fill=YELLOW, width=int(s(8)))
        d.line([(s(190), s(y - 25)), (s(190), s(y + 25))], fill=YELLOW, width=int(s(8)))
        if g > 0.95:
            d.line([(s(650), s(y - 25)), (s(650), s(y + 25))], fill=YELLOW, width=int(s(8)))
            ctext(d, s(420), s(y + 30), "≈ 20 m", s(56), WHITE)
        # prédio de ~6 andares para comparar
        bx, top = 760, 830 - 400
        d.rectangle((s(bx), s(top), s(bx + 180), s(830)), fill=(90, 80, 140))
        for r_ in range(6):
            for c_ in range(3):
                d.rectangle((s(bx + 20 + c_ * 55), s(top + 20 + r_ * 65), s(bx + 55 + c_ * 55), s(top + 60 + r_ * 65)), fill=(255, 230, 140))
        k = ease_back((u - 0.45) / 0.3)
        if k > 0: pill(d, 540, 100, 640, 110, "O MENOR JÁ COLETADO", 52, k=k)
        paste_crow(img, s(960), s(960) + bob, s(180), gt, angle=tilt * 0.5, flip=True)
    elif kind == "sozinha":
        twinkle(d, gt)
        d.ellipse((s(-200), s(780), s(1280), s(1300)), fill=ROCK)
        d.ellipse((s(-150), s(790), s(1230), s(1200)), fill=ROCKL)
        for (cx2, cy2, r2) in [(200, 880, 50), (800, 900, 40), (520, 960, 30)]:
            d.ellipse((s(cx2 - r2), s(cy2 - r2 * 0.4), s(cx2 + r2), s(cy2 + r2 * 0.4)), fill=ROCKD)
        dn = ease_out(min(1, u / 0.45)); up = ease_out(max(0, (u - 0.7) / 0.3))
        py = 220 + 330 * dn - 300 * up
        probe(d, 540, py, 1.1, jets=1.0 if 0.35 < u < 0.75 else 0.0, gt=gt)
        k = ease_back((u - 0.3) / 0.3)
        if k > 0: pill(d, 540, 990, 520, 110, "AUTOMÁTICO", 64, k=k)
        paste_crow(img, s(930), s(620) + bob, s(220), gt, angle=tilt * 0.5, flip=True)
    elif kind == "volta":
        twinkle(d, gt)
        earth(d, 220, 760, 170)
        # cápsula descendo para a Terra
        f = ease_out(min(1, u / 0.6))
        cx2, cy2 = 700 - 380 * f, 260 + 380 * f
        d.line([(s(cx2 + 30), s(cy2 - 30)), (s(cx2 + 120), s(cy2 - 120))], fill=(255, 160, 80, 160), width=int(s(14)))
        d.polygon([(s(cx2 - 30), s(cy2 + 20)), (s(cx2 + 20), s(cy2 - 30)), (s(cx2 + 40), s(cy2 + 40))], fill=WHITE)
        # cometa ao longe
        d.ellipse((s(880), s(200), s(940), s(260)), fill=(220, 240, 255))
        d.polygon([(s(885), s(215)), (s(1060), s(90)), (s(935), s(250))], fill=(180, 220, 255, 110))
        ctext(d, s(910), s(280), "COMETA", s(38), WHITE)
        k = ease_back((u - 0.45) / 0.3)
        if k > 0: pill(d, 640, 520, 420, 110, "FIM DE 2027", 62, k=k)
        paste_crow(img, s(930), s(880) + bob, s(220), gt, angle=tilt * 0.5, flip=True)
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
