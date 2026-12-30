"""Chuva de meteoros Quadrântidas (pico 3-4/01/2027) — baseado em make_ursidas.py (mesmo corvo, fundo roxo).
Fontes: IMO calendário 2027, EarthSky (29/12/2026), Farmers' Almanac (24/12/2026), Star Walk (22/12/2026)."""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
import make_geminidas as G
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, sun, lerp
from make_geminidas import s, pill, meteor, shower, night, rock, NIGHT, DARKT, RED, ORANGE

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="1ª chuva de meteoros de 2027!",
         body="As Quadrântidas chegam ao pico na noite de 3 para 4 de janeiro."),
    dict(kind="pico", dur=5.0, label="FATO 01 / 06", title="Noite de 3 para 4 de janeiro",
         body="Pico por volta de 0h25 (Brasília) do dia 4, com Lua fininha. No Brasil, olhe pro norte de madrugada."),
    dict(kind="curto", dur=5.0, label="FATO 02 / 06", title="Pico de só ~6 horas",
         body="Um dos picos mais curtos do ano: quase tudo acontece em poucas horas."),
    dict(kind="taxa", dur=5.0, label="FATO 03 / 06", title="80 por hora... ou 200!",
         body="Taxa ideal (ZHR) de 80 meteoros por hora, podendo variar de 60 a 200."),
    dict(kind="const", dur=5.0, label="FATO 04 / 06", title="Constelação que sumiu",
         body="Quadrans Muralis: criada por Lalande em 1795, ficou fora da lista oficial em 1922."),
    dict(kind="aster", dur=5.0, label="FATO 05 / 06", title="Um cometa apagado?",
         body="A poeira vem do asteroide 2003 EH1, achado em 2003. Pode ser um cometa extinto."),
    dict(kind="fogo", dur=5.0, label="FATO 06 / 06", title="Bolas de fogo a 41 km/s",
         body="Quase 150 mil km/h! Ela é famosa por meteoros muito brilhantes."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual curiosidade te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = G.SCENES = SCENES


def sky_ground(d):
    d.polygon([(s(40), s(880)), (s(320), s(800)), (s(640), s(860)), (s(1040), s(780)), (s(1040), s(960)),
               (s(1000), s(1000)), (s(80), s(1000)), (s(40), s(960))], fill=(20, 12, 45))


def crescent(d, cx, cy, r):
    d.ellipse((s(cx - r * 1.4), s(cy - r * 1.4), s(cx + r * 1.4), s(cy + r * 1.4)), fill=(255, 250, 220, 30))
    d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), fill=(250, 244, 225))
    d.ellipse((s(cx - r * 0.65 + r * 0.0), s(cy - r * 1.05), s(cx + r * 1.45), s(cy + r * 1.05)), fill=NIGHT)


