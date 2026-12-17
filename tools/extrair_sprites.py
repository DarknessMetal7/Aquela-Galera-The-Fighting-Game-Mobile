#!/usr/bin/env python3
"""Recorta as 10 poses de cada folha de skin (grade 5x2, fundo verde
#00FF00) e gera PNGs transparentes otimizados em
app/src/main/assets/sprites/<personagem>/skin<N>/<pose>.png.

Chroma key por dominancia do verde, com feather no alfa e despill
(reduz o verde residual nas bordas) pra nao deixar halo verde.
Os numeros 1-10 no canto de cada celula sao removidos como componentes
pequenos no topo da celula. Guigo skin1 (Trevas Profundas) vem da folha
pixel-art SNK em proporcao KOF aprovada pelo Guigo (0.9.3).
Mushi Sales Mushimba (0.9.17): skin1 Azul Cibernetico vem da folha
ad53ac81; as skins 2-5 sao recolors dela (rotacao de matiz so nos
pixels azul/ciano/roxo saturados da energia/braco cibernetico -
pele, camiseta preta e logo ficam iguais): 2 Vermelho Plasma,
3 Verde Neon, 4 Roxo Violeta, 5 Amarelo Solar.
Alex Freire (0.9.22, BASICO/PLACEHOLDER): ordem das skins definida
pelo Guigo: 1 = variacao numero 2 da folha c24f62eb (Jeans Azul),
2 = Chapeu de Mafia (imagem unica 7e8db0f5), 3 = numero 4 (Jaqueta
de Couro), 4 = numero 3 (Cargo Verde), 5 = numero 5 (Jeans Claro).
A variacao numero 1 (Preto Total) saiu. Sem folha de poses: as 10 poses
de cada skin sao DERIVADAS por codigo dessa variacao (recorte e
rotacao do braco/perna, deformacao de malha do corpo e linhas de
velocidade desenhadas) ate ele achar foto melhor e aprovar folha de
poses de verdade; ai e so trocar a folha e reextrair. Sem luvas de
boxe e sem parecer o Balrog: so o estilo de lutar (soco rapido,
avanco e cabecada) entra no jogo, nao no visual.
"""
import math
import os
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OPCOES = os.path.join(BASE, "..", "opcoes")
SAIDA = os.path.join(BASE, "app", "src", "main", "assets", "sprites")
POSES = ["idle", "andar", "soco", "chute", "especial",
         "taunt", "agachar", "pular", "hit", "vitoria"]
ALTURA_FINAL = 340  # px; leve pro APK (6 lutadores x 5 skins) e nitido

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
    ("mushi", 1, "media-generation-folha-sprites-pixel-art-snk-ko-0-"
                 "ad53ac81-70cd-433b-8ace-06b43f07b73b.webp"),
]

# Skins 2-5 do Mushi: recolor da skin1 (deslocamento de matiz em
# voltas de 360 graus, aplicado so na energia azul/ciano/roxa)
RECOLORS_MUSHI = {2: -0.62, 3: -0.29, 4: 0.21, 5: -0.48}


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


def recolorir_mushi():
    """Gera as skins 2-5 do Mushi a partir dos PNGs da skin1,
    rotacionando o matiz dos pixels azul/ciano/roxo saturados
    (energia e braco cibernetico); o resto fica igual."""
    total = 0
    origem = os.path.join(SAIDA, "mushi", "skin1")
    for skin, deslocamento in RECOLORS_MUSHI.items():
        destino = os.path.join(SAIDA, "mushi", f"skin{skin}")
        os.makedirs(destino, exist_ok=True)
        subtotal = 0
        for pose in POSES:
            img = Image.open(os.path.join(origem, f"{pose}.png")).convert("RGBA")
            alfa = img.split()[3]
            hsv = np.asarray(img.convert("RGB").convert("HSV")).astype(np.int16)
            h, sat, val = hsv[:, :, 0], hsv[:, :, 1], hsv[:, :, 2]
            mascara = (h >= 122) & (h <= 224) & (sat > 82) & (val > 31)
            hsv[:, :, 0] = np.where(
                mascara, (h + round(deslocamento * 255)) % 256, h)
            saida = Image.fromarray(
                hsv.astype(np.uint8), "HSV").convert("RGBA")
            saida.putalpha(alfa)
            saida = saida.quantize(colors=192,
                                   method=Image.FASTOCTREE).convert("RGBA")
            caminho = os.path.join(destino, f"{pose}.png")
            saida.save(caminho, optimize=True)
            subtotal += os.path.getsize(caminho)
        print(f"mushi skin{skin}: recolor da skin1 "
              f"(matiz {deslocamento:+.2f}) -> 10 poses, "
              f"{subtotal // 1024} KiB")
        total += subtotal
    return total


