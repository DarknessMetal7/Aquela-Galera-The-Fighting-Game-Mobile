#!/usr/bin/env python3
"""Prova visual 0.164.0: simulacao fiel do motor (clips,
velocidades e passada parseados do MainActivity.kt, sprites
e logo reais dos assets) -- NAO e captura de aparelho
(sem Java/Android local). Gera video + folha de capturas
em capturas-reais/.
"""
import math
import pathlib
import re
import subprocess

from PIL import Image, ImageDraw, ImageEnhance, ImageFont

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / "app/src/main/java/br/com/darknessmetal7/"
      "guigofighters/MainActivity.kt").read_text(encoding="utf-8")
BAK = (RAIZ / "tools/MainActivity-antes-locomocao-suave-"
       "2026-12-22.kt.bak").read_text(encoding="utf-8")
SPR = RAIZ / "app/src/main/assets/sprites"
VW, VH = 960, 540
FONTE = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
_cache = {}


def fonte(tam):
    return ImageFont.truetype(FONTE, tam)


def clip(src, nome):
    ini = src.index(f"val {nome} by lazy")
    ini = src.index("listOf(", ini) + 7
    prof, i = 1, ini
    while prof:
        prof += (src[i] == "(") - (src[i] == ")")
        i += 1
    corpo, ents, j = src[ini:i - 1], [], 0
    while (k := corpo.find("QuadroAnim(", j)) >= 0:
        prof, m = 0, k + 10
        while True:
            prof += (corpo[m] == "(") - (corpo[m] == ")")
            if prof == 0:
                break
            m += 1
        texto = corpo[k:m + 1]
        pose = re.search(r'QuadroAnim\("([^"]+)",\s*(\d+)', texto)
        def val(chave, padrao=0.0):
            mm = re.search(rf"\b{chave} = (-?[\d.]+)f", texto)
            return float(mm.group(1)) if mm else padrao
        ents.append(dict(pose=pose.group(1), ticks=int(pose.group(2)),
                         dy=val("dy"), rot=val("rot"),
                         ghost=val("ghost")))
        j = m + 1
    return ents


FATOR = {"andar": 1.0, "correr": 0.96, "pular": 0.939, "pular2": 0.986,
         "pular3": 0.868, "pular4": 1.009, "pular5": 0.816,
         "pular6": 0.973, "idle": 1.0, "idle2": 1.0, "idle3": 1.0,
         "taunt": 0.98, "taunt2": 0.98, "vitoria": 1.0,
         "vitoria2": 1.0, "bloquear": 1.016, "bloquear2": 1.036,
         "hit": 0.93, "hit2": 0.952, "soco": 0.92, "soco2": 0.92}
LARG = {"guigo": 1.0, "rodolpho": 0.7336, "nuscas": 0.8204,
        "piu": 0.8204, "mushi": 0.7102, "alex": 0.6931, "sombra": 1.0}


def sprite(pasta, pose, altura, flip=False, alfa=1.0):
    chave = (pasta, pose, int(altura), flip, round(alfa, 2))
    if chave in _cache:
        return _cache[chave]
    im = Image.open(SPR / pasta / "skin1" / f"{pose}.png") \
        .convert("RGBA")
    larg = max(1, int(altura * im.width / im.height * LARG[pasta]))
    im = im.resize((larg, int(altura)), Image.LANCZOS)
    if flip:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    if alfa < 1:
        a = im.getchannel("A").point(lambda v: int(v * alfa))
        im.putalpha(a)
    _cache[chave] = im
    return im


def colar_pose(img, pasta, pose, cx, base, altura, flip=False,
               alfa=1.0, rot=0.0):
    base_pose = re.sub(r"v(15|25)$", "", pose)
    base_pose = re.sub(r"^[a-z]_", "", base_pose)
    base_pose = re.sub(r"\d5$", "", base_pose)
    fator = FATOR.get(base_pose, 1.0)
    im = sprite(pasta, pose, altura * fator, flip, alfa)
    if rot:
        im = im.rotate(-rot if not flip else rot, expand=True,
                       resample=Image.BILINEAR)
    img.alpha_composite(im, (int(cx - im.width / 2),
                             int(base - im.height)))


