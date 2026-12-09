"""Vídeo LONGO (~6 min): 15 animais que vivem mais de 100 anos (08/12/2026).
Baseado em make_peixe.py / make_lua.py, com barra de progresso para N fatos.
Uso: python3 make_longo.py durs d0,d1,...,d16 [preview | i,j,...]"""
import math, sys, os
from PIL import Image, ImageDraw
import make_corvo as C
import make_lua as L
import make_elnino as E
import make_peixe as P
from make_corvo import (W, H, FPS, YELLOW, WHITE, SOFT, paste_crow, LH, LY, S2)
from make import ease_out, ease_back
from make_elnino import ctext, lerp
from make_peixe import s, pill, box, river, bubbles, fish, otolith

N_FATOS = 15
def F(i, kind, num, title, body):
    return dict(kind=kind, dur=20.0, label=f"FATO {i:02d} / {N_FATOS}", title=title, body=body, num=num)

SCENES = [
    dict(kind="hook", dur=15.0, label="EM ALTA", title="15 animais que vivem mais de 100 anos",
         body="O peixe de 130 anos viralizou. Mas ele nem chega perto do recorde!", num="130"),
    F(1, "proteu", "100+ ANOS", "Proteu: a salamandra das cavernas", "Cega e rosada. Aguentou até uns 10 anos sem comer no laboratório."),
    F(2, "tuatara", "111 ANOS", "Tuatara: pai aos 111 anos", "Um réptil da Nova Zelândia, de um grupo mais antigo que os lagartos."),
    F(3, "bufalo", "112 ANOS", "Peixe-búfalo", "112 anos nos EUA (2019). No Canadá, outros com mais de 125!"),
    F(4, "sucker", "130 ANOS", "O peixe que viralizou", "Os mais velhos nasceram antes do naufrágio do Titanic."),
    F(5, "esturjao", "~150 ANOS", "Esturjão", "Pescado no Canadá em 1953, com mais de 90 kg."),
    F(6, "tartaruga", "~194 ANOS", "Tartaruga de Santa Helena", "Nasceu por volta de 1832. O animal terrestre vivo mais velho."),
    F(7, "baleia", "~200 ANOS", "A baleia que vive 200 anos", "Baleia-da-groenlândia: já acharam arpões do século 19 nelas!"),
    F(8, "ourico", "200+ ANOS", "O ouriço que não envelhece", "Ouriço-do-mar-vermelho: os mais velhos quase não mostram sinais da idade."),
    F(9, "rockfish", "205 ANOS", "Um peixe do fundo do Pacífico", "Recorde de 205 anos, num peixe pescado no Alasca."),
    F(10, "verme", "250+ ANOS", "Verme de tubo do fundo do mar", "Sem boca nem estômago: bactérias fazem a comida dele."),
    F(11, "tubarao", "272 A 512 ANOS", "O tubarão mais velho do mundo", "Tubarão-da-groenlândia: cresce menos de 1 cm por ano!"),
    F(12, "molusco", "507 ANOS", "Um molusco de 507 anos", "Nasceu antes do descobrimento do Brasil! Achado na Islândia em 2006."),
    F(13, "coral", "4.000+ ANOS", "Coral-negro do Havaí", "Uma colônia de pólipos que começou na época das pirâmides."),
    F(14, "hidra", "NÃO ENVELHECE", "Hidra: sempre jovem?", "Em quase 10 anos de estudo, nenhum sinal de envelhecimento."),
    F(15, "agua", "IMORTAL?", "A água-viva imortal", "Quando envelhece, volta a ser jovem. E pode repetir isso!"),
    dict(kind="outro", dur=6.0, label="E AÍ?", title="Qual animal te surpreendeu mais?",
         body="Comenta aqui e segue pra mais curiosidades!", num=""),
]
L.SCENES = C.SCENES = E.SCENES = P.SCENES = SCENES

DEEP = (20, 50, 100); DEEP2 = (8, 15, 40)
CAVE = (70, 55, 60); CAVE2 = (35, 25, 35)
SKY = (120, 175, 230); GRASS = (90, 160, 80); GRASS2 = (60, 120, 55)
PINK = (245, 180, 185); PINK2 = (220, 140, 150)

