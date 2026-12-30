#!/usr/bin/env python3
"""Recorta as 24 poses k_* (triplo 4 do Darkness, 2026-12-26).

Molde: tools/triplo3-darkness-2026-12-26/aplicar_triplo3.py
(chroma verde amostrado dos cantos + componentes conectados,
vizinha fundida dividida pelo centro mais perto). Prefixo NOVO
k_ (nenhum k_* existia na pasta guigo), folhas 1600x800 grade
3 colunas x 2 linhas leitura esquerda->direita cima->baixo de
opcoes/darkness-triplo4-2026-12-26/folhas. Escala uniforme POR
FOLHA pela referencia em pe: folha1 defender_passo_tras -> 435,
folha3 idle_respiracao_alta -> 435, folha4 vitoria_garra_peito
-> 435 (em pe inteiras); folha2 garra_gancho_curto -> 370
(referencia em guarda/lunge, mais baixa que o em pe inteiro --
alvo proporcional pra nao inflar as cargas baixas da folha).
Canvas comum altura 520, pes na base, em
sprites/guigo/skin1/k_<pose>.png -- fatorPose k_* = 520/440 =
1.1818f. Ressalvas das folhas: defender_impacto_alto rosto
escondido; rekka1_recupera garra enrolada quase punho;
agachar_descendo mao no chao (fim da descida); cargas com
cabelo no rosto; chute medio nao e baixo (buraco do chute
baixo segue aberto). Folha gerada da referencia aprovada: nao
e desenho a mao literal, nao aprovado pelo Guigo, 60%/faltam
40%, local sem subir. Gera manifesto-assets.json + contato.
"""
import json
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage

BASE = Path(__file__).resolve().parents[3]  # jogo-luta-3ds
MOBILE = BASE / "mobile"
CANVAS_H = 520

# (folha, pose de referencia, alvo px da referencia, poses na ordem)
FOLHAS = [
    ("folha1-defender-apanhar-cair-levantar.webp",
     "defender_passo_tras", 435,
     ["defender_impacto_alto", "defender_passo_tras",
      "apanhar_cabeca_tras", "apanhar_barriga_dobrado",
      "cair_girando_lado", "levantar_apoio_garra"]),
    ("folha2-rekka-garras-especial-super.webp",
     "garra_gancho_curto", 370,
     ["rekka1_prep_baixa", "rekka1_recupera",
      "garra_dupla_descendente", "garra_gancho_curto",
      "especial_prep_agachado", "super_prep_ajoelhado"]),
    ("folha3-idle-agachar-chute-medio.webp",
     "idle_respiracao_alta", 435,
     ["idle_respiracao_alta", "idle_garra_baixando",
      "agachar_descendo", "agachar_subindo",
      "chute_medio_prep", "chute_medio_extensao"]),
    ("folha4-entrada-vitoria-taunt-andar-correr-pular.webp",
     "vitoria_garra_peito", 435,
     ["entrada_virada_casaco", "vitoria_garra_peito",
      "taunt_chama_garras", "andar_contato_frente",
      "correr_suspensao", "pular_descida_garra"]),
]


def remover_chroma(img):
    rgb = np.asarray(img.convert("RGB")).astype(np.float32)
    cantos = np.concatenate([rgb[:12, :12].reshape(-1, 3),
                             rgb[:12, -12:].reshape(-1, 3),
                             rgb[-12:, :12].reshape(-1, 3),
                             rgb[-12:, -12:].reshape(-1, 3)])
    fundo = np.median(cantos, axis=0)
    dist = np.sqrt(((rgb - fundo) ** 2).sum(axis=2))
    alpha = np.clip((dist - 40) / 70, 0, 1)
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    if fundo[1] > fundo[0] and fundo[1] > fundo[2]:  # verde
        g = np.where(g > np.maximum(r, b), np.maximum(r, b), g)
    else:  # magenta
        m = np.minimum(r, b) - g
        spill = np.clip(m - 25, 0, None)
        spill = np.where(b - r >= 60, 0, spill)
        r = np.clip(r - spill, 0, 255)
        b = np.clip(b - spill, 0, 255)
    return np.dstack([r, g, b, alpha * 255]).astype(np.uint8), fundo


def divisores(ocup, partes):
    n = len(ocup)
    cortes = [0]
    for k in range(1, partes):
        alvo = round(n * k / partes)
        jan = max(20, round(n * 0.08))
        trecho = ocup[max(0, alvo - jan):alvo + jan]
        cortes.append(max(0, alvo - jan) + int(np.argmin(trecho)))
    return cortes + [n]


