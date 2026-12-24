#!/usr/bin/env python3
"""DESENHO NOVO DE ANDAR/PULAR/APANHAR/CAIR (0.150.0).

Andar/pular/apanhar/cair dos seis eram recombinacao
fina; agora sao os quadros desenhados das folhas
compartilhadas (Darkness D, Batuta D, Nuscas D,
Alex D, Piu C, Mushi E), altura em pe normalizada
igual pros seis, quadros invertidos do cair
espelhados (Batuta q3-q5, Nuscas q3-q4, Alex
q1-q4; Alex q5/q6 ja nascem virados pra frente).
Prova: os seis com quadros novos nessas acoes
(154 clips remapeados, 2282 quadros, 1625 com pose
nova), todos os outros clips intactos quadro a
quadro, e ticks/dx/dy/escX/escY/rot/ghost/smear/
hurt/hit identicos ao backup v149 em TODOS os
389 clips (so o nome da pose muda nos clips-alvo;
frame data/dano/caixas nao mudam). Sprites novos
com pes/base na base, altura normalizada e alfa
limpo; poses fora do corpo byte a byte iguais ao
backup. Honestidade: desenho novo sao os quadros
das folhas + intermediarios derivados por codigo;
nao e desenho a mao padrao KOF 2002 nem 100%.
Sem Java/Kotlin local: nao e o APK."""
import hashlib
import pathlib
import re
import zipfile

import numpy as np
from PIL import Image

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
ANTES = (RAIZ / 'tools/'
         'MainActivity-antes-v150-corpo.kt.bak'
         ).read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
README = (RAIZ / 'README.md').read_text()
SPRITES = RAIZ / 'app/src/main/assets/sprites'
falhas, total = [], 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') +
          f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


def bloco_clip(fonte, nome):
    ini = fonte.index(f'\nval {nome} =')
    resto = fonte[ini:]
    fim = resto.find('\nval CLIP', 1)
    return resto[:fim if fim >= 0 else len(resto)]


def quadros(fonte, nome):
    return [(pose, '') for pose in re.findall(
        r'QuadroAnim\("([a-z0-9_]+)",',
        bloco_clip(fonte, nome))]


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (sem declarar 1.0)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)
confere('README 0.154.0 no topo (pino v154) (pino v153) (pino v152) (pino v151)',
        README.startswith('# Aquela Galera') and
        '> **0.154.0 (3 SLOTS DE SAVE'
        in README[:400])
confere('nome do jogo oficial, sem nome antigo',
        'Real Fighters' not in KT and
        'Real Fighters' not in README and
        'Aquela Galera - The Fighting Game' in README)
confere('honestidade no README e no fonte',
        'não é desenho à mão' in README and
        'padrão KOF 2002' in README and
        'nao e desenho a mao' in KT and
        'padrao KOF 2002' in KT and
        'nem 100%' in README)

# ---- clips: ticks/caixas identicos, so pose muda ----
TIPOS = ['ANDAR', 'CORRER', 'ANDAR_INICIO',
         'ANDAR_FIM', 'CORRIDA_INICIO',
         'CORRIDA_INICIO_PARADO', 'DASH_FRENTE',
         'FREDA', 'VIRAR_CORRIDA', 'PULAR',
         'PRE_PULO', 'POUSO', 'POUSO_CORRIDA',
         'POUSO_ANDAR', 'POUSO_AGACHADO', 'APANHAR',
         'APANHAR_AEREO', 'CAIR', 'LEVANTAR', 'TONTO',
         'REC_AEREA', 'DASH_TRAS']
SUFIXOS = ['', '_DARKNESS', '_BATUTA', '_NUSCAS',
           '_ALEX', '_PIU', '_MUSHI']
ALVO = {f'CLIP_{t}{s}' for t in TIPOS for s in SUFIXOS}
TODOS = re.findall(r'val (CLIP_[A-Z0-9_]+) =', KT)
confere('389 clips, 154 clips-alvo do corpo',
        len(TODOS) == 389 and len(ALVO) == 154 and
        ALVO <= set(TODOS),
        f'({len(TODOS)} clips)')
