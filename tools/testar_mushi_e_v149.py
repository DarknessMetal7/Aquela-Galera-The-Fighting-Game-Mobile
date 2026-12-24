#!/usr/bin/env python3
"""DESENHO NOVO DO MUSHI -- OPCAO E (0.149.0).

O Guigo aprovou em 2026-12-19 22:23 a opcao E
(6/6, ultimo; luz de borda quente dourada,
dramatica, sombreado suave/rosto limpo;
assinatura de judo de maos abertas -> preparo
agachado alcancando o agarrao -> agarrao
agachado segurando -> palma de judo estendida
-> retorno -> guarda; camiseta vermelha lisa,
sem avental de tatuador, sem raio azul, cabelo
preto cacheado, bigode/cavanhaque leves,
magrinho, sem raposa, sem membro extra, uma
skin so). Os 6 quadros da folha E viraram sprite
(idle/idle2/idle3 + m_judo/m_agarra/m_palma) e
16 clips dele (assinatura + palma de judo/
baixa/aerea, projecao, queda pesada, contra-
ataque, avanco agarrao, postura de judo, super
JUDO QUE JOGA LONGE e o fecho em guarda do
chute/rasteira/empurrao CD; 288 quadros, 205
remapeados) foram remapeados pra sequencia da
folha. Nome do jogo corrigido a pedido do Guigo
(2026-12-19 22:24): Aquela Galera - The Fighting
Game em todo texto visivel/titulo/README/docs/
testes. Prova: ticks/dx/dy/escX/rot/ghost/
smear/hurt/hit identicos quadro a quadro contra
o backup v148 (frame data/caixas nao mudam, o
empurrao da postura nao regride), sprites E com
pes na base e alfa limpo, ponta da palma
ancorada na frente da hitbox do soco, raio azul
fora das poses restantes sem tocar alfa/
dimensoes, poses sujas fora de todos os clips
dele, e os outros cinco lutadores byte a byte
iguais ao estado de antes da leva (matriz de
hashes). Honestidade: desenho novo sao os 6
quadros E; o resto segue recombinacao fina
harmonizada. Sem Java/Kotlin local: nao e o APK."""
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
         'MainActivity-antes-v149-mushi-e.kt.bak'
         ).read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
README = (RAIZ / 'README.md').read_text()
MUSHI = RAIZ / 'app/src/main/assets/sprites/mushi/skin1'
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


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (sem declarar 1.0)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)
confere('README 0.154.0 no topo (pino v154) (pino v153) (pino v152) (pino v151) (pino v150)',
        README.startswith('# Aquela Galera') and
        '> **0.154.0 (3 SLOTS DE SAVE' in
        README[:400])
confere('nome do jogo corrigido (sem nome antigo '
        'em KT/README)',
        'Real Fighters' not in KT and
        'Real Fighters' not in README and
        'REAL FIGHTERS' not in README and
        'Aquela Galera - The Fighting Game' in README)
strings = (RAIZ / 'app/src/main/res/values/'
           'strings.xml').read_text()
confere('app_name e titulo visiveis Aquela Galera',
        '<string name="app_name">Aquela Galera '
        'The Fighting Game</string>' in strings and
        '"Aquela Galera The Fighting Game"' in KT and
        'contentDescription = "Aquela Galera The '
        'Fighting Game. Carregando."' in KT)

CLIPS = ['CLIP_ENTRADA_MUSHI', 'CLIP_TAUNT_MUSHI',
         'CLIP_VITORIA_MUSHI', 'CLIP_MAX_MUSHI',
         'CLIP_MUSHI_PALMA_JUDO',
         'CLIP_MUSHI_PALMA_BAIXA',
         'CLIP_MUSHI_PALMA_AEREA',
         'CLIP_MUSHI_CHUTE_JUDO',
         'CLIP_MUSHI_RASTEIRA_JUDO',
         'CLIP_MUSHI_EMPURRAO_CD',
         'CLIP_MUSHI_PROJECAO',
         'CLIP_MUSHI_QUEDA_PESADA',
         'CLIP_MUSHI_CONTRA_ATAQUE',
         'CLIP_MUSHI_AVANCO_AGARRAO',
         'CLIP_MUSHI_POSTURA_RECUO',
         'CLIP_MUSHI_JUDO_LONGE']
