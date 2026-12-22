"""Chuva de meteoros Úrsidas (pico 22/12/2026) — baseado em make_geminidas.py (mesmo corvo, fundo roxo).
Fontes: Star Walk (pt), IGN Espanha, Diario de Avisos (19/12/2026), Space.com/Yahoo (Joe Rao)."""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
import make_geminidas as G
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, sun, lerp
from make_geminidas import s, pill, meteor, shower, night, comet, NIGHT, DARKT, RED, ORANGE

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="Úrsidas: pico hoje!",
         body="A última chuva de meteoros do ano chega ao auge nesta terça, 22."),
    dict(kind="pico", dur=5.0, label="FATO 01 / 06", title="De 17 a 26 de dezembro",
         body="O pico é hoje, 22 de dezembro: um presente de Natal do céu."),
    dict(kind="ursa", dur=5.0, label="FATO 02 / 06", title="Nome da Ursa Menor",
         body="Os meteoros parecem sair dela, perto da estrela laranja Kochab."),
    dict(kind="cometa", dur=5.0, label="FATO 03 / 06", title="Poeira de cometa",
         body="Vem do cometa 8P/Tuttle, que dá a volta no Sol a cada 13,6 anos."),
    dict(kind="veloc", dur=5.0, label="FATO 04 / 06", title="Mais de 100 mil km/h",
         body="Cerca de 33 km por segundo: o grão esquenta e vira um risco de luz."),
    dict(kind="taxa", dur=5.0, label="FATO 05 / 06", title="10 por hora... ou 100!",
         body="Num ano comum, uns 10 meteoros por hora. Em explosões raras, perto de 100."),
    dict(kind="brasil", dur=5.0, label="FATO 06 / 06", title="Difícil de ver no Brasil",
         body="Ao sul de 14° S o ponto de origem nem nasce. E a Lua quase cheia atrapalha."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual curiosidade te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = G.SCENES = SCENES

# Ursa Menor estilizada (pontos em coordenadas da ilustração)
UMI = [(300, 280), (380, 330), (450, 370), (520, 420), (600, 400), (640, 480), (560, 510)]
UMI_LINES = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 3)]

def sky_ground(d):
    d.polygon([(s(40), s(880)), (s(320), s(800)), (s(640), s(860)), (s(1040), s(780)), (s(1040), s(960)),
               (s(1000), s(1000)), (s(80), s(1000)), (s(40), s(960))], fill=(20, 12, 45))

