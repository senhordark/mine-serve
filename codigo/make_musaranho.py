"""Musaranho novo no Colorado (Sorex miipuvuchi, CU Boulder, Journal of Mammalogy, dez/2026) —
primeiro mamífero terrestre novo dos EUA desde 1938. Baseado em make_pao.py (mesmo corvo, fundo roxo).
Ilustrações originais com PIL."""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp
from make_rubin import pill, starfield, s, DARKT

FUR = (138, 112, 92); FUR_D = (98, 78, 64); BELLY = (190, 170, 150); NOSE = (240, 150, 160)
ROCK = (92, 84, 120); ROCK_D = (70, 62, 98); SNOW = (240, 245, 255); PINE = (40, 120, 80)
BONE = (240, 232, 210); BONE_D = (190, 180, 160); COIN = (235, 190, 80); COIN_D = (190, 145, 50)
SKY_BLUE = (150, 210, 255); GREEN = (90, 220, 120); PINK = (255, 120, 170)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="Mamífero novo descoberto!",
         body="O primeiro dos EUA em quase 90 anos: um musaranho minúsculo"),
    dict(kind="nome", dur=5.0, label="FATO 01 / 06", title="Nome quer dizer \"minúsculo\"",
         body="Miipuvuchi vem da língua do povo ute, que vive na região."),
    dict(kind="peso", dur=5.0, label="FATO 02 / 06", title="Só 1 a 3 gramas",
         body="Mais leve que uma moeda, com uns 7,6 cm de comprimento."),
    dict(kind="ano", dur=5.0, label="FATO 03 / 06", title="O último foi em 1938",
         body="Antes dele, o último mamífero terrestre novo dos EUA foi um roedor do Texas."),
    dict(kind="cranio", dur=5.0, label="FATO 04 / 06", title="Tudo começou com um crânio",
         body="Em 2012, um crânio de ~1,3 cm era diferente. A confirmação levou mais de 10 anos."),
    dict(kind="dna", dur=5.0, label="FATO 05 / 06", title="Tomografia + DNA",
         body="Exames do crânio e o genoma inteiro confirmaram: é uma espécie nova."),
    dict(kind="nove", dur=5.0, label="FATO 06 / 06", title="Só 9 já foram achados",
         body="Todos nas montanhas San Juan (Colorado), entre 2.300 e 2.600 m de altitude."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual curiosidade te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES


def shrew(d, cx, cy, sc, gt=0.0, flip=False):
    """Musaranho genérico (desenho original): corpo oval, focinho comprido e pontudo, cauda."""
    f = -1 if flip else 1
    def X(v): return s(cx + f * v * sc)
    def Y(v): return s(cy + v * sc)
    sn = math.sin(gt * 9) * 4  # focinho farejando
    # cauda
    d.line([(X(-120), Y(20)), (X(-180), Y(10)), (X(-230), Y(-15))], fill=FUR_D, width=max(2, int(s(10 * sc))), joint="curve")
    # patas
    for px in (-70, 50):
        d.ellipse((min(X(px - 16), X(px + 16)), Y(40), max(X(px - 16), X(px + 16)), Y(62)), fill=NOSE)
    # corpo
    d.ellipse((min(X(-140), X(90)), Y(-70), max(X(-140), X(90)), Y(55)), fill=FUR)
    d.ellipse((min(X(-110), X(70)), Y(0), max(X(-110), X(70)), Y(55)), fill=BELLY)
    # cabeça + focinho
    d.ellipse((min(X(40), X(150)), Y(-60), max(X(40), X(150)), Y(30)), fill=FUR)
    d.polygon([(X(130), Y(-35)), (X(215 + sn), Y(-8)), (X(130), Y(20))], fill=FUR)
    d.ellipse((min(X(200 + sn), X(224 + sn)), Y(-18), max(X(200 + sn), X(224 + sn)), Y(4)), fill=NOSE)
    # orelha e olho
    d.ellipse((min(X(55), X(90)), Y(-72), max(X(55), X(90)), Y(-42)), fill=FUR_D)
    d.ellipse((min(X(108), X(124)), Y(-30), max(X(108), X(124)), Y(-14)), fill=(20, 15, 20))
    d.ellipse((min(X(113), X(118)), Y(-27), max(X(113), X(118)), Y(-22)), fill=WHITE)
    # bigodes
    for k in (-1, 1):
        d.line([(X(190), Y(-8)), (X(245), Y(-8 + k * 22))], fill=(230, 230, 230), width=max(1, int(s(2.5 * sc))))


def coin(d, cx, cy, r):
    d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), fill=COIN_D)
    d.ellipse((s(cx - r * 0.86), s(cy - r * 0.86), s(cx + r * 0.86), s(cy + r * 0.86)), fill=COIN)
    ctext(d, s(cx), s(cy), "$", s(r), COIN_D)


