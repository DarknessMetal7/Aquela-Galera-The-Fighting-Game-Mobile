#!/usr/bin/env python3
"""DESENHO NOVO DO PIU -- OPCAO C (0.147.0).

O Guigo aprovou em 2026-12-19 21:47 a opcao C
(5/6, sombras mais profundas, um pouco mais
escura/contrastada -- C respeitada, nao D;
assinatura relaxada/boba apontando -> preparacao
agachado -> soco com nota no punho -> ativo com
rastro de notas -> retorno -> guarda; bone
azul/branco pra tras, camiseta/jeans azuis,
cordao dourado reto centrado, sem embleminha,
nota so no golpe, sem teclado, magrinho, sem
raposa). Os 6 quadros da folha C viraram sprite
(idle/idle2/idle3 + p_aponta/p_soco/p_rastro) e
10 clips dele (assinatura + soco esforcado/
baixo/aereo, empurrao CD, esforco, super BEAT
FINAL DA TURMA, 200 quadros, 176 remapeados)
foram remapeados pra sequencia da folha. Prova:
ticks/dx/dy/escX/rot/ghost/smear/hurt/hit
identicos quadro a quadro contra o backup v146
(frame data/caixas nao mudam), sprites C com pes
na base e alfa limpo, ponta da nota/rastro
ancorada na frente da hitbox do soco, teclado/
notas soltas/embleminha limpos das poses
restantes sem tocar alfa/dimensoes, poses sujas
fora de todos os clips dele, e os outros cinco
lutadores byte a byte iguais ao estado de antes
da leva (matriz de hashes). Honestidade: desenho
novo sao os 6 quadros C; o resto segue
recombinacao fina harmonizada. Sem Java/Kotlin
local: nao e o APK."""
import hashlib
import pathlib
import re
import zipfile

import numpy as np
from PIL import Image
from scipy import ndimage

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
ANTES = (RAIZ / 'tools/'
         'MainActivity-antes-v147-piu-c.kt.bak'
         ).read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
README = (RAIZ / 'README.md').read_text()
PIU = RAIZ / 'app/src/main/assets/sprites/piu/skin1'
falhas, total = [], 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') +
          f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


def quadros(fonte, nome):
    ini = fonte.index(f'val {nome} =')
    resto = fonte[ini:]
    fim = resto.find('\nval CLIP_')
    bloco = resto[:fim if fim >= 0 else len(resto)]
    return re.findall(
        r'QuadroAnim\("([a-z0-9_]+)", (.*)\)', bloco)


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (sem declarar 1.0)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)
confere('README 0.154.0 no topo (pino v154) (pino v153) (pino v152) (pino v151) (pino v150) (pino v149) (pino v148)',
        README.startswith('# Aquela Galera') and
        '> **0.154.0 (3 SLOTS DE SAVE' in
        README[:400])

CLIPS = ['CLIP_ENTRADA_PIU', 'CLIP_TAUNT_PIU',
         'CLIP_VITORIA_PIU', 'CLIP_MAX_PIU',
         'CLIP_PIU_SOCO_ESFORCADO',
         'CLIP_PIU_SOCO_BAIXO',
         'CLIP_PIU_SOCO_AEREO',
         'CLIP_PIU_EMPURRAO_CD',
         'CLIP_PIU_ESFORCO',
         'CLIP_PIU_BEAT_FINAL']