# ---- Alex Freire: poses derivadas da folha de variacoes (placeholder) ----
FOLHA_ALEX = ("media-generation-5-varia-es-skin-numeradas-pixe-0-"
              "c24f62eb-01be-4e02-b869-5eb8d6f7086a.webp")
FOLHA_ALEX_MAFIA = ("media-generation-sprite-pixel-art-snk-kof-homem-0-"
                    "7e8db0f5-269d-4ca1-bafe-7a998bb02551.webp")
# Skin do jogo -> coluna numerada da folha (None = imagem do Chapeu
# de Mafia). Ordem do Guigo: 1=numero 2, 2=mafia, 3=numero 4,
# 4=numero 3, 5=numero 5.
ORDEM_ALEX = {1: 2, 2: None, 3: 4, 4: 3, 5: 5}
# Poligonos em fracoes da caixa do personagem em pe (medidos na folha):
# braco da frente (lado direito da imagem) e perna da frente.
BRACO_ALEX = [(0.67, 0.25), (0.84, 0.27), (0.85, 0.58), (0.72, 0.58),
              (0.72, 0.45), (0.68, 0.40)]
PERNA_ALEX = [(0.40, 0.46), (0.73, 0.46), (0.71, 0.92), (1.0, 0.92),
              (1.0, 1.0), (0.46, 1.0), (0.40, 0.70)]
# Na imagem do Chapeu de Mafia o braco da frente esta dobrado com a
# mao erguida e a perna da frente e a da direita da imagem.
BRACO_ALEX_MAFIA = [(0.58, 0.20), (0.82, 0.20), (0.98, 0.34),
                    (0.94, 0.49), (0.72, 0.48), (0.62, 0.38)]
PERNA_ALEX_MAFIA = [(0.46, 0.47), (0.78, 0.47), (0.84, 0.92),
                    (0.96, 0.92), (0.96, 1.0), (0.52, 1.0),
                    (0.46, 0.70)]


def _base_alex(skin):
    """Recorta a base da skin (coluna da folha ou imagem unica do
    Chapeu de Mafia), chroma key e mantem so o maior componente
    (tira o numero embaixo e vizinhos)."""
    coluna = ORDEM_ALEX[skin]
    if coluna is None:
        celula = Image.open(
            os.path.join(OPCOES, FOLHA_ALEX_MAFIA)).convert("RGB")
    else:
        folha = Image.open(os.path.join(OPCOES, FOLHA_ALEX)).convert("RGB")
        cel_w = folha.width // 5
        celula = folha.crop(((coluna - 1) * cel_w, 0,
                             coluna * cel_w, folha.height))
    rgba = chroma(np.asarray(celula).astype(np.float64), "alex")
    mascara = rgba[:, :, 3] > 24
    rotulos, n = ndimage.label(mascara)
    maior = max(range(n), key=lambda i: (rotulos == i + 1).sum()) + 1
    rgba[rotulos != maior, 3] = 0
    img = Image.fromarray(np.clip(rgba, 0, 255).astype(np.uint8), "RGBA")
    img.putalpha(img.split()[3].filter(ImageFilter.GaussianBlur(0.7)))
    return img.crop(img.getbbox())


def _deformar(img, funcao):
    """Deforma o corpo por malha: funcao(u, v) devolve o deslocamento
    (fracoes da largura/altura) de cada ponto do personagem."""
    w, h = img.size
    pw, ph = int(w * 0.35), int(h * 0.12)
    tela = Image.new("RGBA", (w + 2 * pw, h + 2 * ph), (0, 0, 0, 0))
    tela.paste(img, (pw, ph))
    largura, altura = tela.size
    nx, ny = 10, 16
    malha = []
    for j in range(ny):
        for i in range(nx):
            x0, y0 = i * largura / nx, j * altura / ny
            x1, y1 = (i + 1) * largura / nx, (j + 1) * altura / ny
            quad = []
            for x, y in [(x0, y0), (x0, y1), (x1, y1), (x1, y0)]:
                dx, dy = funcao((x - pw) / w, (y - ph) / h)
                quad += [x - dx * w, y - dy * h]
            malha.append(((int(x0), int(y0), int(x1), int(y1)), tuple(quad)))
    saida = tela.transform((largura, altura), Image.MESH, malha,
                           Image.BICUBIC)
    return saida.crop(saida.getbbox())


