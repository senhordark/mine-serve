"""Observatório Vera C. Rubin inaugurado no Chile (13/12/2026) — baseado em make_venus.py (mesmo corvo, fundo roxo, 6 fatos)."""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp

RED = (240, 80, 70); ORANGE = (255, 150, 60); BLUE = (70, 140, 240); DBLUE = (40, 80, 170)
DARKT = (40, 30, 70); METAL = (200, 205, 220); METAL2 = (140, 145, 170); MOUNT = (30, 22, 62)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="Supertelescópio inaugurado no Chile!",
         body="6 curiosidades sobre o Observatório Vera C. Rubin"),
    dict(kind="camera", dur=5.0, label="FATO 01 / 06", title="A maior câmera digital do mundo",
         body="3.200 megapixels: a maior câmera digital já construída."),
    dict(kind="espelho", dur=5.0, label="FATO 02 / 06", title="Espelho de 8,4 metros",
         body="Ele capta a luz de estrelas fracas e muito distantes."),
    dict(kind="filme", dur=5.0, label="FATO 03 / 06", title="Um filme do céu por 10 anos",
         body="Ele fotografa o céu do sul de novo e de novo, a cada poucas noites."),
    dict(kind="alertas", dur=5.0, label="FATO 04 / 06", title="Milhões de alertas por noite",
         body="Cada alerta avisa que algo mudou no céu, como uma estrela que explodiu."),
    dict(kind="asteroides", dur=5.0, label="FATO 05 / 06", title="Quase 50 mil asteroides novos",
         body="Ele ajuda a vigiar as rochas espaciais que passam perto da Terra."),
    dict(kind="escura", dur=5.0, label="FATO 06 / 06", title="Homenagem a Vera Rubin",
         body="A astrônoma que mostrou as primeiras provas fortes da matéria escura."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual curiosidade te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES

def s(v): return v * S2

def pill(d, cx, cy, w, h, text, size, bg=YELLOW, fg=DARKT, k=1.0):
    k = min(1, k)
    d.rounded_rectangle((s(cx - w / 2 * k), s(cy - h / 2 * k), s(cx + w / 2 * k), s(cy + h / 2 * k)), radius=s(h / 2 * k), fill=bg)
    if k > 0.6: ctext(d, s(cx), s(cy - size * 0.62 * k), text, s(size * k), fg)

def starfield(d, gt, n=26, y1=900, seed=3):
    for i in range(n):
        x = (i * 397 + seed * 131) % 1040 + 20; y = (i * 211 + seed * 71) % y1 + 30
        k = 0.5 + 0.5 * math.sin(gt * 2.5 + i * 1.7)
        r = 3 + (i % 3) * 2
        d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=(255, 255, 255, int(90 + 140 * k)))

def observatory(d, cx, by, sc, gt):
    """Prédio do observatório: base retangular + cúpula com fenda aberta e tubo apontando pro céu."""
    w = 300 * sc
    d.rectangle((s(cx - w / 2), s(by - 170 * sc), s(cx + w / 2), s(by)), fill=(225, 228, 240))
    d.rectangle((s(cx - w / 2), s(by - 170 * sc), s(cx + w / 2), s(by - 150 * sc)), fill=(190, 195, 215))
    for k in range(3):
        d.rectangle((s(cx - w / 2 + 30 * sc + k * 90 * sc), s(by - 120 * sc), s(cx - w / 2 + 70 * sc + k * 90 * sc), s(by - 80 * sc)), fill=(90, 110, 170))
    r = 140 * sc
    d.pieslice((s(cx - r), s(by - 170 * sc - r), s(cx + r), s(by - 170 * sc + r)), 180, 360, fill=(240, 242, 250))
    # fenda + tubo
    d.polygon([(s(cx - 30 * sc), s(by - 170 * sc)), (s(cx + 30 * sc), s(by - 170 * sc)),
               (s(cx + 30 * sc), s(by - 170 * sc - r + 5)), (s(cx - 30 * sc), s(by - 170 * sc - r + 5))], fill=(40, 40, 70))
    # feixe de luz das estrelas entrando
    a = 60 + 30 * (0.5 + 0.5 * math.sin(gt * 2))
    d.polygon([(s(cx - 30 * sc), s(by - 170 * sc - r)), (s(cx + 30 * sc), s(by - 170 * sc - r)),
               (s(cx + 160 * sc), s(by - 170 * sc - r - 400 * sc)), (s(cx - 100 * sc), s(by - 170 * sc - r - 400 * sc))],
              fill=(255, 230, 140, int(a)))

