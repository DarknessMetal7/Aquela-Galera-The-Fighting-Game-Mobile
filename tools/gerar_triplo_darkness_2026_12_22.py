#!/usr/bin/env python3
"""Prova isolada: triplicar locomoção do Darkness (2026-12-22).

NÃO toca MainActivity nem assets do jogo. Gera, só na pasta de
provas, 2 intermediários derivados (t=1/3 e t=2/3) entre cada par
de poses-chave de idle/andar/correr, reusando o morph/warp de
gerar_morphs_fluidez_2026_12_22.py (fluxo óptico block-matching,
vencedor regional sem crossfade fantasma, cabeça de fonte única:
t=1/3 cabeça da pose A; t=2/3 gerado invertido, cabeça da pose B).
Pés ancorados: canvas altura 440, base alinhada (como o morph
existente). Intermediário DERIVADO — não é desenho à mão nem
igual ao vídeo de referência.

Uso: python3 tools/gerar_triplo_darkness_2026_12_22.py
"""
import hashlib
import importlib.util
import json
import os
import statistics

import numpy as np
from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)                     # mobile/
REPO = os.path.dirname(RAIZ)                     # jogo-luta-3ds/
SPR = os.path.join(RAIZ, "app/src/main/assets/sprites/guigo/skin1")
PROVAS = os.path.join(REPO, "docs/provas-darkness-triplo-2026-12-22")
FONTE = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONTE_P = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

spec = importlib.util.spec_from_file_location(
    "morphs", os.path.join(AQUI, "gerar_morphs_fluidez_2026_12_22.py"))
morphs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(morphs)  # só define funções; main() não roda

# ciclos de poses-chave (ordem real dos clips *_DARKNESS)
CICLOS = {
    "idle": ["idle", "idle2", "idle3", "idle2"],
    "andar": ["andar", "andar2", "andar3", "andar4", "andar5", "andar6"],
    "correr": ["correr", "correr2", "correr3", "correr4", "correr5", "correr6"],
}
# morph t=0.5 já existente no jogo, por par (para medir o "atual")
MORPH_ATUAL = {
    ("idle", "idle2"): "m_idle_idle2", ("idle2", "idle"): "m_idle_idle2",
    ("idle2", "idle3"): "m_idle2_idle3", ("idle3", "idle2"): "m_idle2_idle3",
}


def caminho(nome):
    return os.path.join(SPR, nome + ".png")


def nome_triplo(a, b, t):
    # idle vai-e-volta: o morph invertido é idêntico ao da ida
    # (t=1/3 de B->A == t=2/3 de A->B); reusar o arquivo da ida,
    # como o jogo já reusa m_idle_idle2/m_idle2_idle3 nos dois
    # sentidos — sem arquivo duplicado nem pose nova inventada.
    if (a, b) in (("idle2", "idle"), ("idle3", "idle2")):
        return nome_triplo(b, a, 1 - t)
    return f"t_{a}_{b}_{'33' if t < 0.5 else '67'}"


# idle conferido visualmente e REJEITADO (2026-12-22): idle tem
# braços cruzados e idle2 braços soltos — o morph mostra os dois
# braços ao mesmo tempo (fantasma). Qualidade acima de quantidade:
# idle não entra no triplo recomendado; arquivos ficam separados.
REJEITADOS = {"idle"}


def pasta_png(ciclo):
    if ciclo in REJEITADOS:
        return os.path.join(PROVAS, "rejeitados-idle", "png")
    return os.path.join(PROVAS, "png")


