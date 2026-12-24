#!/usr/bin/env python3
"""Extrai sprites v0.13 das folhas fieis aos amigos (fundo magenta).

Folhas em tools/folhas-v13/ (geradas das fotos reais + imagem de
direcao Mushi x Alex aprovada): 3 folhas 2x8 (idle..hit) + 1 folha
6x6 (bloquear..vitoria). Quadros que vieram com personagem trocado
sao derivados da pose certa do proprio personagem (nunca de outro):
- hit do Darkness e do Piu (vieram Batuta/Nuscas): idle inclinado;
- vitoria de Nuscas/Mushi (vieram Darkness): especial;
- vitoria do Piu (veio Darkness): pular (maos livres, sem instrumento);
- vitoria do Alex: pose desenhada, removendo o rabo de casaco que
  vazou da folha.
Skins 2-5 (+6/7 do Darkness) sao variacoes de paleta da arte nova,
preservando pele. Skin 1 e a fiel: Mushi camisa vermelha sem braco
cibernetico, Alex bandana azul, Darkness magrinho cabelao roxo,
Batuta grandao barbudo death metal, Nuscas serio de verde, Piu rap
de bone (instrumento so no especial).
"""
import os, zipfile
import numpy as np
from PIL import Image
from scipy import ndimage

BASE = os.path.dirname(os.path.abspath(__file__))
FOLHAS = os.path.join(BASE, "folhas-v13")
ASSETS = os.path.normpath(os.path.join(BASE, "..", "app", "src", "main", "assets", "sprites"))

SHEETS_2X8 = [
    ("69eaed38", ["guigo", "rodolpho"]),   # Darkness magrinho / Batuta
    ("efb5085b", ["nuscas", "piu"]),       # Nuscas serio / Piu rap
    ("9d824ea5", ["mushi", "alex"]),       # Mushi vermelho / Alex bandana
]
SHEET_6X6 = "91f69811"
ORDEM_6 = ["guigo", "rodolpho", "nuscas", "piu", "mushi", "alex"]
POSES_8 = ["idle", "andar", "correr", "pular", "soco", "chute", "especial", "hit"]
POSES_6 = ["bloquear", "agachar", "cair", "levantar", "taunt", "vitoria"]
ALTURA_ALVO = 440


def achar(prefixo):
    for f in os.listdir(FOLHAS):
        if prefixo in f and f.endswith(".webp"):
            return os.path.join(FOLHAS, f)
    raise FileNotFoundError(prefixo)


def mascara_magenta(rgb):
    r, g, b = rgb[..., 0].astype(int), rgb[..., 1].astype(int), rgb[..., 2].astype(int)
    return (r > 140) & (b > 140) & (g < 150) & (r - g > 70) & (b - g > 70)