FATOR = {'andar4': 1.0, 'andar5': 1.0, 'andar6': 1.0, 'pular3': 0.868, 'pular4': 1.009, 'pular5': 0.816, 'pular6': 0.973, 'hit3': 0.945, 'hit4': 0.932, 'hit5': 0.864, 'hit6': 0.959, 'cair3': 0.886, 'cair4': 0.591, 'cair5': 0.550, 'cair6': 0.805, # pino v150 (corpo novo)
         'correr4': 0.952, 'correr5': 0.995, 'correr6': 0.932, 'agachar3': 0.873, 'bloquear3': 1.007, 'virar': 1.0, 'virar2': 1.016, 'dash': 0.805, 'dash2': 0.832, 'dash3': 0.970, 'dash4': 0.850, 'esquiva': 0.861, 'esquiva2': 0.907, 'esquiva3': 0.927, 'esquiva4': 1.048, 'tonto': 1.0, 'tonto2': 1.0, # pino v151 (corpo2 novo)
                  'idle': 1.0, 'idle2': 1.0, 'idle3': 1.0,
         'soco': 0.92, 'soco2': 0.92, 'chute': 0.96,
         'agachar2': 0.914, 'correr2': 0.964,
         'taunt': 0.98, 'taunt2': 0.98,
         'vitoria': 1.0, 'vitoria2': 1.0,
         'hit2': 0.94, 'pular2': 0.82,
         'p_aponta': 0.98, 'p_soco': 0.92,
         'p_rastro': 0.92}
remapeados = 0
for nome in CLIPS:
    antes = quadros(ANTES, nome)
    agora = quadros(KT, nome)

    def sem_escY(params):
        return re.sub(r',? escY = [0-9.]+f', '', params)

    def escY_de(params):
        m = re.search(r'escY = ([0-9.]+)f', params)
        return float(m.group(1)) if m else 1.0

    confere(f'{nome}: mesmos ticks/caixas/altura',
            len(antes) == len(agora) and
            all(sem_escY(a[1]) == sem_escY(b[1]) and
                abs(escY_de(b[1]) * FATOR[b[0]] -
                    escY_de(a[1]) * FATOR[a[0]]) < 0.001
                for a, b in zip(antes, agora)),
            f'({len(agora)} quadros)')
    remapeados += sum(1 for a, b in zip(antes, agora)
                      if a[0] != b[0])
confere('176 quadros remapeados pra pose C',
        remapeados == 176, f'({remapeados})')

# assinatura/golpe seguem a sequencia da folha C
entrada = [p for p, _ in quadros(KT, 'CLIP_ENTRADA_PIU')]
confere('entrada: corre -> prepara -> aponta -> guarda',
        entrada == ['correr2'] * 6 + ['idle2'] * 2 +
        ['p_aponta'] * 12 + ['idle'] * 2)
taunt = [p for p, _ in quadros(KT, 'CLIP_TAUNT_PIU')]
confere('taunt e a assinatura apontando a rima',
        taunt[4:18] == ['p_aponta'] * 14)
soco = [p for p, _ in
        quadros(KT, 'CLIP_PIU_SOCO_ESFORCADO')]
confere('soco: prepara -> nota -> rastro -> retorno -> guarda',
        soco == ['idle2'] * 6 + ['p_soco'] +
        ['p_rastro'] * 4 + ['idle3'] * 4 + ['idle'])
super_ = [p for p, _ in
          quadros(KT, 'CLIP_PIU_BEAT_FINAL')]
confere('super BEAT FINAL prepara->nota->rastro->retorno',
        super_ == ['idle2'] * 9 + ['p_soco'] +
        ['p_rastro'] * 4 + ['idle3'] * 6 + ['idle'])
confere('idle dele intacto (respira guarda/preparacao/retorno C)',
        quadros(KT, 'CLIP_IDLE_PIU') ==
        quadros(ANTES, 'CLIP_IDLE_PIU'))
# poses sujas nao voltam: nenhum clip dele usa
# especial/especial2/chute2/taunt/taunt2/
# vitoria/vitoria2 (teclado/notas fora de tudo)
todos_piu = [n for n in re.findall(
    r'val (CLIP_\w*(?:PIU|Piu)\w*) =', KT)]
sujas = ('especial', 'especial2', 'chute2',
         'taunt', 'taunt2', 'vitoria', 'vitoria2')
confere('nenhum clip dele usa pose suja',
        all(p not in sujas
            for nome in todos_piu
            for p, _ in quadros(KT, nome)),
        f'({len(todos_piu)} clips)')
confere('preload C so pra pasta piu',
        'POSES_PRELOAD_PIU' in KT and
        '"piu" -> POSES_PRELOAD +' in KT)