def deep_sea(d, gt, top=200, bot=1000):
    box(d, 40, top, 1040, bot, DEEP, DEEP2)
    for i in range(18):
        x = 60 + (i * 97) % 960; y = top + 30 + ((i * 61 + gt * 12) % (bot - top - 60))
        d.ellipse((s(x - 3), s(y - 3), s(x + 3), s(y + 3)), fill=(200, 230, 255, 90))
    d.rounded_rectangle((s(40), s(bot - 90), s(1040), s(bot)), radius=s(20), fill=(60, 60, 80))

def cave(d, gt, top=200, bot=1000):
    box(d, 40, top, 1040, bot, CAVE, CAVE2)
    for i in range(9):
        x = 80 + i * 110; h = 60 + (i * 37) % 90
        d.polygon([(s(x - 30), s(top)), (s(x + 30), s(top)), (s(x), s(top + h))], fill=(95, 80, 85))
    d.rounded_rectangle((s(40), s(bot - 200), s(1040), s(bot)), radius=s(20), fill=(40, 80, 110))
    for k in range(4):
        y = bot - 180 + k * 40
        d.arc((s(100 + k * 90), s(y), s(260 + k * 90), s(y + 20)), 200, 340, fill=(255, 255, 255, 60), width=int(s(3)))

def land(d, gt, top=200, bot=1000):
    box(d, 40, top, 1040, bot - 260, SKY, (170, 210, 240))
    box(d, 40, bot - 260, 1040, bot, GRASS, GRASS2)
    d.ellipse((s(800), s(top + 50), s(920), s(top + 170)), fill=(255, 220, 100))

def salamander(d, cx, cy, sc, gt):
    w = math.sin(gt * 3)
    pts = []
    for k in range(30):
        t = k / 29; x = cx - 260 * sc + t * 520 * sc; y = cy + math.sin(t * 6 + gt * 3) * 14 * sc
        pts.append((x, y))
    for k, (x, y) in enumerate(pts):
        t = k / 29; r = (14 + 22 * math.sin(math.pi * min(1, t * 1.15))) * sc
        d.ellipse((s(x - r), s(y - r), s(x + r), s(y + r)), fill=PINK)
    hx, hy = pts[-1]
    d.ellipse((s(hx - 40 * sc), s(hy - 28 * sc), s(hx + 50 * sc), s(hy + 28 * sc)), fill=PINK)
    for j in range(3):  # brânquias
        d.line([(s(hx - 10 * sc), s(hy)), (s(hx - 30 * sc), s(hy - (30 + j * 12) * sc))], fill=(240, 110, 130), width=int(s(7 * sc)))
    for px in (0.3, 0.7):
        x, y = pts[int(px * 29)]
        d.line([(s(x), s(y)), (s(x - 10 * sc), s(y + 45 * sc))], fill=PINK2, width=int(s(8 * sc)))

def lizard(d, cx, cy, sc, gt):
    col = (110, 140, 80); col2 = (80, 105, 60)
    d.polygon([(s(cx - 120 * sc), s(cy)), (s(cx - 330 * sc), s(cy + 30 * sc + math.sin(gt * 2) * 10)), (s(cx - 120 * sc), s(cy + 30 * sc))], fill=col2)
    d.ellipse((s(cx - 150 * sc), s(cy - 55 * sc), s(cx + 120 * sc), s(cy + 45 * sc)), fill=col)
    d.ellipse((s(cx + 80 * sc), s(cy - 60 * sc), s(cx + 210 * sc), s(cy + 10 * sc)), fill=col)
    d.ellipse((s(cx + 160 * sc), s(cy - 45 * sc), s(cx + 180 * sc), s(cy - 25 * sc)), fill=(20, 20, 20))
    for k in range(10):  # crista
        x = cx - 120 * sc + k * 30 * sc
        d.polygon([(s(x), s(cy - 50 * sc)), (s(x + 12 * sc), s(cy - 85 * sc)), (s(x + 24 * sc), s(cy - 50 * sc))], fill=(230, 230, 210))
    for lx in (-100, 60):
        d.line([(s(cx + lx * sc), s(cy + 30 * sc)), (s(cx + (lx - 20) * sc), s(cy + 90 * sc))], fill=col2, width=int(s(16 * sc)))

