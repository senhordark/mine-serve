"""Rastreador do Papai Noel (NORAD Tracks Santa) — 23/12/2026, véspera da véspera de Natal. Baseado em make_renas.py.
Fontes: AP (abc7.com e cpr.org, 12/2025), The Gazette (Colorado Springs, 12/2025), Fox/LiveNOW (14/12/2026),
Wikipedia (NORAD Tracks Santa)."""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
import make_renas as R
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext
from make_renas import s, pill, reindeer, flakes

RED = (235, 60, 60); DARKT = (40, 30, 70); GREEN = (60, 180, 110)
RADAR = (60, 230, 140); NAVY = (25, 35, 80); SKIN = (240, 200, 165); GREY = (170, 180, 200)

SCENES = [
    dict(kind="hook", dur=4.0, label="NATAL EM ALTA", title="O radar que segue o Papai Noel!",
         body="Milhões acompanham o trenó na véspera de Natal."),
    dict(kind="ligacao", dur=5.0, label="FATO 01 / 06", title="Tudo começou com um engano",
         body="Em 1955, uma criança ligou atrás do Papai Noel e caiu na central de defesa aérea dos EUA."),
    dict(kind="coronel", dur=5.0, label="FATO 02 / 06", title="O coronel entrou na brincadeira",
         body="O coronel Harry Shoup não quis decepcionar a criança e mandou “rastrear” o trenó."),
    dict(kind="norad", dur=5.0, label="FATO 03 / 06", title="Desde 1958 com o NORAD",
         body="O comando de defesa aérea dos EUA e do Canadá assumiu a missão e nunca parou."),
    dict(kind="voluntarios", dur=5.0, label="FATO 04 / 06", title="Mais de 1.000 voluntários",
         body="Eles atendem as ligações das crianças na véspera de Natal: 1-877-HI-NORAD."),
    dict(kind="ligacoes", dur=5.0, label="FATO 05 / 06", title="≈ 380 mil ligações",
         body="Foi o total de chamadas em 2024, segundo a agência AP."),
    dict(kind="cacas", dur=5.0, label="FATO 06 / 06", title="Radar, satélite e caças",
         body="Na brincadeira, caças “escoltam” o trenó do Papai Noel."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual curiosidade te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = R.SCENES = SCENES


def night(d, gt, top=110, bot=1000):
    for i in range(12):
        y0 = top + i * (bot - top) / 12
        c = tuple(int(a + (b - a) * i / 11) for a, b in zip((15, 20, 60), (55, 45, 120)))
        d.rectangle((s(40), s(y0), s(1040), s(y0 + (bot - top) / 12 + 1)), fill=c + (200,))
    for i in range(22):
        x = 60 + (i * 173) % 960; y = top + 20 + (i * 97) % (bot - top - 200)
        r = 3 + (i % 3) * 2 + math.sin(gt * 3 + i)
        d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=(255, 255, 255, 200))


def santa(d, x, y, sc=1.0):
    """Papai Noel genérico (folclórico) sentado no trenó."""
    d.rounded_rectangle((s(x - 40 * sc), s(y - 90 * sc), s(x + 40 * sc), s(y)), radius=s(25 * sc), fill=RED)
    d.ellipse((s(x - 28 * sc), s(y - 140 * sc), s(x + 28 * sc), s(y - 85 * sc)), fill=SKIN)
    d.polygon([(s(x - 30 * sc), s(y - 105 * sc)), (s(x + 30 * sc), s(y - 105 * sc)), (s(x), s(y - 55 * sc))], fill=WHITE)
    d.polygon([(s(x - 30 * sc), s(y - 128 * sc)), (s(x + 30 * sc), s(y - 128 * sc)), (s(x + 45 * sc), s(y - 175 * sc))], fill=RED)
    d.ellipse((s(x + 37 * sc), s(y - 185 * sc), s(x + 55 * sc), s(y - 167 * sc)), fill=WHITE)
    d.rounded_rectangle((s(x - 33 * sc), s(y - 135 * sc), s(x + 33 * sc), s(y - 122 * sc)), radius=s(6 * sc), fill=WHITE)


def sleigh(d, x, y, sc, gt, deer=True):
    """Trenó voando para a direita, puxado por 2 renas. (x, y) = centro do trenó."""
    if deer:
        for k in range(2):
            rx = x + (230 + k * 230) * sc
            d.line([(s(x + 70 * sc), s(y - 30 * sc)), (s(rx - 60 * sc), s(y - 60 * sc))], fill=(230, 200, 120), width=int(s(4)))
            reindeer(d, rx, y - 70 * sc, sc * 0.55, gt + k, walk=True, face=1)
    santa(d, x - 20 * sc, y - 40 * sc, sc * 0.9)
    d.polygon([(s(x - 110 * sc), s(y - 70 * sc)), (s(x + 80 * sc), s(y - 70 * sc)), (s(x + 60 * sc), s(y + 10 * sc)),
               (s(x - 100 * sc), s(y + 10 * sc))], fill=(200, 40, 50))
    d.rounded_rectangle((s(x - 110 * sc), s(y - 75 * sc), s(x + 85 * sc), s(y - 60 * sc)), radius=s(6), fill=YELLOW)
    d.line([(s(x - 120 * sc), s(y + 35 * sc)), (s(x + 90 * sc), s(y + 35 * sc))], fill=YELLOW, width=int(s(8 * sc)))
    d.arc((s(x + 60 * sc), s(y - 5 * sc), s(x + 120 * sc), s(y + 40 * sc)), 270, 90, fill=YELLOW, width=int(s(8 * sc)))
    for lx in (-60, 40):
        d.line([(s(x + lx * sc), s(y + 10 * sc)), (s(x + lx * sc), s(y + 35 * sc))], fill=YELLOW, width=int(s(6 * sc)))
    d.rounded_rectangle((s(x - 90 * sc), s(y - 120 * sc), s(x - 40 * sc), s(y - 70 * sc)), radius=s(8), fill=GREEN)  # saco/presente


def radar(d, cx, cy, r, gt, blip=None):
    d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), fill=(10, 40, 30, 230), outline=RADAR, width=int(s(5)))
    for k in (0.33, 0.66):
        d.ellipse((s(cx - r * k), s(cy - r * k), s(cx + r * k), s(cy + r * k)), outline=RADAR + (120,), width=int(s(3)))
    d.line([(s(cx - r), s(cy)), (s(cx + r), s(cy))], fill=RADAR + (90,), width=int(s(2)))
    d.line([(s(cx), s(cy - r)), (s(cx), s(cy + r))], fill=RADAR + (90,), width=int(s(2)))
    a = gt * 2.2
    for j in range(14):
        aa = a - j * 0.06
        d.polygon([(s(cx), s(cy)), (s(cx + r * math.cos(aa)), s(cy + r * math.sin(aa))),
                   (s(cx + r * math.cos(aa - 0.06)), s(cy + r * math.sin(aa - 0.06)))], fill=RADAR + (max(0, 150 - j * 11),))
    if blip:
        bx, by = blip; pr = 14 + 6 * math.sin(gt * 6)
        d.ellipse((s(bx - pr), s(by - pr), s(bx + pr), s(by + pr)), fill=RED)


