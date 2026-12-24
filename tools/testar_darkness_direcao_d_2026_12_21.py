#!/usr/bin/env python3
"""Regressao da direcao D do Darkness Mobile (2026-12-21).

Escolha do Guigo: letra D (sombreado aprovado, mais contraste
de movimento). Checagens estaticas honestas (sem Java/Kotlin
local, sem aparelho): 15 PNGs novos distintos das bases com
canvas igual e pele (rosto/maos) pixel-identica, metas de
poses distintas por clip, ticks/caixas/transformacoes de
TODOS os clips identicos ao backup (so nome de pose muda),
preload/fatorPose registrados e zip = assets locais.
"""
import hashlib, pathlib, re, zipfile
import numpy as np
from PIL import Image

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SPR = RAIZ / 'app/src/main/assets/sprites/guigo/skin1'
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text(encoding='utf-8')
ANTES = (RAIZ / 'tools/backup-darkness-direcao-d-2026-12-21/'
         'MainActivity.kt.antes').read_text(encoding='utf-8')
falhas = []
total = 0


def checa(cond, rotulo):
    global total
    total += 1
    print(('OK   ' if cond else 'FALHA ') + rotulo)
    if not cond:
        falhas.append(rotulo)


NOVOS = {
    'd_garra25': 'd_garra', 'd_garra35': 'd_garra',
    'd_guarda15': 'd_guarda2', 'd_guarda35': 'd_guarda2',
    'd_baixa15': 'agachar3', 'd_baixa25': 'agachar2',
    'd_baixa35': 'agachar2', 'd_rasteira15': 'agachar3',
    'd_rasteira25': 'agachar2', 'd_rasteira35': 'agachar3',
    'd_idle45': 'idle2', 'd_idle55': 'idle',
    'd_cruzado35': 'd_cruzado2', 'd_vitoria35': 'vitoria2',
    'd_cair55': 'cair',
}


def pele(a):
    r, g, b, al = [a[..., i].astype(int) for i in range(4)]
    return (al > 180) & (r > 110) & (r > g + 18) & (g > b + 8)


for novo, base in sorted(NOVOS.items()):
    im_n = Image.open(SPR / f'{novo}.png').convert('RGBA')
    im_b = Image.open(SPR / f'{base}.png').convert('RGBA')
    a_n, a_b = np.asarray(im_n), np.asarray(im_b)
    m = pele(a_b)
    checa(im_n.size == im_b.size
          and hashlib.md5((SPR / f'{novo}.png').read_bytes()).hexdigest()
          != hashlib.md5((SPR / f'{base}.png').read_bytes()).hexdigest()
          and (a_n[m] == a_b[m]).all(),
          f'{novo}: canvas igual, distinto, pele/rosto/maos intactos')


def clips(t):
    out = {}
    for m in re.finditer(
            r'val (CLIP_[A-Z0-9_]+) by lazy \{ ClipAnim\((.*?)\)\s*\}',
            t, re.S):
        out[m.group(1)] = re.findall(
            r'QuadroAnim\("([a-z0-9_]+)"([^)]*)\)', m.group(2))
    return out


ca, cb = clips(ANTES), clips(KT)
checa(set(ca) == set(cb) and len(cb) >= 433,
      f'mesmos clips ({len(cb)})')
checa(all([r for _, r in ca[n]] == [r for _, r in cb[n]] for n in ca),
      'ticks/dx/dy/escala/rot/ghost/smear/hurt/hit identicos em todos')
trocas = sum(1 for n in ca for (pa, _), (pb, _)
             in zip(ca[n], cb[n]) if pa != pb)
checa(trocas == 164, f'164 subquadros religados rodada1+2+3 ({trocas})')

METAS = {  # clip: (distintas antes, distintas depois)
    'CLIP_GARRA_REKKA1': (10, 13), 'CLIP_GARRAS_REKKA2': (8, 12),
    'CLIP_GARRAS_REKKA3': (10, 13), 'CLIP_GARRA_RECUO': (10, 13),
    'CLIP_TELEPORTE_SOMBRIO': (9, 13), 'CLIP_GARRA_EMPURRAO_CD': (11, 12),
    'CLIP_GARRA_BAIXA': (4, 7), 'CLIP_GARRA_RASTEIRA': (4, 8),
    'CLIP_ENTRADA_DARKNESS': (9, 15), 'CLIP_TAUNT_DARKNESS': (11, 14),
    'CLIP_VITORIA_DARKNESS': (9, 13), 'CLIP_IDLE_DARKNESS': (6, 9),
    'CLIP_CAIR_DARKNESS': (9, 13),
}
for nome, (antes, depois) in sorted(METAS.items()):
    da = len({p for p, _ in ca[nome]})
    db = len({p for p, _ in cb[nome]})
    checa((da, db) == (antes, depois),
          f'{nome}: poses distintas {da} -> {db}')

checa(all(f'"{n}"' in KT for n in NOVOS)
      and all(f'"{n}" ->' in KT for n in NOVOS),
      'preload + fatorPose dos 15 registrados')

locais = sorted(SPR.glob('*.png'))
with zipfile.ZipFile(RAIZ / 'tools/sprites-guigo.zip') as z:
    nomes = [n for n in z.namelist() if n.endswith('.png')]
    ok = len(nomes) == len(locais) == 160 and all(
        z.read(n) == (SPR / pathlib.Path(n).name).read_bytes()
        for n in nomes)
checa(ok, f'zip = assets locais ({len(locais)} PNGs)')

print(f'\n{total - len(falhas)}/{total} OK',
      ('FALHAS: ' + ', '.join(falhas)) if falhas else '')
raise SystemExit(1 if falhas else 0)
