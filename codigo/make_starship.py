"""Starship no céu do Nordeste + captura dupla inédita (24/12/2026) — baseado em make_venus.py (mesmo corvo, fundo roxo, 6 fatos)."""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, sun, lerp

RED = (240, 80, 70); ORANGE = (255, 150, 60); BLUE = (70, 140, 240)
STEEL = (196, 202, 214); STEEL2 = (150, 156, 172); DARKT = (40, 30, 70); HILL = (28, 18, 56); TOWER = (90, 84, 120)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="A luz no céu do Nordeste era a Starship!",
         body="6 fatos sobre o maior foguete do mundo."),
    dict(kind="luz", dur=5.0, label="FATO 01 / 06", title="Vista de vários estados",
         body="PB, PE, RN, BA e mais: ela passou a mais de 200 km de altura."),
    dict(kind="brilho", dur=5.0, label="FATO 02 / 06", title="Não era fogo!",
         body="O brilho era a luz do Sol refletida no foguete e na nuvem de gases."),
    dict(kind="altura", dur=5.0, label="FATO 03 / 06", title="124 metros de altura",
         body="Com o propulsor, é o foguete mais alto e mais potente já construído."),
    dict(kind="torre", dur=5.0, label="FATO 04 / 06", title="Agarrado pela torre",
         body="6,5 min após a decolagem, o propulsor voltou e os braços da torre o pegaram."),
    dict(kind="satelites", dur=5.0, label="FATO 05 / 06", title="24 satélites de internet",
         body="Três têm câmeras para inspecionar o escudo de calor da nave."),
    dict(kind="dupla", dur=5.0, label="FATO 06 / 06", title="Captura dupla inédita",
         body="Após 22,5 h no espaço, a nave também foi pega: 1ª vez na história!"),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual fato te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES

def s(v): return v * S2

def pill(d, cx, cy, w, h, text, size, bg=YELLOW, fg=DARKT, k=1.0):
    k = min(1, k)
    d.rounded_rectangle((s(cx - w / 2 * k), s(cy - h / 2 * k), s(cx + w / 2 * k), s(cy + h / 2 * k)), radius=s(h / 2 * k), fill=bg)
    if k > 0.6: ctext(d, s(cx), s(cy - size * 0.62 * k), text, s(size * k), fg)

def rocket(d, cx, top, w, h, fins=True, nose=True, flame=0.0, gt=0.0):
    """Foguete genérico de aço: cilindro + bico + aletas (sem logos)."""
    nh = w * 1.3 if nose else 0
    if nose:
        d.pieslice((s(cx - w / 2), s(top), s(cx + w / 2), s(top + nh * 2)), 180, 360, fill=STEEL)
    d.rectangle((s(cx - w / 2), s(top + nh), s(cx + w / 2), s(top + h)), fill=STEEL)
    d.rectangle((s(cx + w * 0.18), s(top + nh), s(cx + w / 2), s(top + h)), fill=STEEL2)
    for k in range(1, 6):
        yy = top + nh + (h - nh) * k / 6
        d.line([(s(cx - w / 2), s(yy)), (s(cx + w / 2), s(yy))], fill=(170, 176, 190), width=int(s(2)))
    if fins:
        d.polygon([(s(cx - w / 2), s(top + h - w * 1.4)), (s(cx - w * 0.95), s(top + h)), (s(cx - w / 2), s(top + h))], fill=STEEL2)
        d.polygon([(s(cx + w / 2), s(top + h - w * 1.4)), (s(cx + w * 0.95), s(top + h)), (s(cx + w / 2), s(top + h))], fill=STEEL2)
    if flame > 0:
        fl = w * 1.6 * flame * (0.85 + 0.15 * math.sin(gt * 25))
        d.polygon([(s(cx - w * 0.4), s(top + h)), (s(cx + w * 0.4), s(top + h)), (s(cx), s(top + h + fl))], fill=(255, 170, 60, 230))
        d.polygon([(s(cx - w * 0.2), s(top + h)), (s(cx + w * 0.2), s(top + h)), (s(cx), s(top + h + fl * 0.6))], fill=(255, 240, 170, 255))

def plume(d, cx, cy, r, gt, a=1.0):
    """'Água-viva' de gases iluminada pelo Sol."""
    for i in range(7, 0, -1):
        rr = r * i / 7 * (0.95 + 0.05 * math.sin(gt * 2 + i))
        d.ellipse((s(cx - rr), s(cy - rr * 0.8), s(cx + rr), s(cy + rr * 0.8)), fill=(150, 210, 255, int(26 * a)))
    for j in range(5):  # tentáculos de gás
        x = cx - r * 0.6 + j * r * 0.3
        d.line([(s(x), s(cy)), (s(x + 12 * math.sin(gt * 2 + j)), s(cy + r * 1.1))], fill=(190, 230, 255, int(70 * a)), width=int(s(8)))

