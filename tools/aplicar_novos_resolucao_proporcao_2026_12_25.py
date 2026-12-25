#!/usr/bin/env python3
"""Novos na resolucao dos principais (Mobile 0.223.0,
2026-12-25): Rafael/Gil/Jao/PV tinham canvas 256x168-176
(corpo idle 151-167px) contra 440px de altura dos
principais (corpo 425-438px) -- na tela a altura ja era
igual (0.221), mas a resolucao era ~2,6x menor e a franja
verde do chroma aparecia como contorno.

Correcao sem midia nova e sem deformar:
- despill verde so na borda (2px antes, 3px depois do
  resize; interior preservado, ex. calca verde do PV);
- recorte lateral uniforme centrado no eixo 128 (uniao
  de todas as poses + margem, centro preservado: o corpo
  nao anda na tela, so sai o vazio lateral);
- Gil desce 5px dentro do mesmo canvas (idle flutuava:
  sola em 163 de 168; o topo de taunt/vitoria perde
  1-3px de ponta, conferido);
- upscale uniforme Lanczos pra altura 440 (igual aos
  principais), unsharp leve, alfa binario (o runtime
  trata alfa>=96 como opaco), paleta 256 cores (o
  runtime quantiza de qualquer jeito) pra caber numa
  parte de zip por lutador;
- proporcao na tela: fator visual por pasta no
  MainActivity (fatorProporcaoVisual), porque o idle
  dos novos ocupa 89-97% do canvas contra 99% dos
  principais; caixas/dano/ticks intactos.

Derivado declarado: upscale nao inventa detalhe, so
iguala o canvas e limpa a franja. Desenho a mao padrao
video segue pendente. Idempotente: canvas ja em 440
nao e reprocessado. Backup dos zips 256 em
../docs/backup-novos-antes-resolucao-2026-12-25/.
"""
import os
import shutil
import zipfile

import numpy as np
from PIL import Image, ImageFilter

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ASSETS = os.path.join(BASE, "app/src/main/assets/sprites")
TOOLS = os.path.join(BASE, "tools")
BACKUP = os.path.join(BASE, "../docs/backup-novos-antes-resolucao-2026-12-25")
# recorte lateral centrado em 128 (uniao das 249 poses + margem)
CORTES = {"rafael": (39, 217), "gil": (40, 216),
          "joao": (34, 222), "pv": (47, 209)}
DESCE = {"gil": 5}  # sola do idle no chao, sem cortar topo


def despill_borda(im, raio):
    a = np.array(im).astype(np.int16)
    transp = a[:, :, 3] < 96
    borda = np.zeros_like(transp)
    t = transp.copy()
    for _ in range(raio):
        e = np.zeros_like(transp)
        e[1:, :] |= t[:-1, :]
        e[:-1, :] |= t[1:, :]
        e[:, 1:] |= t[:, :-1]
        e[:, :-1] |= t[:, 1:]
        borda |= e
        t |= e
    borda &= ~transp
    r, g, b = a[:, :, 0], a[:, :, 1], a[:, :, 2]
    franja = borda & (g > r + 14) & (g > b + 14)
    a[:, :, 1] = np.clip(np.where(franja, np.maximum(r, b), g), 0, 255)
    a[transp] = 0
    return Image.fromarray(a.astype(np.uint8), "RGBA")


def processar(caminho, nome):
    im = Image.open(caminho).convert("RGBA")
    if im.height >= 440:
        return False
    x0, x1 = CORTES[nome]
    im = despill_borda(im, 2)
    desce = DESCE.get(nome, 0)
    if desce:
        novo = Image.new("RGBA", im.size, (0, 0, 0, 0))
        novo.paste(im, (0, desce))
        im = novo
    im = im.crop((x0, 0, x1, im.height))
    k = 440 / im.height
    im = im.resize((round(im.width * k), 440), Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(radius=2, percent=35, threshold=3))
    im = despill_borda(im, 3)
    a = np.array(im)
    a[:, :, 3] = np.where(a[:, :, 3] >= 160, 255, 0)
    a[a[:, :, 3] == 0] = 0
    im = Image.fromarray(a, "RGBA")
    im.quantize(colors=256, method=Image.FASTOCTREE).save(
        caminho, optimize=True)
    return True


def main():
    os.makedirs(BACKUP, exist_ok=True)
    for nome in CORTES:
        zip_atual = os.path.join(TOOLS, f"sprites-{nome}-parte1.zip")
        destino = os.path.join(BACKUP, f"sprites-{nome}-parte1.zip")
        if os.path.exists(zip_atual) and not os.path.exists(destino):
            shutil.copy2(zip_atual, destino)
        pasta = os.path.join(ASSETS, nome, "skin1")
        arquivos = sorted(f for f in os.listdir(pasta) if f.endswith(".png"))
        assert len(arquivos) == 249, (nome, len(arquivos))
        feitos = sum(processar(os.path.join(pasta, f), nome)
                     for f in arquivos)
        with zipfile.ZipFile(zip_atual, "w", zipfile.ZIP_DEFLATED) as z:
            for f in arquivos:
                z.write(os.path.join(pasta, f),
                        f"sprites/{nome}/skin1/{f}")
        idle = Image.open(os.path.join(pasta, "idle.png")).convert("RGBA")
        bb = idle.getchannel("A").point(
            lambda v: 255 if v > 96 else 0).getbbox()
        print(f"{nome}: processados={feitos} idle={idle.size} "
              f"corpo={bb[3]-bb[1]}px ({(bb[3]-bb[1])/idle.height:.0%}) "
              f"zip={os.path.getsize(zip_atual)/1e6:.1f}MB")


if __name__ == "__main__":
    main()