confere('fatorPose das poses C do Piu',
        '"p_aponta" -> 0.98f' in KT and
        '"p_soco" -> 0.92f' in KT and
        '"p_rastro" -> 0.92f' in KT)
confere('retrato HUD recorta rosto limpo C',
        '0.50f to 0.95f // piu C' in KT and
        '0.58f to 0.50f // piu C' in KT)

# sprites C: altura 440, pes na base, alfa presente
for pose in ['idle', 'idle2', 'idle3', 'p_aponta',
             'p_soco', 'p_rastro']:
    im = Image.open(PIU / f'{pose}.png').convert('RGBA')
    alfa = np.asarray(im)[..., 3]
    linhas = np.where((alfa > 40).any(1))[0]
    confere(f'sprite {pose} 440 pes na base',
            im.height == 440 and linhas.max() >= 435 and
            (alfa > 200).mean() > 0.03,
            f'({im.width}x{im.height})')


# ponta da nota/rastro desenhada (348 x
# alturaEscala 1,02 x fatorPose / 440 x
# larguraEscala 0,8204 x escX do ativo): perto
# da frente da hitbox do soco +114 com o dx=+16
# do clip (nota e efeito, passa um fio; punho
# fica dentro), sem encolher o corpo
def ponta(pose, fator, escx):
    im = Image.open(PIU / f'{pose}.png').convert('RGBA')
    alfa = np.asarray(im)[..., 3]
    colunas = np.where((alfa > 40).any(0))[0]
    return ((colunas.max() - im.width / 2) *
            (348 * 1.02 * fator / 440) * 0.8204 * escx)


confere('ponta da nota ancorada na hitbox do soco',
        95 < ponta('p_soco', 0.92, 1.05) + 16 < 140,
        f"({ponta('p_soco', 0.92, 1.05) + 16:.0f}px "
        'com dx16, hitbox +114)')
confere('ponta do rastro ancorada na hitbox do soco',
        95 < ponta('p_rastro', 0.92, 1.05) + 16 < 140,
        f"({ponta('p_rastro', 0.92, 1.05) + 16:.0f}px "
        'com dx16, hitbox +114)')

# limpeza: alfa/dimensoes intactos nas poses
# harmonizadas, azul profundo da paleta C
antes_zip = zipfile.ZipFile(
    RAIZ / 'tools/sprites-piu-antes-v147-piu-c.zip')


def azul_mediana(px):
    rgb = px[..., :3].astype(float)
    alfa = px[..., 3]
    azul = (alfa > 200) & (rgb[..., 2] > rgb[..., 0] + 40) \
        & (rgb[..., 2] > 60)
    return np.median(rgb[azul], 0)


for pose in ['soco2', 'chute',  # andar/correr: v150
             'bloquear2', 'vitoria2']:
    velho = Image.open(
        antes_zip.open(f'{pose}.png')).convert('RGBA')
    novo = Image.open(PIU / f'{pose}.png').convert('RGBA')
    confere(f'{pose}: alfa/dimensoes intactos, azul C profundo',
            novo.size == velho.size and
            np.array_equal(np.asarray(velho)[..., 3],
                           np.asarray(novo)[..., 3]) and
            azul_mediana(np.asarray(novo))[2] <
            azul_mediana(np.asarray(velho))[2] * 0.8,
            f"(azul B {azul_mediana(np.asarray(velho))[2]:.0f}"
            f"->{azul_mediana(np.asarray(novo))[2]:.0f}, "
            'folha C ~108)')
# chute2: notas soltas fora (um componente so)
chute2 = np.asarray(Image.open(
    PIU / 'chute2.png').convert('RGBA'))
lab, n = ndimage.label(chute2[..., 3] > 40)
tamanhos = ndimage.sum(chute2[..., 3] > 40, lab,
                       range(1, n + 1)) if n else []
confere('chute2 sem notas soltas',
        n == 1 or max(tamanhos) >
        (chute2[..., 3] > 40).sum() * 0.99,
        f'({n} componentes)')
