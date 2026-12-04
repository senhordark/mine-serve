"""Tardígrado (estudo Penn State/Astrobiology: até 1.000 anos em Marte) — 04/12/2026, baseado em make_viralata.py."""
import math, sys, os, random
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, sun

RED = (240, 80, 70); DARKT = (40, 30, 70)
TB = (226, 196, 170); TB2 = (196, 160, 135); TBD = (90, 60, 50)   # tardígrado
MARS = (205, 95, 60); MARS2 = (165, 70, 45); MARSL = (230, 140, 95)
EARTHB = (70, 140, 220); EARTHG = (90, 180, 110); ICE = (190, 230, 250); ICE2 = (150, 205, 235)
GREY = (190, 195, 210); GREY2 = (140, 145, 165)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="O bichinho que aguentaria Marte!",
         body="Novo estudo sobre o tardígrado. Vem ver 6 fatos!"),
    dict(kind="marte", dur=5.0, label="FATO 01 / 06", title="+ de 1.000 anos em Marte",
         body="Secos e protegidos da luz ultravioleta, durariam mais de mil anos lá."),
    dict(kind="teste", dur=5.0, label="FATO 02 / 06", title="Quase 6 mil testados",
         body="Em solo como o de Marte. A atmosfera marciana, sozinha, não reduziu a sobrevivência."),
    dict(kind="ponto", dur=5.0, label="FATO 03 / 06", title="Cabe num ponto final",
         body="E tem 8 patinhas e o apelido de urso-d'água."),
    dict(kind="bola", dur=5.0, label="FATO 04 / 06", title="O truque da bolinha",
         body="Ele seca, se enrola e quase desliga o corpo para aguentar o pior."),
    dict(kind="espaco", dur=5.0, label="FATO 05 / 06", title="10 dias no espaço aberto",
         body="Em 2007, ficaram do lado de fora de uma cápsula. E alguns voltaram vivos!"),
    dict(kind="gelo", dur=5.0, label="FATO 06 / 06", title="30 anos congelados",
         body="No Japão, voltaram à vida após mais de 30 anos no gelo. Um até botou ovos!"),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual fato te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES

def s(v): return v * S2

def tardi(d, x, y, Lg, gt, flip=False, walk=1.0, col=TB, col2=TB2, curl=0.0, alpha=255):
    """tardígrado de lado, desenho original e fofo; x,y = centro; Lg ~ comprimento. curl 0..1 vira bolinha."""
    k = -1 if flip else 1
    u = Lg / 400.0
    P = lambda dx, dy: (s(x + k * dx * u), s(y + dy * u))
    def E_(cx, cy, rx, ry, fill):
        a, b = P(cx - rx, cy - ry), P(cx + rx, cy + ry)
        d.ellipse((min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1])), fill=fill)
    c1 = col + (alpha,); c2 = col2 + (alpha,)
    if curl >= 0.98:
        E_(0, 20, 120, 95, c1)
        for i in range(4):
            a0, b0 = P(-100 + i * 55, -50), P(-100 + i * 55, 100)
            d.arc((min(a0[0], b0[0]) - s(30 * u), a0[1], max(a0[0], b0[0]) + s(30 * u), b0[1]), 250, 290, fill=c2, width=int(s(6 * u)))
        E_(0, -10, 100, 45, (238, 214, 192, alpha))
        return
    sq = 1 - curl * 0.6
    # patas (4 de cada lado; as de trás mais escuras)
    for j, lx in enumerate([-140, -55, 35, 120]):
        for back in (1, 0):
            ph = gt * 7 + j * 1.3 + back * 3.1
            sw = math.sin(ph) * 14 * walk * (1 - curl)
            px = lx * sq + sw + (12 if back else 0)
            ln = 70 * (1 - curl * 0.9)
            cc = c2 if back else c1
            E_(px, 55 + ln * 0.5, 26, ln * 0.55 + 10, cc)
            if curl < 0.5:
                for cl in (-10, 0, 10):
                    d.line([P(px + cl, 55 + ln + 8), P(px + cl + 6 * k, 55 + ln + 22)], fill=TBD + (alpha,), width=int(max(1, s(5 * u))))
    # corpo segmentado (gordinho)
    E_(0, 10, 200 * sq, 90 + curl * 20, c1)
    for i in range(1, 5):
        xx = (-200 + i * 80) * sq
        a, b = P(xx - 30, -70), P(xx + 30, 90)
        d.arc((min(a[0], b[0]), a[1], max(a[0], b[0]), b[1]), 250, 290, fill=c2, width=int(s(6 * u)))
    E_(-20, -35, 140 * sq, 28, (238, 214, 192, alpha))
    # cabeça / boca em tubo
    hx = 175 * sq
    E_(hx, 0, 60, 62, c1)
    E_(hx + 48, 8, 20, 18, c2)
    E_(hx + 52, 8, 9, 8, TBD + (alpha,))
    blink = (gt % 3.2) < 0.12
    ex, ey = hx + 10, -22
    if blink or curl > 0.5:
        d.line([P(ex - 9, ey), P(ex + 9, ey)], fill=TBD + (alpha,), width=int(s(5 * u)))
    else:
        E_(ex, ey, 10, 11, TBD + (alpha,)); E_(ex + 3, ey - 4, 3.5, 3.5, (255, 255, 255, alpha))
    E_(hx - 18, 18, 14, 9, (240, 150, 150, 120))   # bochecha

