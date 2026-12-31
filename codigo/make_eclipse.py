"""Vídeo LONGO (31/12/2026): 2027, o ano dos eclipses (anel de fogo no Carnaval + eclipse de 2/8/2027) — 15 curiosidades.
Base: make_tempo.py / make_longo.py. Desenhos originais com PIL.
Uso: python3 make_eclipse.py durs d0,...,d16 [preview | i,j,...]"""
import math, sys, os
from PIL import Image, ImageDraw
import make_tempo as T
import make_longo as ML
import make_corvo as C
import make_lua as L
import make_elnino as E
import make_peixe as P
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, LH, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp
from make_peixe import s, pill, box
from make_tempo import sky, sun, earth, moon, arrow, SUN, RED, BLUE, GREEN, PAPER, INK, GRAYC, calpage, NIGHT, NIGHT2

N = 15
def F(i, kind, num, title, body):
    return dict(kind=kind, dur=20.0, label=f"FATO {i:02d} / {N}", title=title, body=body, num=num)

SCENES = [
    dict(kind="hook", dur=15.0, label="EM ALTA", title="2027: o ano dos eclipses!",
         body="Anel de fogo no Carnaval e um eclipse total de 6 min 23 s.", num=""),
    F(1, "anel", "SÁB. 6/2/2027", "Anel de fogo no Carnaval", "Chile, Argentina, Uruguai e o extremo sul do RS. Parcial no resto do Brasil."),
    F(2, "total", "6 MIN 23 S", "O eclipse de 2 de agosto", "O total mais longo visível em terra entre 1991 e 2114."),
    F(3, "egito", "PERTO DE LUXOR", "O melhor lugar: o Egito", "Sul da Espanha, norte da África, Arábia e Somália. Não dá no Brasil."),
    F(4, "coinc", "400 × 400", "Uma coincidência cósmica", "O Sol é ~400 vezes maior que a Lua e está ~400 vezes mais longe."),
    F(5, "afasta", "3,8 CM/ANO", "A Lua está se afastando", "Em ~600 milhões de anos, não haverá mais eclipse total."),
    F(6, "apogeu", "LUA MAIS LONGE", "Como nasce o anel de fogo", "Longe da Terra, a Lua parece menor e não cobre o Sol todo."),
    F(7, "sombra", "+1.700 KM/H", "A sombra mais rápida", "A sombra da Lua corre mais rápido que um avião a jato."),
    F(8, "faixa", "~270 KM", "A faixa estreita da noite", "Largura máxima da faixa total. Fora dela, só eclipse parcial."),
    F(9, "raro", "375 ANOS", "Raro no mesmo lugar", "Intervalo médio entre eclipses totais num mesmo ponto da Terra."),
    F(10, "ciclo", "18 A 11 D 8 H", "O ritmo dos eclipses", "É o ciclo de Saros. Os babilônios já notavam o padrão."),
    F(11, "sobral", "1919", "O eclipse de Sobral (CE)", "Ajudou a confirmar a relatividade de Einstein: a luz faz curva."),
    F(12, "helio", "1868", "Hélio: achado no Sol", "Linha amarela vista num eclipse. Na Terra, só em 1895."),
    F(13, "animais", "CAI 2 A 3 °C", "Os bichos acham que é noite", "Pássaros se recolhem, grilos cantam, vacas voltam pra casa."),
    F(14, "luasangue", "LUA DE SANGUE", "A Lua vermelha", "Em 2027, os 3 eclipses da Lua são só penumbrais."),
    F(15, "oculos", "ATÉ 7 POR ANO", "Até 7 eclipses num ano", "Mínimo de 2 do Sol. Óculos escuros não protegem: use filtro certificado."),
    dict(kind="outro", dur=6.0, label="E AÍ?", title="Qual te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades! Feliz Ano Novo!", num=""),
]

DARK = (12, 10, 25); CORONA = (235, 240, 255); LAND = (90, 160, 90); LAND2 = (60, 120, 70); DESERT = (225, 185, 120)

