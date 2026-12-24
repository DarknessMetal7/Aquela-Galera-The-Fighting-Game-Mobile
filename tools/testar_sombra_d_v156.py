#!/usr/bin/env python3
"""SOMBRA LETRA D + CORPO INTEIRO (0.156.0).

Folha D aprovada pelo Guigo em 2026-12-20 + folhas
de corpo D geradas/conferidas: 18 poses desenhadas,
65 poses em sprites/sombra/skin1, 44 clips proprios
copiados 1:1 dos clips do Darkness (ticks/caixas/
transformacoes por quadro identicos), corpo/
assinatura encapuzados sem tint, golpe do estilo
copiado em silhueta, retrato proprio, freadaAlex
corrigido. Frame data/dano/balanceamento/super
70/PvP/replay/save/desbloqueio intactos contra o
backup da 0.155.0. Sem Java/Kotlin local: nao e o
APK, sem teste em aparelho."""
import pathlib
import re

from PIL import Image

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
ANTES = (RAIZ / 'tools/'
         'MainActivity-antes-v156-sombra-d.kt.bak'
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


def clips(fonte):
    """nome do val -> corpo do clip (sem o nome)."""
    out = {}
    for part in re.split(r'\n(?=val CLIP_)', fonte):
        m = re.match(r'val (CLIP_\w+) by lazy \{ '
                     r'ClipAnim\("(\w+)"', part)
        if not m:
            continue
        linhas = part.splitlines()
        fim = next(i for i, l in enumerate(linhas)
                   if l.rstrip().endswith(') }'))
        out[m.group(1)] = (m.group(2),
                           '\n'.join(linhas[1:fim + 1]))
    return out


confere('versao 0.157.0 code 216 (pino v157) (sem declarar 1.0)',
        'versionCode = 216' in GRADLE and
        'versionName = "0.157.0"' in GRADLE and
        'VERSAO_JOGO = "0.157.0"' in KT)
confere('README 0.157.0 no topo (pino v157), nome oficial',
        '> **0.157.0 (QUADRO A QUADRO' in README[:400] and
        'Aquela Galera - The Fighting Game' in README)
confere('backup da 0.155.0 guardado',
        'VERSAO_JOGO = "0.155.0"' in ANTES)

# ---- sprites ----
poses_sombra = sorted(
    p.name for p in (SPRITES / 'sombra/skin1').glob('*.png'))
poses_guigo = sorted(
    p.name for p in (SPRITES / 'guigo/skin1').glob('*.png'))
# 2026-12-21: Darkness ganhou 35 intermediarios d_* que o
# Sombra nao tem (clips proprios dele seguem nas poses base)
confere('65 poses do Sombra, nomes do Darkness sem d_* novos',
        poses_sombra == [p for p in poses_guigo
                         if not (p.startswith('d_') and
                                 p[-6:-4] in ('15', '25', '35',
                                              '45', '55', '65'))] and
        len(poses_sombra) == 65, str(len(poses_sombra)))
for pasta in ('guigo', 'rodolpho', 'nuscas', 'piu',
              'mushi', 'alex'):
    total = 100 if pasta == 'guigo' else 65
    confere(f'{pasta} segue com {total} poses',
            len(list((SPRITES / pasta / 'skin1')
                     .glob('*.png'))) == total)
idle = Image.open(SPRITES / 'sombra/skin1/idle.png')
confere('idle do Sombra 440 de altura (proporcao Darkness)',
        idle.height == 440, str(idle.size))
# olhos vermelhos no sprite (pixels vermelhos vivos)
import numpy as np
a = np.asarray(idle.convert('RGBA')).astype(int)
vermelhos = int(((a[..., 0] > 150) & (a[..., 1] < 80) &
                 (a[..., 2] < 80) & (a[..., 3] > 200)).sum())
confere('olhos vermelhos desenhados no idle',
        vermelhos > 30, str(vermelhos))
for pose in ('andar', 'correr', 'pular', 'hit', 'cair',
             'agachar', 'bloquear', 'virar', 'dash',
             'esquiva', 'tonto', 'levantar'):
    im = Image.open(SPRITES / f'sombra/skin1/{pose}.png')
    confere(f'pose de corpo {pose} existe com alfa',
            im.mode == 'RGBA' and
            im.getchannel('A').getbbox() is not None,
            str(im.size))

# ---- clips 1:1 ----
novos, antigos = clips(KT), clips(ANTES)
sombra = {k: v for k, v in novos.items()
          if k.endswith('_SOMBRA')}
confere('44 clips proprios do Sombra',
        len(sombra) == 44, str(len(sombra)))
confere('433 clips no total (389 + 44)',
        len(novos) == 433 and len(antigos) == 389,
        f'{len(antigos)}->{len(novos)}')
iguais = all(
    novos[k.replace('_DARKNESS', '_SOMBRA')][1] == v[1] and
    novos[k.replace('_DARKNESS', '_SOMBRA')][0] ==
    v[0].replace('Darkness', 'Sombra')
    for k, v in antigos.items() if k.endswith('_DARKNESS'))
confere('clips do Sombra 1:1 dos do Darkness '
        '(quadros/ticks/caixas/transformacoes)', iguais)
intactos = all(novos[k] == v for k, v in antigos.items()
               if k != 'CLIP_FREDA_ALEX')
confere('389 clips antigos intactos (exceto nome freada)',
        intactos)
confere('freadaAlex corrigido (fredaAlex nao existe mais)',
        'ClipAnim("fredaAlex"' not in KT and
        novos['CLIP_FREDA_ALEX'][0] == 'freadaAlex' and
        novos['CLIP_FREDA_ALEX'][1] ==
        antigos['CLIP_FREDA_ALEX'][1])
sub = sum(v[1].count('QuadroAnim(') for v in novos.values())
ticks = sum(int(x) for v in novos.values()
            for x in re.findall(r'QuadroAnim\("[^"]+", (\d+)',
                                v[1]))
confere('6630 subquadros / 6816 ticks citados',
        sub == 6630 and ticks == 6816 and
        '6630 subquadros em 433 clips' in KT,
        f'{sub}/{ticks}')
confere('CLIPS_ANIM com os 44 do Sombra',
        KT.count('_SOMBRA,') >= 44 and
        'CLIP_ENTRADA_SOMBRA' in KT and
        'CLIP_MAX_SOMBRA' in KT)

# ---- selecao/desenho ----
confere('soloSombra = assombrado na selecao de clips',
        'val soloSombra = l.assombrado' in KT)
for clip in ('ENTRADA', 'TAUNT', 'VITORIA', 'MAX',
             'IDLE', 'ANDAR', 'CORRER', 'PULAR',
             'APANHAR', 'CAIR', 'AGACHAR', 'BLOQUEAR',
             'VIRAR', 'DASH_FRENTE', 'ESQUIVA', 'TONTO',
             'LEVANTAR'):
    confere(f'selecao usa CLIP_{clip}_SOMBRA',
            f'CLIP_{clip}_SOMBRA' in KT.split(
                'private fun quadroAtualFrac')[1].split(
                'private fun quadroAtual(')[0])
confere('desenho: clip Sombra usa pasta sombra sem tint',
        'clipAtual.nome.endsWith("Sombra")' in KT and
        'LUTADORES[ASSOMBRADO_IDX] else l.def' in KT and
        '!sombraProprio) || l.silhuetaVisual' in KT)
confere('golpe copiado segue em silhueta (emSilhueta)',
        'val emSilhueta = (l.assombrado &&' in KT)
confere('def do Sombra pasta sombra, uma skin',
        'pasta = "sombra"' in KT and
        'skins = listOf("Capuz das Trevas")' in KT)
confere('forma padrao encapuzada sem tint',
        'LUTADORES[ASSOMBRADO_IDX], 1, "idle")' in KT)
confere('retrato proprio sem tint (chefe = Sombra)',
        'val defRetrato = if (chefe ||' in KT and
        'val emSilhueta = silhueta && !chefe &&' in KT)
confere('preload do corpo do Sombra',
        'POSES_PRELOAD_SOMBRA' in KT and
        '"sombra" -> POSES_PRELOAD +' in KT)
confere('recorte de rosto sombra D',
        '"sombra" -> 0.42f to 0.98f' in KT)

# ---- intactos ----
def trecho(fonte, ini, fim):
    return fonte[fonte.index(ini):fonte.index(fim,
                                               fonte.index(ini))]
confere('LUTADORES: stats iguais ao backup (dano/vida)',
        trecho(KT, 'val LUTADORES', 'val DARKNESS_IDX')
        .replace('pasta = "sombra"', 'pasta = "guigo"')
        .replace('skins = listOf("Capuz das Trevas")',
                 'skins = listOf("Olhos Vermelhos")')
        .split('// Sombra: copia')[0] ==
        trecho(ANTES, 'val LUTADORES', 'val DARKNESS_IDX')
        .split('// Assombrado: sombra')[0])
confere('super canonico 70 presente',
        '70' in KT and 'superPronto' in KT)
confere('desbloqueio/save intactos (arcade_zeradas)',
        KT.count('arcade_zeradas') ==
        ANTES.count('arcade_zeradas') and
        KT.count('jogo_salvo_slot') ==
        ANTES.count('jogo_salvo_slot'))
confere('snapshot PvP: mesmos campos do backup',
        sorted(set(re.findall(r'v\[(\d+)\]', KT))) ==
        sorted(set(re.findall(r'v\[(\d+)\]', ANTES))))
confere('balanceamento igual ao backup (strings incl.)',
        KT.count('(') - KT.count(')') ==
        ANTES.count('(') - ANTES.count(')') and
        KT.count('{') == KT.count('}'))
for render in ('572-sombra-d-assinatura-tira.png',
               '573-sombra-d-corpo-tira.png',
               '574-sombra-d-reacoes-tira.png'):
    confere(f'render {render} guardado',
            (RAIZ / 'renders' / render).exists())
confere('folhas de corpo D guardadas',
        (RAIZ.parent / 'opcoes/desenho-novo-sombra/'
         'corpo-sombra-d-a.png').exists() and
        (RAIZ.parent / 'opcoes/desenho-novo-sombra/'
         'corpo-sombra-d-b.png').exists())

print(f'\n{total - len(falhas)}/{total} ok')
if falhas:
    print('FALHAS:', ', '.join(falhas))
    raise SystemExit(1)