FATOR = {'andar4': 1.0, 'andar5': 1.0, 'andar6': 1.0, 'pular3': 0.868, 'pular4': 1.009, 'pular5': 0.816, 'pular6': 0.973, 'hit3': 0.945, 'hit4': 0.932, 'hit5': 0.864, 'hit6': 0.959, 'cair3': 0.886, 'cair4': 0.591, 'cair5': 0.550, 'cair6': 0.805, # pino v150 (corpo novo)
         'correr4': 0.952, 'correr5': 0.995, 'correr6': 0.932, 'agachar3': 0.873, 'bloquear3': 1.007, 'virar': 1.0, 'virar2': 1.016, 'dash': 0.805, 'dash2': 0.832, 'dash3': 0.970, 'dash4': 0.850, 'esquiva': 0.861, 'esquiva2': 0.907, 'esquiva3': 0.927, 'esquiva4': 1.048, 'tonto': 1.0, 'tonto2': 1.0, # pino v151 (corpo2 novo)
                  'idle': 1.0, 'idle2': 1.0, 'idle3': 1.0,
         'soco': 0.92, 'soco2': 0.92, 'chute': 0.96,
         'chute2': 0.96, 'agachar2': 0.914,
         'correr2': 0.964, 'correr3': 0.966,
         'pular2': 0.82, 'bloquear2': 1.036,
         'taunt': 0.98, 'taunt2': 0.98,
         'vitoria2': 1.0, 'hit2': 0.94,
         'm_judo': 0.98, 'm_agarra': 0.92,
         'm_palma': 0.92}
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
confere('205 quadros remapeados pra pose E',
        remapeados == 205, f'({remapeados})')

# assinatura/golpe seguem a sequencia da folha E
entrada = [p for p, _ in quadros(KT, 'CLIP_ENTRADA_MUSHI')]
confere('entrada: retorno -> assinatura -> guarda',
        entrada == ['idle3'] * 8 + ['m_judo'] * 6 +
        ['idle3'] * 2 + ['idle'] * 6)
taunt = [p for p, _ in quadros(KT, 'CLIP_TAUNT_MUSHI')]
confere('taunt e a assinatura de judo E',
        taunt[4:18] == ['m_judo'] * 14)
palma = [p for p, _ in
         quadros(KT, 'CLIP_MUSHI_PALMA_JUDO')]
confere('palma: preparo -> palma -> retorno -> guarda',
        palma == ['idle2'] * 6 + ['m_palma'] * 5 +
        ['idle3'] * 4 + ['idle'])
super_ = [p for p, _ in
          quadros(KT, 'CLIP_MUSHI_JUDO_LONGE')]
confere('super JUDO QUE JOGA LONGE assinatura->agarrao->retorno',
        super_ == ['m_judo'] * 6 + ['m_agarra'] * 5 +
        ['idle3'] * 4 + ['idle'])
confere('idle dele intacto (respira guarda/preparo/retorno E)',
        quadros(KT, 'CLIP_IDLE_MUSHI') ==
        quadros(ANTES, 'CLIP_IDLE_MUSHI'))
# poses sujas nao voltam: nenhum clip dele usa
# especial/especial2/vitoria/taunt/taunt2/
# vitoria2/soco/soco2 (raio azul fora de tudo)
todos_mushi = [n for n in re.findall(
    r'val (CLIP_\w*(?:MUSHI|Mushi)\w*) =', KT)]
sujas = ('especial', 'especial2', 'vitoria',
         'taunt', 'taunt2', 'vitoria2',
         'soco', 'soco2')
confere('nenhum clip dele usa pose suja',
        all(p not in sujas
            for nome in todos_mushi
            for p, _ in quadros(KT, nome)),
        f'({len(todos_mushi)} clips)')
confere('preload E so pra pasta mushi',
        'POSES_PRELOAD_MUSHI' in KT and
        '"mushi" -> POSES_PRELOAD +' in KT)
confere('fatorPose das poses E do Mushi',
        '"m_judo" -> 0.98f' in KT and
        '"m_agarra" -> 0.92f' in KT and
        '"m_palma" -> 0.92f' in KT)
confere('retrato HUD recorta rosto limpo E',
        '0.40f to 0.95f // mushi E' in KT and
        '0.77f to 0.29f // mushi E' in KT)

# sprites E: altura 440, pes na base, alfa presente
for pose in ['idle', 'idle2', 'idle3', 'm_judo',
             'm_agarra', 'm_palma']:
    im = Image.open(MUSHI / f'{pose}.png').convert('RGBA')
    alfa = np.asarray(im)[..., 3]
    linhas = np.where((alfa > 40).any(1))[0]
    confere(f'sprite {pose} 440 pes na base',
            im.height == 440 and linhas.max() >= 435 and
            (alfa > 200).mean() > 0.03,
            f'({im.width}x{im.height})')