def praca(cam_y=0):
    img = Image.new("RGBA", (VW, VH), (8, 10, 30, 255))
    d = ImageDraw.Draw(img, "RGBA")
    for i in range(18):
        f = i / 18
        d.rectangle([0, i * 30, VW, i * 30 + 31],
                    fill=(int(6 + 14 * f), int(8 + 10 * f),
                          int(34 - 16 * f), 255))
    for i in range(90):
        sx, sy = (i * 173.3) % 960, (i * 97.7) % 330 - cam_y * 0.25
        if sy > -4:
            d.ellipse([sx - 1.5, sy - 1.5, sx + 1.5, sy + 1.5],
                      fill=(230, 235, 255, 170))
    d.ellipse([748 - 60, 118 - 60, 748 + 60, 118 + 60],
              fill=(168, 85, 247, 66))
    d.ellipse([748 - 46, 118 - 46, 748 + 46, 118 + 46],
              fill=(232, 224, 252, 255))
    palco_y = 150 + cam_y
    if palco_y < 620:
        d.polygon([(258, palco_y + 62), (278, palco_y),
                   (722, palco_y), (702, palco_y + 62)],
                  fill=(40, 16, 80, 255), outline=(250, 204, 21, 255))
        d.text((480, palco_y + 32), "SHOW DE METAL", font=fonte(38),
               fill=(250, 204, 21), anchor="mm")
        for bx in (150, 742):
            for j in range(3):
                by = palco_y + 66 + j * 62
                d.rectangle([bx, by, bx + 68, by + 56],
                            fill=(18, 18, 26, 255),
                            outline=(70, 70, 90, 255))
                d.ellipse([bx + 17, by + 11, bx + 51, by + 45],
                          fill=(52, 52, 68, 255))
    d.rectangle([0, 468 + cam_y, VW, 540 + cam_y],
                fill=(30, 32, 46, 255))
    return img


def balao(img, cx, y, fala):
    d = ImageDraw.Draw(img, "RGBA")
    f = fonte(17)
    meia = max(46, d.textlength(fala, font=f) / 2 + 16)
    d.rounded_rectangle([cx - meia, y - 26, cx + meia, y + 8], 10,
                        fill=(245, 245, 250, 240),
                        outline=(30, 27, 45, 255))
    d.polygon([(cx - 8, y + 8), (cx + 10, y + 8), (cx, y + 24)],
              fill=(245, 245, 250, 240))
    d.text((cx, y - 9), fala, font=f, fill=(30, 27, 45), anchor="mm")