def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        night(d)
        shower(d, gt, 620, 300, n=12, speed=0.7)
        sky_ground(d)
        k = ease_back((u - 0.1) / 0.3) if kind == "hook" else 1
        if k > 0: pill(d, 800, 760, 320, 130, "2027", 96, k=k)
        paste_crow(img, s(320), s(700) + bob, s(540), gt, angle=tilt)
    elif kind == "pico":
        night(d)
        crescent(d, 860, 280, 70)
        shower(d, gt, 400, 260, n=8, speed=0.8)
        d.rectangle((s(40), s(820), s(1040), s(1000)), fill=(20, 12, 45))
        k = ease_back((u - 0.05) / 0.3)
        if k > 0:
            cw, ch = 440 * k, 330 * k; cx, cy = 500, 480
            d.rounded_rectangle((s(cx - cw / 2), s(cy - ch / 2), s(cx + cw / 2), s(cy + ch / 2)), radius=s(30 * k), fill=(255, 255, 255))
            d.rounded_rectangle((s(cx - cw / 2), s(cy - ch / 2), s(cx + cw / 2), s(cy - ch / 2 + 85 * k)), radius=s(30 * k), fill=RED)
            if k > 0.6:
                ctext(d, s(cx), s(cy - ch / 2 + 12 * k), "JANEIRO", s(50 * k), WHITE)
                ctext(d, s(cx), s(cy - 55 * k), "3 → 4", s(110 * k), DARKT)
        k2 = ease_back((u - 0.4) / 0.3)
        if k2 > 0: pill(d, 500, 740, 440, 110, "LUA ~18%", 64, k=k2)
        paste_crow(img, s(880), s(850) + bob, s(260), gt, angle=tilt * 0.5, flip=True)
    elif kind == "curto":
        night(d)
        shower(d, gt, 540, 200, n=6, speed=0.8)
        cx, cy, r = 540, 520, 230
        d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), fill=(255, 255, 255, 240))
        k = ease_out(min(1, u / 0.6))
        d.pieslice((s(cx - r + 20), s(cy - r + 20), s(cx + r - 20), s(cy + r - 20)), -90, -90 + 180 * k, fill=(255, 200, 70))
        for h in range(12):
            a = math.radians(h * 30 - 90)
            d.line([(s(cx + math.cos(a) * (r - 30)), s(cy + math.sin(a) * (r - 30))),
                    (s(cx + math.cos(a) * (r - 8)), s(cy + math.sin(a) * (r - 8)))], fill=DARKT, width=int(s(8)))
        a = math.radians(-90 + 180 * k)
        d.line([(s(cx), s(cy)), (s(cx + math.cos(a) * (r - 50)), s(cy + math.sin(a) * (r - 50)))], fill=RED, width=int(s(14)))
        d.ellipse((s(cx - 18), s(cy - 18), s(cx + 18), s(cy + 18)), fill=DARKT)
        k2 = ease_back((u - 0.45) / 0.3)
        if k2 > 0: pill(d, 540, 830, 400, 110, "~6 HORAS", 66, bg=RED, fg=WHITE, k=k2)
        paste_crow(img, s(190), s(870) + bob, s(240), gt, angle=tilt * 0.5)
    elif kind == "taxa":
        night(d)
        boom = u > 0.5
        shower(d, gt, 540, 160, n=24 if boom else 10, speed=1.2 if boom else 0.8, spread=1.3)
        cnt = int(80 * ease_out(min(1, u / 0.3))) if not boom else round(80 + 120 * ease_out(min(1, (u - 0.5) / 0.35)))
        d.rounded_rectangle((s(250), s(360), s(830), s(640)), radius=s(40), fill=(255, 255, 255, 235))
        ctext(d, s(540), s(370), str(cnt), s(180), RED if boom else DARKT)
        ctext(d, s(540), s(575), "meteoros / hora", s(44), (110, 90, 160))
        if boom:
            k = ease_back((u - 0.55) / 0.3)
            if k > 0: pill(d, 540, 730, 520, 100, "ANOS ESPECIAIS", 56, bg=RED, fg=WHITE, k=k)
        paste_crow(img, s(860), s(870) + bob, s(260), gt, angle=tilt * 0.5, flip=True)
    elif kind == "const":
        night(d)
        # quadrante de parede: um quarto de círculo com marcas (instrumento antigo)
        ox, oy, r = 300, 780, 460
        k = ease_out(min(1, u / 0.5))
        d.pieslice((s(ox - r), s(oy - r), s(ox + r), s(oy + r)), -90, -90 + 90 * k, fill=(200, 160, 90, 200), outline=(255, 220, 150), width=int(s(8)))
        d.pieslice((s(ox - r + 70), s(oy - r + 70), s(ox + r - 70), s(oy + r - 70)), -90, -90 + 90 * k, fill=NIGHT + (230,))
        for t in range(0, 19):
            a = math.radians(-90 + t * 5)
            if t * 5 > 90 * k: break
            ln = 40 if t % 3 == 0 else 22
            d.line([(s(ox + math.cos(a) * (r - 70)), s(oy + math.sin(a) * (r - 70))),
                    (s(ox + math.cos(a) * (r - 70 + ln)), s(oy + math.sin(a) * (r - 70 + ln)))], fill=(255, 230, 170), width=int(s(5)))
        # luneta/mira
        a = math.radians(-50)
        d.line([(s(ox), s(oy)), (s(ox + math.cos(a) * (r - 20)), s(oy + math.sin(a) * (r - 20)))], fill=WHITE, width=int(s(10)))
        for (x, y) in [(640, 250), (740, 300), (560, 330)]:
            star(d, s(x), s(y), s(18), (255, 255, 240))
        k2 = ease_back((u - 0.35) / 0.3)
        if k2 > 0: pill(d, 860, 440, 240, 100, "1795", 66, k=k2)
        k3 = ease_back((u - 0.55) / 0.3)
        if k3 > 0:
            pill(d, 860, 560, 240, 100, "1922", 66, bg=RED, fg=WHITE, k=k3)
        paste_crow(img, s(900), s(880) + bob, s(220), gt, angle=tilt * 0.5, flip=True)
    elif kind == "aster":
        night(d)
        sun(d, 540, 500, 60, gt, col=(255, 200, 70))
        d.ellipse((s(140), s(360), s(980), s(640)), outline=(200, 190, 255, 130), width=int(s(5)))
        for kk in range(40):
            b = kk * 2 * math.pi / 40
            px, py = 560 + 420 * math.cos(b), 500 + 140 * math.sin(b)
            d.ellipse((s(px - 4), s(py - 4), s(px + 4), s(py + 4)), fill=(230, 220, 200, 140))
        a = gt * 0.8
        rx, ry = 560 + 420 * math.cos(a), 500 + 140 * math.sin(a)
        rock(d, rx, ry, 55, gt, rot=gt * 0.6)
        k = ease_back((u - 0.25) / 0.3)
        if k > 0: pill(d, 540, 260, 460, 110, "2003 EH1", 70, k=k)
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0: pill(d, 540, 760, 520, 100, "COMETA EXTINTO?", 54, bg=(245, 240, 255), k=k2)
        paste_crow(img, s(180), s(880) + bob, s(230), gt, angle=tilt * 0.5)
    elif kind == "fogo":
        night(d)
        d.rectangle((s(40), s(720), s(1040), s(1000)), fill=(60, 110, 200, 110))
        d.rectangle((s(40), s(860), s(1040), s(1000)), fill=(20, 12, 45))
        p = (gt * 0.45) % 1
        mx, my = 120 + 820 * p, 200 + 540 * p
        meteor(d, mx, my, math.degrees(math.atan2(540, 820)), 420 * (0.4 + p), a=1.0, w=16 + 18 * p)
        gr = 40 + 30 * p + 6 * math.sin(gt * 20)
        d.ellipse((s(mx - gr * 1.6), s(my - gr * 1.6), s(mx + gr * 1.6), s(my + gr * 1.6)), fill=(255, 160, 60, 90))
        d.ellipse((s(mx - gr), s(my - gr), s(mx + gr), s(my + gr)), fill=(255, 235, 160, 240))
        k = ease_back((u - 0.2) / 0.3)
        if k > 0: pill(d, 640, 300, 420, 120, "41 km/s", 86, k=k)
        k2 = ease_back((u - 0.45) / 0.3)
        if k2 > 0: pill(d, 360, 650, 480, 100, "BOLA DE FOGO", 60, bg=RED, fg=WHITE, k=k2)
        paste_crow(img, s(200), s(870) + bob, s(260), gt, angle=tilt * 0.5)
    return img.resize((W, LH), Image.LANCZOS)
L.illustration = C.illustration = E.illustration = G.illustration = illustration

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
