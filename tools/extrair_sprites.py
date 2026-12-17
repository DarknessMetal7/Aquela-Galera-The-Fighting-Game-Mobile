#!/usr/bin/env python3
"""Recorta as 10 poses de cada folha de skin (grade 5x2, fundo verde
#00FF00) e gera PNGs transparentes otimizados em
app/src/main/assets/sprites/<personagem>/skin<N>/<pose>.png.

Chroma key por dominancia do verde, com feather no alfa e despill
(reduz o verde residual nas bordas) pra nao deixar halo verde.
Os numeros 1-10 no canto de cada celula sao removidos como componentes
pequenos no topo da celula. Guigo skin1 (Trevas Profundas) vem da folha
pixel-art SNK em proporcao KOF aprovada pelo Guigo (0.9.3).
"""
import os
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OPCOES = os.path.join(BASE, "..", "opcoes")
SAIDA = os.path.join(BASE, "app", "src", "main", "assets", "sprites")
POSES = ["idle", "andar", "soco", "chute", "especial",
         "taunt", "agachar", "pular", "hit", "vitoria"]
ALTURA_FINAL = 340  # px; leve pro APK (12 skins x 10 poses) e nitido

# (personagem, skin, arquivo da folha em ../opcoes)
FOLHAS = [
    ("guigo", 1, "media-generation-folha-sprites-pixel-art-snk-ko-0-"
                 "43fab02e-1661-4fc1-b96f-f1a1f612ecb4.webp"),
    ("guigo", 2, "media-generation-folha-de-sprites-nica-grade-5-0-"
                 "32026541-7313-4231-9727-d53e8d9e9654.webp"),
    ("guigo", 3, "media-generation-folha-de-sprites-nica-grade-5-0-"
                 "f5e85265-4f41-4a69-997f-00c8e57f06d9.webp"),
    ("guigo", 4, "media-generation-folha-de-sprites-nica-grade-5-0-"
                 "1ffb368d-7abf-4ec1-b1b8-92b12282b0dd.webp"),
    ("guigo", 5, "media-generation-folha-de-sprites-nica-grade-5-0-"
                 "b71e7f7d-fa1d-49ae-b251-0db484569f52.webp"),
    ("guigo", 6, "media-generation-vers-o-com-touca-do-meu-person-0-"
                 "c02917f3-a452-4c10-a017-e81262af3f6b.webp"),
    ("guigo", 7, "media-generation-uma-das-vers-es-usando-touca-l-0-"
                 "48127575-554d-4eba-ba2d-0c9906464b64.webp"),
    ("rodolpho", 1, "media-generation-folha-sprites-pixel-art-snk-ko-0-"
                    "173db972-d3ce-4b3f-abb6-51f20d5cb30a.webp"),
    ("rodolpho", 2, "media-generation-folha-de-sprites-nica-grade-5-0-"
                    "147b85d1-5e9c-436e-bdf8-a0901497f6c4.webp"),
    ("rodolpho", 3, "media-generation-folha-de-sprites-nica-grade-5-0-"
                    "910dc39c-7357-4ded-b48c-bfeeb115d1a8.webp"),
    ("rodolpho", 4, "media-generation-folha-de-sprites-nica-grade-5-0-"
                    "f4dcfffb-0286-4509-adc0-aecb08e79db2.webp"),
    ("rodolpho", 5, "media-generation-folha-de-sprites-nica-grade-5-0-"
                    "9e75fd38-82b3-45ed-965e-878af349ddce.webp"),
    ("nuscas", 1, "media-generation-folha-sprites-pixel-art-snk-ko-0-"
                  "92317427-45dc-4fbe-8dfa-9461121a4455.webp"),
    ("nuscas", 2, "media-generation-folha-de-sprites-nica-grade-5x-0-"
                  "8af59092-b7a3-4c50-9c18-618d2e74984d.webp"),
    ("nuscas", 3, "media-generation-folha-de-sprites-nica-grade-5x-0-"
                  "787b3412-34cf-462c-ad47-f97f9269d032.webp"),
    ("nuscas", 4, "media-generation-folha-sprites-grade-5x2-10-pos-0-"
                  "c37c3c66-bc79-4d40-83a8-02a05a75f6b5.webp"),
    ("nuscas", 5, "media-generation-folha-de-sprites-nica-grade-5x-0-"
                  "31ddd06b-d147-4beb-a522-5cfbabe4c00e.webp"),
    ("piu", 1, "media-generation-folha-sprites-pixel-art-snk-ko-0-"
               "6a93ca7b-af18-43ac-b99d-759481449beb.webp"),
    ("piu", 2, "media-generation-folha-sprites-grade-5x2-10-pos-0-"
               "2c5c65c0-7380-459f-bf7e-9aedabd8be4c.webp"),
    ("piu", 3, "media-generation-folha-sprites-grade-5x2-10-pos-0-"
               "1c8676cd-8a6c-4180-a25e-cae7e4034d24.webp"),
    ("piu", 4, "media-generation-folha-sprites-grade-5x2-10-pos-0-"
               "fbb460dc-9e86-47b8-803f-f3dbb0856671.webp"),
    ("piu", 5, "media-generation-folha-sprites-grade-5x2-10-pos-0-"
               "bfc07998-602a-4c60-ba4a-4129348e584b.webp"),
]