def bigmoon(d, cx, cy, r):
    d.ellipse((s(cx - r * 1.5), s(cy - r * 1.5), s(cx + r * 1.5), s(cy + r * 1.5)), fill=(255, 250, 220, 50))
    d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), fill=(250, 244, 225))
    d.ellipse((s(cx + r * 0.55), s(cy - r), s(cx + r * 1.15), s(cy + r)), fill=NIGHT + (160,))
    for (mx, my, mr) in [(-0.3, -0.2, 0.18), (0.1, 0.3, 0.14), (-0.2, 0.45, 0.1)]:
        d.ellipse((s(cx + (mx - mr) * r), s(cy + (my - mr) * r), s(cx + (mx + mr) * r), s(cy + (my + mr) * r)), fill=(225, 218, 200))

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        night(d)
        shower(d, gt, 620, 280, n=12, speed=0.7)
        sky_ground(d)
        # gorrinho de Natal na lateral: presente embrulhado
        gx, gy = 840, 830
        d.rectangle((s(gx - 90), s(gy - 80), s(gx + 90), s(gy + 70)), fill=RED)
        d.rectangle((s(gx - 15), s(gy - 80), s(gx + 15), s(gy + 70)), fill=YELLOW)
        d.rectangle((s(gx - 90), s(gy - 15), s(gx + 90), s(gy + 15)), fill=YELLOW)
        d.ellipse((s(gx - 50), s(gy - 120), s(gx), s(gy - 75)), outline=YELLOW, width=int(s(12)))
        d.ellipse((s(gx), s(gy - 120), s(gx + 50), s(gy - 75)), outline=YELLOW, width=int(s(12)))
        paste_crow(img, s(320), s(700) + bob, s(540), gt, angle=tilt)
    elif kind == "pico":
        night(d)
        shower(d, gt, 560, 220, n=10, speed=0.8)
        d.rectangle((s(40), s(800), s(1040), s(1000)), fill=(20, 12, 45))
        k = ease_back((u - 0.05) / 0.3)
        if k > 0:
            cw, ch = 440 * k, 330 * k; cx, cy = 540, 470
            d.rounded_rectangle((s(cx - cw / 2), s(cy - ch / 2), s(cx + cw / 2), s(cy + ch / 2)), radius=s(30 * k), fill=(255, 255, 255))
            d.rounded_rectangle((s(cx - cw / 2), s(cy - ch / 2), s(cx + cw / 2), s(cy - ch / 2 + 85 * k)), radius=s(30 * k), fill=RED)
            if k > 0.6:
                ctext(d, s(cx), s(cy - ch / 2 + 12 * k), "DEZEMBRO", s(50 * k), WHITE)
                ctext(d, s(cx), s(cy - 55 * k), "17 → 26", s(110 * k), DARKT)
        k2 = ease_back((u - 0.4) / 0.3)
        if k2 > 0: pill(d, 540, 730, 440, 110, "PICO: DIA 22", 64, k=k2)
        paste_crow(img, s(880), s(850) + bob, s(260), gt, angle=tilt * 0.5, flip=True)
    elif kind == "ursa":
        night(d)
        k = ease_out(min(1, u / 0.6))
        nl = int(len(UMI_LINES) * k + 0.999)
        for a, b in UMI_LINES[:nl]:
            d.line([(s(UMI[a][0]), s(UMI[a][1])), (s(UMI[b][0]), s(UMI[b][1]))], fill=(200, 190, 255, 160), width=int(s(5)))
        for i, (x, y) in enumerate(UMI):
            r = 13 if i in (0, 4) else 9
            col = (255, 170, 80) if i == 4 else (255, 255, 240)
            d.ellipse((s(x - r * 2), s(y - r * 2), s(x + r * 2), s(y + r * 2)), fill=col + (60,))
            d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=col)
        # meteoros saindo de perto da estrela laranja
        shower(d, gt, 600, 400, n=10, speed=0.9, spread=0.9)
        k2 = ease_back((u - 0.35) / 0.3)
        if k2 > 0: pill(d, 540, 680, 460, 110, "URSA MENOR", 66, k=k2)
        k3 = ease_back((u - 0.55) / 0.3)
        if k3 > 0: pill(d, 800, 260, 300, 90, "KOCHAB", 54, bg=ORANGE, fg=DARKT, k=k3)
        paste_crow(img, s(220), s(860) + bob, s(280), gt, angle=tilt * 0.5)
    elif kind == "cometa":
        night(d)
        sun(d, 540, 470, 70, gt, col=(255, 200, 70))
        # órbita alongada
        d.ellipse((s(200), s(330), s(980), s(610)), outline=(200, 190, 255, 130), width=int(s(5)))
        a = gt * 0.9
        cx, cy = 590 + 390 * math.cos(a), 470 + 140 * math.sin(a)
        d.ellipse((s(cx - 26), s(cy - 26), s(cx + 26), s(cy + 26)), fill=(210, 240, 255))
        tx, ty = cx - 540, cy - 470; n = math.hypot(tx, ty) or 1
        for kk in range(8):
            f = (kk + 1) / 8
            px, py = cx + tx / n * 160 * f, cy + ty / n * 160 * f
            rr = 22 * (1 - f) + 4
            d.ellipse((s(px - rr), s(py - rr), s(px + rr), s(py + rr)), fill=(150, 220, 255, int(150 * (1 - f))))
        # rastro de poeira na órbita
        for kk in range(40):
            b = kk * 2 * math.pi / 40
            px, py = 590 + 390 * math.cos(b), 470 + 140 * math.sin(b)
            d.ellipse((s(px - 4), s(py - 4), s(px + 4), s(py + 4)), fill=(230, 220, 200, 140))
        k = ease_back((u - 0.25) / 0.3)
        if k > 0: pill(d, 540, 760, 480, 115, "13,6 ANOS", 72, k=k)
        k2 = ease_back((u - 0.45) / 0.3)
        if k2 > 0: pill(d, 540, 250, 560, 95, "COMETA 8P/TUTTLE", 46, bg=(245, 240, 255), k=k2)
        paste_crow(img, s(880), s(880) + bob, s(240), gt, angle=tilt * 0.5, flip=True)
    elif kind == "veloc":
        night(d)
        # atmosfera: faixa azul no fundo
        d.rectangle((s(40), s(720), s(1040), s(1000)), fill=(60, 110, 200, 120))
        d.rectangle((s(40), s(860), s(1040), s(1000)), fill=(20, 12, 45))
        p = (gt * 0.5) % 1
        mx, my = 100 + 900 * p, 220 + 560 * p
        meteor(d, mx, my, math.degrees(math.atan2(560, 900)), 380 * (0.4 + p), a=1.0, w=10 + 14 * p)
        if my > 650:
            gr = 28 + 8 * math.sin(gt * 20)
            d.ellipse((s(mx - gr), s(my - gr), s(mx + gr), s(my + gr)), fill=(255, 235, 160, 235))
        k = ease_back((u - 0.2) / 0.3)
        if k > 0: pill(d, 560, 300, 460, 120, "~33 km/s", 86, k=k)
        k2 = ease_back((u - 0.45) / 0.3)
        if k2 > 0: pill(d, 760, 620, 440, 100, "+100 mil km/h", 60, bg=RED, fg=WHITE, k=k2)
        paste_crow(img, s(200), s(870) + bob, s(260), gt, angle=tilt * 0.5)
    elif kind == "taxa":
        night(d)
        boom = u > 0.5
        shower(d, gt, 540, 160, n=24 if boom else 6, speed=1.2 if boom else 0.6, spread=1.3)
        cnt = int(10 * ease_out(min(1, u / 0.3))) if not boom else int(10 + 90 * ease_out(min(1, (u - 0.5) / 0.35)))
        d.rounded_rectangle((s(250), s(360), s(830), s(640)), radius=s(40), fill=(255, 255, 255, 235))
        ctext(d, s(540), s(370), str(cnt), s(180), RED if boom else DARKT)
        ctext(d, s(540), s(575), "meteoros / hora", s(44), (110, 90, 160))
        if boom:
            k = ease_back((u - 0.55) / 0.3)
            if k > 0: pill(d, 540, 730, 540, 100, "EXPLOSÃO RARA", 56, bg=RED, fg=WHITE, k=k)
        paste_crow(img, s(860), s(870) + bob, s(260), gt, angle=tilt * 0.5, flip=True)
    elif kind == "brasil":
        night(d)
        bigmoon(d, 830, 300, 110)
        # horizonte + linha 14°S
        br = [(300, 420), (400, 390), (470, 410), (520, 380), (580, 420), (640, 440), (700, 480), (790, 510), (840, 560),
              (820, 620), (760, 690), (720, 770), (660, 850), (600, 890), (540, 960), (500, 990), (470, 930), (440, 860),
              (470, 800), (420, 750), (380, 690), (330, 660), (260, 630), (230, 570), (280, 540), (270, 480)]
        ly = 700
        d.polygon([(s(x), s(min(y, ly))) for x, y in br], fill=(80, 190, 120, 230))
        d.polygon([(s(x), s(max(y, ly))) for x, y in br], fill=(70, 95, 110, 230))
        d.line([(s(160), s(ly)), (s(920), s(ly))], fill=(255, 255, 255, 230), width=int(s(6)))
        k = ease_back((u - 0.15) / 0.3)
        if k > 0: pill(d, 280, ly - 50, 230, 80, "14° S", 50, k=k)
        k2 = ease_back((u - 0.4) / 0.3)
        if k2 > 0:
            d.ellipse((s(500), s(760), s(620), s(880)), outline=RED, width=int(s(14)))
            d.line([(s(518), s(778)), (s(602), s(862))], fill=RED, width=int(s(14)))
        k3 = ease_back((u - 0.55) / 0.3)
        if k3 > 0: pill(d, 830, 470, 340, 90, "LUA ~97%", 52, bg=(245, 240, 255), k=k3)
        paste_crow(img, s(180), s(860) + bob, s(240), gt, angle=tilt * 0.5)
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