def phone(d, x, y, sc, gt, ring=True):
    sh = math.sin(gt * 30) * 6 * sc if ring else 0
    x += sh
    d.rounded_rectangle((s(x - 110 * sc), s(y - 40 * sc), s(x + 110 * sc), s(y + 80 * sc)), radius=s(30 * sc), fill=(30, 30, 40))
    d.rounded_rectangle((s(x - 140 * sc), s(y - 95 * sc), s(x + 140 * sc), s(y - 45 * sc)), radius=s(25 * sc), fill=(30, 30, 40))
    d.ellipse((s(x - 50 * sc), s(y - 15 * sc), s(x + 50 * sc), s(y + 75 * sc)), fill=(230, 230, 230))
    d.ellipse((s(x - 15 * sc), s(y + 15 * sc), s(x + 15 * sc), s(y + 45 * sc)), fill=(30, 30, 40))
    if ring:
        for k in range(3):
            rr = (60 + k * 30) * sc
            d.arc((s(x - 140 * sc - rr), s(y - 100 * sc - rr), s(x - 140 * sc + rr), s(y - 100 * sc + rr)), 200, 250, fill=YELLOW, width=int(s(6)))
            d.arc((s(x + 140 * sc - rr), s(y - 100 * sc - rr), s(x + 140 * sc + rr), s(y - 100 * sc + rr)), 290, 340, fill=YELLOW, width=int(s(6)))


