#!/usr/bin/env python3
"""Extrai os 16 quadros DESENHADOS novos (0.20.0) das folhas
tools/folhas-v20/ (4x4 por lutador, geradas das poses fieis
aprovadas dos amigos reais, fundo magenta) e gera:
- Mobile: sprites/<lutador>/skin<1-5>/<quadro>.png (paleta
  quantizada 160 cores, skins 2-5 variacao de paleta pele intacta)
- 3DS: gfx/<quem>_f30..f45.png + <quem>2.t3s (2o atlas, o 1o
  ja ocupa ~70% de 1024x1024)
Quadros: idle2 idle3 andar2 andar3 correr2 correr3 pular2
soco2(antecipacao) chute2(antecipacao) especial2(carregando)
hit2 bloquear2 agachar2 cair2 taunt2 vitoria2.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extrair_folhas_v13 import celulas, variante_skin, ASSETS
from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))
FOLHAS = os.path.join(BASE, "folhas-v20")
GFX3DS = os.path.normpath(os.path.join(BASE, "..", "..", "3ds", "gfx"))
# folha por lutador (prefixo do arquivo) - preencher conforme geradas
FOLHA_DE = {
    "alex": "59bb663b",     # Alex bandana azul
    "mushi": "77c0828a",    # Mushi camisa vermelha
    "guigo": "11d6306e",    # Darkness magrinho cabelao roxo
    "rodolpho": "77ab20f8", # Batuta barbudo tatuado
    "nuscas": "folha-nuscas",  # Lucas cacheado barba verde
    "piu": "folha-piu",        # Piu bone virado azul rap
}
QUEM3DS = {"guigo": "darkness", "rodolpho": "batuta",
           "nuscas": "nuscas", "piu": "piu",
           "mushi": "mushi", "alex": "alex"}
QUADROS = ["idle2", "idle3", "andar2", "andar3",
           "correr2", "correr3", "pular2", "soco2",
           "chute2", "especial2", "hit2", "bloquear2",
           "agachar2", "cair2", "taunt2", "vitoria2"]
ALTURA = {"agachar2": 360, "cair2": 300, "pular2": 380}


def achar(prefixo):
    for f in sorted(os.listdir(FOLHAS)):
        if prefixo in f and f.endswith(".webp"):
            return os.path.join(FOLHAS, f)
    raise FileNotFoundError(prefixo)


def quantizar(img, cores=255):
    """Paleta indexada estilo sprite MUGEN (mode P, igual aos
    sprites existentes ~25 KiB): RGBA quantizado octree com
    alfa preservado - arquivo leve, cor de sprite."""
    return img.quantize(colors=cores, method=Image.FASTOCTREE)


def extrair(lutador, prefixo):
    cels = celulas(achar(prefixo), 4, 4)
    assert len(cels) == 16, (lutador, len(cels))
    total_bytes = 0
    for i, nome in enumerate(QUADROS):
        img = cels[(i // 4, i % 4)]
        alvo_h = ALTURA.get(nome, 440)
        alvo_w = max(8, round(img.width * alvo_h / img.height))
        img = img.resize((alvo_w, alvo_h), Image.LANCZOS)
        for skin in range(1, 6):
            pasta = os.path.join(ASSETS, lutador, f"skin{skin}")
            os.makedirs(pasta, exist_ok=True)
            destino = os.path.join(pasta, nome + ".png")
            quantizar(variante_skin(img, skin)).save(
                destino, optimize=True)
            total_bytes += os.path.getsize(destino)
        # 3DS: frame f30+i no 2o atlas, altura 208 proporcional
        quem = QUEM3DS[lutador]
        h3 = round(208 * alvo_h / 440)
        w3 = max(8, round(img.width * h3 / img.height))
        img3 = img.resize((w3, h3), Image.LANCZOS)
        canvas = Image.new("RGBA", (w3, 208), (0, 0, 0, 0))
        canvas.alpha_composite(img3, (0, 208 - h3))
        canvas.save(os.path.join(GFX3DS, f"{quem}_f{30 + i}.png"),
                    optimize=True)
    quem = QUEM3DS[lutador]
    linhas = ["--atlas -f rgba8888 -z auto"] + \
        [f"{quem}_f{k}.png" for k in range(30, 46)]
    with open(os.path.join(GFX3DS, f"{quem}2.t3s"), "w") as f:
        f.write("\n".join(linhas) + "\n")
    print(lutador, "16 quadros x5 skins,",
          round(total_bytes / 1024), "KiB mobile + atlas2 3DS")


if __name__ == "__main__":
    # argv opcional: lutador=prefixo (folhas novas nuscas/piu)
    for arg in sys.argv[1:]:
        lut, pref = arg.split("=")
        FOLHA_DE[lut] = pref
    for lutador, prefixo in FOLHA_DE.items():
        extrair(lutador, prefixo)
