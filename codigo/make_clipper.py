"""Europa Clipper passa pela Terra (03/12/2026) — baseado em make_terra.py (mesmo corvo, fundo roxo, 6 fatos)."""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
import make_terra as T
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext
from make_terra import earth, pill

RED = (240, 80, 70); ORANGE = (255, 150, 60); DARKT = (40, 30, 70)
GOLD = (230, 190, 80); PANEL = (70, 100, 200); ICE = (235, 240, 250); OCEAN = (40, 110, 210)
JUP = [(214, 170, 120), (180, 120, 80), (235, 210, 170), (200, 140, 95), (230, 195, 150)]

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="Sonda gigante passa pela Terra! 6 fatos",
         body="Nesta quinta (3/12), a Europa Clipper da NASA passa aqui rumo a Júpiter."),
    dict(kind="altura", dur=5.0, label="FATO 01 / 06", title="Vai passar a 3.200 km da Terra",
         body="Sobre a África: mais perto que muitos satélites, mais alto que a Estação Espacial."),
    dict(kind="estilingue", dur=5.0, label="FATO 02 / 06", title="Veio ganhar velocidade",
         body="A gravidade da Terra vira um estilingue. Já fez isso em Marte, em 2025."),
    dict(kind="tamanho", dur=5.0, label="FATO 03 / 06", title="A maior nave planetária da NASA",
         body="Com os painéis abertos passa de 30 m: quase uma quadra de basquete."),
    dict(kind="viagem", dur=5.0, label="FATO 04 / 06", title="Quase 3 bilhões de km de viagem",
         body="Ela só chega a Júpiter em abril de 2030."),
    dict(kind="oceano", dur=5.0, label="FATO 05 / 06", title="Um oceano escondido no gelo",
         body="A lua Europa pode ter mais que o dobro da água de todos os oceanos da Terra."),
    dict(kind="passagens", dur=5.0, label="FATO 06 / 06", title="49 passagens pela lua Europa",
         body="Na mais próxima, vai ficar a só 25 km da superfície."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual fato te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = T.SCENES = SCENES

def s(v): return v * S2

def probe(d, cx, cy, k, ang=0):
    """sonda: corpo alto + duas asas longas de painéis solares + antena parabólica"""
    ca, sa = math.cos(ang), math.sin(ang)
    def rot(pts): return [(s(cx + (x * ca - y * sa) * k), s(cy + (x * sa + y * ca) * k)) for x, y in pts]
    for side in (-1, 1):
        d.line(rot([(side * 40, 0), (side * 70, 0)]), fill=(200, 200, 210), width=max(1, int(s(8 * k))))
        for p in range(5):
            x0 = side * (70 + p * 60); x1 = side * (70 + p * 60 + 54)
            d.polygon(rot([(x0, -34), (x1, -34), (x1, 34), (x0, 34)]), fill=PANEL)
            d.line(rot([(x0, 0), (x1, 0)]), fill=(150, 180, 255), width=max(1, int(s(3 * k))))
    d.polygon(rot([(-40, -90), (40, -90), (40, 90), (-40, 90)]), fill=(225, 225, 235))
    d.polygon(rot([(-40, -10), (40, -10), (40, 60), (-40, 60)]), fill=GOLD)
    # antena parabólica no topo
    d.polygon(rot([(-70, -100), (70, -100), (40, -130), (-40, -130)]), fill=WHITE)
    d.line(rot([(0, -130), (0, -160)]), fill=(200, 200, 210), width=max(1, int(s(5 * k))))
    # bocal
    d.polygon(rot([(-18, 90), (18, 90), (28, 120), (-28, 120)]), fill=(120, 120, 140))

def jupiter(d, cx, cy, r):
    d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), fill=JUP[0])
    for i, yy in enumerate([-0.6, -0.3, 0.05, 0.35, 0.62]):
        h = r * 0.14; w = r * math.sqrt(max(0, 1 - yy * yy)) * 0.98
        d.ellipse((s(cx - w), s(cy + yy * r - h / 2), s(cx + w), s(cy + yy * r + h / 2)), fill=JUP[1 + i % 4])
    d.ellipse((s(cx + r * 0.2), s(cy + r * 0.25), s(cx + r * 0.5), s(cy + r * 0.42)), fill=(200, 100, 70))