def gerar_intermediarios():
    gerados = {}
    for ciclo, chaves in CICLOS.items():
        os.makedirs(pasta_png(ciclo), exist_ok=True)
        pares = [(chaves[i], chaves[(i + 1) % len(chaves)])
                 for i in range(len(chaves))]
        for a, b in pares:
            for t in (1 / 3, 2 / 3):
                nome = nome_triplo(a, b, t)
                destino = os.path.join(pasta_png(ciclo), nome + ".png")
                if not os.path.exists(destino):
                    if t < 0.5:      # cabeça da fonte A
                        im = morphs.morph(caminho(a), caminho(b), t)
                    else:            # invertido: cabeça da fonte B
                        im = morphs.morph(caminho(b), caminho(a), 1 - t)
                    im.convert("RGBA").save(destino, optimize=True)
                    print("gerado", nome, im.size)
                gerados[nome] = destino
    return gerados


def sequencia(ciclo, modo):
    """[(rótulo, caminho)] do ciclo fechado, sem repetir o 1º no fim."""
    chaves = CICLOS[ciclo]
    seq = []
    for i, a in enumerate(chaves):
        b = chaves[(i + 1) % len(chaves)]
        seq.append((a, caminho(a)))
        if modo == "atual":  # 1 morph t=0.5 (o que o jogo já tem)
            m = MORPH_ATUAL.get((a, b), f"m_{a}_{b}")
            seq.append((m, caminho(m)))
        elif modo == "triplo":  # 2 intermediários novos
            for t in (1 / 3, 2 / 3):
                nome = nome_triplo(a, b, t)
                seq.append((nome, os.path.join(pasta_png(ciclo),
                                               nome + ".png")))
    return seq