def corona(d, x, y, r, gt, a=1.0):
    for k in range(6, 0, -1):
        rr = r * (1 + 0.12 * k)
        d.ellipse((s(x - rr), s(y - rr), s(x + rr), s(y + rr)), fill=CORONA + (int(30 * a),))
    for k in range(16):
        an = k * math.pi / 8 + gt * 0.08
        ln = r * (1.5 + 0.35 * math.sin(k * 1.7 + gt))
        d.line([(s(x + math.cos(an) * r), s(y + math.sin(an) * r)), (s(x + math.cos(an) * ln), s(y + math.sin(an) * ln))],
               fill=CORONA + (int(90 * a),), width=int(s(5)))
    d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=DARK)

def ring(d, x, y, r, gt, k=1.0):
    """Sol com a Lua entrando; k=1 -> anel completo."""
    d.ellipse((s(x - r * 1.25), s(y - r * 1.25), s(x + r * 1.25), s(y + r * 1.25)), fill=(255, 140, 40, 60))
    d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=(255, 170, 50))
    mr = r * 0.86; mx = x + (1 - k) * r * 2.4
    d.ellipse((s(mx - mr), s(y - mr), s(mx + mr), s(y + mr)), fill=DARK)

def eclipse_sun(d, x, y, r, gt, p):
    """p: 0 Sol cheio -> 1 total (com coroa)."""
    if p >= 0.98:
        corona(d, x, y, r, gt); return
    d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=SUN)
    mx = x + (1 - p) * r * 2.1
    d.ellipse((s(mx - r), s(y - r), s(mx + r), s(y + r)), fill=DARK)

def pyramid(d, x, base, w, col=(215, 170, 100)):
    d.polygon([(s(x - w / 2), s(base)), (s(x), s(base - w * 0.62)), (s(x + w / 2), s(base))], fill=col)
    d.polygon([(s(x), s(base - w * 0.62)), (s(x + w / 2), s(base)), (s(x + w * 0.1), s(base))], fill=(180, 135, 75))

def plane(d, x, y, sc=1.0):
    d.ellipse((s(x - 90 * sc), s(y - 14 * sc), s(x + 90 * sc), s(y + 14 * sc)), fill=(235, 235, 245))
    d.polygon([(s(x - 10 * sc), s(y)), (s(x + 30 * sc), s(y)), (s(x - 30 * sc), s(y + 70 * sc)), (s(x - 55 * sc), s(y + 70 * sc))], fill=(200, 200, 215))
    d.polygon([(s(x - 10 * sc), s(y)), (s(x + 30 * sc), s(y)), (s(x - 30 * sc), s(y - 70 * sc)), (s(x - 55 * sc), s(y - 70 * sc))], fill=(200, 200, 215))
    d.polygon([(s(x - 80 * sc), s(y)), (s(x - 95 * sc), s(y - 40 * sc)), (s(x - 70 * sc), s(y - 40 * sc)), (s(x - 55 * sc), s(y))], fill=(200, 200, 215))