def mountains(d, y):
    lw = W * S2
    d.polygon([(0, s(y + 60)), (s(220), s(y - 80)), (s(420), s(y + 10)), (s(640), s(y - 140)), (s(880), s(y - 20)),
               (lw, s(y - 70)), (lw, s(1060)), (0, s(1060))], fill=MOUNT)

def camera(d, cx, cy, sc, gt):
    w, h = 420 * sc, 300 * sc
    d.rounded_rectangle((s(cx - w / 2), s(cy - h / 2), s(cx + w / 2), s(cy + h / 2)), radius=s(40 * sc), fill=METAL2)
    d.rounded_rectangle((s(cx - w / 2 + 14), s(cy - h / 2 + 14), s(cx + w / 2 - 14), s(cy + h / 2 - 14)), radius=s(32 * sc), fill=METAL)
    R = 120 * sc
    for k, col in enumerate([(60, 60, 90), (30, 30, 60), (70, 90, 160), (20, 20, 40)]):
        rr = R * (1 - k * 0.22)
        d.ellipse((s(cx - rr), s(cy - rr), s(cx + rr), s(cy + rr)), fill=col)
    d.ellipse((s(cx - R * 0.45), s(cy - R * 0.6), s(cx - R * 0.1), s(cy - R * 0.25)), fill=(255, 255, 255, 120))
    d.rounded_rectangle((s(cx + w / 2 - 110 * sc), s(cy - h / 2 - 40 * sc), s(cx + w / 2 - 30 * sc), s(cy - h / 2 + 4)), radius=s(10), fill=METAL2)

def phone(d, cx, cy, sc):
    w, h = 90 * sc, 170 * sc
    d.rounded_rectangle((s(cx - w / 2), s(cy - h / 2), s(cx + w / 2), s(cy + h / 2)), radius=s(16 * sc), fill=(30, 30, 50))
    d.rounded_rectangle((s(cx - w / 2 + 8), s(cy - h / 2 + 10), s(cx + w / 2 - 8), s(cy + h / 2 - 10)), radius=s(10 * sc), fill=(90, 140, 230))
    d.ellipse((s(cx - 10), s(cy - h / 2 + 18), s(cx + 6), s(cy - h / 2 + 34)), fill=(20, 20, 30))