def chroma(rgb, personagem="guigo"):
    """Retorna RGBA float: alfa cai conforme o verde domina."""
    r, g, b = rgb[:, :, 0], rgb[:, :, 1], rgb[:, :, 2]
    dominancia = g - np.maximum(r, b)          # ~255 no fundo puro
    alfa = np.clip(1.0 - (dominancia - 8.0) / 55.0, 0.0, 1.0)
    # Despill: onde o verde sobra, limita ao maior dos outros canais
    g_limpo = np.minimum(g, np.maximum(r, b) + 10.0)
    # Aura roxa translucida sobre o verde vira azul-esverdeada: recolore
    # os pixels semitransparentes esverdeados de volta pra roxo.
    esverdeado = (personagem == "guigo") & (alfa > 0.02) & (alfa < 0.95) & (g > b) & (b >= r)
    r = np.where(esverdeado, b * 0.65, r)
    g_limpo = np.where(esverdeado, b * 0.28, g_limpo)
    saida = np.dstack([r, g_limpo, b, alfa * 255.0])
    return saida


def limpar_celula(rgba):
    """Remove os numeros (componentes pequenos no topo) e sujeira."""
    mascara = rgba[:, :, 3] > 24
    rotulos, n = ndimage.label(mascara)
    if n == 0:
        return rgba
    objetos = ndimage.find_objects(rotulos)
    manter = np.zeros_like(mascara)
    maior = max((rotulos == i + 1).sum() for i in range(n))
    fundo_maior = max(objetos[i][0].stop for i in range(n)
                      if (rotulos[objetos[i]] == i + 1).sum() == maior)
    altura_celula = rgba.shape[0]
    # As folhas tem margem verde grande: o numero fica perto do topo do
    # conteudo (personagem), nao do topo da celula.
    topo_conteudo = min(f[0].start for f in objetos)
    for i, fatia in enumerate(objetos):
        area = (rotulos[fatia] == i + 1).sum()
        altura = fatia[0].stop - fatia[0].start
        topo = fatia[0].start
        # Numero da pose: componente pequeno e separado, colado na borda
        # esquerda, na altura do topo do personagem
        if topo < topo_conteudo + altura_celula * 0.14 \
                and fatia[1].start < rgba.shape[1] * 0.22 \
                and altura < altura_celula * 0.15 and area < maior * 0.09:
            continue
        # Cracha com numero da pose no topo (folhas retrato do Piu)
        if topo < altura_celula * 0.20 and altura < altura_celula * 0.09 \
                and area < maior * 0.08:
            continue
        # Rotulo de texto no rodape da celula (folhas do Piu)
        if fatia[0].start > altura_celula * 0.86 and area < maior * 0.35:
            continue
        # Numero da pose abaixo do personagem (folha KOF do Piu, onde as
        # poses ocupam o meio da celula alta)
        if topo >= fundo_maior - 5 and area < maior * 0.04:
            continue
        # Fragmentos de aura: mantem os razoaveis, descarta poeira
        if area < 60 and area < maior * 0.001:
            continue
        # Fragmento da pose vizinha vazando na borda lateral da celula
        largura_comp = fatia[1].stop - fatia[1].start
        if (fatia[1].start == 0 or fatia[1].stop >= rgba.shape[1]) \
                and largura_comp < rgba.shape[1] * 0.45 \
                and area < maior * 0.18:
            continue
        manter |= rotulos == i + 1
    rgba = rgba.copy()
    rgba[~manter, 3] = 0
    return rgba


