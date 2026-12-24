#!/usr/bin/env python3
"""Renders reais 0.15.0 Aquela Galera The Fighting Game (sprites e
logo do jogo, sem mockup gerado; rotulo honesto: render espelhando
o motor, nao captura do aparelho):
34 titulo+menu com logo novo, 35 folha de clips frame a frame
(espelho dos CLIP_* do MainActivity.kt: pose/ticks/dx/dy/escala/
rotacao/ghost por quadro, eixo dos pes marcado), 36 treino com
hurtbox azul/hitbox vermelha reais + impacto, 37 Usina viva
(plateia diferenciada/neon/radiacao/parallax), 38 paleta
quantizada antes/depois."""
import math, os
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SPR = os.path.join(BASE, "app/src/main/assets/sprites")
REN = os.path.join(BASE, "renders")
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
CHAO = 468

# Espelho dos clips do motor: (pose, ticks, dx, dy, escX, escY, rot, ghost)
CLIPS = [
 ("idle 6", [("idle",8,0,0,1,1,0,0),("idle",5,0,-3,1,1.01,1,0),
   ("idle",7,0,-5,1,1.015,1,0),("idle",5,0,-3,1,1.01,0,0),
   ("idle",9,0,0,1,0.99,-1,0),("idle",6,0,-2,1,1,0,0)]),
 ("andar 8", [("andar",5,2,0,1,1,2,0),("andar",3,4,-4,1,1,3,0),
   ("idle",4,3,-6,1,1,2,0),("andar",3,1,-3,1,1,1,0),
   ("andar",5,2,0,1,1,2,0),("andar",3,4,-4,1,1,3,0),
   ("idle",4,3,-6,1,1,2,0),("andar",3,1,-3,1,1,1,0)]),
 ("correr 8", [("correr",4,3,0,1,1,4,0),("correr",2,6,-7,1,1,5,.2),
   ("andar",3,5,-9,1,1,4,.14),("correr",2,4,-4,1,1,5,0),
   ("correr",4,3,0,1,1,4,0),("correr",2,6,-7,1,1,5,.2),
   ("andar",3,5,-9,1,1,4,.14),("correr",2,4,-4,1,1,5,0)]),
 ("pular 5", [("pular",3,0,0,.95,1.06,-4,0),("pular",4,0,0,.98,1.02,-1,0),
   ("pular",6,0,0,1,1,1,0),("pular",4,0,0,1.01,.99,4,0),
   ("pular",3,0,0,1.03,.97,6,0)]),
 ("soco 5", [("idle",4,-6,1,1,.98,-3,0),("idle",2,-10,2,1.02,.96,-5,0),
   ("soco",3,16,0,1.05,.99,5,.35),("soco",2,11,0,1.02,1,3,.18),
   ("idle",5,2,0,1,1,0,0)]),
 ("chute 5", [("idle",5,-5,1,1,.98,-2,0),("idle",2,-9,2,1.02,.95,-4,0),
   ("chute",3,13,0,1.04,1,7,.35),("chute",3,9,0,1.02,1,4,.18),
   ("idle",6,1,0,1,1,0,0)]),
 ("especial 5", [("idle",6,-6,1,1,.97,-3,0),
   ("especial",3,-8,2,1.03,.95,-5,.12),("especial",4,18,0,1.06,1,6,.38),
   ("especial",3,12,0,1.03,1,3,.2),("idle",7,2,0,1,1,0,0)]),
 ("apanhar 4", [("hit",3,-14,0,1.03,.94,-9,.3),("hit",5,-10,0,1,.96,-7,.18),
   ("hit",5,-6,0,1,.98,-4,0),("hit",4,-2,0,1,1,-1,0)]),
 ("bloquear 3", [("bloquear",3,-6,0,1,.97,-4,.15),
   ("bloquear",6,-3,0,1,.98,-2,0),("bloquear",4,0,0,1,1,0,0)]),
 ("agachar 3", [("agachar",4,0,0,1,1,0,0),("agachar",7,0,-2,1,.98,1,0),
   ("agachar",4,0,0,1,1,0,0)]),
 ("cair 6", [("hit",3,-16,-10,1,.95,-12,.3),("hit",3,-24,-5,1,.93,-20,.18),
   ("cair",4,-30,0,1,1,-8,0),("cair",5,-32,0,1,1,-2,0),
   ("cair",9,-32,1,1,1,1,0),("cair",12,-32,0,1,1,0,0)]),
 ("levantar 5", [("levantar",5,0,0,1,.92,-3,0),("levantar",4,0,-2,1,.95,-2,0),
   ("levantar",4,0,-4,1,.98,-1,0),("agachar",3,0,-2,1,1,0,0),
   ("idle",4,0,0,1,1,0,0)]),
 ("taunt 4", [("taunt",6,0,0,1,1,2,0),("taunt",4,0,-3,1,1.02,4,0),
   ("idle",7,0,-1,1,1,0,0),("taunt",5,0,0,1,1,2,0)]),
 ("vitoria 4", [("vitoria",7,0,0,1,1,0,0),("vitoria",5,0,-5,1,1.02,-2,0),
   ("idle",8,0,-2,1,1,0,0),("vitoria",6,0,-3,1,1.01,-1,0)]),
]
FATOR = {"andar":.99,"soco":.92,"chute":.96,"especial":.97,"taunt":.98,
 "agachar":.72,"pular":.82,"hit":.94,"correr":.94,"bloquear":.97,
 "cair":.34,"levantar":.64}


