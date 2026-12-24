#!/usr/bin/env python3
"""Prova local 0.168.0 (render de conferencia a partir dos
clips/sprites reais; NAO e captura de aparelho - sem
Android/emulador neste ambiente):
- GIF antes/depois Darkness andando/correndo/socando
- folha dos 5 novos com nomes de luta
- telas renderizadas: dificuldade, fichas bloqueado/liberado
Saida em tools/provas-0.168.0/"""
import os, re
from PIL import Image, ImageDraw, ImageFont

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KT = os.path.join(RAIZ, "app/src/main/java/br/com/"
                  "darknessmetal7/guigofighters/MainActivity.kt")
BAK = os.path.join(RAIZ, "tools/MainActivity-antes-fluidez-"
                   "dificuldade-fichas-2026-12-22.kt.bak")
SPR = os.path.join(RAIZ, "app/src/main/assets/sprites")
OUT = os.path.join(RAIZ, "tools/provas-0.168.0")
os.makedirs(OUT, exist_ok=True)


def fonte(tam, negrito=False):
    for p in ["/usr/share/fonts/truetype/dejavu/"
              "DejaVuSans-Bold.ttf" if negrito else
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(p):
            return ImageFont.truetype(p, tam)
    return ImageFont.load_default()


def clip_poses(src, nome):
    m = re.search(r'ClipAnim\("' + re.escape(nome) +
                  r'",\s*listOf\(', src)
    if not m:
        return []
    i = m.end(); nivel = 1; j = i
    while j < len(src) and nivel:
        if src[j] == "(":
            nivel += 1
        elif src[j] == ")":
            nivel -= 1
        j += 1
    return [(p, int(t)) for p, t in re.findall(
        r'QuadroAnim\("([^"]+)",\s*(\d+)', src[i:j - 1])]


def sprite(pasta, pose, altura=300):
    p = os.path.join(SPR, pasta, "skin1", pose + ".png")
    im = Image.open(p).convert("RGBA")
    w = max(1, round(im.width * altura / im.height))
    return im.resize((w, altura), Image.LANCZOS)


novo = open(KT, encoding="utf-8").read()
velho = open(BAK, encoding="utf-8").read()

# GIF comparativo: clips reais, ticks reais (60fps -> ms)
for clip in ["andarDarkness", "correrDarkness", "soco",
             "chute"]:
    antes = clip_poses(velho, clip)
    depois = clip_poses(novo, clip)
    if not antes or not depois:
        print("clip nao achado", clip, len(antes), len(depois))
        continue
    # expande por ticks, repete ciclo 3x
    def expandir(qs):
        return [p for p, t in qs for _ in range(t)] * 3
    ea, ed = expandir(antes), expandir(depois)
    quadros = []
    for i in range(max(len(ea), len(ed))):
        tela = Image.new("RGB", (760, 380), (24, 20, 38))
        d = ImageDraw.Draw(tela)
        d.text((20, 10), "ANTES 0.167.0", fill=(255, 160, 160),
               font=fonte(22, True))
        d.text((400, 10), "DEPOIS 0.168.0 (morph)",
               fill=(160, 255, 180), font=fonte(22, True))
        for x, poses in [(190, ea), (570, ed)]:
            pose = poses[i % len(poses)]
            im = sprite("guigo", pose)
            tela.paste(im, (x - im.width // 2, 70), im)
            d.text((x - 70, 372 - 22), pose,
                   fill=(255, 255, 0), font=fonte(15))
        quadros.append(tela)
    quadros[0].save(os.path.join(OUT, f"fluidez-{clip}.gif"),
                    save_all=True, append_images=quadros[1:],
                    duration=33, loop=0)
    print(clip, "antes", len(antes), "depois", len(depois))

# folha dos novos com nomes
novos = [("joao", "JÃO SEQUELA"), ("jonathan",
         "JHONATAN BEAT BOX"), ("rafael", "RAFAEL MAGRÃO"),
         ("gil", "KURTINHO GIL"), ("pv", "PV PVOI")]
folha = Image.new("RGB", (5 * 300, 400), (24, 20, 38))
d = ImageDraw.Draw(folha)
for i, (pasta, nome) in enumerate(novos):
    im = sprite(pasta, "idle", 320)
    folha.paste(im, (i * 300 + 150 - im.width // 2, 40), im)
    d.text((i * 300 + 150, 375), nome, fill=(255, 255, 255),
           font=fonte(19, True), anchor="mm")
folha.save(os.path.join(OUT, "novos-identidade-nomes.png"))

# telas renderizadas (layout/dados reais do codigo)
def tela_base(titulo, sub):
    im = Image.new("RGB", (960, 540), (30, 22, 52))
    d = ImageDraw.Draw(im)
    d.text((480, 52), titulo, fill=(255, 255, 255),
           font=fonte(40, True), anchor="mm")
    d.text((480, 92), sub, fill=(200, 180, 230),
           font=fonte(19), anchor="mm")
    return im, d


im, d = tela_base("DIFICULDADE", "Arcade · escolha antes "
                  "de selecionar o personagem")
for i, (nome, desc) in enumerate([
        ("FÁCIL ★", "CPU mais calma, pra aprender"),
        ("NORMAL ★★", "desafio equilibrado"),
        ("DIFÍCIL ★★★", "CPU agressiva, sem mimimi")]):
    x = 70 + i * 285
    d.rounded_rectangle([x, 150, x + 255, 420], 18,
                        fill=(52, 40, 84),
                        outline=(250, 204, 21) if i == 1
                        else (120, 100, 170), width=4)
    d.text((x + 127, 215), nome, fill=(255, 255, 255),
           font=fonte(30, True), anchor="mm")
    d.text((x + 127, 285), desc, fill=(220, 210, 240),
           font=fonte(17), anchor="mm")
    if i == 1:
        d.text((x + 127, 380), "atual nas Opções",
               fill=(250, 204, 21), font=fonte(16),
               anchor="mm")
im.save(os.path.join(OUT, "tela-dificuldade-render.png"))

ordem = ["guigo", "rodolpho", "nuscas", "alex", "piu",
         "mushi", "joao", "jonathan", "rafael", "gil", "pv",
         "sombra"]
nomes = ["DARKNESS", "BATUTA", "NUSCAS", "ALEX", "PIU",
         "MUSHI", "JÃO SEQUELA", "JHONATAN BEAT BOX",
         "RAFAEL MAGRÃO", "KURTINHO GIL", "PV PVOI", "SOMBRA"]
im, d = tela_base("FICHAS", "zere o Arcade com o personagem "
                  "pra liberar o card dele · 1/12")
for i, (pasta, nome) in enumerate(zip(ordem, nomes)):
    x = 40 + (i % 6) * 150
    y = 130 + (i // 6) * 195
    liberado = i == 0
    d.rounded_rectangle([x, y, x + 135, y + 180], 12,
                        fill=(52, 40, 84),
                        outline=(250, 204, 21) if liberado
                        else (90, 80, 120), width=3)
    spr = sprite(pasta, "idle", 135)
    if not liberado:
        alfa = spr.split()[3]
        spr = Image.new("RGBA", spr.size, (12, 10, 20, 255))
        spr.putalpha(alfa)
    im.paste(spr, (x + 67 - spr.width // 2, y + 8), spr)
    d.text((x + 67, y + 162), nome if liberado else "???",
           fill=(255, 255, 255), font=fonte(13, True),
           anchor="mm")
im.save(os.path.join(OUT, "tela-fichas-render.png"))
print("provas em", OUT)