def tun(d, x, y, r, col=TB, col2=TB2):
    """tardígrado em modo 'bolinha' (seco)."""
    d.ellipse((s(x - r), s(y - r * 0.8), s(x + r), s(y + r * 0.8)), fill=col)
    for i in range(1, 4):
        xx = x - r + i * r / 2
        d.arc((s(xx - r * 0.25), s(y - r * 0.75), s(xx + r * 0.25), s(y + r * 0.75)), 250, 290, fill=col2, width=int(s(4)))

def pill(d, cx, cy, w, h, text, size, bg=YELLOW, fg=DARKT, k=1.0):
    k = min(1, k)
    d.rounded_rectangle((s(cx - w / 2 * k), s(cy - h / 2 * k), s(cx + w / 2 * k), s(cy + h / 2 * k)), radius=s(h / 2 * k), fill=bg)
    if k > 0.6: ctext(d, s(cx), s(cy - size * 0.62 * k), text, s(size * k), fg)

def planet_mars(d, cx, cy, r, gt):
    d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), fill=MARS)
    rnd = random.Random(7)
    for i in range(9):
        a = rnd.uniform(0, 6.28); rr = rnd.uniform(0, r * 0.7); cr = rnd.uniform(r * 0.06, r * 0.14)
        px, py = cx + math.cos(a) * rr, cy + math.sin(a) * rr
        d.ellipse((s(px - cr), s(py - cr), s(px + cr), s(py + cr)), fill=MARS2)
    d.chord((s(cx - r * 0.5), s(cy - r), s(cx + r * 0.5), s(cy - r * 0.7)), 180, 360, fill=(250, 240, 235))
    d.ellipse((s(cx - r * 0.7), s(cy - r * 0.7), s(cx - r * 0.1), s(cy - r * 0.35)), fill=MARSL + (120,))