def ground(d, lw, lh, y=840):
    d.polygon([(0, s(y + 60)), (s(260), s(y)), (s(560), s(y + 50)), (s(820), s(y - 10)), (lw, s(y + 40)), (lw, lh), (0, lh)], fill=HILL)
    for hx in (120, 300, 640, 900):  # casinhas
        d.rectangle((s(hx), s(y + 70), s(hx + 70), s(y + 130)), fill=(45, 32, 84))
        d.polygon([(s(hx - 10), s(y + 72)), (s(hx + 35), s(y + 35)), (s(hx + 80), s(y + 72))], fill=(45, 32, 84))
        d.rectangle((s(hx + 25), s(y + 90), s(hx + 45), s(y + 110)), fill=(255, 214, 102, 200))

def tower(d, x, top, bot, arm_y, open_k=0.0):
    d.rectangle((s(x - 45), s(top), s(x + 45), s(bot)), fill=TOWER)
    for yy in range(int(top), int(bot), 60):
        d.line([(s(x - 45), s(yy)), (s(x + 45), s(yy + 60))], fill=(120, 114, 150), width=int(s(5)))
        d.line([(s(x + 45), s(yy)), (s(x - 45), s(yy + 60))], fill=(120, 114, 150), width=int(s(5)))
    # dois braços ("hashis")
    for dy in (0, 40):
        ang = open_k * 0.5
        ex = x + 45 + 230 * math.cos(ang); ey = arm_y + dy - 230 * math.sin(ang) * (1 if dy == 0 else -1)
        d.line([(s(x + 45), s(arm_y + dy)), (s(ex), s(ey))], fill=(200, 196, 220), width=int(s(16)))

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        for i, (sx, sy, r) in enumerate([(150, 140, 22), (980, 420, 18), (90, 480, 16), (560, 70, 14), (760, 160, 12)]):
            kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
            star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))
        p = (u * 0.6 + 0.2) if kind == "hook" else 0.55
        px, py = 120 + 760 * p, 520 - 380 * p
        for k in range(18):  # rastro
            q = p - k * 0.02
            if q < 0: break
            d.ellipse((s(120 + 760 * q - 6), s(520 - 380 * q - 6), s(120 + 760 * q + 6), s(520 - 380 * q + 6)), fill=(255, 240, 200, 160 - k * 8))
        plume(d, px - 60, py + 40, 120, gt)
        star(d, s(px), s(py), s(34), (255, 250, 230, 255))
        ground(d, lw, lh)
        paste_crow(img, s(300), s(690) + bob, s(520), gt, angle=tilt)
    elif kind == "luz":
        ground(d, lw, lh, 860)
        # linha de altitude
        for yy in range(260, 860, 40):
            d.line([(s(700), s(yy)), (s(700), s(yy + 20))], fill=(255, 255, 255, 150), width=int(s(5)))
        rise = ease_out(min(1, u / 0.6))
        star(d, s(700), s(250), s(30 + 6 * math.sin(gt * 4)), (255, 250, 230, 255))
        plume(d, 640, 290, 110, gt)
        k = ease_back((u - 0.2) / 0.3)
        if k > 0: pill(d, 860, 520, 330, 110, "+200 km", 70, k=k)
        k2 = ease_back((u - 0.4) / 0.3)
        if k2 > 0:
            for j, st_ in enumerate(["PB", "PE", "RN", "BA"]):
                pill(d, 130 + j * 140, 210, 120, 80, st_, 46, bg=(245, 240, 255), k=k2)
        paste_crow(img, s(300), s(620) + bob, s(380), gt, angle=tilt * 0.5)
    elif kind == "brilho":
        # céu escuro em cima, Sol abaixo do horizonte à esquerda (crepúsculo)
        for i in range(6):
            yy = 600 + i * 45
            d.rectangle((0, s(yy), lw, s(yy + 45)), fill=lerp((60, 40, 110), (255, 140, 80), i / 5) + (int(60 + i * 20),))
        sun(d, 110, 900, 90, gt)
        # raios do Sol subindo até o foguete
        for i in range(3):
            p = (gt * 0.6 + i * 0.33) % 1
            x0, y0 = 170, 830 - i * 30
            d.line([(s(x0), s(y0)), (s(x0 + (650 - x0) * p), s(y0 + (300 - y0) * p))], fill=(255, 230, 120, 220), width=int(s(10)))
        plume(d, 640, 330, 200, gt)
        rocket(d, 700, 200, 40, 170, fins=False, flame=0.6, gt=gt)
        ground(d, lw, lh, 900)
        k = ease_back((u - 0.3) / 0.3)
        if k > 0: pill(d, 780, 620, 400, 110, "LUZ DO SOL", 62, k=k)
        paste_crow(img, s(870), s(840) + bob, s(280), gt, angle=tilt * 0.5, flip=True)
    elif kind == "altura":
        g = ease_out(min(1, u / 0.6))
        h = 880 * g
        rocket(d, 420, 990 - max(220, h), 120, max(220, h), fins=True)
        d.line([(s(560), s(990 - 880)), (s(560), s(990))], fill=(255, 255, 255, 160), width=int(s(6)))
        for yy in (110, 990):
            d.line([(s(530), s(yy)), (s(590), s(yy))], fill=(255, 255, 255, 160), width=int(s(6)))
        # prédio de comparação
        d.rectangle((s(130), s(690), s(270), s(990)), fill=(70, 56, 120))
        for r in range(6):
            for c in range(2):
                d.rectangle((s(150 + c * 65), s(710 + r * 45), s(190 + c * 65), s(735 + r * 45)), fill=(255, 214, 102, 170))
        d.rectangle((0, s(990), lw, lh), fill=HILL)
        k = ease_back((u - 0.35) / 0.3)
        if k > 0: pill(d, 780, 420, 340, 130, "124 m", 96, k=k)
        paste_crow(img, s(840), s(820) + bob, s(320), gt, angle=tilt * 0.5, flip=True)
    elif kind == "torre":
        d.rectangle((0, s(980), lw, lh), fill=HILL)
        tower(d, 300, 150, 980, 380, open_k=max(0, 1 - u * 1.6))
        down = ease_out(min(1, u / 0.6))
        by = 40 + 290 * down
        rocket(d, 600, by, 110, 560, fins=False, nose=False, flame=max(0, 1 - down) * 0.9 + 0.1 * (down < 1), gt=gt)
        k = ease_back((u - 0.55) / 0.3)
        if k > 0: pill(d, 830, 160, 330, 120, "6,5 min", 80, k=k)
        paste_crow(img, s(880), s(830) + bob, s(290), gt, angle=tilt * 0.5, flip=True)
    elif kind == "satelites":
        # Terra embaixo
        d.ellipse((s(-300), s(760), s(1380), s(1800)), fill=(60, 110, 200))
        d.ellipse((s(-300), s(760), s(1380), s(1800)), outline=(140, 200, 255, 160), width=int(s(10)))
        rocket(d, 260, 140, 110, 460, fins=False)
        n = int(min(24, 24 * ease_out(min(1, u / 0.7))))
        for i in range(n):
            col, row = i % 6, i // 6
            x = 420 + col * 100 + 10 * math.sin(gt * 2 + i); y = 200 + row * 110 + 8 * math.cos(gt * 2 + i)
            d.rectangle((s(x - 32), s(y - 12), s(x + 32), s(y + 12)), fill=(90, 140, 230))
            d.rectangle((s(x - 32), s(y - 12), s(x + 32), s(y + 12)), outline=(200, 220, 255), width=int(s(3)))
            if i in (2, 9, 16):  # câmera
                d.ellipse((s(x - 14), s(y - 34), s(x + 14), s(y - 6)), fill=(30, 30, 40))
                d.ellipse((s(x - 7), s(y - 27), s(x + 7), s(y - 13)), fill=YELLOW)
        k = ease_back((u - 0.5) / 0.3)
        if k > 0: pill(d, 700, 700, 240, 120, "24", 96, k=k)
        paste_crow(img, s(250), s(820) + bob, s(280), gt, angle=tilt * 0.5)
    elif kind == "dupla":
        d.rectangle((0, s(980), lw, lh), fill=HILL)
        tower(d, 230, 120, 980, 250, open_k=0)
        rocket(d, 520, 230, 100, 520, fins=False, nose=False)          # propulsor preso
        down = ease_out(min(1, u / 0.55))
        rocket(d, 820, -300 + 470 * down, 90, 360, fins=True, flame=0.8 * (1 - down), gt=gt)  # nave chegando
        k = ease_back((u - 0.5) / 0.3)
        if k > 0:
            pill(d, 540, 900, 380, 120, "1ª VEZ!", 82, k=k)
            for i in range(10):
                a = i * math.pi / 5 + gt
                star(d, s(540 + math.cos(a) * 260), s(900 + math.sin(a) * 90), s(16), (255, 214, 102, 220))
        k2 = ease_back((u - 0.25) / 0.3)
        if k2 > 0: pill(d, 860, 820, 260, 100, "22,5 h", 64, bg=(245, 240, 255), k=k2)
        paste_crow(img, s(160), s(880) + bob, s(240), gt, angle=tilt * 0.5)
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