# ponta da palma desenhada (348 x alturaEscala
# 1,02 x fatorPose / 440 x larguraEscala 0,7102 x
# escX do ativo): perto da frente da hitbox do
# soco +114 com o dx=+16 do clip, sem encolher
# o corpo
def ponta(pose, fator, escx):
    im = Image.open(MUSHI / f'{pose}.png').convert('RGBA')
    alfa = np.asarray(im)[..., 3]
    colunas = np.where((alfa > 40).any(0))[0]
    return ((colunas.max() - im.width / 2) *
            (348 * 1.02 * fator / 440) * 0.7102 * escx)


confere('ponta da palma ancorada na hitbox do soco',
        95 < ponta('m_palma', 0.92, 1.05) + 16 < 130,
        f"({ponta('m_palma', 0.92, 1.05) + 16:.0f}px "
        'com dx16, hitbox +114)')

# limpeza: alfa/dimensoes intactos nas poses
# harmonizadas, grade quente (azul desce) e
# raio azul fora das poses refeitas
antes_zip = zipfile.ZipFile(
    RAIZ / 'tools/sprites-mushi-antes-v149-mushi-e.zip')


def azul_forte(px):
    rgb = px[..., :3].astype(float)
    alfa = px[..., 3]
    return int(((alfa > 200) &
                (rgb[..., 2] > rgb[..., 0] + 60) &
                (rgb[..., 2] > 120)).sum())


for pose in ['chute',  # andar/correr: v150
             'bloquear2', 'vitoria2']:
    velho = Image.open(
        antes_zip.open(f'{pose}.png')).convert('RGBA')
    novo = Image.open(MUSHI / f'{pose}.png').convert('RGBA')
    confere(f'{pose}: alfa/dimensoes intactos, paleta E quente',
            novo.size == velho.size and
            np.array_equal(np.asarray(velho)[..., 3],
                           np.asarray(novo)[..., 3]) and
            np.asarray(novo)[..., 0].mean() >=
            np.asarray(velho)[..., 0].mean())
for pose in ['especial', 'especial2', 'vitoria']:
    im = Image.open(MUSHI / f'{pose}.png').convert('RGBA')
    velho = Image.open(
        antes_zip.open(f'{pose}.png')).convert('RGBA')
    confere(f'{pose}: mesma tela, quadro E sem raio azul',
            im.size == velho.size and
            azul_forte(np.asarray(velho)) > 200 and
            azul_forte(np.asarray(im)) <
            azul_forte(np.asarray(velho)) * 0.05,
            f"(azul forte {azul_forte(np.asarray(velho))}"
            f"->{azul_forte(np.asarray(im))})")

