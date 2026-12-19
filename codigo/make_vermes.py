"""Vermes priapulídeos, os "vermes de areia de verdade" (dez/2026): genomas de duas espécies suecas
(Halicryptus spinulosus e Priapulus caudatus) na Nature, Queen Mary University of London
(Martín-Durán e de Mendoza). Gancho: Duna Parte 3 nos cinemas. Baseado em make_narval.py
(mesmo corvo, fundo roxo). Ilustrações originais com PIL: verme marinho real, NÃO o verme do filme."""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp
from make_rubin import pill, starfield, s, DARKT

MUD = (120, 85, 60); MUD_D = (85, 60, 45); SEA = (40, 90, 160)
WORM = (238, 170, 150); WORM_D = (200, 120, 105); SPINE = (120, 60, 50); TAIL = (250, 205, 185)
SKY_BLUE = (150, 210, 255); GREEN = (90, 220, 120); PINK = (255, 120, 170); STONE = (165, 150, 135)
STONE_D = (120, 108, 98); ICE = (225, 240, 255); BOAT = (210, 80, 70); STEEL = (180, 190, 205)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="O verme de areia de verdade!",
         body="Duna tá nos cinemas, e a ciência revelou o segredo deste verme do fundo do mar"),
    dict(kind="tempo", dur=5.0, label="FATO 01 / 06", title="540 milhões de anos",
         body="Ele cava o fundo do mar desde o Cambriano, e o corpo quase não mudou."),
    dict(kind="raro", dur=5.0, label="FATO 02 / 06", title="Só 22 espécies",
         body="Os priapulídeos são raros: só 22 espécies conhecidas vivas hoje."),
    dict(kind="tamanho", dur=5.0, label="FATO 03 / 06", title="De 0,2 mm a 39 cm",
         body="Tem uns menores que 1 milímetro e outros com quase 40 centímetros."),
    dict(kind="cacador", dur=5.0, label="FATO 04 / 06", title="Caçador enterrado",
         body="Ele se enterra no fundo do mar e caça bichos lentos, como outros vermes."),
    dict(kind="coleta", dur=5.0, label="FATO 05 / 06", title="Caçada no gelo da Suécia",
         body="Barco no inverno, em dezembro: 2 a 3 horas pra pegar só um punhado."),
    dict(kind="genoma", dur=5.0, label="FATO 06 / 06", title="Um cofre genético",
         body="Genoma com cópia extra. Separadas há 450 milhões de anos, 2 espécies ainda têm 8 cromossomos que combinam."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual curiosidade te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES


def worm(d, x0, y0, length, sc, gt=0.0, ang=0.0, col=WORM, dark=WORM_D, spines=True, tail=True, wig=1.0):
    """Priapulídeo genérico (desenho original): tronco cilíndrico com anéis, 'cabeça' em barril com
    fileiras de espinhos pequenos, e cauda com bolinhas. Começa na cabeça (x0, y0) e segue no ângulo ang."""
    n = 14
    pts = []
    ca, sa = math.cos(ang), math.sin(ang)
    for i in range(n + 1):
        t = i / n
        along = t * length
        side = math.sin(t * 5 + gt * 2.5) * 18 * wig * t
        pts.append((x0 - ca * along - sa * side, y0 - sa * along + ca * side))
    r = 34 * sc
    if tail:
        tx, ty = pts[-1]
        for k in range(7):
            a = k * 0.9 + gt
            rr = 13 * sc
            cx, cy = tx - ca * (20 + (k % 3) * 16) * sc + math.cos(a) * 12 * sc, ty - sa * (20 + (k % 3) * 16) * sc + math.sin(a) * 12 * sc
            d.ellipse((s(cx - rr), s(cy - rr), s(cx + rr), s(cy + rr)), fill=TAIL, outline=dark, width=max(1, int(s(2))))
    for i in range(n, -1, -1):
        px, py = pts[i]
        rr = r * (0.75 + 0.25 * (1 - i / n))
        d.ellipse((s(px - rr), s(py - rr), s(px + rr), s(py + rr)), fill=col)
    for i in range(3, n, 1):
        px, py = pts[i]
        rr = r * (0.75 + 0.25 * (1 - i / n))
        d.arc((s(px - rr), s(py - rr), s(px + rr), s(py + rr)), math.degrees(ang) - 70, math.degrees(ang) + 70,
              fill=dark, width=max(1, int(s(3))))
    # cabeça em barril
    hx, hy = x0 + ca * 30 * sc, y0 + sa * 30 * sc
    hr = r * 1.15
    d.ellipse((s(hx - hr), s(hy - hr), s(hx + hr), s(hy + hr)), fill=col, outline=dark, width=max(1, int(s(3))))
    if spines:
        for row in range(3):
            rad = hr * (0.35 + 0.28 * row)
            m = 6 + row * 3
            for j in range(m):
                a = j / m * 2 * math.pi + row * 0.3
                px, py = hx + math.cos(a) * rad, hy + math.sin(a) * rad
                l = 6 * sc
                d.polygon([(s(px - l * 0.6), s(py)), (s(px + math.cos(a) * l * 1.6), s(py + math.sin(a) * l * 1.6)),
                           (s(px + l * 0.6), s(py))], fill=SPINE)
    d.ellipse((s(hx + ca * hr * 0.6 - 7 * sc), s(hy + sa * hr * 0.6 - 7 * sc), s(hx + ca * hr * 0.6 + 7 * sc),
               s(hy + sa * hr * 0.6 + 7 * sc)), fill=(60, 30, 30))


def seafloor(d, y, gt):
    top = 230
    for i in range(10):
        c = lerp(SEA, (20, 30, 80), i / 9)
        d.rectangle((s(0), s(top + i * (y - top) / 10), s(1080), s(top + (i + 1) * (y - top) / 10 + 2)), fill=(*c, 170))
    d.rectangle((s(0), s(y), s(1080), s(1060)), fill=MUD)
    for i in range(18):
        x = (i * 173) % 1060 + 10; yy = y + 30 + (i * 97) % 300
        d.ellipse((s(x), s(yy), s(x + 22), s(yy + 12)), fill=MUD_D)
    for i in range(6):
        x = (i * 211 + 60) % 1000; yy = 300 + (i * 137) % max(40, y - 340)
        r = 8 + 4 * math.sin(gt * 2 + i)
        d.ellipse((s(x - r), s(yy - r - (gt * 30) % 40), s(x + r), s(yy + r - (gt * 30) % 40)), outline=(255, 255, 255, 110), width=int(s(3)))


def bristle(d, x, y, gt, col=(120, 200, 160)):
    for i in range(6):
        px = x + i * 26; py = y + math.sin(gt * 2 + i) * 6
        d.ellipse((s(px - 15), s(py - 13), s(px + 15), s(py + 13)), fill=col)
        d.line([(s(px), s(py - 12)), (s(px - 6), s(py - 30))], fill=col, width=int(s(3)))
        d.line([(s(px), s(py + 12)), (s(px - 6), s(py + 30))], fill=col, width=int(s(3)))


def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        seafloor(d, 520, gt)
        k = ease_out(min(1, max(0, (u - 0.05) / 0.5))) if kind == "hook" else 1
        worm(d, 560, 520 - 230 * k, 420, 1.1, gt, ang=-1.35)
        d.rectangle((s(0), s(520), s(1080), s(1060)), fill=MUD)
        d.ellipse((s(470), s(495), s(650), s(545)), fill=MUD_D)
        k2 = ease_back((u - 0.3) / 0.3) if kind == "hook" else 1
        if k2 > 0: pill(d, 560, 700, 560, 100, "PRIAPULÍDEO", 58, k=k2)
        paste_crow(img, s(190), s(860) + bob, s(300), gt, angle=tilt)
        for i, (sx, sy, r) in enumerate([(150, 140, 26), (900, 90, 18), (1000, 260, 16)]):
            kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
            star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))
    elif kind == "tempo":
        starfield(d, gt, 14, 900, seed=5)
        # pedra com marca de fóssil
        d.rounded_rectangle((s(70), s(180), s(480), s(560)), radius=s(40), fill=STONE)
        worm(d, 400, 300, 280, 0.75, 0.0, ang=-0.4, col=STONE_D, dark=(95, 85, 78), tail=False, wig=0)
        ctext(d, s(275), s(580), "fóssil", s(44), SOFT)
        k = ease_back((u - 0.2) / 0.3)
        if k > 0:
            ctext(d, s(540), s(320), "=", s(110) * min(1, k), YELLOW)
            worm(d, 980, 300, 300 * min(1, k), 0.8, gt, ang=-0.4)
            ctext(d, s(820), s(580), "hoje", s(44), SOFT)
        k2 = ease_back((u - 0.45) / 0.3)
        if k2 > 0: pill(d, 540, 740, 720, 100, "540 MILHÕES DE ANOS", 54, k=k2)
        paste_crow(img, s(900), s(920) + bob, s(170), gt, angle=tilt * 0.5, flip=True)
    elif kind == "raro":
        starfield(d, gt, 14, 900, seed=7)
        n = int(22 * ease_out(min(1, max(0, (u - 0.05) / 0.6))))
        for i in range(n):
            cx = 150 + (i % 6) * 156; cy = 170 + (i // 6) * 150
            worm(d, cx + 40, cy, 90, 0.38, gt + i, ang=-0.2 + 0.4 * ((i % 2) - 0.5), spines=False, wig=0.4)
        k = ease_back((u - 0.55) / 0.3)
        if k > 0: pill(d, 540, 790, 300, 120, "22", 86, k=k)
        paste_crow(img, s(160), s(930) + bob, s(170), gt, angle=tilt * 0.5)
    elif kind == "tamanho":
        starfield(d, gt, 14, 900, seed=9)
        # régua
        d.rounded_rectangle((s(80), s(560), s(1000), s(640)), radius=s(12), fill=(250, 225, 140))
        for i in range(41):
            x = 100 + i * 22
            hh = 40 if i % 10 == 0 else (28 if i % 5 == 0 else 16)
            d.line([(s(x), s(560)), (s(x), s(560 + hh))], fill=DARKT, width=int(s(3)))
            if i % 10 == 0: ctext(d, s(x), s(605), str(i), s(26), DARKT)
        k = ease_out(min(1, max(0, (u - 0.05) / 0.45)))
        worm(d, 100 + 800 * k + 20, 460, 780 * k, 1.0, gt, ang=0.0, wig=0.5)
        ctext(d, s(800), s(330), "até 39 cm", s(50), YELLOW)
        # minúsculo + lupa
        k2 = ease_back((u - 0.4) / 0.3)
        if k2 > 0:
            d.ellipse((s(196), s(764), s(204), s(772)), fill=WORM)
            d.ellipse((s(120), s(690), s(280), s(850)), outline=WHITE, width=int(s(8)))
            d.line([(s(260), s(830)), (s(330), s(900))], fill=WHITE, width=int(s(14)))
            ctext(d, s(560), s(740), "0,2 mm", s(60), SKY_BLUE)
        paste_crow(img, s(920), s(880) + bob, s(170), gt, angle=tilt * 0.5, flip=True)
    elif kind == "cacador":
        seafloor(d, 470, gt)
        bx = 760 - 160 * ease_out(min(1, u / 1.0))
        bristle(d, bx, 440, gt)
        k = ease_out(min(1, max(0, (u - 0.2) / 0.4)))
        worm(d, 380 + 80 * k, 470 - 140 * k, 380, 0.95, gt, ang=-1.0)
        d.rectangle((s(0), s(470), s(1080), s(1060)), fill=MUD)
        d.ellipse((s(260), s(450), s(430), s(495)), fill=MUD_D)
        k2 = ease_back((u - 0.45) / 0.3)
        if k2 > 0: pill(d, 540, 700, 500, 100, "CAÇADOR!", 60, k=k2)
        paste_crow(img, s(900), s(890) + bob, s(170), gt, angle=tilt * 0.5, flip=True)
    elif kind == "coleta":
        # céu gelado e mar
        for i in range(8):
            c = lerp((90, 110, 170), (40, 70, 130), i / 7)
            d.rectangle((s(0), s(60 + i * 45), s(1080), s(105 + i * 45)), fill=(*c, 160))
        d.rectangle((s(0), s(420), s(1080), s(1000)), fill=(*SEA, 220))
        for i in range(12):
            x = i * 100 + (gt * 40) % 100 - 50
            d.arc((s(x), s(405), s(x + 100), s(435)), 180, 360, fill=(255, 255, 255, 90), width=int(s(4)))
        # barco
        by = 400 + 8 * math.sin(gt * 1.6)
        d.polygon([(s(200), s(by)), (s(660), s(by)), (s(600), s(by + 80)), (s(250), s(by + 80))], fill=BOAT)
        d.rectangle((s(320), s(by - 110), s(470), s(by)), fill=WHITE)
        d.rectangle((s(345), s(by - 85), s(445), s(by - 40)), fill=SKY_BLUE)
        d.line([(s(560), s(by)), (s(560), s(by - 170)), (s(700), s(by - 120))], fill=STEEL, width=int(s(8)))
        d.line([(s(700), s(by - 120)), (s(720), s(600))], fill=STEEL, width=int(s(4)))
        # rede com poucos vermes
        d.polygon([(s(670), s(600)), (s(780), s(600)), (s(740), s(720)), (s(700), s(720))], outline=WHITE, fill=(255, 255, 255, 40))
        for i in range(3):
            worm(d, 705 + i * 20, 640 + i * 22, 40, 0.25, gt + i, ang=0.3, spines=False, tail=False, wig=0.2)
        # neve
        for i in range(26):
            x = (i * 137) % 1060 + 10; y = (i * 89 + gt * 60) % 700 + 250
            d.ellipse((s(x - 5), s(y - 5), s(x + 5), s(y + 5)), fill=(255, 255, 255, 200))
        # relógio
        d.ellipse((s(820), s(250), s(960), s(390)), fill=WHITE)
        a = gt * 2
        d.line([(s(890), s(320)), (s(890 + 50 * math.cos(a)), s(320 + 50 * math.sin(a)))], fill=DARKT, width=int(s(8)))
        d.line([(s(890), s(320)), (s(890), s(275))], fill=DARKT, width=int(s(8)))
        ctext(d, s(890), s(400), "2 a 3 h", s(46), YELLOW)
        k = ease_back((u - 0.45) / 0.3)
        if k > 0: pill(d, 400, 830, 600, 100, "SÓ UM PUNHADO", 56, k=k)
        paste_crow(img, s(900), s(880) + bob, s(160), gt, angle=tilt * 0.5, flip=True)
    elif kind == "genoma":
        starfield(d, gt, 14, 900, seed=13)
        # cofre
        d.rounded_rectangle((s(60), s(150), s(420), s(510)), radius=s(30), fill=STEEL)
        d.rounded_rectangle((s(90), s(180), s(390), s(480)), radius=s(20), fill=(140, 150, 168))
        d.ellipse((s(170), s(260), s(310), s(400)), fill=(110, 120, 140), outline=WHITE, width=int(s(6)))
        for j in range(6):
            a = j / 6 * 2 * math.pi + gt
            d.line([(s(240), s(330)), (s(240 + 60 * math.cos(a)), s(330 + 60 * math.sin(a)))], fill=WHITE, width=int(s(5)))
        # dupla hélice dentro/ao lado
        for i in range(24):
            y = 170 + i * 15; a = i * 0.5 + gt * 2
            d.ellipse((s(475 + 40 * math.sin(a) - 9), s(y - 9), s(475 + 40 * math.sin(a) + 9), s(y + 9)), fill=PINK)
            d.ellipse((s(475 - 40 * math.sin(a) - 9), s(y - 9), s(475 - 40 * math.sin(a) + 9), s(y + 9)), fill=SKY_BLUE)
        # duas colunas de cromossomos ligados
        k = ease_out(min(1, max(0, (u - 0.15) / 0.5)))
        m = int(8 * k)
        for i in range(m):
            y = 160 + i * 48
            for x, c in ((640, YELLOW), (900, GREEN)):
                d.rounded_rectangle((s(x - 60), s(y), s(x + 60), s(y + 30)), radius=s(15), fill=c)
                d.ellipse((s(x - 10), s(y + 3), s(x + 10), s(y + 27)), fill=(*DARKT, 160))
            d.line([(s(700), s(y + 15)), (s(840), s(y + 15))], fill=WHITE, width=int(s(4)))
        ctext(d, s(640), s(560), "espécie 1", s(34), SOFT); ctext(d, s(900), s(560), "espécie 2", s(34), SOFT)
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0: pill(d, 560, 700, 640, 100, "8 CROMOSSOMOS", 56, k=k2)
        k3 = ease_back((u - 0.65) / 0.3)
        if k3 > 0: pill(d, 240, 590, 300, 80, "x2 cópia", 44, bg=SKY_BLUE, k=k3)
        paste_crow(img, s(900), s(900) + bob, s(170), gt, angle=tilt * 0.5, flip=True)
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
        sh = Image.new("RGB", (540 * 4, 540 * 0 + 960 * 2)); [sh.paste(im, ((k % 4) * 540, (k // 4) * 960)) for k, im in enumerate(ims)]
        sh.save("outc/sheet.jpg", quality=88)
    else:
        only = [int(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else range(len(SCENES))
        for i in only: C.render_scene(i, st[i])
