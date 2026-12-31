"""Réveillon: a ciência das bolhas do espumante (31/12/2026) — baseado em make_fogos.py (mesmo corvo, fundo roxo).
Fontes: Physics World (Liger-Belair, 2015), Smithsonian/Knowable (2021), Cosmos, Science News (2019, Science Advances),
Brown University (2023, Physical Review Fluids). Voz reserva Piper Jeff."""
import math, sys, os, random
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
import make_luzes as Z
import make_fogos as F
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp
from make_luzes import pill, box, DARKT, NIGHT, NIGHT2
from make_fogos import show, RED, GOLD, BLUE

GLASSC = (220, 235, 255, 70); GLASSE = (235, 245, 255, 230); WINE = (250, 215, 110, 210); WINE2 = (235, 185, 70, 230)
BOTTLE = (40, 110, 70); BOTTLE2 = (25, 75, 50); FOIL = (230, 190, 80); CORK = (205, 160, 100); CORK2 = (160, 115, 65)

SCENES = [
    dict(kind="hook", dur=4.0, label="HOJE É RÉVEILLON", title="6 curiosidades sobre as bolhas do espumante",
         body="A ciência escondida no brinde da meia-noite."),
    dict(kind="milhao", dur=5.0, label="FATO 01 / 06", title="Quase 1 milhão de bolhas",
         body="Numa taça com 100 ml servidos bem no meio, segundo o físico Gérard Liger-Belair."),
    dict(kind="pressao", dur=5.0, label="FATO 02 / 06", title="3x a pressão de um pneu",
         body="Cerca de 5 bar dentro da garrafa gelada: o gás fica preso no líquido."),
    dict(kind="rolha", dur=5.0, label="FATO 03 / 06", title="Rolha a mais de 50 km/h",
         body="Gelada, sai a uns 40 km/h; mais quente, passa de 50. Nunca aponte pra ninguém!"),
    dict(kind="som", dur=5.0, label="FATO 04 / 06", title="Mais rápido que o som",
         body="O gás sai a mais de 2x a velocidade do som e forma ondas de choque (Science Advances, 2019)."),
    dict(kind="fibras", dur=5.0, label="FATO 05 / 06", title="Nascem em fiapos",
         body="Fibras de celulose do pano e da poeira grudam na taça, prendem gás e viram fábricas de bolhas."),
    dict(kind="fila", dur=5.0, label="FATO 06 / 06", title="Fila reta e cheirinho",
         body="Compostos tipo sabão (surfactantes) alinham as bolhas (Brown, 2023). Ao estourar, soltam o aroma."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual curiosidade te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = Z.SCENES = F.SCENES = SCENES

def s(v): return v * S2

def bg(d):
    box(d, 40, 160, 1040, 1000, NIGHT, NIGHT2)

def bubble(d, x, y, r, a=200):
    d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), outline=(255, 255, 255, a), width=max(1, int(s(max(2, r * 0.25)))))
    d.ellipse((s(x - r * 0.45), s(y - r * 0.55), s(x - r * 0.05), s(y - r * 0.15)), fill=(255, 255, 255, a))

