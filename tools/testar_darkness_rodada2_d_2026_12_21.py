#!/usr/bin/env python3
"""Teste estatico rodada 2 Darkness D Mobile (2026-12-21)."""
import hashlib, os, re, sys, zipfile
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aplicar_darkness_rodada2_d_2026_12_21 import NOVOS, LIGAR

MOB = os.path.expanduser('~/workspace/jogo-luta-3ds/mobile')
SPR = f'{MOB}/app/src/main/assets/sprites/guigo/skin1'
KT = f'{MOB}/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt'
BAK = f'{MOB}/tools/backup-darkness-rodada2-2026-12-21'
ok = tot = 0
def check(nome, cond):
    global ok, tot
    tot += 1; ok += bool(cond)
    print(('OK  ' if cond else 'FALHA'), nome)

# PNGs: existem, canvas da base, hash distinto de tudo, pele identica
hashes = {}
for f in os.listdir(SPR):
    if f.endswith('.png'):
        hashes[f[:-4]] = hashlib.sha256(
            open(f'{SPR}/{f}', 'rb').read()).hexdigest()
check('160 PNGs, todos hashes distintos (rodada 3)',
      len(hashes) == 160 and len(set(hashes.values())) == 160)
for novo, (base, _d, _f) in sorted(NOVOS.items()):
    a = np.asarray(Image.open(f'{SPR}/{base}.png').convert('RGBA'))
    b = np.asarray(Image.open(f'{SPR}/{novo}.png').convert('RGBA'))
    r, g, bl, al = [a[..., i].astype(int) for i in range(4)]
    pele = (al > 180) & (r > 110) & (r > g + 18) & (g > bl + 8)
    check(f'{novo}: canvas+pele identicos a {base}, desenho mudou',
          a.shape == b.shape
          and (a[pele] == b[pele]).all()
          and (a != b).any())

def clips(t):
    ini = [m.start() for m in re.finditer(r'val CLIP_[A-Z0-9_]+ by lazy', t)]
    out = {}
    for j, s in enumerate(ini):
        e = ini[j + 1] if j + 1 < len(ini) else s + 20000
        b = t[s:e]
        nome = re.search(r'val (CLIP_[A-Z0-9_]+)', b).group(1)
        out[nome] = b
    return out

antes = open(f'{BAK}/MainActivity.kt.antes', encoding='utf-8').read()
depois = open(KT, encoding='utf-8').read()
ca, cd = clips(antes), clips(depois)
check('mesmos clips', set(ca) == set(cd))
# so nome de pose muda dentro dos clips (ticks/caixas/transform iguais)
norm = lambda b: re.sub(r'QuadroAnim\("[^"]+"', 'QuadroAnim("X"', b)
check('clips identicos normalizando pose',
      all(norm(ca[k]) == norm(cd[k]) for k in ca))
mudados = [k for k in ca if ca[k] != cd[k]]
check('clips-alvo mudaram (rodada 3 somou os dela)', set(LIGAR) <= set(mudados))

def poses(b):
    return re.findall(r'QuadroAnim\("([^"]+)"', b)
def mesma(p):
    return sum(1 for x, y in zip(p, p[1:]) if x == y)
esperado = {  # clip: (distintas antes->depois, mesma-pose antes->depois)
    'CLIP_MAX_DARKNESS': (10, 15, 7, 0),  # rodada 3 zerou
    'CLIP_ENTRADA_DARKNESS': (12, 15, 5, 0),
    'CLIP_IDLE_DARKNESS': (8, 9, 11, 0),
    'CLIP_CAIR_DARKNESS': (10, 13, 9, 0),
    'CLIP_LEVANTAR_DARKNESS': (7, 11, 11, 0),
    'CLIP_PULAR_DARKNESS': (7, 9, 6, 0),
    'CLIP_GARRA_RASTEIRA': (7, 8, 2, 0),
    'CLIP_VITORIA_DARKNESS': (10, 13, 7, 0),
    'CLIP_TAUNT_DARKNESS': (12, 14, 3, 0),
    'CLIP_BLOQUEAR_AGACHADO_DARKNESS': (5, 7, 7, 0),
    'CLIP_APANHAR_DARKNESS': (7, 11, 9, 0),
    'CLIP_ROLAMENTO_DARKNESS': (9, 11, 5, 0),
}
for nome, (da, dd, ma, md) in esperado.items():
    pa, pd = poses(ca[nome]), poses(cd[nome])
    check(f'{nome} distintas {da}->{dd} mesma-pose {ma}->{md}',
          len(set(pa)) == da and len(set(pd)) == dd
          and mesma(pa) == ma and mesma(pd) == md
          and len(pa) == len(pd))
total_relig = sum(1 for k in LIGAR
                  for x, y in zip(poses(ca[k]), poses(cd[k])) if x != y)
check('65 subquadros religados (63 + 2 da rodada 3 no MAX)', total_relig == 65)

for novo in NOVOS:
    check(f'preload+fator {novo}',
          depois.count(f'"{novo}"') >= 2)
# zip = pasta, byte a byte
with zipfile.ZipFile(f'{MOB}/tools/sprites-guigo.zip') as z:
    nomes = sorted(z.namelist())
    check('zip 160 e igual a pasta (rodada 3)', len(nomes) == 160 and all(
        z.read(n) == open(f'{SPR}/{os.path.basename(n)}', 'rb').read()
        for n in nomes))
wf = open(f'{MOB}/.github/workflows/build.yml', encoding='utf-8').read()
check('workflow 875/160 sem 852 (rodada 3)', '875' in wf and '160 PNGs' in wf
      and '852' not in wf)
# metas da auditoria nos clips principais do Darkness
metas = {'CLIP_IDLE_DARKNESS': 8, 'CLIP_ANDAR_DARKNESS': 8,
         'CLIP_CORRER_DARKNESS': 8, 'CLIP_PULAR_DARKNESS': 8,
         'CLIP_AGACHAR_DARKNESS': 5, 'CLIP_BLOQUEAR_DARKNESS': 5,
         'CLIP_BLOQUEAR_AGACHADO_DARKNESS': 5,
         'CLIP_VIRAR_DARKNESS': 5, 'CLIP_DASH_FRENTE_DARKNESS': 7,
         'CLIP_DASH_TRAS_DARKNESS': 7, 'CLIP_ESQUIVA_DARKNESS': 10,
         'CLIP_TONTO_DARKNESS': 6, 'CLIP_APANHAR_DARKNESS': 6,
         'CLIP_APANHAR_AEREO_DARKNESS': 6, 'CLIP_CAIR_DARKNESS': 10,
         'CLIP_LEVANTAR_DARKNESS': 8, 'CLIP_ROLAMENTO_DARKNESS': 8,
         'CLIP_TAUNT_DARKNESS': 10, 'CLIP_VITORIA_DARKNESS': 10,
         'CLIP_ENTRADA_DARKNESS': 12, 'CLIP_MAX_DARKNESS': 8}
for nome, meta in metas.items():
    d = len(set(poses(cd[nome])))
    check(f'meta {nome} {d}>={meta}', d >= meta)

print(f'\n{ok}/{tot}')
sys.exit(0 if ok == tot else 1)