def recortar(caminho, cols, rows, nomes):
    rgba, fundo = remover_chroma(Image.open(caminho))
    h, w = rgba.shape[:2]
    mascara = rgba[..., 3] > 24
    xs_c = divisores(mascara.sum(axis=0), cols)
    ys_c = divisores(mascara.sum(axis=1), rows)
    centros = []
    for row in range(rows):
        for col in range(cols):
            cel = mascara[ys_c[row]:ys_c[row + 1],
                          xs_c[col]:xs_c[col + 1]]
            rot, _ = ndimage.label(cel)
            areas = ndimage.sum(cel, rot, range(1, rot.max() + 1))
            ys, xs = np.nonzero(rot == int(np.argmax(areas)) + 1)
            centros.append((ys.mean() + ys_c[row],
                            xs.mean() + xs_c[col]))
    comp, ncomp = ndimage.label(mascara)
    rotulo = np.full((h, w), -1, dtype=np.int16)
    for i in range(1, ncomp + 1):
        sel = comp == i
        if int(sel.sum()) < 40:
            continue
        donos = [idx for idx, (cy, cx) in enumerate(centros)
                 if 0 <= int(cy) < h and 0 <= int(cx) < w
                 and sel[int(cy), int(cx)]]
        if len(donos) <= 1:
            if donos:
                dono = donos[0]
            else:
                ys, xs = np.nonzero(sel)
                dono = int(np.argmin(
                    [(ys.mean() - cy) ** 2 + (xs.mean() - cx) ** 2
                     for cy, cx in centros]))
            rotulo[sel] = dono
        else:
            sementes = np.ones((h, w), bool)
            for idx in donos:
                cy, cx = centros[idx]
                sementes[int(cy), int(cx)] = False
            _, inds = ndimage.distance_transform_edt(
                sementes, return_indices=True)
            mapa = {(int(centros[idx][0]), int(centros[idx][1])): idx
                    for idx in donos}
            ys, xs = np.nonzero(sel)
            for y, x in zip(ys, xs):
                rotulo[y, x] = mapa[(int(inds[0][y, x]),
                                     int(inds[1][y, x]))]
    saida = {}
    for idx, nome in enumerate(nomes):
        sel = rotulo == idx
        rot, _ = ndimage.label(sel)
        if rot.max():
            areas = ndimage.sum(sel, rot, range(1, rot.max() + 1))
            sel = np.isin(rot, np.nonzero(areas >= 40)[0] + 1)
        ys, xs = np.nonzero(sel)
        y0, y1 = max(0, ys.min() - 6), min(h, ys.max() + 7)
        x0, x1 = max(0, xs.min() - 6), min(w, xs.max() + 7)
        rec = rgba[y0:y1, x0:x1].copy()
        rec[~sel[y0:y1, x0:x1], 3] = 0
        saida[nome] = (Image.fromarray(rec),
                       [int(x0), int(y0), int(x1), int(y1)],
                       fundo.tolist())
    return saida


def main():
    destino = MOBILE / "app/src/main/assets/sprites/guigo/skin1"
    itens = []
    for folha, ref, alvo, poses in FOLHAS:
        rec = recortar(BASE / "opcoes/darkness-triplo4-2026-12-26"
                       / "folhas" / folha, 3, 2, poses)
        esc = alvo / rec[ref][0].height
        print(folha, "ref", ref, rec[ref][0].size,
              "escala", round(esc, 4))
        for pose in poses:
            im, caixa, fundo = rec[pose]
            nw = max(1, round(im.width * esc))
            nh = max(1, round(im.height * esc))
            if nh > CANVAS_H:
                k = CANVAS_H / nh
                nw, nh = round(nw * k), CANVAS_H
            red = im.resize((nw, nh), Image.LANCZOS)
            canvas = Image.new("RGBA", (nw, CANVAS_H), (0, 0, 0, 0))
            canvas.paste(red, (0, CANVAS_H - nh), red)
            canvas.save(destino / f"k_{pose}.png", optimize=True)
            itens.append({"pose": pose, "folha": folha,
                          "referencia_escala": ref,
                          "alvo_referencia_px": alvo,
                          "escala": round(esc, 4),
                          "arquivo": f"sprites/guigo/skin1/k_{pose}.png",
                          "crua": [im.width, im.height],
                          "conteudo": [nw, nh],
                          "canvas": [nw, CANVAS_H]})
            print(" ", pose, "crua", im.size, "conteudo", nw, nh)
    assert len(itens) == 24
    manifesto = {"data": "2026-12-26", "canvas_h": CANVAS_H,
                 "fator_pose_k": round(CANVAS_H / 440, 4),
                 "referencia_conteudo_px": 435,
                 "lutador": "darkness", "pasta": "guigo",
                 "poses": itens}
    (Path(__file__).parent / "manifesto-assets.json").write_text(
        json.dumps(manifesto, ensure_ascii=False, indent=1),
        encoding="utf-8")
    # contato das aplicadas (conferencia, nao e captura do jogo)
    contatos = MOBILE / "capturas-reais/triplo4-darkness-2026-12-26"
    contatos.mkdir(parents=True, exist_ok=True)
    cel_w, cel_h, rot_h, cols = 300, 340, 30, 6
    grade = Image.new("RGB", (cols * cel_w, 4 * (cel_h + rot_h)),
                      (24, 16, 40))
    d = ImageDraw.Draw(grade)
    try:
        fonte = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 20)
    except OSError:
        fonte = ImageFont.load_default()
    for i, it in enumerate(itens):
        im = Image.open(destino / f"k_{it['pose']}.png")
        im.thumbnail((cel_w - 12, cel_h - 12), Image.LANCZOS)
        cx, cy = (i % cols) * cel_w, (i // cols) * (cel_h + rot_h)
        grade.paste(im, (cx + (cel_w - im.width) // 2,
                         cy + cel_h - im.height - 6), im)
        d.text((cx + 8, cy + cel_h + 4), it["pose"],
               fill=(220, 190, 255), font=fonte)
    grade.save(contatos / "contato-darkness-k-aplicadas.png")
    print("contato", contatos / "contato-darkness-k-aplicadas.png")


if __name__ == "__main__":
    main()