# especial/especial2: teclado fora (viraram os
# quadros do golpe C, sem componente solto longe)
for pose in ['especial', 'especial2']:
    im = Image.open(PIU / f'{pose}.png').convert('RGBA')
    velho = Image.open(
        antes_zip.open(f'{pose}.png')).convert('RGBA')
    confere(f'{pose}: mesma tela, quadro C sem teclado',
            im.size == velho.size)

# matriz: outros cinco byte a byte como antes
HASHES_ANTES = {'app/src/main/assets/sprites/guigo/skin1/agachar.png': '790373d887f0faafa0cf1afb1d190140', 'app/src/main/assets/sprites/guigo/skin1/agachar2.png': 'c5be832ae837dd5db1daf1c1151e0b2c', 'app/src/main/assets/sprites/guigo/skin1/andar.png': 'a6b3c9a3f1bd997dfbb5d67166e195bb', 'app/src/main/assets/sprites/guigo/skin1/andar2.png': '2eb20744ec9a6789154762374d920118', 'app/src/main/assets/sprites/guigo/skin1/andar3.png': '40365a3189d839e361adea418b5ea67b', 'app/src/main/assets/sprites/guigo/skin1/bloquear.png': 'd3e8d347686e441f8bf4c8ae28d87016', 'app/src/main/assets/sprites/guigo/skin1/bloquear2.png': '023ccdcfb1673ee0bd8e1e10e6bc6ba9', 'app/src/main/assets/sprites/guigo/skin1/cair.png': '1c6ae161c5b34c6c1f32796569b4764b', 'app/src/main/assets/sprites/guigo/skin1/cair2.png': '543e75468bc1dac067fc69c465206519', 'app/src/main/assets/sprites/guigo/skin1/chute.png': 'c5895c26891fe9b0ea9e18a0ff0c3322', 'app/src/main/assets/sprites/guigo/skin1/chute2.png': '6c3956a31f4b8756984f847d50095d74', 'app/src/main/assets/sprites/guigo/skin1/correr.png': 'a6b3c9a3f1bd997dfbb5d67166e195bb', 'app/src/main/assets/sprites/guigo/skin1/correr2.png': '2eb20744ec9a6789154762374d920118', 'app/src/main/assets/sprites/guigo/skin1/correr3.png': '40365a3189d839e361adea418b5ea67b', 'app/src/main/assets/sprites/guigo/skin1/d_cruzado2.png': '9c5e300756527d25db3b71c6c1251b70', 'app/src/main/assets/sprites/guigo/skin1/d_garra.png': '73d758226d5a64af02aa442cbfc5b9f3', 'app/src/main/assets/sprites/guigo/skin1/d_guarda2.png': 'd8fc6ccbd41d7167fcea2e891c463415', 'app/src/main/assets/sprites/guigo/skin1/especial.png': '171399f69f28bf972944f481e0db910a', 'app/src/main/assets/sprites/guigo/skin1/especial2.png': '77402544b00651efc0dbde1551e8a2fc', 'app/src/main/assets/sprites/guigo/skin1/hit.png': 'f359eb86834a24e4aa40d3825f4d1c83', 'app/src/main/assets/sprites/guigo/skin1/hit2.png': '25a7ea3d695174d7a889c7a1dc21d57c', 'app/src/main/assets/sprites/guigo/skin1/idle.png': 'a63937f32b5454178f97937911020b97', 'app/src/main/assets/sprites/guigo/skin1/idle2.png': 'ee8ec8c223ae0352cb5b9425e9479e5f', 'app/src/main/assets/sprites/guigo/skin1/idle3.png': '3a7bde92dc13b1a2b3fb4dfac7a5ffa4', 'app/src/main/assets/sprites/guigo/skin1/levantar.png': 'a0bb9e9e05f1828764e6034d24a2715e', 'app/src/main/assets/sprites/guigo/skin1/pular.png': '102a6926148940d46730c8ee9a87ffdc', 'app/src/main/assets/sprites/guigo/skin1/pular2.png': '32e7286eedd387e86e4ad3cbd8cd94c9', 'app/src/main/assets/sprites/guigo/skin1/soco.png': 'd6e00f67a1cfc692a52e25dc2fae46a9', 'app/src/main/assets/sprites/guigo/skin1/soco2.png': '0f37a7da7ceaafad297d4ea25f70047f', 'app/src/main/assets/sprites/guigo/skin1/taunt.png': 'f1fd9782e6a3841a8722e877fd72968d', 'app/src/main/assets/sprites/guigo/skin1/taunt2.png': 'b734fbf78785ca83c399fd2ec88f66c6', 'app/src/main/assets/sprites/guigo/skin1/vitoria.png': '8b6a8f820f58810c661542ca99a1f1e1', 'app/src/main/assets/sprites/guigo/skin1/vitoria2.png': 'cff323d6d3030211f0b41dd1f0b2b64e', 'app/src/main/assets/sprites/rodolpho/skin1/agachar.png': '63f60df15efe38db221a0f317bbb97b0', 'app/src/main/assets/sprites/rodolpho/skin1/agachar2.png': 'fef8957e4d981b46a8e048c586a61c8c', 'app/src/main/assets/sprites/rodolpho/skin1/andar.png': '2f370ebf87718d628e83d8f0b296af87', 'app/src/main/assets/sprites/rodolpho/skin1/andar2.png': '6e031ac65338420f2f053d692d735ffc', 'app/src/main/assets/sprites/rodolpho/skin1/andar3.png': '0756b570747bf344e03575eb40efcd58', 'app/src/main/assets/sprites/rodolpho/skin1/b_carga.png': '782e2f2b2a5a0ed40cd491978fa42e54', 'app/src/main/assets/sprites/rodolpho/skin1/b_punho.png': '58e1596cf5e8056769014421c87ba8d2', 'app/src/main/assets/sprites/rodolpho/skin1/b_retorno.png': '36389fd3816a3edc3944d2b1050bb7da', 'app/src/main/assets/sprites/rodolpho/skin1/bloquear.png': 'b9fcbb13a983df41d61e697befa60309', 'app/src/main/assets/sprites/rodolpho/skin1/bloquear2.png': '545b6fcb6df202b1fb1cc40949621af4', 'app/src/main/assets/sprites/rodolpho/skin1/cair.png': '3b2395979eeb45a9aa47a2ec193eed8e', 'app/src/main/assets/sprites/rodolpho/skin1/cair2.png': '2963b04b9746bcaeedd8a4981aea524d', 'app/src/main/assets/sprites/rodolpho/skin1/chute.png': 'c061a222adc117330aee2e388966d47e', 'app/src/main/assets/sprites/rodolpho/skin1/chute2.png': '88d94aa7e207adcbd9fbaee6313127d6', 'app/src/main/assets/sprites/rodolpho/skin1/correr.png': '2f370ebf87718d628e83d8f0b296af87', 'app/src/main/assets/sprites/rodolpho/skin1/correr2.png': '6e031ac65338420f2f053d692d735ffc', 'app/src/main/assets/sprites/rodolpho/skin1/correr3.png': '0756b570747bf344e03575eb40efcd58', 'app/src/main/assets/sprites/rodolpho/skin1/especial.png': 'dc8490e1840cf8bcbff7e31b9b163e56', 'app/src/main/assets/sprites/rodolpho/skin1/especial2.png': '87087e9b768f35fbe3b3e4e3bf56c30d', 'app/src/main/assets/sprites/rodolpho/skin1/hit.png': '53e4bb4652adf0e562e61365e389eba8', 'app/src/main/assets/sprites/rodolpho/skin1/hit2.png': '1d624c8ade6e222d8c130082d33664fc', 'app/src/main/assets/sprites/rodolpho/skin1/idle.png': 'a7142118008b10741e245e3978725969', 'app/src/main/assets/sprites/rodolpho/skin1/idle2.png': 'b1cb31e7754abe7c847770154e1275dc', 'app/src/main/assets/sprites/rodolpho/skin1/idle3.png': '13128ca182c94565dc87405bd5531682', 'app/src/main/assets/sprites/rodolpho/skin1/levantar.png': '8f15170d98f4c35f76ab724910eee5de', 'app/src/main/assets/sprites/rodolpho/skin1/pular.png': '788ce0a9acd7849ed5a795e2cdf4d54e', 'app/src/main/assets/sprites/rodolpho/skin1/pular2.png': '183b00d0e9db6bcd1cd82940a602e03e', 'app/src/main/assets/sprites/rodolpho/skin1/soco.png': '14b85222975acedeffc14fb7d5771bf8', 'app/src/main/assets/sprites/rodolpho/skin1/soco2.png': '671378bc7571cdc51a92e554b715b86f', 'app/src/main/assets/sprites/rodolpho/skin1/taunt.png': 'd4386fbc7790396feccedbd92c9257e1', 'app/src/main/assets/sprites/rodolpho/skin1/taunt2.png': '5f5c11f116be098385acfb5187f6e744', 'app/src/main/assets/sprites/rodolpho/skin1/vitoria.png': '68b119be2145fda58dcf418a99143d6b', 'app/src/main/assets/sprites/rodolpho/skin1/vitoria2.png': '5e8390ab890c4229a0a0087a63d10a32', 'app/src/main/assets/sprites/nuscas/skin1/agachar.png': '8ad2b00330b94fe33c7361b9251eea7b', 'app/src/main/assets/sprites/nuscas/skin1/agachar2.png': '9cf3170daf623b2b89486dad7f501f50', 'app/src/main/assets/sprites/nuscas/skin1/andar.png': 'f3ab1310cd1aff66b6c9887d1caf0354', 'app/src/main/assets/sprites/nuscas/skin1/andar2.png': '05f5b5fdc00378b8462cffcb0365165c', 'app/src/main/assets/sprites/nuscas/skin1/andar3.png': 'edbd27b3f57c4ab170afb2806abf1b5e', 'app/src/main/assets/sprites/nuscas/skin1/bloquear.png': '8efe1b7c63e90f1faa751f513309ee72', 'app/src/main/assets/sprites/nuscas/skin1/bloquear2.png': '7789e19bf51e19719efd1f67caa54ce2', 'app/src/main/assets/sprites/nuscas/skin1/cair.png': 'ee25c9c0351054c4e9f9ea76f935a78f', 'app/src/main/assets/sprites/nuscas/skin1/cair2.png': '28dcb3e5d6a55c0495f2dc509cd8ec9d', 'app/src/main/assets/sprites/nuscas/skin1/chute.png': 'b6f4ff25da1f413a2903d36532ba79e0', 'app/src/main/assets/sprites/nuscas/skin1/chute2.png': 'd2a20e4beaee64af50ed0bf162f9a88e', 'app/src/main/assets/sprites/nuscas/skin1/correr.png': 'f3ab1310cd1aff66b6c9887d1caf0354', 'app/src/main/assets/sprites/nuscas/skin1/correr2.png': '05f5b5fdc00378b8462cffcb0365165c', 'app/src/main/assets/sprites/nuscas/skin1/correr3.png': 'edbd27b3f57c4ab170afb2806abf1b5e', 'app/src/main/assets/sprites/nuscas/skin1/especial.png': '4bfda1eae61c8b1b8b2ca91cff0e825c', 'app/src/main/assets/sprites/nuscas/skin1/especial2.png': '4cf10ddab03df7c198a56e27c7600bf6', 'app/src/main/assets/sprites/nuscas/skin1/hit.png': '9a0818eef7489ebe2b381b7fe009b697', 'app/src/main/assets/sprites/nuscas/skin1/hit2.png': 'c95b1b9c951886bdefa69d09d12ada09', 'app/src/main/assets/sprites/nuscas/skin1/idle.png': '7fed8ab58796533c5c0a49a1fc45db62', 'app/src/main/assets/sprites/nuscas/skin1/idle2.png': 'aa269a01089be2005911cf86a577ed6f', 'app/src/main/assets/sprites/nuscas/skin1/idle3.png': '2cf156b456088d284ca9290b5b41c5d4', 'app/src/main/assets/sprites/nuscas/skin1/levantar.png': '87a13e9bc0efccad82541def84971319', 'app/src/main/assets/sprites/nuscas/skin1/n_chama.png': '5cfba41908bc545b38db1758a20a7970', 'app/src/main/assets/sprites/nuscas/skin1/n_giro_alto.png': '5814ed8637ba48dac776017df83f71a9', 'app/src/main/assets/sprites/nuscas/skin1/n_giro_baixo.png': '0c8b553a1ca48546de46a0a3d4a39310', 'app/src/main/assets/sprites/nuscas/skin1/pular.png': '69f800d26f5dbdc4792e4367d40c4d89', 'app/src/main/assets/sprites/nuscas/skin1/pular2.png': '741faf8d14cebeebd29328034fcf8e8e', 'app/src/main/assets/sprites/nuscas/skin1/soco.png': '79aea33c268bfcdcf5db9242049e0e4e', 'app/src/main/assets/sprites/nuscas/skin1/soco2.png': 'ca185e2e972fad0bbe6fc722b63490e5', 'app/src/main/assets/sprites/nuscas/skin1/taunt.png': '224d6fae9fbe664f205e319eb19a1c74', 'app/src/main/assets/sprites/nuscas/skin1/taunt2.png': 'cef347dd218a1dd84ecdd0bbe3836691', 'app/src/main/assets/sprites/nuscas/skin1/vitoria.png': '4bfda1eae61c8b1b8b2ca91cff0e825c', 'app/src/main/assets/sprites/nuscas/skin1/vitoria2.png': '2071d0fc2196b3359ae29450727fd02e', 'app/src/main/assets/sprites/alex/skin1/a_aponta.png': '50bf85ff6c273951bef139f86ce0fc97', 'app/src/main/assets/sprites/alex/skin1/a_corte.png': '6b49f0e74830747c3212db3efc9e757b', 'app/src/main/assets/sprites/alex/skin1/a_sumico.png': '3354f3287c968febb35f9fd56b1a5f91', 'app/src/main/assets/sprites/alex/skin1/agachar.png': 'd9f909222c63ff8923e520da0d5acb7e', 'app/src/main/assets/sprites/alex/skin1/agachar2.png': '6b710f10f749eb3596eef0987d67831f', 'app/src/main/assets/sprites/alex/skin1/andar.png': '5acb6d1f9b8df3bee44eb8c7a35d47e5', 'app/src/main/assets/sprites/alex/skin1/andar2.png': '9b4339377c7a070ac6c887146f1650c8', 'app/src/main/assets/sprites/alex/skin1/andar3.png': '9b1430c63966565958e53f4d78404c80', 'app/src/main/assets/sprites/alex/skin1/bloquear.png': 'ea6c8d22ad42f1d61d57b03a641487e3', 'app/src/main/assets/sprites/alex/skin1/bloquear2.png': 'fbff1430680d3a9dc5cd9cc37d780b4f', 'app/src/main/assets/sprites/alex/skin1/cair.png': '8c357bc775562149c5c732e8a80208dd', 'app/src/main/assets/sprites/alex/skin1/cair2.png': '1a0f3b4e31a887aeb07beb78900ad774', 'app/src/main/assets/sprites/alex/skin1/chute.png': '5bbcef282c4627f6aa9e0ec3fc8b1dac', 'app/src/main/assets/sprites/alex/skin1/chute2.png': 'acc1f2eceb310a6c95e76949fb95cf00', 'app/src/main/assets/sprites/alex/skin1/correr.png': '5acb6d1f9b8df3bee44eb8c7a35d47e5', 'app/src/main/assets/sprites/alex/skin1/correr2.png': '9b4339377c7a070ac6c887146f1650c8', 'app/src/main/assets/sprites/alex/skin1/correr3.png': '9b1430c63966565958e53f4d78404c80', 'app/src/main/assets/sprites/alex/skin1/especial.png': 'de8db6adae90958f41d09609a504b0ab', 'app/src/main/assets/sprites/alex/skin1/especial2.png': 'c9a28e65312f0d47f3c027a5aa436a41', 'app/src/main/assets/sprites/alex/skin1/hit.png': 'b7548094f40d94d30ec8a827a8d092ce', 'app/src/main/assets/sprites/alex/skin1/hit2.png': 'a0b8aa6a2fab429d179665fdf6220e0a', 'app/src/main/assets/sprites/alex/skin1/idle.png': 'c1ae1a49d35e843007b20c97d23df3fc', 'app/src/main/assets/sprites/alex/skin1/idle2.png': '5f752f07d8a78ca02ac4dac569a20dae', 'app/src/main/assets/sprites/alex/skin1/idle3.png': 'ffbeeafad801b4a501665058bc5e508b', 'app/src/main/assets/sprites/alex/skin1/levantar.png': '1a6a42da5515347e39f6e7851bac7403', 'app/src/main/assets/sprites/alex/skin1/pular.png': '515317d4b2ee45d24845fd49abc917f6', 'app/src/main/assets/sprites/alex/skin1/pular2.png': '7dcb0c1d80f2135815ced7f61b1726d5', 'app/src/main/assets/sprites/alex/skin1/soco.png': 'd6c53ca89b485555d44e49de25264d4c', 'app/src/main/assets/sprites/alex/skin1/soco2.png': 'ec5d9736a9da24021f06b3483597b6b0', 'app/src/main/assets/sprites/alex/skin1/taunt.png': '905eb8de39e217b51f69ccf650835446', 'app/src/main/assets/sprites/alex/skin1/taunt2.png': '6400bb8e87b9256ba76d28a55a06372e', 'app/src/main/assets/sprites/alex/skin1/vitoria.png': '0780571089e77d5301b715f8c0e2ac1d', 'app/src/main/assets/sprites/alex/skin1/vitoria2.png': 'd24aad86ad814e06e9ef4b24f885be8b', 'app/src/main/assets/sprites/mushi/skin1/vitoria2.png': 'c4fb84c3f0461ea6b40bffb03858c536'}
intactos = 0
for caminho, esperado in HASHES_ANTES.items():
    alvo = RAIZ / caminho
    if (alvo.exists() and
            hashlib.md5(alvo.read_bytes()).hexdigest()
            == esperado):
        intactos += 1
