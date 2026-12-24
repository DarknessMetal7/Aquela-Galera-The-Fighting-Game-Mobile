#!/usr/bin/env python3
"""Extrai sprites v0.11 das folhas geradas (fundo magenta) para assets.
Folhas em tools/folhas-v11/: 3 folhas 2x8 (poses de luta) + 1 folha 6x6
(bloquear/agachar/cair/levantar/taunt/vitoria). Quadros que vieram com
personagem trocado sao derivados da pose certa (rotacao/squash)."""
import colorsys, os, shutil, zipfile
import numpy as np
from PIL import Image
from scipy import ndimage

BASE = os.path.dirname(os.path.abspath(__file__))
FOLHAS = os.path.join(BASE, "folhas-v11")
ASSETS = os.path.normpath(os.path.join(BASE, "..", "app", "src", "main", "assets", "sprites"))

SHEETS_2X8 = [
    ("52d8bbf8", ["guigo", "rodolpho"]),
    ("25c7cd0c", ["nuscas", "piu"]),
    ("9744926b", ["mushi", "alex"]),
]
SHEET_6X6 = "f12f2639"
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
    rotulos, n = ndimage.label(figura)
    objetos = ndimage.find_objects(rotulos)
    H, W = figura.shape
    alfa = ndimage.binary_erosion(~fundo, iterations=1).astype(np.uint8) * 255
    rgba = np.dstack([rgb, alfa])
    por_linha = {}
    for i, sl in enumerate(objetos, start=1):
        comp = np.zeros((H, W), bool); comp[sl] = rotulos[sl] == i
        if comp.sum() < 300:
            continue
        ys, xs = np.where(comp)
        lin = min(linhas - 1, int(ys.mean() / H * linhas))
        por_linha.setdefault(lin, []).append(comp)
    resultado = {}
    for lin, comps in por_linha.items():
        comps.sort(key=lambda c: np.where(c)[1].mean())
        # efeitos soltos (orbe/raio) grudam no vizinho mais proximo
        while len(comps) > colunas:
            areas = [c.sum() for c in comps]
            k = int(np.argmin(areas))
            viz = k - 1 if k > 0 else 1
            comps[viz] = comps[viz] | comps[k]; del comps[k]
        while len(comps) < colunas:
            larguras = []
            for c in comps:
                xs = np.where(c)[1]; larguras.append(xs.max() - xs.min())
            k = int(np.argmax(larguras)); comp = comps[k]
            ys, xs = np.where(comp); x0, x1 = xs.min(), xs.max()
            faixa = range(x0 + (x1 - x0) // 3, x0 + 2 * (x1 - x0) // 3)
            corte = min(faixa, key=lambda x: comp[:, x].sum())
            esq = comp.copy(); esq[:, corte:] = False
            dir_ = comp.copy(); dir_[:, :corte] = False
            comps[k:k+1] = [esq, dir_]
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

def derivar(img, tipo):
    if tipo == "hit":  # recuo: inclina pra tras
        return img.rotate(14, expand=True, resample=Image.BICUBIC)
    if tipo == "agachar":
        return img.resize((int(img.width * 1.08), int(img.height * 0.70)), Image.LANCZOS)
    if tipo == "cair":  # deitado: gira 82 graus
        return img.rotate(82, expand=True, resample=Image.BICUBIC)
    if tipo == "levantar":
        return img.resize((int(img.width * 1.05), int(img.height * 0.66)), Image.LANCZOS).rotate(-8, expand=True, resample=Image.BICUBIC)
    return img.copy()

def variante_skin(img, skin):
    """Skins 2-5: variacao de paleta preservando pele e sombreado."""
    if skin == 1:
        return img
    arr = np.array(img).astype(np.float32)
    alfa = arr[..., 3]
    rgb = arr[..., :3] / 255.0
    mx, mn = rgb.max(2), rgb.min(2)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
    # tom de pele: R>G>B, saturacao moderada, brilho medio-alto -> preserva
    pele = (rgb[..., 0] > rgb[..., 1]) & (rgb[..., 1] > rgb[..., 2]) & (sat > 0.12) & (sat < 0.62) & (mx > 0.35)
    saida = rgb.copy()
    for y in range(rgb.shape[0]):
        for x in range(rgb.shape[1]):
            if alfa[y, x] == 0 or pele[y, x]:
                continue
            h, s, v = colorsys.rgb_to_hsv(*rgb[y, x])
            if skin == 2: h = (h + 0.11) % 1.0
            elif skin == 3: h = (h + 0.25) % 1.0; s = min(1, s * 1.15 + 0.05)
            elif skin == 4: s *= 0.35; v = min(1, v * 1.08)
            elif skin == 5: h = (h - 0.06) % 1.0; s = min(1, s * 1.55 + 0.08)
            elif skin == 6: s *= 0.6; v *= 0.82
            else: h = (h + 0.5) % 1.0
            saida[y, x] = colorsys.hsv_to_rgb(h, s, v)
    return Image.fromarray(np.dstack([saida * 255, alfa]).astype(np.uint8), "RGBA")

def main():
    # backup dos sprites antigos (local, nao sobe)
    backup = os.path.join(BASE, "sprites-antigos-v10.zip")
    if not os.path.exists(backup):
        with zipfile.ZipFile(backup, "w", zipfile.ZIP_DEFLATED) as z:
            for raiz, _, arqs in os.walk(ASSETS):
                for a in arqs:
                    p = os.path.join(raiz, a)
                    z.write(p, os.path.relpath(p, ASSETS))
        print("backup:", backup)
    poses = {c: {} for c in ORDEM_6}
    for prefixo, chars in SHEETS_2X8:
        cels = celulas(achar(prefixo), 2, 8)
        for lin, ch in enumerate(chars):
            for col, pose in enumerate(POSES_8):
                if (lin, col) in cels:
                    poses[ch][pose] = cels[(lin, col)]
    cels6 = celulas(achar(SHEET_6X6), 6, 6)
    # mapa corrigido: quadros trocados na folha 6x6
    # nuscas: cair/levantar estao na linha do piu (3); taunt/vitoria derivados
    # piu: agachar/cair/levantar derivados; mushi/alex ok (alex agachar derivado)
    for lin, ch in enumerate(ORDEM_6):
        for col, pose in enumerate(POSES_6):
            if (lin, col) in cels6:
                poses[ch][pose] = cels6[(lin, col)]
    poses["nuscas"]["cair"] = cels6[(3, 2)]
    poses["nuscas"]["levantar"] = cels6[(3, 3)]
    poses["nuscas"]["taunt"] = poses["nuscas"]["idle"].copy()
    poses["nuscas"]["vitoria"] = poses["nuscas"]["especial"].copy()
    poses["piu"]["hit"] = derivar(poses["piu"]["idle"], "hit")
    poses["piu"]["agachar"] = derivar(poses["piu"]["idle"], "agachar")
    poses["piu"]["cair"] = derivar(poses["piu"]["idle"], "cair")
    poses["piu"]["levantar"] = derivar(poses["piu"]["idle"], "levantar")
    poses["alex"]["hit"] = derivar(poses["alex"]["idle"], "hit")
    poses["alex"]["agachar"] = derivar(poses["alex"]["idle"], "agachar")
    todas = POSES_8 + POSES_6
    for ch in ORDEM_6:
        faltando = [p for p in todas if p not in poses[ch]]
        assert not faltando, (ch, faltando)
        escala = ALTURA_ALVO / poses[ch]["idle"].height
        if ch == "guigo":
            escala_x = escala * 0.90  # magrinho, nunca musculoso
        else:
            escala_x = escala
        nskins = 7 if ch == "guigo" else 5
        for pose in todas:
            img = poses[ch][pose]
            novo = img.resize((max(1, int(img.width * escala_x)),
                               max(1, int(img.height * escala))), Image.LANCZOS)
            for skin in range(1, nskins + 1):
                pasta = os.path.join(ASSETS, ch, f"skin{skin}")
                os.makedirs(pasta, exist_ok=True)
                variante_skin(novo, skin).save(os.path.join(pasta, pose + ".png"))
        print(ch, "ok", {p: poses[ch][p].size for p in ("idle", "cair")})
    # sprites.zip (estrutura sprites/<char>/skin<N>/<pose>.png)
    zip_path = os.path.join(BASE, "sprites.zip")
    total = 0
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for ch in ORDEM_6:
            for skin in range(1, 6):
                for pose in todas:
                    p = os.path.join(ASSETS, ch, f"skin{skin}", pose + ".png")
                    z.write(p, f"sprites/{ch}/skin{skin}/{pose}.png"); total += 1
    print("sprites.zip:", total, "PNGs", os.path.getsize(zip_path) // 1024, "KiB")

if __name__ == "__main__":
    main()