remapeados = quadros_alvo = 0
params_ok = outros_ok = True
for nome in TODOS:
    antes = quadros(ANTES, nome)
    agora = quadros(KT, nome)
    # bloco inteiro com o nome da pose apagado:
    # ticks/dx/dy/escX/escY/rot/ghost/smear/hurt/
    # hit tem que ser byte a byte iguais
    sem_pose = lambda fonte: re.sub(
        r'QuadroAnim\("[a-z0-9_]+",', 'QuadroAnim("X",',
        bloco_clip(fonte, nome))
    if len(antes) != len(agora) or \
            sem_pose(ANTES) != sem_pose(KT):
        params_ok = False
        print('  params mudaram:', nome)
    if nome in ALVO:
        quadros_alvo += len(agora)
        remapeados += sum(1 for a, b in zip(antes, agora)
                          if a[0] != b[0])
    elif antes != agora:
        outros_ok = False
        print('  clip fora do alvo mudou:', nome)
confere('ticks/caixas/params identicos ao backup '
        'nos 389 clips (so pose muda)',
        params_ok)
confere('outros 235 clips intactos quadro a quadro',
        outros_ok)
confere('2282 quadros nos clips-alvo, 1625 com '
        'pose nova', quadros_alvo == 2282 and
        remapeados == 1625,
        f'({quadros_alvo} quadros, {remapeados} '
        'remapeados)')

# ---- sequencias desenhadas por acao ----
A = ['andar', 'andar2', 'andar3', 'andar4',
     'andar5', 'andar6']
for sufixo in SUFIXOS:
    andar = [p for p, _ in quadros(
        KT, f'CLIP_ANDAR{sufixo}')]
    correr = [p for p, _ in quadros(
        KT, f'CLIP_CORRER{sufixo}')]
    pular = [p for p, _ in quadros(
        KT, f'CLIP_PULAR{sufixo}')]
    apanhar = [p for p, _ in quadros(
        KT, f'CLIP_APANHAR{sufixo}')]
    cair = [p for p, _ in quadros(
        KT, f'CLIP_CAIR{sufixo}')]
    levantar = [p for p, _ in quadros(
        KT, f'CLIP_LEVANTAR{sufixo}')]
    confere(f'ANDAR/CORRER{sufixo or " (generico)"} '
            'sequencia completa q1-q6',
            andar == A * 5 and correr == A * 3)
    confere(f'PULAR{sufixo} impulso/subida/topo/'
            'descida', pular == ['pular3'] * 3 +
            ['pular2'] * 4 + ['pular'] * 4 +
            ['pular4'] * 5)
    confere(f'APANHAR{sufixo} leve/forte/dobrado/'
            'guarda', apanhar[:16] ==
            ['hit2', 'hit2', 'hit3', 'hit3', 'hit',
             'hit', 'hit', 'hit', 'hit5', 'hit5',
             'hit5', 'hit6', 'hit6', 'hit6', 'hit6',
             'hit6'])
    confere(f'CAIR{sufixo} inicio/caindo/impacto/'
            'chao', cair == ['hit4', 'hit4', 'cair3',
            'cair3', 'cair3', 'cair2', 'cair2',
            'cair2', 'cair2', 'cair4', 'cair4',
            'cair4', 'cair4'] + ['cair'] * 13)
    confere(f'LEVANTAR{sufixo} sentando/ajoelhado/'
            'guarda', levantar[:19] == ['cair5'] * 6 +
            ['levantar'] * 10 + ['pular6'] * 3)

# ---- sprites novos dos seis ----
NOVAS = A + ['correr', 'correr2', 'correr3',
             'pular3', 'pular2', 'pular', 'pular4',
             'pular5', 'pular6', 'hit2', 'hit3',
             'hit', 'hit4', 'hit5', 'hit6', 'cair3',
             'cair2', 'cair4', 'cair', 'cair5',
             'cair6', 'levantar']
FATOR = {'pular3': 0.868, 'pular2': 0.986,
         'pular': 0.939, 'pular4': 1.009,
         'pular5': 0.816, 'pular6': 0.973,
         'hit2': 0.952, 'hit3': 0.945, 'hit': 0.930,
         'hit4': 0.932, 'hit5': 0.864, 'hit6': 0.959,
         'cair3': 0.886, 'cair2': 0.766,
         'cair4': 0.591, 'cair': 0.484,
         'cair5': 0.550, 'cair6': 0.805,
         'levantar': 0.805}
PASTAS = ['guigo', 'rodolpho', 'nuscas', 'alex',
          'piu', 'mushi']
antes_zip = zipfile.ZipFile(
    RAIZ / 'tools/sprites-antes-v150-corpo.zip')