def house(d, x, base, w, h, col):
    d.rectangle((s(x - w / 2), s(base - h), s(x + w / 2), s(base)), fill=col)
    for j in range(int(h // 60)):
        for i in range(max(1, int(w // 50))):
            d.rectangle((s(x - w / 2 + 14 + i * 50), s(base - h + 18 + j * 60), s(x - w / 2 + 36 + i * 50), s(base - h + 44 + j * 60)), fill=(255, 220, 120, 200))

def balloon(d, x, y, r, col, gt, ph):
    yy = y + math.sin(gt * 1.5 + ph) * 12
    d.line([(s(x), s(yy + r * 1.15)), (s(x + 10), s(yy + r * 1.15 + 160))], fill=(230, 230, 240), width=int(s(3)))
    d.ellipse((s(x - r), s(yy - r * 1.15), s(x + r), s(yy + r * 1.15)), fill=col)
    d.ellipse((s(x - r * 0.5), s(yy - r * 0.8), s(x - r * 0.15), s(yy - r * 0.3)), fill=(255, 255, 255, 110))

def bird(d, x, y, sc=1.0, col=(40, 35, 60)):
    d.arc((s(x - 40 * sc), s(y - 15 * sc), s(x), s(y + 15 * sc)), 200, 340, fill=col, width=int(s(7 * sc)))
    d.arc((s(x), s(y - 15 * sc), s(x + 40 * sc), s(y + 15 * sc)), 200, 340, fill=col, width=int(s(7 * sc)))

def cow(d, x, y, sc=1.0):
    d.rounded_rectangle((s(x - 80 * sc), s(y - 45 * sc), s(x + 80 * sc), s(y + 35 * sc)), radius=s(30 * sc), fill=(245, 245, 245))
    d.ellipse((s(x - 30 * sc), s(y - 35 * sc), s(x + 20 * sc), s(y + 5 * sc)), fill=(50, 50, 55))
    d.rounded_rectangle((s(x + 60 * sc), s(y - 70 * sc), s(x + 120 * sc), s(y - 10 * sc)), radius=s(18 * sc), fill=(245, 245, 245))
    d.ellipse((s(x + 95 * sc), s(y - 35 * sc), s(x + 125 * sc), s(y - 10 * sc)), fill=(240, 170, 180))
    for lx in (-60, -30, 30, 60):
        d.rectangle((s(x + lx * sc - 8 * sc), s(y + 30 * sc), s(x + lx * sc + 8 * sc), s(y + 85 * sc)), fill=(235, 235, 235))

def numpill(d, sc, u, x=480, y=240):
    k = ease_back((u - 0.15) / 0.12)
    if k > 0 and sc.get("num"):
        txt = sc["num"]; w = max(360, 44 * len(txt) + 90)
        pill(d, x, y, w, 116, txt, 66, k=k)

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    sc = next(x for x in SCENES if x["kind"] == kind)
    g = max(0.01, ease_back(min(1, lt / 1.2)))
    def kk(t0): return ease_back((lt - t0) / 0.6)
    crow = (930, 870, 220); flip = True
    if kind == "hook":
        sky(d, 200, 1000, gt)
        ring(d, 330, 520, 170 * g, gt, k=min(1, lt / 5))
        if kk(5) > 0: pill(d, 330, 790, 440, 100, "ANEL DE FOGO", 56, k=kk(5))
        if kk(8) > 0: pill(d, 720, 900, 420, 96, "6 MIN 23 S", 56, bg=WHITE, k=kk(8))
        crow = (880, 620, 200)
    elif kind == "outro":
        sky(d, 400, 1000, gt)
        corona(d, 400, 680, 140, gt)
        crow = (820, 820, 260)
    elif kind == "anel":
        sky(d, 300, 1000, gt)
        ring(d, 480, 600, 200 * g, gt, k=min(1, lt / 4))
        if lt > 5: pill(d, 480, 920, 520, 90, "SUL DO RS: ANEL", 50, bg=WHITE, k=kk(5))
    elif kind == "total":
        sky(d, 300, 1000, gt)
        eclipse_sun(d, 480, 600, 170 * g, gt, min(1, lt / 4))
        if lt > 4.5:
            secs = min(383, int((lt - 4.5) / max(1, dur - 6) * 383))
            pill(d, 480, 920, 360, 96, f"{secs // 60}:{secs % 60:02d}", 60, bg=WHITE, k=kk(4.5))
    elif kind == "egito":
        box(d, 40, 300, 1040, 780, NIGHT, NIGHT2, n=12)
        box(d, 40, 780, 1040, 1000, DESERT, (200, 155, 95), n=8)
        corona(d, 720, 470, 90 * g, gt)
        pyramid(d, 260, 820, 320 * g); pyramid(d, 520, 830, 220 * g); pyramid(d, 680, 840, 140 * g)
        if lt > 4: pill(d, 480, 940, 560, 80, "NÃO DÁ NO BRASIL", 44, bg=WHITE, k=kk(4))
    elif kind == "coinc":
        sky(d, 300, 1000, gt)
        d.polygon([(s(120), s(330)), (s(930), s(640)), (s(120), s(950))], fill=(255, 255, 255, 25))
        d.ellipse((s(-180), s(330), s(440), s(950)), fill=SUN)
        moon(d, 760, 640, 40 * g)
        d.ellipse((s(910), s(620), s(950), s(660)), fill=(80, 170, 255))
        if lt > 3: pill(d, 640, 420, 340, 86, "SOL: 400×", 48, bg=WHITE, k=kk(3))
        if lt > 5: pill(d, 620, 880, 470, 86, "MESMO TAMANHO", 44, bg=WHITE, k=kk(5))
        crow = (930, 920, 170)
    elif kind == "afasta":
        sky(d, 300, 1000, gt)
        earth(d, 280, 650, 150 * g, gt)
        mx = 620 + min(1, lt / dur) * 160
        moon(d, mx, 560, 55 * g)
        if lt > 3: arrow(d, mx + 70, 560, mx + 190, col=YELLOW)
        if lt > 5: pill(d, 500, 900, 600, 90, "600 MILHÕES DE ANOS", 46, bg=WHITE, k=kk(5))
    elif kind == "apogeu":
        sky(d, 300, 1000, gt)
        cx, cy = 430, 640
        d.ellipse((s(cx - 300), s(cy - 200), s(cx + 380), s(cy + 200)), outline=(255, 255, 255, 120), width=int(s(4)))
        earth(d, cx - 120, cy, 70 * g, gt)
        moon(d, cx + 380, cy, 34 * g)
        if lt > 2: pill(d, cx + 380, cy - 120, 240, 76, "LONGE", 42, bg=WHITE, k=kk(2))
        if lt > 4: ring(d, 210, 420, 80 * kk(4), gt, k=1)
    elif kind == "sombra":
        sky(d, 300, 1000, gt)
        earth(d, 430, 740, 220 * g, gt * 0.5)
        sx = 430 - 160 + ((lt * 50) % 320)
        d.ellipse((s(sx - 50), s(690), s(sx + 50), s(760)), fill=(0, 0, 0, 170))
        if lt > 3: plane(d, 620 + min(1, (lt - 3) / 8) * 180, 400, 0.9)
    elif kind == "faixa":
        box(d, 40, 300, 1040, 1000, LAND, LAND2, n=12)
        for i in range(6):
            house(d, 120 + i * 160, 960, 90, 120 + (i % 3) * 50, (110, 90, 150))
        bw = 260 * g
        d.polygon([(s(40), s(560 - bw / 2)), (s(1040), s(440 - bw / 2)), (s(1040), s(440 + bw / 2)), (s(40), s(560 + bw / 2))], fill=(10, 10, 30, 200))
        if lt > 3: pill(d, 480, 360, 520, 86, "SÓ AQUI: TOTAL", 46, bg=WHITE, k=kk(3))
    elif kind == "raro":
        sky(d, 300, 1000, gt)
        for i in range(7):
            house(d, 110 + i * 130, 1000, 110, 160 + (i * 53) % 220, (80, 60, 130))
        calpage(d, 480, 560, 300, 320, "ECLIPSE TOTAL", "375", k=g)
        if lt > 4: pill(d, 480, 790, 300, 80, "ANOS", 46, bg=WHITE, k=kk(4))
    elif kind == "ciclo":
        sky(d, 300, 1000, gt)
        cx, cy, r = 480, 620, 230 * g
        d.arc((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), 20, 330, fill=YELLOW, width=int(s(16)))
        a = math.radians(330)
        d.polygon([(s(cx + math.cos(a) * r + 40), s(cy + math.sin(a) * r)), (s(cx + math.cos(a) * r - 30), s(cy + math.sin(a) * r - 40)), (s(cx + math.cos(a) * r - 20), s(cy + math.sin(a) * r + 40))], fill=YELLOW)
        an = gt * 0.8
        ring(d, cx + math.cos(an) * r, cy + math.sin(an) * r, 40, gt)
        d.rounded_rectangle((s(cx - 110), s(cy - 80), s(cx + 110), s(cy + 80)), radius=s(20), fill=(190, 150, 100))
        for j in range(4):
            for i in range(6):
                d.line([(s(cx - 85 + i * 32), s(cy - 55 + j * 36)), (s(cx - 70 + i * 32), s(cy - 40 + j * 36))], fill=(120, 85, 50), width=int(s(6)))
    elif kind == "sobral":
        sky(d, 300, 1000, gt)
        corona(d, 480, 600, 110 * g, gt)
        if lt > 2:
            # raio de luz curvando perto do Sol
            path = []
            for t in range(0, 101):
                x = 100 + t * 8.4
                y = 400 + (180 * math.exp(-((x - 480) / 160) ** 2)) * min(1, (lt - 2) / 3) + (x - 100) * 0.12
                path.append((s(x), s(y)))
            d.line(path, fill=YELLOW, width=int(s(6)))
            d.ellipse((s(84), s(384), s(116), s(416)), fill=WHITE)
        if lt > 5: pill(d, 480, 920, 400, 86, "A LUZ CURVA", 48, bg=WHITE, k=kk(5))
    elif kind == "helio":
        sky(d, 300, 1000, gt)
        cols = [(255, 80, 80), (255, 150, 60), (255, 230, 70), (90, 210, 110), (80, 150, 255), (150, 100, 230)]
        bw = 860 * g; x0 = 480 - bw / 2
        for i in range(60):
            c = lerp(cols[min(5, i * 6 // 60)], cols[min(5, i * 6 // 60 + 1)], (i * 6 / 60) % 1) if i * 6 // 60 < 5 else cols[5]
            d.rectangle((s(x0 + i * bw / 60), s(380), s(x0 + (i + 1) * bw / 60 + 1), s(480)), fill=c)
        if lt > 2.5:
            d.rectangle((s(x0 + bw * 0.38), s(360), s(x0 + bw * 0.38 + 10), s(500)), fill=(255, 255, 210))
            pill(d, x0 + bw * 0.38, 560, 300, 76, "HÉLIO!", 44, bg=WHITE, k=kk(2.5))
        if lt > 4:
            for i, (bx, col) in enumerate([(260, (255, 120, 160)), (420, (120, 220, 255)), (580, (255, 214, 102))]):
                balloon(d, bx, 780, 70 * kk(4 + i * 0.3), col, gt, i)
    elif kind == "animais":
        box(d, 40, 300, 1040, 760, (30, 30, 70), (70, 50, 110), n=12)
        box(d, 40, 760, 1040, 1000, (60, 110, 60), (40, 80, 50), n=8)
        corona(d, 760, 430, 70 * g, gt)
        cow(d, 330, 840, 1.0 * g)
        d.chord((s(560), s(700), s(700), s(790)), 0, 180, fill=(140, 100, 60))
        bird(d, 630, 700, 0.9)
        for i in range(3):
            if lt > 3 + i:
                bird(d, 200 + i * 110, 420 + i * 40, 0.8, col=(200, 200, 230))
        if lt > 4:
            d.rounded_rectangle((s(150), s(380), s(200), s(620)), radius=s(25), fill=WHITE)
            lv = 0.75 - 0.25 * min(1, (lt - 4) / 4)
            d.rectangle((s(163), s(380 + 240 * (1 - lv)), s(187), s(600)), fill=RED)
            d.ellipse((s(140), s(590), s(210), s(660)), fill=RED)
    elif kind == "luasangue":
        sky(d, 300, 1000, gt)
        r = 180 * g
        red = lerp((220, 220, 215), (190, 60, 40), min(1, lt / 4))
        d.ellipse((s(480 - r * 1.2), s(600 - r * 1.2), s(480 + r * 1.2), s(600 + r * 1.2)), fill=red + (50,))
        d.ellipse((s(480 - r), s(600 - r), s(480 + r), s(600 + r)), fill=red)
        for dx, dy, rr in [(-0.3, -0.2, 0.2), (0.3, 0.3, 0.15), (0.2, -0.35, 0.12)]:
            d.ellipse((s(480 + dx * r - rr * r), s(600 + dy * r - rr * r), s(480 + dx * r + rr * r), s(600 + dy * r + rr * r)), fill=tuple(int(c * 0.8) for c in red))
        if lt > 5: pill(d, 480, 920, 620, 86, "2027: SÓ PENUMBRAIS", 44, bg=WHITE, k=kk(5))
    elif kind == "oculos":
        sky(d, 300, 1000, gt)
        k1 = g
        # óculos escuros comuns (X)
        for dx in (-70, 70):
            d.ellipse((s(260 + dx - 60 * k1), s(520 - 45 * k1), s(260 + dx + 60 * k1), s(520 + 45 * k1)), fill=(30, 30, 40))
        d.line([(s(250), s(510)), (s(270), s(510))], fill=(30, 30, 40), width=int(s(8)))
        if lt > 2:
            d.line([(s(150), s(420)), (s(370), s(620))], fill=RED, width=int(s(16)))
            d.line([(s(370), s(420)), (s(150), s(620))], fill=RED, width=int(s(16)))
        if lt > 4:
            k2 = kk(4)
            d.rounded_rectangle((s(700 - 170 * k2), s(460), s(700 + 170 * k2), s(580)), radius=s(20), fill=(250, 250, 250))
            for dx in (-75, 75):
                d.ellipse((s(700 + dx - 55 * k2), s(480), s(700 + dx + 55 * k2), s(560)), fill=(10, 10, 15))
            pill(d, 700, 650, 380, 80, "FILTRO CERTO", 44, bg=GREEN, fg=WHITE, k=k2)
        if lt > 6: pill(d, 480, 900, 520, 86, "MÍN. 2 DO SOL", 46, bg=WHITE, k=kk(6))
    if kind not in ("hook", "outro"):
        numpill(d, sc, u, x=480, y=240)
    paste_crow(img, s(crow[0]), s(crow[1]) + bob, s(crow[2]), gt, angle=tilt * 0.5, flip=flip)
    return img.resize((W, LH), Image.LANCZOS)

ML.SCENES = L.SCENES = C.SCENES = E.SCENES = P.SCENES = T.SCENES = SCENES
ML.N_FATOS = N
ML.illustration = L.illustration = C.illustration = E.illustration = P.illustration = T.illustration = illustration
L.frame_at = C.frame_at = ML.frame_at
frame_at = ML.frame_at

if __name__ == "__main__":
    os.makedirs("outc", exist_ok=True)
    if len(sys.argv) > 2 and sys.argv[1] == "durs":
        for sc, d_ in zip(SCENES, [float(x) for x in sys.argv[2].split(",")]): sc["dur"] = d_
        sys.argv = sys.argv[:1] + sys.argv[3:]
    st = C.starts()
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        ims = []
        for i in range(len(SCENES)):
            lt = min(SCENES[i]["dur"] * 0.6, 9.0)
            ims.append(frame_at(SCENES[i], L.build_text(SCENES[i]), lt, st[i] + lt).resize((360, 640)))
        cols = 6; rows = math.ceil(len(ims) / cols)
        sh = Image.new("RGB", (360 * cols, 640 * rows)); [sh.paste(im, ((k % cols) * 360, (k // cols) * 640)) for k, im in enumerate(ims)]
        sh.save("outc/sheet.jpg", quality=85)
    else:
        only = [int(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else range(len(SCENES))
        for i in only: C.render_scene(i, st[i])