def quadro_intro(t):
    """Replica desenharIntro (tempos/poses do fonte novo)."""
    img = praca()
    d = ImageDraw.Draw(img, "RGBA")
    chao, festa = 468, t < 3.4
    if festa:
        cores = [(168, 85, 247, 74), (250, 204, 21, 66),
                 (239, 68, 68, 62), (56, 189, 248, 62)]
        for i in range(4):
            fx = 240 + i * 160
            varre = math.sin(t * 2.1 + i * 1.9) * 150
            d.polygon([(fx - 10, 138), (fx + 10, 138),
                       (fx + varre + 95, chao),
                       (fx + varre - 95, chao)], fill=cores[i])
        for i in range(70):
            cx = (i * 137.5 + t * 18) % VW
            cy = -14 + (t * (46 + (i % 5) * 15) + i * 83) % 470
            if cy < chao - 8:
                cor = cores[i % 4][:3] + (215,)
                d.rectangle([cx - 5, cy - 2, cx + 5, cy + 2], fill=cor)
        for i in range(10):
            nx = 120 + i * 82 + math.sin(t * 1.8 + i * 2.3) * 16
            ny = chao - 150 - (t * 34 + i * 47) % 190
            d.text((nx, ny), "♪" if i % 2 == 0 else "♫",
                   font=fonte(30), fill=(250, 204, 21, 205),
                   anchor="mm")
    amigos = [(0, "guigo", 118), (1, "rodolpho", 232),
              (2, "nuscas", 730), (3, "piu", 848)]
    festa_poses = [["taunt", "taunt2", "vitoria2", "idle3"],
                   ["vitoria2", "taunt2", "vitoria", "idle3"],
                   ["taunt2", "idle3", "taunt", "vitoria2"],
                   ["vitoria", "taunt", "vitoria2", "taunt2"]]
    falas = ["Alex, calma!", "Mushi!!", "Eita, Mushi!", "Qua?! Mushi!"]
    for k, (idx, pasta, ax) in enumerate(amigos):
        if t <= 3.4:
            pose = festa_poses[k][int(t * 3.2 + k * 1.7) % 4]
            pula = abs(math.sin(t * 6.4 + k * 1.6)) * 13
            recuo = 0
        else:
            pose = [["idle2", "idle3"], ["bloquear2", "bloquear"],
                    ["taunt2", "idle2"], ["hit2", "taunt2"]][k][
                        int(t * [2, 3, 1.5, 4][k]) % 2]
            pula = 0
            recuo = min(1, (t - 3.4) / 0.35) * (-16 if ax < 480 else 16)
        d.ellipse([ax - 52, chao - 5, ax + 52, chao + 9],
                  fill=(0, 0, 0, 130))
        colar_pose(img, pasta, pose, ax + recuo, chao + 4 - pula,
                   196, flip=ax > 480)
        if 3.6 < t < 6.4:
            balao(img, ax, chao - 238 - (k % 2) * 34, falas[k])
    alex_x = 356 + min(1, max(0, (t - 2.0) / 1.1)) ** 0.5 * 62 \
        if t > 2 else 356
    mushi_x = 566 + (min(1, (t - 3.4) / 0.45) * 46 if t > 3.4 else 0)
    if t < 2.0:
        pose_alex = ["taunt2", "idle3", "taunt", "vitoria2"][
            int(t * 3.2) % 4]
    elif t < 3.1:
        pose_alex = ["andar", "andar3", "andar2", "andar3"][
            int((t - 2.0) * 7) % 4]
    elif t < 3.4:
        pose_alex = "soco2"
    elif t < 3.85:
        pose_alex = "soco"
    elif t < 4.3:
        pose_alex = "idle2"
    else:
        pose_alex = ["taunt2", "idle3"][int(t * 1.6) % 2]
    if t < 3.4:
        pose_mushi = ["vitoria2", "taunt", "idle3", "taunt2"][
            int(t * 3.2 + 1) % 4]
    elif t < 3.7:
        pose_mushi = "hit2"
    elif t < 4.3:
        pose_mushi = "hit"
    elif t < 4.9:
        pose_mushi = "idle2"
    else:
        pose_mushi = ["idle", "idle2", "idle3"][int(t * 3) % 3]
    pula_a = abs(math.sin(t * 6.4 + 0.8)) * 12 if t < 2 else 0
    pula_m = abs(math.sin(t * 6.4 + 2.4)) * 12 if t < 3.4 else 0
    colar_pose(img, "alex", pose_alex, alex_x, chao + 4 - pula_a, 242)
    colar_pose(img, "mushi", pose_mushi, mushi_x, chao + 4 - pula_m,
               242, flip=True)
    if 3.4 < t < 4.05:
        k = 1 - (t - 3.4) / 0.65
        ix, iy = mushi_x - 58, chao - 218
        for i in range(8):
            ang = i * 0.7854 + 0.4
            d.line([ix + math.cos(ang) * 14, iy + math.sin(ang) * 14,
                    ix + math.cos(ang) * (14 + 44 * k),
                    iy + math.sin(ang) * (14 + 44 * k)],
                   fill=(255, 236, 150, 255), width=5)
        d.text((ix - 30, iy - 40), "POW!", font=fonte(34),
               fill=(250, 204, 21), anchor="mm")
    if 3.4 <= t <= 3.75:
        flash = Image.new("RGBA", (VW, VH),
                          (220, 38, 38, int((1 - (t - 3.4) / 0.35) * 90)))
        img.alpha_composite(flash)
    d = ImageDraw.Draw(img, "RGBA")
    for i in range(22):
        cx = 16 + i * 44 + (i % 3) * 6
        cy = 530 + (i % 4) * 3
        pula = abs(math.sin(t * 6.4 + i * 1.3)) * 7 if festa else 0
        d.ellipse([cx - 17, cy - 26 - pula, cx + 17, cy + 8 - pula],
                  fill=(5, 4, 14, 255))
        d.ellipse([cx - 26, cy + 2 - pula, cx + 26, cy + 36 - pula],
                  fill=(5, 4, 14, 255))
        if i % 3 != 1:
            d.line([cx + 14, cy + 8 - pula, cx + 30, cy - 34 - pula],
                   fill=(5, 4, 14, 255), width=9)
    return img