def extrair(personagem, skin, arquivo):
    caminho_folha = os.path.join(OPCOES, arquivo)
    destino = os.path.join(SAIDA, personagem, f"skin{skin}")
    os.makedirs(destino, exist_ok=True)
    folha = Image.open(caminho_folha).convert("RGB")
    largura, altura = folha.size
    cel_w, cel_h = largura // 5, altura // 2
    total = 0
    for indice, pose in enumerate(POSES):
        linha, coluna = divmod(indice, 5)
        # Poses que invadem a celula vizinha a esquerda (folhas KOF
        # novas do Nuscas/Piu): desloca a janela pra nao cortar o corpo;
        # fragmentos da pose anterior saem na limpeza de borda.
        desloc_x = {("nuscas", 1, "soco"): -22,
                    ("piu", 1, "soco"): -55,
                    ("piu", 1, "chute"): -32}.get((personagem, skin, pose), 0)
        celula = folha.crop((coluna * cel_w + desloc_x, linha * cel_h,
                             (coluna + 1) * cel_w + desloc_x,
                             (linha + 1) * cel_h))
        rgba = chroma(np.asarray(celula).astype(np.float64), personagem)
        rgba = limpar_celula(rgba)
        # Fragmento da pose vizinha colado no pe (folhas KOF): apaga o
        # canto inferior direito da celula dessas poses.
        cantos = {("guigo", 1, "andar"): (0.84, 0.64),
                  ("rodolpho", 1, "andar"): (0.72, 0.60),
                  ("rodolpho", 1, "chute"): (0.55, 0.66),
                  ("nuscas", 1, "andar"): (0.84, 0.52)}
        if (personagem, skin, pose) in cantos:
            fx, fy = cantos[(personagem, skin, pose)]
            rgba[int(cel_h * fy):, int(cel_w * fx):, 3] = 0
        # Numero da pose seguinte vazando no topo direito da celula e
        # fragmento da pose vizinha a direita (folhas KOF novas).
        apagar = {("nuscas", 1, "andar"): [(0.85, 0.32, 1.0, 0.50)],
                  ("piu", 1, "andar"): [(0.85, 0.32, 1.0, 0.50),
                                        (0.0, 0.78, 0.08, 1.0)],
                  ("piu", 1, "chute"): [(0.80, 0.32, 1.0, 0.50)]}
        for fx0, fy0, fx1, fy1 in apagar.get((personagem, skin, pose), []):
            rgba[int(cel_h * fy0):int(cel_h * fy1),
                 int(cel_w * fx0):int(cel_w * fx1), 3] = 0
        img = Image.fromarray(np.clip(rgba, 0, 255).astype(np.uint8), "RGBA")
        alfa = img.split()[3].filter(ImageFilter.GaussianBlur(0.7))
        img.putalpha(alfa)
        caixa = img.getbbox()
        img = img.crop(caixa)
        com_margem = Image.new("RGBA", (img.width + 8, img.height + 8),
                               (0, 0, 0, 0))
        com_margem.paste(img, (4, 4))
        img = com_margem
        escala = ALTURA_FINAL / img.height
        img = img.resize((max(1, round(img.width * escala)), ALTURA_FINAL),
                         Image.LANCZOS)
        img = img.quantize(colors=192, method=Image.FASTOCTREE).convert("RGBA")
        caminho = os.path.join(destino, f"{pose}.png")
        img.save(caminho, optimize=True)
        total += os.path.getsize(caminho)
    print(f"{personagem} skin{skin}: folha {largura}x{altura} "
          f"-> 10 poses, {total // 1024} KiB")
    return total


def main():
    total = 0
    for personagem, skin, arquivo in FOLHAS:
        total += extrair(personagem, skin, arquivo)
    print(f"TOTAL {len(FOLHAS)} skins x 10 poses = {total // 1024} KiB "
          f"({total / 1048576:.2f} MiB)")


if __name__ == "__main__":
    main()