def headset_person(d, x, y, sc, col, gt):
    bob = math.sin(gt * 4 + x) * 6
    y += bob
    d.rounded_rectangle((s(x - 55 * sc), s(y - 60 * sc), s(x + 55 * sc), s(y + 90 * sc)), radius=s(40 * sc), fill=col)
    d.ellipse((s(x - 40 * sc), s(y - 145 * sc), s(x + 40 * sc), s(y - 65 * sc)), fill=SKIN)
    d.arc((s(x - 48 * sc), s(y - 155 * sc), s(x + 48 * sc), s(y - 70 * sc)), 180, 360, fill=(40, 40, 50), width=int(s(8 * sc)))
    d.ellipse((s(x - 56 * sc), s(y - 120 * sc), s(x - 36 * sc), s(y - 90 * sc)), fill=(40, 40, 50))
    d.line([(s(x - 46 * sc), s(y - 95 * sc)), (s(x - 10 * sc), s(y - 80 * sc))], fill=(40, 40, 50), width=int(s(5 * sc)))


def jet(d, x, y, sc, gt):
    """Avião de caça genérico, apontando para a direita."""
    body = [(x - 150 * sc, y - 10 * sc), (x + 120 * sc, y - 14 * sc), (x + 170 * sc, y), (x + 120 * sc, y + 14 * sc), (x - 150 * sc, y + 12 * sc)]
    d.polygon([(s(a), s(b)) for a, b in body], fill=GREY)
    d.polygon([(s(x - 20 * sc), s(y)), (s(x + 50 * sc), s(y)), (s(x - 60 * sc), s(y + 90 * sc)), (s(x - 90 * sc), s(y + 90 * sc))], fill=(140, 150, 175))
    d.polygon([(s(x - 120 * sc), s(y - 8 * sc)), (s(x - 90 * sc), s(y - 8 * sc)), (s(x - 140 * sc), s(y - 70 * sc)), (s(x - 160 * sc), s(y - 70 * sc))], fill=(140, 150, 175))
    d.ellipse((s(x + 60 * sc), s(y - 30 * sc), s(x + 120 * sc), s(y - 5 * sc)), fill=(120, 200, 255))
    fl = 30 + 10 * math.sin(gt * 20)
    d.polygon([(s(x - 150 * sc), s(y - 8 * sc)), (s(x - 150 * sc), s(y + 10 * sc)), (s(x - (150 + fl) * sc), s(y + sc))], fill=(255, 160, 60))


def satellite(d, x, y, sc, gt):
    d.rounded_rectangle((s(x - 30 * sc), s(y - 30 * sc), s(x + 30 * sc), s(y + 30 * sc)), radius=s(6), fill=YELLOW)
    for k in (-1, 1):
        x0 = x + k * 40 * sc; x1 = x + k * 130 * sc
        d.rectangle((s(min(x0, x1)), s(y - 22 * sc), s(max(x0, x1)), s(y + 22 * sc)), fill=(70, 110, 200))
        for j in range(1, 4):
            xx = x0 + (x1 - x0) * j / 4
            d.line([(s(xx), s(y - 22 * sc)), (s(xx), s(y + 22 * sc))], fill=(180, 200, 255), width=int(s(2)))
    for k in range(3):
        rr = (40 + k * 25 + (gt * 40) % 25) * sc
        d.arc((s(x - rr), s(y + 30 * sc - rr), s(x + rr), s(y + 30 * sc + rr)), 60, 120, fill=WHITE, width=int(s(4)))


def sparkles(d, gt, pts):
    for i, (sx, sy, r) in enumerate(pts):
        kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
        star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))