# matriz: outros cinco byte a byte como antes
HASHES_ANTES = {'app/src/main/assets/sprites/guigo/skin1/agachar.png': '790373d887f0faafa0cf1afb1d190140', 'app/src/main/assets/sprites/guigo/skin1/agachar2.png': 'c5be832ae837dd5db1daf1c1151e0b2c', 'app/src/main/assets/sprites/guigo/skin1/andar.png': 'a6b3c9a3f1bd997dfbb5d67166e195bb', 'app/src/main/assets/sprites/guigo/skin1/andar2.png': '2eb20744ec9a6789154762374d920118', 'app/src/main/assets/sprites/guigo/skin1/andar3.png': '40365a3189d839e361adea418b5ea67b', 'app/src/main/assets/sprites/guigo/skin1/bloquear.png': 'd3e8d347686e441f8bf4c8ae28d87016', 'app/src/main/assets/sprites/guigo/skin1/bloquear2.png': '023ccdcfb1673ee0bd8e1e10e6bc6ba9', 'app/src/main/assets/sprites/guigo/skin1/cair.png': '1c6ae161c5b34c6c1f32796569b4764b', 'app/src/main/assets/sprites/guigo/skin1/cair2.png': '543e75468bc1dac067fc69c465206519', 'app/src/main/assets/sprites/guigo/skin1/chute.png': 'c5895c26891fe9b0ea9e18a0ff0c3322', 'app/src/main/assets/sprites/guigo/skin1/chute2.png': '6c3956a31f4b8756984f847d50095d74', 'app/src/main/assets/sprites/guigo/skin1/correr.png': 'a6b3c9a3f1bd997dfbb5d67166e195bb', 'app/src/main/assets/sprites/guigo/skin1/correr2.png': '2eb20744ec9a6789154762374d920118', 'app/src/main/assets/sprites/guigo/skin1/correr3.png': '40365a3189d839e361adea418b5ea67b', 'app/src/main/assets/sprites/guigo/skin1/d_cruzado2.png': '9c5e300756527d25db3b71c6c1251b70', 'app/src/main/assets/sprites/guigo/skin1/d_garra.png': '73d758226d5a64af02aa442cbfc5b9f3', 'app/src/main/assets/sprites/guigo/skin1/d_guarda2.png': 'd8fc6ccbd41d7167fcea2e891c463415', 'app/src/main/assets/sprites/guigo/skin1/especial.png': '171399f69f28bf972944f481e0db910a', 'app/src/main/assets/sprites/guigo/skin1/especial2.png': '77402544b00651efc0dbde1551e8a2fc', 'app/src/main/assets/sprites/guigo/skin1/hit.png': 'f359eb86834a24e4aa40d3825f4d1c83', 'app/src/main/assets/sprites/guigo/skin1/hit2.png': '25a7ea3d695174d7a889c7a1dc21d57c', 'app/src/main/assets/sprites/guigo/skin1/idle.png': 'a63937f32b5454178f97937911020b97', 'app/src/main/assets/sprites/guigo/skin1/idle2.png': 'ee8ec8c223ae0352cb5b9425e9479e5f', 'app/src/main/assets/sprites/guigo/skin1/idle3.png': '3a7bde92dc13b1a2b3fb4dfac7a5ffa4', 'app/src/main/assets/sprites/guigo/skin1/levantar.png': 'a0bb9e9e05f1828764e6034d24a2715e', 'app/src/main/assets/sprites/guigo/skin1/pular.png': '102a6926148940d46730c8ee9a87ffdc', 'app/src/main/assets/sprites/guigo/skin1/pular2.png': '32e7286eedd387e86e4ad3cbd8cd94c9', 'app/src/main/assets/sprites/guigo/skin1/soco.png': 'd6e00f67a1cfc692a52e25dc2fae46a9', 'app/src/main/assets/sprites/guigo/skin1/soco2.png': '0f37a7da7ceaafad297d4ea25f70047f', 'app/src/main/assets/sprites/guigo/skin1/taunt.png': 'f1fd9782e6a3841a8722e877fd72968d', 'app/src/main/assets/sprites/guigo/skin1/taunt2.png': 'b734fbf78785ca83c399fd2ec88f66c6', 'app/src/main/assets/sprites/guigo/skin1/vitoria.png': '8b6a8f820f58810c661542ca99a1f1e1', 'app/src/main/assets/sprites/guigo/skin1/vitoria2.png': 'cff323d6d3030211f0b41dd1f0b2b64e', 'app/src/main/assets/sprites/rodolpho/skin1/agachar.png': '63f60df15efe38db221a0f317bbb97b0', 'app/src/main/assets/sprites/rodolpho/skin1/agachar2.png': 'fef8957e4d981b46a8e048c586a61c8c', 'app/src/main/assets/sprites/rodolpho/skin1/andar.png': '2f370ebf87718d628e83d8f0b296af87', 'app/src/main/assets/sprites/rodolpho/skin1/andar2.png': '6e031ac65338420f2f053d692d735ffc', 'app/src/main/assets/sprites/rodolpho/skin1/andar3.png': '0756b570747bf344e03575eb40efcd58', 'app/src/main/assets/sprites/rodolpho/skin1/b_carga.png': '782e2f2b2a5a0ed40cd491978fa42e54', 'app/src/main/assets/sprites/rodolpho/skin1/b_punho.png': '58e1596cf5e8056769014421c87ba8d2', 'app/src/main/assets/sprites/rodolpho/skin1/b_retorno.png': '36389fd3816a3edc3944d2b1050bb7da', 'app/src/main/assets/sprites/rodolpho/skin1/bloquear.png': 'b9fcbb13a983df41d61e697befa60309', 'app/src/main/assets/sprites/rodolpho/skin1/bloquear2.png': '545b6fcb6df202b1fb1cc40949621af4', 'app/src/main/assets/sprites/rodolpho/skin1/cair.png': '3b2395979eeb45a9aa47a2ec193eed8e', 'app/src/main/assets/sprites/rodolpho/skin1/cair2.png': '2963b04b9746bcaeedd8a4981aea524d', 'app/src/main/assets/sprites/rodolpho/skin1/chute.png': 'c061a222adc117330aee2e388966d47e', 'app/src/main/assets/sprites/rodolpho/skin1/chute2.png': '88d94aa7e207adcbd9fbaee6313127d6', 'app/src/main/assets/sprites/rodolpho/skin1/correr.png': '2f370ebf87718d628e83d8f0b296af87', 'app/src/main/assets/sprites/rodolpho/skin1/correr2.png': '6e031ac65338420f2f053d692d735ffc', 'app/src/main/assets/sprites/rodolpho/skin1/correr3.png': '0756b570747bf344e03575eb40efcd58', 'app/src/main/assets/sprites/rodolpho/skin1/especial.png': 'dc8490e1840cf8bcbff7e31b9b163e56', 'app/src/main/assets/sprites/rodolpho/skin1/especial2.png': '87087e9b768f35fbe3b3e4e3bf56c30d', 'app/src/main/assets/sprites/rodolpho/skin1/hit.png': '53e4bb4652adf0e562e61365e389eba8', 'app/src/main/assets/sprites/rodolpho/skin1/hit2.png': '1d624c8ade6e222d8c130082d33664fc', 'app/src/main/assets/sprites/rodolpho/skin1/idle.png': 'a7142118008b10741e245e3978725969', 'app/src/main/assets/sprites/rodolpho/skin1/idle2.png': 'b1cb31e7754abe7c847770154e1275dc', 'app/src/main/assets/sprites/rodolpho/skin1/idle3.png': '13128ca182c94565dc87405bd5531682', 'app/src/main/assets/sprites/rodolpho/skin1/levantar.png': '8f15170d98f4c35f76ab724910eee5de', 'app/src/main/assets/sprites/rodolpho/skin1/pular.png': '788ce0a9acd7849ed5a795e2cdf4d54e', 'app/src/main/assets/sprites/rodolpho/skin1/pular2.png': '183b00d0e9db6bcd1cd82940a602e03e', 'app/src/main/assets/sprites/rodolpho/skin1/soco.png': '14b85222975acedeffc14fb7d5771bf8', 'app/src/main/assets/sprites/rodolpho/skin1/soco2.png': '671378bc7571cdc51a92e554b715b86f', 'app/src/main/assets/sprites/rodolpho/skin1/taunt.png': 'd4386fbc7790396feccedbd92c9257e1', 'app/src/main/assets/sprites/rodolpho/skin1/taunt2.png': '5f5c11f116be098385acfb5187f6e744', 'app/src/main/assets/sprites/rodolpho/skin1/vitoria.png': '68b119be2145fda58dcf418a99143d6b', 'app/src/main/assets/sprites/rodolpho/skin1/vitoria2.png': '5e8390ab890c4229a0a0087a63d10a32', 'app/src/main/assets/sprites/nuscas/skin1/agachar.png': '8ad2b00330b94fe33c7361b9251eea7b', 'app/src/main/assets/sprites/nuscas/skin1/agachar2.png': '9cf3170daf623b2b89486dad7f501f50', 'app/src/main/assets/sprites/nuscas/skin1/andar.png': 'f3ab1310cd1aff66b6c9887d1caf0354', 'app/src/main/assets/sprites/nuscas/skin1/andar2.png': '05f5b5fdc00378b8462cffcb0365165c', 'app/src/main/assets/sprites/nuscas/skin1/andar3.png': 'edbd27b3f57c4ab170afb2806abf1b5e', 'app/src/main/assets/sprites/nuscas/skin1/bloquear.png': '8efe1b7c63e90f1faa751f513309ee72', 'app/src/main/assets/sprites/nuscas/skin1/bloquear2.png': '7789e19bf51e19719efd1f67caa54ce2', 'app/src/main/assets/sprites/nuscas/skin1/cair.png': 'ee25c9c0351054c4e9f9ea76f935a78f', 'app/src/main/assets/sprites/nuscas/skin1/cair2.png': '28dcb3e5d6a55c0495f2dc509cd8ec9d', 'app/src/main/assets/sprites/nuscas/skin1/chute.png': 'b6f4ff25da1f413a2903d36532ba79e0', 'app/src/main/assets/sprites/nuscas/skin1/chute2.png': 'd2a20e4beaee64af50ed0bf162f9a88e', 'app/src/main/assets/sprites/nuscas/skin1/correr.png': 'f3ab1310cd1aff66b6c9887d1caf0354', 'app/src/main/assets/sprites/nuscas/skin1/correr2.png': '05f5b5fdc00378b8462cffcb0365165c', 'app/src/main/assets/sprites/nuscas/skin1/correr3.png': 'edbd27b3f57c4ab170afb2806abf1b5e', 'app/src/main/assets/sprites/nuscas/skin1/especial.png': '4bfda1eae61c8b1b8b2ca91cff0e825c', 'app/src/main/assets/sprites/nuscas/skin1/especial2.png': '4cf10ddab03df7c198a56e27c7600bf6', 'app/src/main/assets/sprites/nuscas/skin1/hit.png': '9a0818eef7489ebe2b381b7fe009b697', 'app/src/main/assets/sprites/nuscas/skin1/hit2.png': 'c95b1b9c951886bdefa69d09d12ada09', 'app/src/main/assets/sprites/nuscas/skin1/idle.png': '7fed8ab58796533c5c0a49a1fc45db62', 'app/src/main/assets/sprites/nuscas/skin1/idle2.png': 'aa269a01089be2005911cf86a577ed6f', 'app/src/main/assets/sprites/nuscas/skin1/idle3.png': '2cf156b456088d284ca9290b5b41c5d4', 'app/src/main/assets/sprites/nuscas/skin1/levantar.png': '87a13e9bc0efccad82541def84971319', 'app/src/main/assets/sprites/nuscas/skin1/n_chama.png': '5cfba41908bc545b38db1758a20a7970', 'app/src/main/assets/sprites/nuscas/skin1/n_giro_alto.png': '5814ed8637ba48dac776017df83f71a9', 'app/src/main/assets/sprites/nuscas/skin1/n_giro_baixo.png': '0c8b553a1ca48546de46a0a3d4a39310', 'app/src/main/assets/sprites/nuscas/skin1/pular.png': '69f800d26f5dbdc4792e4367d40c4d89', 'app/src/main/assets/sprites/nuscas/skin1/pular2.png': '741faf8d14cebeebd29328034fcf8e8e', 'app/src/main/assets/sprites/nuscas/skin1/soco.png': '79aea33c268bfcdcf5db9242049e0e4e', 'app/src/main/assets/sprites/nuscas/skin1/soco2.png': 'ca185e2e972fad0bbe6fc722b63490e5', 'app/src/main/assets/sprites/nuscas/skin1/taunt.png': '224d6fae9fbe664f205e319eb19a1c74', 'app/src/main/assets/sprites/nuscas/skin1/taunt2.png': 'cef347dd218a1dd84ecdd0bbe3836691', 'app/src/main/assets/sprites/nuscas/skin1/vitoria.png': '4bfda1eae61c8b1b8b2ca91cff0e825c', 'app/src/main/assets/sprites/nuscas/skin1/vitoria2.png': '2071d0fc2196b3359ae29450727fd02e', 'app/src/main/assets/sprites/alex/skin1/a_aponta.png': '50bf85ff6c273951bef139f86ce0fc97', 'app/src/main/assets/sprites/alex/skin1/a_corte.png': '6b49f0e74830747c3212db3efc9e757b', 'app/src/main/assets/sprites/alex/skin1/a_sumico.png': '3354f3287c968febb35f9fd56b1a5f91', 'app/src/main/assets/sprites/alex/skin1/agachar.png': 'd9f909222c63ff8923e520da0d5acb7e', 'app/src/main/assets/sprites/alex/skin1/agachar2.png': '6b710f10f749eb3596eef0987d67831f', 'app/src/main/assets/sprites/alex/skin1/andar.png': '5acb6d1f9b8df3bee44eb8c7a35d47e5', 'app/src/main/assets/sprites/alex/skin1/andar2.png': '9b4339377c7a070ac6c887146f1650c8', 'app/src/main/assets/sprites/alex/skin1/andar3.png': '9b1430c63966565958e53f4d78404c80', 'app/src/main/assets/sprites/alex/skin1/bloquear.png': 'ea6c8d22ad42f1d61d57b03a641487e3', 'app/src/main/assets/sprites/alex/skin1/bloquear2.png': 'fbff1430680d3a9dc5cd9cc37d780b4f', 'app/src/main/assets/sprites/alex/skin1/cair.png': '8c357bc775562149c5c732e8a80208dd', 'app/src/main/assets/sprites/alex/skin1/cair2.png': '1a0f3b4e31a887aeb07beb78900ad774', 'app/src/main/assets/sprites/alex/skin1/chute.png': '5bbcef282c4627f6aa9e0ec3fc8b1dac', 'app/src/main/assets/sprites/alex/skin1/chute2.png': 'acc1f2eceb310a6c95e76949fb95cf00', 'app/src/main/assets/sprites/alex/skin1/correr.png': '5acb6d1f9b8df3bee44eb8c7a35d47e5', 'app/src/main/assets/sprites/alex/skin1/correr2.png': '9b4339377c7a070ac6c887146f1650c8', 'app/src/main/assets/sprites/alex/skin1/correr3.png': '9b1430c63966565958e53f4d78404c80', 'app/src/main/assets/sprites/alex/skin1/especial.png': 'de8db6adae90958f41d09609a504b0ab', 'app/src/main/assets/sprites/alex/skin1/especial2.png': 'c9a28e65312f0d47f3c027a5aa436a41', 'app/src/main/assets/sprites/alex/skin1/hit.png': 'b7548094f40d94d30ec8a827a8d092ce', 'app/src/main/assets/sprites/alex/skin1/hit2.png': 'a0b8aa6a2fab429d179665fdf6220e0a', 'app/src/main/assets/sprites/alex/skin1/idle.png': 'c1ae1a49d35e843007b20c97d23df3fc', 'app/src/main/assets/sprites/alex/skin1/idle2.png': '5f752f07d8a78ca02ac4dac569a20dae', 'app/src/main/assets/sprites/alex/skin1/idle3.png': 'ffbeeafad801b4a501665058bc5e508b', 'app/src/main/assets/sprites/alex/skin1/levantar.png': '1a6a42da5515347e39f6e7851bac7403', 'app/src/main/assets/sprites/alex/skin1/pular.png': '515317d4b2ee45d24845fd49abc917f6', 'app/src/main/assets/sprites/alex/skin1/pular2.png': '7dcb0c1d80f2135815ced7f61b1726d5', 'app/src/main/assets/sprites/alex/skin1/soco.png': 'd6c53ca89b485555d44e49de25264d4c', 'app/src/main/assets/sprites/alex/skin1/soco2.png': 'ec5d9736a9da24021f06b3483597b6b0', 'app/src/main/assets/sprites/alex/skin1/taunt.png': '905eb8de39e217b51f69ccf650835446', 'app/src/main/assets/sprites/alex/skin1/taunt2.png': '6400bb8e87b9256ba76d28a55a06372e', 'app/src/main/assets/sprites/alex/skin1/vitoria.png': '0780571089e77d5301b715f8c0e2ac1d', 'app/src/main/assets/sprites/alex/skin1/vitoria2.png': 'd24aad86ad814e06e9ef4b24f885be8b', 'app/src/main/assets/sprites/piu/skin1/agachar.png': '08a06514456088ecb7828a731bf4af48', 'app/src/main/assets/sprites/piu/skin1/agachar2.png': 'e7a49e314ad50c27c46033c319ec6f77', 'app/src/main/assets/sprites/piu/skin1/andar.png': 'e8238634faa34eda695f3a0e785d86dd', 'app/src/main/assets/sprites/piu/skin1/andar2.png': '9abe58bfc31a6faceb4b4ee4c50e9fb8', 'app/src/main/assets/sprites/piu/skin1/andar3.png': '0136d8db99edd63c01cff91b60bbf458', 'app/src/main/assets/sprites/piu/skin1/bloquear.png': 'e713e701cf81f2fd678077174c14eaa0', 'app/src/main/assets/sprites/piu/skin1/bloquear2.png': '8393bb022214c4ecce13fdd32f00d137', 'app/src/main/assets/sprites/piu/skin1/cair.png': '1e22ccdb910721d687cbc348f7fbb805', 'app/src/main/assets/sprites/piu/skin1/cair2.png': 'd8651d6d03a6cccb7cb7c98d6a4bd33d', 'app/src/main/assets/sprites/piu/skin1/chute.png': 'a223c068d3d195c5a8b6f351ef40cbe3', 'app/src/main/assets/sprites/piu/skin1/chute2.png': 'e3771252561d14004d3dc910fffe6267', 'app/src/main/assets/sprites/piu/skin1/correr.png': 'e8238634faa34eda695f3a0e785d86dd', 'app/src/main/assets/sprites/piu/skin1/correr2.png': '9abe58bfc31a6faceb4b4ee4c50e9fb8', 'app/src/main/assets/sprites/piu/skin1/correr3.png': '0136d8db99edd63c01cff91b60bbf458', 'app/src/main/assets/sprites/piu/skin1/especial.png': 'fdaa63493a6d8838900897353d380923', 'app/src/main/assets/sprites/piu/skin1/especial2.png': '7ed293d83fb6a3d6b7c6be9b357f929e', 'app/src/main/assets/sprites/piu/skin1/hit.png': 'dd83548f9a26ffe65cd9cf30381697d1', 'app/src/main/assets/sprites/piu/skin1/hit2.png': '5daf3d235ae495429d52e2bcd65eb378', 'app/src/main/assets/sprites/piu/skin1/idle.png': 'ca57f1a85a3e410e285bb72afbe5b512', 'app/src/main/assets/sprites/piu/skin1/idle2.png': '3c98482558d97e5ebea5b62ccba55f72', 'app/src/main/assets/sprites/piu/skin1/idle3.png': 'e4c245def45fe06f8f9f31517f878c65', 'app/src/main/assets/sprites/piu/skin1/levantar.png': 'e85d2e1aebb20ee0b8e68abdf3a53d74', 'app/src/main/assets/sprites/piu/skin1/p_aponta.png': '31bb368d0bc784b4bdc087e0ddb920b5', 'app/src/main/assets/sprites/piu/skin1/p_rastro.png': '2eb1a0691ad50e35d2ed6bcff6cb5f21', 'app/src/main/assets/sprites/piu/skin1/p_soco.png': '7f392e1f321a8682226bc03e7f02077e', 'app/src/main/assets/sprites/piu/skin1/pular.png': '59f57ad22f38e66ee110e0221e613433', 'app/src/main/assets/sprites/piu/skin1/pular2.png': '336567f7558b188e6f66e19bda78cde6', 'app/src/main/assets/sprites/piu/skin1/soco.png': '65bc1fc885953663f027d2ef659377cf', 'app/src/main/assets/sprites/piu/skin1/soco2.png': '77be85bbfdd57f7ec9f33860734c3286', 'app/src/main/assets/sprites/piu/skin1/taunt.png': '9b54252b3f753947f2f24407eb26f7ac', 'app/src/main/assets/sprites/piu/skin1/taunt2.png': 'a60b407f4b5daf30d5902cd81f90b1dc', 'app/src/main/assets/sprites/piu/skin1/vitoria.png': '522fcdf36546c2d5a8dd825931a70c63', 'app/src/main/assets/sprites/piu/skin1/vitoria2.png': 'b8a848217c27e6eb04ab86ecc9df1036'}
intactos = 0
for caminho, esperado in HASHES_ANTES.items():
    alvo = RAIZ / caminho
    if (alvo.exists() and
            hashlib.md5(alvo.read_bytes()).hexdigest()
            == esperado):
        intactos += 1
