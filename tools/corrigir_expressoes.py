#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
*** NAO REAPLICAR (0.30.5, pedido do Guigo 2026-12-17) ***
O Guigo rejeitou a boca redesenhada ("Ta com borrao",
"Ta estranho", renders 154-158) e mandou voltar pra BOCA
ORIGINAL NITIDA: os 430 sprites foram restaurados byte a
byte de tools/sprites-antes-expressoes.zip e a expressao
limpa e a original desenhada de cada pose, sem borrao nem
remendo e sem overlay por codigo. Esta ferramenta so volta
a aplicar com --guigo-aprovou-zoom, depois dele aprovar o
resultado em zoom. Sem a flag, ela se recusa a gravar.

Corrige as expressões faciais dos sprites (Aquela Galera - The Fighting Game mobile).

Problema: Piu, Alex, Mushi e Batuta (rodolpho) sorriam mostrando os dentes
em quase todas as poses, inclusive apanhando (hit) e caídos (cair).
Darkness (guigo) e Nuscas já eram sérios e NÃO são alterados.

Regra por pose:
  idle/andar/correr/pular/agachar -> sério/concentrado (boca fechada, reta)
  soco/chute/especial/levantar    -> esforço/raiva (dentes cerrados)
  bloquear                        -> tensão (dentes cerrados, boca menor)
  hit                             -> dor (boca aberta)
  cair                            -> KO (sem sorriso, boca relaxada)
  taunt/vitoria                   -> mantém o sorriso (provocação/vitória)
  bloquear2                       -> rosto escondido atrás dos braços: não mexe

Poses que já estavam certas (grito de esforço/dor, sem sorriso) são puladas
e estão listadas em PULAR com o motivo.

Método (revisado após o Guigo achar a 1ª versão exagerada e com
rabiscos): intervenção mínima e limpa -- apaga SÓ o bloco branco dos
dentes com um preenchimento suave em degradê amostrado da pele/barba
ao redor (sem clone-stamp, sem ruído, sem pontinhos de barba, sem
grade de dentes) e desenha UMA boca simples, antialiasada
(supersampling 4x só no recorte da boca), no tom do contorno do
sprite. Não muda corpo, roupa, olhos, sobrancelha nem likeness.
Intensidades pra ele escolher (opções A/B/C, render 137):
  A sutil (recomendada, aplicada) -- boca fechada curta e fina,
    esforço com dentes baixos e foscos, dor com abertura pequena
  B média  -- um pouco mais larga/alta, 1 divisão faint nos dentes
  C forte  -- mais larga/alta, ainda limpa (sem rabisco nem grade)
O overlay de expressão desenhado por código no jogo (sobrancelha/
olho/boca grossos por cima do sprite) foi REMOVIDO do MainActivity:
a expressão mora só no sprite, conforme a pose.
Vale para as 5 skins de cada personagem (a geometria é a mesma entre skins;
a âncora é refinada por skin quando possível).

Uso:
  python3 tools/corrigir_expressoes.py --dry-run            # folhas de conferência em /tmp (opção A)
  python3 tools/corrigir_expressoes.py --dry-run --opcao B  # idem, opção B (ou C)
  python3 tools/corrigir_expressoes.py                      # aplica a opção A nos PNGs de assets
  python3 tools/corrigir_expressoes.py --opcao B --zip      # aplica a B e reempacota tools/sprites.zip

