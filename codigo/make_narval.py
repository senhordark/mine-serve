"""Narval, o unicórnio do mar (dez/2026): estudo no Marine Ecology Progress Series (Ogawa et al.)
mostra que o narval tem a dieta menos variada entre os mamíferos do fiorde -> mais vulnerável
ao aquecimento do Ártico; e estudo na Nature Communications (nov/2026) com as duas hélices do dente.
Baseado em make_musaranho.py (mesmo corvo, fundo roxo). Ilustrações originais com PIL."""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp
from make_rubin import pill, starfield, s, DARKT

SEA = (40, 90, 160); SEA_D = (25, 60, 120); ICE = (225, 240, 255); ICE_D = (170, 200, 235)
GREY = (150, 160, 175); GREY_D = (100, 110, 128); BELLY = (215, 220, 228)
TUSK = (245, 236, 205); TUSK_D = (200, 185, 145)
SKY_BLUE = (150, 210, 255); GREEN = (90, 220, 120); PINK = (255, 120, 170)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="Ameaça escondida pro narval!",
         body="O Ártico tá mudando a comida do \"unicórnio do mar\""),
    dict(kind="dente", dur=5.0, label="FATO 01 / 06", title="O \"chifre\" é um dente!",
         body="Ele cresce do lado esquerdo da boca. E alguns narvais têm dois!"),
    dict(kind="tamanho", dur=5.0, label="FATO 02 / 06", title="Mais de 2 metros",
         body="O dente pode ter quase a metade do tamanho do corpo."),
    dict(kind="sente", dur=5.0, label="FATO 03 / 06", title="O dente sente o mar",
         body="Até 10 milhões de terminações nervosas: percebe se a água tá mais ou menos salgada."),
    dict(kind="espiral", dur=5.0, label="FATO 04 / 06", title="Segredo de engenharia",
         body="Duas espirais girando em sentidos opostos, como uma corda trançada."),
    dict(kind="mergulho", dur=5.0, label="FATO 05 / 06", title="Mergulho profundo",
         body="Desce a mais de 1.500 m e fica mais de 25 minutos lá embaixo."),
    dict(kind="cor", dur=5.0, label="FATO 06 / 06", title="A cor muda com a idade",
         body="Filhote cinza azulado, adulto com manchas, idoso quase branco."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual curiosidade te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES


def narwhal(d, cx, cy, sc, gt=0.0, flip=False, body=GREY, dark=GREY_D, spots=True, tusks=1, tusk_len=330):
    """Narval genérico (desenho original): corpo fusiforme sem barbatana dorsal, cauda em leque,
    dente reto em espiral saindo do lado esquerdo da cabeça."""
    f = -1 if flip else 1
    def X(v): return s(cx + f * v * sc)
    def Y(v): return s(cy + v * sc)
    def box(x0, y0, x1, y1): return (min(X(x0), X(x1)), min(Y(y0), Y(y1)), max(X(x0), X(x1)), max(Y(y0), Y(y1)))
    wag = math.sin(gt * 3) * 14
    # cauda
    d.polygon([(X(-190), Y(0)), (X(-270), Y(-55 + wag)), (X(-250), Y(0)), (X(-270), Y(55 + wag))], fill=dark)
    d.polygon([(X(-120), Y(-35)), (X(-200), Y(-10)), (X(-200), Y(10)), (X(-120), Y(35))], fill=body)
    # corpo
    d.ellipse(box(-170, -70, 150, 70), fill=body)
    d.ellipse(box(-120, 10, 130, 68), fill=BELLY)
    if spots:
        for (px, py, r) in ((-80, -30, 10), (-40, -45, 8), (0, -25, 9), (40, -48, 7), (-120, -10, 7), (70, -30, 8), (-10, -55, 6)):
            d.ellipse(box(px - r, py - r, px + r, py + r), fill=dark)
    # nadadeira peitoral
    d.polygon([(X(40), Y(35)), (X(0), Y(85)), (X(-10), Y(45))], fill=dark)
    # olho e boca
    d.ellipse(box(100, -18, 116, -2), fill=(20, 20, 30))
    d.arc(box(110, 5, 150, 30), 200, 340, fill=dark, width=max(1, int(s(3 * sc))))
    # dente(s)
    tl = tusk_len
    for k in range(tusks):
        y0 = -8 - k * 26
        ang = -0.08 - k * 0.12
        x1, y1 = 140 + tl * math.cos(ang), y0 + tl * math.sin(ang)
        w = 13
        d.polygon([(X(140), Y(y0 - w)), (X(x1), Y(y1)), (X(140), Y(y0 + w))], fill=TUSK)
        n = int(tl / 26)
        for i in range(1, n):
            t = i / n
            xa, ya = 140 + (x1 - 140) * t, y0 + (y1 - y0) * t
            ww = w * (1 - t)
            d.line([(X(xa - 6), Y(ya + ww)), (X(xa + 6), Y(ya - ww))], fill=TUSK_D, width=max(1, int(s(3 * sc))))


def ice(d, x, y, w):
    d.polygon([(s(x), s(y)), (s(x + w), s(y)), (s(x + w - 30), s(y + 40)), (s(x + 25), s(y + 45))], fill=ICE_D)
    d.polygon([(s(x + 10), s(y - 30)), (s(x + w - 15), s(y - 30)), (s(x + w), s(y)), (s(x), s(y))], fill=ICE)


def waves(d, y, gt, col=(255, 255, 255, 70)):
    for i in range(12):
        x = i * 100 + (gt * 40) % 100 - 50
        d.arc((s(x), s(y - 15), s(x + 100), s(y + 15)), 180, 360, fill=col, width=int(s(4)))


def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    sw = 8 * math.sin(gt * 2)
    if kind in ("hook", "outro"):
        starfield(d, gt, 20, 300)
        ice(d, 80, 300, 220); ice(d, 800, 270, 200)
        waves(d, 330, gt)
        k = ease_back((u - 0.05) / 0.3) if kind == "hook" else 1
        if k > 0:
            narwhal(d, 560, 520 + sw, 1.05 * min(1, k), gt)
        k2 = ease_back((u - 0.25) / 0.3) if kind == "hook" else 1
        if k2 > 0: pill(d, 640, 760, 600, 100, "UNICÓRNIO DO MAR", 54, k=k2)
        paste_crow(img, s(200), s(820) + bob, s(330), gt, angle=tilt)
        for i, (sx, sy, r) in enumerate([(150, 140, 26), (520, 90, 16), (1000, 120, 18)]):
            kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
            star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))
    elif kind == "dente":
        starfield(d, gt, 14, 900, seed=5)
        narwhal(d, 330, 330 + sw, 0.9, gt, tusk_len=300)
        k = ease_back((u - 0.15) / 0.3)
        if k > 0:
            # destaque no dente
            d.ellipse((s(440), s(230), s(560), s(350)), outline=YELLOW, width=int(s(8)))
            pill(d, 780, 200, 400, 100, "É UM DENTE!", 58, k=k)
        k2 = ease_back((u - 0.45) / 0.3)
        if k2 > 0:
            narwhal(d, 560, 640 + sw, 0.75 * min(1, k2), gt + 1, tusks=2, tusk_len=280)
            pill(d, 300, 800, 300, 90, "x2 !", 60, bg=SKY_BLUE, k=k2)
        paste_crow(img, s(900), s(900) + bob, s(190), gt, angle=tilt * 0.5, flip=True)
    elif kind == "tamanho":
        starfield(d, gt, 14, 900, seed=7)
        narwhal(d, 360, 420 + sw * 0.5, 1.0, gt, tusk_len=330)
        k = ease_out(min(1, max(0, (u - 0.1) / 0.4)))
        # régua do dente (mesmo comprimento do dente desenhado)
        x0, x1 = 500, 500 + 330 * k
        d.line([(s(x0), s(560)), (s(x1), s(560))], fill=YELLOW, width=int(s(8)))
        d.line([(s(x0), s(535)), (s(x0), s(585))], fill=YELLOW, width=int(s(8)))
        if k > 0.95:
            d.line([(s(x1), s(535)), (s(x1), s(585))], fill=YELLOW, width=int(s(8)))
            ctext(d, s(665), s(620), "dente: 2 m+", s(46), YELLOW)
        # régua do corpo
        k2 = ease_out(min(1, max(0, (u - 0.35) / 0.4)))
        bx0, bx1 = 90, 90 + 410 * k2
        d.line([(s(bx0), s(280)), (s(bx1), s(280))], fill=SKY_BLUE, width=int(s(8)))
        if k2 > 0.95: ctext(d, s(300), s(230), "corpo", s(44), SKY_BLUE)
        k3 = ease_back((u - 0.55) / 0.3)
        if k3 > 0: pill(d, 540, 760, 560, 100, "≈ METADE DO CORPO", 50, k=k3)
        paste_crow(img, s(900), s(930) + bob, s(180), gt, angle=tilt * 0.5, flip=True)
    elif kind == "sente":
        starfield(d, gt, 14, 900, seed=9)
        waves(d, 160, gt)
        narwhal(d, 300, 460 + sw * 0.5, 0.95, gt, tusk_len=340)
        # sinais saindo do dente
        for i in range(3):
            r = 40 + ((gt * 80 + i * 45) % 135)
            a = max(0, 200 - r)
            d.arc((s(820 - r), s(400 - r), s(820 + r), s(400 + r)), 300, 60, fill=(255, 214, 102, int(a)), width=int(s(6)))
        # gotas de água salgada
        for i, (x, y) in enumerate(((880, 220), (960, 330), (900, 560))):
            yy = y + 10 * math.sin(gt * 2 + i)
            d.ellipse((s(x - 28), s(yy - 20), s(x + 28), s(yy + 36)), fill=SKY_BLUE)
            d.polygon([(s(x - 24), s(yy)), (s(x), s(yy - 46)), (s(x + 24), s(yy))], fill=SKY_BLUE)
            ctext(d, s(x), s(yy + 10), "sal", s(26), DARKT)
        k = ease_back((u - 0.35) / 0.3)
        if k > 0: pill(d, 540, 740, 600, 100, "10 MILHÕES", 64, k=k)
        paste_crow(img, s(180), s(930) + bob, s(180), gt, angle=tilt * 0.5)
    elif kind == "espiral":
        starfield(d, gt, 14, 900, seed=11)
        # dente largo em corte, com duas hélices opostas
        d.rounded_rectangle((s(120), s(260), s(960), s(500)), radius=s(110), fill=TUSK)
        k = ease_out(min(1, max(0, (u - 0.05) / 0.5)))
        n = int(60 * k)
        for i in range(n):
            x = 160 + i * 13
            a = i * 0.32 + gt * 2
            y1 = 380 + 85 * math.sin(a)
            y2 = 380 + 85 * math.sin(-a + 1.2)
            d.ellipse((s(x - 11), s(y1 - 11), s(x + 11), s(y1 + 11)), fill=PINK)
            d.ellipse((s(x - 11), s(y2 - 11), s(x + 11), s(y2 + 11)), fill=(90, 150, 255))
        # setas de sentido
        ctext(d, s(320), s(560), "↻ uma", s(48), PINK)
        ctext(d, s(760), s(560), "a outra ↺", s(48), (130, 180, 255))
        k2 = ease_back((u - 0.45) / 0.3)
        if k2 > 0: pill(d, 540, 700, 560, 100, "= CORDA TRANÇADA", 52, k=k2)
        paste_crow(img, s(540), s(920) + bob, s(180), gt, angle=tilt * 0.5)
    elif kind == "mergulho":
        # mar em degradê
        for i in range(10):
            c = lerp(SEA, (10, 15, 50), i / 9)
            d.rectangle((s(0), s(120 + i * 70), s(1080), s(190 + i * 70)), fill=(*c, 200))
        waves(d, 120, gt)
        k = ease_out(min(1, max(0, (u - 0.05) / 0.6)))
        ny = 230 + 520 * k
        img2 = Image.new("RGBA", img.size, (0, 0, 0, 0)); d2 = ImageDraw.Draw(img2, "RGBA")
        narwhal(d2, 540, ny / 1, 0.6, gt, tusk_len=260)
        img2 = img2.rotate(-35, center=(s(540), s(ny)), resample=Image.BICUBIC)
        img.alpha_composite(img2); d = ImageDraw.Draw(img, "RGBA")
        # régua de profundidade
        d.line([(s(130), s(140)), (s(130), s(860))], fill=WHITE, width=int(s(6)))
        for i, lab in enumerate(("0 m", "500 m", "1.000 m", "1.500 m")):
            y = 140 + i * 240
            d.line([(s(110), s(y)), (s(150), s(y))], fill=WHITE, width=int(s(6)))
            ctext(d, s(250), s(y), lab, s(34), WHITE)
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0: pill(d, 780, 880, 400, 100, "+25 MIN", 64, bg=SKY_BLUE, k=k2)
        paste_crow(img, s(920), s(300) + bob, s(170), gt, angle=tilt * 0.5, flip=True)
    elif kind == "cor":
        starfield(d, gt, 14, 900, seed=13)
        cols = [((120, 140, 175), (85, 100, 140), False, 0, "filhote"),
                (GREY, GREY_D, True, 1, "adulto"),
                ((238, 240, 245), (200, 205, 215), True, 1, "idoso")]
        for i, (b, dk, sp, tk, lab) in enumerate(cols):
            k = ease_back((u - 0.05 - i * 0.18) / 0.3)
            if k <= 0: continue
            y = 200 + i * 230
            narwhal(d, 400, y + sw * 0.4, (0.45 + 0.12 * (i > 0)) * min(1, k), gt + i, body=b, dark=dk, spots=sp,
                    tusks=tk, tusk_len=240)
            ctext(d, s(860), s(y), lab, s(50), YELLOW)
        paste_crow(img, s(160), s(930) + bob, s(170), gt, angle=tilt * 0.5)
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
