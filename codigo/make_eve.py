"""Carro voador brasileiro (eVTOL da Eve/Embraer) faz a 1ª transição completa (27/12/2026)
— baseado em make_fogos.py (mesmo corvo, fundo roxo, 6 fatos). Voz ElevenLabs.
Aeronave desenhada de forma genérica (sem logo/marca)."""
import math, sys, os, random
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
import make_luzes as Z
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp, cloud
from make_luzes import pill, box, DARKT

SKY, SKY2 = (90, 150, 235), (170, 205, 250)
BODY = (240, 242, 250); BODY2 = (200, 205, 225); GLASS = (40, 70, 130); ACC = (70, 200, 160)
GROUND = (90, 170, 90); GROUND2 = (60, 130, 70); GREY = (120, 120, 150); RED = (255, 90, 90)
GREEN = (90, 220, 120); NIGHT = (35, 30, 80); NIGHT2 = (70, 50, 130)

SCENES = [
    dict(kind="hook", dur=4.0, label="TODO MUNDO TÁ FALANDO", title="Carro voador brasileiro: 6 fatos!",
         body="O protótipo elétrico da Eve, da Embraer, acabou de bater um marco."),
    dict(kind="transicao", dur=5.0, label="FATO 01 / 06", title="Sobe reto e voa com asas",
         body="Decolou na vertical e depois voou apoiado nas asas: a transição."),
    dict(kind="velocidade", dur=5.0, label="FATO 02 / 06", title="157 km/h no teste",
         body="Em Gavião Peixoto, no interior de São Paulo."),
    dict(kind="rotores", dur=5.0, label="FATO 03 / 06", title="8 rotores + 1 hélice",
         body="Quando as asas assumem, o computador desliga os rotores sozinho."),
    dict(kind="aniversario", dur=5.0, label="FATO 04 / 06", title="Quase 1 ano depois",
         body="O 1º voo, só pairando no ar, foi em 19/12/2025."),
    dict(kind="eletrico", dur=5.0, label="FATO 05 / 06", title="Elétrico e com 4 passageiros",
         body="É a capacidade da versão final do projeto."),
    dict(kind="encomendas", dur=5.0, label="FATO 06 / 06", title="+ de 2.500 aeronaves",
         body="Em encomendas e cartas de intenção. Meta: certificação até o fim de 2028."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual fato te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = Z.SCENES = SCENES

def s(v): return v * S2

def sky(d, gt, ground=True):
    box(d, 40, 120, 1040, 1010, SKY, SKY2)
    for k, (x, y, sc) in enumerate([(220, 260, 1.0), (760, 330, 0.8), (480, 620, 0.7)]):
        xx = 40 + ((x + gt * 25 * (k + 1)) % 1000)
        _cloud(d, xx, y, sc)
    if ground:
        box(d, 40, 900, 1040, 1010, GROUND, GROUND2)

def _cloud(d, cx, cy, sc):
    for dx, dy, r in [(-60, 10, 45), (0, -10, 60), (60, 10, 45), (0, 20, 50)]:
        d.ellipse((s(cx + (dx - r) * sc), s(cy + (dy - r) * sc), s(cx + (dx + r) * sc), s(cy + (dy + r) * sc)), fill=(255, 255, 255, 210))

def rotor_side(d, x, y, w, gt, on, ph=0):
    """rotor visto de lado: disco achatado girando (ou parado)."""
    d.rectangle((s(x - 4), s(y), s(x + 4), s(y + 18)), fill=GREY)
    if on > 0.05:
        a = int(170 * on)
        d.ellipse((s(x - w), s(y - 8), s(x + w), s(y + 8)), fill=(230, 240, 255, a))
        ww = w * abs(math.cos(gt * 25 + ph))
        d.line([(s(x - ww), s(y)), (s(x + ww), s(y))], fill=(60, 60, 80), width=int(s(6)))
    else:
        d.line([(s(x - w * 0.8), s(y)), (s(x + w * 0.8), s(y))], fill=(60, 60, 80), width=int(s(6)))

def aircraft(d, cx, cy, sc, gt, rotors_on=1.0, pusher_on=1.0):
    """eVTOL genérico de perfil, olhando para a direita (asa alta, 4 rotores visíveis, hélice traseira)."""
    def P(x, y): return (s(cx + x * sc), s(cy + y * sc))
    # cauda em V
    d.polygon([P(-260, -10), P(-300, -110), P(-250, -110), P(-200, -10)], fill=BODY2)
    # fuselagem
    d.rounded_rectangle((*P(-280, -40), *P(220, 60)), radius=s(50 * sc), fill=BODY)
    d.ellipse((*P(140, -45), *P(270, 60)), fill=BODY)
    d.polygon([P(150, -35), P(245, -5), P(250, 20), P(150, 20)], fill=GLASS)
    for j in range(3):
        d.rounded_rectangle((*P(-120 + j * 75, -20), *P(-70 + j * 75, 15)), radius=s(10 * sc), fill=GLASS)
    d.rectangle((*P(-280, 30), *P(180, 40)), fill=ACC)
    # trem de pouso
    for x in (-160, 120):
        d.line([P(x, 60), P(x, 85)], fill=GREY, width=int(s(6 * sc)))
        d.line([P(x - 30, 85), P(x + 30, 85)], fill=GREY, width=int(s(6 * sc)))
    # asa alta + barras dos rotores
    d.rounded_rectangle((*P(-60, -62), *P(80, -42)), radius=s(8 * sc), fill=BODY2)
    d.rounded_rectangle((*P(-320, -78), *P(320, -64)), radius=s(7 * sc), fill=(170, 175, 200))
    for j, x in enumerate([-290, -170, 170, 290]):
        rotor_side(d, cx + x * sc, cy - 96 * sc, 62 * sc, gt, rotors_on, ph=j)
        d.line([P(x, -78), P(x, -96)], fill=GREY, width=int(s(5 * sc)))
    # hélice traseira (empurra)
    d.rectangle((*P(-300, -2), *P(-280, 12)), fill=GREY)
    if pusher_on > 0.05:
        d.ellipse((*P(-318, -70), *P(-302, 80)), fill=(230, 240, 255, int(170 * pusher_on)))
        hh = 72 * abs(math.cos(gt * 22))
        d.line([P(-310, 5 - hh), P(-310, 5 + hh)], fill=(60, 60, 80), width=int(s(6 * sc)))
    else:
        d.line([P(-310, -55), P(-310, 65)], fill=(60, 60, 80), width=int(s(6 * sc)))

def aircraft_top(d, cx, cy, sc, gt, rotors_on=1.0, hl=None):
    """vista de cima: fuselagem, asa, 2 barras com 4 rotores cada, hélice traseira."""
    def P(x, y): return (s(cx + x * sc), s(cy + y * sc))
    d.rounded_rectangle((*P(-320, -150), *P(320, -120)), radius=s(10), fill=(170, 175, 200))
    d.rounded_rectangle((*P(-320, 120), *P(320, 150)), radius=s(10), fill=(170, 175, 200))
    d.rounded_rectangle((*P(-60, -330), *P(60, 330)), radius=s(25), fill=BODY2)       # asa
    d.rounded_rectangle((*P(-290, -45), *P(260, 45)), radius=s(45 * sc), fill=BODY)    # fuselagem
    d.ellipse((*P(150, -45), *P(300, 45)), fill=BODY)
    d.ellipse((*P(190, -28), *P(280, 28)), fill=GLASS)
    d.polygon([P(-250, -10), P(-330, -90), P(-300, -90), P(-220, -10)], fill=BODY2)
    d.polygon([P(-250, 10), P(-330, 90), P(-300, 90), P(-220, 10)], fill=BODY2)
    n = 0
    for by in (-135, 135):
        for x in (-280, -160, 160, 280):
            n += 1
            r = 58
            col = (230, 240, 255, int(150 * rotors_on)) if rotors_on > 0.05 else None
            if col: d.ellipse((*P(x - r, by - r), *P(x + r, by + r)), fill=col)
            ang = gt * 18 * rotors_on + n
            for a in (ang, ang + math.pi):
                d.line([P(x, by), P(x + r * math.cos(a), by + r * math.sin(a))], fill=(60, 60, 80), width=int(s(7 * sc)))
            d.ellipse((*P(x - 10, by - 10), *P(x + 10, by + 10)), fill=YELLOW if hl and n <= hl else GREY)
    # hélice traseira
    hh = 70 * abs(math.cos(gt * 20))
    d.ellipse((*P(-320, -75), *P(-300, 75)), fill=(255, 220, 120, 150))
    d.line([P(-310, -hh), P(-310, hh)], fill=(60, 60, 80), width=int(s(7 * sc)))

def gauge(d, cx, cy, R, val, vmax):
    d.pieslice((s(cx - R), s(cy - R), s(cx + R), s(cy + R)), 180, 360, fill=(40, 35, 80))
    d.arc((s(cx - R), s(cy - R), s(cx + R), s(cy + R)), 180, 360, fill=WHITE, width=int(s(10)))
    d.arc((s(cx - R + 30), s(cy - R + 30), s(cx + R - 30), s(cy + R - 30)), 180, 180 + 180 * val / vmax, fill=ACC, width=int(s(30)))
    for k in range(11):
        a = math.pi + math.pi * k / 10
        d.line([(s(cx + (R - 15) * math.cos(a)), s(cy + (R - 15) * math.sin(a))),
                (s(cx + (R - 55) * math.cos(a)), s(cy + (R - 55) * math.sin(a)))], fill=WHITE, width=int(s(6)))
    a = math.pi + math.pi * val / vmax
    d.line([(s(cx), s(cy)), (s(cx + (R - 70) * math.cos(a)), s(cy + (R - 70) * math.sin(a)))], fill=RED, width=int(s(14)))
    d.ellipse((s(cx - 24), s(cy - 24), s(cx + 24), s(cy + 24)), fill=RED)

def calendar(d, cx, cy, w, h, top, big, col=RED):
    d.rounded_rectangle((s(cx - w / 2), s(cy - h / 2), s(cx + w / 2), s(cy + h / 2)), radius=s(24), fill=WHITE)
    d.rounded_rectangle((s(cx - w / 2), s(cy - h / 2), s(cx + w / 2), s(cy - h / 2 + 90)), radius=s(24), fill=col)
    d.rectangle((s(cx - w / 2), s(cy - h / 2 + 60), s(cx + w / 2), s(cy - h / 2 + 90)), fill=col)
    ctext(d, s(cx), s(cy - h / 2 + 18), top, s(46), WHITE)
    ctext(d, s(cx), s(cy - 30), big, s(100), DARKT)
    for x in (-w / 4, w / 4):
        d.rounded_rectangle((s(cx + x - 10), s(cy - h / 2 - 25), s(cx + x + 10), s(cy - h / 2 + 25)), radius=s(8), fill=GREY)

def seat(d, x, y, col):
    d.rounded_rectangle((s(x - 45), s(y - 120), s(x + 45), s(y + 10)), radius=s(22), fill=col)
    d.rounded_rectangle((s(x - 60), s(y), s(x + 60), s(y + 50)), radius=s(18), fill=lerp(col, (0, 0, 0), 0.2))

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    fl = math.sin(gt * 2.2) * 10
    if kind == "hook":
        sky(d, gt)
        aircraft(d, 520, 520 + fl, 1.2, gt, 1.0, 1.0)
        k = ease_back((u - 0.3) / 0.3)
        if k > 0: pill(d, 540, 200, 520, 100, "TESTE INÉDITO", 56, k=k)
        paste_crow(img, s(900), s(850) + bob, s(200), gt, angle=tilt, flip=True)
    elif kind == "transicao":
        sky(d, gt)
        # trajetória: sobe reto e depois segue pra frente
        pts = [(220, 880), (220, 600), (260, 480), (380, 420), (900, 400)]
        d.line([(s(x), s(y)) for x, y in pts], fill=(255, 255, 255, 160), width=int(s(10)), joint="curve")
        uu = min(1, u / 0.85)
        if uu < 0.45:
            t = uu / 0.45; x, y = 220, 860 - 340 * ease_out(t); ron, pon = 1.0, 0.0
        else:
            t = (uu - 0.45) / 0.55; x, y = 220 + 560 * ease_out(t), 520 - 100 * ease_out(t)
            ron = max(0, 1 - t * 2.2); pon = 1.0
        aircraft(d, x, y + fl * 0.5, 0.75, gt, ron, pon)
        k = ease_back((u - 0.1) / 0.3)
        if k > 0: pill(d, 280, 200, 380, 90, "↑ VERTICAL", 48, bg=WHITE, k=k)
        k2 = ease_back((u - 0.55) / 0.3)
        if k2 > 0: pill(d, 760, 200, 380, 90, "ASAS →", 52, k=k2)
        paste_crow(img, s(920), s(830) + bob, s(150), gt, angle=tilt * 0.5, flip=True)
    elif kind == "velocidade":
        box(d, 40, 120, 1040, 1010, NIGHT, NIGHT2)
        v = 157 * ease_out(min(1, u / 0.6))
        gauge(d, 540, 640, 380, v, 200)
        ctext(d, s(540), s(690), f"{int(v)}", s(130), WHITE)
        ctext(d, s(540), s(840), "km/h", s(54), SOFT)
        k = ease_back((u - 0.65) / 0.3)
        if k > 0: pill(d, 540, 200, 460, 100, "157 KM/H", 64, k=k)
        aircraft(d, 300, 940 + fl * 0.4, 0.35, gt, 0.0, 1.0)
        paste_crow(img, s(930), s(900) + bob, s(150), gt, angle=tilt * 0.5, flip=True)
    elif kind == "rotores":
        sky(d, gt, ground=False)
        on = 1.0 if u < 0.55 else max(0, 1 - (u - 0.55) / 0.2)
        hl = int(8 * ease_out(min(1, u / 0.45)))
        aircraft_top(d, 520, 560, 1.15, gt, on, hl)
        k = ease_back((u - 0.15) / 0.3)
        if k > 0: pill(d, 300, 200, 400, 96, "8 ROTORES", 56, k=k)
        k2 = ease_back((u - 0.35) / 0.3)
        if k2 > 0: pill(d, 770, 200, 360, 96, "1 HÉLICE", 56, bg=WHITE, k=k2)
        k3 = ease_back((u - 0.65) / 0.3)
        if k3 > 0: pill(d, 480, 940, 600, 90, "ROTORES: DESLIGADOS", 46, bg=RED, fg=WHITE, k=k3)
        paste_crow(img, s(940), s(900) + bob, s(140), gt, angle=tilt * 0.5, flip=True)
    elif kind == "aniversario":
        box(d, 40, 120, 1040, 1010, NIGHT, NIGHT2)
        k1 = ease_back(u / 0.3)
        if k1 > 0.3: calendar(d, 290, 560, 360, 400, "19 DEZ", "2025", col=GREY)
        k2 = ease_back((u - 0.35) / 0.3)
        if k2 > 0.3: calendar(d, 780, 560, 360, 400, "DEZ", "2026", col=RED)
        a = ease_out(min(1, max(0, (u - 0.25) / 0.3)))
        if a > 0:
            d.line([(s(480), s(560)), (s(480 + 110 * a), s(560))], fill=YELLOW, width=int(s(14)))
            if a > 0.9: d.polygon([(s(600), s(560)), (s(570), s(535)), (s(570), s(585))], fill=YELLOW)
        ctext(d, s(290), s(790), "1º voo pairado", s(40), WHITE)
        if k2 > 0.3: ctext(d, s(780), s(790), "transição completa", s(40), WHITE)
        k = ease_back((u - 0.6) / 0.3)
        if k > 0: pill(d, 540, 210, 460, 100, "~1 ANO", 64, k=k)
        aircraft(d, 400, 930 + fl * 0.4, 0.33, gt, 1.0, 0.0)
        paste_crow(img, s(940), s(900) + bob, s(140), gt, angle=tilt * 0.5, flip=True)
    elif kind == "eletrico":
        box(d, 40, 120, 1040, 1010, NIGHT, NIGHT2)
        # bateria carregando
        bx, by = 300, 450
        d.rounded_rectangle((s(bx - 170), s(by - 90), s(bx + 170), s(by + 90)), radius=s(24), outline=WHITE, width=int(s(12)))
        d.rounded_rectangle((s(bx + 170), s(by - 35), s(bx + 200), s(by + 35)), radius=s(8), fill=WHITE)
        lvl = (gt * 0.5) % 1
        for j in range(4):
            if lvl * 4.5 > j:
                d.rounded_rectangle((s(bx - 145 + j * 74), s(by - 65), s(bx - 85 + j * 74), s(by + 65)), radius=s(10), fill=GREEN)
        d.polygon([(s(bx + 10), s(by - 80)), (s(bx - 40), s(by + 10)), (s(bx), s(by + 10)), (s(bx - 15), s(by + 80)),
                   (s(bx + 45), s(by - 15)), (s(bx + 5), s(by - 15))], fill=YELLOW)
        # 4 assentos
        for j in range(4):
            kk = ease_back((u - 0.2 - j * 0.1) / 0.25)
            if kk > 0.3:
                seat(d, 230 + j * 170, 860, [ACC, YELLOW, (255, 120, 200), (120, 170, 255)][j])
        k = ease_back((u - 0.25) / 0.3)
        if k > 0: pill(d, 760, 450, 380, 96, "ELÉTRICO", 54, k=k)
        k2 = ease_back((u - 0.65) / 0.3)
        if k2 > 0: pill(d, 540, 210, 560, 100, "4 PASSAGEIROS", 58, bg=WHITE, k=k2)
        paste_crow(img, s(960), s(700) + bob, s(130), gt, angle=tilt * 0.5, flip=True)
    elif kind == "encomendas":
        sky(d, gt)
        rnd = random.Random(3)
        n = int(20 * ease_out(min(1, u / 0.6)))
        for i in range(n):
            x = 170 + (i % 4) * 230 + (i // 4 % 2) * 60; y = 350 + (i // 4) * 110
            aircraft(d, x, y + math.sin(gt * 3 + i) * 5, 0.26, gt, 1.0, 1.0)
        k = ease_back((u - 0.3) / 0.3)
        if k > 0: pill(d, 540, 200, 520, 110, "+ 2.500", 72, k=k)
        k2 = ease_back((u - 0.6) / 0.3)
        if k2 > 0: pill(d, 420, 940, 520, 90, "META: 2028", 50, bg=WHITE, k=k2)
        paste_crow(img, s(920), s(860) + bob, s(150), gt, angle=tilt * 0.5, flip=True)
    elif kind == "outro":
        sky(d, gt)
        aircraft(d, 420, 420 + fl, 0.8, gt, 0.0, 1.0)
        paste_crow(img, s(800), s(720) + bob, s(280), gt, angle=tilt, flip=True)
    return img.resize((W, LH), Image.LANCZOS)
L.illustration = C.illustration = E.illustration = Z.illustration = illustration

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
