#!/usr/bin/env python3
"""Prova 0.168.1: GIF antes/depois de clips de transicao do
Batuta, montado dos sprites reais na ordem/ticks dos clips
(simulacao fiel dos dados do motor no host -- NAO e captura
de aparelho nem do APK rodando)."""
import os, re
from PIL import Image, ImageDraw
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KT = os.path.join(RAIZ, "app/src/main/java/br/com/"
                  "darknessmetal7/guigofighters/MainActivity.kt")
BAK = os.path.join(RAIZ, "tools/MainActivity-antes-morphs-"
                   "transicao-2026-12-22.kt.bak")
SPR = os.path.join(RAIZ, "app/src/main/assets/sprites/rodolpho/skin1")
SAIDA = os.path.join(RAIZ, "capturas-reais/2026-12-22-"
                     "morphs-transicao-antes-depois.gif")
CLIPS = ["dashTrasBatuta", "pousoCorridaBatuta",
         "corridaInicioParadoBatuta", "freadaBatuta"]
def poses(src, nome):
    m = re.search(r'ClipAnim\("' + nome + r'",\s*listOf\(', src)
    i = m.end(); n = 1; j = i
    while j < len(src) and n:
        n += (src[j] == "(") - (src[j] == ")"); j += 1
    return [(x.group(1), int(x.group(2))) for x in
            re.finditer(r'QuadroAnim\("([^"]+)",\s*(\d+)',
                        src[i:j-1])]
novo = open(KT, encoding="utf-8").read()
velho = open(BAK, encoding="utf-8").read()
seq = []
for nome in CLIPS:
    seq.append((nome, poses(velho, nome), poses(novo, nome)))
W, H = 760, 430
frames = []
for nome, antes, depois in seq:
    for k in range(max(len(antes), len(depois))):
        im = Image.new("RGB", (W, H), (26, 18, 46))
        d = ImageDraw.Draw(im)
        d.rectangle([0, H-46, W, H], fill=(16, 10, 30))
        d.text((12, 8), f"{nome}  quadro {k+1}  "
               f"(simulacao host, nao aparelho)",
               fill=(255, 220, 120))
        for lado, q, rot in ((0, antes, "ANTES 0.168.0"),
                             (1, depois, "DEPOIS 0.168.1")):
            pose, ticks = q[min(k, len(q)-1)]
            sp = Image.open(os.path.join(
                SPR, pose + ".png")).convert("RGBA")
            sp.thumbnail((330, 340))
            x = lado * (W//2) + (W//2 - sp.width)//2
            im.paste(sp, (x, H-46-sp.height), sp)
            d.text((lado*(W//2)+12, 30), rot,
                   fill=(160, 220, 255))
            d.text((lado*(W//2)+12, H-34), pose,
                   fill=(255, 255, 255))
        frames.append(im)
frames[0].save(SAIDA, save_all=True, append_images=frames[1:],
               duration=140, loop=0)
print(SAIDA, len(frames), "quadros")
