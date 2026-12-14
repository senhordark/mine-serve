"""Primeiras imagens do telescópio espacial Nancy Grace Roman (NASA), divulgadas em 07/12/2026 — baseado em make_rubin.py."""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp
from make_rubin import pill, starfield, galaxy, mountains, s, BLUE, DARKT, METAL, METAL2

GOLD = (230, 180, 70); PANEL = (40, 60, 130); ORANGE = (255, 170, 90)

SCENES = [
    dict(kind="hook", dur=4.0, label="TODO MUNDO TÁ FALANDO", title="As primeiras fotos do novo telescópio da NASA!",
         body="6 curiosidades sobre o telescópio espacial Roman"),
    dict(kind="centro", dur=5.0, label="FATO 01 / 06", title="300 milhões de estrelas numa foto",
         body="Um mosaico do centro da Via Láctea com mais de 10 bilhões de pixels."),
    dict(kind="campo", dur=5.0, label="FATO 02 / 06", title="Vê 100 vezes mais céu",
         body="Cada foto cobre uma área do céu pelo menos 100 vezes maior que a do Hubble."),
    dict(kind="espelho", dur=5.0, label="FATO 03 / 06", title="Mesmo espelho, 4x mais leve",
         body="Espelho de 2,4 m como o do Hubble, mas com 186 kg contra 828 kg."),
    dict(kind="nuvem", dur=5.0, label="FATO 04 / 06", title="10 milhões de estrelas vizinhas",
         body="Na Grande Nuvem de Magalhães, galáxia que dá pra ver do Brasil."),
    dict(kind="planetas", dur=5.0, label="FATO 05 / 06", title="Até 100 mil planetas novos",
         body="Hoje conhecemos uns 6 mil planetas fora do Sistema Solar."),
    dict(kind="anos", dur=5.0, label="FATO 06 / 06", title="50 vezes mais céu em 5 anos",
         body="Do que o Hubble fotografou em 30 anos de trabalho."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual curiosidade te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES

def telescope(d, cx, cy, sc, gt):
    """Telescópio espacial original: tubo cilíndrico + escudo solar curvo com painéis."""
    # escudo solar (painéis) atrás
    for k in range(5):
        x0 = cx - 230 * sc + k * 92 * sc
        d.rounded_rectangle((s(x0), s(cy + 60 * sc), s(x0 + 86 * sc), s(cy + 220 * sc)), radius=s(6), fill=PANEL)
        for j in range(3):
            d.line([(s(x0 + 4), s(cy + 60 * sc + (j + 1) * 40 * sc)), (s(x0 + 82 * sc), s(cy + 60 * sc + (j + 1) * 40 * sc))], fill=(90, 120, 200), width=int(s(3)))
    # tubo
    w, h = 220 * sc, 360 * sc
    d.rounded_rectangle((s(cx - w / 2), s(cy - h / 2 - 60 * sc), s(cx + w / 2), s(cy + h / 2 - 60 * sc)), radius=s(20 * sc), fill=METAL)
    d.rectangle((s(cx - w / 2), s(cy - h / 2 - 60 * sc), s(cx - w / 2 + 40 * sc), s(cy + h / 2 - 60 * sc)), fill=(235, 238, 248))
    for j in range(4):
        yy = cy - h / 2 - 60 * sc + (j + 1) * h / 5
        d.line([(s(cx - w / 2), s(yy)), (s(cx + w / 2), s(yy))], fill=METAL2, width=int(s(4)))
    # abertura
    d.ellipse((s(cx - w / 2), s(cy - h / 2 - 90 * sc), s(cx + w / 2), s(cy - h / 2 - 30 * sc)), fill=(30, 30, 60))
    d.ellipse((s(cx - w / 2 + 30 * sc), s(cy - h / 2 - 80 * sc), s(cx + w / 2 - 30 * sc), s(cy - h / 2 - 40 * sc)), fill=(70, 90, 160))
    # caixa dourada
    d.rectangle((s(cx - w / 2 - 10), s(cy + h / 2 - 60 * sc), s(cx + w / 2 + 10), s(cy + h / 2)), fill=GOLD)
    # brilho
    a = int(120 + 80 * math.sin(gt * 3))
    star(d, s(cx + w / 2 - 20), s(cy - h / 2 - 40 * sc), s(22), (255, 255, 255, a))

def dense_stars(d, cx, cy, rx, ry, n, gt, seed=1, col=(255, 210, 150)):
    for i in range(n):
        t = ((i * 7919 + seed * 104729) % 1000) / 1000
        a = ((i * 3571 + seed * 7) % 1000) / 1000 * math.tau
        rr = math.sqrt(t)
        x = cx + math.cos(a) * rx * rr; y = cy + math.sin(a) * ry * rr
        r = 2 + (i % 4)
        k = 0.6 + 0.4 * math.sin(gt * 2 + i)
        d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=col + (int(255 * k * (1.1 - rr * 0.6)) if rr < 1 else 120,))

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        starfield(d, gt, 34, 900)
        telescope(d, 740, 470 + math.sin(gt * 1.2) * 12, 1.0, gt)
        paste_crow(img, s(290), s(720) + bob, s(500), gt, angle=tilt)
        for i, (sx, sy, r) in enumerate([(150, 140, 26), (980, 860, 18), (520, 90, 16)]):
            kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
            star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))
    elif kind == "centro":
        g = ease_out(min(1, u / 0.6))
        for i in range(6, 0, -1):
            rr = 120 + i * 50
            d.ellipse((s(540 - rr * 1.9), s(470 - rr * 0.55), s(540 + rr * 1.9), s(470 + rr * 0.55)), fill=(255, 190, 120, 16))
        dense_stars(d, 540, 470, 500 * g + 40, 170 * g + 20, int(120 + 380 * g), gt, seed=2)
        d.ellipse((s(470), s(440), s(610), s(500)), fill=(255, 240, 200, 200))
        k = ease_back((u - 0.25) / 0.3)
        if k > 0: pill(d, 540, 140, 560, 120, "300 MILHÕES", 76, k=k)
        paste_crow(img, s(860), s(860) + bob, s(280), gt, angle=tilt * 0.5, flip=True)
    elif kind == "campo":
        starfield(d, gt, 40, 900, seed=4)
        # quadro grande (Roman) e pequeno (Hubble): lado 10x => área 100x
        g = ease_out(min(1, max(0, (u - 0.15) / 0.5)))
        cx, cy = 470, 470; side = 60 + 560 * g
        d.rectangle((s(cx - side / 2), s(cy - side / 2), s(cx + side / 2), s(cy + side / 2)), fill=(255, 214, 102, 40), outline=YELLOW, width=int(s(8)))
        d.rectangle((s(cx - 28), s(cy - 28), s(cx + 28), s(cy + 28)), fill=(120, 200, 255, 120), outline=(120, 200, 255), width=int(s(6)))
        ctext(d, s(cx), s(cy + 40), "Hubble", s(36), (150, 210, 255))
        if g > 0.6: ctext(d, s(cx), s(cy - side / 2 + 20), "Roman", s(48), YELLOW)
        k = ease_back((u - 0.45) / 0.3)
        if k > 0: pill(d, 540, 900, 300, 120, "100x", 86, k=k)
        paste_crow(img, s(920), s(720) + bob, s(260), gt, angle=tilt * 0.5, flip=True)
    elif kind == "espelho":
        # gangorra: espelho leve (sobe) x espelho pesado (desce)
        ang = -0.18 * ease_out(min(1, u / 0.5))
        px, py = 540, 640
        L_ = 380
        x1, y1 = px - L_ * math.cos(ang), py - L_ * math.sin(ang)
        x2, y2 = px + L_ * math.cos(ang), py + L_ * math.sin(ang)
        d.polygon([(s(px), s(py)), (s(px - 60), s(py + 120)), (s(px + 60), s(py + 120))], fill=METAL2)
        d.line([(s(x1), s(y1)), (s(x2), s(y2))], fill=(220, 220, 235), width=int(s(16)))
        for (x, y, lab, col) in [(x1, y1 + 30, "828 kg", (150, 210, 255)), (x2, y2, "186 kg", YELLOW)]:
            R = 130
            cy_ = y - R - 10
            d.ellipse((s(x - R), s(cy_ - R), s(x + R), s(cy_ + R)), fill=METAL2)
            for i in range(8):
                t = i / 7; rr = (R - 12) * (1 - t * 0.85)
                d.ellipse((s(x - rr), s(cy_ - rr), s(x + rr), s(cy_ + rr)), fill=lerp((120, 150, 210), (235, 242, 255), t))
            ctext(d, s(x), s(cy_ + R + 70), lab, s(50), col)
        ctext(d, s(x1), s(y1 - 330), "Hubble", s(42), (150, 210, 255))
        ctext(d, s(x2), s(y2 - 330), "Roman", s(42), YELLOW)
        k = ease_back((u - 0.3) / 0.3)
        if k > 0: pill(d, 540, 110, 300, 110, "2,4 m", 80, k=k)
        paste_crow(img, s(900), s(930) + bob, s(220), gt, angle=tilt * 0.5, flip=True)
    elif kind == "nuvem":
        starfield(d, gt, 30, 640, seed=6)
        # nuvenzinha de estrelas (galáxia irregular) no céu
        cx, cy = 600, 330
        for i in range(7, 0, -1):
            rr = 40 + i * 30
            d.ellipse((s(cx - rr * 1.5), s(cy - rr * 0.7), s(cx + rr * 1.5), s(cy + rr * 0.7)), fill=(230, 210, 255, 20))
        dense_stars(d, cx, cy, 300, 130, 260, gt, seed=8, col=(255, 220, 200))
        d.ellipse((s(cx - 120), s(cy - 30), s(cx + 60), s(cy + 30)), fill=(255, 235, 220, 150))
        mountains(d, 820)
        # silhueta de casinha e coqueiro
        d.rectangle((s(140), s(830), s(300), s(940)), fill=(20, 15, 45))
        d.polygon([(s(120), s(830)), (s(220), s(760)), (s(320), s(830))], fill=(20, 15, 45))
        d.rectangle((s(215), s(870), s(245), s(940)), fill=(255, 214, 102, 200))
        k = ease_back((u - 0.3) / 0.3)
        if k > 0: pill(d, 540, 560, 520, 110, "10 MILHÕES", 70, k=k)
        paste_crow(img, s(860), s(880) + bob, s(260), gt, angle=tilt * 0.5, flip=True)
    elif kind == "planetas":
        starfield(d, gt, 24, 900, seed=10)
        cx, cy = 420, 500
        for i in range(4, 0, -1):
            rr = 60 + i * 18
            d.ellipse((s(cx - rr), s(cy - rr), s(cx + rr), s(cy + rr)), fill=(255, 200, 90, 30))
        d.ellipse((s(cx - 70), s(cy - 70), s(cx + 70), s(cy + 70)), fill=(255, 220, 120))
        cols = [(90, 170, 240), (240, 120, 90), (120, 210, 140), (200, 150, 240), (240, 200, 120)]
        for i in range(5):
            R = 140 + i * 65
            d.ellipse((s(cx - R), s(cy - R * 0.45), s(cx + R), s(cy + R * 0.45)), outline=(255, 255, 255, 60), width=int(s(3)))
            a = gt * (1.2 - i * 0.18) + i * 1.3
            x, y = cx + R * math.cos(a), cy + R * 0.45 * math.sin(a)
            r = 18 + (i % 3) * 8
            d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=cols[i])
        n = int(6000 + 94000 * ease_out(min(1, max(0, (u - 0.25) / 0.5))))
        k = ease_back((u - 0.15) / 0.3)
        if k > 0: pill(d, 540, 900, 500, 120, f"{n:,}".replace(",", "."), 80, k=k)
        paste_crow(img, s(900), s(640) + bob, s(250), gt, angle=tilt * 0.5, flip=True)
    elif kind == "anos":
        # 50 quadradinhos de céu (Roman, 5 anos) x 1 quadradinho (Hubble, 30 anos)
        g = min(1, max(0, (u - 0.1) / 0.6))
        shown = int(50 * ease_out(g))
        for i in range(50):
            if i >= shown: break
            c, r = i % 10, i // 10
            x, y = 110 + c * 66, 170 + r * 66
            d.rounded_rectangle((s(x), s(y), s(x + 58), s(y + 58)), radius=s(8), fill=(255, 214, 102, 210))
        ctext(d, s(440), s(520), "Roman: 5 anos", s(46), YELLOW)
        d.rounded_rectangle((s(410), s(650), s(468), s(708)), radius=s(8), fill=(120, 200, 255, 230))
        ctext(d, s(440), s(730), "Hubble: 30 anos", s(46), (150, 210, 255))
        k = ease_back((u - 0.5) / 0.3)
        if k > 0: pill(d, 440, 880, 280, 110, "50x", 80, k=k)
        paste_crow(img, s(900), s(620) + bob, s(260), gt, angle=tilt * 0.5, flip=True)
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