def logo_forte(img, cx, cy, altura, t):
    logo = Image.open(RAIZ / "app/src/main/assets/logo.png") \
        .convert("RGBA")
    larg = int(altura * logo.width / logo.height)
    if larg > 880:
        larg = 880
        altura = larg * logo.height / logo.width
    d = ImageDraw.Draw(img, "RGBA")
    pulso = 0.5 + 0.5 * math.sin(t * 2.4)
    d.ellipse([cx - larg * 0.56, cy - altura * 0.58,
               cx + larg * 0.56, cy + altura * 0.58],
              fill=(250, 204, 21, int(24 + 16 * pulso)))
    d.ellipse([cx - larg * 0.52, cy - altura * 0.52,
               cx + larg * 0.52, cy + altura * 0.52],
              fill=(168, 85, 247, int(42 + 24 * pulso)))
    logo = logo.resize((larg, int(altura)), Image.LANCZOS)
    rgb = ImageEnhance.Contrast(logo.convert("RGB")).enhance(1.28)
    rgb = ImageEnhance.Brightness(rgb).enhance(1.12)
    logo = rgb.convert("RGBA")
    logo.putalpha(Image.open(RAIZ / "app/src/main/assets/logo.png")
                  .convert("RGBA").getchannel("A")
                  .resize((larg, int(altura)), Image.LANCZOS))
    img.alpha_composite(logo, (int(cx - larg / 2),
                               int(cy - altura / 2)))


def quadro_titulo(t):
    img = praca(400)
    d = ImageDraw.Draw(img, "RGBA")
    d.rounded_rectangle([52, 18, 908, 386], 26, fill=(4, 2, 12, 150))
    logo_forte(img, 480, 192, 322, t)
    d = ImageDraw.Draw(img, "RGBA")
    d.text((480, 374), "By DarknessMetal7", font=fonte(21),
           fill=(232, 210, 255), anchor="mm")
    d.polygon([(218, 446), (240, 392), (764, 392), (742, 446)],
              fill=(60, 20, 120, 255), outline=(250, 204, 21, 255))
    for i, (pasta, ax) in enumerate(
            zip(["guigo", "rodolpho", "nuscas", "piu", "mushi", "alex"],
                [78, 172, 266, 694, 788, 882])):
        colar_pose(img, pasta, ["idle", "idle2", "idle3", "idle2"][
            int(t * 3 + i) % 4], ax, 552, 146, flip=ax > 480)
    d = ImageDraw.Draw(img, "RGBA")
    aceso = (t * 1.4) % 1 < 0.72
    d.text((480, 420), "TOQUE NA TELA OU APERTE START",
           font=fonte(29), fill=(250, 204, 21) if aceso
           else (255, 255, 255), anchor="mm")
    d.rounded_rectangle([292, 452, 668, 478], 8, fill=(10, 8, 24, 190))
    d.text((480, 465), "sem tocar, a demonstração começa sozinha",
           font=fonte(15), fill=(200, 180, 230), anchor="mm")
    d.text((36, 34), "versão 0.164.0", font=fonte(15),
           fill=(200, 180, 230), anchor="lm")
    return img


