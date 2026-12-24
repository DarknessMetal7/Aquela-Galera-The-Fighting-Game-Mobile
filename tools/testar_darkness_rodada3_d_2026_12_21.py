#!/usr/bin/env python3
"""Teste estatico rodada 3 Darkness D Mobile (2026-12-21).
Corpo/transicoes fora dos golpes; garra/especial/teleporte
intocados (folha A-E dos especiais aguardando o Guigo)."""
import hashlib, os, re, sys, zipfile
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aplicar_darkness_rodada3_d_2026_12_21 import NOVOS, LIGAR

MOB = os.path.expanduser('~/workspace/jogo-luta-3ds/mobile')
SPR = f'{MOB}/app/src/main/assets/sprites/guigo/skin1'
KT = f'{MOB}/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt'
BAK = f'{MOB}/tools/backup-darkness-rodada3-2026-12-21'
ok = tot = 0
def check(nome, cond):
    global ok, tot
    tot += 1; ok += bool(cond)
    print(('OK  ' if cond else 'FALHA'), nome)

hashes = {}
for f in os.listdir(SPR):
    if f.endswith('.png'):
        hashes[f[:-4]] = hashlib.sha256(
            open(f'{SPR}/{f}', 'rb').read()).hexdigest()
check('160 PNGs, todos hashes distintos',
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
norm = lambda b: re.sub(r'QuadroAnim\("[^"]+"', 'QuadroAnim("X"', b)
check('clips identicos normalizando pose (ticks/caixas/transform)',
      all(norm(ca[k]) == norm(cd[k]) for k in ca))
mudados = [k for k in ca if ca[k] != cd[k]]
check('so clips-alvo de corpo mudaram', set(mudados) == set(LIGAR))
golpes = [k for k in ca if k.startswith('CLIP_GARRA')
          or k == 'CLIP_TELEPORTE_SOMBRIO']
check('garra/teleporte intocados (folha A-E pendente)',
      len(golpes) == 14 and all(ca[k] == cd[k] for k in golpes))

def poses(b):
    return re.findall(r'QuadroAnim\("([^"]+)"', b)
def mesma(p):
    return sum(1 for x, y in zip(p, p[1:]) if x == y)
esperado = {  # clip: (distintas antes->depois, mesma-pose antes->depois)
    'CLIP_AGACHAR_DARKNESS': (5, 7, 3, 0),
    'CLIP_ANDAR_FIM_DARKNESS': (5, 7, 2, 0),
    'CLIP_APANHAR_AEREO_DARKNESS': (12, 14, 3, 0),
    'CLIP_BLOQUEAR_DARKNESS': (5, 8, 3, 0),
    'CLIP_DASH_FRENTE_DARKNESS': (7, 9, 3, 0),
    'CLIP_DASH_TRAS_DARKNESS': (7, 10, 2, 0),
    'CLIP_DESCER_DARKNESS': (6, 7, 1, 0),
    'CLIP_DESCER_DEFESA_DARKNESS': (7, 8, 1, 0),
    'CLIP_ENTRAR_GUARDA_AGACHADO_DARKNESS': (4, 6, 4, 0),
    'CLIP_ESQUIVA_DARKNESS': (13, 16, 4, 0),
    'CLIP_FREDA_DARKNESS': (7, 8, 2, 0),
    'CLIP_MAX_DARKNESS': (13, 15, 2, 0),
    'CLIP_POUSO_AGACHADO_DARKNESS': (8, 9, 1, 0),
    'CLIP_POUSO_ANDAR_DARKNESS': (7, 8, 3, 0),
    'CLIP_POUSO_CORRIDA_DARKNESS': (8, 9, 2, 0),
    'CLIP_POUSO_DARKNESS': (5, 7, 4, 0),
    'CLIP_PRE_PULO_DARKNESS': (2, 4, 3, 0),
    'CLIP_REC_AEREA_DARKNESS': (8, 13, 8, 0),
    'CLIP_SAIR_GUARDA_AGACHADO_DARKNESS': (5, 7, 2, 0),
    'CLIP_SAIR_GUARDA_DARKNESS': (5, 7, 2, 0),
    'CLIP_SUBIR_DARKNESS': (6, 7, 1, 0),
    'CLIP_SUBIR_DEFESA_DARKNESS': (7, 8, 1, 0),
    'CLIP_TONTO_DARKNESS': (6, 9, 2, 0),
    'CLIP_VIRAR_AGACHADO_DARKNESS': (4, 6, 2, 0),
    'CLIP_VIRAR_DARKNESS': (6, 7, 2, 0),
}
for nome, (da, dd, ma, md) in esperado.items():
    pa, pd = poses(ca[nome]), poses(cd[nome])
    check(f'{nome} distintas {da}->{dd} mesma-pose {ma}->{md}',
          len(set(pa)) == da and len(set(pd)) == dd
          and mesma(pa) == ma and mesma(pd) == md
          and len(pa) == len(pd))
total_relig = sum(1 for k in LIGAR
                  for x, y in zip(poses(ca[k]), poses(cd[k])) if x != y)
check('58 subquadros religados', total_relig == 58)
corpo = [k for k in cd if k.endswith('_DARKNESS')]
check('44 clips de corpo _DARKNESS: mesma-pose 63->0',
      len(corpo) == 44
      and sum(mesma(poses(ca[k])) for k in corpo) == 63
      and sum(mesma(poses(cd[k])) for k in corpo) == 0)
check('garra/teleporte seguem com 22 repeticoes (aguardam folha)',
      sum(mesma(poses(cd[k])) for k in golpes) == 22)

for novo in NOVOS:
    check(f'preload+fator {novo}', depois.count(f'"{novo}"') >= 2)
with zipfile.ZipFile(f'{MOB}/tools/sprites-guigo.zip') as z:
    nomes = sorted(z.namelist())
    check('zip 160 e igual a pasta', len(nomes) == 160 and all(
        z.read(n) == open(f'{SPR}/{os.path.basename(n)}', 'rb').read()
        for n in nomes))
wf = open(f'{MOB}/.github/workflows/build.yml', encoding='utf-8').read()
check('workflow 875/160 sem 852', '875' in wf and '160 PNGs' in wf
      and '852' not in wf)

print(f'\n{ok}/{tot}')
sys.exit(0 if ok == tot else 1)