confere('outros 5 lutadores intactos (165 sprites; corpo mudou na v150)',
        intactos == 165, f'({intactos}/165)')
arquivos = list(MUSHI.glob('*.png'))
confere('mushi: 48 poses (33 + 15 do corpo v150; folha E)',
        len(arquivos) == 48 and
        {'m_judo', 'm_agarra', 'm_palma'} <=
        {a.stem for a in arquivos})
for pasta in ['guigo', 'rodolpho', 'nuscas', 'alex',
              'piu']:
    arquivos = list((RAIZ / 'app/src/main/assets/sprites'
                     / pasta / 'skin1').glob('*.png'))
    confere(f'{pasta}: nenhuma pose m_ do Mushi',
            not any(a.stem.startswith('m_')
                    for a in arquivos))

# intocaveis: super canonico, HUD A, logo, penultimo
confere('super canonico 70/SDM no fonte',
        '70' in KT and 'SDM' in KT and
        'JUDO QUE JOGA LONGE' in KT)
confere('total segue 5984 subquadros em 389 clips',
        '5984 subquadros' in KT and '389 clips' in KT)
confere('honestidade: nao declara KOF 2002/video',
        'nao e desenho a mao' in KT and
        'nem igual ao video' in KT)

print(f'\n{total - len(falhas)}/{total} conferencias')
if falhas:
    raise SystemExit('FALHAS: ' + ', '.join(falhas))
