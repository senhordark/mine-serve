"""Arara virou mascote da Copa Feminina (07/12/2026) — baseado em make_venus.py (mesmo corvo, fundo roxo, 6 fatos)."""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, sun, lerp

RED = (240, 80, 70); GREEN = (70, 170, 90); DGREEN = (40, 120, 70); BROWN = (150, 98, 60)
CLAY = (196, 120, 70); DARKT = (40, 30, 70)
HYA = (40, 70, 200); HYA2 = (25, 45, 150)        # arara-azul-grande
SPIX = (90, 150, 230); SPIX2 = (60, 110, 190)    # ararinha-azul (mais clara)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="A arara virou mascote da Copa! 6 fatos",
         body="Copa do Mundo Feminina de 2027, aqui no Brasil."),
    dict(kind="maior", dur=5.0, label="FATO 01 / 06", title="O maior papagaio do mundo",
         body="A arara-azul-grande chega a 1 metro, do bico à ponta da cauda."),
    dict(kind="castanha", dur=5.0, label="FATO 02 / 06", title="Comedora de castanhas",
         body="No Pantanal: acuri e bocaiúva. Até sementes que o gado deixou no chão!"),
    dict(kind="barro", dur=5.0, label="FATO 03 / 06", title="Elas comem barro!",
         body="No Peru, centenas se juntam nos barrancos. Provável motivo: o sal."),
    dict(kind="pes", dur=5.0, label="FATO 04 / 06", title="2 dedos pra frente, 2 pra trás",
         body="Agarram galhos com força e seguram a comida com o pé."),
    dict(kind="casal", dur=5.0, label="FATO 05 / 06", title="Casal pra vida toda",
         body="Muitas araras ficam juntas a vida inteira e podem viver até 80 anos."),
    dict(kind="spix", dur=5.0, label="FATO 06 / 06", title="A ararinha-azul voltou!",
         body="Sumiu da natureza em 2000. Em 2022, 8 foram soltas na Bahia."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual fato te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES

def s(v): return v * S2

def P(cx, cy, sc, fl, x, y):
    return (s(cx + (-x if fl else x) * sc), s(cy + y * sc))

def macaw(d, cx, cy, sc, gt, col=HYA, col2=HYA2, flip=False, wing=0.0, ring=YELLOW):
    """Arara genérica de perfil. (0,0) = centro do corpo; olhando para a direita (flip = esquerda)."""
    p = lambda x, y: P(cx, cy, sc, flip, x, y)
    sw = math.sin(gt * 2.0) * 6
    # cauda longa
    d.polygon([p(-40, 40), p(-20, 70), p(-110 + sw, 300), p(-140 + sw, 290)], fill=col2)
    d.polygon([p(-30, 50), p(-80 + sw, 280), p(-100 + sw, 285)], fill=col)
    # corpo
    x0, y0 = p(-70, -90); x1, y1 = p(70, 90)
    d.ellipse((min(x0, x1), y0, max(x0, x1), y1), fill=col)
    # asa
    wl = -wing * 120
    d.polygon([p(-10, -50), p(55, -20), p(10, 80 + wl * 0.2), p(-60, 60 + wl)], fill=col2)
    if wing > 0.1:
        d.polygon([p(-10, -50), p(-40, -170 * wing), p(-110, -120 * wing), p(-50, 20)], fill=col2)
    # cabeça
    hx0, hy0 = p(-15, -175); hx1, hy1 = p(85, -75)
    d.ellipse((min(hx0, hx1), hy0, max(hx0, hx1), hy1), fill=col)
    # pele amarela na base do bico + anel do olho
    bx0, by0 = p(62, -130); bx1, by1 = p(92, -100)
    d.ellipse((min(bx0, bx1), by0, max(bx0, bx1), by1), fill=ring)
    ex0, ey0 = p(28, -148); ex1, ey1 = p(56, -120)
    d.ellipse((min(ex0, ex1), ey0, max(ex0, ex1), ey1), fill=ring)
    ex0, ey0 = p(35, -141); ex1, ey1 = p(49, -127)
    d.ellipse((min(ex0, ex1), ey0, max(ex0, ex1), ey1), fill=(20, 20, 30))
    # bico curvo
    d.polygon([p(78, -140), p(120, -135), p(135, -105), p(118, -78), p(110, -98), p(82, -100)], fill=(35, 35, 45))
    d.polygon([p(82, -100), p(108, -96), p(100, -82), p(84, -86)], fill=(60, 60, 70))
    # pés (dois pra frente, dois pra trás)
    for dx in (-15, 20):
        d.line([p(dx, 85), p(dx + 22, 100)], fill=(60, 60, 70), width=int(s(7 * sc)))
        d.line([p(dx, 85), p(dx - 20, 100)], fill=(60, 60, 70), width=int(s(7 * sc)))

def pill(d, cx, cy, w, h, text, size, bg=YELLOW, fg=DARKT, k=1.0):
    k = min(1, k)
    d.rounded_rectangle((s(cx - w / 2 * k), s(cy - h / 2 * k), s(cx + w / 2 * k), s(cy + h / 2 * k)), radius=s(h / 2 * k), fill=bg)
    if k > 0.6: ctext(d, s(cx), s(cy - size * 0.62 * k), text, s(size * k), fg)

def branch(d, x0, y0, x1, y1, w=26):
    d.line([(s(x0), s(y0)), (s(x1), s(y1))], fill=BROWN, width=int(s(w)))

def ball(d, cx, cy, r, gt):
    d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), fill=WHITE)
    a0 = gt * 1.5
    pts = [(s(cx + 0.38 * r * math.cos(a0 + k * 2 * math.pi / 5)), s(cy + 0.38 * r * math.sin(a0 + k * 2 * math.pi / 5))) for k in range(5)]
    d.polygon(pts, fill=(30, 30, 40))
    for k in range(5):
        a = a0 + k * 2 * math.pi / 5 + math.pi / 5
        px, py = cx + 0.85 * r * math.cos(a), cy + 0.85 * r * math.sin(a)
        d.ellipse((s(px - r * 0.17), s(py - r * 0.17), s(px + r * 0.17), s(py + r * 0.17)), fill=(30, 30, 40))