def mars_ground(d, top=860):
    d.rectangle((0, s(top), s(1080), s(1180)), fill=MARS)
    rnd = random.Random(3)
    for i in range(10):
        px = rnd.uniform(0, 1080); py = rnd.uniform(top + 30, 1150); r = rnd.uniform(10, 26)
        d.ellipse((s(px - r), s(py - r * 0.6), s(px + r), s(py + r * 0.6)), fill=MARS2)

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        if kind == "hook":
            planet_mars(d, 780, 330, 210, gt)
            tardi(d, 400, 700 + math.sin(gt * 3) * 10, 460, gt)
            k = ease_back((u - 0.2) / 0.3)
            if k > 0: pill(d, 330, 200, 520, 110, "MARTE?", 64, bg=RED, fg=WHITE, k=k)
            paste_crow(img, s(900), s(760) + bob, s(260), gt, angle=tilt, flip=True)
        else:
            tardi(d, 400, 640, 480, gt, walk=0.6)
            paste_crow(img, s(880), s(380) + bob, s(280), gt, angle=tilt, flip=True)
        for i, (sx, sy, r) in enumerate([(150, 110, 24), (980, 90, 18), (560, 70, 16)]):
            kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
            star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))
    elif kind == "marte":
        mars_ground(d, 820)
        sun(d, 170, 260, 70, gt, col=(255, 215, 110))
        # raios UV batendo na pedra (escudo)
        for i in range(5):
            ph = (gt * 1.2 + i * 0.2) % 1
            x0, y0 = 240 + i * 40, 330 + i * 10
            x1, y1 = x0 + (500 - x0) * ph, y0 + (600 - y0) * ph
            d.line([(s(x0), s(y0)), (s(x1), s(y1))], fill=(200, 120, 255, 200), width=int(s(10)))
        d.polygon([(s(380), s(820)), (s(450), s(610)), (s(620), s(580)), (s(760), s(640)), (s(800), s(820))], fill=(150, 80, 60))
        d.polygon([(s(450), s(610)), (s(620), s(580)), (s(560), s(650))], fill=(185, 105, 75))
        tun(d, 600, 860, 55)
        ctext(d, s(800), s(230), "UV", s(70), (210, 150, 255))
        k = ease_back((u - 0.35) / 0.3)
        if k > 0: pill(d, 540, 1010, 560, 110, "+1.000 ANOS", 70, bg=RED, fg=WHITE, k=k)
        paste_crow(img, s(920), s(520) + bob, s(220), gt, angle=tilt * 0.5, flip=True)
    elif kind == "teste":
        # 4 caixinhas de teste com bolinhas
        labels = ["solo", "ar de Marte", "UV", "UV + ar"]
        for i in range(4):
            bx, by = 130 + (i % 2) * 430, 230 + (i // 2) * 330
            kk = ease_back((u - 0.05 - i * 0.08) / 0.3)
            if kk <= 0.25: continue
            w_, h_ = 390 * min(1, kk), 250 * min(1, kk)
            d.rounded_rectangle((s(bx), s(by), s(bx + w_), s(by + h_)), radius=s(26), fill=(255, 255, 255, 50), outline=(255, 255, 255, 180), width=int(s(5)))
            if kk > 0.9:
                d.rectangle((s(bx + 12), s(by + 160), s(bx + w_ - 12), s(by + h_ - 12)), fill=MARS if i else (150, 110, 80))
                rnd = random.Random(i)
                for j in range(7):
                    tun(d, bx + 50 + j * 48, by + 140 + rnd.uniform(-15, 10), 20)
                ctext(d, s(bx + w_ / 2), s(by + 30), labels[i], s(42), WHITE)
        p = ease_out(min(1, max(0, (u - 0.4) / 0.4)))
        k = ease_back((u - 0.4) / 0.3)
        if k > 0: pill(d, 400, 950, 600, 120, f"≈ {int(6000 * p):,}".replace(",", "."), 78, k=k)
        k2 = ease_back((u - 0.55) / 0.3)
        if k2 > 0: pill(d, 830, 950, 260, 100, "28 DIAS", 50, bg=RED, fg=WHITE, k=k2)
        paste_crow(img, s(960), s(160) + bob, s(150), gt, angle=tilt * 0.5, flip=True)
    elif kind == "ponto":
        # frase com ponto final + lupa mostrando o tardígrado lá dentro
        ctext(d, s(300), s(200), "fim", s(140), WHITE)
        d.ellipse((s(420), s(310), s(450), s(340)), fill=WHITE)
        p = ease_out(min(1, max(0, (u - 0.1) / 0.4)))
        cx, cy, r = 620, 640, 80 + 230 * p
        d.line([(s(450), s(340)), (s(cx - r * 0.7), s(cy - r * 0.7))], fill=(255, 255, 255, 90), width=int(s(4)))
        d.ellipse((s(cx - r - 16), s(cy - r - 16), s(cx + r + 16), s(cy + r + 16)), fill=GREY2)
        d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), fill=(230, 240, 250))
        d.line([(s(cx + r * 0.72), s(cy + r * 0.72)), (s(cx + r * 1.15), s(cy + r * 1.15))], fill=GREY2, width=int(s(36)))
        if p > 0.3:
            tardi(d, cx - 10, cy - 10, r * 1.35, gt)
        k = ease_back((u - 0.5) / 0.3)
        if k > 0: pill(d, 280, 1000, 420, 110, "8 PATAS", 66, bg=RED, fg=WHITE, k=k)
        k2 = ease_back((u - 0.65) / 0.3)
        if k2 > 0: pill(d, 720, 1000, 470, 110, "URSO-D'ÁGUA", 54, k=k2)
        paste_crow(img, s(160), s(600) + bob, s(200), gt, angle=tilt * 0.5)
    elif kind == "bola":
        c = min(1, max(0, (u - 0.2) / 0.4))
        if c < 0.98:
            tardi(d, 540, 560, 460 * (1 - c * 0.4), gt, curl=c, walk=1 - c)
        else:
            tun(d, 540, 600, 150)
            ctext(d, s(540 + 150), s(430), "z", s(60), WHITE)
            ctext(d, s(540 + 200), s(380), "z", s(80), WHITE)
        for i in range(6):
            a = i * 1.05 + gt; rr = 280
            if c > 0.1:
                dx, dy = 540 + math.cos(a) * rr, 600 + math.sin(a) * rr * 0.6
                d.ellipse((s(dx - 14), s(dy - 20), s(dx + 14), s(dy + 14)), fill=(130, 190, 255, int(200 * (1 - c))))
        k = ease_back((u - 0.6) / 0.3)
        if k > 0: pill(d, 540, 950, 600, 110, "QUASE DESLIGADO", 58, bg=RED, fg=WHITE, k=k)
        paste_crow(img, s(900), s(300) + bob, s(220), gt, angle=tilt * 0.5, flip=True)
    elif kind == "espaco":
        # Terra embaixo, cápsula em órbita com caixinha aberta do lado de fora
        er = 520
        d.ellipse((s(540 - er), s(1000), s(540 + er), s(1000 + 2 * er)), fill=EARTHB)
        d.ellipse((s(200), s(1050), s(480), s(1200)), fill=EARTHG)
        d.ellipse((s(650), s(1080), s(900), s(1250)), fill=EARTHG)
        rnd = random.Random(5)
        for i in range(25):
            px, py = rnd.uniform(0, 1080), rnd.uniform(0, 950)
            kk = 0.5 + 0.5 * math.sin(gt * 2 + i)
            d.ellipse((s(px - 3), s(py - 3), s(px + 3), s(py + 3)), fill=(255, 255, 255, int(120 + 120 * kk)))
        ox = 540 + math.sin(gt * 0.6) * 40; oy = 470 + math.cos(gt * 0.6) * 15
        d.ellipse((s(ox - 170), s(oy - 150), s(ox + 170), s(oy + 150)), fill=GREY)
        d.ellipse((s(ox - 120), s(oy - 105), s(ox + 120), s(oy + 105)), fill=(170, 175, 195))
        d.rectangle((s(ox - 420), s(oy - 40), s(ox - 180), s(oy + 40)), fill=(70, 110, 200))
        d.rectangle((s(ox + 180), s(oy - 40), s(ox + 420), s(oy + 40)), fill=(70, 110, 200))
        for xx in (-360, -280, 240, 320):
            d.line([(s(ox + xx), s(oy - 40)), (s(ox + xx), s(oy + 40))], fill=(140, 170, 230), width=int(s(4)))
        # caixinha aberta
        d.rounded_rectangle((s(ox - 70), s(oy - 210), s(ox + 70), s(oy - 140)), radius=s(10), fill=(240, 240, 250))
        for j in range(3): tun(d, ox - 40 + j * 40, oy - 175, 16)
        k = ease_back((u - 0.35) / 0.3)
        if k > 0: pill(d, 540, 820, 460, 110, "10 DIAS", 70, bg=RED, fg=WHITE, k=k)
        if u > 0.6:
            k2 = ease_back((u - 0.6) / 0.3)
            pill(d, 540, 950, 520, 100, "ALGUNS VIVOS!", 56, k=k2)
        paste_crow(img, s(150), s(230) + bob, s(190), gt, angle=tilt * 0.5)
    elif kind == "gelo":
        melt = min(1, max(0, (u - 0.35) / 0.35))
        bx0, by0, bx1, by1 = 260, 360 + 200 * melt, 820, 820
        if melt < 1:
            d.rounded_rectangle((s(bx0), s(by0), s(bx1), s(by1)), radius=s(40), fill=ICE + (int(230 * (1 - melt)),))
            d.line([(s(bx0 + 60), s(by0 + 60)), (s(bx0 + 160), s(by0 + 40))], fill=(255, 255, 255, int(220 * (1 - melt))), width=int(s(12)))
        d.ellipse((s(160), s(800), s(920), s(900)), fill=ICE2 + (160,))
        tardi(d, 520, 620, 360, gt, walk=melt, curl=0 if melt > 0 else 0)
        if melt >= 1:
            for j in range(3):
                kk = ease_back((u - 0.75 - j * 0.05) / 0.2)
                if kk > 0:
                    ex = 780 + j * 50
                    d.ellipse((s(ex - 22 * kk), s(790 - 28 * kk), s(ex + 22 * kk), s(790 + 28 * kk)), fill=(255, 245, 220))
        k = ease_back((u - 0.15) / 0.3)
        if k > 0: pill(d, 540, 270, 520, 110, "+30 ANOS", 70, bg=RED, fg=WHITE, k=k)
        if melt >= 1:
            k2 = ease_back((u - 0.78) / 0.2)
            pill(d, 540, 1000, 380, 100, "OVOS!", 60, k=k2)
        paste_crow(img, s(930), s(560) + bob, s(200), gt, angle=tilt * 0.5, flip=True)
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