def tortoise(d, cx, cy, sc, gt):
    hb = math.sin(gt) * 6 * sc
    d.ellipse((s(cx + 150 * sc), s(cy - 60 * sc + hb), s(cx + 260 * sc), s(cy + 10 * sc + hb)), fill=(150, 140, 110))
    d.ellipse((s(cx + 220 * sc), s(cy - 40 * sc), s(cx + 236 * sc), s(cy - 24 * sc)), fill=(20, 20, 20))
    for lx in (-150, -60, 60, 140):
        d.rounded_rectangle((s(cx + lx * sc), s(cy - 20 * sc), s(cx + (lx + 50) * sc), s(cy + 70 * sc)), radius=s(15 * sc), fill=(140, 130, 100))
    d.chord((s(cx - 220 * sc), s(cy - 200 * sc), s(cx + 200 * sc), s(cy + 120 * sc)), 180, 360, fill=(120, 95, 60))
    for k in range(5):
        x = cx - 170 * sc + k * 80 * sc
        d.regular_polygon((s(x + 10 * sc), s(cy - 80 * sc + abs(k - 2) * 20 * sc), s(32 * sc)), 6, fill=(150, 120, 75))
    d.rectangle((s(cx - 220 * sc), s(cy - 45 * sc), s(cx + 200 * sc), s(cy - 30 * sc)), fill=(95, 75, 50))

def whale(d, cx, cy, sc, gt):
    col = (45, 55, 75); belly = (200, 205, 215)
    d.ellipse((s(cx - 330 * sc), s(cy - 120 * sc), s(cx + 260 * sc), s(cy + 120 * sc)), fill=col)
    d.chord((s(cx + 60 * sc), s(cy - 150 * sc), s(cx + 340 * sc), s(cy + 110 * sc)), 270, 90, fill=col)
    d.polygon([(s(cx - 300 * sc), s(cy)), (s(cx - 450 * sc), s(cy - 90 * sc + math.sin(gt * 2) * 15)), (s(cx - 420 * sc), s(cy)), (s(cx - 450 * sc), s(cy + 90 * sc + math.sin(gt * 2) * 15))], fill=col)
    d.chord((s(cx - 250 * sc), s(cy - 20 * sc), s(cx + 250 * sc), s(cy + 120 * sc)), 0, 180, fill=belly)
    d.ellipse((s(cx + 180 * sc), s(cy - 10 * sc), s(cx + 200 * sc), s(cy + 10 * sc)), fill=WHITE)

def urchin(d, cx, cy, r, gt):
    for k in range(40):
        a = k / 40 * 2 * math.pi + gt * 0.2
        L_ = r * (1.7 + 0.15 * math.sin(k * 3 + gt * 2))
        d.line([(s(cx), s(cy)), (s(cx + math.cos(a) * L_), s(cy + math.sin(a) * L_))], fill=(200, 50, 60), width=int(s(6)))
    d.ellipse((s(cx - r), s(cy - r), s(cx + r), s(cy + r)), fill=(170, 30, 50))

def tubeworms(d, gt, base=900):
    for k in range(7):
        x = 160 + k * 110; h = 300 + (k * 53) % 200
        d.rounded_rectangle((s(x - 18), s(base - h), s(x + 18), s(base)), radius=s(16), fill=(235, 230, 215))
        for j in range(4):
            d.arc((s(x - 18), s(base - h + 40 + j * 70), s(x + 18), s(base - h + 60 + j * 70)), 0, 180, fill=(200, 190, 170), width=int(s(3)))
        py = base - h; sw = math.sin(gt * 2 + k) * 8
        for f_ in range(-3, 4):
            d.line([(s(x), s(py)), (s(x + f_ * 14 + sw), s(py - 60))], fill=(220, 40, 60), width=int(s(9)))

def clam(d, cx, cy, sc, rings):
    d.chord((s(cx - 230 * sc), s(cy - 220 * sc), s(cx + 230 * sc), s(cy + 200 * sc)), 180, 360, fill=(120, 90, 70))
    for k in range(1, rings + 1):
        f_ = k / (rings + 1)
        d.arc((s(cx - 230 * sc * f_), s(cy - 220 * sc * f_), s(cx + 230 * sc * f_), s(cy + 220 * sc * f_)), 180, 360, fill=(170, 140, 110), width=int(s(3)))
    d.rectangle((s(cx - 230 * sc), s(cy - 4 * sc), s(cx + 230 * sc), s(cy + 14 * sc)), fill=(80, 60, 45))
    d.ellipse((s(cx - 40 * sc), s(cy - 30 * sc), s(cx + 40 * sc), s(cy + 10 * sc)), fill=(90, 65, 50))

