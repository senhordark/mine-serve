"""Gaia DR4: o novo mapa da galáxia, 27/12/2026 — baseado em make_arvorecosmica.py
(mesmo corvo, fundo roxo, 6 fatos)."""
import math, sys, os, random
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp
from make_arvorecosmica import pill, panel, sun, s, DARKT, BLUE, ICE, GREEN, SUN, ORANGE, GREY

RED = (255, 110, 110); GOLD = (240, 200, 90); BROWN = (200, 150, 100)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA AGORA", title="O novo mapa da galáxia! 6 fatos",
         body="O telescópio Gaia acaba de lançar seu maior catálogo."),
    dict(kind="cat", dur=5.0, label="FATO 01 / 06", title="2,8 bilhões de objetos",
         body="Quase 2 bilhões com posição e brilho medidos com precisão."),
    dict(kind="dados", dur=5.0, label="FATO 02 / 06", title="Mais de 400 terabytes",
         body="Dá pra encher centenas de computadores comuns!"),
    dict(kind="bn", dur=5.0, label="FATO 03 / 06", title="23 buracos negros novos",
         body="Escondidos e apagados: o balanço da estrela vizinha os denuncia."),
    dict(kind="plan", dur=5.0, label="FATO 04 / 06", title="Milhares de planetas?",
         body="Candidatos a exoplanetas, a maioria mais pesada que Júpiter."),
    dict(kind="vel", dur=5.0, label="FATO 05 / 06", title="85 milhões de velocidades",
         body="Estrelas vindo ou indo. No catálogo anterior: 34 milhões."),
    dict(kind="tempo", dur=5.0, label="FATO 06 / 06", title="E é só a metade!",
         body="Observou de 2013 a 2025. O resto dos dados: depois de 2030."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual fato te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES

_R = random.Random(4)
GAL = []
for i in range(420):
    arm = i % 2; t = _R.uniform(0.05, 1.0)
    a = t * 4.2 + arm * math.pi + _R.gauss(0, 0.22)
    r = t
    GAL.append((r * math.cos(a), r * math.sin(a) * 0.55, _R.random(), _R.uniform(0.6, 1.5)))

def galaxy(d, cx, cy, rad, gt, n=420, rotv=0.08):
    d.ellipse((s(cx - rad * 0.28), s(cy - rad * 0.16), s(cx + rad * 0.28), s(cy + rad * 0.16)), fill=SUN + (70,))
    d.ellipse((s(cx - rad * 0.14), s(cy - rad * 0.08), s(cx + rad * 0.14), s(cy + rad * 0.08)), fill=(255, 230, 170, 200))
    ca, sa = math.cos(gt * rotv), math.sin(gt * rotv)
    for x, y, ph, sz in GAL[:n]:
        xx = x * ca - y / 0.55 * sa; yy = (x * sa + y / 0.55 * ca) * 0.55
        px, py = cx + xx * rad, cy + yy * rad
        on = 0.6 + 0.4 * math.sin(gt * 2 + ph * 9)
        col = ICE if ph < 0.6 else (BLUE if ph < 0.85 else SUN)
        r = 3.2 * sz
        d.ellipse((s(px - r), s(py - r), s(px + r), s(py + r)), fill=col + (int(150 + 100 * on),))

def satellite(d, x, y, sc=1.0, gt=0):
    # satélite genérico: escudo solar em disco + corpo cilíndrico
    d.ellipse((s(x - 150 * sc), s(y + 40 * sc), s(x + 150 * sc), s(y + 100 * sc)), fill=(60, 90, 190))
    for k in range(8):
        a = k * math.pi / 8
        d.line([(s(x - 150 * sc * math.cos(a)), s(y + 70 * sc - 30 * sc * math.sin(a))),
                (s(x + 150 * sc * math.cos(a)), s(y + 70 * sc + 30 * sc * math.sin(a)))], fill=(150, 180, 255), width=int(s(3)))
    d.rectangle((s(x - 55 * sc), s(y - 80 * sc), s(x + 55 * sc), s(y + 60 * sc)), fill=GOLD)
    d.ellipse((s(x - 55 * sc), s(y - 100 * sc), s(x + 55 * sc), s(y - 60 * sc)), fill=(250, 225, 140))
    for k in range(2):
        d.rectangle((s(x - 40 * sc + k * 50 * sc), s(y - 40 * sc), s(x - 10 * sc + k * 50 * sc), s(y - 10 * sc)), fill=DARKT)

def computer(d, x, y, w, fill_k):
    h = w * 0.62
    d.rounded_rectangle((s(x - w / 2), s(y - h / 2), s(x + w / 2), s(y + h / 2)), radius=s(10), fill=GREY)
    d.rectangle((s(x - w / 2 + 10), s(y - h / 2 + 10), s(x + w / 2 - 10), s(y + h / 2 - 10)), fill=DARKT)
    fh = (h - 20) * fill_k
    d.rectangle((s(x - w / 2 + 10), s(y + h / 2 - 10 - fh), s(x + w / 2 - 10), s(y + h / 2 - 10)), fill=GREEN)
    d.rectangle((s(x - w * 0.08), s(y + h / 2), s(x + w * 0.08), s(y + h / 2 + 22)), fill=GREY)
    d.rectangle((s(x - w * 0.25), s(y + h / 2 + 20), s(x + w * 0.25), s(y + h / 2 + 32)), fill=GREY)

def arrow(d, x0, y0, x1, y1, col, wdt=10):
    d.line([(s(x0), s(y0)), (s(x1), s(y1))], fill=col, width=int(s(wdt)))
    a = math.atan2(y1 - y0, x1 - x0)
    p = [(x1 + math.cos(a) * 26, y1 + math.sin(a) * 26), (x1 + math.cos(a + 2.4) * 26, y1 + math.sin(a + 2.4) * 26),
         (x1 + math.cos(a - 2.4) * 26, y1 + math.sin(a - 2.4) * 26)]
    d.polygon([(s(px), s(py)) for px, py in p], fill=col)

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    panel(d, 40, 120, 1040, 1010)
    if kind == "hook":
        g = ease_out(min(1, u / 0.5))
        galaxy(d, 480, 600, 400, gt, n=max(1, int(420 * g)))
        satellite(d, 830, 380 + math.sin(gt * 1.3) * 10, 0.7, gt)
        k = ease_back((u - 0.35) / 0.3)
        if k > 0: pill(d, 540, 200, 700, 104, "NOVO MAPA DA GALÁXIA", 50, k=k)
        paste_crow(img, s(880), s(860) + bob, s(200), gt, angle=tilt, flip=True)
    elif kind == "cat":
        g = ease_out(min(1, u / 0.7))
        galaxy(d, 540, 560, 440, gt, n=max(1, int(420 * g)))
        k = ease_back((u - 0.3) / 0.3)
        if k > 0: pill(d, 540, 230, 600, 110, "2,8 BILHÕES", 66, k=k)
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0: pill(d, 540, 870, 640, 84, "≈ 2 bilhões bem medidos", 42, bg=WHITE, k=k2)
        paste_crow(img, s(160), s(900) + bob, s(140), gt, angle=tilt * 0.5)
    elif kind == "dados":
        pos = [(200, 420), (420, 420), (640, 420), (860, 420), (200, 640), (420, 640), (640, 640), (860, 640)]
        for i, (x, y) in enumerate(pos):
            fk = max(0, min(1, (u * 1.6 - i * 0.1)))
            computer(d, x, y, 180, fk)
        k = ease_back((u - 0.25) / 0.3)
        if k > 0: pill(d, 540, 230, 560, 110, "+400 TB", 70, k=k)
        k2 = ease_back((u - 0.55) / 0.3)
        if k2 > 0: pill(d, 470, 880, 560, 84, "centenas de PCs", 46, bg=WHITE, k=k2)
        paste_crow(img, s(900), s(890) + bob, s(140), gt, angle=tilt * 0.5, flip=True)
    elif kind == "bn":
        cx_, cy_ = 500, 560
        for k in range(5):
            r = 120 + k * 18
            d.ellipse((s(cx_ - r), s(cy_ - r * 0.35), s(cx_ + r), s(cy_ + r * 0.35)), outline=ORANGE + (180 - k * 30,), width=int(s(6)))
        d.ellipse((s(cx_ - 95), s(cy_ - 95), s(cx_ + 95), s(cy_ + 95)), fill=(5, 3, 15))
        # estrela vizinha balançando
        a = gt * 1.6
        sx, sy = cx_ + 320 * math.cos(a), cy_ + 120 * math.sin(a)
        for t in range(1, 14):
            aa = a - t * 0.12
            px, py = cx_ + 320 * math.cos(aa), cy_ + 120 * math.sin(aa)
            d.ellipse((s(px - 5), s(py - 5), s(px + 5), s(py + 5)), fill=(255, 255, 255, 200 - t * 14))
        sun(d, sx, sy, 50, gt=gt)
        k = ease_back((u - 0.25) / 0.3)
        if k > 0: pill(d, 540, 230, 620, 110, "23 NOVOS", 70, k=k)
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0: pill(d, 540, 870, 520, 84, "a estrela balança", 46, bg=WHITE, k=k2)
        paste_crow(img, s(160), s(900) + bob, s(140), gt, angle=tilt * 0.5)
    elif kind == "plan":
        sun(d, 230, 560, 110, gt=gt)
        k1 = ease_back((u - 0.1) / 0.3)
        if k1 > 0:
            r = 70 * k1; x = 520
            d.ellipse((s(x - r), s(560 - r), s(x + r), s(560 + r)), fill=BROWN)
            for j in range(-2, 3):
                d.line([(s(x - r * 0.95), s(560 + j * r * 0.3)), (s(x + r * 0.95), s(560 + j * r * 0.3))], fill=(230, 190, 140), width=int(s(8)))
            if k1 > 0.9: pill(d, x, 690, 220, 70, "Júpiter", 38, bg=WHITE)
        k2 = ease_back((u - 0.3) / 0.3)
        if k2 > 0:
            r = 130 * k2; x = 820
            d.ellipse((s(x - r), s(560 - r), s(x + r), s(560 + r)), fill=(180, 120, 220))
            d.ellipse((s(x - r * 1.6), s(560 - r * 0.25), s(x + r * 1.6), s(560 + r * 0.25)), outline=ICE, width=int(s(8)))
            if k2 > 0.9: pill(d, x, 760, 260, 70, "mais pesado!", 38, bg=WHITE)
        k = ease_back((u - 0.45) / 0.3)
        if k > 0: pill(d, 540, 230, 640, 104, "MILHARES DE CANDIDATOS", 44, k=k)
        paste_crow(img, s(200), s(900) + bob, s(130), gt, angle=tilt * 0.5)
    elif kind == "vel":
        rnd = random.Random(85)
        for i in range(10):
            x, y = rnd.uniform(160, 920), rnd.uniform(330, 760)
            away = i % 2 == 0
            col = RED if away else BLUE
            star(d, s(x), s(y), s(34), col)
            off = 20 + 30 * ((gt * 0.8 + i * 0.13) % 1)
            dx, dy = (x - 540), (y - 560); n = math.hypot(dx, dy) or 1
            sgn = 1 if away else -1
            arrow(d, x + sgn * dx / n * 40, y + sgn * dy / n * 40, x + sgn * dx / n * (40 + off), y + sgn * dy / n * (40 + off), col, 7)
        k = ease_back((u - 0.25) / 0.3)
        if k > 0: pill(d, 540, 230, 600, 110, "85 MILHÕES", 66, k=k)
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0: pill(d, 540, 880, 520, 84, "antes: 34 milhões", 46, bg=WHITE, k=k2)
        paste_crow(img, s(540), s(570) + bob, s(150), gt, angle=tilt * 0.5)
    elif kind == "tempo":
        y = 640
        d.line([(s(120), s(y)), (s(960), s(y))], fill=WHITE, width=int(s(10)))
        pts = [(180, "2013", "lançado", GREEN), (540, "2025", "fim", YELLOW), (900, "2030+", "resto", ICE)]
        for i, (x, yr, lab, col) in enumerate(pts):
            k = ease_back((u - 0.1 - i * 0.18) / 0.3)
            if k <= 0: continue
            d.ellipse((s(x - 26 * k), s(y - 26 * k), s(x + 26 * k), s(y + 26 * k)), fill=col)
            if k > 0.9:
                pill(d, x, y + 110, 220, 84, yr, 50, bg=col)
                pill(d, x, y + 210, 220, 64, lab, 36, bg=WHITE)
        # barra "metade"
        k = ease_out(max(0, min(1, (u - 0.5) / 0.3)))
        if k > 0:
            d.rounded_rectangle((s(180), s(y - 110), s(180 + 360 * k), s(y - 60)), radius=s(20), fill=YELLOW)
        k2 = ease_back((u - 0.6) / 0.3)
        if k2 > 0: pill(d, 360, 440, 320, 84, "SÓ A METADE", 44, bg=WHITE, k=k2)
        satellite(d, 820, 340 + math.sin(gt * 1.3) * 10, 0.55, gt)
        k3 = ease_back((u - 0.05) / 0.3)
        if k3 > 0: pill(d, 540, 210, 560, 96, "1ª METADE DOS DADOS", 44, k=k3)
    elif kind == "outro":
        galaxy(d, 400, 560, 340, gt)
        paste_crow(img, s(840), s(600) + bob, s(280), gt, angle=tilt, flip=True)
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
