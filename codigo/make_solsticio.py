"""Vídeo LONGO (~6 min): Solstício/início do verão + 15 curiosidades sobre o Sol (13/12/2026).
Baseado em make_meteoros.py.
Uso: python3 make_solsticio.py durs d0,...,d16 [preview | i,j,...]"""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
import make_peixe as P
import make_geminidas as G
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, LH, LY, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp, sun, thermo, sea, BLUE, SAND
from make_geminidas import s, pill, night, RED, NIGHT, DARKT

N_FATOS = 15
def F(i, kind, num, title, body):
    return dict(kind=kind, dur=20.0, label=f"FATO {i:02d} / {N_FATOS}", title=title, body=body, num=num)

SCENES = [
    dict(kind="hook", dur=15.0, label="EM ALTA", title="15 curiosidades sobre o Sol",
         body="Dia 21 de dezembro, às 17h50, começa o verão no hemisfério sul!", num=""),
    F(1, "latim", "SOL PARADO", "Solstício = sol parado", "Do latim: o ponto onde o Sol nasce para e volta."),
    F(2, "eixo", "23,4°", "Não é a distância!", "O verão vem da inclinação do eixo da Terra."),
    F(3, "perielio", "147 MI km", "Mais perto em janeiro", "Periélio: 2 de janeiro. Em julho: uns 152 milhões de km."),
    F(4, "norte", "NATAL COM NEVE", "Lá em cima é inverno", "No hemisfério norte, é o dia mais curto do ano."),
    F(5, "polo", "6 MESES", "Polo Sul: sol sem fim", "Cerca de seis meses de dia e seis meses de noite."),
    F(6, "tropico", "SOL A PINO", "Sem sombra ao meio-dia", "Trópico de Capricórnio: MS, PR e SP."),
    F(7, "porto", "+14 HORAS", "O dia mais longo", "Porto Alegre: pouco mais de 14 h de luz. Macapá: ~12 h."),
    F(8, "luz", "8 min 20 s", "A luz vem do passado", "Nunca olhe direto para o Sol!"),
    F(9, "massa", "99,8%", "O chefe do sistema", "Quase toda a massa do Sistema Solar está no Sol."),
    F(10, "caber", "1,3 MILHÃO", "Terras dentro do Sol", "Sol do tamanho de uma porta = Terra do tamanho de uma moeda."),
    F(11, "nucleo", "15 MI °C", "Um forno no centro", "A superfície tem cerca de 5.500 °C."),
    F(12, "energia", "~170 MIL ANOS", "Uma saída bem lenta", "Estimativa da NASA. Depois, só 8 minutos até a Terra."),
    F(13, "pedras", "~5 MIL ANOS", "Pedras que miram o Sol", "Stonehenge, Inglaterra: alinhado com os solstícios."),
    F(14, "idade", "4,6 BI ANOS", "O Sol na meia-idade", "Ainda tem combustível para uns 5 bilhões de anos."),
    F(15, "poco", "~240 a.C.", "A Terra medida na sombra", "Eratóstenes comparou sombras em Siena e Alexandria."),
    dict(kind="outro", dur=6.0, label="E AÍ?", title="Qual te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!", num=""),
]
L.SCENES = C.SCENES = E.SCENES = P.SCENES = G.SCENES = SCENES


SKY1, SKY2 = (90, 170, 245), (170, 215, 255)
EARTH = (60, 130, 220); LAND = (80, 175, 95); SNOW = (240, 245, 255); STONE = (130, 125, 140)

def sky(d, x0=40, y0=200, x1=1040, y1=1000, c1=SKY1, c2=SKY2):
    n = 12
    for i in range(n):
        ya = y0 + (y1 - y0) * i / n; yb = y0 + (y1 - y0) * (i + 1) / n
        d.rectangle((s(x0), s(ya), s(x1), s(yb + 1)), fill=lerp(c1, c2, i / (n - 1)))

def frame_mask(img):
    m = Image.new("L", img.size, 0); ImageDraw.Draw(m).rounded_rectangle((s(40), s(200), s(1040), s(1000)), radius=s(40), fill=255)
    out = Image.new("RGBA", img.size, (0, 0, 0, 0)); out.paste(img, (0, 0), m); return out

def earth(d, cx, cy, r):
    d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), fill=EARTH)
    d.ellipse((s(cx - r * 0.5), s(cy - r * 0.6), s(cx + r * 0.1), s(cy - r * 0.05)), fill=LAND)
    d.ellipse((s(cx + r * 0.05), s(cy + r * 0.1), s(cx + r * 0.55), s(cy + r * 0.6)), fill=LAND)