def skull(d, cx, cy, sc):
    d.ellipse((s(cx - 110 * sc), s(cy - 60 * sc), s(cx + 40 * sc), s(cy + 50 * sc)), fill=BONE)
    d.polygon([(s(cx + 20 * sc), s(cy - 35 * sc)), (s(cx + 170 * sc), s(cy + 5 * sc)), (s(cx + 20 * sc), s(cy + 40 * sc))], fill=BONE)
    d.ellipse((s(cx - 20 * sc), s(cy - 25 * sc), s(cx + 20 * sc), s(cy + 10 * sc)), fill=BONE_D)
    for i in range(6):
        x = cx + 40 * sc + i * 20 * sc
        d.polygon([(s(x), s(cy + 25 * sc)), (s(x + 12 * sc), s(cy + 25 * sc)), (s(x + 6 * sc), s(cy + 48 * sc))], fill=WHITE)


def mountains(d, base, gt):
    d.polygon([(s(-50), s(base)), (s(260), s(330)), (s(560), s(base))], fill=ROCK_D)
    d.polygon([(s(220), s(base)), (s(560), s(220)), (s(920), s(base))], fill=ROCK)
    d.polygon([(s(600), s(base)), (s(900), s(360)), (s(1150), s(base))], fill=ROCK_D)
    d.polygon([(s(490), s(290)), (s(560), s(220)), (s(630), s(290)), (s(590), s(275)), (s(560), s(300)), (s(530), s(275))], fill=SNOW)


def pine(d, x, y, sc):
    d.rectangle((s(x - 6 * sc), s(y - 10 * sc), s(x + 6 * sc), s(y + 20 * sc)), fill=(100, 70, 45))
    for k, w in enumerate((40, 32, 22)):
        yy = y - k * 28 * sc
        d.polygon([(s(x - w * sc), s(yy)), (s(x), s(yy - 50 * sc)), (s(x + w * sc), s(yy))], fill=PINE)