def flute(d, cx, top, bot, w, gt, chains=4, fill=0.8, straight=True, dens=10):
    """taça flûte: bojo de top até bot, haste e pé."""
    hw = w / 2
    d.polygon([(s(cx - hw), s(top)), (s(cx + hw), s(top)), (s(cx + hw * 0.62), s(bot)), (s(cx), s(bot + 24)), (s(cx - hw * 0.62), s(bot))], fill=GLASSC)
    # líquido
    ly = top + (bot - top) * (1 - fill)
    pts_l = [(s(cx - hw + 4), s(ly)), (s(cx + hw - 4), s(ly)), (s(cx + hw * 0.55), s(bot - 8)), (s(cx), s(bot + 14)), (s(cx - hw * 0.55), s(bot - 8))]
    d.polygon(pts_l, fill=WINE)
    d.rectangle((s(cx - hw + 4), s(ly - 6), s(cx + hw - 4), s(ly + 6)), fill=(255, 250, 230, 230))
    # bolhas em cadeia
    for c in range(chains):
        bx = cx - hw * 0.5 + (hw * 1.0) * (c + 0.5) / chains
        for k in range(dens):
            p = ((gt * 0.55 + k / dens + c * 0.17) % 1)
            y = (bot - 10) - p * (bot - 10 - ly)
            x = bx + (0 if straight else 14 * math.sin(gt * 3 + k * 1.7 + c))
            bubble(d, x, y, 4 + 7 * p, a=220)
    # vidro
    d.polygon([(s(cx - hw), s(top)), (s(cx + hw), s(top)), (s(cx + hw * 0.62), s(bot)), (s(cx), s(bot + 24)), (s(cx - hw * 0.62), s(bot))],
              outline=GLASSE, width=int(s(6)))
    d.rectangle((s(cx - 7), s(bot + 20), s(cx + 7), s(bot + 190)), fill=GLASSE)
    d.ellipse((s(cx - hw * 0.8), s(bot + 175), s(cx + hw * 0.8), s(bot + 215)), fill=GLASSE)
    d.line([(s(cx - hw + 22), s(top + 20)), (s(cx - hw * 0.62 + 18), s(bot - 30))], fill=(255, 255, 255, 120), width=int(s(8)))

def bottle(d, cx, cy, sc=1.0, ang=0.0, cork=True):
    """garrafa desenhada numa camada própria e rotacionada (ang em graus)."""
    lw = int(s(260 * sc)); lh = int(s(700 * sc))
    lay = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); g = ImageDraw.Draw(lay, "RGBA")
    def q(v): return v * S2 * sc
    g.rounded_rectangle((q(20), q(300), q(240), q(690)), radius=q(60), fill=BOTTLE)
    g.polygon([(q(30), q(330)), (q(230), q(330)), (q(160), q(170)), (q(100), q(170))], fill=BOTTLE)
    g.rectangle((q(100), q(80), q(160), q(200)), fill=BOTTLE)
    g.rectangle((q(95), q(80), q(165), q(200)), fill=FOIL)
    g.rounded_rectangle((q(40), q(420), q(220), q(560)), radius=q(14), fill=(245, 235, 210))
    g.rectangle((q(60), q(470), q(200), q(486)), fill=(200, 160, 80))
    g.rectangle((q(48), q(330), q(78), q(660)), fill=(255, 255, 255, 50))
    if cork:
        g.rounded_rectangle((q(98), q(20), q(162), q(95)), radius=q(16), fill=CORK)
    lay = lay.rotate(ang, resample=Image.BICUBIC, expand=True)
    return lay

def paste_center(img, lay, cx, cy):
    img.alpha_composite(lay, (int(s(cx) - lay.width / 2), int(s(cy) - lay.height / 2)))

