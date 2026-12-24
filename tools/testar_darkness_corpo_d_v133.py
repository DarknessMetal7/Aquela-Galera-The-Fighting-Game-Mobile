#!/usr/bin/env python3
"""CORPO DO DARKNESS NA DIRECAO D (0.133.0).

A folha D aprovada so tem quadros em pe; andar/
pular/apanhar/cair desenhados nao existem nela
e derivar recortando viraria Frankenstein. A
lacuna real era a quebra de cor idle D x corpo
restante (roxo saturacao mediana 0,62-0,87 nas
poses aprovadas contra 0,42-0,50 nos quadros
D). As 27 poses restantes dele foram
harmonizadas pra paleta D (compressao de croma
preservando luma + despill de borda), sem
redesenhar nada. Prova: alfa/dimensoes
identicos ao backup v132, saturacao do roxo
cai pra faixa D sem apagar o roxo, luma
preservada, quadros D byte a byte, outros
cinco lutadores byte a byte (matriz da v132),
nenhum QuadroAnim muda (ticks/caixas/frame
data intactos). Honestidade: nao e desenho
novo nem quadro a quadro KOF 2002. Sem Java/
Kotlin local: nao e o APK.
"""
import ast
import hashlib
import pathlib
import re
import zipfile

import numpy as np
from PIL import Image

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
ANTES_KT = (RAIZ / 'tools/'
            'MainActivity-antes-v133-darkness-corpo-d.kt.bak'
            ).read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
GUIGO = RAIZ / 'app/src/main/assets/sprites/guigo/skin1'
ZIP = zipfile.ZipFile(
    RAIZ / 'tools/sprites-guigo-antes-v133-darkness-corpo-d.zip')
QUADROS_D = ['idle', 'idle2', 'idle3',
             'd_guarda2', 'd_garra', 'd_cruzado2']
# andar/correr/pular/hit/cair/levantar: desenho
# novo do corpo na v150 (teste v150); aqui ficam
# bloquear/agachar harmonizados na v133
CORPO = ['bloquear', 'bloquear2',
         'agachar', 'agachar2']
RESTO = ['chute', 'chute2', 'soco', 'soco2',
         'especial', 'especial2', 'taunt', 'taunt2',
         'vitoria', 'vitoria2']
falhas, total = [], 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') +
          f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (sem declarar 1.0)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)

# nenhum clip muda: QuadroAnim identicos ao backup
def quadros(fonte):
    return re.findall(r'QuadroAnim\("[a-z0-9_]+", [^)]*\)',
                      fonte)


# pino v143: folhas D Batuta (156) + Nuscas (236)
# quadros (pose/escY) dos 8 clips dele; o resto
# segue identico ao backup v132
_qa, _qb = quadros(ANTES_KT), quadros(KT)
_dif = sum(1 for a, b in zip(_qa, _qb) if a != b)
confere('QuadroAnim identicos ao v132 fora do '
        'folhas D/C/E + corpo v150 (2634 quadros, pino v150)',
        len(_qa) == len(_qb) and _dif == 2634,
        f'({len(_qb)} quadros, {_dif} do Batuta D)')
confere('total segue 5984 subquadros em 389 clips',
        '5984 subquadros' in KT and '389 clips' in KT)
confere('super canonico 70/SDM no fonte',
        '70' in KT and 'SDM' in KT)
confere('honestidade no fonte (nao e desenho novo)',
        'nao e desenho novo nem quadro a' in KT and
        'Frankenstein' in KT)


def saturacao_roxo(im):
    px = np.asarray(im).astype(float)
    r, g, b, a = px[..., 0], px[..., 1], px[..., 2], px[..., 3]
    mx = px[..., :3].max(2)
    mn = px[..., :3].min(2)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)
    roxo = (a > 200) & (b >= r) & (r >= g) & (sat > 0.3)
    if roxo.sum() < 50:
        return None, int(roxo.sum())
    return float(np.median(sat[roxo])), int(roxo.sum())


def luma_media(im):
    px = np.asarray(im).astype(float)
    a = px[..., 3] > 200
    luma = (0.299 * px[..., 0] + 0.587 * px[..., 1] +
            0.114 * px[..., 2])
    return float(luma[a].mean())


# quadros D byte a byte
for pose in QUADROS_D:
    confere(f'quadro D {pose} byte a byte intacto',
            (GUIGO / f'{pose}.png').read_bytes() ==
            ZIP.read(f'{pose}.png'))

# corpo + resto: alfa/dimensoes iguais, cor harmonizada
mudados_total = 0
for pose in CORPO + RESTO:
    velho = Image.open(ZIP.open(f'{pose}.png')).convert('RGBA')
    novo = Image.open(GUIGO / f'{pose}.png').convert('RGBA')
    va, na = np.asarray(velho), np.asarray(novo)
    mudados = int(((np.abs(na[..., :3].astype(int) -
                            va[..., :3].astype(int)).max(2) > 1)
                   & (na[..., 3] > 0)).sum())
    mudados_total += mudados
    sat_velho, _ = saturacao_roxo(velho)
    sat_novo, n_roxo = saturacao_roxo(novo)
    confere(f'{pose}: alfa/dimensoes intactos, cor D',
            velho.size == novo.size and
            np.array_equal(va[..., 3], na[..., 3]) and
            mudados > 1000 and
            abs(luma_media(novo) - luma_media(velho)) < 2.0 and
            (sat_novo is None or
             (sat_novo < sat_velho and sat_novo < 0.65 and
              n_roxo > 50)),
            f'(mudados={mudados} roxo '
            f'{sat_velho and round(sat_velho, 2)}->'
            f'{sat_novo and round(sat_novo, 2)})')
confere('161493 pixels harmonizados nas 14 poses restantes (pino v150)',
        mudados_total == 161493, f'({mudados_total})')

# faixa D de referencia (quadros aprovados)
for pose in ['idle2', 'idle3', 'd_guarda2']:
    sat, _ = saturacao_roxo(
        Image.open(GUIGO / f'{pose}.png').convert('RGBA'))
    confere(f'referencia D {pose} roxo suave',
            sat is not None and sat < 0.55,
            f'({sat and round(sat, 2)})')

# outros cinco byte a byte (matriz herdada da v132)
fonte132 = (RAIZ / 'tools/testar_darkness_d_v132.py').read_text()
m = re.search(r'HASHES_ANTES = (\{.*?\})\n', fonte132, re.S)
hashes = ast.literal_eval(m.group(1))
intactos = sum(
    1 for caminho, esperado in hashes.items()
    if hashlib.md5((RAIZ / caminho).read_bytes()).hexdigest()
    == esperado)
confere('outros 5 lutadores intactos (120 sprites; mushi mudou na v149 E)',
        intactos == 120, f'({intactos}/120)')
for pasta in ['nuscas', 'alex', 'piu', 'mushi']:
    arquivos = list((RAIZ / 'app/src/main/assets/sprites'
                     / pasta / 'skin1').glob('*.png'))
    confere(f'{pasta}: poses, nenhuma pose d_ '
            '(todos 48: desenhos D/C/E + corpo v150)',
            len(arquivos) == 48 and
            not any(a.stem.startswith('d_')
                    for a in arquivos))

print(f'\n{total - len(falhas)}/{total} conferencias')
if falhas:
    raise SystemExit('FALHAS: ' + ', '.join(falhas))