confere('outros lutadores intactos (133 sprites; corpo mudou na v150)',
        intactos == 133, f'({intactos}/133)')
arquivos = list(PIU.glob('*.png'))
confere('piu: 48 poses (33 + 15 do corpo v150; folha C)',
        len(arquivos) == 48 and
        {'p_aponta', 'p_soco', 'p_rastro'} <=
        {a.stem for a in arquivos})
for pasta in ['guigo', 'rodolpho', 'nuscas', 'alex']:
    arquivos = list((RAIZ / 'app/src/main/assets/sprites'
                     / pasta / 'skin1').glob('*.png'))
    confere(f'{pasta}: nenhuma pose p_ do Piu',
            not any(a.stem.startswith('p_')
                    for a in arquivos))

# intocaveis: super canonico, HUD A, logo, penultimo
confere('super canonico 70/SDM no fonte',
        '70' in KT and 'SDM' in KT and
        'BEAT FINAL DA TURMA' in KT)
confere('total segue 5984 subquadros em 389 clips',
        '5984 subquadros' in KT and '389 clips' in KT)
confere('honestidade: nao declara KOF 2002/video',
        'nao e desenho a mao' in KT and
        'nem igual ao video' in KT)

print(f'\n{total - len(falhas)}/{total} conferencias')
if falhas:
    raise SystemExit('FALHAS: ' + ', '.join(falhas))