def _recortar(img, poligono, preencher_ate=1.0):
    """Separa o membro do poligono; o buraco no corpo e preenchido
    borrando a borda esquerda so ate a altura indicada (abaixo disso
    era fundo mesmo, ao lado da calca)."""
    w, h = img.size
    mascara = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mascara).polygon(
        [(x * w, y * h) for x, y in poligono], fill=255)
    parte = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    parte.paste(img, (0, 0), mascara)
    resto = np.asarray(img).copy()
    dentro = np.asarray(mascara) > 0
    for y in range(h):
        xs = np.where(dentro[y])[0]
        if len(xs) == 0:
            continue
        x0 = xs.min()
        if x0 > 2 and resto[y, x0 - 1, 3] > 24 and y < h * preencher_ate:
            opacos = xs[resto[y, xs, 3] > 24]
            resto[y, opacos] = resto[y, x0 - 1]
        else:
            resto[y, xs, 3] = 0
    caixa = parte.getbbox()
    return parte.crop(caixa), Image.fromarray(resto, "RGBA"), caixa


def _girar_membro(parte, caixa, tamanho, pivo, angulo, grossura=1.0):
    """Gira o membro recortado em torno do ombro/quadril (pivo em
    fracoes do corpo), engrossando um pouco pra ler como golpe."""
    if grossura != 1.0:
        parte = parte.resize((int(parte.width * grossura), parte.height),
                             Image.BICUBIC)
    w, h = tamanho
    grande = Image.new("RGBA", (w * 2, h * 2), (0, 0, 0, 0))
    grande.paste(parte, (caixa[0] + w // 2, caixa[1] + h // 2))
    return grande.rotate(angulo, center=(pivo[0] * w + w // 2,
                                         pivo[1] * h + h // 2),
                         resample=Image.BICUBIC)


def _compor(resto, camada):
    w, h = resto.size
    saida = Image.new("RGBA", (w * 2, h * 2), (0, 0, 0, 0))
    saida.paste(resto, (w // 2, h // 2), resto)
    saida.alpha_composite(camada)
    return saida.crop(saida.getbbox())


def _linhas_velocidade(img, y_frac, cor=(249, 115, 22)):
    """Linhas de velocidade atras do punho/pe (golpe impulsivo)."""
    w, h = img.size
    tela = Image.new("RGBA", (w + int(h * 0.1), h), (0, 0, 0, 0))
    tela.paste(img, (0, 0), img)
    d = ImageDraw.Draw(tela)
    for dy in (-0.045, 0.0, 0.045):
        y = (y_frac + dy) * h
        d.line([(w * 0.60, y), (w * 0.92, y)], fill=cor + (200,),
               width=max(3, h // 160))
    return tela.crop(tela.getbbox())


def _estrela_impacto(img):
    """Estrela de impacto amarela na altura da cabeca (pose hit)."""
    w, h = img.size
    tela = Image.new("RGBA", (w + int(h * 0.12), h), (0, 0, 0, 0))
    tela.paste(img, (0, 0), img)
    d = ImageDraw.Draw(tela)
    cx, cy, raio = w * 0.78, h * 0.15, h * 0.055
    pontos = []
    for i in range(16):
        ang = i * math.pi / 8
        r = raio if i % 2 == 0 else raio * 0.42
        pontos.append((cx + math.cos(ang) * r, cy + math.sin(ang) * r))
    d.polygon(pontos, fill=(250, 204, 21, 235))
    return tela.crop(tela.getbbox())


def _poses_alex(base, mafia=False):
    """10 poses derivadas da variacao em pe (placeholder basico)."""
    poses = {"idle": base}
    poses["andar"] = _deformar(base, lambda u, v: (
        (0.5 - v) * 0.14 + (0.05 if u > 0.5 else -0.05) * max(0.0, v - 0.5),
        -0.02 * math.sin(v * math.pi)))
    braco, sem_braco, caixa_b = _recortar(
        base, BRACO_ALEX_MAFIA if mafia else BRACO_ALEX,
        preencher_ate=0.48 if mafia else 0.46)
    pivo_braco = (0.68, 0.27) if mafia else (0.71, 0.29)
    soco = _compor(sem_braco, _girar_membro(
        braco, caixa_b, base.size, pivo_braco, 80, grossura=1.5))
    poses["soco"] = _linhas_velocidade(soco, 0.30)
    dash = _compor(sem_braco, _girar_membro(
        braco, caixa_b, base.size, pivo_braco, 86, grossura=1.6))
    dash = _deformar(dash, lambda u, v: ((0.5 - v) * 0.16, 0.0))
    poses["especial"] = _linhas_velocidade(dash, 0.30)
    poses["taunt"] = _deformar(_compor(sem_braco, _girar_membro(
        braco, caixa_b, base.size, pivo_braco, 42, grossura=1.4)),
        lambda u, v: ((v - 0.5) * 0.07, 0.0))
    # No Chapeu de Mafia o braco dobrado girando cobre o rosto:
    # vitoria e so o corpo esticando pra cima, chapeu no lugar.
    poses["vitoria"] = _deformar(base, lambda u, v: (
        0.0, -(1 - v) * 0.05)) if mafia else _compor(
        sem_braco, _girar_membro(braco, caixa_b, base.size,
                                 pivo_braco, 152, grossura=1.4))
    perna, sem_perna, caixa_p = _recortar(
        base, PERNA_ALEX_MAFIA if mafia else PERNA_ALEX,
        preencher_ate=0.56)
    if mafia:
        # A perna da frente do terno e diagonal: girar o recorte
        # quebra a calca. Chute placeholder = avanco do corpo com
        # linhas de velocidade na altura da perna.
        chute = _deformar(base, lambda u, v: ((0.5 - v) * 0.18, 0.0))
    else:
        chute = _compor(sem_perna, _girar_membro(
            perna, caixa_p, base.size, (0.55, 0.49), 74, grossura=1.25))
    poses["chute"] = _linhas_velocidade(chute, 0.48)
    poses["agachar"] = _deformar(base, lambda u, v: (
        (0.5 - v) * 0.10, (1 - v) * 0.30))
    poses["pular"] = _deformar(base, lambda u, v: (
        (0.5 - v) * 0.16, (1 - v) * 0.17))
    poses["hit"] = _estrela_impacto(_deformar(base, lambda u, v: (
        (v - 0.5) * 0.26, -0.03 if v < 0.3 else 0.0)))
    return poses


def extrair_alex():
    """Gera as 5 skins x 10 poses do Alex em sprites/alex/skin<N>/."""
    total = 0
    for skin in range(1, 6):
        destino = os.path.join(SAIDA, "alex", f"skin{skin}")
        os.makedirs(destino, exist_ok=True)
        poses = _poses_alex(_base_alex(skin), mafia=(skin == 2))
        subtotal = 0
        for pose in POSES:
            img = poses[pose]
            com_margem = Image.new("RGBA", (img.width + 8, img.height + 8),
                                   (0, 0, 0, 0))
            com_margem.paste(img, (4, 4))
            escala = ALTURA_FINAL / com_margem.height
            img = com_margem.resize(
                (max(1, round(com_margem.width * escala)), ALTURA_FINAL),
                Image.LANCZOS)
            img = img.quantize(colors=192,
                               method=Image.FASTOCTREE).convert("RGBA")
            caminho = os.path.join(destino, f"{pose}.png")
            img.save(caminho, optimize=True)
            subtotal += os.path.getsize(caminho)
        print(f"alex skin{skin}: folha de variacoes -> 10 poses "
              f"derivadas (placeholder), {subtotal // 1024} KiB")
        total += subtotal
    return total


def main():
    # Uso: sem argumento extrai tudo; "alex" extrai so o Alex
    # (placeholder derivado), sem mexer nos sprites aprovados.
    if len(sys.argv) > 1 and sys.argv[1] == "alex":
        total = extrair_alex()
        print(f"TOTAL alex 5 skins x 10 poses = {total // 1024} KiB")
        return
    total = 0
    for personagem, skin, arquivo in FOLHAS:
        total += extrair(personagem, skin, arquivo)
    total += recolorir_mushi()
    total += extrair_alex()
    skins = len(FOLHAS) + len(RECOLORS_MUSHI) + 5
    print(f"TOTAL {skins} skins x 10 poses = {total // 1024} KiB "
          f"({total / 1048576:.2f} MiB)")


if __name__ == "__main__":
    main()
