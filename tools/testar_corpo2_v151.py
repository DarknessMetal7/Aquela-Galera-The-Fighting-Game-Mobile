#!/usr/bin/env python3
"""DESENHO NOVO DO RESTO DO CORPO (0.151.0).

Correr/agachar/bloquear/virar/dash/esquiva/tonto
dos seis eram recombinacao fina ou poses antigas;
agora sao os quadros desenhados das folhas corpo2
(Darkness D, Batuta D, Nuscas D, Alex D, Piu C,
Mushi E), altura em pe normalizada igual pros
seis, quadros contaminados trocados pelos do
reparo e derivacoes pontuais declaradas (Batuta
esquiva2 recolorida, Alex esquiva2 girada/
esquiva3=dash4/esquiva4=dash3/tonto espelhado,
Nuscas tonto2 espelhado, Piu bloquear3=bloquear).
Prova: 168 clips remapeados (2072 quadros, 1199
com pose nova), todos os outros clips intactos
quadro a quadro, ticks/dx/dy/escX/escY/rot/ghost/
smear/hurt/hit identicos ao backup v150 nos 389
clips (so o nome da pose muda; frame data/dano/
caixas nao mudam). Sprites novos com pes/base na
base, tela comum = 440*fatorPose e alfa limpo;
poses fora do corpo2 byte a byte iguais ao backup.
Honestidade: desenho novo sao os quadros das
folhas + intermediarios/derivacoes por codigo;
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
         'MainActivity-antes-v151-corpo2.kt.bak'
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
    return re.findall(r'QuadroAnim\("([a-z0-9_]+)",',
                      bloco_clip(fonte, nome))


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (sem declarar 1.0)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)
confere('README 0.154.0 no topo (pino v154) (pino v153) (pino v152)',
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
confere('derivacoes pontuais declaradas',
        'recolorida' in README and
        'espelhado' in README and
        'bloquear3` = `bloquear` repetido' in README)

# ---- clips: ticks/caixas identicos, so pose muda ----
TIPOS = ['CORRER', 'CORRIDA_INICIO',
         'CORRIDA_INICIO_PARADO', 'VIRAR_CORRIDA',
         'DASH_FRENTE', 'DASH_TRAS', 'FREDA',
         'BLOQUEAR', 'BLOQUEAR_AGACHADO', 'TONTO',
         'ROLAMENTO', 'ESQUIVA', 'VIRAR',
         'VIRAR_AGACHADO', 'VIRAR_DEFESA',
         'DESCER_DEFESA', 'SUBIR_DEFESA',
         'ENTRAR_GUARDA', 'SAIR_GUARDA',
         'SAIR_GUARDA_PASSO',
         'ENTRAR_GUARDA_AGACHADO',
         'SAIR_GUARDA_AGACHADO', 'POUSO_AGACHADO',
         'POUSO_CORRIDA']
SUFIXOS = ['', '_DARKNESS', '_BATUTA', '_NUSCAS',
           '_ALEX', '_PIU', '_MUSHI']
ALVO = {f'CLIP_{t}{s}' for t in TIPOS for s in SUFIXOS}
TODOS = re.findall(r'val (CLIP_[A-Z0-9_]+) =', KT)
confere('389 clips, 168 clips-alvo do corpo2',
        len(TODOS) == 389 and len(ALVO) == 168 and
        ALVO <= set(TODOS), f'({len(TODOS)} clips)')
remapeados = quadros_alvo = 0
params_ok = outros_ok = True
for nome in TODOS:
    antes = quadros(ANTES, nome)
    agora = quadros(KT, nome)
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
                          if a != b)
    elif antes != agora:
        outros_ok = False
        print('  clip fora do alvo mudou:', nome)
confere('ticks/caixas/params identicos ao backup '
        'nos 389 clips (so pose muda)', params_ok)
confere('outros 221 clips intactos quadro a quadro',
        outros_ok)
confere('2072 quadros nos clips-alvo, 1199 com '
        'pose nova', quadros_alvo == 2072 and
        remapeados == 1199,
        f'({quadros_alvo} quadros, {remapeados} '
        'remapeados)')

# ---- sequencias desenhadas por acao ----
C = ['correr', 'correr2', 'correr3', 'correr4',
     'correr5', 'correr6']
for sufixo in SUFIXOS:
    correr = quadros(KT, f'CLIP_CORRER{sufixo}')
    bloquear = quadros(KT, f'CLIP_BLOQUEAR{sufixo}')
    baixo = quadros(
        KT, f'CLIP_BLOQUEAR_AGACHADO{sufixo}')
    tonto = quadros(KT, f'CLIP_TONTO{sufixo}')
    esquiva = quadros(KT, f'CLIP_ESQUIVA{sufixo}')
    virar = quadros(KT, f'CLIP_VIRAR{sufixo}')
    dash_f = quadros(KT, f'CLIP_DASH_FRENTE{sufixo}')
    dash_t = quadros(KT, f'CLIP_DASH_TRAS{sufixo}')
    confere(f'CORRER{sufixo or " (generico)"} sprint '
            'q1-q6 x3', correr == C * 3)
    confere(f'BLOQUEAR{sufixo} em pe/recuo',
            bloquear == ['bloquear2', 'bloquear2',
                         'bloquear3'] +
            ['bloquear'] * 5 + ['bloquear3'] +
            ['bloquear2'] * 4)
    confere(f'BLOQUEAR_AGACHADO{sufixo} baixo',
            baixo == ['agachar3'] * 7 +
            ['agachar'] * 2 + ['agachar2'] * 4)
    confere(f'TONTO{sufixo} balanco tonto/tonto2',
            tonto == ['tonto', 'tonto2'] * 18)
    confere(f'ESQUIVA{sufixo} rolando/desviando',
            esquiva[1:7] == ['esquiva', 'esquiva',
                             'esquiva2', 'esquiva2',
                             'esquiva3', 'esquiva3'] and
            esquiva[15] == 'esquiva4')
    confere(f'VIRAR{sufixo} costas/perfil',
            virar[1:7] == ['virar2', 'virar', 'virar',
                           'virar2', 'virar2',
                           'virar2'])
    confere(f'DASH_FRENTE{sufixo} avanco',
            dash_f[1:7] == ['dash', 'dash2', 'dash2',
                            'dash2', 'dash2', 'dash'])
    confere(f'DASH_TRAS{sufixo} salto pra tras',
            dash_t[2:10] == ['agachar3', 'dash3',
                             'dash3', 'esquiva4',
                             'esquiva4', 'dash3',
                             'dash4', 'dash4'])

# ---- sprites novos dos seis ----
NOVAS = C + ['agachar', 'agachar2', 'agachar3',
             'bloquear2', 'bloquear', 'bloquear3',
             'virar', 'virar2', 'dash', 'dash2',
             'dash3', 'dash4', 'esquiva', 'esquiva2',
             'esquiva3', 'esquiva4', 'tonto',
             'tonto2']
FATOR = {'correr': 0.959, 'correr2': 0.964,
         'correr3': 0.966, 'correr4': 0.952,
         'correr5': 0.995, 'correr6': 0.932,
         'agachar': 0.875, 'agachar2': 0.914,
         'agachar3': 0.873, 'bloquear2': 1.036,
         'bloquear': 1.016, 'bloquear3': 1.007,
         'virar': 1.0, 'virar2': 1.016,
         'dash': 0.805, 'dash2': 0.832,
         'dash3': 0.970, 'dash4': 0.850,
         'esquiva': 0.861, 'esquiva2': 0.907,
         'esquiva3': 0.927, 'esquiva4': 1.048,
         'tonto': 1.0, 'tonto2': 1.0}
PASTAS = ['guigo', 'rodolpho', 'nuscas', 'alex',
          'piu', 'mushi']
antes_zip = zipfile.ZipFile(
    RAIZ / 'tools/sprites-antes-v151-corpo2.zip')
alturas_pe = []
for pasta in PASTAS:
    d = SPRITES / pasta / 'skin1'
    ok = True
    for pose in NOVAS:
        im = Image.open(d / f'{pose}.png').convert('RGBA')
        alfa = np.asarray(im)[..., 3]
        linhas = np.where((alfa > 40).any(1))[0]
        altura_tela = round(440 * FATOR[pose])
        if not (abs(im.height - altura_tela) <= 1 and
                linhas.max() >= im.height - 3 and
                (alfa > 200).mean() > 0.01):
            ok = False
            print('  sprite ruim:', pasta, pose, im.size)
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
    confere(f'{pasta}: 24 poses do corpo2 novas, '
            'base na base da tela', ok)
    # altura em pe normalizada (virar/bloquear2)
    hs = []
    for pose in ('virar', 'bloquear2'):
        alfa = np.asarray(Image.open(
            d / f'{pose}.png').convert('RGBA'))[..., 3]
        linhas = np.where((alfa > 40).any(1))[0]
        hs.append(linhas.max() - linhas.min() + 1)
    alturas_pe.append(sum(hs) / len(hs))
confere('altura em pe normalizada igual pros seis',
        max(alturas_pe) - min(alturas_pe) <= 25 and
        all(410 <= h <= 460 for h in alturas_pe),
        f'({[round(h) for h in alturas_pe]})')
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
confere('poses fora do corpo2 intactas (idle/'
        'assinatura/andar/pular/apanhar/cair)',
        intactas == total_fora,
        f'({intactas}/{total_fora})')
for pasta in PASTAS:
    arquivos = list((SPRITES / pasta / 'skin1').glob('*.png'))
    confere(f'{pasta}: 65 poses (48 + 17 do corpo2)',
            len(arquivos) == 65, f'({len(arquivos)})')

GERADOR = (RAIZ / 'tools/'
           'gerar_sprites_corpo2_v151.py').read_text()
confere('gerador declara reparo e derivacoes',
        'folha de reparo' in GERADOR and
        'recolorir_verde_preto' in GERADOR and
        'FLIP_LEFT_RIGHT' in GERADOR)
confere('preload das poses novas do corpo2',
        '"correr4", "correr5", "correr6", "agachar3"'
        in KT and '"esquiva2", "esquiva3", "esquiva4"'
        in KT and '"tonto",' in KT)
confere('fatorPose do corpo2 (tela/440)',
        '"correr" -> 0.959f' in KT and
        '"agachar3" -> 0.873f' in KT and
        '"bloquear3" -> 1.007f' in KT and
        '"esquiva4" -> 1.048f' in KT)
confere('super canonico 70/SDM e total de clips',
        '70' in KT and 'SDM' in KT and
        '5984 subquadros' in KT and '389 clips' in KT)
confere('logo/HUD/penultimo+chefao citados',
        'Logo/icone' in KT and 'HUD retrato Opcao A'
        in KT and 'Assombrado chefao' in KT)

print(f'\n{total - len(falhas)}/{total} conferencias')
if falhas:
    raise SystemExit('FALHAS: ' + ', '.join(falhas))