def coral(d, x, y, ang, ln, depth, gt):
    if depth == 0 or ln < 12:
        d.ellipse((s(x - 9), s(y - 9), s(x + 9), s(y + 9)), fill=(255, 190, 80)); return
    sw = math.sin(gt * 1.2 + depth) * 0.04
    x2 = x + math.cos(ang + sw) * ln; y2 = y - math.sin(ang + sw) * ln
    d.line([(s(x), s(y)), (s(x2), s(y2))], fill=(25, 20, 25), width=int(s(4 + depth * 2.5)))
    coral(d, x2, y2, ang + 0.45, ln * 0.74, depth - 1, gt)
    coral(d, x2, y2, ang - 0.4, ln * 0.74, depth - 1, gt)

def hydra(d, cx, base, sc, gt):
    col = (120, 200, 120)
    top = base - 420 * sc
    d.polygon([(s(cx - 30 * sc), s(base)), (s(cx + 30 * sc), s(base)), (s(cx + 40 * sc), s(top)), (s(cx - 40 * sc), s(top))], fill=col)
    d.ellipse((s(cx - 55 * sc), s(base - 20 * sc), s(cx + 55 * sc), s(base + 20 * sc)), fill=(100, 170, 100))
    for k in range(6):
        a0 = math.pi * (0.15 + 0.7 * k / 5)
        pts = []
        for j in range(12):
            t = j / 11
            a = a0 + math.sin(gt * 2 + k + t * 3) * 0.25 * t
            pts.append((s(cx + math.cos(a) * 260 * sc * t), s(top - math.sin(a) * 260 * sc * t)))
        d.line(pts, fill=col, width=int(s(10 * sc)), joint="curve")
    d.ellipse((s(cx - 40 * sc), s(top - 30 * sc), s(cx + 40 * sc), s(top + 30 * sc)), fill=col)

def jelly(d, cx, cy, r, gt, a=200):
    pul = 1 + math.sin(gt * 3) * 0.06
    for k in range(9):
        x = cx - r * 0.8 + k * r * 0.2
        pts = [(s(x + math.sin(gt * 2 + j * 0.6 + k) * 12), s(cy + j * 22)) for j in range(14)]
        d.line(pts, fill=(255, 200, 220, a), width=int(s(4)), joint="curve")
    d.chord((s(cx - r * pul), s(cy - r * 0.9), s(cx + r * pul), s(cy + r * 0.5)), 180, 360, fill=(255, 170, 200, a))
    d.ellipse((s(cx - r * 0.35), s(cy - r * 0.45), s(cx + r * 0.35), s(cy - r * 0.05)), fill=(255, 110, 120, a))

def polyp(d, cx, base, sc, gt):
    d.rectangle((s(cx - 12 * sc), s(base - 120 * sc), s(cx + 12 * sc), s(base)), fill=(255, 190, 210))
    for k in range(5):
        a = math.pi * (0.2 + 0.6 * k / 4)
        d.line([(s(cx), s(base - 120 * sc)), (s(cx + math.cos(a) * 60 * sc), s(base - 120 * sc - math.sin(a) * 60 * sc))], fill=(255, 190, 210), width=int(s(5 * sc)))

def numpill(d, sc, u, x=540, y=290):
    k = ease_back((u - 0.15) / 0.12)
    if k > 0 and sc.get("num"):
        txt = sc["num"]; w = max(360, 46 * len(txt) + 90)
        pill(d, x, y, w, 120, txt, 70, k=k)