CENARIO = Image.open(RAIZ / "app/src/main/assets/cenarios/bar.png") \
    .convert("RGBA").resize((VW, VH))


def quadro_corrida(t, pasta, nome_clip, vel, passada, rotulo,
                   src=KT, base_y=470, altura=330, fundo=None,
                   altura_img=VH):
    img = (fundo or CENARIO).copy()
    if fundo is None:
        img = ImageEnhance.Brightness(img).enhance(0.72)
    d = ImageDraw.Draw(img, "RGBA")
    # marcas do chao rolando na velocidade real (pe plantado)
    desloc = (vel * t) % 120
    for gx in range(-1, 10):
        x = gx * 120 - desloc
        d.line([x, base_y + 6, x - 26, base_y + 44],
               fill=(255, 255, 255, 70), width=3)
    ents = clip(src, nome_clip)
    total = sum(e["ticks"] for e in ents)
    fase = (vel * t / passada) % 1.0
    pos, idx = fase * total, 0
    while pos >= ents[idx]["ticks"]:
        pos -= ents[idx]["ticks"]
        idx += 1
    frac = pos / ents[idx]["ticks"]
    atual, prox = ents[idx], ents[(idx + 1) % len(ents)]
    # rastro na pose de 0,09s atras + inbetween da proxima
    fase_ant = (vel * max(0, t - 0.09) / passada) % 1.0
    pos_ant, idx_ant = fase_ant * total, 0
    while pos_ant >= ents[idx_ant]["ticks"]:
        pos_ant -= ents[idx_ant]["ticks"]
        idx_ant += 1
    colar_pose(img, pasta, ents[idx_ant]["pose"], 400, base_y,
               altura, alfa=0.20, rot=ents[idx_ant]["rot"])
    if prox["pose"] != atual["pose"]:
        colar_pose(img, pasta, prox["pose"], 480, base_y,
                   altura, alfa=0.18 * frac * frac, rot=prox["rot"])
    dy = atual["dy"] + (prox["dy"] - atual["dy"]) * frac
    rot = atual["rot"] + (prox["rot"] - atual["rot"]) * frac
    d.ellipse([400, base_y - 4, 560, base_y + 14], fill=(0, 0, 0, 130))
    colar_pose(img, pasta, atual["pose"], 480, base_y + dy,
               altura, rot=rot)
    d = ImageDraw.Draw(img, "RGBA")
    d.rounded_rectangle([18, 14, 560, 58], 10, fill=(8, 4, 20, 205))
    d.text((32, 36), f"{rotulo}  ·  pose {atual['pose']}",
           font=fonte(21), fill=(255, 255, 255), anchor="lm")
    return img