def person(d, x, y, h=160, col=(40, 30, 70)):
    r = h * 0.12
    d.ellipse((s(x - r), s(y - h), s(x + r), s(y - h + 2 * r)), fill=col)
    d.line([(s(x), s(y - h + 2 * r)), (s(x), s(y - h * 0.4))], fill=col, width=int(s(14)))
    d.line([(s(x), s(y - h * 0.4)), (s(x - h * 0.15), s(y))], fill=col, width=int(s(14)))
    d.line([(s(x), s(y - h * 0.4)), (s(x + h * 0.15), s(y))], fill=col, width=int(s(14)))
    d.line([(s(x - h * 0.2), s(y - h * 0.62)), (s(x + h * 0.2), s(y - h * 0.62))], fill=col, width=int(s(12)))

def snowflakes(d, gt, x0, y0, x1, y1, n=20):
    for i in range(n):
        x = x0 + (i * 137) % (x1 - x0); p = (gt * 0.15 + i * 0.173) % 1; y = y0 + (y1 - y0) * p
        d.ellipse((s(x - 6), s(y - 6), s(x + 6), s(y + 6)), fill=(255, 255, 255, 220))

def beach(d, gt):
    sky(d)
    sea(d, 720, gt, col=BLUE, x0=40, x1=1040, y1=1000)
    d.polygon([(s(40), s(860)), (s(500), s(800)), (s(1040), s(840)), (s(1040), s(1000)), (s(40), s(1000))], fill=SAND)

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    sc = next(x for x in SCENES if x["kind"] == kind)
    g = max(0.01, ease_back(min(1, lt / 1.2)))
    crow = (900, 860, 240)
    if kind in ("hook", "outro"):
        beach(d, gt)
        sun(d, 780, 400, 110 * g, gt)
        if kind == "hook":
            k = ease_back((lt - 1.0) / 0.6)
            if k > 0: pill(d, 380, 330, 560, 120, "21 DEZ · 17h50", 70, k=k)
            if lt > 5: pill(d, 400, 540, 420, 110, "VERÃO!", 70, bg=WHITE, k=ease_back((lt - 5) / 0.6))
        crow = (300, 820, 420)
        if kind == "outro": crow = (540, 760, 480)
    elif kind == "latim":
        sky(d, c1=(255, 160, 90), c2=(255, 220, 150))
        d.rectangle((s(40), s(780), s(1040), s(1000)), fill=(70, 120, 80))
        for i in range(5):
            x = 260 + i * 120 * (1 - 0.6 * (i / 4)) ; a = 60 + 40 * i
            d.ellipse((s(x - 34), s(740 - 34), s(x + 34), s(740 + 34)), fill=(255, 225, 130, a))
        p = 0.5 + 0.5 * math.sin(gt * 0.8)
        x = 640 + 60 * p
        sun(d, x, 760, 70, gt, col=(255, 200, 70))
        d.rectangle((s(40), s(790), s(1040), s(1000)), fill=(70, 120, 80))
        k = ease_back((u - 0.3) / 0.3)
        if k > 0: pill(d, 560, 900, 520, 100, "SOL + PARADO", 60, bg=WHITE, k=k)
    elif kind == "eixo":
        night(d, 40, 200, 1040, 1000)
        sun(d, 200, 620, 120, gt)
        ex, ey = 720, 620
        a = math.radians(23.4)
        d.line([(s(ex - math.sin(a) * 260), s(ey - math.cos(a) * 260)), (s(ex + math.sin(a) * 260), s(ey + math.cos(a) * 260))], fill=WHITE, width=int(s(8)))
        earth(d, ex, ey, 170 * g)
        d.line([(s(ex), s(ey - 280)), (s(ex), s(ey - 200))], fill=(255, 255, 255, 120), width=int(s(5)))
        k = ease_back((u - 0.35) / 0.3)
        if k > 0: pill(d, 480, 920, 520, 90, "SUL VIRADO PRO SOL", 46, bg=WHITE, k=k)
    elif kind == "perielio":
        night(d, 40, 200, 1040, 1000)
        cx, cy, rx, ry = 540, 620, 400, 250
        d.ellipse((s(cx - rx), s(cy - ry), s(cx + rx), s(cy + ry)), outline=(255, 255, 255, 120), width=int(s(4)))
        sun(d, cx - 90, cy, 70, gt)
        ang = gt * 0.5
        ex, ey = cx + rx * math.cos(ang), cy + ry * math.sin(ang)
        earth(d, ex, ey, 38)
        pill(d, 260, 940, 320, 80, "JAN: PERTO", 44, k=ease_back((u - 0.2) / 0.3))
        pill(d, 640, 940, 320, 80, "JUL: LONGE", 44, bg=WHITE, k=ease_back((u - 0.4) / 0.3))
    elif kind == "norte":
        r = 300 * g; cx, cy = 540, 620
        d.pieslice((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), 180, 360, fill=(180, 215, 250))
        d.pieslice((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), 0, 180, fill=(255, 200, 90))
        d.line([(s(cx - r), s(cy)), (s(cx + r), s(cy))], fill=WHITE, width=int(s(6)))
        snowflakes(d, gt, int(cx - r * 0.8), int(cy - r * 0.9), int(cx + r * 0.8), int(cy - 20), n=14)
        if g > 0.5:
            sun(d, cx, cy + 150, 60, gt, col=(255, 140, 40))
            ctext(d, s(cx), s(cy - 140), "INVERNO", s(60), DARKT)
    elif kind == "polo":
        sky(d, c1=(120, 160, 230), c2=(220, 230, 250))
        d.rectangle((s(40), s(800), s(1040), s(1000)), fill=SNOW)
        d.ellipse((s(140), s(700), s(940), s(820)), outline=(255, 230, 120, 140), width=int(s(4)))
        ang = gt * 0.6
        sx, sy = 540 + 400 * math.cos(ang), 760 + 60 * math.sin(ang)
        sun(d, sx, sy - 40, 50, gt)
        d.rectangle((s(40), s(812), s(1040), s(1000)), fill=SNOW)
        for i, x in enumerate((260, 380)):
            d.rounded_rectangle((s(x), s(850), s(x + 90), s(930)), radius=s(10), fill=(230, 80, 60))
        d.line([(s(700), s(940)), (s(700), s(780))], fill=(60, 60, 70), width=int(s(8)))
        d.ellipse((s(684), s(760), s(716), s(792)), fill=(200, 200, 210))
    elif kind == "tropico":
        sky(d)
        d.rectangle((s(40), s(820), s(1040), s(1000)), fill=(120, 180, 90))
        sun(d, 540, 340, 80, gt)
        for i in range(0, 1000, 60):
            d.line([(s(40 + i), s(880)), (s(70 + i), s(880))], fill=RED, width=int(s(8)))
        p = ease_out(min(1, u / 0.5))
        d.line([(s(540), s(430)), (s(540), s(430 + 340 * p))], fill=(255, 220, 90, 160), width=int(s(14)))
        d.ellipse((s(500), s(860), s(580), s(878)), fill=(40, 60, 30, 140))
        person(d, 540, 870, 200)
        k = ease_back((u - 0.4) / 0.3)
        if k > 0: pill(d, 500, 950, 700, 80, "TRÓPICO DE CAPRICÓRNIO", 46, bg=WHITE, k=k)
    elif kind == "porto":
        night(d, 40, 200, 1040, 1000)
        rows = [("PORTO ALEGRE", 14.1, YELLOW), ("MACAPÁ", 12.1, (190, 170, 255))]
        for i, (lab, h, col) in enumerate(rows):
            y = 460 + i * 260
            ctext(d, s(320), s(y - 80), lab, s(46), WHITE)
            wv = 760 * (h / 15) * ease_out(min(1, (u - i * 0.15) / 0.4))
            if wv > 4: d.rounded_rectangle((s(100), s(y), s(100 + wv), s(y + 90)), radius=s(20), fill=col)
            if wv > 300: ctext(d, s(100 + wv - 110), s(y + 15), f"~{int(h)} h", s(50), DARKT)
        sun(d, 900, 330, 50, gt)
    elif kind == "luz":
        night(d, 40, 200, 1040, 1000)
        sun(d, 190, 600, 120, gt)
        earth(d, 880, 600, 60)
        p = (lt / 4.0) % 1
        x = 330 + (480) * p
        d.line([(s(330), s(600)), (s(x), s(600))], fill=(255, 230, 120, 180), width=int(s(10)))
        d.ellipse((s(x - 16), s(584), s(x + 16), s(616)), fill=(255, 250, 200))
        cx, cy, r = 540, 840, 80
        d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), fill=WHITE)
        a = gt * 2
        d.line([(s(cx), s(cy)), (s(cx + math.cos(a) * 60), s(cy + math.sin(a) * 60))], fill=DARKT, width=int(s(8)))
        d.line([(s(cx), s(cy)), (s(cx), s(cy - 45))], fill=DARKT, width=int(s(10)))
    elif kind == "massa":
        night(d, 40, 200, 1040, 1000)
        tl = math.radians(14 * ease_out(min(1, u / 0.5)))
        cx, cy = 540, 560
        d.polygon([(s(cx), s(cy)), (s(cx - 70), s(960)), (s(cx + 70), s(960))], fill=(200, 190, 220))
        lx, ly = cx - 330 * math.cos(tl), cy + 330 * math.sin(tl)
        rx, ry = cx + 330 * math.cos(tl), cy - 330 * math.sin(tl)
        d.line([(s(lx), s(ly)), (s(rx), s(ry))], fill=(230, 220, 250), width=int(s(16)))
        sun(d, lx, ly - 110, 100, gt)
        for j, (dx, rr, col) in enumerate([(-50, 14, (200, 120, 80)), (-10, 18, EARTH), (30, 24, (220, 190, 140)), (65, 12, (200, 100, 60))]):
            d.ellipse((s(rx + dx - rr), s(ry - 30 - rr), s(rx + dx + rr), s(ry - 30 + rr)), fill=col)
    elif kind == "caber":
        night(d, 40, 200, 1040, 1000)
        R = 340 * g; cx, cy = 540, 610
        d.ellipse((s(cx - R), s(cy - R), s(cx + R), s(cy + R)), fill=(255, 190, 70))
        n = int(260 * min(1, u / 0.7))
        k = 0
        for yy in range(-320, 330, 30):
            for xx in range(-320, 330, 30):
                if xx * xx + yy * yy < (R - 20) ** 2 and k < n:
                    d.ellipse((s(cx + xx - 9), s(cy + yy - 9), s(cx + xx + 9), s(cy + yy + 9)), fill=EARTH); k += 1
    elif kind == "nucleo":
        night(d, 40, 200, 1040, 1000)
        cx, cy = 540, 620
        for r, col in [(330, (255, 200, 70)), (240, (255, 150, 50)), (150, (250, 100, 40)), (70, (255, 245, 200))]:
            rr = r * g
            d.ellipse((s(cx - rr), s(cy - rr), s(cx + rr), s(cy + rr)), fill=col)
        k = ease_back((u - 0.3) / 0.3)
        if k > 0: pill(d, 540, 945, 360, 80, "5.500 °C", 50, bg=WHITE, k=k)
    elif kind == "energia":
        night(d, 40, 200, 1040, 1000)
        cx, cy = 380, 620
        for r, col in [(320, (255, 200, 70)), (90, (255, 245, 200))]:
            d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), fill=col)
        pts = [(cx, cy)]
        for i in range(1, 28):
            rr = 300 * i / 27; a = i * 2.3
            pts.append((cx + rr * math.cos(a * 0.4) * 0.9 + 40 * math.sin(i * 1.7), cy + rr * math.sin(a * 0.4) * 0.3 + 60 * math.cos(i * 2.1)))
        m = max(2, int(len(pts) * min(1, u / 0.7)))
        d.line([(s(x), s(y)) for x, y in pts[:m]], fill=(200, 60, 40), width=int(s(6)))
        if u > 0.7:
            q = min(1, (u - 0.7) / 0.15)
            x0, y0 = pts[-1]
            d.line([(s(x0), s(y0)), (s(x0 + (1000 - x0) * q), s(y0))], fill=(255, 250, 200), width=int(s(10)))
    elif kind == "pedras":
        sky(d, c1=(255, 140, 90), c2=(255, 215, 150))
        sun(d, 540, 740, 90, gt)
        d.rectangle((s(40), s(820), s(1040), s(1000)), fill=(70, 110, 70))
        for i, x in enumerate((120, 330, 640, 850)):
            hh = 280 if i in (1, 2) else 230
            d.rectangle((s(x), s(820 - hh), s(x + 60), s(820)), fill=(70, 65, 85))
            d.rectangle((s(x + 120), s(820 - hh), s(x + 180), s(820)), fill=(70, 65, 85))
            d.rectangle((s(x - 10), s(820 - hh - 40), s(x + 190), s(820 - hh)), fill=(70, 65, 85))
        d.rectangle((s(40), s(830), s(1040), s(1000)), fill=(70, 110, 70))
    elif kind == "idade":
        night(d, 40, 200, 1040, 1000)
        y = 620; x0, x1 = 110, 970
        d.rounded_rectangle((s(x0), s(y - 24), s(x1), s(y + 24)), radius=s(24), fill=(90, 80, 140))
        p = ease_out(min(1, u / 0.6)) * 0.46
        d.rounded_rectangle((s(x0), s(y - 24), s(x0 + (x1 - x0) * p), s(y + 24)), radius=s(24), fill=YELLOW)
        sx = x0 + (x1 - x0) * p
        sun(d, sx, y - 160, 60, gt)
        ctext(d, s(x0 + 30), s(y + 50), "0", s(50), WHITE)
        ctext(d, s(x1 - 60), s(y + 50), "~10 BI", s(50), WHITE)
        k = ease_back((u - 0.5) / 0.3)
        if k > 0: pill(d, 540, 900, 440, 90, "METADE DA VIDA", 50, bg=WHITE, k=k)
    elif kind == "poco":
        sky(d)
        d.rectangle((s(40), s(820), s(1040), s(1000)), fill=SAND)
        d.line([(s(540), s(200)), (s(540), s(1000))], fill=(255, 255, 255, 120), width=int(s(4)))
        # poço (sem sombra)
        d.rounded_rectangle((s(150), s(720), s(390), s(830)), radius=s(10), fill=(150, 120, 100))
        d.ellipse((s(170), s(700), s(370), s(750)), fill=(40, 60, 100))
        p = ease_out(min(1, u / 0.4))
        d.line([(s(270), s(260)), (s(270), s(260 + 460 * p))], fill=(255, 230, 120, 170), width=int(s(14)))
        ctext(d, s(270), s(870), "SEM SOMBRA", s(40), DARKT)
        # obelisco (com sombra)
        d.polygon([(s(640), s(820)), (s(680), s(500)), (s(720), s(820))], fill=(210, 190, 150))
        d.polygon([(s(680), s(460)), (s(660), s(500)), (s(700), s(500))], fill=(210, 190, 150))
        q = ease_out((u - 0.3) / 0.3)
        if q > 0: d.polygon([(s(640), s(820)), (s(720), s(820)), (s(720 + 160 * q), s(850)), (s(660 + 120 * q), s(850))], fill=(60, 50, 40, 160))
        sun(d, 860, 300, 50, gt)
        ctext(d, s(680), s(870), "SOMBRA", s(40), DARKT)
    if kind not in ("hook", "outro"):
        numpill(d, sc, u, x=480, y=280)
    paste_crow(img, s(crow[0]), s(crow[1]) + bob, s(crow[2]), gt, angle=tilt * 0.5, flip=True)
    return img.resize((W, LH), Image.LANCZOS)
