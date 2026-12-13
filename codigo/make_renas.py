"""Renas de verdade (13/12/2026, clima de Natal) — baseado em make_polvo.py (mesmo corvo, fundo roxo)."""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp

RED = (235, 60, 60); DARKT = (40, 30, 70)
FUR = (150, 100, 65); FUR2 = (115, 75, 45); BELLY = (225, 200, 170); ANT = (235, 215, 180)
SNOW = (240, 245, 255); SKY = (40, 60, 120); SKY2 = (20, 30, 80)

SCENES = [
    dict(kind="hook", dur=4.0, label="NATAL EM ALTA", title="As renas de verdade são incríveis!",
         body="Faltam poucos dias pro Natal. Mas e as renas reais?"),
    dict(kind="migra", dur=5.0, label="FATO 01 / 06", title="Rena e caribu: o mesmo animal",
         body="Os caribus fazem a maior migração por terra: mais de 1.200 km por ano."),
    dict(kind="chifre", dur=5.0, label="FATO 02 / 06", title="Fêmeas também têm chifres",
         body="Os machos perdem no começo de dezembro. As do Papai Noel? Fêmeas!"),
    dict(kind="olho", dur=5.0, label="FATO 03 / 06", title="Olhos que mudam de cor",
         body="O fundo do olho é dourado no verão e fica azul no inverno escuro."),
    dict(kind="uv", dur=5.0, label="FATO 04 / 06", title="Elas veem ultravioleta",
         body="Com essa luz, o líquen que elas comem aparece escuro na neve."),
    dict(kind="clic", dur=5.0, label="FATO 05 / 06", title="Clic, clic, clic!",
         body="Um tendão estala sobre um ossinho do pé. O som ajuda o grupo a ficar junto."),
    dict(kind="nariz", dur=5.0, label="FATO 06 / 06", title="O nariz vermelho é real",
         body="Tem 25% mais vasos de sangue que o nosso. Isso protege do frio."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual curiosidade te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES

def s(v): return v * S2

def pill(d, cx, cy, w, h, text, size, bg=YELLOW, fg=DARKT, k=1.0):
    k = min(1, k)
    d.rounded_rectangle((s(cx - w / 2 * k), s(cy - h / 2 * k), s(cx + w / 2 * k), s(cy + h / 2 * k)), radius=s(h / 2 * k), fill=bg)
    if k > 0.6: ctext(d, s(cx), s(cy - size * 0.62 * k), text, s(size * k), fg)

def antler(d, x, y, sc, side, col=ANT):
    """Chifre ramificado a partir de (x, y); side = -1 esquerda, 1 direita."""
    w = int(s(9 * sc))
    p0 = (x, y); p1 = (x + side * 40 * sc, y - 70 * sc); p2 = (x + side * 30 * sc, y - 140 * sc)
    for a, b in ((p0, p1), (p1, p2)):
        d.line([(s(a[0]), s(a[1])), (s(b[0]), s(b[1]))], fill=col, width=w)
    for (a, dx, dy) in ((p1, side * 45, -20), (p1, -side * 10, -45), (p2, side * 30, -25), (p2, -side * 20, -30),
                        ((x + side * 20 * sc, y - 30 * sc), -side * 30, -15)):
        d.line([(s(a[0]), s(a[1])), (s(a[0] + dx * sc), s(a[1] + dy * sc))], fill=col, width=int(w * 0.8))

def reindeer(d, cx, cy, sc=1.0, gt=0.0, antlers=True, nose=(60, 40, 35), walk=True, face=1, glow=0):
    """Rena de lado. (cx, cy) = centro do corpo. face=1 olha para a direita."""
    f = face
    ph = gt * 5 if walk else 0
    for i, lx in enumerate((-70, -40, 45, 75)):  # pernas
        sw = 12 * math.sin(ph + i * 1.6) * sc
        x0 = cx + f * lx * sc
        d.line([(s(x0), s(cy + 20 * sc)), (s(x0 + sw), s(cy + 130 * sc))], fill=FUR2 if i % 2 else FUR, width=int(s(18 * sc)))
        d.ellipse((s(x0 + sw - 12 * sc), s(cy + 122 * sc), s(x0 + sw + 12 * sc), s(cy + 140 * sc)), fill=(50, 35, 30))
    d.ellipse((s(cx - 115 * sc), s(cy - 55 * sc), s(cx + 115 * sc), s(cy + 60 * sc)), fill=FUR)
    d.ellipse((s(cx - 80 * sc), s(cy + 5 * sc), s(cx + 80 * sc), s(cy + 58 * sc)), fill=BELLY)
    d.ellipse((s(cx - f * 125 * sc - 18 * sc), s(cy - 50 * sc), s(cx - f * 125 * sc + 18 * sc), s(cy - 15 * sc)), fill=BELLY)  # rabinho
    # pescoço e cabeça
    nx, ny = cx + f * 95 * sc, cy - 40 * sc
    hx, hy = cx + f * 150 * sc, cy - 125 * sc
    d.polygon([(s(nx - 35 * sc), s(ny + 10 * sc)), (s(nx + 35 * sc), s(ny)), (s(hx + f * 10 * sc), s(hy + 20 * sc)), (s(hx - f * 35 * sc), s(hy + 5 * sc))], fill=FUR)
    d.polygon([(s(nx - 20 * sc), s(ny + 25 * sc)), (s(nx + 25 * sc), s(ny + 20 * sc)), (s(hx), s(hy + 40 * sc))], fill=BELLY)  # juba clara
    if antlers:
        antler(d, hx - 10 * sc, hy - 25 * sc, sc, -1 * f); antler(d, hx + 8 * sc, hy - 28 * sc, sc, f)
    d.ellipse((s(hx - 42 * sc), s(hy - 35 * sc), s(hx + 42 * sc), s(hy + 30 * sc)), fill=FUR)
    d.polygon([(s(hx), s(hy - 10 * sc)), (s(hx + f * 80 * sc), s(hy + 5 * sc)), (s(hx + f * 75 * sc), s(hy + 30 * sc)), (s(hx), s(hy + 30 * sc))], fill=FUR)
    d.ellipse((s(hx - f * 30 * sc - 14 * sc), s(hy - 45 * sc), s(hx - f * 30 * sc + 14 * sc), s(hy - 15 * sc)), fill=FUR2)  # orelha
    d.ellipse((s(hx + f * 8 * sc - 9 * sc), s(hy - 12 * sc), s(hx + f * 8 * sc + 9 * sc), s(hy + 6 * sc)), fill=(30, 20, 20))
    d.ellipse((s(hx + f * 8 * sc - 3 * sc), s(hy - 9 * sc), s(hx + f * 8 * sc + 2 * sc), s(hy - 4 * sc)), fill=WHITE)
    nxx = hx + f * 80 * sc
    if glow:
        for r, a in ((60, 40), (42, 70), (30, 110)):
            rr = r * sc * glow
            d.ellipse((s(nxx - rr), s(hy + 15 * sc - rr), s(nxx + rr), s(hy + 15 * sc + rr)), fill=(255, 80, 80, a))
    d.ellipse((s(nxx - 17 * sc), s(hy + 2 * sc), s(nxx + 17 * sc), s(hy + 30 * sc)), fill=nose)

def snowbg(d, gt, top=110, bot=1000, ground=830, night=False):
    for i in range(10):
        y0 = top + i * (ground - top) / 10
        d.rectangle((s(40), s(y0), s(1040), s(y0 + (ground - top) / 10 + 1)), fill=lerp(SKY2 if night else SKY, (90, 120, 190), i / 9) + (190,))
    pts = [(s(40), s(bot))] + [(s(x), s(ground + 18 * math.sin(x / 110))) for x in range(40, 1041, 40)] + [(s(1040), s(bot))]
    d.polygon(pts, fill=SNOW)
    for i in range(3):  # pinheiros
        x = 120 + i * 120; y = ground + 10
        d.polygon([(s(x), s(y - 200 + i * 30)), (s(x - 55), s(y)), (s(x + 55), s(y))], fill=(30, 90, 70))

def flakes(d, gt, n=26, top=110, bot=1000):
    for i in range(n):
        p = (gt * 0.12 + i * 0.37) % 1
        x = 60 + (i * 137) % 960 + 20 * math.sin(gt + i)
        y = top + (bot - top) * p
        r = 5 + (i % 3) * 2
        d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=(255, 255, 255, 200))

def eye(d, cx, cy, r, col):
    d.ellipse((s(cx - r), s(cy - r * 0.7), s(cx + r), s(cy + r * 0.7)), fill=(30, 20, 20))
    d.ellipse((s(cx - r * 0.6), s(cy - r * 0.6), s(cx + r * 0.6), s(cy + r * 0.6)), fill=col)
    d.ellipse((s(cx - r * 0.25), s(cy - r * 0.45), s(cx + r * 0.25), s(cy + r * 0.45)), fill=(15, 10, 10))
    d.ellipse((s(cx - r * 0.45), s(cy - r * 0.45), s(cx - r * 0.2), s(cy - r * 0.2)), fill=(255, 255, 255, 220))

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        snowbg(d, gt); flakes(d, gt)
        reindeer(d, 560, 690, 1.15, gt, nose=RED if kind == "outro" else (60, 40, 35), glow=0.8 if kind == "outro" else 0)
        if kind == "hook":
            k = ease_back((u - 0.3) / 0.3)
            if k > 0: pill(d, 560, 230, 640, 110, "RENAS DE VERDADE", 56, bg=RED, fg=WHITE, k=k)
        paste_crow(img, s(880), s(400) + bob, s(300), gt, angle=tilt * 0.5, flip=True)
    elif kind == "migra":
        snowbg(d, gt, ground=760)
        g = ease_out(min(1, u / 0.7))
        # caminho tracejado em arco (ida e volta)
        pts = [(150 + 780 * t, 640 - 330 * math.sin(math.pi * t)) for t in [k / 40 for k in range(41)]]
        nshow = int(40 * g)
        for k in range(0, nshow, 2):
            d.line([(s(pts[k][0]), s(pts[k][1])), (s(pts[k + 1][0]), s(pts[k + 1][1]))], fill=YELLOW, width=int(s(10)))
        hx, hy = pts[max(0, nshow - 1)]
        d.ellipse((s(hx - 16), s(hy - 16), s(hx + 16), s(hy + 16)), fill=YELLOW)
        reindeer(d, 300, 800, 0.6, gt)
        reindeer(d, 520, 830, 0.5, gt + 0.7)
        k = ease_back((u - 0.4) / 0.3)
        if k > 0: pill(d, 560, 200, 560, 120, "+1.200 km/ano", 70, k=k)
        k2 = ease_back((u - 0.15) / 0.3)
        if k2 > 0: pill(d, 560, 470, 460, 90, "RENA = CARIBU", 50, bg=(245, 240, 255), k=k2)
        paste_crow(img, s(900), s(830) + bob, s(260), gt, angle=tilt * 0.5, flip=True)
    elif kind == "chifre":
        snowbg(d, gt, ground=820)
        reindeer(d, 280, 640, 0.8, gt, antlers=False, walk=False)
        drop = ease_out(min(1, u / 0.5))
        for side, x in ((-1, 200), (1, 330)):  # chifres caídos no chão
            antler(d, x, 850 - 10 * (1 - drop), 0.45, side)
        reindeer(d, 720, 640, 0.8, gt, antlers=True, walk=False, face=-1)
        k1 = ease_back((u - 0.2) / 0.3); k2 = ease_back((u - 0.35) / 0.3)
        if k1 > 0: pill(d, 290, 220, 380, 100, "MACHO: SEM", 50, bg=(245, 240, 255), k=k1)
        if k2 > 0: pill(d, 750, 220, 380, 100, "FÊMEA: COM", 50, k=k2)
        k3 = ease_back((u - 0.55) / 0.3)
        if k3 > 0: pill(d, 540, 960, 420, 80, "DEZEMBRO", 46, bg=RED, fg=WHITE, k=k3)
    elif kind == "olho":
        g = ease_out(min(1, max(0, (u - 0.15) / 0.5)))
        # metade verão / metade inverno
        d.rounded_rectangle((s(60), s(140), s(530), s(780)), radius=s(40), fill=(255, 200, 90, 120))
        d.rounded_rectangle((s(550), s(140), s(1020), s(780)), radius=s(40), fill=(40, 50, 120, 200))
        # sol e lua
        d.ellipse((s(230), s(170), s(350), s(290)), fill=(255, 220, 80))
        for a in range(8):
            ang = a * math.pi / 4 + gt * 0.3
            d.line([(s(290 + math.cos(ang) * 75), s(230 + math.sin(ang) * 75)), (s(290 + math.cos(ang) * 100), s(230 + math.sin(ang) * 100))], fill=(255, 220, 80), width=int(s(8)))
        d.ellipse((s(730), s(170), s(840), s(280)), fill=(240, 240, 255)); d.ellipse((s(760), s(160), s(870), s(270)), fill=(40, 50, 120))
        eye(d, 295, 500, 170, (230, 170, 50))
        eye(d, 785, 500, 170 * (0.6 + 0.4 * g), lerp((230, 170, 50), (60, 120, 230), g))
        ctext(d, s(295), s(690), "VERÃO", s(56), WHITE)
        ctext(d, s(785), s(690), "INVERNO", s(56), WHITE)
        paste_crow(img, s(540), s(880) + bob, s(240), gt, angle=tilt * 0.5)
    elif kind == "uv":
        # dois quadros: como nós vemos x como a rena vê
        for i, (x0, lab) in enumerate(((60, "NÓS"), (550, "RENA"))):
            d.rounded_rectangle((s(x0), s(230), s(x0 + 470), s(760)), radius=s(30), fill=SNOW if i == 0 else (200, 190, 240))
            for j in range(7):
                lx = x0 + 60 + (j * 97) % 360; ly = 330 + (j * 71) % 380
                col = (225, 228, 235) if i == 0 else (25, 20, 40)
                for q in range(5):
                    a = q * 1.25
                    d.ellipse((s(lx + 22 * math.cos(a) - 18), s(ly + 16 * math.sin(a) - 14), s(lx + 22 * math.cos(a) + 18), s(ly + 16 * math.sin(a) + 14)), fill=col)
            ctext(d, s(x0 + 235), s(150), lab, s(60), WHITE)
        g = ease_out(min(1, u / 0.5))
        d.rounded_rectangle((s(550), s(230), s(1020), s(760)), radius=s(30), outline=(190, 120, 255), width=int(s(10 * g + 1)))
        k = ease_back((u - 0.4) / 0.3)
        if k > 0: pill(d, 545, 860, 520, 110, "ULTRAVIOLETA", 60, bg=(170, 100, 255), fg=WHITE, k=k)
        paste_crow(img, s(150), s(880) + bob, s(230), gt, angle=tilt * 0.5)
    elif kind == "clic":
        snowbg(d, gt, ground=700, night=True); flakes(d, gt, n=40)
        reindeer(d, 330, 600, 0.6, gt); reindeer(d, 650, 640, 0.6, gt + 1.1); reindeer(d, 470, 760, 0.55, gt + 2.2)
        for i in range(3):
            p = (u * 3 + i / 3) % 1
            x = 220 + i * 280; y = 300 - 60 * p

            pill(d, x + 60, y, 220, 90, "CLIC!", 52, bg=(255, 240, 120, int(255 * (1 - p * 0.6))), k=ease_back(min(1, p * 3)))
        paste_crow(img, s(900), s(860) + bob, s(250), gt, angle=tilt * 0.5, flip=True)
    elif kind == "nariz":
        snowbg(d, gt, ground=900, night=True); flakes(d, gt)
        g = 0.6 + 0.4 * math.sin(gt * 4)
        reindeer(d, 400, 720, 1.35, gt, walk=False, nose=RED, glow=g)
        # vasinhos no nariz
        nx, ny = 380 + 230 * 1.5, 640 - 125 * 1.5 + 15 * 1.5
        k = ease_back((u - 0.35) / 0.3)
        if k > 0: pill(d, 250, 200, 320, 120, "+25%", 84, bg=RED, fg=WHITE, k=k)
        k2 = ease_back((u - 0.55) / 0.3)
        if k2 > 0: pill(d, 270, 320, 400, 80, "VASOS DE SANGUE", 40, bg=(245, 240, 255), k=k2)
        paste_crow(img, s(900), s(840) + bob, s(240), gt, angle=tilt * 0.5, flip=True)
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
