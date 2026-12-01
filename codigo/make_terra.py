"""Satélite Terra encerra a ciência (01/12/2026) — baseado em make_venus.py (mesmo corvo, fundo roxo, 6 fatos)."""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, sun, lerp

RED = (240, 80, 70); ORANGE = (255, 150, 60); BLUE = (60, 130, 230); DARKT = (40, 30, 70)
SEA = (50, 120, 220); LAND = (90, 190, 110); GOLD = (230, 190, 80); PANEL = (70, 100, 200)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="Satélite Terra se despede! 6 fatos sobre ele",
         body="A NASA encerra hoje a ciência dele, depois de quase 27 anos."),
    dict(kind="vida", dur=5.0, label="FATO 01 / 06", title="Feito pra 6 anos, durou 27",
         body="Lançado em dezembro de 1999, trabalhou mais de 4 vezes o previsto."),
    dict(kind="onibus", dur=5.0, label="FATO 02 / 06", title="Do tamanho de um ônibus",
         body="Quase 7 metros de comprimento e quase 5 toneladas."),
    dict(kind="nome", dur=5.0, label="FATO 03 / 06", title="Nome escolhido por estudantes",
         body="Veio de um concurso de redação. Terra é a palavra latina para o planeta."),
    dict(kind="orbita", dur=5.0, label="FATO 04 / 06", title="Uma volta a cada 100 minutos",
         body="A 700 km de altura. Fotografa o mundo todo a cada 1 ou 2 dias."),
    dict(kind="equador", dur=5.0, label="FATO 05 / 06", title="Sempre às 10h30 no Equador",
         body="Assim as fotos sempre têm a mesma luz do Sol."),
    dict(kind="dados", dur=5.0, label="FATO 06 / 06", title="Viu incêndios, vulcões e furacões",
         body="E todos os dados dele continuam de graça para qualquer pessoa."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual fato te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES

def s(v): return v * S2

def earth(d, cx, cy, r, gt, equator=False):
    d.ellipse((s(cx - r * 1.08), s(cy - r * 1.08), s(cx + r * 1.08), s(cy + r * 1.08)), fill=(120, 190, 255, 60))
    d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), fill=SEA)
    sh = (gt * 0.08) % 1
    for (ax, ay, aw, ah) in [(-0.5, -0.35, 0.45, 0.3), (0.1, -0.1, 0.35, 0.5), (-0.3, 0.35, 0.3, 0.25), (0.45, -0.5, 0.25, 0.18)]:
        x = cx + ((ax + sh * 2 + 1) % 2 - 1) * r
        if abs(x - cx) + aw * r * 0.5 < r * 0.95:
            d.ellipse((s(x - aw * r / 2), s(cy + ay * r - ah * r / 2), s(x + aw * r / 2), s(cy + ay * r + ah * r / 2)), fill=LAND)
    d.ellipse((s(cx - r * 0.6), s(cy - r * 0.8), s(cx - r * 0.1), s(cy - r * 0.5)), fill=(255, 255, 255, 50))
    if equator:
        d.line([(s(cx - r), s(cy)), (s(cx + r), s(cy))], fill=YELLOW, width=int(s(8)))

def satellite(d, cx, cy, k, ang=0):
    """corpo dourado + dois painéis solares"""
    ca, sa = math.cos(ang), math.sin(ang)
    def rot(pts): return [(s(cx + (x * ca - y * sa) * k), s(cy + (x * sa + y * ca) * k)) for x, y in pts]
    for side in (-1, 1):
        x0 = side * 60; x1 = side * 200
        d.polygon(rot([(x0, -30), (x1, -30), (x1, 30), (x0, 30)]), fill=PANEL)
        for g in range(1, 4):
            xg = x0 + (x1 - x0) * g / 4
            d.line(rot([(xg, -30), (xg, 30)]), fill=(150, 180, 255), width=int(s(3 * k + 1)))
        d.line(rot([(side * 45, 0), (x0, 0)]), fill=(200, 200, 210), width=int(s(6 * k + 1)))
    d.polygon(rot([(-45, -50), (45, -50), (45, 50), (-45, 50)]), fill=GOLD)
    d.polygon(rot([(-45, -50), (45, -50), (45, -30), (-45, -30)]), fill=(255, 220, 120))
    (ex, ey), er = rot([(0, 67)])[0], s(15 * k)
    d.ellipse((ex - er, ey - er, ex + er, ey + er), fill=(220, 220, 230))