def desenhar_controles(img, t):
    """Controles novos igual ao video (centros do fonte)."""
    d = ImageDraw.Draw(img, "RGBA")
    casas = [(139, 287, "▲"), (139, 399, "▼"),
             (83, 343, "◀"), (195, 343, "▶")]
    for hx, hy, seta in casas:
        # escala visual 0,82 em volta do centro (168,372)
        x0 = 168 + (hx - 168) * 0.82; y0 = 372 + (hy - 372) * 0.82
        lado = 58 * 0.82
        apertada = seta == "▶"
        d.rounded_rectangle([x0, y0, x0 + lado, y0 + lado], 8,
                            fill=(124, 58, 237, 225) if apertada
                            else (16, 8, 34, 66),
                            outline=(168, 85, 247, 220), width=3)
        d.text((x0 + lado / 2, y0 + lado / 2), seta,
               font=fonte(22), fill=(255, 255, 255, 235),
               anchor="mm")
    d.ellipse([168 + 11 - 19, 372 - 19, 168 + 11 + 19, 372 + 19],
              fill=(109, 40, 217, 200),
              outline=(216, 180, 254, 230), width=3)
    d.ellipse([168 + 11 - 14, 372 - 14, 168 + 11 - 4, 372 - 4],
              fill=(255, 255, 255, 150))
    botoes = [(664, 440, 34, "GARRA", (239, 68, 68), True),
              (748, 440, 34, "CHUTE", (56, 189, 248), False),
              (832, 440, 34, "ESPECIAL", (168, 85, 247), False),
              (906, 440, 32, "TAUNT", (250, 204, 21), False)]
    for cx, cy, raio, rotulo_b, cor, ativo in botoes:
        if ativo:
            onda = (t * 2.2) % 1
            d.ellipse([cx - raio - 3 - onda * 13,
                       cy - raio - 3 - onda * 13,
                       cx + raio + 3 + onda * 13,
                       cy + raio + 3 + onda * 13],
                      outline=cor + (int((1 - onda) * 190),), width=3)
        d.ellipse([cx - raio, cy - raio, cx + raio, cy + raio],
                  fill=cor + (215,) if ativo else (10, 6, 24, 88),
                  outline=cor + (255,), width=5)
        d.text((cx + 1.5, cy + raio + 17.5), rotulo_b,
               font=fonte(13 if len(rotulo_b) > 5 else 14),
               fill=(0, 0, 0), anchor="mm")
        d.text((cx, cy + raio + 16), rotulo_b,
               font=fonte(13 if len(rotulo_b) > 5 else 14),
               fill=(255, 255, 255), anchor="mm")
    return img

def rotulo(img, texto):
    d = ImageDraw.Draw(img, "RGBA")
    d.rounded_rectangle([560, 506, 946, 534], 8, fill=(0, 0, 0, 170))
    d.text((753, 520), texto, font=fonte(14),
           fill=(255, 236, 170), anchor="mm")
    return img