def fonte(t):
    return ImageFont.truetype(FB, t)


def quantizar(im):
    """Mesma paleta do motor: alfa duro + 32 degraus/canal."""
    im = im.convert("RGBA")
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            if a < 96:
                px[x, y] = (0, 0, 0, 0)
            else:
                q = lambda v: ((v * 31 + 127) // 255) * 255 // 31
                px[x, y] = (q(r), q(g), q(b), 255)
    return im


def sprite(ch, pose, altura, virado=False, skin=1):
    im = Image.open(os.path.join(SPR, ch, f"skin{skin}", pose + ".png"))
    im = quantizar(im)
    im = im.resize((max(1, int(im.width * altura / im.height)), altura),
                   Image.NEAREST)
    return im.transpose(Image.FLIP_LEFT_RIGHT) if virado else im


def quadro_img(ch, q, altura_base=330, virado=False, skin=1):
    """Um quadro do clip: pose + escala/rotacao em torno dos pes."""
    pose, ticks, dx, dy, escX, escY, rot, ghost = q
    altura = int(altura_base * FATOR.get(pose, 1) * escY)
    im = sprite(ch, pose, altura, virado, skin)
    if escX != 1:
        im = im.resize((max(1, int(im.width * escX)), im.height),
                       Image.NEAREST)
    tela = Image.new("RGBA", (520, 460), (0, 0, 0, 0))
    pes = (260, 440)
    if ghost > 0:
        fant = Image.new("RGBA", im.size, (168, 85, 247, int(255 * ghost)))
        fant.putalpha(im.split()[3].point(lambda a: int(a * ghost)))
        tela.paste(fant, (pes[0] - im.width // 2 - 26, pes[1] - im.height), fant)
    tela.paste(im, (pes[0] - im.width // 2, pes[1] - im.height), im)
    if rot:
        tela = tela.rotate(-rot if not virado else rot, resample=Image.NEAREST,
                           center=pes)
    return tela, pes


def fundo_grade(W=960, H=540):
    img = Image.new("RGB", (W, H), (16, 7, 32))
    d = ImageDraw.Draw(img, "RGBA")
    for x in range(0, W, 48):
        d.line([x, 0, x, H], fill=(109, 40, 217, 70))
    for y in range(0, H, 48):
        d.line([0, y, W, y], fill=(109, 40, 217, 70))
    for i in range(26):  # chamas na base
        x = i * (W / 25)
        h = 52 + 34 * (0.5 + 0.5 * math.sin(i * 2.3))
        d.polygon([(x - 17, H), (x + math.sin(i) * 10, H - h), (x + 17, H)],
                  fill=(220, 38, 38, 110))
        d.polygon([(x - 9, H), (x + math.sin(i) * 6, H - h * 0.62), (x + 9, H)],
                  fill=(249, 115, 22, 140))
    return img


def titulo_menu():
    logo = Image.open(os.path.join(BASE, "app/src/main/assets/logo.png")).convert("RGBA")
    img = fundo_grade()
    d = ImageDraw.Draw(img, "RGBA")
    lg = logo.resize((625, int(625 * logo.height / logo.width)), Image.LANCZOS)
    img.paste(lg, (480 - lg.width // 2, 215 - lg.height // 2), lg)
    d.text((480, 448), "By DarknessMetal7", font=fonte(22),
           fill=(216, 180, 254), anchor="mm")
    d.text((480, 492), "TOQUE PARA COMEÇAR", font=fonte(38),
           fill=(250, 204, 21), anchor="mm")
    d.text((480, 524), "versão 0.15.0 · Aquela Galera The Fighting Game",
           font=fonte(15), fill=(180, 160, 210), anchor="mm")
    img.save(os.path.join(REN, "34-titulo-aquela-galera.png"))

    img = fundo_grade()
    d = ImageDraw.Draw(img, "RGBA")
    lg = logo.resize((216, int(216 * logo.height / logo.width)), Image.LANCZOS)
    img.paste(lg, (480 - lg.width // 2, 72 - lg.height // 2), lg)
    d.text((480, 162), "By DarknessMetal7", font=fonte(15),
           fill=(216, 180, 254), anchor="mm")
    opcoes = ["ARCADE", "3 CONTRA 3", "VERSUS", "2 JOGADORES",
              "TREINO", "PONTUAÇÕES", "OPÇÕES", "CRÉDITOS"]
    desc = ["vença todos + chefão", "times estilo KOF", "escolha o oponente",
            "contra um amigo", "aprenda os golpes", "recordes",
            "tempo, som e cenário", "quem fez o jogo"]
    for i, nome in enumerate(opcoes):
        y = 170 + i * 40
        d.polygon([(254, y), (728, y), (706, y + 36), (232, y + 36)],
                  fill=(20, 10, 38, 225), outline=(139, 92, 246), width=3)
        d.rectangle([246, y + 6, 256, y + 30], fill=(109, 40, 217))
        d.text((284, y + 18), "▶", font=fonte(20), fill=(250, 204, 21), anchor="mm")
        d.text((345, y + 18), nome, font=fonte(24), fill=(255, 255, 255), anchor="lm")
        d.text((698, y + 18), desc[i], font=fonte(15),
               fill=(200, 180, 230), anchor="rm")
    img.save(os.path.join(REN, "34b-menu-aquela-galera.png"))


def folha_clips():
    cel_w, cel_h, rotulo_w = 212, 302, 150
    W = rotulo_w + cel_w * 8 + 20
    H = 96 + cel_h * len(CLIPS) + 16
    img = Image.new("RGB", (W, H), (22, 9, 42))
    d = ImageDraw.Draw(img, "RGBA")
    d.rounded_rectangle([24, 16, W - 24, 82], 16, outline=(250, 204, 21), width=3)
    d.text((W // 2, 40), "AQUELA GALERA — CLIPS FRAME A FRAME (0.15.0)",
           font=fonte(32), fill=(250, 204, 21), anchor="mm")
    d.text((W // 2, 68), "Darkness skin 1 · número = ticks do quadro (60Hz, desigual) · linha amarela = eixo dos pés · ghost roxo nos quadros de golpe/corrida",
           font=fonte(17), fill=(220, 200, 255), anchor="mm")
    for ri, (nome, quadros) in enumerate(CLIPS):
        y0 = 96 + ri * cel_h
        d.text((16, y0 + cel_h // 2), nome, font=fonte(24),
               fill=(250, 204, 21), anchor="lm")
        for ci, q in enumerate(quadros):
            x0 = rotulo_w + ci * cel_w
            d.rounded_rectangle([x0 + 4, y0 + 6, x0 + cel_w - 4, y0 + cel_h - 6],
                                10, fill=(30, 14, 56), outline=(109, 40, 217), width=2)
            tela, pes = quadro_img("guigo", q, altura_base=250)
            escala = (cel_h - 46) / 460
            tela = tela.resize((int(520 * escala), int(460 * escala)), Image.NEAREST)
            px = x0 + cel_w // 2 - int(pes[0] * escala) + int(q[2] * 0.75)
            py = y0 + cel_h - 34 - int(pes[1] * escala) + int(q[3] * 0.75)
            img.paste(tela, (px, py), tela)
            eixo_y = y0 + cel_h - 34
            d.line([x0 + 10, eixo_y, x0 + cel_w - 10, eixo_y],
                   fill=(250, 204, 21, 200), width=2)
            d.ellipse([x0 + cel_w // 2 - 4, eixo_y - 4,
                       x0 + cel_w // 2 + 4, eixo_y + 4], fill=(250, 204, 21))
            d.text((x0 + cel_w // 2, y0 + 24), f"{ci + 1} · {q[1]}t · {q[0]}",
                   font=fonte(16), fill=(255, 255, 255), anchor="mm")
    img.save(os.path.join(REN, "35-clips-frame-a-frame.png"))


def plateia(d, agit=0.8, rotulos=False):
    peles = [(232,190,160),(198,138,96),(160,105,70),(245,205,180),(120,78,52)]
    roupas = [(20,20,26),(120,20,30),(30,60,110),(70,30,110),
              (24,80,50),(200,200,205),(150,90,20)]
    cabelos = [(24,18,16),(88,28,135),(120,80,40),(200,200,200),(180,40,40)]
    nomes = ["pulando", "chifres", "bebendo", "filmando", "headbang"]
    for i in range(19):
        px = 84 + i * 44 + math.sin(i * 37.7) * 7
        alt = 44 + (i * 29 % 17)
        comp = i % 5
        ritmo = 3.6 + (i % 4) * 0.55
        vibra = 1 + agit * 1.9
        pulo = abs(math.sin(2.1 * ritmo + i)) * (8 if comp == 0 else 3.5) * vibra
        base = 546
        ombro = base - alt - pulo
        cab_r = 10 + (i % 3)
        cab_y = ombro - cab_r - 2 + (math.sin(2.1 * ritmo * 2.2 + i) * 4 * vibra
                                     if comp == 4 else 0)
        d.rounded_rectangle([px - 15, ombro, px + 15, base], 7,
                            fill=roupas[i % len(roupas)] + (255,))
        d.ellipse([px - cab_r, cab_y - cab_r, px + cab_r, cab_y + cab_r],
                  fill=peles[i % len(peles)] + (255,))
        if i % 4 != 3:
            d.pieslice([px - cab_r, cab_y - cab_r - 2, px + cab_r,
                        cab_y + cab_r * 0.4], 180, 360,
                       fill=cabelos[(i * 2) % len(cabelos)] + (255,))
        pele = peles[i % len(peles)] + (255,)
        if comp == 1:
            d.line([px - 12, ombro + 6, px - 22, ombro - 26 - pulo], fill=pele, width=6)
            d.line([px + 12, ombro + 6, px + 22, ombro - 26 - pulo], fill=pele, width=6)
            for sx in (-1, 1):
                d.line([px + sx * 22, ombro - 26 - pulo,
                        px + sx * 27, ombro - 36 - pulo], fill=pele, width=3)
                d.line([px + sx * 22, ombro - 26 - pulo,
                        px + sx * 17, ombro - 36 - pulo], fill=pele, width=3)
        elif comp == 2:
            copo_x, copo_y = px + 9, ombro - alt * 0.42
            d.line([px + 12, ombro + 6, copo_x, copo_y], fill=pele, width=6)
            d.rectangle([copo_x - 4, copo_y - 9, copo_x + 4, copo_y],
                        fill=(250, 204, 21, 255))
            d.rectangle([copo_x - 4, copo_y - 11, copo_x + 4, copo_y - 8],
                        fill=(255, 255, 255, 255))
            d.line([px - 12, ombro + 6, px - 18, ombro + 24], fill=pele, width=6)
        elif comp == 3:
            d.line([px + 12, ombro + 6, px + 20, ombro - 20], fill=pele, width=6)
            d.line([px - 12, ombro + 6, px - 18, ombro + 24], fill=pele, width=6)
            d.rounded_rectangle([px + 14, ombro - 34, px + 27, ombro - 18], 2,
                                fill=(15, 15, 22, 255))
            d.rectangle([px + 16, ombro - 32, px + 25, ombro - 20],
                        fill=(190, 230, 255, 255))
        else:
            bal = math.sin(2.1 * ritmo + i) * 7 * vibra
            d.line([px - 12, ombro + 6, px - 20, ombro + 18 + bal], fill=pele, width=6)
            d.line([px + 12, ombro + 6, px + 20, ombro + 18 - bal], fill=pele, width=6)
        if rotulos and i < 5:
            d.text((px, 456 if i % 2 == 0 else 476), nomes[comp], font=fonte(12),
                   fill=(250, 204, 21), anchor="mm")


def neon_radiacao(d):
    for lado, x in enumerate((54, 906)):
        for i, cor in enumerate([(255,45,149),(34,211,238),(250,204,21)]):
            cor = [(255,45,149),(34,211,238),(250,204,21)][(i + lado) % 3]
            d.line([x, 150 + i * 54, x, 192 + i * 54],
                   fill=cor + (70,), width=8)
            d.line([x, 150 + i * 54, x, 192 + i * 54],
                   fill=cor + (220,), width=3)
        cx, cy = x, 356
        d.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], fill=(74, 222, 128, 70))
        d.ellipse([cx - 21, cy - 21, cx + 21, cy + 21],
                  fill=(20, 40, 24, 235), outline=(74, 222, 128), width=3)
        for i in range(3):
            ang = 0.8 + i * 2.094 + lado
            px, py = cx + math.cos(ang) * 11, cy + math.sin(ang) * 11
            d.ellipse([px - 6.5, py - 6.5, px + 6.5, py + 6.5],
                      fill=(74, 222, 128, 255))
        d.ellipse([cx - 3.5, cy - 3.5, cx + 3.5, cy + 3.5],
                  fill=(220, 252, 231, 255))


def cena_usina():
    bg = Image.open(os.path.join(BASE, "app/src/main/assets/cenarios/bar.png"))
    bg = bg.convert("RGB").resize((960, 540)).filter(ImageFilter.GaussianBlur(3))
    bg = ImageEnhance.Brightness(bg).enhance(0.74)
    img = bg.convert("RGBA")
    d = ImageDraw.Draw(img, "RGBA")
    neon_radiacao(d)
    return img, d


def treino():
    img, d = cena_usina()
    # Mushi soco quadro 3 (golpe, ghost+smear) x Alex apanhar quadro 1
    mushi_x, alex_x = 385, 473
    for x in (mushi_x, alex_x):
        d.ellipse([x - 98, CHAO - 9, x + 98, CHAO + 11], fill=(0, 0, 0, 140))
    tela, pes = quadro_img("mushi", CLIPS[4][1][2], altura_base=int(330 * 1.06))
    img.paste(tela, (mushi_x - pes[0] + 16, CHAO - pes[1]), tela)
    tela2, pes2 = quadro_img("alex", CLIPS[8][1][1],
                             altura_base=int(330 * 1.04), virado=True)
    img.paste(tela2, (alex_x - pes2[0] + 3, CHAO - pes2[1]), tela2)
    # Overlay pra alfa de verdade nas caixas/smear
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay, "RGBA")
    # Smear do soco + impacto (anel/faíscas/flash)
    yy = CHAO - 330 * 1.06 * 0.74
    d.polygon([(mushi_x + 30, yy - 17), (mushi_x + 175, yy - 4),
               (mushi_x + 175, yy + 12), (mushi_x + 30, yy + 22)],
              fill=(255, 255, 255, 115))
    ix, iy = alex_x - 34, CHAO - 175
    for r, wdt in [(52, 7), (32, 4)]:
        d.ellipse([ix - r, iy - r, ix + r, iy + r],
                  outline=(250, 204, 21, 220), width=wdt)
    for i in range(14):
        ang = (i / 14 - 0.5) * 1.7
        v = 60 + (i * 37 % 70)
        d.line([ix, iy, ix + math.cos(ang) * v, iy + math.sin(ang) * v - 8],
               fill=(250, 204, 21, 235), width=4)
    # Caixas reais: hit vermelha calibrada, hurt azul do quadro
    esc_m, esc_a = 1.06, 1.04
    alcance = 92 * (0.9 + 0.1 * esc_m)
    direita = (alcance - 32) / esc_m - 16
    fator = direita / 70
    hit = [mushi_x + (16 + 12 * fator) * esc_m, CHAO - (118 + 62) * esc_m,
           mushi_x + (16 + 12 * fator + 58 * fator) * esc_m, CHAO - 118 * esc_m]
    hurt_m = [mushi_x + (16 - 34) * esc_m, CHAO - (8 + 200) * esc_m,
              mushi_x + (16 - 34 + 64) * esc_m, CHAO - 8 * esc_m]
    # Alex bloquear quadro 2: dx=-3, hurt x=-30 w=60, virado=-1
    hurt_a = [alex_x - (-3 - 30 + 60) * esc_a, CHAO - (6 + 200) * esc_a,
              alex_x - (-3 - 30) * esc_a, CHAO - 6 * esc_a]
    for caixa, cor in [(hurt_m, (59,130,246)), (hurt_a, (59,130,246)),
                       (hit, (239,68,68))]:
        d.rectangle(caixa, fill=cor + (70,), outline=cor + (255,), width=3)
    img.alpha_composite(overlay)
    d = ImageDraw.Draw(img, "RGBA")
    plateia(d, agit=0.85)
    d.rounded_rectangle([232, 14, 728, 44], 8, fill=(10, 5, 24, 215),
                        outline=(59, 130, 246), width=2)
    d.text((480, 29), "TREINO: azul hurtbox · vermelho hitbox · ciano empurrão",
           font=fonte(16), fill=(255, 255, 255), anchor="mm")
    d.rounded_rectangle([202, 48, 758, 76], 8, fill=(10, 5, 24, 215),
                        outline=(250, 204, 21), width=2)
    d.text((480, 62), "MUSHI soco 3/5 (golpe) · ALEX bloquear 2/3 · hitstop 2 ticks + flash",
           font=fonte(15), fill=(255, 255, 255), anchor="mm")
    img.convert("RGB").save(os.path.join(REN, "36-treino-hitbox-hurtbox.png"))


def usina_viva():
    img, d = cena_usina()
    for x, ch, vir in [(300, "guigo", False), (660, "rodolpho", True)]:
        d.ellipse([x - 98, CHAO - 9, x + 98, CHAO + 11], fill=(0, 0, 0, 140))
        tela, pes = quadro_img(ch, CLIPS[0][1][2],
                               altura_base=int(330 * (1.02 if ch == "guigo" else 1.12)),
                               virado=vir)
        img.paste(tela, (x - pes[0], CHAO - pes[1]), tela)
    d = ImageDraw.Draw(img, "RGBA")
    plateia(d, agit=1.0, rotulos=True)
    d.rounded_rectangle([212, 12, 748, 44], 8, fill=(10, 5, 24, 215),
                        outline=(250, 204, 21), width=2)
    d.text((480, 28), "USINA VIVA: plateia diferenciada vibrando no hit/K.O.",
           font=fonte(17), fill=(255, 255, 255), anchor="mm")
    d.text((54, 320), "neon", font=fonte(14), fill=(255, 45, 149), anchor="mm")
    d.text((906, 320), "neon", font=fonte(14), fill=(34, 211, 238), anchor="mm")
    d.text((54, 392), "radiação", font=fonte(13), fill=(74, 222, 128), anchor="mm")
    d.text((906, 392), "radiação", font=fonte(13), fill=(74, 222, 128), anchor="mm")
    d.rounded_rectangle([232, 414, 728, 442], 8, fill=(10, 5, 24, 200))
    d.text((480, 428), "parallax: fundo < neon/placas < plateia · câmera só frente/trás, sem zoom",
           font=fonte(15), fill=(230, 220, 255), anchor="mm")
    img.convert("RGB").save(os.path.join(REN, "37-usina-viva.png"))


def paleta():
    bruto = Image.open(os.path.join(SPR, "guigo/skin1/idle.png")).convert("RGBA")
    # Recorte do rosto/tronco pra ver o degrau de cor
    bb = bruto.split()[3].getbbox()
    recorte = bruto.crop((bb[0], bb[1], bb[0] + (bb[2] - bb[0]) * 2 // 3,
                          bb[1] + (bb[3] - bb[1]) // 2))
    antes = recorte.resize((recorte.width * 3, recorte.height * 3), Image.NEAREST)
    depois = quantizar(recorte).resize(antes.size, Image.NEAREST)
    W = antes.width * 2 + 60
    H = antes.height + 130
    img = Image.new("RGB", (W, H), (22, 9, 42))
    d = ImageDraw.Draw(img)
    d.text((W // 2, 34), "PALETA MUGEN: 32 degraus/canal + alfa duro",
           font=fonte(26), fill=(250, 204, 21), anchor="mm")
    for i, (im, rot) in enumerate([(antes, "antes (gradiente)"),
                                   (depois, "depois (paleta do motor)")]):
        x = 20 + i * (antes.width + 20)
        fundo = Image.new("RGBA", im.size, (40, 20, 70, 255))
        fundo.paste(im, (0, 0), im)
        img.paste(fundo.convert("RGB"), (x, 70))
        d.text((x + im.width // 2, H - 26), rot, font=fonte(19),
               fill=(255, 255, 255), anchor="mm")
    img.save(os.path.join(REN, "38-paleta-quantizada.png"))


if __name__ == "__main__":
    titulo_menu(); folha_clips(); treino(); usina_viva(); paleta()
    print("renders 34/34b/35/36/37/38 ok")