def pill(d, cx, cy, w, h, text, size, bg=YELLOW, fg=DARKT, k=1.0):
    k = min(1, k)
    d.rounded_rectangle((s(cx - w / 2 * k), s(cy - h / 2 * k), s(cx + w / 2 * k), s(cy + h / 2 * k)), radius=s(h / 2 * k), fill=bg)
    if k > 0.6: ctext(d, s(cx), s(cy - size * 0.62 * k), text, s(size * k), fg)

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        earth(d, 740, 500, 200, gt)
        a = gt * 0.7
        d.ellipse((s(740 - 300), s(500 - 110), s(740 + 300), s(500 + 110)), outline=(255, 255, 255, 80), width=int(s(4)))
        satellite(d, 740 + 300 * math.cos(a), 500 + 110 * math.sin(a), 0.5, ang=0.2)
        paste_crow(img, s(300), s(640) + bob, s(560), gt, angle=tilt)
        for i, (sx, sy, r) in enumerate([(150, 140, 26), (980, 760, 18), (110, 420, 18), (520, 80, 16)]):
            kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
            star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))
    elif kind == "vida":
        # calendário
        d.rounded_rectangle((s(90), s(160), s(560), s(640)), radius=s(30), fill=(245, 240, 255))
        d.rounded_rectangle((s(90), s(160), s(560), s(280)), radius=s(30), fill=RED)
        d.rectangle((s(90), s(240), s(560), s(280)), fill=RED)
        ctext(d, s(325), s(180), "1999", s(70), WHITE)
        for r_ in range(3):
            for c_ in range(4):
                x, y = 140 + c_ * 105, 320 + r_ * 100
                d.rounded_rectangle((s(x), s(y), s(x + 80), s(y + 70)), radius=s(12), fill=(210, 200, 235))
        k1 = ease_back((u - 0.1) / 0.3); k2 = ease_back((u - 0.4) / 0.3)
        if k1 > 0:
            pill(d, 800, 230, 380, 120, "6 anos", 74, bg=(245, 240, 255), k=k1)
            if u > 0.35: d.line([(s(630), s(230)), (s(970), s(230))], fill=RED, width=int(s(14)))
        if k2 > 0: pill(d, 800, 420, 400, 140, "27 anos!", 86, k=k2)
        satellite(d, 820, 620, 0.6, ang=math.sin(gt) * 0.15)
        paste_crow(img, s(380), s(850) + bob, s(360), gt, angle=tilt * 0.5)
    elif kind == "onibus":
        # ônibus
        bx, by = 120, 640
        d.rounded_rectangle((s(bx), s(by), s(bx + 840), s(by + 220)), radius=s(40), fill=(250, 200, 60))
        for w_ in range(5):
            d.rounded_rectangle((s(bx + 40 + w_ * 150), s(by + 30), s(bx + 160 + w_ * 150), s(by + 110)), radius=s(14), fill=(140, 200, 240))
        for wx in (bx + 160, bx + 680):
            d.ellipse((s(wx - 55), s(by + 170), s(wx + 55), s(by + 280)), fill=(40, 40, 50))
            d.ellipse((s(wx - 22), s(by + 203), s(wx + 22), s(by + 247)), fill=(170, 170, 180))
        # satélite acima, mesmo comprimento
        fl = ease_out(min(1, u / 0.5))
        satellite(d, 540, 360 - 60 * (1 - fl) + math.sin(gt * 2) * 8, 1.0)
        d.line([(s(bx), s(by - 40)), (s(bx + 840), s(by - 40))], fill=WHITE, width=int(s(5)))
        for xx in (bx, bx + 840): d.line([(s(xx), s(by - 60)), (s(xx), s(by - 20))], fill=WHITE, width=int(s(5)))
        k1 = ease_back((u - 0.2) / 0.3); k2 = ease_back((u - 0.4) / 0.3)
        if k1 > 0: pill(d, 270, 130, 260, 110, "7 m", 74, k=k1)
        if k2 > 0: pill(d, 810, 130, 320, 110, "~5 t", 74, bg=(245, 240, 255), k=k2)
        paste_crow(img, s(880), s(1000) + bob, s(220), gt, angle=tilt * 0.5, flip=True)
    elif kind == "nome":
        # folha de redação
        d.rounded_rectangle((s(110), s(140), s(620), s(860)), radius=s(24), fill=(252, 250, 240))
        ctext(d, s(365), s(180), "REDAÇÃO", s(56), DARKT)
        n = int(9 * min(1, u / 0.7))
        for i in range(9):
            y = 300 + i * 60
            d.line([(s(160), s(y)), (s(570), s(y))], fill=(180, 200, 230), width=int(s(3)))
            if i < n:
                d.line([(s(170), s(y - 14)), (s(170 + (380 if i % 3 else 300)), s(y - 14))], fill=(60, 70, 120), width=int(s(7)))
        # lápis
        px, py = 170 + 380 * ((u * 3) % 1), 300 + 60 * min(8, n) - 14
        d.polygon([(s(px), s(py)), (s(px + 30), s(py - 60)), (s(px + 60), s(py - 45))], fill=ORANGE)
        d.polygon([(s(px), s(py)), (s(px + 12), s(py - 22)), (s(px + 24), s(py - 17))], fill=DARKT)
        k = ease_back((u - 0.3) / 0.3)
        if k > 0: pill(d, 830, 230, 360, 130, "TERRA", 84, k=k)
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0: pill(d, 830, 400, 360, 100, "= latim", 60, bg=(245, 240, 255), k=k2)
        earth(d, 830, 600, 100, gt)
        paste_crow(img, s(800), s(880) + bob, s(300), gt, angle=tilt * 0.5, flip=True)
    elif kind == "orbita":
        earth(d, 540, 620, 200, gt)
        d.ellipse((s(540 - 310), s(620 - 310), s(540 + 310), s(620 + 310)), outline=(255, 255, 255, 90), width=int(s(5)))
        a = -math.pi / 2 + gt * 1.3
        satellite(d, 540 + 310 * math.cos(a), 620 + 310 * math.sin(a), 0.4, ang=a + math.pi / 2)
        k1 = ease_back((u - 0.15) / 0.3); k2 = ease_back((u - 0.4) / 0.3)
        if k1 > 0: pill(d, 200, 230, 330, 110, "100 min", 70, k=k1)
        if k2 > 0: pill(d, 880, 230, 320, 110, "700 km", 70, bg=(245, 240, 255), k=k2)
        paste_crow(img, s(900), s(900) + bob, s(260), gt, angle=tilt * 0.5, flip=True)
    elif kind == "equador":
        sun(d, 140, 200, 70, gt)
        for i in range(3):
            p = (gt * 0.5 + i * 0.33) % 1
            d.line([(s(210), s(230 + i * 40)), (s(210 + 180 * p), s(280 + i * 40 + 120 * p))], fill=(255, 230, 120, 200), width=int(s(8)))
        earth(d, 470, 560, 260, gt, equator=True)
        ctext(d, s(470), s(840), "EQUADOR", s(48), YELLOW)
        # relógio 10:30
        cx, cy, r = 860, 330, 140
        k = ease_back(u / 0.35)
        if k > 0:
            rr = r * min(1, k)
            d.ellipse((s(cx - rr), s(cy - rr), s(cx + rr), s(cy + rr)), fill=(245, 240, 255), outline=DARKT, width=int(s(10)))
            for h_ in range(12):
                aa = h_ * math.pi / 6
                d.line([(s(cx + math.sin(aa) * rr * 0.8), s(cy - math.cos(aa) * rr * 0.8)), (s(cx + math.sin(aa) * rr * 0.92), s(cy - math.cos(aa) * rr * 0.92))], fill=DARKT, width=int(s(6)))
            ha = (10.5 / 12) * 2 * math.pi; ma = math.pi
            d.line([(s(cx), s(cy)), (s(cx + math.sin(ha) * rr * 0.5), s(cy - math.cos(ha) * rr * 0.5))], fill=DARKT, width=int(s(14)))
            d.line([(s(cx), s(cy)), (s(cx + math.sin(ma) * rr * 0.75), s(cy - math.cos(ma) * rr * 0.75))], fill=RED, width=int(s(9)))
            d.ellipse((s(cx - 12), s(cy - 12), s(cx + 12), s(cy + 12)), fill=DARKT)
        k2 = ease_back((u - 0.35) / 0.3)
        if k2 > 0: pill(d, 880, 560, 280, 110, "10h30", 72, k=k2)
        paste_crow(img, s(880), s(900) + bob, s(260), gt, angle=tilt * 0.5, flip=True)
    elif kind == "dados":
        earth(d, 540, 640, 300, gt)
        # fogo
        def fire(x, y, sc):
            fl = 1 + 0.12 * math.sin(gt * 9 + x)
            d.polygon([(s(x - 40 * sc), s(y)), (s(x), s(y - 110 * sc * fl)), (s(x + 40 * sc), s(y))], fill=(255, 120, 50))
            d.polygon([(s(x - 20 * sc), s(y)), (s(x), s(y - 60 * sc * fl)), (s(x + 20 * sc), s(y))], fill=(255, 220, 90))
        # vulcão
        def volcano(x, y):
            d.polygon([(s(x - 90), s(y)), (s(x - 25), s(y - 110)), (s(x + 25), s(y - 110)), (s(x + 90), s(y))], fill=(120, 80, 60))
            for i in range(4):
                p = (gt * 0.4 + i * 0.25) % 1
                rr = 20 + 40 * p
                d.ellipse((s(x - rr + 30 * p), s(y - 130 - 160 * p - rr), s(x + rr + 30 * p), s(y - 130 - 160 * p + rr)), fill=(110, 110, 120, int(200 * (1 - p))))
        # furacão
        def hurricane(x, y):
            for j in range(3):
                a0 = gt * 2 + j * 2.09
                pts = [(s(x + math.cos(a0 + t * 0.25) * (10 + t * 6)), s(y + math.sin(a0 + t * 0.25) * (10 + t * 6))) for t in range(14)]
                d.line(pts, fill=(245, 245, 255), width=int(s(12)))
        k1 = ease_back((u - 0.05) / 0.25); k2 = ease_back((u - 0.25) / 0.25); k3 = ease_back((u - 0.45) / 0.25)
        if k1 > 0: fire(360, 560, k1); fire(410, 580, k1 * 0.7)
        if k2 > 0: volcano(700, 720)
        if k3 > 0: hurricane(560, 420)
        k4 = ease_back((u - 0.6) / 0.3)
        if k4 > 0: pill(d, 540, 140, 400, 130, "GRÁTIS", 86, bg=(160, 225, 100), k=k4)
        satellite(d, 880, 300, 0.5, ang=-0.3)
        paste_crow(img, s(180), s(940) + bob, s(260), gt, angle=tilt * 0.5)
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