def illustration(kind, lt, dur, gt):
    lw, lh = W * S2, LH * S2
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(img, "RGBA")
    bob = math.sin(gt * 1.8) * 14 * S2; tilt = math.sin(gt * 0.9) * 6; u = lt / dur
    sc = next(x for x in SCENES if x["kind"] == kind)
    g = ease_back(min(1, lt / 1.2)); g = max(0.01, g)
    crow = (930, 870, 220)
    if kind == "hook":
        river(d, gt, 220, 960)
        fish(d, 440, 600, 1.1 * g, gt, beard=True)
        bubbles(d, gt, 700, 560)
        k = ease_back((lt - 1.2) / 0.6)
        if k > 0: pill(d, 430, 360, 420, 120, "130 ANOS", 74, k=k)
        if lt > 6:
            k2 = ease_back((lt - 6) / 0.6)
            pill(d, 520, 860, 640, 110, "NEM É O RECORDE!", 62, bg=WHITE, k=k2)
        crow = (900, 380, 260)
    elif kind == "outro":
        deep_sea(d, gt, 300, 1000)
        jelly(d, 300, 520, 90, gt); urchin(d, 600, 840, 40, gt); fish(d, 640, 560, 0.45, gt)
        crow = (860, 180, 300)
    elif kind == "proteu":
        cave(d, gt); salamander(d, 480, 700, 0.9 * g, gt)
    elif kind == "tuatara":
        land(d, gt); lizard(d, 470, 720, 1.0 * g, gt)
    elif kind == "bufalo":
        river(d, gt, 200); fish(d, 470, 640, 1.0 * g, gt, col=(150, 120, 90), col2=(110, 85, 60))
    elif kind == "sucker":
        river(d, gt, 200); fish(d, 470, 640, 1.0 * g, gt, beard=True); bubbles(d, gt, 720, 600, 5)
    elif kind == "esturjao":
        river(d, gt, 200); fish(d, 480, 640, 1.15 * g, gt, col=(120, 125, 120), col2=(85, 90, 85))
        for k in range(7):
            x = 380 + k * 45
            d.polygon([(s(x), s(600)), (s(x + 12), s(580)), (s(x + 24), s(600))], fill=(220, 220, 200))
    elif kind == "tartaruga":
        land(d, gt); tortoise(d, 470, 760, 1.05 * g, gt)
    elif kind == "baleia":
        deep_sea(d, gt); whale(d, 520, 620, 0.95 * g, gt)
        if u > 0.5:
            d.polygon([(s(330), s(560)), (s(380), s(540)), (s(370), s(575))], fill=(220, 220, 200))
    elif kind == "ourico":
        deep_sea(d, gt); urchin(d, 480, 660, 110 * g, gt)
    elif kind == "rockfish":
        deep_sea(d, gt); fish(d, 470, 620, 1.0 * g, gt, col=(210, 80, 60), col2=(160, 50, 40))
    elif kind == "verme":
        deep_sea(d, gt)
        for k in range(5):
            y = 900 - ((gt * 60 + k * 70) % 500)
            d.ellipse((s(900 - 20 + k * 6), s(y - 20), s(900 + 20 + k * 6), s(y + 20)), fill=(60, 50, 40, 150))
        if g > 0.3: tubeworms(d, gt)
    elif kind == "tubarao":
        deep_sea(d, gt); fish(d, 480, 620, 1.35 * g, gt, col=(95, 105, 110), col2=(70, 78, 82))
    elif kind == "molusco":
        deep_sea(d, gt); clam(d, 480, 760, 1.2 * g, int(min(1, u / 0.6) * 16))
    elif kind == "coral":
        deep_sea(d, gt)
        if g > 0.2:
            coral(d, 480, 920, math.pi / 2, 170 * min(1, g), 7, gt)
    elif kind == "hidra":
        cave(d, gt) if False else river(d, gt, 200)
        hydra(d, 480, 900, 1.0 * g, gt)
    elif kind == "agua":
        deep_sea(d, gt)
        ph = (lt / 4.0) % 2
        if ph < 1:
            jelly(d, 470, 560, 150 * g, gt)
            d.ellipse((s(700), s(820), s(760), s(870)), fill=(255, 255, 255, 0))
        else:
            k = ph - 1
            jelly(d, 470, 560, 150 * (1 - k), gt, a=int(200 * (1 - k)))
            polyp(d, 470, 910, 1.0 + 0.8 * k, gt)
    if kind not in ("hook", "outro"):
        numpill(d, sc, u, x=480, y=280)
    paste_crow(img, s(crow[0]), s(crow[1]) + bob, s(crow[2]), gt, angle=tilt * 0.5, flip=True)
    return img.resize((W, LH), Image.LANCZOS)
L.illustration = C.illustration = E.illustration = P.illustration = illustration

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