def main():
    quadros = []
    # intro festa -> soco/preocupacao (t do jogo 1,0..5,4)
    for i in range(int(4.4 * 60)):
        quadros.append(rotulo(quadro_intro(1.0 + i / 60),
                              "INTRO · show de metal"))
    for i in range(int(1.4 * 60)):
        quadros.append(rotulo(quadro_titulo(i / 60),
                              "TÍTULO · toque ou START"))
    # corrida Darkness antes (passada 325) x depois (455)
    for i in range(int(3.0 * 60)):
        t = i / 60
        cima = quadro_corrida(t, "guigo", "CLIP_CORRER_DARKNESS",
                              989, 325 * 1.02, "ANTES · Darkness",
                              src=BAK, base_y=252, altura=205)
        baixo = quadro_corrida(t, "guigo", "CLIP_CORRER_DARKNESS",
                               989, 455, "DEPOIS · Darkness",
                               base_y=252, altura=205)
        img = Image.new("RGBA", (VW, VH))
        img.alpha_composite(cima.crop((0, 0, VW, 270)), (0, 0))
        img.alpha_composite(baixo.crop((0, 0, VW, 270)), (0, 270))
        quadros.append(rotulo(img, "CORRIDA · antes x depois"))
    # Batuta + Sombra correndo (depois)
    for i in range(int(2.6 * 60)):
        t = i / 60
        esq = quadro_corrida(t, "rodolpho", "CLIP_CORRER_BATUTA",
                             583, 310, "Batuta correndo",
                             base_y=470, altura=330)
        img = esq
        # Sombra entra correndo atras, no mesmo palco
        ents = clip(KT, "CLIP_CORRER_SOMBRA")
        fase = (989 * t / 455) % 1.0
        idx = int(fase * len(ents)) % len(ents)
        colar_pose(img, "sombra", ents[idx]["pose"], 760,
                   470 + ents[idx]["dy"], 330, rot=ents[idx]["rot"])
        d = ImageDraw.Draw(img, "RGBA")
        d.rounded_rectangle([600, 14, 900, 58], 10,
                            fill=(8, 4, 20, 205))
        d.text((616, 36), f"Sombra · pose {ents[idx]['pose']}",
               font=fonte(21), fill=(255, 255, 255), anchor="lm")
        quadros.append(rotulo(desenhar_controles(img, t),
                              "BOTÕES DO VÍDEO · direcional novo"))
    # Darkness andando + pulo (poses monotonicas por vy)
    for i in range(int(2.2 * 60)):
        t = i / 60
        img = quadro_corrida(t, "guigo", "CLIP_ANDAR_DARKNESS",
                             460, 313, "Darkness andando",
                             base_y=470, altura=330)
        quadros.append(rotulo(img, "ANDAR · ciclo de 2 passos"))
    ents_pulo = clip(KT, "CLIP_PULAR_DARKNESS")
    for i in range(int(1.6 * 60)):
        t = i / 60
        img = ImageEnhance.Brightness(CENARIO.copy()).enhance(0.72)
        # vy real: impulso 900, gravidade assimetrica aprox.
        vy = 900 - 3400 * t
        banda = max(0, min(15, int((855 - vy) // 90)))
        y = max(0, 900 * t - 1700 * t * t)
        pose = ents_pulo[banda]["pose"]
        colar_pose(img, "guigo", pose, 480, 470 - y, 330,
                   rot=ents_pulo[banda]["rot"])
        d = ImageDraw.Draw(img, "RGBA")
        d.rounded_rectangle([18, 14, 620, 58], 10,
                            fill=(8, 4, 20, 205))
        d.text((32, 36), f"Darkness pulando · pose {pose}",
               font=fonte(21), fill=(255, 255, 255), anchor="lm")
        quadros.append(rotulo(img, "PULO · 16 poses sem repetir"))

    saida = RAIZ / "capturas-reais"
    saida.mkdir(exist_ok=True)
    video = saida / "2026-12-22-corrida-intro-titulo-prova.mp4"
    proc = subprocess.Popen(
        ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
         "-s", f"{VW}x{VH}", "-r", "60", "-i", "-",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
         str(video)], stdin=subprocess.PIPE,
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for q in quadros:
        proc.stdin.write(q.convert("RGB").tobytes())
    proc.stdin.close()
    proc.wait()
    print(video, len(quadros), "quadros")

    folha = Image.new("RGBA", (VW * 2, VH * 2), (10, 8, 24, 255))
    folha.alpha_composite(rotulo(quadro_titulo(0.4),
                                 "TÍTULO FORTE"), (0, 0))
    folha.alpha_composite(rotulo(quadro_intro(1.8),
                                 "INTRO · curtindo o show"), (VW, 0))
    folha.alpha_composite(rotulo(quadro_intro(4.2),
                                 "INTRO · preocupados"), (0, VH))
    folha.alpha_composite(rotulo(desenhar_controles(quadro_corrida(
        1.31, "guigo", "CLIP_CORRER_DARKNESS", 989, 455,
        "Darkness correndo (depois)"), 1.31),
        "BOTÕES DO VÍDEO"), (VW, VH))
    folha = folha.resize((1600, 900), Image.LANCZOS)
    captura = saida / "2026-12-22-titulo-intro-corrida-prova.png"
    folha.convert("RGB").save(captura)
    print(captura, folha.size)


if __name__ == "__main__":
    main()