def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        starfield(d, gt, 20, 500)
        k = ease_back((u - 0.05) / 0.3) if kind == "hook" else 1
        if k > 0:
            shrew(d, 720, 560 + 6 * math.sin(gt * 2), 1.25 * min(1, k), gt)
        k2 = ease_back((u - 0.25) / 0.3) if kind == "hook" else 1
        if k2 > 0: pill(d, 720, 780, 520, 100, "ESPÉCIE NOVA", 58, k=k2)
        paste_crow(img, s(230), s(760) + bob, s(400), gt, angle=tilt)
        for i, (sx, sy, r) in enumerate([(150, 140, 26), (520, 90, 16), (1000, 120, 18)]):
            kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
            star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))
    elif kind == "nome":
        starfield(d, gt, 14, 900, seed=5)
        k = ease_back((u - 0.05) / 0.3)
        if k > 0:
            d.rounded_rectangle((s(140), s(120), s(940), s(380)), radius=s(40), fill=(255, 255, 255, 235))
            d.polygon([(s(380), s(370)), (s(460), s(370)), (s(360), s(470))], fill=(255, 255, 255, 235))
            ctext(d, s(540), s(205), "Miipuvuchi", s(70 * min(1, k)), DARKT)
            ctext(d, s(540), s(305), "= \"minúsculo\"", s(58 * min(1, k)), (120, 60, 160))
        k2 = ease_back((u - 0.3) / 0.3)
        if k2 > 0:
            shrew(d, 640, 640, 0.55 * min(1, k2), gt)
            # lupa
            d.ellipse((s(530), s(530), s(750), s(750)), outline=YELLOW, width=int(s(12)))
            d.line([(s(735), s(735)), (s(840), s(840))], fill=YELLOW, width=int(s(22)))
        paste_crow(img, s(250), s(820) + bob, s(220), gt, angle=tilt * 0.5)
    elif kind == "peso":
        starfield(d, gt, 14, 900, seed=7)
        # balança
        tiltb = 6 * math.sin(gt * 1.5) * (1 - min(1, u * 1.5))
        cx, top = 540, 230
        d.polygon([(s(cx - 60), s(640)), (s(cx + 60), s(640)), (s(cx), s(top))], fill=(200, 200, 220))
        y1, y2 = top + tiltb * 3, top - tiltb * 3
        d.line([(s(cx - 320), s(y1)), (s(cx + 320), s(y2))], fill=(230, 230, 245), width=int(s(14)))
        for x, y in ((cx - 300, y1), (cx + 300, y2)):
            d.line([(s(x), s(y)), (s(x - 90), s(y + 150))], fill=(200, 200, 220), width=int(s(5)))
            d.line([(s(x), s(y)), (s(x + 90), s(y + 150))], fill=(200, 200, 220), width=int(s(5)))
            d.pieslice((s(x - 120), s(y + 90), s(x + 120), s(y + 210)), 0, 180, fill=(210, 210, 230))
        shrew(d, cx - 300, y1 + 105, 0.45, gt)
        coin(d, cx + 300, y2 + 112, 52)
        k = ease_back((u - 0.3) / 0.3)
        if k > 0: pill(d, 540, 720, 380, 100, "1 A 3 g", 66, k=k)
        # régua
        k2 = ease_out(min(1, max(0, (u - 0.45) / 0.3)))
        if k2 > 0:
            d.rounded_rectangle((s(300), s(800), s(300 + 480 * k2), s(860)), radius=s(8), fill=(255, 220, 120))
            for i in range(int(17 * k2)):
                x = 320 + i * 27; d.line([(s(x), s(800)), (s(x), s(800 + (30 if i % 5 == 0 else 16)))], fill=DARKT, width=int(s(3)))
            if k2 > 0.95: ctext(d, s(540), s(900), "7,6 cm", s(44), WHITE)
        paste_crow(img, s(900), s(900) + bob, s(190), gt, angle=tilt * 0.5, flip=True)
    elif kind == "ano":
        starfield(d, gt, 14, 900, seed=9)
        k = ease_out(min(1, max(0, (u - 0.05) / 0.5)))
        d.line([(s(130), s(420)), (s(130 + 820 * k), s(420))], fill=(255, 255, 255, 220), width=int(s(10)))
        d.ellipse((s(105), s(395), s(155), s(445)), fill=SKY_BLUE)
        ctext(d, s(150), s(330), "1938", s(64), SKY_BLUE)
        # roedor simples (bolinha com orelhas redondas)
        d.ellipse((s(80), s(490), s(220), s(580)), fill=(200, 170, 120))
        d.ellipse((s(170), s(470), s(215), s(515)), fill=(220, 190, 140))
        d.ellipse((s(190), s(515), s(202), s(527)), fill=(20, 15, 20))
        d.line([(s(80), s(560)), (s(30), s(520))], fill=(200, 170, 120), width=int(s(6)))
        if k > 0.95:
            d.ellipse((s(925), s(395), s(975), s(445)), fill=YELLOW)
            ctext(d, s(930), s(330), "2026", s(64), YELLOW)
            shrew(d, 900, 540, 0.5, gt, flip=True)
        k2 = ease_back((u - 0.45) / 0.3)
        if k2 > 0: pill(d, 540, 680, 460, 110, "~90 ANOS", 70, k=k2)
        paste_crow(img, s(540), s(920) + bob, s(200), gt, angle=tilt * 0.5)
    elif kind == "cranio":
        starfield(d, gt, 14, 900, seed=11)
        d.rounded_rectangle((s(120), s(140), s(960), s(620)), radius=s(30), fill=(255, 255, 255, 30), outline=(255, 255, 255, 120), width=int(s(4)))
        k = ease_back((u - 0.05) / 0.35)
        if k > 0: skull(d, 500, 380, 1.4 * min(1, k))
        ctext(d, s(540), s(570), "crânio de ~1,3 cm", s(46), WHITE)
        k2 = ease_back((u - 0.35) / 0.3)
        if k2 > 0: pill(d, 340, 720, 300, 100, "2012", 66, k=k2)
        k3 = ease_back((u - 0.5) / 0.3)
        if k3 > 0: pill(d, 740, 720, 380, 100, "+10 ANOS", 62, bg=SKY_BLUE, k=k3)
        paste_crow(img, s(540), s(940) + bob, s(190), gt, angle=tilt * 0.5)
    elif kind == "dna":
        starfield(d, gt, 14, 900, seed=13)
        # tela de exame
        d.rounded_rectangle((s(80), s(160), s(500), s(560)), radius=s(24), fill=(20, 30, 60), outline=SKY_BLUE, width=int(s(6)))
        skull(d, 270, 360, 0.9)
        sy = 180 + (gt * 160) % 360
        d.line([(s(95), s(sy)), (s(485), s(sy))], fill=(120, 255, 200, 200), width=int(s(5)))
        ctext(d, s(290), s(610), "tomografia", s(40), WHITE)
        # DNA dupla hélice
        k = ease_out(min(1, max(0, (u - 0.2) / 0.4)))
        n = int(14 * k)
        for i in range(n):
            y = 170 + i * 28; a = gt * 2 + i * 0.5
            x1, x2 = 780 + 120 * math.sin(a), 780 - 120 * math.sin(a)
            d.line([(s(x1), s(y)), (s(x2), s(y))], fill=(255, 255, 255, 140), width=int(s(4)))
            d.ellipse((s(x1 - 14), s(y - 14), s(x1 + 14), s(y + 14)), fill=PINK)
            d.ellipse((s(x2 - 14), s(y - 14), s(x2 + 14), s(y + 14)), fill=SKY_BLUE)
        ctext(d, s(780), s(610), "genoma", s(40), WHITE)
        k2 = ease_back((u - 0.55) / 0.3)
        if k2 > 0: pill(d, 540, 740, 560, 100, "ESPÉCIE NOVA ✓", 56, bg=GREEN, k=k2)
        paste_crow(img, s(540), s(940) + bob, s(180), gt, angle=tilt * 0.5)
    elif kind == "nove":
        starfield(d, gt, 10, 200, seed=15)
        mountains(d, 700, gt)
        # faixa de altitude
        d.rectangle((s(0), s(420), s(1080), s(560)), fill=(120, 255, 200, 45))
        for x, y in ((120, 650), (330, 600), (760, 590), (980, 660), (450, 680)):
            pine(d, x, y, 0.9)
        ctext(d, s(170), s(400), "2.600 m", s(34), WHITE)
        ctext(d, s(170), s(585), "2.300 m", s(34), WHITE)
        n = int(9 * ease_out(min(1, max(0, (u - 0.1) / 0.5))))
        for i in range(n):
            x = 380 + (i % 5) * 80 + (i // 5) * 40; y = 470 + (i // 5) * 50
            d.ellipse((s(x - 20), s(y - 20), s(x + 20), s(y + 20)), fill=YELLOW, outline=DARKT, width=int(s(3)))
        k = ease_back((u - 0.5) / 0.3)
        if k > 0: pill(d, 540, 790, 360, 100, f"SÓ {max(n,1)}", 70, k=k)
        shrew(d, 860, 790, 0.45, gt, flip=True)
        paste_crow(img, s(200), s(900) + bob, s(190), gt, angle=tilt * 0.5)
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