def palm(d, x, base, top, gt):
    d.line([(s(x), s(base)), (s(x + 20), s(top))], fill=(140, 100, 60), width=int(s(34)))
    for i in range(7):
        a = math.radians(-180 + i * 30) + math.sin(gt * 1.3 + i) * 0.05
        ex, ey = x + 20 + math.cos(a) * 230, top + math.sin(a) * 120 + 70
        d.line([(s(x + 20), s(top)), (s((x + 20 + ex) / 2), s(top - 50 + (ey - top) * 0.2)), (s(ex), s(ey))], fill=DGREEN, width=int(s(26)), joint="curve")

def heart(d, cx, cy, r, col=RED):
    d.ellipse((s(cx - r), s(cy - r * 0.8), s(cx), s(cy + r * 0.2)), fill=col)
    d.ellipse((s(cx), s(cy - r * 0.8), s(cx + r), s(cy + r * 0.2)), fill=col)
    d.polygon([(s(cx - r * 0.97), s(cy - r * 0.15)), (s(cx + r * 0.97), s(cy - r * 0.15)), (s(cx), s(cy + r * 1.05))], fill=col)

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        # gramado + bola + arara
        d.rounded_rectangle((s(40), s(700), s(1040), s(1000)), radius=s(40), fill=(50, 140, 80, 200))
        for i in range(5):
            d.rectangle((s(40 + i * 200), s(700), s(140 + i * 200), s(1000)), fill=(70, 165, 95, 120))
        d.ellipse((s(440), s(760), s(640), s(860)), outline=(255, 255, 255, 170), width=int(s(6)))
        jump = abs(math.sin(gt * 2.2)) * 120
        ball(d, 540, 740 - jump, 70, gt)
        macaw(d, 790, 450 + math.sin(gt * 2) * 12, 1.3, gt, flip=True, wing=0.5 + 0.5 * math.sin(gt * 5))
        paste_crow(img, s(300), s(560) + bob, s(520), gt, angle=tilt)
        for i, (sx, sy, r) in enumerate([(150, 140, 26), (980, 120, 18), (110, 420, 18), (560, 80, 16)]):
            kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
            star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))
    elif kind == "maior":
        branch(d, 120, 760, 760, 730)
        macaw(d, 420, 520, 1.55, gt)
        # régua de 1 metro (do bico à cauda)
        grow = ease_out(min(1, u / 0.6))
        top, bot = 290, 290 + 680 * grow
        d.rounded_rectangle((s(780), s(top), s(850), s(bot)), radius=s(10), fill=(255, 230, 140))
        for k in range(11):
            yy = 290 + k * 68
            if yy <= bot: d.line([(s(780), s(yy)), (s(810 if k % 5 else 830), s(yy))], fill=DARKT, width=int(s(5)))
        k = ease_back((u - 0.45) / 0.3)
        if k > 0: pill(d, 820, 190, 380, 110, "1 METRO", 68, k=k)
        paste_crow(img, s(930), s(880) + bob, s(260), gt, angle=tilt * 0.5, flip=True)
    elif kind == "castanha":
        d.rectangle((s(40), s(880), s(1040), s(1000)), fill=(120, 150, 70, 200))
        palm(d, 240, 900, 230, gt)
        for i in range(6):
            nx, ny = 230 + (i % 3) * 30, 320 + (i // 3) * 30
            d.ellipse((s(nx - 18), s(ny - 18), s(nx + 18), s(ny + 18)), fill=(200, 140, 60))
        # castanha caindo
        for i in range(3):
            p_ = (gt * 0.5 + i * 0.33) % 1
            nx, ny = 300 + i * 60, 360 + 520 * p_
            d.ellipse((s(nx - 18), s(ny - 18), s(nx + 18), s(ny + 18)), fill=(170, 110, 50))
        macaw(d, 680, 600, 1.2, gt, flip=False)
        # castanha no bico/pé
        d.ellipse((s(680 + 115), s(600 - 100), s(680 + 155), s(600 - 60)), fill=(170, 110, 50))
        k = ease_back((u - 0.25) / 0.3)
        if k > 0: pill(d, 700, 220, 600, 110, "ACURI + BOCAIÚVA", 54, k=k)
        paste_crow(img, s(930), s(880) + bob, s(260), gt, angle=tilt * 0.5, flip=True)
    elif kind == "barro":
        # rio + barranco de argila
        d.rectangle((s(40), s(130), s(1040), s(760)), fill=CLAY + (230,))
        for k2 in range(5):
            yy = 200 + k2 * 120
            d.line([(s(40), s(yy)), (s(1040), s(yy + 20 * math.sin(k2)))], fill=(170, 95, 55), width=int(s(10)))
        E.sea(d, 800, gt, col=(80, 120, 170), x0=40, x1=1040, y1=1000)
        spots = [(230, 300, HYA, HYA2), (470, 420, (220, 60, 60), (170, 40, 40)), (720, 280, GREEN, DGREEN),
                 (360, 600, (220, 60, 60), (170, 40, 40)), (620, 560, HYA, HYA2), (880, 480, (230, 180, 40), (40, 110, 200))]
        for i, (mx, my, c1, c2) in enumerate(spots):
            if u > 0.08 * i:
                macaw(d, mx, my + math.sin(gt * 3 + i) * 5, 0.55, gt + i, col=c1, col2=c2, flip=(i % 2 == 1))
        k = ease_back((u - 0.4) / 0.3)
        if k > 0: pill(d, 540, 900, 300, 110, "SAL!", 76, k=k)
        paste_crow(img, s(940), s(890) + bob, s(230), gt, angle=tilt * 0.5, flip=True)
    elif kind == "pes":
        branch(d, 60, 640, 1020, 600, w=60)
        # pé grande: dois dedos à frente, dois atrás, abraçando o galho
        cx, cy = 520, 560
        d.rounded_rectangle((s(cx - 50), s(cy - 260), s(cx + 50), s(cy - 40)), radius=s(40), fill=(110, 110, 125))
        g = ease_out(min(1, u / 0.5))
        for k2, dx in enumerate((70, 110)):
            d.line([(s(cx), s(cy - 50)), (s(cx + dx + 60 * g), s(cy + 20)), (s(cx + dx + 40 * g), s(cy + 90))], fill=(110, 110, 125), width=int(s(34)), joint="curve")
        for k2, dx in enumerate((-70, -110)):
            d.line([(s(cx), s(cy - 50)), (s(cx + dx - 60 * g), s(cy + 20)), (s(cx + dx - 40 * g), s(cy + 90))], fill=(110, 110, 125), width=int(s(34)), joint="curve")
        k1 = ease_back((u - 0.2) / 0.3); k2_ = ease_back((u - 0.35) / 0.3)
        if k1 > 0: pill(d, 800, 830, 330, 100, "2 À FRENTE", 52, k=k1)
        if k2_ > 0: pill(d, 260, 830, 330, 100, "2 ATRÁS", 52, bg=(245, 240, 255), k=k2_)
        ctext(d, s(800), s(720), "→", s(70), YELLOW); ctext(d, s(260), s(720), "←", s(70), WHITE)
        paste_crow(img, s(920), s(270) + bob, s(260), gt, angle=tilt * 0.5, flip=True)
    elif kind == "casal":
        branch(d, 80, 720, 1000, 700)
        macaw(d, 380, 470, 1.15, gt, col=(220, 50, 50), col2=(40, 100, 200))
        macaw(d, 700, 470, 1.15, gt + 1, col=(220, 50, 50), col2=(40, 100, 200), flip=True)
        hb = 1 + 0.12 * math.sin(gt * 6)
        heart(d, 540, 210, 70 * hb)
        k = ease_back((u - 0.35) / 0.3)
        if k > 0: pill(d, 540, 870, 560, 120, "ATÉ 80 ANOS", 70, k=k)
        paste_crow(img, s(940), s(890) + bob, s(220), gt, angle=tilt * 0.5, flip=True)
    elif kind == "spix":
        # caatinga: chão seco + cacto + gaiola aberta, ararinhas saindo voando
        d.rectangle((s(40), s(840), s(1040), s(1000)), fill=(200, 160, 100, 220))
        d.rounded_rectangle((s(880), s(560), s(930), s(860)), radius=s(25), fill=GREEN)
        d.rounded_rectangle((s(830), s(640), s(870), s(760)), radius=s(20), fill=GREEN)
        d.rectangle((s(830), s(730), s(890), s(760)), fill=GREEN)
        cx0, cy0 = 230, 620
        d.rectangle((s(cx0 - 150), s(cy0 - 200), s(cx0 + 150), s(cy0 + 200)), outline=(230, 230, 240), width=int(s(10)))
        for k2 in range(1, 6):
            xx = cx0 - 150 + k2 * 50
            d.line([(s(xx), s(cy0 - 200)), (s(xx), s(cy0 + 200))], fill=(230, 230, 240, 200), width=int(s(6)))
        # porta aberta
        d.polygon([(s(cx0 + 150), s(cy0 - 80)), (s(cx0 + 260), s(cy0 - 130)), (s(cx0 + 260), s(cy0 + 70)), (s(cx0 + 150), s(cy0 + 100))],
                  outline=(230, 230, 240), width=int(s(8)))
        for i in range(3):
            p_ = min(1, max(0, (u - 0.1 - i * 0.18) / 0.5))
            if p_ <= 0: continue
            mx = cx0 + 40 + 560 * ease_out(p_) - i * 30
            my = cy0 - 380 * ease_out(p_) + i * 90
            macaw(d, mx, my, 0.6, gt + i, col=SPIX, col2=SPIX2, ring=(200, 200, 210), wing=0.5 + 0.5 * math.sin(gt * 8 + i))
        k = ease_back((u - 0.45) / 0.3)
        if k > 0: pill(d, 640, 920, 380, 110, "8 SOLTAS", 72, k=k)
        paste_crow(img, s(980), s(760) + bob, s(200), gt, angle=tilt * 0.5, flip=True)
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