alturas_pe = []
for pasta in PASTAS:
    d = SPRITES / pasta / 'skin1'
    ok = True
    for pose in NOVAS:
        im = Image.open(d / f'{pose}.png').convert('RGBA')
        alfa = np.asarray(im)[..., 3]
        linhas = np.where((alfa > 40).any(1))[0]
        altura_tela = round(440 * FATOR.get(pose, 1.0))
        if not (im.height == altura_tela and
                linhas.max() >= altura_tela - 3 and
                (alfa > 200).mean() > 0.02):
            ok = False
            print('  sprite ruim:', pasta, pose, im.size)
        # desenho novo de verdade: diferente do backup
        # quando a pose ja existia
        nome_zip = f'{pasta}/skin1/{pose}.png'
        if nome_zip in antes_zip.namelist():
            velho = antes_zip.read(nome_zip)
            if hashlib.md5(
                    (d / f'{pose}.png').read_bytes()
                    ).hexdigest() == hashlib.md5(
                    velho).hexdigest():
                ok = False
                print('  sprite igual ao antigo:',
                      pasta, pose)
    confere(f'{pasta}: 28 poses do corpo novas, '
            'base na base da tela', ok)
    # altura em pe normalizada (andar q1-q6)
    hs = []
    for pose in A:
        alfa = np.asarray(Image.open(
            d / f'{pose}.png').convert('RGBA'))[..., 3]
        linhas = np.where((alfa > 40).any(1))[0]
        hs.append(linhas.max() - linhas.min() + 1)
    alturas_pe.append(sum(hs) / len(hs))
confere('altura em pe normalizada igual pros seis',
        max(alturas_pe) - min(alturas_pe) <= 8 and
        all(425 <= h <= 445 for h in alturas_pe),
        f'({[round(h) for h in alturas_pe]})')
# poses fora do corpo: byte a byte iguais ao backup
intactas = total_fora = 0
for nome_zip in antes_zip.namelist():
    pose = pathlib.Path(nome_zip).stem
    if pose in NOVAS:
        continue
    total_fora += 1
    alvo = SPRITES / nome_zip
    if (alvo.exists() and hashlib.md5(
            alvo.read_bytes()).hexdigest() ==
            hashlib.md5(antes_zip.read(nome_zip)
                        ).hexdigest()):
        intactas += 1
confere('poses fora do corpo intactas (idle/'
        'assinatura/golpes/retrato)',
        intactas == total_fora,
        f'({intactas}/{total_fora})')
for pasta in PASTAS:
    arquivos = list((SPRITES / pasta / 'skin1').glob('*.png'))
    confere(f'{pasta}: 48 poses (33 + 15 do corpo)',
            len(arquivos) == 48, f'({len(arquivos)})')

# espelho do cair: cabeca pra esquerda nos quadros
# deitados (massa da cabeca/tronco no lado esquerdo
# do quadro de chao nao prova sozinha; o que prova e
# o gerador espelhar os indices certos)
GERADOR = (RAIZ / 'tools/'
           'gerar_sprites_corpo_v150.py').read_text()
confere('gerador espelha cair invertido '
        '(Batuta q3-q5, Nuscas q3-q4, Alex q1-q4)',
        "'batuta': {2, 3, 4}" in GERADOR and
        "'nuscas': {2, 3}" in GERADOR and
        "'alex': {0, 1, 2, 3}" in GERADOR)
confere('preload das poses novas do corpo',
        '"andar4", "andar5", "andar6", "pular3"' in KT
        and '"cair3", "cair4", "cair5", "cair6"' in KT)
confere('fatorPose do corpo (tela/440)',
        '"pular3" -> 0.868f' in KT and
        '"hit5" -> 0.864f' in KT and
        '"cair" -> 0.484f' in KT and
        '"levantar" -> 0.805f' in KT)

# intocaveis
confere('super canonico 70/SDM e total de clips',
        '70' in KT and 'SDM' in KT and
        '5984 subquadros' in KT and '389 clips' in KT)
confere('logo/HUD/penultimo+chefao citados',
        'Logo/icone' in KT and 'HUD retrato Opcao A'
        in KT and 'Assombrado chefao' in KT)

print(f'\n{total - len(falhas)}/{total} conferencias')
if falhas:
    raise SystemExit('FALHAS: ' + ', '.join(falhas))