def europa(d, cx, cy, r, gt):
    d.ellipse((s(cx - r * 1.06), s(cy - r * 1.06), s(cx + r * 1.06), s(cy + r * 1.06)), fill=(200, 220, 255, 50))
    d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), fill=(230, 220, 200))
    for (a, b, c_, e) in [(-0.8, -0.3, 0.7, 0.2), (-0.6, 0.4, 0.8, -0.2), (-0.2, -0.8, 0.3, 0.8), (0.1, -0.6, 0.6, 0.6)]:
        d.line([(s(cx + a * r), s(cy + b * r)), (s(cx + c_ * r * 0.9), s(cy + e * r * 0.9))], fill=(170, 110, 80), width=int(s(max(3, r * 0.03))))

def scale_bar(d, x, y, w, k):
    d.line([(s(x), s(y)), (s(x + w), s(y))], fill=WHITE, width=int(s(5)))
    for xx in (x, x + w): d.line([(s(xx), s(y - 20)), (s(xx), s(y + 20))], fill=WHITE, width=int(s(5)))

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        earth(d, 760, 560, 190, gt)
        # trajetória curva passando pela Terra
        pts = []
        for i in range(40):
            t = i / 39
            pts.append((60 + 1000 * t, 160 + 380 * (2 * t - 1) ** 2 * -1 + 380 + 0))
        d.line([(s(x), s(y)) for x, y in pts], fill=(255, 255, 255, 90), width=int(s(4)))
        p = (gt * 0.18) % 1
        px, py = 60 + 1000 * p, 540 - 380 * (2 * p - 1) ** 2
        probe(d, px, py, 0.35, ang=0.25 * (2 * p - 1))
        paste_crow(img, s(280), s(700) + bob, s(500), gt, angle=tilt)
        for i, (sx, sy, r) in enumerate([(150, 140, 26), (980, 860, 18), (110, 420, 18), (540, 80, 16)]):
            kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
            star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))
    elif kind == "altura":
        # Terra embaixo (arco), níveis de altura
        R = 1400
        d.ellipse((s(540 - R), s(900), s(540 + R), s(900 + 2 * R)), fill=(50, 120, 220))
        d.ellipse((s(540 - R * 0.3), s(900 + 30), s(540 + R * 0.05), s(900 + 300)), fill=(90, 190, 110))
        ctext(d, s(400), s(960), "ÁFRICA", s(44), WHITE)
        # estação espacial (baixa)
        k1 = ease_back((u - 0.05) / 0.3)
        if k1 > 0:
            y1 = 800
            d.line([(s(100), s(y1)), (s(980), s(y1))], fill=(255, 255, 255, 70), width=int(s(3)))
            T.satellite(d, 820, y1, 0.3 * min(1, k1))
            pill(d, 260, y1 - 60, 400, 80, "Estação: 400 km", 40, bg=(245, 240, 255), k=k1)
        k2 = ease_back((u - 0.3) / 0.3)
        if k2 > 0:
            y2 = 360
            d.line([(s(100), s(y2)), (s(980), s(y2))], fill=(255, 214, 102, 150), width=int(s(4)))
            probe(d, 780 - 60 * (1 - min(1, k2)), y2, 0.45 * min(1, k2))
            pill(d, 300, y2 - 90, 380, 110, "3.200 km", 70, k=k2)
            d.line([(s(560), s(y2 + 30)), (s(560), s(780))], fill=YELLOW, width=int(s(6)))
            d.polygon([(s(540), s(770)), (s(580), s(770)), (s(560), s(800))], fill=YELLOW)
        paste_crow(img, s(170), s(580) + bob, s(200), gt, angle=tilt * 0.5)
    elif kind == "estilingue":
        # estilingue (Y) à esquerda
        d.line([(s(230), s(900)), (s(230), s(700))], fill=(150, 98, 60), width=int(s(34)))
        d.line([(s(230), s(710)), (s(140), s(540))], fill=(150, 98, 60), width=int(s(30)))
        d.line([(s(230), s(710)), (s(320), s(540))], fill=(150, 98, 60), width=int(s(30)))
        pull = 0.5 + 0.5 * math.sin(gt * 3)
        bx, by = 230, 620 + 60 * pull
        d.line([(s(140), s(545)), (s(bx), s(by))], fill=(220, 90, 70), width=int(s(8)))
        d.line([(s(320), s(545)), (s(bx), s(by))], fill=(220, 90, 70), width=int(s(8)))
        # Terra com trajetória curvando
        earth(d, 720, 560, 150, gt)
        pts = [(720 + 260 * math.cos(a), 560 + 260 * math.sin(a)) for a in [math.pi * (0.6 + 0.9 * i / 30) for i in range(31)]]
        d.line([(s(x), s(y)) for x, y in pts], fill=(255, 255, 255, 120), width=int(s(5)))
        # seta de saída
        ex, ey = pts[-1]
        d.line([(s(ex), s(ey)), (s(ex + 90), s(ey - 110))], fill=YELLOW, width=int(s(10)))
        d.polygon([(s(ex + 110), s(ey - 140)), (s(ex + 60), s(ey - 105)), (s(ex + 105), s(ey - 80))], fill=YELLOW)
        p = (u * 1.2) % 1
        a = math.pi * (0.6 + 0.9 * p)
        probe(d, 720 + 260 * math.cos(a), 560 + 260 * math.sin(a), 0.22, ang=a + math.pi / 2)
        k1 = ease_back((u - 0.15) / 0.3); k2 = ease_back((u - 0.45) / 0.3)
        if k1 > 0: pill(d, 760, 250, 420, 110, "+ velocidade", 62, k=k1)
        if k2 > 0:
            pill(d, 300, 250, 360, 100, "Marte: 2025", 54, bg=(245, 240, 255), k=k2)
            d.ellipse((s(300 - 40), s(370 - 40), s(300 + 40), s(370 + 40)), fill=(210, 100, 60))
        paste_crow(img, s(860), s(950) + bob, s(220), gt, angle=tilt * 0.5, flip=True)
    elif kind == "tamanho":
        # quadra de basquete
        cx0, cy0, cw, ch = 540, 800, 900, 230
        d.rounded_rectangle((s(cx0 - cw / 2), s(cy0 - ch / 2), s(cx0 + cw / 2), s(cy0 + ch / 2)), radius=s(10), fill=(220, 140, 70))
        d.rectangle((s(cx0 - cw / 2 + 10), s(cy0 - ch / 2 + 10), s(cx0 + cw / 2 - 10), s(cy0 + ch / 2 - 10)), outline=WHITE, width=int(s(5)))
        d.line([(s(cx0), s(cy0 - ch / 2 + 10)), (s(cx0), s(cy0 + ch / 2 - 10))], fill=WHITE, width=int(s(5)))
        d.ellipse((s(cx0 - 50), s(cy0 - 50), s(cx0 + 50), s(cy0 + 50)), outline=WHITE, width=int(s(5)))
        for side in (-1, 1):
            xx = cx0 + side * (cw / 2 - 10)
            d.arc((s(xx - 110), s(cy0 - 90), s(xx + 110), s(cy0 + 90)), 90 if side > 0 else -90, 270 if side > 0 else 90, fill=WHITE, width=int(s(5)))
        # sonda grande acima
        fl = ease_out(min(1, u / 0.5))
        probe(d, 540, 420 - 80 * (1 - fl) + math.sin(gt * 2) * 8, 1.38)
        scale_bar(d, 540 - 400, 620, 800, 1)
        k1 = ease_back((u - 0.3) / 0.3)
        if k1 > 0: pill(d, 540, 150, 380, 120, "+ de 30 m", 76, k=k1)
        paste_crow(img, s(900), s(960) + bob, s(240), gt, angle=tilt * 0.5, flip=True)
    elif kind == "viagem":
        earth(d, 160, 700, 90, gt)
        jupiter(d, 860, 420, 170)
        pts = []
        for i in range(60):
            t = i / 59
            pts.append((160 + (860 - 160) * t, 700 - (700 - 420) * t - 260 * math.sin(math.pi * t)))
        for i in range(0, 59, 2):
            d.line([(s(pts[i][0]), s(pts[i][1])), (s(pts[i + 1][0]), s(pts[i + 1][1]))], fill=(255, 255, 255, 140), width=int(s(5)))
        p = min(1, u * 1.1)
        idx = int(p * 58)
        probe(d, pts[idx][0], pts[idx][1], 0.18, ang=-0.4)
        k1 = ease_back((u - 0.15) / 0.3); k2 = ease_back((u - 0.45) / 0.3)
        if k1 > 0: pill(d, 330, 200, 460, 120, "2,9 bi km", 76, k=k1)
        if k2 > 0: pill(d, 860, 700, 360, 110, "abril 2030", 58, bg=(245, 240, 255), k=k2)
        paste_crow(img, s(500), s(950) + bob, s(240), gt, angle=tilt * 0.5)
    elif kind == "oceano":
        # corte da lua: crosta de gelo, oceano, núcleo
        cx, cy, R = 430, 600, 340
        d.pieslice((s(cx - R), s(cy - R), s(cx + R), s(cy + R)), 180, 360, fill=ICE)
        d.pieslice((s(cx - R * 0.88), s(cy - R * 0.88), s(cx + R * 0.88), s(cy + R * 0.88)), 180, 360, fill=OCEAN)
        d.pieslice((s(cx - R * 0.55), s(cy - R * 0.55), s(cx + R * 0.55), s(cy + R * 0.55)), 180, 360, fill=(150, 110, 90))
        d.rectangle((s(cx - R - 10), s(cy), s(cx + R + 10), s(cy + 12)), fill=(80, 60, 120))
        for i in range(6):
            a = math.pi * (1.1 + 0.8 * i / 5)
            r1 = R * 0.72 + 12 * math.sin(gt * 3 + i)
            d.ellipse((s(cx + r1 * math.cos(a) - 8), s(cy + r1 * math.sin(a) - 8), s(cx + r1 * math.cos(a) + 8), s(cy + r1 * math.sin(a) + 8)), fill=(160, 210, 255))
        ctext(d, s(cx), s(cy + 30), "GELO  •  OCEANO", s(40), WHITE)
        k1 = ease_back((u - 0.25) / 0.3)
        if k1 > 0:
            earth(d, 890, 300, 70 * min(1, k1), gt)
            pill(d, 860, 500, 340, 120, "2x água", 70, k=k1)
            ctext(d, s(880), s(400), "oceanos da Terra", s(32), WHITE)
        paste_crow(img, s(860), s(870) + bob, s(240), gt, angle=tilt * 0.5, flip=True)
    elif kind == "passagens":
        europa(d, 540, 600, 250, gt)
        d.ellipse((s(540 - 330), s(600 - 330), s(540 + 330), s(600 + 330)), outline=(255, 255, 255, 80), width=int(s(4)))
        a = -math.pi / 2 + gt * 1.4
        probe(d, 540 + 330 * math.cos(a), 600 + 330 * math.sin(a), 0.2, ang=a + math.pi / 2)
        n = int(1 + 48 * min(1, u / 0.6))
        k1 = ease_back((u - 0.05) / 0.25)
        if k1 > 0: pill(d, 220, 170, 300, 130, str(n), 96, k=k1)
        k2 = ease_back((u - 0.55) / 0.3)
        if k2 > 0: pill(d, 860, 170, 340, 110, "25 km", 72, bg=(245, 240, 255), k=k2)
        paste_crow(img, s(900), s(960) + bob, s(230), gt, angle=tilt * 0.5, flip=True)
    return img.resize((W, LH), Image.LANCZOS)
L.illustration = C.illustration = E.illustration = T.illustration = illustration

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