L.illustration = C.illustration = E.illustration = P.illustration = G.illustration = illustration

def numpill(d, sc, u, x=540, y=290):
    k = ease_back((u - 0.15) / 0.12)
    if k > 0 and sc.get("num"):
        txt = sc["num"]; w = max(360, 46 * len(txt) + 90)
        pill(d, x, y, w, 120, txt, 70, k=k)

def frame_at(sc, sprites, lt, gt):
    fr = L.BG.copy(); fr.alpha_composite(L.rays(gt))
    dur = sc["dur"]; last = sc is SCENES[-1]
    out = 0 if last else ease_out((lt - (dur - 0.35)) / 0.35)
    ill = illustration(sc["kind"], lt, dur, gt)
    p = ease_back(lt / 0.55); a = min(1, lt / 0.3) * (1 - out)
    if p < 0.999: ill = ill.resize((max(1, int(W * p)), max(1, int(LH * p))), Image.BILINEAR)
    fr.alpha_composite(L.with_alpha(ill, a), (int((W - ill.width) / 2), int(LY + (LH - ill.height) / 2)))
    L.draw_parts(fr, gt)
    y = 290; gaps = [28, 30]
    for i, sp in enumerate(sprites):
        e = ease_out((lt - 0.08 - i * 0.13) / 0.5)
        al = e * (1 - out); dy = (1 - e) * 70 - out * 40
        if al > 0.01: fr.alpha_composite(L.with_alpha(sp, al), (70, int(y + dy)))
        y += sp.height + (gaps[i] if i < len(gaps) else 0)
    idx = SCENES.index(sc); d = ImageDraw.Draw(fr)
    if 1 <= idx <= N_FATOS:
        step = 940 / N_FATOS; sw = step - 6
        for k in range(N_FATOS):
            x0 = 70 + k * step
            d.rounded_rectangle((x0, 225, x0 + sw, 233), radius=4, fill=(255, 255, 255, 60))
            fw = sw if k + 1 < idx else (sw * min(1, lt / dur) if k + 1 == idx else 0)
            if fw > 0: d.rounded_rectangle((x0, 225, x0 + fw, 233), radius=4, fill=YELLOW)
    return fr.convert("RGB")
L.frame_at = C.frame_at = frame_at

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