Origem rastreável: na primeira aplicação, os PNGs originais alterados são
guardados em tools/sprites-antes-expressoes.zip. Nas execuções seguintes a
ferramenta lê os originais desse backup (reprodutível, sem corrigir por
cima da correção).
"""
import argparse
import io
import os
import sys
import zipfile

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(RAIZ, "app", "src", "main", "assets", "sprites")
BACKUP = os.path.join(RAIZ, "tools", "sprites-antes-expressoes.zip")
SPRITES_ZIP = os.path.join(RAIZ, "tools", "sprites.zip")

PERSONAGENS = ["piu", "alex", "mushi", "rodolpho"]  # guigo/nuscas já sérios
# largura real da boca em relação ao bloco branco dos dentes
# (bigode/barba escondem parte dos dentes do Mushi e do Batuta)
FATOR_BOCA = {"piu": 1.05, "alex": 1.30, "mushi": 1.75, "rodolpho": 1.65}

TIPO_POR_POSE = {}
for _p in ["idle", "idle2", "idle3", "andar", "andar2", "andar3",
           "correr", "correr2", "correr3", "pular", "pular2",
           "agachar", "agachar2"]:
    TIPO_POR_POSE[_p] = "serio"
for _p in ["soco", "soco2", "chute", "chute2", "especial", "especial2",
           "levantar"]:
    TIPO_POR_POSE[_p] = "esforco"
TIPO_POR_POSE["bloquear"] = "tensao"
TIPO_POR_POSE["hit"] = "dor"
TIPO_POR_POSE["hit2"] = "dor"
TIPO_POR_POSE["cair"] = "ko"
TIPO_POR_POSE["cair2"] = "dor"
# taunt/taunt2/vitoria/vitoria2: sorriso fica. bloquear2: rosto escondido.

# Poses já corretas (sem sorriso) ou sem rosto visível: não mexer.
PULAR = {
    ("rodolpho", "especial"): "grito de esforço na onda, sem sorriso",
    ("rodolpho", "especial2"): "grito de esforço, boca aberta",
    ("rodolpho", "hit2"): "dentes cerrados de dor, cabeça pra trás",
    ("rodolpho", "bloquear"): "boca escondida atrás do antebraço",
    ("rodolpho", "cair"): "barba cobre a boca, sem sorriso visível",
    ("rodolpho", "cair2"): "grito de dor caindo, sem sorriso",
    ("mushi", "hit"): "boca aberta de dor, cabeça pra trás",
    ("mushi", "hit2"): "boca aberta de dor, cabeça pra trás",
    ("mushi", "levantar"): "grito de esforço de perfil",
    ("mushi", "cair"): "olhos fechados, boca fechada no bigode (KO ok)",
    ("mushi", "cair2"): "boca aberta de susto/dor caindo",
    ("alex", "hit"): "boca de dor, cabeça pra trás",
    ("alex", "hit2"): "dentes cerrados de dor, cabeça pra trás",
    ("piu", "cair2"): "boca aberta de susto/dor caindo",
}

# Âncoras manuais (x, y, largura, altura do bloco dos dentes) onde a
# detecção automática falha ou pega tatuagem/brilho do braço.
ANCORA_MANUAL = {
    ("alex", "correr3"): (292, 76, 20, 13),
    ("alex", "soco2"): (262, 74, 20, 13),
    ("alex", "especial"): (286, 108, 15, 10),
    ("alex", "cair"): (46, 50, 7, 13),
    ("alex", "cair2"): (66, 10, 17, 11),
    ("mushi", "agachar"): (128, 42, 10, 6),
    ("mushi", "bloquear"): (118, 40, 11, 6),
    ("rodolpho", "agachar"): (118, 42, 10, 6),
    ("rodolpho", "levantar"): (178, 48, 9, 7),
    ("piu", "cair"): (50, 86, 9, 15),
}
# Onde o candidato certo é o 2º da detecção (o 1º é tatuagem/brilho).
CANDIDATO = {("rodolpho", "pular"): 1, ("rodolpho", "soco"): 1,
             ("rodolpho", "chute2"): 1}
# KO: só a boca relaxada; olho NÃO é redesenhado (traço por cima do
# olho virava rabisco e mexia na likeness).


def detectar_dentes(im_rgba, pose):
    """Candidatos a bloco de dentes: branco cercado de pele."""
    im = np.array(im_rgba).astype(int)
    altura, largura = im.shape[:2]
    r, g, b, a = im[:, :, 0], im[:, :, 1], im[:, :, 2], im[:, :, 3]
    branco = (a > 128) & (r > 168) & (g > 152) & (b > 128) & \
        ((np.max(im[:, :, :3], 2) - np.min(im[:, :, :3], 2)) < 70)
    pele = (a > 128) & (r > 110) & (r < 245) & (g > 55) & (g < 200) & \
        (b < 170) & (r > g + 18) & (g > b + 8)
    rotulos, n = ndimage.label(branco)
    candidatos = []
    for i in range(1, n + 1):
        m = rotulos == i
        s = int(m.sum())
        if s < 8 or s > 600:
            continue
        ys, xs = np.where(m)
        h = int(ys.max() - ys.min() + 1)
        w = int(xs.max() - xs.min() + 1)
        if w < 7 or h < 3 or h > 20 or w > 36 or w / h < 1.25:
            continue
        if pose.startswith("cair"):
            if xs.min() > 0.45 * largura:
                continue
        elif ys.min() < 18 or ys.max() > 0.6 * altura:
            continue
        anel = ndimage.binary_dilation(m, iterations=4) & \
            ~ndimage.binary_dilation(m, iterations=1)
        fracao_pele = float(pele[anel].mean()) if anel.sum() else 0
        if fracao_pele < 0.22:
            continue
        candidatos.append((s * fracao_pele ** 2, int(xs.min()),
                           int(ys.min()), w, h))
    candidatos.sort(reverse=True)
    return [(x, y, w, h) for _, x, y, w, h in candidatos]


def ancora(personagem, pose, im_rgba, referencia=None):
    """Âncora dos dentes: manual > candidato escolhido > detecção.
    Com `referencia` (âncora da skin1), refina na skin atual se houver
    candidato perto dela."""
    if (personagem, pose) in ANCORA_MANUAL:
        base = ANCORA_MANUAL[(personagem, pose)]
    else:
        candidatos = detectar_dentes(im_rgba, pose)
        indice = CANDIDATO.get((personagem, pose), 0)
        if referencia is None:
            if indice >= len(candidatos):
                return None
            base = candidatos[indice]
        else:
            base = referencia
            for cand in candidatos:
                # perto E tamanho parecido: sem isso, skin com cor
                # trocada pode casar com viseira/brilho perto da boca
                # (ex.: alex skin4 agachar virava remendo no rosto)
                if abs(cand[0] - referencia[0]) <= 8 and \
                        abs(cand[1] - referencia[1]) <= 8 and \
                        abs(cand[2] - referencia[2]) <= 6 and \
                        abs(cand[3] - referencia[3]) <= 5:
                    base = cand
                    break
            return base
    if referencia is not None:
        for cand in detectar_dentes(im_rgba, pose):
            if abs(cand[0] - base[0]) <= 8 and \
                    abs(cand[1] - base[1]) <= 8 and \
                    abs(cand[2] - base[2]) <= 6 and \
                    abs(cand[3] - base[3]) <= 5:
                return cand
    return base


def _amostra(arr, pontos):
    """Cor mediana de pontos (x, y) opacos; pele padrão se nenhum."""
    valores = []
    for px, py in pontos:
        px, py = int(px), int(py)
        if 0 <= py < arr.shape[0] and 0 <= px < arr.shape[1] \
                and arr[py, px, 3] > 128:
            valores.append(arr[py, px, :3])
    if not valores:
        return np.array([180.0, 120.0, 90.0])
    return np.median(valores, axis=0)



def corrigir(im_rgba, personagem, pose, tipo, ancora_dentes, opcao="A"):
    """Boca redesenhada limpa e profissional (v3, 2026-12-17).

    O Guigo achou a v2 feia/bugada: boca borrada (degrade suave +
    linha antialiasada sobre a paleta virava mancha, com resto do
    arco do sorriso). A v3 apaga dentes + arco com preenchimento
    em BANDAS DURAS de sombreamento amostradas da bochecha (jeito
    pixel-art, sem degrade/blur) e desenha a boca com contorno
    escuro firme, labio, dentes com sombra (sem grade) e abertura
    de dor com dentes em cima e lingua -- no angulo 3/4 do rosto.
    Opcoes pro Guigo escolher (zoom nos renders):
      A redesenhada limpa (aplicada) -- serio/esforco/dor/KO
      B original restaurada -- sorriso desenhado original, sempre
      C simples fechada -- so linha fina; esforco/dor discretos
    """
    if opcao == "B":
        return im_rgba.copy()
    x, y, w, h = ancora_dentes
    deitado = tipo == "ko"
    barba = personagem in ("mushi", "rodolpho")
    cx, cy = x + w / 2, y + h / 2
    arr = np.array(im_rgba).astype(float)
    yy, xx = np.mgrid[0:arr.shape[0], 0:arr.shape[1]]
    if deitado:
        rx, ry, ecx = w * 0.95, h * 0.62, cx
    else:
        rx, ry, ecx = w * 0.72 + 3, h * 0.82 + 2, cx - 2
    mascara = (((xx - ecx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1) & \
        (arr[:, :, 3] > 10)

    # Preenchimento por difusao local (segue o sombreamento real
    # da bochecha/barba) POSTERIZADO em faixas duras: sem degrade
    # borrado e sem remendo chapado de cor diferente.
    ys, xs = np.where(mascara)
    y0c, y1c = max(0, ys.min() - 4), min(arr.shape[0], ys.max() + 5)
    x0c, x1c = max(0, xs.min() - 4), min(arr.shape[1], xs.max() + 5)
    rec = arr[y0c:y1c, x0c:x1c, :3].copy()
    mrec = mascara[y0c:y1c, x0c:x1c]
    borda = ndimage.binary_dilation(mrec, iterations=2) & ~mrec
    if borda.any():
        rec[mrec] = rec[borda].mean(axis=0)
    for _ in range(240):
        media = (np.roll(rec, 1, 0) + np.roll(rec, -1, 0) +
                 np.roll(rec, 1, 1) + np.roll(rec, -1, 1)) / 4
        rec[mrec] = media[mrec]
    passo = 24.0
    rec[mrec] = np.round(rec[mrec] / passo) * passo
    saida = arr.copy()
    saida[y0c:y1c, x0c:x1c, :3] = np.where(
        mrec[:, :, None], rec, saida[y0c:y1c, x0c:x1c, :3])
    im = Image.fromarray(np.clip(saida, 0, 255).astype(np.uint8), "RGBA")

    S = 6
    margem = int(w * 1.3) + 10
    caixa = (max(0, int(cx) - margem), max(0, int(cy) - margem),
             min(im.width, int(cx) + margem),
             min(im.height, int(cy) + margem))
    recorte = im.crop(caixa)
    grande = recorte.resize((recorte.width * S, recorte.height * S),
                            Image.NEAREST)
    d = ImageDraw.Draw(grande, "RGBA")
    ox, oy = caixa[0], caixa[1]

    def pt(px, py):
        return ((px - ox) * S, (py - oy) * S)

    contorno = (58, 30, 22, 255)
    labio = (146, 74, 58, 150)
    dentes = (242, 238, 228, 255)
    dentes_sombra = (196, 188, 172, 255)
    lb = (h if deitado else w) * FATOR_BOCA[personagem]
    if barba and not deitado:
        lb *= 0.82
    slant = lb * 0.10  # rosto 3/4: canto direito mais alto
    simples = opcao == "C"
    if tipo == "serio" or (simples and tipo in ("esforco", "tensao")):
        mw = lb * (0.80 if simples else 0.92)
        x0, x1, ly = cx - mw / 2, cx + mw / 2, cy + 1
        if not simples:
            d.line([pt(x0 + 2, ly + 2.2 - slant * 0.4), pt(cx, ly + 3.4),
                    pt(x1 - 2, ly + 1.6 - slant)],
                   fill=labio, width=int(1.6 * S), joint="curve")
        d.line([pt(x0, ly + slant * 0.5), pt(cx - mw * 0.18, ly + 0.9),
                pt(cx + mw * 0.22, ly + 0.7 - slant * 0.4),
                pt(x1, ly - slant + 0.6)],
               fill=contorno, width=int(2.0 * S), joint="curve")
        d.line([pt(x0, ly + slant * 0.5), pt(x0 + 1.5, ly + 2.6)],
               fill=contorno, width=int(1.4 * S))
    elif tipo in ("esforco", "tensao"):
        mw = lb * 0.92
        mh = max(5.0, lb * (0.34 if tipo == "esforco" else 0.27))
        x0, x1 = cx - mw / 2, cx + mw / 2
        y0, y1 = cy - mh / 2, cy + mh / 2
        poly = [pt(x0, y0 + slant * 0.6), pt(x1 - 1, y0 - slant),
                pt(x1, y1 - slant * 0.7), pt(x0 + 1, y1 + slant * 0.3)]
        d.polygon(poly, fill=dentes)
        d.polygon([pt(x0 + 1, cy + mh * 0.20),
                   pt(x1 - 1, cy + mh * 0.20 - slant * 0.8),
                   pt(x1, y1 - slant * 0.7), pt(x0 + 1, y1 + slant * 0.3)],
                  fill=dentes_sombra)
        d.line(poly + [poly[0]], fill=contorno,
               width=int(1.9 * S), joint="curve")
        d.line([pt(x0 + 1.5, cy + slant * 0.2),
                pt(x1 - 1.5, cy - slant * 0.8)],
               fill=(160, 135, 115, 130), width=int(1.0 * S))
    elif tipo == "dor":
        mw = lb * (0.70 if simples else 0.88)
        mh = max(6.0, lb * (0.36 if simples else 0.52))
        x0, x1 = cx - mw / 2, cx + mw / 2
        y0, y1 = cy - mh / 2, cy + mh / 2
        d.ellipse([pt(x0, y0), pt(x1, y1)], fill=(96, 34, 32, 255),
                  outline=contorno, width=int(1.9 * S))
        if not simples:
            d.pieslice([pt(x0 + 1.5, y0 + 0.8),
                        pt(x1 - 1.5, y0 + mh * 0.62)],
                       start=180, end=360, fill=dentes)
            d.pieslice([pt(x0 + mw * 0.25, y1 - mh * 0.42),
                        pt(x1 - mw * 0.2, y1 + mh * 0.1)],
                       start=0, end=180, fill=(168, 84, 78, 255))
    elif tipo == "ko":
        ml = lb * 0.60
        pts = [pt(cx + 0.8 * np.sin(tt * np.pi), cy - ml / 2 + tt * ml)
               for tt in np.linspace(0, 1, 16)]
        d.line(pts, fill=contorno, width=int(2.0 * S), joint="curve")
    im.paste(grande.resize(recorte.size, Image.LANCZOS), caixa[:2])
    return im

def salvar_com_paleta_original(corrigida, dados_originais, destino):
    """Salva reusando a paleta/transparência do PNG original.

    Quantizar a imagem inteira remexe a paleta e muda pixels do
    corpo todo (pontinhos). Aqui só os pixels da boca ganham o
    índice de cor mais próximo da paleta original; o resto do
    sprite fica pixel a pixel idêntico ao original.
    """
    original_p = Image.open(io.BytesIO(dados_originais))
    if original_p.mode != "P":
        corrigida.save(destino)
        return
    paleta = np.array(original_p.getpalette()[:768],
                      dtype=int).reshape(256, 3)
    transparencia = original_p.info.get("transparency")
    if isinstance(transparencia, (bytes, bytearray)):
        alfa_paleta = np.frombuffer(bytes(transparencia),
                                    dtype=np.uint8).astype(int)
        alfa_paleta = np.pad(alfa_paleta, (0, 256 - len(alfa_paleta)),
                             constant_values=255)
    else:
        alfa_paleta = np.full(256, 255)
    indices = np.array(original_p).copy()
    orig_rgba = np.array(original_p.convert("RGBA")).astype(int)
    nova_rgba = np.array(corrigida).astype(int)
    mudou = (np.abs(orig_rgba - nova_rgba).max(axis=2) > 8) & \
        (nova_rgba[:, :, 3] > 128)
    ys, xs = np.where(mudou)
    if len(xs):
        opacos = np.where(alfa_paleta > 200)[0]
        cores = paleta[opacos]
        alvos = nova_rgba[ys, xs, :3]
        for inicio in range(0, len(xs), 512):
            bloco = alvos[inicio:inicio + 512]
            dist = ((bloco[:, None, :] - cores[None, :, :]) ** 2).sum(2)
            indices[ys[inicio:inicio + 512],
                    xs[inicio:inicio + 512]] = opacos[dist.argmin(1)]
    saida = Image.fromarray(indices, "P")
    saida.putpalette(original_p.getpalette())
    if transparencia is not None:
        saida.save(destino, transparency=transparencia)
    else:
        saida.save(destino)


def caminho(personagem, skin, pose):
    return os.path.join(ASSETS, personagem, skin, pose + ".png")


def ler_original(personagem, skin, pose, backup):
    """Lê o PNG original: do backup, se já existir; senão, do assets."""
    nome = f"sprites/{personagem}/{skin}/{pose}.png"
    if backup is not None and nome in backup.namelist():
        dados = backup.read(nome)
    else:
        with open(caminho(personagem, skin, pose), "rb") as f:
            dados = f.read()
    return Image.open(io.BytesIO(dados)).convert("RGBA"), dados


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true",
                        help="não grava; gera folhas de conferência em /tmp")
    parser.add_argument("--zip", action="store_true",
                        help="reempacota tools/sprites.zip ao final")
    parser.add_argument("--opcao", choices=["A", "B", "C"], default="A",
                        help="A redesenhada limpa, B original, C simples")
    parser.add_argument("--guigo-aprovou-zoom", action="store_true",
                        help="so com o Guigo aprovando em zoom "
                             "(boca original restaurada na 0.30.5)")
    args = parser.parse_args()
    if not args.dry_run and not args.guigo_aprovou_zoom:
        print("NAO APLICADO: boca original nitida restaurada a "
              "pedido do Guigo (borrao rejeitado). So reaplicar "
              "com --guigo-aprovou-zoom apos aprovacao dele "
              "em zoom.")
        return 2

    backup = zipfile.ZipFile(BACKUP) if os.path.exists(BACKUP) else None
    novos_originais = {}   # nome no zip -> bytes (pra criar o backup)
    resultados = {}        # (personagem, pose) -> imagem corrigida skin1
    alterados = pulados = sem_ancora = 0

    for personagem in PERSONAGENS:
        for pose, tipo in sorted(TIPO_POR_POSE.items()):
            if (personagem, pose) in PULAR:
                pulados += 5
                continue
            referencia = None
            for skin in ["skin1", "skin2", "skin3", "skin4", "skin5"]:
                original, dados = ler_original(personagem, skin, pose, backup)
                ancora_dentes = ancora(personagem, pose, original, referencia)
                if ancora_dentes is None:
                    print(f"SEM ÂNCORA: {personagem} {pose} {skin}")
                    sem_ancora += 1
                    continue
                if skin == "skin1":
                    referencia = ancora_dentes
                corrigida = corrigir(original, personagem, pose, tipo,
                                     ancora_dentes, args.opcao)
                if skin == "skin1":
                    resultados[(personagem, pose)] = (original, corrigida,
                                                      ancora_dentes, tipo)
                if not args.dry_run:
                    nome = f"sprites/{personagem}/{skin}/{pose}.png"
                    if backup is None:
                        novos_originais[nome] = dados
                    salvar_com_paleta_original(
                        corrigida, dados,
                        caminho(personagem, skin, pose))
                alterados += 1

    if not args.dry_run and backup is None and novos_originais:
        with zipfile.ZipFile(BACKUP, "w", zipfile.ZIP_DEFLATED) as z:
            for nome, dados in sorted(novos_originais.items()):
                z.writestr(nome, dados)
        print(f"backup dos originais: {BACKUP} ({len(novos_originais)} PNGs)")

    if args.dry_run:
        for personagem in PERSONAGENS:
            itens = [(pose, v) for (p, pose), v in sorted(resultados.items())
                     if p == personagem]
            W, H = 330, 200
            colunas = 5
            linhas = (len(itens) + colunas - 1) // colunas
            folha = Image.new("RGB", (W * colunas, H * linhas), (30, 28, 40))
            d = ImageDraw.Draw(folha)
            for i, (pose, (orig, nova, anc, tipo)) in enumerate(itens):
                x, y, w, h = anc
                for j, im in enumerate([orig, nova]):
                    recorte = im.crop((max(0, x - 58), max(0, y - 78),
                                       x + w + 48, y + h + 48))
                    fundo = Image.new("RGB", recorte.size, (40, 38, 55))
                    fundo.paste(recorte, (0, 0), recorte)
                    fundo = fundo.resize((fundo.width * 2, fundo.height * 2),
                                         Image.NEAREST)
                    fundo.thumbnail((W // 2 - 6, H - 28))
                    folha.paste(fundo, ((i % colunas) * W + 4 + j * (W // 2),
                                        (i // colunas) * H + 24))
                d.text(((i % colunas) * W + 6, (i // colunas) * H + 5),
                       f"{pose} {tipo} antes|depois", fill=(255, 255, 150))
            destino = f"/tmp/expressoes-{personagem}-opcao{args.opcao}.png"
            folha.save(destino)
            print("folha:", destino)

    if args.zip and not args.dry_run:
        total = 0
        with zipfile.ZipFile(SPRITES_ZIP, "w", zipfile.ZIP_DEFLATED) as z:
            for raiz, _, arquivos in os.walk(ASSETS):
                for arquivo in sorted(arquivos):
                    if arquivo.endswith(".png"):
                        completo = os.path.join(raiz, arquivo)
                        nome = "sprites/" + os.path.relpath(completo, ASSETS)
                        z.write(completo, nome)
                        total += 1
        print(f"sprites.zip reempacotado: {total} PNGs")

    print(f"opção {args.opcao} | alterados: {alterados} | "
          f"pulados (já certos): {pulados} | "
          f"sem âncora: {sem_ancora}")
    return 1 if sem_ancora else 0


if __name__ == "__main__":
    sys.exit(main())
