#!/usr/bin/env python3
"""Intro Aquela Galera - The Fighting Game (video, 1280x720, 30fps, 15s).
Usa SOMENTE sprites existentes do jogo (mesma proporcao, sem rosto inventado,
sem raposa) + logo oficial. Cenario da praca desenhado por codigo.
Cena: show de metal lotado na praca a noite, os 11 amigos curtindo
(Darkness, Batuta, Nuscas, Piu, Alex, Mushi + Joao, Jonathan, Rafael,
Gil e PV com o visual PROVISORIO do jogo, rotulado internamente --
sem rosto aprovado inventado), Alex agride o Mushi do nada, todos
reagem preocupados, camera sobe pro ceu/lua, titulo vem pro centro,
'TOQUE NA TELA OU APERTE START'. Sem escrito/legenda no canto.
"""
import math, os, random, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.expanduser("~/workspace/jogo-luta-3ds/mobile")
OUT = os.path.join(ROOT, "intro-video")
SPR = os.path.join(ROOT, "app/src/main/assets/sprites")
W, H, FPS, DUR = 1280, 720, 30, 15.0
random.seed(7)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def font(sz, bold=True): return ImageFont.truetype(FB if bold else FR, sz)

# ---------- sprites (cache, escala unica = proporcao do Darkness) ----------
_cache = {}
# fator de altura da pose (mesmo criterio do jogo): altura desenhada
# igual pra todos, escala uniforme sem deformar o sprite aprovado
FATOR_POSE = {"idle": 1.0, "idle2": 1.0, "taunt": 0.98, "vitoria": 1.0,
              "bloquear": 1.016, "andar": 1.0, "correr": 0.959,
              "pular": 0.939, "soco": 0.92, "hit": 0.93, "cair": 0.484,
              "tonto": 1.0}
def sprite(folder, pose, flip=False, altura=252):
    key = (folder, pose, flip, altura)
    if key not in _cache:
        im = Image.open(f"{SPR}/{folder}/skin1/{pose}.png").convert("RGBA")
        alvo = max(1, int(altura * FATOR_POSE.get(pose, 1.0)))
        larg = max(1, int(alvo * im.width / im.height))
        im = im.resize((larg, alvo), Image.LANCZOS)
        if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
        _cache[key] = im
    return _cache[key]

LOGO = Image.open(os.path.join(ROOT, "app/src/main/assets/logo.png")).convert("RGBA")
STARS = [(random.uniform(0, W), random.uniform(0, 460), random.uniform(0.6, 2.2),
          random.uniform(0, 6.28)) for _ in range(190)]
BUILDINGS = []
x = -20
while x < W + 40:
    bw, bh = random.randint(70, 150), random.randint(90, 230)
    BUILDINGS.append((x, bw, bh, [(random.uniform(8, bw-14), random.uniform(12, bh-16))
                                  for _ in range(random.randint(4, 12))]))
    x += bw + random.randint(4, 26)

def lerp(a, b, t): return a + (b - a) * t
def clamp01(t): return max(0.0, min(1.0, t))
def ease(t): t = clamp01(t); return t*t*(3-2*t)
def ease_out_back(t):
    t = clamp01(t); c = 1.70158
    return 1 + (c+1)*(t-1)**3 + c*(t-1)**2