def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind == "hook":
        night(d, gt)
        radar(d, 760, 720, 230, gt, blip=(760 + 120 * math.cos(gt * 0.5), 720 + 80 * math.sin(gt * 0.5)))
        sx = 150 + 260 * u
        sleigh(d, sx, 380 + 20 * math.sin(gt * 2), 0.75, gt)
        k = ease_back((u - 0.3) / 0.3)
        if k > 0: pill(d, 300, 900, 400, 110, "24 / 12", 70, bg=RED, fg=WHITE, k=k)
        paste_crow(img, s(190), s(690) + bob, s(260), gt, angle=tilt)
        sparkles(d, gt, [(980, 180, 20), (540, 150, 16)])
    elif kind == "ligacao":
        # anúncio de jornal à esquerda, telefone tocando à direita
        k = ease_back((u - 0.02) / 0.3)
        if k > 0:
            d.rounded_rectangle((s(80), s(200), s(80 + 400 * k), s(200 + 520 * k)), radius=s(10), fill=(245, 238, 215))
            if k > 0.7:
                ctext(d, s(280), s(225), "JORNAL", s(54), DARKT)
                for j in range(6):
                    d.rectangle((s(110), s(320 + j * 40), s(450 - (j % 3) * 40), s(334 + j * 40)), fill=(170, 160, 140))
                d.rounded_rectangle((s(110), s(570), s(450), s(690)), radius=s(10), outline=RED, width=int(s(6)))
                ctext(d, s(280), s(590), "Ligue pro", s(38), DARKT)
                ctext(d, s(280), s(632), "Papai Noel!", s(38), RED)
        phone(d, 780, 520, 1.3, gt, ring=u > 0.25)
        k2 = ease_back((u - 0.25) / 0.3)
        if k2 > 0: pill(d, 780, 350, 300, 95, "TRIIIM!", 56, k=k2)
        k3 = ease_back((u - 0.45) / 0.3)
        if k3 > 0: pill(d, 540, 870, 420, 120, "1955", 86, bg=RED, fg=WHITE, k=k3)
        paste_crow(img, s(920), s(950) + bob, s(200), gt, angle=tilt * 0.5, flip=True)
    elif kind == "coronel":
        # oficial com quepe e telefone, balão de fala
        x, y = 330, 820
        d.rounded_rectangle((s(x - 110), s(y - 150), s(x + 110), s(y + 150)), radius=s(70), fill=NAVY)
        for j in range(3): d.rectangle((s(x - 70), s(y - 110 + j * 22), s(x - 30), s(y - 98 + j * 22)), fill=YELLOW)
        d.ellipse((s(x - 75), s(y - 320), s(x + 75), s(y - 160)), fill=SKIN)
        d.ellipse((s(x - 30), s(y - 260), s(x - 14), s(y - 244)), fill=DARKT); d.ellipse((s(x + 14), s(y - 260), s(x + 30), s(y - 244)), fill=DARKT)
        d.arc((s(x - 35), s(y - 240), s(x + 35), s(y - 195)), 20, 160, fill=DARKT, width=int(s(6)))
        d.rounded_rectangle((s(x - 95), s(y - 345), s(x + 95), s(y - 290)), radius=s(20), fill=NAVY)
        d.rectangle((s(x - 100), s(y - 300), s(x + 110), s(y - 280)), fill=(20, 25, 55))
        star(d, s(x), s(y - 320), s(18), YELLOW)
        d.rounded_rectangle((s(x + 60), s(y - 280), s(x + 95), s(y - 180)), radius=s(14), fill=(30, 30, 40))
        k = ease_back((u - 0.15) / 0.3)
        if k > 0:
            bw = 460 * min(1, k)
            d.rounded_rectangle((s(760 - bw / 2), s(240), s(760 + bw / 2), s(420)), radius=s(40), fill=WHITE)
            d.polygon([(s(620), s(410)), (s(680), s(410)), (s(500), s(520))], fill=WHITE)
            if k > 0.6:
                ctext(d, s(760), s(262), "Vou checar", s(54), DARKT)
                ctext(d, s(760), s(330), "o radar!", s(54), DARKT)
        radar(d, 800, 760, 150, gt, blip=(850, 700))
        k2 = ease_back((u - 0.5) / 0.3)
        if k2 > 0: pill(d, 800, 980, 380, 95, "Col. Shoup", 56, k=k2)
    elif kind == "norad":
        d.ellipse((s(290), s(250), s(790), s(750)), fill=(70, 120, 220))
        for (ex, ey, rx, ry) in ((420, 400, 110, 80), (600, 360, 130, 70), (520, 560, 90, 110), (680, 600, 70, 60)):
            d.ellipse((s(ex - rx), s(ey - ry), s(ex + rx), s(ey + ry)), fill=(80, 190, 110))
        d.ellipse((s(290), s(250), s(790), s(750)), outline=WHITE + (160,), width=int(s(6)))
        a = gt * 0.9
        sx_, sy_ = 540 + 300 * math.cos(a), 500 + 120 * math.sin(a)
        d.ellipse((s(240), s(380), s(840), s(620)), outline=YELLOW + (140,), width=int(s(3)))
        d.ellipse((s(sx_ - 16), s(sy_ - 16), s(sx_ + 16), s(sy_ + 16)), fill=RED)
        k = ease_back((u - 0.15) / 0.3)
        if k > 0: pill(d, 300, 860, 300, 100, "EUA", 62, k=k)
        k2 = ease_back((u - 0.3) / 0.3)
        if k2 > 0: pill(d, 780, 860, 340, 100, "CANADÁ", 62, k=k2)
        if u > 0.35: ctext(d, s(540), s(820), "+", s(90), WHITE)
        k3 = ease_back((u - 0.5) / 0.3)
        if k3 > 0: pill(d, 540, 1000, 420, 100, "desde 1958", 60, bg=RED, fg=WHITE, k=k3)
        paste_crow(img, s(160), s(240) + bob, s(170), gt, angle=tilt * 0.5)
    elif kind == "voluntarios":
        d.rounded_rectangle((s(60), s(760), s(1020), s(820)), radius=s(10), fill=(120, 85, 60))
        cols = [(110, 170, 240), (240, 120, 120), (120, 200, 140), (250, 190, 90), (180, 140, 230)]
        for j in range(5):
            if u > j * 0.08:
                headset_person(d, 150 + j * 195, 690, 0.95, cols[j], gt)
        for j in range(5):
            x = 150 + j * 195
            d.rounded_rectangle((s(x - 50), s(735), s(x + 50), s(765)), radius=s(6), fill=(30, 30, 40))
        k = ease_back((u - 0.4) / 0.3)
        if k > 0: pill(d, 540, 300, 460, 130, "+ de 1.000", 84, bg=RED, fg=WHITE, k=k)
        k2 = ease_back((u - 0.55) / 0.3)
        if k2 > 0: pill(d, 540, 960, 500, 90, "EUA + Canadá", 54, k=k2)
        paste_crow(img, s(930), s(260) + bob, s(150), gt, angle=tilt * 0.5, flip=True)
    elif kind == "ligacoes":
        for j in range(8):
            px = 140 + (j % 4) * 265; py = 330 + (j // 4) * 230
            if u > j * 0.05: phone(d, px, py, 0.55, gt + j, ring=True)
        n = int(380000 * ease_out(min(1, u / 0.6)))
        txt = f"{n:,}".replace(",", ".")
        d.rounded_rectangle((s(190), s(780), s(890), s(940)), radius=s(40), fill=WHITE)
        ctext(d, s(540), s(800), txt, s(100), RED)
        k = ease_back((u - 0.6) / 0.3)
        if k > 0: pill(d, 540, 1020, 380, 90, "em 2024", 56, k=k)
        paste_crow(img, s(150), s(1000) + bob, s(150), gt, angle=tilt * 0.5)
    elif kind == "cacas":
        night(d, gt)
        satellite(d, 820, 220, 1.0, gt)
        radar(d, 220, 860, 120, gt, blip=(260, 820))
        sx = 300 + 120 * u
        sleigh(d, sx, 560 + 15 * math.sin(gt * 2), 0.6, gt)
        jet(d, sx + 80, 760 + 10 * math.sin(gt * 2.5), 0.9, gt)
        k = ease_back((u - 0.4) / 0.3)
        if k > 0: pill(d, 760, 950, 420, 95, "“escolta”", 58, bg=RED, fg=WHITE, k=k)
        paste_crow(img, s(170), s(250) + bob, s(200), gt, angle=tilt * 0.5)
    elif kind == "outro":
        night(d, gt)
        flakes(d, gt, n=18)
        sleigh(d, 330, 520 + 15 * math.sin(gt * 2), 0.6, gt)
        paste_crow(img, s(820), s(720) + bob, s(300), gt, angle=tilt, flip=True)
        sparkles(d, gt, [(150, 200, 22), (960, 260, 18), (540, 110, 16)])
    return img.resize((W, LH), Image.LANCZOS)
L.illustration = C.illustration = E.illustration = R.illustration = illustration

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