def celulas(caminho, linhas, colunas):
    """Componentes conectados por linha, ordenados por x; componente
    fundido (figuras encostadas) e dividido na coluna mais estreita."""
    im = Image.open(caminho).convert("RGB")
    rgb = np.array(im)
    fundo = mascara_magenta(rgb)
    figura = ~fundo
    rotulos, _ = ndimage.label(figura)
    objetos = ndimage.find_objects(rotulos)
    H, W = figura.shape
    alfa = ndimage.binary_erosion(~fundo, iterations=1).astype(np.uint8) * 255
    rgba = np.dstack([rgb, alfa])
    por_linha = {}
    for i, sl in enumerate(objetos, start=1):
        comp = np.zeros((H, W), bool)
        comp[sl] = rotulos[sl] == i
        if comp.sum() < 300:
            continue
        ys, _xs = np.where(comp)
        lin = min(linhas - 1, int(ys.mean() / H * linhas))
        por_linha.setdefault(lin, []).append(comp)
    resultado = {}
    for lin, comps in por_linha.items():
        comps.sort(key=lambda c: np.where(c)[1].mean())
        while len(comps) > colunas:  # efeitos soltos grudam no vizinho
            areas = [c.sum() for c in comps]
            k = int(np.argmin(areas))
            viz = k - 1 if k > 0 else 1
            comps[viz] = comps[viz] | comps[k]
            del comps[k]
        while len(comps) < colunas:
            larguras = []
            for c in comps:
                xs = np.where(c)[1]
                larguras.append(xs.max() - xs.min())
            k = int(np.argmax(larguras))
            comp = comps[k]
            _ys, xs = np.where(comp)
            x0, x1 = xs.min(), xs.max()
            faixa = range(x0 + (x1 - x0) // 3, x0 + 2 * (x1 - x0) // 3)
            corte = min(faixa, key=lambda x: comp[:, x].sum())
            esq = comp.copy(); esq[:, corte:] = False
            dir_ = comp.copy(); dir_[:, :corte] = False
            comps[k:k + 1] = [esq, dir_]
        for col, comp in enumerate(comps):
            ys, xs = np.where(comp)
            y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
            recorte = rgba[y0:y1, x0:x1].copy()
            m = comp[y0:y1, x0:x1]
            recorte[..., 3] = np.where(m & (recorte[..., 3] > 0), 255, 0)
            r, g, b = (recorte[..., k].astype(int) for k in range(3))
            franja = (r - g > 60) & (b - g > 60) & (g < 170)
            recorte[..., 3] = np.where(franja, 0, recorte[..., 3])
            img = Image.fromarray(recorte, "RGBA")
            resultado[(lin, col)] = img.crop(img.getbbox())
    return resultado


def derivar_hit(img):
    """Recuo de apanhar: inclina o idle pra tras."""
    return img.rotate(14, expand=True, resample=Image.BICUBIC)


def remover_casaco_alex(img):
    """Vitoria do Alex veio com rabo de casaco preto atras das pernas
    (vazamento do Darkness). Apaga pixels quase pretos e dessaturados
    na metade esquerda abaixo da cintura e fica com o maior componente."""
    arr = np.array(img).copy()
    h, w = arr.shape[:2]
    rgb = arr[..., :3].astype(int)
    mx, mn = rgb.max(2), rgb.min(2)
    escuro = (mx < 55) & ((mx - mn) < 28)
    regiao = np.zeros((h, w), bool)
    regiao[int(h * 0.42):, :int(w * 0.45)] = True
    arr[..., 3] = np.where(escuro & regiao, 0, arr[..., 3])
    rotulos, n = ndimage.label(arr[..., 3] > 0)
    if n > 1:
        tamanhos = ndimage.sum(np.ones_like(rotulos), rotulos, range(1, n + 1))
        maior = 1 + int(np.argmax(tamanhos))
        arr[..., 3] = np.where(rotulos == maior, arr[..., 3], 0)
    saida = Image.fromarray(arr, "RGBA")
    return saida.crop(saida.getbbox())


def corrigir_especial_batuta(img):
    """Especial do Batuta fundiu com a figura do hit na folha: corta na
    coluna mais vazia do terco central e fica com o personagem+anel."""
    arr = np.array(img)
    h, w = arr.shape[:2]
    corte = int(w * 0.67)  # punho+anel terminam ~0.61; hit comeca ~0.73
    recorte = arr[:, :corte].copy()
    recorte[int(h * 0.45):, int(w * 0.60):, 3] = 0  # perna do hit
    rotulos, n = ndimage.label(recorte[..., 3] > 0)
    for i in range(1, n + 1):  # fora pedacos da figura do hit
        comp = rotulos == i
        if comp.sum() and np.where(comp)[1].mean() > w * 0.60:
            recorte[..., 3] = np.where(comp, 0, recorte[..., 3])
    saida = Image.fromarray(recorte, "RGBA")
    return saida.crop(saida.getbbox())


def remover_chifres_batuta(img):
    """Taunt do Batuta veio com chifres literais na cabeca (era pra ser
    so o sinal com a mao): apaga a faixa acima do cabelo."""
    arr = np.array(img).copy()
    h, w = arr.shape[:2]
    arr[:int(h * 0.14), int(w * 0.15):int(w * 0.62), 3] = 0
    saida = Image.fromarray(arr, "RGBA")
    return saida.crop(saida.getbbox())


def variante_skin(img, skin):
    """Skins 2-7: variacao de paleta (HSV) preservando pele."""
    if skin == 1:
        return img
    arr = np.array(img)
    alfa = arr[..., 3]
    rgb = arr[..., :3].astype(np.float32) / 255.0
    mx, mn = rgb.max(2), rgb.min(2)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
    pele = ((rgb[..., 0] > rgb[..., 1]) & (rgb[..., 1] > rgb[..., 2])
            & (sat > 0.12) & (sat < 0.62) & (mx > 0.35))
    hsv = np.array(Image.fromarray(arr[..., :3]).convert("HSV")).astype(np.float32)
    h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    if skin == 2:
        h = (h + 28) % 256
    elif skin == 3:
        h = (h + 64) % 256; s = np.minimum(255, s * 1.15 + 12)
    elif skin == 4:
        s = s * 0.35; v = np.minimum(255, v * 1.08)
    elif skin == 5:
        h = (h - 15) % 256; s = np.minimum(255, s * 1.55 + 20)
    elif skin == 6:
        s = s * 0.6; v = v * 0.82
    else:
        h = (h + 128) % 256
    novo = np.array(Image.fromarray(
        np.dstack([h, s, v]).astype(np.uint8), "HSV").convert("RGB"))
    saida = np.where(pele[..., None], arr[..., :3], novo)
    return Image.fromarray(np.dstack([saida, alfa]).astype(np.uint8), "RGBA")


def main():
    poses = {c: {} for c in ORDEM_6}
    for prefixo, chars in SHEETS_2X8:
        cels = celulas(achar(prefixo), 2, 8)
        for lin, ch in enumerate(chars):
            for col, pose in enumerate(POSES_8):
                if (lin, col) in cels:
                    poses[ch][pose] = cels[(lin, col)]
    cels6 = celulas(achar(SHEET_6X6), 6, 6)
    for lin, ch in enumerate(ORDEM_6):
        for col, pose in enumerate(POSES_6):
            if (lin, col) in cels6:
                poses[ch][pose] = cels6[(lin, col)]
    # Correcoes de quadros trocados nas folhas (ver docstring)
    poses["guigo"]["hit"] = derivar_hit(poses["guigo"]["idle"])
    poses["piu"]["hit"] = derivar_hit(poses["piu"]["idle"])
    poses["nuscas"]["vitoria"] = poses["nuscas"]["especial"].copy()
    poses["mushi"]["vitoria"] = poses["mushi"]["especial"].copy()
    poses["piu"]["vitoria"] = poses["piu"]["pular"].copy()
    poses["alex"]["vitoria"] = remover_casaco_alex(poses["alex"]["vitoria"])
    poses["rodolpho"]["especial"] = corrigir_especial_batuta(poses["rodolpho"]["especial"])
    poses["rodolpho"]["hit"] = derivar_hit(poses["rodolpho"]["idle"])
    poses["rodolpho"]["taunt"] = remover_chifres_batuta(poses["rodolpho"]["taunt"])
    todas = POSES_8 + POSES_6
    for ch in ORDEM_6:
        faltando = [p for p in todas if p not in poses[ch]]
        assert not faltando, (ch, faltando)
        escala = ALTURA_ALVO / poses[ch]["idle"].height
        escala_x = escala * 0.94 if ch == "guigo" else escala  # magrinho
        nskins = 7 if ch == "guigo" else 5
        for pose in todas:
            img = poses[ch][pose]
            novo = img.resize((max(1, int(img.width * escala_x)),
                               max(1, int(img.height * escala))), Image.LANCZOS)
            for skin in range(1, nskins + 1):
                pasta = os.path.join(ASSETS, ch, f"skin{skin}")
                os.makedirs(pasta, exist_ok=True)
                variante_skin(novo, skin).quantize(
                    colors=256, method=Image.FASTOCTREE).save(
                    os.path.join(pasta, pose + ".png"), optimize=True)
        print(ch, "ok", {p: poses[ch][p].size for p in ("idle", "cair", "vitoria")})
    zip_path = os.path.join(BASE, "sprites.zip")
    total = 0
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for ch in ORDEM_6:
            for skin in range(1, 6):
                for pose in todas:
                    p = os.path.join(ASSETS, ch, f"skin{skin}", pose + ".png")
                    z.write(p, f"sprites/{ch}/skin{skin}/{pose}.png")
                    total += 1
    print("sprites.zip:", total, "PNGs", os.path.getsize(zip_path) // 1024, "KiB")


if __name__ == "__main__":
    main()