def corkdraw(d, x, y, r=34, rot=0.0):
    pts = []
    for (px, py) in [(-r, -r * 0.7), (r, -r * 0.7), (r * 0.8, r * 0.7), (-r * 0.8, r * 0.7)]:
        c, sn = math.cos(rot), math.sin(rot)
        pts.append((s(x + px * c - py * sn), s(y + px * sn + py * c)))
    d.polygon(pts, fill=CORK, outline=CORK2, width=int(s(4)))

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        bg(d)
        show(d, gt, [(250, 330), (820, 280), (560, 420)], R=150)
        flute(d, 760, 470, 760, 220, gt, chains=3)
        k = ease_back((u - 0.1) / 0.3) if kind == "hook" else 1
        if k > 0: pill(d, 760, 380, 300, 120, "2027", 90, k=k)
        paste_crow(img, s(330), s(760) + bob, s(480), gt, angle=tilt)
    elif kind == "milhao":
        bg(d)
        random.seed(3)
        for i in range(60):
            x = 80 + random.random() * 920; y0 = 200 + random.random() * 780
            y = 200 + ((y0 - 200 - gt * 60 * (0.5 + random.random())) % 780)
            bubble(d, x, y, 5 + random.random() * 10, a=90)
        flute(d, 300, 300, 740, 260, gt, chains=5, dens=14)
        cnt = int(1_000_000 * ease_out(min(1, u / 0.7)))
        d.rounded_rectangle((s(500), s(380), s(1010), s(620)), radius=s(40), fill=(255, 255, 255, 235))
        ctext(d, s(755), s(400), f"{cnt:,}".replace(",", "."), s(100), DARKT)
        ctext(d, s(755), s(530), "bolhas", s(50), (110, 90, 160))
        k = ease_back((u - 0.3) / 0.3)
        if k > 0: pill(d, 755, 720, 300, 110, "100 ml", 70, k=k)
        paste_crow(img, s(860), s(880) + bob, s(230), gt, angle=tilt * 0.5, flip=True)
    elif kind == "pressao":
        bg(d)
        paste_center(img, bottle(d, 280, 560, sc=0.95), 280, 560)
        # setas de pressão saindo do corpo
        pulse = 0.5 + 0.5 * math.sin(gt * 6)
        for a in range(0, 360, 45):
            r0, r1 = 170, 215 + 20 * pulse; ra = math.radians(a)
            x0_, y0_ = 280 + r0 * math.cos(ra), 680 + r0 * 0.9 * math.sin(ra)
            x1_, y1_ = 280 + r1 * math.cos(ra), 680 + r1 * 0.9 * math.sin(ra)
            d.line([(s(x0_), s(y0_)), (s(x1_), s(y1_))], fill=(255, 220, 110, 220), width=int(s(10)))
        # pneu
        tx, ty, tr = 790, 520, 150
        d.ellipse((s(tx - tr), s(ty - tr), s(tx + tr), s(ty + tr)), fill=(35, 35, 40))
        for k in range(16):
            a = math.radians(k * 22.5 + gt * 20)
            d.line([(s(tx + math.cos(a) * (tr - 25)), s(ty + math.sin(a) * (tr - 25))), (s(tx + math.cos(a) * tr), s(ty + math.sin(a) * tr))], fill=(70, 70, 80), width=int(s(10)))
        d.ellipse((s(tx - 75), s(ty - 75), s(tx + 75), s(ty + 75)), fill=(190, 195, 205))
        d.ellipse((s(tx - 25), s(ty - 25), s(tx + 25), s(ty + 25)), fill=(120, 125, 135))
        k = ease_back((u - 0.2) / 0.3)
        if k > 0: pill(d, 790, 760, 360, 120, "3x PNEU", 76, bg=RED, fg=WHITE, k=k)
        k2 = ease_back((u - 0.45) / 0.3)
        if k2 > 0: pill(d, 790, 290, 260, 100, "~5 bar", 64, k=k2)
        paste_crow(img, s(560), s(900) + bob, s(200), gt, angle=tilt * 0.5)
    elif kind == "rolha":
        bg(d)
        paste_center(img, bottle(d, 230, 700, sc=0.75, ang=-35, cork=False), 230, 700)
        p = (gt * 0.6) % 1
        cx_, cy_ = 400 + 560 * p, 470 - 260 * p + 300 * p * p
        for k in range(5):
            yy = cy_ - 30 + k * 15
            d.line([(s(cx_ - 60 - 140 * (0.5 + 0.5 * math.sin(k))), s(yy + 40 * 0.3)), (s(cx_ - 50), s(yy))], fill=(255, 255, 255, 150), width=int(s(5)))
        corkdraw(d, cx_, cy_, rot=gt * 8)
        k = ease_back((u - 0.15) / 0.3)
        if k > 0: pill(d, 720, 690, 420, 120, "50+ km/h", 84, k=k)
        k2 = ease_back((u - 0.45) / 0.3)
        if k2 > 0:
            # placa de atenção
            ax, ay = 760, 860
            d.polygon([(s(ax), s(ay - 70 * k2)), (s(ax + 80 * k2), s(ay + 60 * k2)), (s(ax - 80 * k2), s(ay + 60 * k2))], fill=YELLOW, outline=DARKT, width=int(s(6)))
            ctext(d, s(ax), s(ay - 30 * k2), "!", s(90 * k2), DARKT)
        paste_crow(img, s(900), s(330) + bob, s(200), gt, angle=tilt * 0.5, flip=True)
    elif kind == "som":
        bg(d)
        paste_center(img, bottle(d, 230, 720, sc=0.8, ang=-60, cork=False), 230, 720)
        nx, ny = 410, 560
        # jato de gás com discos (onda de choque)
        for k in range(6):
            t = ((gt * 1.6 + k / 6) % 1)
            x = nx + t * 520; y = ny - t * 300
            r = 30 + 40 * t
            d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=(200, 225, 255, int(150 * (1 - t))))
        mx, my = nx + 140, ny - 81
        d.ellipse((s(mx - 22), s(my - 45), s(mx + 22), s(my + 45)), fill=(255, 255, 255, 230))
        for k in range(3):
            t = ((gt * 0.9 + k / 3) % 1)
            R = 60 + 360 * t
            d.arc((s(nx - R), s(ny - R), s(nx + R), s(ny + R)), -80, 10, fill=(255, 220, 120, int(230 * (1 - t))), width=int(s(8)))
        k = ease_back((u - 0.2) / 0.3)
        if k > 0: pill(d, 700, 800, 520, 120, "2x O SOM", 80, bg=RED, fg=WHITE, k=k)
        k2 = ease_back((u - 0.45) / 0.3)
        if k2 > 0: pill(d, 640, 250, 520, 100, "ONDA DE CHOQUE", 52, k=k2)
        paste_crow(img, s(200), s(320) + bob, s(200), gt, angle=tilt * 0.5)
    elif kind == "fibras":
        bg(d)
        # parede da taça vista de perto (lupa)
        cx_, cy_, R = 540, 560, 330
        d.ellipse((s(cx_ - R - 30), s(cy_ - R - 30), s(cx_ + R + 30), s(cy_ + R + 30)), fill=(60, 50, 40))
        d.ellipse((s(cx_ - R), s(cy_ - R), s(cx_ + R), s(cy_ + R)), fill=(250, 215, 110))
        d.line([(s(cx_ + R * 0.7), s(cy_ + R * 0.7)), (s(cx_ + R * 1.15), s(cy_ + R * 1.15))], fill=(60, 50, 40), width=int(s(46)))
        # fibra (tubo)
        fx0, fy0, fx1, fy1 = 360, 700, 620, 640
        d.line([(s(fx0), s(fy0)), (s(fx1), s(fy1))], fill=(240, 240, 230), width=int(s(46)))
        d.line([(s(fx0), s(fy0)), (s(fx1), s(fy1))], fill=(200, 200, 190), width=int(s(18)))
        d.ellipse((s(fx1 - 23), s(fy1 - 23), s(fx1 + 23), s(fy1 + 23)), fill=(150, 150, 140))
        for k in range(7):
            t = ((gt * 0.7 + k / 7) % 1)
            y = fy1 - 20 - t * 400
            bubble(d, fx1, y, 10 + 18 * t, a=240)
        k = ease_back((u - 0.25) / 0.3)
        if k > 0: pill(d, 540, 960, 380, 100, "CELULOSE", 64, k=k)
        paste_crow(img, s(160), s(330) + bob, s(200), gt, angle=tilt * 0.5)
    elif kind == "fila":
        bg(d)
        flute(d, 330, 330, 780, 280, gt, chains=4, dens=12, straight=True)
        # nariz estilizado e ondas de aroma
        nx, ny = 760, 430
        for k in range(3):
            t = ((gt * 0.7 + k / 3) % 1)
            x = 360 + t * 300; y = 300 - t * 20
            d.arc((s(x - 40), s(y - 20), s(x + 40), s(y + 20)), 200, 340, fill=(255, 240, 200, int(230 * (1 - t))), width=int(s(7)))
            d.arc((s(x - 40), s(y + 10), s(x + 40), s(y + 50)), 20, 160, fill=(255, 240, 200, int(230 * (1 - t))), width=int(s(7)))
        k = ease_back((u - 0.2) / 0.3)
        if k > 0: pill(d, 770, 640, 380, 110, "FILA RETA", 70, k=k)
        k2 = ease_back((u - 0.45) / 0.3)
        if k2 > 0: pill(d, 770, 780, 340, 100, "AROMA", 64, bg=RED, fg=WHITE, k=k2)
        paste_crow(img, s(870), s(900) + bob, s(200), gt, angle=tilt * 0.5, flip=True)
    return img.resize((W, LH), Image.LANCZOS)
L.illustration = C.illustration = E.illustration = Z.illustration = F.illustration = illustration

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
