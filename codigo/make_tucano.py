"""Filhote de tucano viralizou (09/12/2026) — baseado em make_arara.py (mesmo corvo, fundo roxo, 6 curiosidades)."""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, star, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, sun, lerp

RED = (240, 80, 70); GREEN = (70, 170, 90); DGREEN = (40, 120, 70); BROWN = (150, 98, 60)
DARKT = (40, 30, 70); BLACK = (28, 26, 36); ORANGE = (255, 140, 30); ORANGE2 = (240, 100, 20)
EYEB = (70, 140, 230); PINK = (245, 170, 170)

SCENES = [
    dict(kind="hook", dur=4.0, label="EM ALTA", title="Filhote de tucano viralizou! 6 curiosidades",
         body="Todo mundo tá falando dele. Bora conhecer o tucano?"),
    dict(kind="maior", dur=5.0, label="FATO 01 / 06", title="O maior de todos os tucanos",
         body="O tucano-toco tem cerca de 60 cm, e o bico é quase 1/3 disso!"),
    dict(kind="leve", dur=5.0, label="FATO 02 / 06", title="Bico enorme... e levinho",
         body="Por dentro é uma espuma de osso cheia de ar, coberta de queratina."),
    dict(kind="calor", dur=5.0, label="FATO 03 / 06", title="Um bico ar-condicionado",
         body="No calor, ele manda mais sangue pro bico e solta o calor do corpo."),
    dict(kind="dorme", dur=5.0, label="FATO 04 / 06", title="Dorme virando uma bola",
         body="Bico deitado nas costas e rabo dobrado por cima: bola de penas!"),
    dict(kind="frutas", dur=5.0, label="FATO 05 / 06", title="Jardineiro da floresta",
         body="Come muitas frutas e espalha as sementes. Às vezes, come ovos de outras aves."),
    dict(kind="filhote", dur=5.0, label="FATO 06 / 06", title="O filhote nasce peladinho",
         body="Olhos fechados, sem penas, escondido no oco de uma árvore."),
    dict(kind="outro", dur=4.5, label="E AÍ?", title="Qual curiosidade te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!"),
]
L.SCENES = C.SCENES = E.SCENES = SCENES

def s(v): return v * S2

def P(cx, cy, sc, fl, x, y):
    return (s(cx + (-x if fl else x) * sc), s(cy + y * sc))

def toucan(d, cx, cy, sc, gt, flip=False, eye=True, feathers=True):
    """Tucano-toco de perfil. (0,0) = centro do corpo; olhando para a direita (flip = esquerda)."""
    p = lambda x, y: P(cx, cy, sc, flip, x, y)
    def ell(x0, y0, x1, y1, col):
        a, b = p(x0, y0), p(x1, y1)
        d.ellipse((min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1])), fill=col)
    if feathers:
        sw = math.sin(gt * 1.6) * 4
        d.polygon([p(-50, 50), p(-20, 80), p(-70 + sw, 230), p(-105 + sw, 220)], fill=BLACK)  # cauda
        ell(-70, -90, 65, 100, BLACK)                                                     # corpo
        ell(-10, -120, 62, 10, WHITE)                                                     # peito branco
        d.polygon([p(10, 80), p(40, 95), p(-20, 105)], fill=(220, 40, 40))                # vermelho sob a cauda
        ell(-20, -175, 80, -75, BLACK)                                                    # cabeça
        ell(25, -150, 80, -85, WHITE)                                                     # bochecha
    else:
        ell(-60, -80, 60, 90, PINK); ell(-20, -165, 70, -70, PINK)
    # olho
    ell(30, -148, 62, -116, EYEB if feathers else (220, 140, 140))
    if eye: ell(38, -140, 54, -124, (15, 15, 20))
    else: d.line([p(38, -132), p(54, -132)], fill=(90, 40, 40), width=int(s(4 * sc)))
    # bico grande laranja com ponta preta
    bl = 1.0 if feathers else 0.45
    d.polygon([p(70, -150), p(70 + 230 * bl, -118 - 10 * bl), p(70 + 250 * bl, -100), p(70 + 200 * bl, -95), p(72, -92)], fill=ORANGE)
    d.polygon([p(72, -110), p(70 + 200 * bl, -100), p(70 + 250 * bl, -100), p(70 + 200 * bl, -95), p(72, -92)], fill=ORANGE2)
    d.polygon([p(70 + 205 * bl, -121), p(70 + 250 * bl, -100), p(70 + 205 * bl, -96)], fill=BLACK)
    # pés
    for dx in (-10, 20):
        d.line([p(dx, 95), p(dx + 18, 112)], fill=(90, 110, 170), width=int(s(7 * sc)))
        d.line([p(dx, 95), p(dx - 16, 112)], fill=(90, 110, 170), width=int(s(7 * sc)))

def pill(d, cx, cy, w, h, text, size, bg=YELLOW, fg=DARKT, k=1.0):
    k = min(1, k)
    d.rounded_rectangle((s(cx - w / 2 * k), s(cy - h / 2 * k), s(cx + w / 2 * k), s(cy + h / 2 * k)), radius=s(h / 2 * k), fill=bg)
    if k > 0.6: ctext(d, s(cx), s(cy - size * 0.62 * k), text, s(size * k), fg)

