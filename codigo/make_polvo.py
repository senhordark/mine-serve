"""Menor polvo do Brasil mora no lixo (10/12/2026) — baseado em make_escorpiao.py (mesmo corvo, fundo roxo)."""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp

RED = (240, 80, 70); DARKT = (40, 30, 70)
OCT = (236, 110, 70); OCT2 = (200, 80, 50); OCTL = (255, 170, 130)
WATER = (40, 110, 190); WATERD = (20, 50, 120); SAND = (214, 190, 140)
CAN = (190, 200, 215); CAN2 = (150, 160, 180); GLASS = (120, 220, 180)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="O menor polvo do Brasil mora no lixo!",
         body="Todo mundo tá falando do polvinho flagrado em latas no mar do Rio."),
    dict(kind="colher", dur=5.0, label="FATO 01 / 06", title="Cabe numa colher de sopa",
         body="O corpo tem menos de 3,5 cm e ele pesa cerca de 15 gramas."),
    dict(kind="novo", dur=5.0, label="FATO 02 / 06", title="Só ganhou nome em 2021",
         body="Os cientistas descreveram a espécie nova há poucos anos."),
    dict(kind="nome", dur=5.0, label="FATO 03 / 06", title="Nome de monstro gigante",
         body="Paroctopus cthulu: homenagem irônica a um monstro de livro de terror."),
    dict(kind="lixo", dur=5.0, label="FATO 04 / 06", title="O nosso lixo vira casa",
         body="Latas, garrafas e plásticos. No estudo, nenhum estava numa concha."),
    dict(kind="ovos", dur=5.0, label="FATO 05 / 06", title="Ovos grudados na lata",
         body="A mãe gruda um por um. São dezenas; outros polvos botam milhares."),
    dict(kind="mapa", dur=5.0, label="FATO 06 / 06", title="Só existe no Brasil",
         body="Do Espírito Santo a Santa Catarina, em águas com menos de 5 metros."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual curiosidade te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES

def s(v): return v * S2

def pill(d, cx, cy, w, h, text, size, bg=YELLOW, fg=DARKT, k=1.0):
    k = min(1, k)
    d.rounded_rectangle((s(cx - w / 2 * k), s(cy - h / 2 * k), s(cx + w / 2 * k), s(cy + h / 2 * k)), radius=s(h / 2 * k), fill=bg)
    if k > 0.6: ctext(d, s(cx), s(cy - size * 0.62 * k), text, s(size * k), fg)

def octopus(d, cx, cy, sc=1.0, gt=0.0, col=OCT, col2=OCT2, arms=8, spread=1.0, eyes=True):
    """Polvo simples: manto oval + braços ondulados. (cx, cy) = centro da cabeça."""
    for i in range(arms):
        base = math.pi * (0.15 + 0.7 * i / max(1, arms - 1))  # leque para baixo
        ang = math.pi / 2 + (base - math.pi / 2) * 1.7 * spread
        pts = []
        for k in range(14):
            t = k / 13
            r = (40 + 150 * t) * sc
            a = ang + 0.35 * math.sin(gt * 2.2 + i * 0.9 + t * 4) * t
            pts.append((s(cx + math.cos(a) * r), s(cy + 40 * sc + math.sin(a) * r)))
        for k in range(len(pts) - 1):
            w = int(s(max(3, (22 - 18 * k / 13) * sc)))
            d.line([pts[k], pts[k + 1]], fill=col2 if i % 2 else col, width=w)
            d.ellipse((pts[k + 1][0] - w / 2, pts[k + 1][1] - w / 2, pts[k + 1][0] + w / 2, pts[k + 1][1] + w / 2), fill=col2 if i % 2 else col)
    d.ellipse((s(cx - 70 * sc), s(cy - 95 * sc), s(cx + 70 * sc), s(cy + 60 * sc)), fill=col)
    d.ellipse((s(cx - 40 * sc), s(cy - 80 * sc), s(cx - 5 * sc), s(cy - 45 * sc)), fill=OCTL + (160,))
    if eyes:
        for dx in (-30, 30):
            d.ellipse((s(cx + (dx - 16) * sc), s(cy + 5 * sc), s(cx + (dx + 16) * sc), s(cy + 37 * sc)), fill=WHITE)
            d.ellipse((s(cx + (dx - 7) * sc), s(cy + 14 * sc), s(cx + (dx + 7) * sc), s(cy + 30 * sc)), fill=(30, 20, 40))

def water(d, gt, top=110, bot=1000):
    for i in range(10):
        y0 = top + i * (bot - top) / 10
        d.rectangle((s(40), s(y0), s(1040), s(y0 + (bot - top) / 10 + 1)), fill=lerp(WATER, WATERD, i / 9) + (170,))
    for i in range(4):  # raios de luz
        x = 160 + i * 240 + 30 * math.sin(gt * 0.7 + i)
        d.polygon([(s(x), s(top)), (s(x + 70), s(top)), (s(x + 170), s(bot)), (s(x + 60), s(bot))], fill=(255, 255, 255, 18))

def bubbles(d, gt, xs=(200, 480, 760, 940), bot=950):
    for i, bx in enumerate(xs):
        p = (gt * 0.25 + i * 0.27) % 1
        x = bx + 18 * math.sin(gt * 2 + i); y = bot - 780 * p
        d.ellipse((s(x - 12), s(y - 12), s(x + 12), s(y + 12)), outline=(220, 240, 255, int(200 * (1 - p))), width=int(s(4)))

def sand(d, y=900, bot=1000):
    pts = [(s(40), s(bot))] + [(s(x), s(y + 14 * math.sin(x / 90))) for x in range(40, 1041, 40)] + [(s(1040), s(bot))]
    d.polygon(pts, fill=SAND)

def can_side(d, cx, cy, w, h, ang=0):
    """Lata deitada (vista de lado), abertura virada para a esquerda."""
    d.rounded_rectangle((s(cx - w / 2), s(cy - h / 2), s(cx + w / 2), s(cy + h / 2)), radius=s(18), fill=CAN)
    for k in range(3):
        d.line([(s(cx - w / 2 + 30), s(cy - h / 2 + 22 + k * h * 0.3)), (s(cx + w / 2 - 10), s(cy - h / 2 + 22 + k * h * 0.3))], fill=CAN2, width=int(s(6)))
    d.rectangle((s(cx - w * 0.15), s(cy - h / 2), s(cx + w * 0.25), s(cy + h / 2)), fill=(230, 90, 90))
    d.ellipse((s(cx - w / 2 - 30), s(cy - h / 2), s(cx - w / 2 + 30), s(cy + h / 2)), fill=(70, 70, 90))
    d.ellipse((s(cx - w / 2 - 30), s(cy - h / 2), s(cx - w / 2 + 30), s(cy + h / 2)), outline=CAN, width=int(s(8)))

def bottle(d, cx, cy, sc=1.0):
    d.rounded_rectangle((s(cx - 150 * sc), s(cy - 60 * sc), s(cx + 90 * sc), s(cy + 60 * sc)), radius=s(40 * sc), fill=GLASS + (150,))
    d.rectangle((s(cx + 80 * sc), s(cy - 25 * sc), s(cx + 170 * sc), s(cy + 25 * sc)), fill=GLASS + (150,))
    d.rectangle((s(cx + 165 * sc), s(cy - 30 * sc), s(cx + 185 * sc), s(cy + 30 * sc)), fill=(80, 160, 130))
    d.line([(s(cx - 120 * sc), s(cy - 40 * sc)), (s(cx + 60 * sc), s(cy - 40 * sc))], fill=(255, 255, 255, 140), width=int(s(8 * sc)))

def shell(d, cx, cy, sc=1.0):
    d.pieslice((s(cx - 70 * sc), s(cy - 70 * sc), s(cx + 70 * sc), s(cy + 70 * sc)), 180, 360, fill=(250, 220, 200))
    for k in range(5):
        a = math.pi * (1 + (k + 0.5) / 5)
        d.line([(s(cx), s(cy)), (s(cx + math.cos(a) * 66 * sc), s(cy + math.sin(a) * 66 * sc))], fill=(220, 170, 150), width=int(s(5)))

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        water(d, gt); sand(d); bubbles(d, gt)
        can_side(d, 640, 800, 380, 190)
        peek = ease_out(min(1, u / 0.5)) if kind == "hook" else 1
        octopus(d, 440 - 60 * peek, 760, 0.75, gt, spread=0.8)
        if kind == "hook":
            k = ease_back((u - 0.3) / 0.3)
            if k > 0: pill(d, 600, 230, 600, 110, "MENOR DO BRASIL", 56, bg=RED, fg=WHITE, k=k)
        paste_crow(img, s(860), s(470) + bob, s(330), gt, angle=tilt * 0.5, flip=True)
    elif kind == "colher":
        # colher de sopa grande com o polvinho dentro
        d.ellipse((s(170), s(380), s(650), s(700)), fill=(205, 210, 225))
        d.ellipse((s(195), s(400), s(625), s(680)), fill=(230, 233, 242))
        d.polygon([(s(630), s(520)), (s(1000), s(440)), (s(1010), s(480)), (s(640), s(570))], fill=(205, 210, 225))
        octopus(d, 410, 470, 0.85, gt, spread=0.7)
        k1 = ease_back((u - 0.2) / 0.3); k2 = ease_back((u - 0.4) / 0.3)
        if k1 > 0: pill(d, 280, 200, 360, 120, "< 3,5 cm", 74, k=k1)
        if k2 > 0: pill(d, 780, 200, 300, 120, "15 g", 80, bg=(245, 240, 255), k=k2)
        paste_crow(img, s(840), s(800) + bob, s(360), gt, angle=tilt * 0.5, flip=True)
    elif kind == "novo":
        # prancheta com "ESPÉCIE NOVA" e o polvo carimbado
        d.rounded_rectangle((s(180), s(150), s(720), s(900)), radius=s(30), fill=(245, 240, 255))
        d.rounded_rectangle((s(360), s(115), s(540), s(185)), radius=s(20), fill=(150, 140, 180))
        ctext(d, s(450), s(220), "ESPÉCIE NOVA", s(56), DARKT)
        for k in range(4):
            d.line([(s(240), s(640 + k * 55)), (s(660 - (k % 2) * 120), s(640 + k * 55))], fill=(190, 180, 215), width=int(s(10)))
        octopus(d, 450, 420, 0.8, gt, spread=0.7)
        k = ease_back((u - 0.3) / 0.3)
        if k > 0: pill(d, 820, 300, 300, 130, "2021", 96, bg=YELLOW, k=k)
        paste_crow(img, s(870), s(780) + bob, s(330), gt, angle=tilt * 0.5, flip=True)
    elif kind == "nome":
        water(d, gt); bubbles(d, gt)
        # sombra gigante de polvo-monstro (silhueta genérica) atrás
        g = ease_out(min(1, u / 0.6))
        octopus(d, 560, 420, 2.6 * (0.7 + 0.3 * g), gt * 0.5, col=(30, 15, 60, 170), col2=(30, 15, 60, 150), eyes=False)
        for dx in (-70, 70):
            d.ellipse((s(560 + dx - 26), s(470 - 14), s(560 + dx + 26), s(470 + 14)), fill=(255, 220, 90, int(220 * g)))
        sand(d)
        octopus(d, 300, 830, 0.35, gt, spread=0.8)
        k = ease_back((u - 0.4) / 0.3)
        if k > 0: pill(d, 640, 960, 420, 90, "MINÚSCULO!", 54, bg=YELLOW, k=k)
        paste_crow(img, s(880), s(820) + bob, s(280), gt, angle=tilt * 0.5, flip=True)
    elif kind == "lixo":
        water(d, gt); sand(d); bubbles(d, gt)
        bottle(d, 330, 770, 1.0)
        octopus(d, 250, 760, 0.35, gt, spread=0.5)
        can_side(d, 760, 830, 260, 130)
        d.rounded_rectangle((s(560), s(560), s(760), s(680)), radius=s(20), fill=(255, 200, 80, 200))  # pote plástico
        # concha vazia riscada
        shell(d, 820, 330, 1.0)
        k = ease_back((u - 0.35) / 0.3)
        if k > 0:
            w = 14 * k
            d.line([(s(720), s(230)), (s(920), s(370))], fill=RED, width=int(s(w)))
            d.line([(s(920), s(230)), (s(720), s(370))], fill=RED, width=int(s(w)))
        paste_crow(img, s(250), s(330) + bob, s(300), gt, angle=tilt * 0.5)
    elif kind == "ovos":
        water(d, gt); sand(d)
        # lata vista por dentro (corte), ovos grudados no teto
        d.rounded_rectangle((s(120), s(330), s(820), s(760)), radius=s(40), fill=CAN)
        d.rounded_rectangle((s(150), s(360), s(790), s(730)), radius=s(30), fill=(60, 60, 85))
        n = int(26 * ease_out(min(1, u / 0.7)))
        for i in range(n):
            x = 190 + (i % 13) * 46; y = 380 + (i // 13) * 70
            d.line([(s(x), s(y)), (s(x), s(y + 18))], fill=(230, 230, 230), width=int(s(3)))
            d.ellipse((s(x - 13), s(y + 18), s(x + 13), s(y + 62)), fill=(255, 250, 225))
        octopus(d, 470, 610, 0.45, gt, spread=0.6)
        k1 = ease_back((u - 0.3) / 0.3); k2 = ease_back((u - 0.5) / 0.3)
        if k1 > 0: pill(d, 250, 200, 340, 110, "DEZENAS", 60, k=k1)
        if k2 > 0: pill(d, 730, 200, 520, 110, "OUTROS: MILHARES", 50, bg=(245, 240, 255), k=k2)
        paste_crow(img, s(920), s(860) + bob, s(260), gt, angle=tilt * 0.5, flip=True)
    elif kind == "mapa":
        # faixa de litoral estilizada (terra à esquerda, mar à direita) com trecho destacado
        d.rectangle((s(40), s(110), s(1040), s(1000)), fill=WATER + (150,))
        coast = [(s(40), s(110)), (s(560), s(110))]
        for k in range(10):
            yy = 110 + k * 100
            coast.append((s(560 - k * 38 + 25 * math.sin(k * 1.7)), s(yy)))
        coast += [(s(140), s(1000)), (s(40), s(1000))]
        d.polygon(coast, fill=(120, 190, 110))
        g = ease_out(min(1, u / 0.6))
        y0, y1 = 300, 300 + 520 * g
        for k in range(int(10 * g) + 1):
            yy = y0 + k * 52
            if yy > y1: break
            xx = 560 - (yy - 110) / 100 * 38 + 25 * math.sin((yy - 110) / 100 * 1.7) + 30
            d.ellipse((s(xx - 16), s(yy - 16), s(xx + 16), s(yy + 16)), fill=YELLOW)
        ctext(d, s(300), s(250), "ES", s(54), WHITE)
        if g > 0.95: ctext(d, s(230), s(850), "SC", s(54), WHITE)
        k = ease_back((u - 0.5) / 0.3)
        if k > 0: pill(d, 800, 600, 340, 120, "< 5 m", 84, bg=(245, 240, 255), k=k)
        octopus(d, 780, 330, 0.5, gt, spread=0.7)
        paste_crow(img, s(880), s(850) + bob, s(260), gt, angle=tilt * 0.5, flip=True)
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
