#!/usr/bin/env python3
"""Recorta as 24 poses dk20_* (triplo20 Darkness, 2026-12-28).
Preparacao e volta de max/andar/bloquear/bloquear_agachado/agachar/levantar/rec_aerea/virar_corrida/descer_defesa/subir_defesa/pouso_corrida/sair_guarda_agachado, chroma verde, grade
3x2, escala por folha pela referencia em pe -> 435, canvas 520
pes na base, dk20_<pose>.png, fator 1.1818f. Folha gerada da
opcao D + contato triplo19, conferidas uma a uma, nenhuma
descartada, sem aprovacao do Guigo, 75%/25%, local sem subir."""
import json
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage

BASE = Path(__file__).resolve().parents[3]
MOBILE = BASE / "mobile"
CANVAS_H = 520

FOLHAS = [
    ("folha1-max-andar-bloquear.webp", "max_volta_garras", 435,
     ["max_prep_garras", "max_volta_garras",
      "andar_prep_garras", "andar_volta_garras",
      "bloquear_prep_garras", "bloquear_volta_garras"]),
    ("folha2-bloquearag-agachar-levantar.webp", "agachar_volta_garras", 435,
     ["bloquear_agachado_prep_garras", "bloquear_agachado_volta_garras",
      "agachar_prep_garras", "agachar_volta_garras",
      "levantar_prep_garras", "levantar_volta_garras"]),
    ("folha3-recaerea-virarcorrida-descerdefesa.webp", "descer_defesa_volta_garras", 435,
     ["rec_aerea_prep_garras", "rec_aerea_volta_garras",
      "virar_corrida_prep_garras", "virar_corrida_volta_garras",
      "descer_defesa_prep_garras", "descer_defesa_volta_garras"]),
    ("folha4-subirdefesa-pousocorrida-sairguardaag.webp", "sair_guarda_agachado_volta_garras", 435,
     ["subir_defesa_prep_garras", "subir_defesa_volta_garras",
      "pouso_corrida_prep_garras", "pouso_corrida_volta_garras",
      "sair_guarda_agachado_prep_garras", "sair_guarda_agachado_volta_garras"]),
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
        rec = recortar(BASE / "opcoes/darkness-triplo20-2026-12-28"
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
            canvas.save(destino / f"dk20_{pose}.png", optimize=True)
            itens.append({"pose": pose, "folha": folha,
                          "referencia_escala": ref,
                          "alvo_referencia_px": alvo,
                          "escala": round(esc, 4),
                          "arquivo": f"sprites/guigo/skin1/dk20_{pose}.png",
                          "crua": [im.width, im.height],
                          "conteudo": [nw, nh],
                          "canvas": [nw, CANVAS_H]})
            print(" ", pose, "crua", im.size, "conteudo", nw, nh)
    assert len(itens) == 24
    manifesto = {"data": "2026-12-28", "canvas_h": CANVAS_H,
                 "fator_pose_dk20": round(CANVAS_H / 440, 4),
                 "referencia_conteudo_px": 435,
                 "lutador": "darkness", "pasta": "guigo",
                 "poses": itens}
    (Path(__file__).parent / "manifesto-assets.json").write_text(
        json.dumps(manifesto, ensure_ascii=False, indent=1),
        encoding="utf-8")
    # contato das aplicadas (conferencia, nao e captura do jogo)
    contatos = MOBILE / "capturas-reais/triplo20-darkness-2026-12-28"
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
        im = Image.open(destino / f"dk20_{it["pose"]}.png")
        im.thumbnail((cel_w - 12, cel_h - 12), Image.LANCZOS)
        cx, cy = (i % cols) * cel_w, (i // cols) * (cel_h + rot_h)
        grade.paste(im, (cx + (cel_w - im.width) // 2,
                         cy + cel_h - im.height - 6), im)
        d.text((cx + 8, cy + cel_h + 4), it["pose"],
               fill=(220, 190, 255), font=fonte)
    grade.save(contatos / "contato-darkness-dk20-aplicadas.png")
    print("contato", contatos / "contato-darkness-dk20-aplicadas.png")


if __name__ == "__main__":
    main()