def branch(d, x0, y0, x1, y1, w=26):
    d.line([(s(x0), s(y0)), (s(x1), s(y1))], fill=BROWN, width=int(s(w)))

def leaves(d, x, y, gt, n=5, r=60):
    for i in range(n):
        a = i * 2 * math.pi / n + math.sin(gt + i) * 0.05
        ex, ey = x + math.cos(a) * r, y + math.sin(a) * r * 0.6
        d.ellipse((s(ex - r * 0.6), s(ey - r * 0.3), s(ex + r * 0.6), s(ey + r * 0.3)), fill=DGREEN if i % 2 else GREEN)

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    if kind in ("hook", "outro"):
        branch(d, 300, 720, 1040, 690, w=34)
        leaves(d, 980, 650, gt, r=80)
        toucan(d, 580, 540 + math.sin(gt * 2) * 8, 1.25, gt, flip=False)
        if kind == "hook":
            k = ease_back((u - 0.2) / 0.3)
            if k > 0: pill(d, 640, 880, 380, 110, "VIRALIZOU", 60, bg=RED, fg=WHITE, k=k)
        paste_crow(img, s(230), s(600) + bob, s(460), gt, angle=tilt)
        for i, (sx, sy, r) in enumerate([(150, 140, 26), (980, 120, 18), (110, 420, 18), (980, 900, 16)]):
            kk = 0.7 + 0.3 * math.sin(gt * 3 + i)
            star(d, s(sx), s(sy), s(r) * kk, (255, 214, 102, 220))
    elif kind == "maior":
        branch(d, 60, 760, 760, 740)
        toucan(d, 260, 560, 1.45, gt)
        # chave mostrando o bico (1/3)
        g = ease_out(min(1, u / 0.5))
        x0, x1 = 260 + 70 * 1.45, 260 + 320 * 1.45
        d.line([(s(x0), s(300)), (s(x0 + (x1 - x0) * g), s(300))], fill=YELLOW, width=int(s(8)))
        d.line([(s(x0), s(280)), (s(x0), s(320))], fill=YELLOW, width=int(s(8)))
        if g > 0.95: d.line([(s(x1), s(280)), (s(x1), s(320))], fill=YELLOW, width=int(s(8)))
        k = ease_back((u - 0.4) / 0.3)
        if k > 0: pill(d, 560, 190, 360, 110, "≈ 1/3 É BICO", 58, k=k)
        paste_crow(img, s(930), s(880) + bob, s(260), gt, angle=tilt * 0.5, flip=True)
    elif kind == "leve":
        # corte do bico: casca laranja + espuma cheia de bolhas de ar
        cx, cy = 520, 460
        d.polygon([(s(cx - 380), s(cy - 150)), (s(cx + 360), s(cy - 40)), (s(cx + 420), s(cy + 40)), (s(cx - 380), s(cy + 150))], fill=ORANGE)
        d.polygon([(s(cx - 350), s(cy - 115)), (s(cx + 330), s(cy - 25)), (s(cx + 370), s(cy + 30)), (s(cx - 350), s(cy + 115))], fill=(255, 235, 200))
        import random
        rnd = random.Random(3)
        for i in range(70):
            bx = cx - 330 + rnd.random() * 640; t = (bx - (cx - 350)) / 700
            half = 115 - 85 * t
            by = cy + (rnd.random() * 2 - 1) * (half - 22)
            r = 10 + rnd.random() * 16
            if u * 1.4 > i / 70:
                d.ellipse((s(bx - r), s(by - r), s(bx + r), s(by + r)), outline=(220, 170, 110), width=int(s(4)), fill=(255, 250, 240))
        ctext(d, s(cx - 120), s(cy - 250), "QUERATINA", s(42), WHITE)
        d.line([(s(cx - 120), s(cy - 195)), (s(cx - 150), s(cy - 140))], fill=WHITE, width=int(s(5)))
        k = ease_back((u - 0.45) / 0.3)
        if k > 0: pill(d, 450, 780, 520, 120, "QUASE SÓ AR", 64, k=k)
        paste_crow(img, s(930), s(860) + bob, s(260), gt, angle=tilt * 0.5, flip=True)
    elif kind == "calor":
        sun(d, 170, 220, 90, gt)
        toucan(d, 380, 600, 1.3, gt)
        # ondas de calor saindo do bico
        for i in range(3):
            ph = (gt * 0.8 + i / 3) % 1
            y0 = 400 - ph * 200
            pts = [(s(520 + j * 40), s(y0 + 15 * math.sin(j + gt * 4))) for j in range(8)]
            d.line(pts, fill=(255, 120, 80, int(255 * (1 - ph))), width=int(s(9)), joint="curve")
        # termômetro descendo
        tx, ty = 880, 300
        d.rounded_rectangle((s(tx - 28), s(ty), s(tx + 28), s(ty + 400)), radius=s(28), fill=(245, 240, 255))
        d.ellipse((s(tx - 50), s(ty + 370), s(tx + 50), s(ty + 470)), fill=RED)
        lvl = 330 * (1 - 0.6 * ease_out(min(1, u / 0.8)))
        d.rounded_rectangle((s(tx - 14), s(ty + 400 - lvl), s(tx + 14), s(ty + 420)), radius=s(14), fill=RED)
        k = ease_back((u - 0.45) / 0.3)
        if k > 0: pill(d, 540, 900, 640, 110, "CORPO FRESQUINHO", 52, k=k)
    elif kind == "dorme":
        # noite: lua e galho; bola de penas pretas com o bico deitado nas costas
        d.ellipse((s(800), s(110), s(940), s(250)), fill=(255, 240, 190))
        d.ellipse((s(840), s(95), s(970), s(225)), fill=(0, 0, 0, 0))
        branch(d, 100, 740, 980, 720, w=34)
        cx, cy = 480, 560 + math.sin(gt * 1.5) * 6
        d.ellipse((s(cx - 170), s(cy - 160), s(cx + 170), s(cy + 165)), fill=BLACK)
        d.ellipse((s(cx + 20), s(cy - 130), s(cx + 120), s(cy - 50)), fill=WHITE)
        d.line([(s(cx + 50), s(cy - 95)), (s(cx + 85), s(cy - 95))], fill=BLACK, width=int(s(6)))
        # bico deitado sobre as costas
        d.polygon([(s(cx + 60), s(cy - 140)), (s(cx - 230), s(cy - 210)), (s(cx - 250), s(cy - 185)), (s(cx + 50), s(cy - 105))], fill=ORANGE)
        d.polygon([(s(cx - 200), s(cy - 203)), (s(cx - 250), s(cy - 185)), (s(cx - 200), s(cy - 180))], fill=BLACK)
        # rabo dobrado por cima
        d.polygon([(s(cx - 120), s(cy + 100)), (s(cx - 200), s(cy - 60)), (s(cx - 150), s(cy - 120)), (s(cx - 80), s(cy + 60))], fill=(50, 48, 62))
        for i in range(3):
            ph = (gt * 0.6 + i / 3) % 1
            ctext(d, s(cx + 180 + ph * 120), s(cy - 260 - ph * 160), "Z", s(50 + 30 * ph), (255, 255, 255, int(255 * (1 - ph))))
        k = ease_back((u - 0.4) / 0.3)
        if k > 0: pill(d, 480, 880, 560, 110, "BOLA DE PENAS", 58, k=k)
        paste_crow(img, s(940), s(880) + bob, s(220), gt, angle=tilt * 0.5, flip=True)
    elif kind == "frutas":
        d.rectangle((s(40), s(860), s(1040), s(1000)), fill=(110, 80, 50, 220))
        branch(d, 80, 500, 900, 470)
        leaves(d, 820, 430, gt, r=70)
        for i, (fx, fy) in enumerate([(700, 520), (760, 540), (820, 515)]):
            d.ellipse((s(fx - 20), s(fy - 20), s(fx + 20), s(fy + 20)), fill=(140, 40, 160) if i % 2 else RED)
        toucan(d, 330, 320, 1.0, gt)
        # sementes caindo e brotos nascendo
        for i in range(4):
            sx = 250 + i * 160
            ph = min(1, max(0, (u - i * 0.12) / 0.4))
            if ph < 1:
                d.ellipse((s(sx - 9), s(450 + 400 * ph - 9), s(sx + 9), s(450 + 400 * ph + 9)), fill=(90, 60, 30))
            else:
                g = min(1, (u - i * 0.12 - 0.4) / 0.2)
                d.line([(s(sx), s(860)), (s(sx), s(860 - 70 * g))], fill=GREEN, width=int(s(8)))
                d.ellipse((s(sx), s(860 - 70 * g - 15), s(sx + 40 * g), s(860 - 70 * g + 10)), fill=GREEN)
                d.ellipse((s(sx - 40 * g), s(860 - 70 * g - 15), s(sx), s(860 - 70 * g + 10)), fill=GREEN)
        k = ease_back((u - 0.55) / 0.3)
        if k > 0: pill(d, 540, 680, 600, 110, "PLANTA ÁRVORES", 56, k=k)
        paste_crow(img, s(960), s(890) + bob, s(200), gt, angle=tilt * 0.5, flip=True)
    elif kind == "filhote":
        # tronco com um oco; filhote rosado e sem penas lá dentro
        d.rectangle((s(250), s(100), s(830), s(1000)), fill=(130, 85, 50))
        for k2 in range(6):
            xx = 290 + k2 * 95
            d.line([(s(xx), s(100)), (s(xx + 10), s(1000))], fill=(110, 70, 40), width=int(s(8)))
        d.ellipse((s(330), s(330), s(750), s(800)), fill=(55, 35, 25))
        toucan(d, 520, 600 + math.sin(gt * 3) * 6, 1.15, gt, eye=False, feathers=False)
        k = ease_back((u - 0.35) / 0.3)
        if k > 0: pill(d, 540, 200, 520, 110, "SEM PENAS!", 64, k=k)
        paste_crow(img, s(950), s(880) + bob, s(220), gt, angle=tilt * 0.5, flip=True)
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