# ---------- ceu ----------
def draw_sky(t, cam):
    img = Image.new("RGB", (W, H), (10, 8, 34))
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        k = y / H
        d.line([(0, y), (W, y)], fill=(int(lerp(8, 44, k)), int(lerp(6, 16, k)),
                                       int(lerp(38, 74, k))))
    # estrelas (parallax lento na subida da camera)
    for sx, sy, r, ph in STARS:
        yy = sy + cam * 90
        if yy > H: continue
        a = int(120 + 110 * math.sin(t*2.2 + ph))
        d.ellipse([sx-r, yy-r, sx+r, yy+r], fill=(230, 235, 255, max(30, a)))
    # lua: nasce no canto, vem pro centro atras do titulo
    mx = lerp(1090, 640, ease(cam)); my = lerp(118, 300, ease(cam))
    mr = lerp(56, 205, ease(cam))
    for i in range(5, 0, -1):
        d.ellipse([mx-mr-i*16, my-mr-i*16, mx+mr+i*16, my+mr+i*16],
                  fill=(150, 120, 255, 10))
    d.ellipse([mx-mr, my-mr, mx+mr, my+mr], fill=(238, 236, 250, 255))
    for cx, cy, cr in [(-0.35, -0.2, 0.16), (0.25, 0.3, 0.12), (0.45, -0.35, 0.09),
                       (-0.1, 0.45, 0.1), (0.05, -0.05, 0.07)]:
        d.ellipse([mx+cx*mr-cr*mr, my+cy*mr-cr*mr, mx+cx*mr+cr*mr, my+cy*mr+cr*mr],
                  fill=(205, 200, 228, 255))
    # nuvens passando
    for i, (cy, sp, sc) in enumerate([(90, 14, 1.0), (170, 9, 1.4), (60, 18, 0.8)]):
        cx = ((t*sp + i*520) % (W+420)) - 210
        yy = cy + cam*140
        for ox, oy, r in [(0, 0, 46), (52, 8, 36), (-54, 10, 34), (16, -16, 34)]:
            d.ellipse([cx+(ox-r)*sc, yy+(oy-r*0.45)*sc, cx+(ox+r)*sc, yy+(oy+r*0.45)*sc],
                      fill=(38, 30, 74, 120))
    # predios ao fundo (somem com a subida)
    base = 512 + cam * 760
    if base < H + 260:
        for bx, bw, bh, wins in BUILDINGS:
            d.rectangle([bx, base-bh, bx+bw, base], fill=(16, 12, 38, 255))
            for wx, wy in wins:
                d.rectangle([bx+wx, base-bh+wy, bx+wx+6, base-bh+wy+8],
                            fill=(255, 196, 90, 170))
    return img