def galaxy(d, cx, cy, R, gt, halo=0.0):
    if halo > 0:
        for i in range(6, 0, -1):
            rr = R * (1.1 + i * 0.18)
            d.ellipse((s(cx - rr), s(cy - rr * 0.75), s(cx + rr), s(cy + rr * 0.75)), fill=(120, 200, 255, int(18 * halo)))
        d.ellipse((s(cx - R * 2.1), s(cy - R * 1.6), s(cx + R * 2.1), s(cy + R * 1.6)), outline=(120, 200, 255, int(160 * halo)), width=int(s(5)))
    rot = gt * 0.35
    for arm in range(2):
        for j in range(60):
            t = j / 60
            a = rot + arm * math.pi + t * 4.2
            rr = R * (0.12 + t)
            x, y = cx + rr * math.cos(a), cy + rr * math.sin(a) * 0.6
            r = 14 * (1 - t) + 4
            d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=(255, 230, 250, int(200 * (1 - t) + 40)))
    d.ellipse((s(cx - R * 0.22), s(cy - R * 0.15), s(cx + R * 0.22), s(cy + R * 0.15)), fill=(255, 245, 210))

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        starfield(d, gt, 30, 560)
        mountains(d, 720)
        observatory(d, 760, 690, 0.9, gt)
        paste_crow(img, s(300), s(700) + bob, s(520), gt, angle=tilt)
        for i, (sx, sy, r) in enumerate([(150, 140, 26), (980, 120, 18), (520, 90, 16)]):
            kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
            star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))
    elif kind == "camera":
        starfield(d, gt, 16, 400, seed=5)
        g = 0.85 + 0.15 * ease_out(min(1, u / 0.5))
        camera(d, 420, 480, g, gt)
        phone(d, 840, 560, 0.7)
        ctext(d, s(840), s(660), "celular", s(40), (255, 255, 255, 200))
        k = ease_back((u - 0.2) / 0.3)
        if k > 0: pill(d, 420, 170, 460, 120, "3.200 MP", 84, k=k)
        paste_crow(img, s(860), s(870) + bob, s(300), gt, angle=tilt * 0.5, flip=True)
    elif kind == "espelho":
        cx, cy, R = 450, 520, 330
        d.ellipse((s(cx - R - 20), s(cy - R - 20), s(cx + R + 20), s(cy + R + 20)), fill=METAL2)
        for i in range(12):
            t = i / 11
            rr = R * (1 - t * 0.9)
            d.ellipse((s(cx - rr), s(cy - rr), s(cx + rr), s(cy + rr)), fill=lerp((120, 150, 210), (230, 240, 255), t))
        d.ellipse((s(cx - 70), s(cy - 70), s(cx + 70), s(cy + 70)), fill=(40, 40, 70))
        # raios de luz chegando
        for i in range(4):
            x = cx - 240 + i * 160; p = (gt * 0.7 + i * 0.25) % 1
            d.line([(s(x), s(cy - R - 30 - 90 * (1 - p))), (s(x), s(cy - R - 30 - 90 * (1 - p) + 50))], fill=(255, 230, 120, 200), width=int(s(8)))
        # régua
        d.line([(s(cx - R), s(cy + R + 70)), (s(cx + R), s(cy + R + 70))], fill=YELLOW, width=int(s(8)))
        for x in (cx - R, cx + R):
            d.line([(s(x), s(cy + R + 45)), (s(x), s(cy + R + 95))], fill=YELLOW, width=int(s(8)))
        k = ease_back((u - 0.2) / 0.3)
        if k > 0: pill(d, 850, 170, 300, 120, "8,4 m", 86, k=k)
        paste_crow(img, s(900), s(760) + bob, s(280), gt, angle=tilt * 0.5, flip=True)
    elif kind == "filme":
        # rolo de filme com quadros do céu
        y0, h = 300, 340
        off = (gt * 120) % 300
        d.rectangle((0, s(y0 - 50), lw, s(y0 + h + 50)), fill=(25, 20, 40))
        for i in range(-1, 6):
            x = i * 300 - off + 40
            d.rectangle((s(x), s(y0), s(x + 260), s(y0 + h)), fill=(40, 30, 100))
            for j in range(5):
                sx = x + 30 + ((i * 7 + j * 53) % 200); sy = y0 + 40 + ((i * 31 + j * 67) % 260)
                d.ellipse((s(sx - 5), s(sy - 5), s(sx + 5), s(sy + 5)), fill=(255, 255, 255, 220))
            if (i % 3) == 0:
                star(d, s(x + 130), s(y0 + 170), s(30), (255, 214, 102, 255))
            for k2 in range(4):
                hx = x + 20 + k2 * 65
                d.rectangle((s(hx), s(y0 - 35), s(hx + 30), s(y0 - 15)), fill=(230, 230, 240))
                d.rectangle((s(hx), s(y0 + h + 15), s(hx + 30), s(y0 + h + 35)), fill=(230, 230, 240))
        k = ease_back((u - 0.2) / 0.3)
        if k > 0: pill(d, 540, 170, 380, 120, "10 ANOS", 84, k=k)
        paste_crow(img, s(300), s(860) + bob, s(300), gt, angle=tilt * 0.5)
        # claquete
        d.rectangle((s(640), s(780), s(940), s(960)), fill=(30, 30, 40))
        for k2 in range(5):
            d.polygon([(s(640 + k2 * 60), s(740)), (s(680 + k2 * 60), s(740)), (s(660 + k2 * 60), s(780)), (s(620 + k2 * 60), s(780))], fill=WHITE if k2 % 2 == 0 else (30, 30, 40))
    elif kind == "alertas":
        starfield(d, gt, 22, 800, seed=7)
        # estrela explodindo
        cx, cy = 360, 480
        b = ease_out(min(1, u / 0.6))
        for i in range(16):
            a = i * math.pi / 8 + gt * 0.2
            r1, r2 = 60 + 40 * b, 120 + 180 * b
            d.line([(s(cx + math.cos(a) * r1), s(cy + math.sin(a) * r1)), (s(cx + math.cos(a) * r2), s(cy + math.sin(a) * r2))],
                   fill=(255, 170, 80, int(220 * (1 - 0.4 * b))), width=int(s(12)))
        for i in range(5, 0, -1):
            rr = 50 + i * 22 * b
            d.ellipse((s(cx - rr), s(cy - rr), s(cx + rr), s(cy + rr)), fill=(255, 220, 150, 40))
        d.ellipse((s(cx - 55), s(cy - 55), s(cx + 55), s(cy + 55)), fill=(255, 250, 230))
        # notificações caindo
        for i in range(3):
            p = ease_out(min(1, max(0, (u - 0.15 - i * 0.15) / 0.25)))
            if p <= 0: continue
            y = 200 + i * 150
            x = 1100 - 420 * p
            d.rounded_rectangle((s(x), s(y), s(x + 360), s(y + 110)), radius=s(26), fill=(250, 250, 255, 235))
            d.ellipse((s(x + 20), s(y + 25), s(x + 80), s(y + 85)), fill=RED)
            ctext(d, s(x + 50), s(y + 30), "!", s(46), WHITE)
            d.rounded_rectangle((s(x + 100), s(y + 30), s(x + 320), s(y + 48)), radius=s(9), fill=(170, 170, 200))
            d.rounded_rectangle((s(x + 100), s(y + 62), s(x + 260), s(y + 80)), radius=s(9), fill=(200, 200, 220))
        k = ease_back((u - 0.5) / 0.3)
        if k > 0: pill(d, 360, 860, 500, 110, "MILHÕES / NOITE", 56, k=k)
        paste_crow(img, s(880), s(860) + bob, s(280), gt, angle=tilt * 0.5, flip=True)
    elif kind == "asteroides":
        starfield(d, gt, 20, 900, seed=9)
        ex, ey, R = 280, 640, 200
        d.ellipse((s(ex - R), s(ey - R), s(ex + R), s(ey + R)), fill=BLUE)
        for (ax, ay, aw, ah) in [(-120, -80, 140, 90), (20, 30, 150, 110), (-60, 110, 90, 60), (90, -130, 80, 60)]:
            d.ellipse((s(ex + ax - aw / 2), s(ey + ay - ah / 2), s(ex + ax + aw / 2), s(ey + ay + ah / 2)), fill=(90, 190, 110))
        d.ellipse((s(ex - R), s(ey - R), s(ex + R), s(ey + R)), outline=(180, 220, 255, 150), width=int(s(10)))
        for i in range(6):
            p = (gt * 0.18 + i / 6) % 1
            x = 1100 - 900 * p; y = 120 + i * 60 + 200 * p
            r = 22 + (i % 3) * 10
            d.line([(s(x + r), s(y - r * 0.3)), (s(x + r + 90), s(y - 40))], fill=(255, 255, 255, 70), width=int(s(r * 0.8)))
            d.polygon([(s(x - r), s(y)), (s(x - r * 0.3), s(y - r)), (s(x + r * 0.8), s(y - r * 0.6)), (s(x + r), s(y + r * 0.3)), (s(x), s(y + r))], fill=(150, 130, 120))
        k = ease_back((u - 0.2) / 0.3)
        if k > 0: pill(d, 760, 900, 420, 120, "~50 MIL", 84, k=k)
        paste_crow(img, s(860), s(620) + bob, s(280), gt, angle=tilt * 0.5, flip=True)
    elif kind == "escura":
        starfield(d, gt, 20, 900, seed=11)
        h = ease_out(min(1, max(0, (u - 0.3) / 0.4)))
        galaxy(d, 540, 470, 220, gt, halo=h)
        if h > 0.5: ctext(d, s(540), s(110), "invisível", s(48), (150, 210, 255, 230))
        k = ease_back((u - 0.35) / 0.3)
        if k > 0: pill(d, 420, 880, 620, 110, "MATÉRIA ESCURA", 60, k=k)
        paste_crow(img, s(880), s(860) + bob, s(280), gt, angle=tilt * 0.5, flip=True)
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