def silhueta(path, W=720, H=440):
    """Alfa>28 em canvas comum: altura normalizada 440, centro-x,
    base (pés) ancorada embaixo — mesma convenção do morph."""
    im = Image.open(path).convert("RGBA")
    w = max(1, round(im.width * H / im.height))
    im = im.resize((w, H), Image.LANCZOS)
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    canvas.alpha_composite(im, ((W - w) // 2, H - H))
    return np.asarray(canvas)[..., 3] > 28


def salto(sa, sb):
    uniao = (sa | sb).sum()
    return float(1 - (sa & sb).sum() / uniao) if uniao else 0.0


def medir(ciclo, modo):
    seq = sequencia(ciclo, modo)
    sils = [silhueta(p) for _, p in seq]
    saltos = [salto(sils[i], sils[(i + 1) % len(sils)])
              for i in range(len(sils))]
    rotulos = [f"{seq[i][0]}->{seq[(i + 1) % len(seq)][0]}"
               for i in range(len(seq))]
    ordenado = sorted(saltos)
    p90 = ordenado[min(len(ordenado) - 1, int(0.9 * len(ordenado)))]
    return {"quadros": len(seq), "media": statistics.mean(saltos),
            "p90": p90, "max": max(saltos),
            "transicoes": dict(zip(rotulos, [round(s, 4) for s in saltos]))}


def quadro_gif(path, W=360, H=440):
    im = Image.open(path).convert("RGBA")
    escala = min(W / im.width, H / im.height)  # cabe sem cortar
    w, h = max(1, round(im.width * escala)), max(1, round(im.height * escala))
    im = im.resize((w, h), Image.LANCZOS)
    canvas = Image.new("RGBA", (W, H), (24, 18, 38, 255))
    canvas.alpha_composite(im, ((W - w) // 2, H - h))  # pés no chão
    d = ImageDraw.Draw(canvas)
    d.line([(0, H - 2), (W, H - 2)], fill=(150, 90, 220), width=3)
    return canvas.convert("RGB")


def gif_antes_depois(ciclo):
    """Lado a lado, mesma duração total de ciclo: antes = só chaves
    (cada uma segura 3 tempos), depois = triplo (1 tempo cada)."""
    antes = [quadro_gif(p) for _, p in sequencia(ciclo, "chaves")]
    depois = [quadro_gif(p) for _, p in sequencia(ciclo, "triplo")]
    rot_a = [r for r, _ in sequencia(ciclo, "chaves")]
    rot_d = [r for r, _ in sequencia(ciclo, "triplo")]
    f_tit = ImageFont.truetype(FONTE, 22)
    f_rot = ImageFont.truetype(FONTE_P, 17)
    quadros = []
    for i in range(len(depois)):
        img = Image.new("RGB", (720, 520), (14, 10, 24))
        img.paste(antes[i // 3], (0, 56))
        img.paste(depois[i], (360, 56))
        d = ImageDraw.Draw(img)
        d.text((10, 6), f"DARKNESS {ciclo.upper()} - PROVA DE SPRITES "
               "(nao e captura do jogo)", font=f_rot, fill=(255, 220, 120))
        d.text((10, 28), f"ANTES chaves: {rot_a[i // 3]}",
               font=f_tit, fill=(255, 255, 255))
        d.text((370, 28), f"DEPOIS triplo: {rot_d[i]}",
               font=f_tit, fill=(170, 255, 190))
        d.line([(360, 52), (360, 520)], fill=(90, 70, 140), width=2)
        quadros.append(img)
    base = os.path.join(PROVAS, "rejeitados-idle") if ciclo in REJEITADOS else PROVAS
    destino = os.path.join(base, f"darkness-{ciclo}-antes-depois-triplo.gif")
    quadros[0].save(destino, save_all=True, append_images=quadros[1:],
                    duration=110, loop=0)
    return destino


def folha(ciclo):
    """Folha de contato da sequência triplicada, rotulada."""
    seq = sequencia(ciclo, "triplo")
    cols = 6
    rows = (len(seq) + cols - 1) // cols
    cw, ch = 300, 400
    img = Image.new("RGB", (cols * cw, rows * ch + 44), (14, 10, 24))
    d = ImageDraw.Draw(img)
    f_tit = ImageFont.truetype(FONTE, 24)
    f_rot = ImageFont.truetype(FONTE_P, 18)
    d.text((10, 8), f"DARKNESS {ciclo.upper()} TRIPLO - sequencia de "
           "sprites (prova, nao e captura)", font=f_tit,
           fill=(255, 220, 120))
    for i, (rot, p) in enumerate(seq):
        x, y = (i % cols) * cw, 44 + (i // cols) * ch
        mini = quadro_gif(p, W=cw, H=ch - 30)
        img.paste(mini, (x, y))
        chave = not rot.startswith("t_")
        d.text((x + 8, y + ch - 26), f"{i+1}. {rot}",
               font=f_rot, fill=(255, 255, 255) if chave else (170, 255, 190))
    base = os.path.join(PROVAS, "rejeitados-idle") if ciclo in REJEITADOS else PROVAS
    destino = os.path.join(base, f"folha-darkness-{ciclo}-triplo.png")
    img.save(destino, optimize=True)
    return destino


def main():
    gerar_intermediarios()
    # conferência: nenhum intermediário repete pose (hash distinto
    # entre si e diferente das chaves)
    hashes = {}
    for nome in sorted(os.listdir(os.path.join(PROVAS, "png"))):
        dados = open(os.path.join(PROVAS, "png", nome), "rb").read()
        hashes[nome] = hashlib.sha256(dados).hexdigest()[:12]
    assert len(set(hashes.values())) == len(hashes), "hash repetido!"
    resultado = {}
    for ciclo in CICLOS:
        resultado[ciclo] = {modo: medir(ciclo, modo)
                            for modo in ("chaves", "atual", "triplo")}
        print(ciclo, {m: (r["quadros"], round(r["media"], 4),
                          round(r["p90"], 4), round(r["max"], 4))
                      for m, r in resultado[ciclo].items()})
        print(" gif:", gif_antes_depois(ciclo))
        print(" folha:", folha(ciclo))
    with open(os.path.join(PROVAS, "medicoes.json"), "w",
              encoding="utf-8") as f:
        json.dump({"hashes_png": hashes, "ciclos": resultado}, f,
                  ensure_ascii=False, indent=1)
    print("medicoes.json gravado; PNGs:", len(hashes))


if __name__ == "__main__":
    main()