# ---------- praca / palco ----------
def draw_scene(t, impact):
    """Camada da praca (transparente), pra camera poder subir."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img, "RGBA")
    gy = 648  # chao onde a turma pisa
    # arvores
    for tx in (60, 190, 1090, 1225):
        d.rectangle([tx-7, 400, tx+7, 560], fill=(24, 16, 30, 255))
        for ox, oy, r in [(0, 0, 78), (-52, 34, 56), (54, 36, 58), (0, -52, 60)]:
            d.ellipse([tx+ox-r, 372+oy-r, tx+ox+r, 372+oy+r], fill=(16, 42, 34, 255))
    # palco
    d.rectangle([330, 452, 950, 540], fill=(30, 20, 52, 255))          # tablado
    d.rectangle([330, 452, 950, 466], fill=(88, 40, 140, 255))
    d.rectangle([352, 238, 928, 452], fill=(20, 14, 44, 235))          # fundo
    for i in range(9):  # cortina de luzinhas verticais
        lx = 386 + i*64
        col = [(168, 60, 255), (255, 46, 80), (60, 200, 255)][i % 3]
        a = 60 if impact else int(70 + 60*math.sin(t*6 + i*1.3))
        d.line([(lx, 248), (lx, 446)], fill=col+(max(18, a),), width=5)
    # trelica + banner
    d.rectangle([318, 196, 962, 232], fill=(24, 18, 46, 255))
    for i in range(17):
        lx = 330 + i*38
        d.line([(lx, 232), (lx+19, 196)], fill=(110, 90, 170, 255), width=3)
        d.line([(lx+19, 196), (lx+38, 232)], fill=(110, 90, 170, 255), width=3)
    d.rectangle([318, 196, 962, 200], fill=(150, 130, 210, 255))
    for px in (330, 938):
        d.rectangle([px, 196, px+12, 540], fill=(24, 18, 46, 255))
    banner = "SHOW DE METAL"
    bf = font(54)
    tw = d.textlength(banner, font=bf)
    pulse = 0.75 + 0.25*math.sin(t*6.8)
    for off, col in [(3, (255, 30, 70, 200)), (0, (255, 235, 245, 255))]:
        d.text(((W-tw)/2+off, 252+off), banner, font=bf,
               fill=col if not impact else (255, 120, 120, 255))
    d.rectangle([(W-tw)/2-26, 244, (W+tw)/2+26, 322], outline=(255, 46, 80, int(200*pulse)), width=4)
    # silhuetas da banda (de costas/sem rosto: so sombra no palco)
    bob = 0 if impact else abs(math.sin(t*6.8))*7
    for bx, flip in [(470, 1), (640, 1), (810, -1)]:
        by = 452 - bob
        d.ellipse([bx-17, by-150, bx+17, by-116], fill=(8, 6, 20, 255))       # cabeca (sombra)
        d.polygon([(bx-24, by-118), (bx+24, by-118), (bx+16, by-38), (bx-16, by-38)],
                  fill=(8, 6, 20, 255))                                        # tronco
        d.line([(bx-10, by-40), (bx-20, by)], fill=(8, 6, 20, 255), width=13) # pernas
        d.line([(bx+10, by-40), (bx+22, by)], fill=(8, 6, 20, 255), width=13)
        gx, gy2 = bx + 44*flip, by - 66                                        # guitarra (sombra)
        d.ellipse([gx-30, gy2-20, gx+30, gy2+24], fill=(10, 8, 24, 255))
        d.line([(gx, gy2), (gx+58*flip, gy2-34)], fill=(10, 8, 24, 255), width=9)
        d.line([(bx+14*flip, by-104), (gx, gy2)], fill=(8, 6, 20, 255), width=11)
    # bateria (sombra) atras do centro
    d.ellipse([596, 356, 684, 444], fill=(12, 9, 28, 255))
    d.ellipse([596, 356, 684, 444], outline=(120, 90, 190, 255), width=4)
    for cx in (566, 714):
        d.ellipse([cx-42, 330, cx+42, 348], fill=(150, 130, 80, 255))
    # caixas de som
    for sx in (238, 968):
        for i in range(3):
            sy = 452 - i*76
            d.rounded_rectangle([sx, sy-72, sx+74, sy], 8, fill=(18, 14, 38, 255),
                                outline=(110, 84, 180, 255), width=3)
            vib = 0 if impact else math.sin(t*27 + i)*2.2
            d.ellipse([sx+14+vib, sy-60, sx+60+vib, sy-14], outline=(168, 120, 255, 255), width=4)
            d.ellipse([sx+28+vib, sy-46, sx+46+vib, sy-28], fill=(90, 60, 160, 255))
    # feixes de luz varrendo
    if not impact:
        for i, (ox, col) in enumerate([(360, (168, 60, 255)), (640, (255, 46, 80)),
                                       (920, (60, 200, 255))]):
            ang = math.sin(t*1.7 + i*2.1) * 0.62
            ex, ey = ox + math.sin(ang)*560, 214 + math.cos(ang)*470
            d.polygon([(ox, 214), (ex-95, ey), (ex+95, ey)], fill=col+(34,))
            d.ellipse([ox-13, 201, ox+13, 227], fill=col+(255,))
    # varal de luzinhas da praca
    for (x0, x1, sag) in [(0, 420, 56), (420, 860, 64), (860, 1280, 56)]:
        pts = []
        for i in range(41):
            k = i/40
            pts.append((lerp(x0, x1, k), 128 + math.sin(k*math.pi)*sag))
        d.line(pts, fill=(60, 48, 96, 255), width=3)
        for i in range(1, 10):
            k = i/10
            lx, ly = lerp(x0, x1, k), 128 + math.sin(k*math.pi)*sag
            col = [(255, 196, 90), (255, 90, 140), (140, 220, 255)][i % 3]
            a = 90 if impact else int(170 + 80*math.sin(t*7 + i*2 + x0))
            d.ellipse([lx-11, ly-2, lx+11, ly+20], fill=col+(max(40, a//3),))
            d.ellipse([lx-5, ly+2, lx+5, ly+14], fill=col+(max(70, a),))
    # chao da praca em perspectiva, refletindo as luzes
    d.rectangle([0, 540, W, H], fill=(22, 16, 44, 255))
    for i in range(13):
        y = 540 + i*i*1.35
        if y > H: break
        d.line([(0, y), (W, y)], fill=(70, 52, 130, 160), width=2)
    for i in range(-8, 9):
        d.line([(640 + i*46, 540), (640 + i*190, H)], fill=(70, 52, 130, 130), width=2)
    for i, col in enumerate([(168, 60, 255), (255, 46, 80), (60, 200, 255)]):
        rx = 380 + i*260 + (0 if impact else math.sin(t*1.7 + i*2.1)*120)
        d.polygon([(rx-70, 548), (rx+70, 548), (rx+130, H), (rx-130, H)], fill=col+(26,))
    # teloes laterais com equalizador animado
    for tx in (36, 1128):
        d.rounded_rectangle([tx, 250, tx+116, 430], 10, fill=(14, 10, 34, 240),
                            outline=(139, 92, 246, 255), width=3)
        for b in range(6):
            bh = 24 if impact else 24 + abs(math.sin(t*6.8 + b*1.4 + tx))*96
            col = [(168, 60, 255), (255, 46, 80), (60, 200, 255)][b % 3]
            d.rectangle([tx+12+b*17, 414-bh, tx+24+b*17, 414], fill=col+(220,))
    # fumaca do palco + confete caindo (show lotado/festa)
    for i in range(7):
        fx = 240 + i*130 + math.sin(t*0.7 + i*2.0)*36
        d.ellipse([fx-90, 486, fx+90, 548], fill=(190, 180, 230, 26 if not impact else 14))
    if not impact:
        for i in range(70):
            cx2 = (i*173.3 + t*(18 + i % 5*7)) % W
            cy2 = (i*97.7 + t*(46 + i % 7*11)) % 560
            col = [(255, 214, 64), (255, 90, 140), (140, 220, 255), (168, 255, 140)][i % 4]
            d.rectangle([cx2, cy2, cx2+7, cy2+4], fill=col+(190,))
    # plateia ao fundo nas laterais (cabecas/maos, sem rosto)
    for i in range(34):
        hx = 18 + (i*76) % 1244
        hy = 566 + (i % 3)*16
        bob2 = 0 if impact else abs(math.sin(t*6.8 + i*1.3))*6
        d.ellipse([hx-13, hy-13-bob2, hx+13, hy+13-bob2], fill=(16, 12, 34, 235))
        if i % 3 == 0 and not impact:
            d.line([(hx+10, hy-bob2), (hx+22, hy-34-bob2)], fill=(16, 12, 34, 235), width=7)
    return img

def crowd(img, t, impact):
    """Publico de costas em primeiro plano (silhuetas, sem rosto)."""
    d = ImageDraw.Draw(img, "RGBA")
    random.seed(11)
    heads = [(random.uniform(-30, W+30), random.uniform(690, 714), random.uniform(24, 40))
             for _ in range(48)]
    for n, (hx, hy, r) in enumerate(heads):
        bob = 0 if impact else abs(math.sin(t*6.8 + hx*0.05))*9
        d.ellipse([hx-r, hy-r-bob, hx+r, hy+r-bob], fill=(10, 7, 24, 255))
        d.rectangle([hx-r*1.25, hy+r*0.4-bob, hx+r*1.25, H+10], fill=(10, 7, 24, 255))
        if n % 3 == 0 and not impact:  # mao pro alto fazendo chifrinho
            hx2, hy2 = hx + r*1.1, hy - r*2.5 - bob
            d.line([(hx+r*0.7, hy-bob), (hx2, hy2)], fill=(10, 7, 24, 255), width=13)
            d.line([(hx2, hy2), (hx2-9, hy2-22)], fill=(10, 7, 24, 255), width=7)
            d.line([(hx2, hy2), (hx2+11, hy2-20)], fill=(10, 7, 24, 255), width=7)
        if n % 4 == 1 and not impact:  # celular gravando com luzinha
            px, py = hx - r*1.5, hy - r*2.7 - bob
            d.line([(hx-r*0.7, hy-bob), (px+8, py+26)], fill=(10, 7, 24, 255), width=11)
            d.rounded_rectangle([px, py, px+17, py+30], 3, fill=(24, 20, 44, 255),
                                outline=(190, 220, 255, 255), width=2)
            d.rectangle([px+3, py+4, px+14, py+24], fill=(170, 215, 255, 235))

def paste_char(img, folder, pose, cx, ground, flip=False, dy=0, alpha=255,
               altura=252, rot=0.0):
    im = sprite(folder, pose, flip, altura)
    if rot:
        im = im.rotate(rot, expand=True, resample=Image.BILINEAR)
    if alpha < 255:
        im = im.copy(); im.putalpha(im.getchannel("A").point(lambda a: a*alpha//255))
    d = ImageDraw.Draw(img, "RGBA")
    d.ellipse([cx-52, ground-11, cx+52, ground+11], fill=(0, 0, 0, 110))
    img.alpha_composite(im, (int(cx - im.width/2), int(ground - im.height + dy)))

def name_tag(img, cx, ground, nome, alpha):
    """Plaquinha com o nome sob os pes (nao e legenda de canto)."""
    if alpha <= 0: return
    d = ImageDraw.Draw(img, "RGBA")
    f = font(17)
    tw = d.textlength(nome, font=f)
    x0, x1, y0, y1 = cx-tw/2-10, cx+tw/2+10, ground+8, ground+34
    d.rounded_rectangle([x0, y0, x1, y1], 9, fill=(16, 10, 38, int(215*alpha)),
                        outline=(168, 60, 255, int(255*alpha)), width=2)
    d.text((cx-tw/2, y0+4), nome, font=f, fill=(255, 255, 255, int(255*alpha)))

def notes(img, t, impact):
    d = ImageDraw.Draw(img, "RGBA")
    f = font(40)
    for i in range(9):
        k = ((t*0.16 + i/9) % 1.0)
        nx = 300 + i*86 + math.sin(t*2 + i*2.4)*26
        ny = 470 - k*300
        a = int(230 * math.sin(k*math.pi)) if not impact else int(90*(1-k))
        col = [(255, 210, 90), (255, 120, 190), (140, 230, 255)][i % 3]
        d.text((nx, ny), "♪" if i % 2 else "♫", font=f, fill=col+(max(0, a),))

def caption(img, title, sub, alpha):
    if alpha <= 0: return
    d = ImageDraw.Draw(img, "RGBA")
    d.polygon([(36, 34), (470, 34), (436, 118), (36, 118)], fill=(16, 10, 38, int(215*alpha)))
    d.polygon([(36, 34), (470, 34), (466, 46), (36, 46)], fill=(168, 60, 255, int(255*alpha)))
    d.text((58, 50), title, font=font(34), fill=(255, 255, 255, int(255*alpha)))
    d.text((58, 90), sub, font=font(21, False), fill=(216, 200, 255, int(255*alpha)))

def bubble(img, cx, top, text, alpha=1.0):
    d = ImageDraw.Draw(img, "RGBA")
    f = font(27)
    tw = d.textlength(text, font=f)
    x0, x1, y0, y1 = cx-tw/2-18, cx+tw/2+18, top, top+48
    d.rounded_rectangle([x0, y0, x1, y1], 14, fill=(255, 255, 255, int(245*alpha)),
                        outline=(30, 20, 60, int(255*alpha)), width=3)
    d.polygon([(cx-10, y1-2), (cx+12, y1-2), (cx, y1+20)], fill=(255, 255, 255, int(245*alpha)))
    d.text((cx-tw/2, y0+8), text, font=f, fill=(24, 16, 48, int(255*alpha)))

def bang(img, cx, top, scale=1.0):
    d = ImageDraw.Draw(img, "RGBA")
    f = font(int(52*scale))
    d.text((cx-10*scale, top), "!", font=f, fill=(255, 214, 64, 255),
           stroke_width=5, stroke_fill=(120, 30, 0, 255))

# turma completa: pasta, x, vira pra esquerda?, nome na plaquinha
# Joao/Jonathan/Rafael/Gil/PV: visual PROVISORIO do jogo (interno),
# sem rosto aprovado inventado -- trocar quando a folha for aprovada
TURMA = [("guigo", 72, False, "DARKNESS"), ("rodolpho", 184, False, "BATUTA"),
         ("nuscas", 296, False, "NUSCAS"), ("piu", 408, False, "PIU"),
         ("joao", 520, False, "JOAO"), ("alex", 632, False, "ALEX"),
         ("mushi", 744, True, "MUSHI"), ("jonathan", 856, True, "JONATHAN"),
         ("rafael", 968, True, "RAFAEL"), ("gil", 1080, True, "GIL"),
         ("pv", 1192, True, "PV")]
GY = 632

def frame(t):
    impact = 6.0 <= t < 9.2
    cam = ease((t - 9.2) / 2.2) if t > 9.2 else 0.0
    img = draw_sky(t, cam).convert("RGBA")
    scene = draw_scene(t, impact)
    sd = ImageDraw.Draw(scene, "RGBA")

    plaquinhas = []
    # ---- posicoes/poses da turma por fase ----
    # curtindo: ciclo de poses de festa no ritmo (taunt/vitoria/
    # pular/idle), pulinho e balanco proprios de cada um;
    # soco do Alex: todos recuam/protegem e depois chegam perto
    # preocupados. Mesma altura desenhada pra todos.
    # Mushi desenhado por ultimo: nao some atras do Jonathan
    for idx, (folder, x, flip, nome) in sorted(
            enumerate(TURMA), key=lambda e: e[1][0] == "mushi"):
        pose, dx, dy, fl, rot = "idle", 0, 0, flip, 0.0
        altura = 252 if idx % 2 == 0 else 240
        chao = GY if idx % 2 == 0 else GY - 14
        beat = math.sin(t*6.8 + idx*1.15)
        if t < 4.8:  # curtindo o show lotado
            ciclo = ["taunt", "vitoria", "idle", "taunt", "pular", "idle"]
            pose = ciclo[int(t*2.17 + idx*0.83) % len(ciclo)]
            dy = -abs(beat)*16
            dx = math.sin(t*3.4 + idx*1.7)*7
            rot = math.sin(t*6.8 + idx*1.15)*3.2
            fl = False if x < 700 else True
            if folder == "mushi": fl = False
        elif t < 6.0:  # Alex para, encara o Mushi e arma o soco
            if folder == "alex":
                k = ease((t-4.8)/0.7)
                dx, pose, fl = 52*k, ("taunt" if t < 5.8 else "bloquear"), False
                rot = -4*k
            elif folder == "mushi":
                pose, fl = "taunt", False
                dy = -abs(math.sin(t*6.8))*14
            else:
                if t < 5.3:
                    dy = -abs(math.sin(t*6.8 + idx))*11
                    pose = "taunt" if idx % 2 else "vitoria"
                    fl = x > 700
                else:  # param e olham pro Alex/Mushi
                    pose, fl = "idle", x > 700
                    rot = 2.5 if x < 700 else -2.5
        elif t < 6.45:  # impacto: Mushi voa, todos recuam
            if folder == "alex": dx, pose, fl, rot = 60, "soco", False, -3
            elif folder == "mushi":
                k = (t-6.0)/0.45
                dx, dy, pose, fl = 56*ease(k), -42*math.sin(k*math.pi), "hit", True
                rot = -14*k
            else:
                pose = "bloquear"
                dx = -20 if x < 700 else 20
                dy = -8
                fl = x > 700
        elif t < 9.2:  # todos preocupados, chegando perto
            k = ease((t-6.45)/0.9)
            if folder == "mushi":
                dx, pose, fl = 42, ("cair" if t < 7.6 else "tonto"), True
                if t >= 7.6: dy = -5*math.sin((t-7.6)*7); rot = math.sin((t-7.6)*7)*4
            elif folder == "alex":
                dx, pose, fl, rot = 52, "taunt", False, 3
            else:
                perto = 30 if x < 700 else -20
                dx = perto * k
                pose = "bloquear" if t < 7.3 else ("idle" if idx % 2 else "bloquear")
                dy = -abs(math.sin(t*5.2 + idx))*4
                fl = x > 700
        else:  # camera sobe: turma olhando pra cima
            pose, fl = "idle", x > 700
            if folder == "mushi": dx, pose, fl = 42, "tonto", True
            if folder == "alex": dx, pose, fl = 52, "taunt", False
            if folder not in ("mushi", "alex"):
                dx = 30 if x < 700 else -20
        paste_char(scene, folder, pose, x+dx, chao, flip=fl, dy=dy,
                   altura=altura, rot=rot)
        alfa_nome = clamp01((t-0.3)/0.5) * (1.0 if t < 4.8 else 0.55)
        if t < 9.2:
            plaquinhas.append((x+dx, chao, nome, alfa_nome))

    notes(scene, t, impact and t < 7.0)

    # POW do impacto
    if 6.0 <= t < 6.7:
        k = (t-6.0)/0.7
        cx, cy, r = 744-52, GY-210, 46 + 74*ease(k)
        pts = []
        for i in range(24):
            ang = i*math.pi/12
            rr = r if i % 2 == 0 else r*0.48
            pts.append((cx+math.cos(ang)*rr, cy+math.sin(ang)*rr*0.82))
        sd.polygon(pts, fill=(255, 214, 64, int(255*(1-k*0.55))),
                   outline=(255, 70, 40, 255), width=5)
        f = font(int(44+22*ease(k)))
        tw = sd.textlength("POW!", font=f)
        sd.text((cx-tw/2, cy-30), "POW!", font=f, fill=(190, 20, 30, 255),
                stroke_width=3, stroke_fill=(255, 255, 255, 255))
        for i in range(10):  # linhas de velocidade
            ang = i*0.63 + 0.3
            sd.line([(cx+math.cos(ang)*r*0.9, cy+math.sin(ang)*r*0.75),
                     (cx+math.cos(ang)*r*1.7, cy+math.sin(ang)*r*1.4)],
                    fill=(255, 255, 255, int(200*(1-k))), width=5)

    # reacoes / falas
    if 6.25 <= t < 9.2:
        for folder, x, flip, nome in TURMA:
            if folder in ("alex", "mushi"): continue
            xx = x + (30 if x < 700 else -20)
            bang(scene, xx+42, GY-292, 0.85 + 0.15*math.sin(t*10+x))
        if 6.7 <= t < 7.9: bubble(scene, 470, GY-330, "Mushi?!")
        if 7.5 <= t < 8.7: bubble(scene, 250, GY-330, "Alex, para!")
        if 8.1 <= t < 9.2: bubble(scene, 1010, GY-330, "Que isso, cara?!")

    # camera sobe: praca desce e sai de quadro
    off = int(cam * 780)
    shake = (random.randint(-7, 7), random.randint(-5, 5)) if 6.0 <= t < 6.35 else (0, 0)
    img.alpha_composite(scene, (shake[0], off + shake[1]))
    fg = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    crowd(fg, t, impact)
    img.alpha_composite(fg, (0, int(cam*900)))
    for px, pchao, pnome, palfa in plaquinhas:
        name_tag(img, px, pchao + off, pnome, palfa)

    # 2026-12-22 Guigo: SEM escrito/legenda no canto em nenhuma
    # fase -- cena limpa, final lua/logo/titulo mantido

    # ---- titulo vindo pro centro ----
    if t >= 11.0:
        k = ease_out_back((t-11.0)/1.1)
        lw = int(980 * lerp(0.35, 1.0, k))
        lh = int(lw * LOGO.height / LOGO.width)
        logo = LOGO.resize((lw, lh), Image.LANCZOS)
        halo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        hd = ImageDraw.Draw(halo)
        hd.ellipse([640-lw*0.62, 318-lh*0.78, 640+lw*0.62, 318+lh*0.78],
                   fill=(16, 8, 44, int(165*clamp01(k))))
        img.alpha_composite(halo.filter(ImageFilter.GaussianBlur(46)))
        glow = Image.new("RGBA", (lw+90, lh+90), (0, 0, 0, 0))
        glow.alpha_composite(logo, (45, 45))
        glow = glow.filter(ImageFilter.GaussianBlur(26))
        glow.putalpha(glow.getchannel("A").point(lambda a: int(a*0.75)))
        img.alpha_composite(glow, (640-glow.width//2, 318-glow.height//2))
        img.alpha_composite(logo, (640-lw//2, 318-lh//2))
        d = ImageDraw.Draw(img, "RGBA")
        a = clamp01((t-11.7)/0.6)
        by = "By DarknessMetal7"
        tw = d.textlength(by, font=font(27, False))
        d.text((640-tw/2, 516), by, font=font(27, False),
               fill=(235, 228, 255, int(255*a)))
        if t >= 12.6:  # placa final pulsante
            pulse = 0.5 + 0.5*math.sin((t-12.6)*5.2)
            txt = "TOQUE NA TELA OU APERTE START"
            f = font(40)
            tw = d.textlength(txt, font=f)
            x0, x1, y0, y1 = 640-tw/2-44, 640+tw/2+44, 586, 662
            d.polygon([(x0+22, y0), (x1, y0), (x1-22, y1), (x0, y1)],
                      fill=(70, 24, 130, 235), outline=(255, 214, 64, 255), width=4)
            col = (255, int(214+41*pulse), int(64+120*pulse), 255)
            d.text((640-tw/2, y0+16), txt, font=f, fill=col,
                   stroke_width=2, stroke_fill=(60, 10, 90, 255))

    # flash do impacto + fade de entrada
    if 6.0 <= t < 6.22:
        a = int(170*(1-(t-6.0)/0.22))
        img.alpha_composite(Image.new("RGBA", (W, H), (255, 240, 220, a)))
    if t < 0.6:
        a = int(255*(1-t/0.6))
        img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, a)))
    return img.convert("RGB")

# ---------- audio: riff metal sintetizado (sem musica de terceiros) ----------
def make_audio(path):
    sr = 44100
    n = int(sr*DUR)
    out = np.zeros(n)
    rng = np.random.default_rng(7)
    def add(start, sig, gain=1.0):
        i = int(start*sr); j = min(n, i+len(sig))
        if i < n: out[i:j] += sig[:j-i]*gain
    def tone(freq, dur, kind="saw", vol=0.3):
        tt = np.arange(int(sr*dur))/sr
        ph = 2*np.pi*freq*tt
        if kind == "saw": s = 2*((freq*tt) % 1)-1
        elif kind == "sq": s = np.sign(np.sin(ph))
        else: s = np.sin(ph)
        return s*np.exp(-tt*3.2)*vol
    def noise(dur, vol=0.3, decay=18):
        tt = np.arange(int(sr*dur))/sr
        return rng.standard_normal(len(tt))*np.exp(-tt*decay)*vol
    beat = 60/132
    riff = [82.4, 82.4, 98.0, 82.4, 110.0, 82.4, 73.4, 82.4]  # E E G E A E D E
    tcur, bi = 0.25, 0
    while tcur < 6.0:  # show rolando
        f = riff[bi % len(riff)]
        for mult, vol in [(1, 0.34), (1.5, 0.2), (2, 0.16)]:  # power chord
            add(tcur, np.tanh(tone(f*mult, beat*0.95, "saw", vol)*2.4))
        add(tcur, tone(52, 0.22, "sin", 0.85))                    # bumbo
        if bi % 2 == 1: add(tcur, noise(0.16, 0.4, 22))           # caixa
        add(tcur+beat/2, noise(0.05, 0.13, 60))                   # chimbal
        tcur += beat; bi += 1
    add(6.0, tone(46, 0.55, "sin", 1.0))                          # baque do soco
    add(6.0, noise(0.3, 0.65, 12))
    add(6.05, noise(0.7, 0.16, 4))                                # susto da galera
    for f in (164.8, 196.0, 246.9):                               # tensao
        add(6.6, tone(f, 2.4, "sin", 0.1))
    for f in (82.4, 123.5, 164.8, 329.6):                         # subida p/ lua
        add(9.2, tone(f, 2.6, "sin", 0.09))
    add(11.15, tone(41.2, 1.6, "sin", 0.95))                      # boom do titulo
    add(11.15, noise(0.8, 0.3, 6))
    for mult, vol in [(1, 0.3), (1.5, 0.18), (2, 0.14), (3, 0.08)]:
        add(11.15, np.tanh(tone(82.4*mult, 2.6, "saw", vol)*2.2))
    add(12.6, tone(659.3, 0.5, "sin", 0.16))                      # brilho do START
    add(12.6, tone(987.8, 0.6, "sin", 0.1))
    out = np.tanh(out*0.9)
    fade = np.ones(n); fade[-sr//2:] = np.linspace(1, 0, sr//2)
    pcm = (out*fade*30000).astype("<i2")
    stereo = np.repeat(pcm[:, None], 2, axis=1)
    with wave.open(path, "wb") as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(sr)
        wf.writeframes(stereo.tobytes())

def main():
    os.makedirs(os.path.join(OUT, "frames-prova"), exist_ok=True)
    wav = "/tmp/intro-aquela-galera.wav"
    make_audio(wav)
    mp4 = os.path.join(OUT, "intro-aquela-galera-720p.mp4")
    proc = subprocess.Popen(
        ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
         "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-profile:v", "high",
         "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium",
         "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", mp4],
        stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    proof = {2.0: "01-show-turma-curtindo", 5.6: "02-alex-encara-mushi",
             6.32: "03-impacto-pow", 8.4: "04-todos-preocupados",
             10.4: "05-camera-sobe-lua", 12.2: "06-titulo-centro",
             14.0: "07-toque-ou-start"}
    total = int(FPS*DUR)
    for i in range(total):
        t = i/FPS
        fr = frame(t)
        proc.stdin.write(fr.tobytes())
        for pt, name in proof.items():
            if abs(t-pt) < 1/(2*FPS):
                fr.save(os.path.join(OUT, "frames-prova", name+".png"))
        if i % 90 == 0: print(f"{i}/{total}", flush=True)
    proc.stdin.close(); proc.wait()
    print("OK", mp4, os.path.getsize(mp4))

if __name__ == "__main__":
    main()
