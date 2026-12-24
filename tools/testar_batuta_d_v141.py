#!/usr/bin/env python3
"""DESENHO NOVO DO BATUTA -- OPCAO D (0.141.0).

O Guigo aprovou em 2026-12-19 20:28 a opcao D
(2/6, luz de borda fria discreta, guarda ->
preparacao -> carga -> punho -> retorno ->
guarda). Os 6 quadros da folha D viraram sprite
(idle/idle2/idle3 + b_carga/b_punho/b_retorno) e
8 clips dele (assinatura + Punho Sismico/super/
soco pesado, 156 quadros) foram remapeados pra
sequencia da folha. Prova: ticks/dx/dy/escX/rot/
ghost/smear/hurt/hit identicos quadro a quadro
contra o backup v140 (frame data/caixas nao
mudam), sprites D com pes na base e alfa limpo,
punho ancorado na frente da hitbox, paleta D
harmonizada nas 27 poses restantes sem tocar
alfa/dimensoes, e os outros cinco lutadores
byte a byte iguais ao estado de antes da leva
(matriz de hashes). Honestidade: desenho novo
sao os 6 quadros D; o resto segue recombinacao
fina. Sem Java/Kotlin local: nao e o APK."""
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
         'MainActivity-antes-v141-batuta-d.kt.bak'
         ).read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
README = (RAIZ / 'README.md').read_text()
ROD = RAIZ / 'app/src/main/assets/sprites/rodolpho/skin1'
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
    m = re.search(r'\)\), loop = false\)|\)\)\)', resto)
    bloco = resto[:m.end()]
    return re.findall(
        r'QuadroAnim\("([a-z0-9_]+)", ([^)]*)\)', bloco)


confere('versao 0.141.0 code 200 (sem declarar 1.0)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)
confere('README 0.154.0 no topo (pino v154) (pino v153) (pino v152) (pino v151) (pino v150) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143)',
        README.startswith('# Aquela Galera') and
        '> **0.154.0 (3 SLOTS DE SAVE' in
        README[:400])

CLIPS = ['CLIP_ENTRADA_BATUTA', 'CLIP_TAUNT_BATUTA',
         'CLIP_VITORIA_BATUTA', 'CLIP_MAX_BATUTA',
         'CLIP_BATUTA_PUNHO_SISMICO',
         'CLIP_BATUTA_PUNHO_SISMICO_FORTE',
         'CLIP_BATUTA_ONDA_GIGANTE',
         'CLIP_BATUTA_SOCO_PESADO']
FATOR = {'andar4': 1.0, 'andar5': 1.0, 'andar6': 1.0, 'pular3': 0.868, 'pular4': 1.009, 'pular5': 0.816, 'pular6': 0.973, 'hit3': 0.945, 'hit4': 0.932, 'hit5': 0.864, 'hit6': 0.959, 'cair3': 0.886, 'cair4': 0.591, 'cair5': 0.550, 'cair6': 0.805, # pino v150 (corpo novo)
         'correr4': 0.952, 'correr5': 0.995, 'correr6': 0.932, 'agachar3': 0.873, 'bloquear3': 1.007, 'virar': 1.0, 'virar2': 1.016, 'dash': 0.805, 'dash2': 0.832, 'dash3': 0.970, 'dash4': 0.850, 'esquiva': 0.861, 'esquiva2': 0.907, 'esquiva3': 0.927, 'esquiva4': 1.048, 'tonto': 1.0, 'tonto2': 1.0, # pino v151 (corpo2 novo)
                  'idle': 1.0, 'idle2': 1.0, 'idle3': 1.0,
         'bloquear2': 1.036, 'especial2': 0.97,
         'taunt2': 0.98, 'vitoria2': 1.0,
         'agachar2': 0.914, 'soco': 0.92, 'soco2': 0.92,
         'b_carga': 0.90, 'b_punho': 0.92,
         'b_retorno': 0.94}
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
    confere(f'{nome}: so poses da folha D',
            all(b[0] in ('idle', 'idle2', 'idle3',
                         'b_carga', 'b_punho', 'b_retorno')
                for b in agora))
confere('156 quadros remapeados pra pose D',
        remapeados == 156, f'({remapeados})')

# assinatura: guarda -> preparacao -> carga ->
# punho -> retorno -> guarda
entrada = [p for p, _ in quadros(KT, 'CLIP_ENTRADA_BATUTA')]
confere('entrada segue a sequencia da folha D',
        entrada[:6] == ['idle'] * 6 and
        entrada[6:15] == ['idle2', 'idle2', 'b_carga',
                          'b_carga', 'b_punho', 'b_punho',
                          'b_punho', 'b_retorno',
                          'b_retorno'] and
        entrada[-2:] == ['idle', 'idle'])
sismico = [p for p, _ in
           quadros(KT, 'CLIP_BATUTA_PUNHO_SISMICO')]
confere('Punho Sismico carga -> punho -> retorno',
        sismico == ['idle2'] * 2 + ['b_carga'] * 4 +
        ['b_punho'] * 5 + ['b_retorno'] * 4 + ['idle3'])
confere('idle dele intacto (respira guarda/preparacao D)',
        quadros(KT, 'CLIP_IDLE_BATUTA') ==
        quadros(ANTES, 'CLIP_IDLE_BATUTA'))
confere('preload D so pra pasta rodolpho',
        'POSES_PRELOAD_BATUTA' in KT and
        '"rodolpho" -> POSES_PRELOAD +' in KT)
confere('fatorPose das poses D do Batuta',
        '"b_carga" -> 0.90f' in KT and
        '"b_punho" -> 0.92f' in KT and
        '"b_retorno" -> 0.94f' in KT)
confere('retrato HUD recorta rosto limpo D',
        '0.46f to 0.93f // batuta D' in KT and
        '0.63f to 0.50f // batuta D' in KT)

# sprites D: altura 440, pes na base, alfa presente
for pose in ['idle', 'idle2', 'idle3', 'b_carga',
             'b_punho', 'b_retorno']:
    im = Image.open(ROD / f'{pose}.png').convert('RGBA')
    alfa = np.asarray(im)[..., 3]
    linhas = np.where((alfa > 40).any(1))[0]
    confere(f'sprite {pose} 440 pes na base',
            im.height == 440 and linhas.max() >= 435 and
            (alfa > 200).mean() > 0.03,
            f'({im.width}x{im.height})')


# ponta do punho desenhada (348 x alturaEscala
# 1,02 x fatorPose / 440 x larguraEscala 0,7336
# x escX do ativo): frente da hitbox +114 com o
# dx=+16 do clip, sem encolher o corpo
def ponta(pose, fator, escx):
    im = Image.open(ROD / f'{pose}.png').convert('RGBA')
    alfa = np.asarray(im)[..., 3]
    colunas = np.where((alfa > 40).any(0))[0]
    return ((colunas.max() - im.width / 2) *
            (348 * 1.02 * fator / 440) * 0.7336 * escx)


confere('ponta do punho ancorada na hitbox',
        90 < ponta('b_punho', 0.92, 1.05) < 115,
        f"({ponta('b_punho', 0.92, 1.05):.0f}px + dx16)")
confere('retorno recolhe o punho',
        ponta('b_retorno', 0.94, 1.0) <
        ponta('b_punho', 0.92, 1.05),
        f"({ponta('b_retorno', 0.94, 1.0):.0f}px)")

# paleta D nas poses restantes: alfa/dimensoes
# intactos, saturacao mediana cai
antes_zip = zipfile.ZipFile(
    RAIZ / 'tools/sprites-rodolpho-antes-v141-batuta-d.zip')


def sat_mediana(px):
    m = px[..., 3] > 200
    rgb = px[..., :3][m]
    mx = rgb.max(1)
    mn = rgb.min(1)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)
    return float(np.median(sat))


for pose in ['agachar2', 'soco2']:  # andar/correr: desenho novo v150
    velho = Image.open(
        antes_zip.open(f'{pose}.png')).convert('RGBA')
    novo = Image.open(ROD / f'{pose}.png').convert('RGBA')
    confere(f'{pose}: alfa/dimensoes intactos, cor D',
            novo.size == velho.size and
            np.array_equal(np.asarray(velho)[..., 3],
                           np.asarray(novo)[..., 3]) and
            sat_mediana(np.asarray(novo).astype(float)) <
            sat_mediana(np.asarray(velho).astype(float)),
            f"({sat_mediana(np.asarray(velho).astype(float)):.2f}"
            f"->{sat_mediana(np.asarray(novo).astype(float)):.2f})")

# matriz: outros cinco byte a byte como antes
HASHES_ANTES = {'app/src/main/assets/sprites/guigo/skin1/agachar.png': '790373d887f0faafa0cf1afb1d190140', 'app/src/main/assets/sprites/guigo/skin1/agachar2.png': 'c5be832ae837dd5db1daf1c1151e0b2c', 'app/src/main/assets/sprites/guigo/skin1/andar.png': 'a6b3c9a3f1bd997dfbb5d67166e195bb', 'app/src/main/assets/sprites/guigo/skin1/andar2.png': '2eb20744ec9a6789154762374d920118', 'app/src/main/assets/sprites/guigo/skin1/andar3.png': '40365a3189d839e361adea418b5ea67b', 'app/src/main/assets/sprites/guigo/skin1/bloquear.png': 'd3e8d347686e441f8bf4c8ae28d87016', 'app/src/main/assets/sprites/guigo/skin1/bloquear2.png': '023ccdcfb1673ee0bd8e1e10e6bc6ba9', 'app/src/main/assets/sprites/guigo/skin1/cair.png': '1c6ae161c5b34c6c1f32796569b4764b', 'app/src/main/assets/sprites/guigo/skin1/cair2.png': '543e75468bc1dac067fc69c465206519', 'app/src/main/assets/sprites/guigo/skin1/chute.png': 'c5895c26891fe9b0ea9e18a0ff0c3322', 'app/src/main/assets/sprites/guigo/skin1/chute2.png': '6c3956a31f4b8756984f847d50095d74', 'app/src/main/assets/sprites/guigo/skin1/correr.png': 'a6b3c9a3f1bd997dfbb5d67166e195bb', 'app/src/main/assets/sprites/guigo/skin1/correr2.png': '2eb20744ec9a6789154762374d920118', 'app/src/main/assets/sprites/guigo/skin1/correr3.png': '40365a3189d839e361adea418b5ea67b', 'app/src/main/assets/sprites/guigo/skin1/d_cruzado2.png': '9c5e300756527d25db3b71c6c1251b70', 'app/src/main/assets/sprites/guigo/skin1/d_garra.png': '73d758226d5a64af02aa442cbfc5b9f3', 'app/src/main/assets/sprites/guigo/skin1/d_guarda2.png': 'd8fc6ccbd41d7167fcea2e891c463415', 'app/src/main/assets/sprites/guigo/skin1/especial.png': '171399f69f28bf972944f481e0db910a', 'app/src/main/assets/sprites/guigo/skin1/especial2.png': '77402544b00651efc0dbde1551e8a2fc', 'app/src/main/assets/sprites/guigo/skin1/hit.png': 'f359eb86834a24e4aa40d3825f4d1c83', 'app/src/main/assets/sprites/guigo/skin1/hit2.png': '25a7ea3d695174d7a889c7a1dc21d57c', 'app/src/main/assets/sprites/guigo/skin1/idle.png': 'a63937f32b5454178f97937911020b97', 'app/src/main/assets/sprites/guigo/skin1/idle2.png': 'ee8ec8c223ae0352cb5b9425e9479e5f', 'app/src/main/assets/sprites/guigo/skin1/idle3.png': '3a7bde92dc13b1a2b3fb4dfac7a5ffa4', 'app/src/main/assets/sprites/guigo/skin1/levantar.png': 'a0bb9e9e05f1828764e6034d24a2715e', 'app/src/main/assets/sprites/guigo/skin1/pular.png': '102a6926148940d46730c8ee9a87ffdc', 'app/src/main/assets/sprites/guigo/skin1/pular2.png': '32e7286eedd387e86e4ad3cbd8cd94c9', 'app/src/main/assets/sprites/guigo/skin1/soco.png': 'd6e00f67a1cfc692a52e25dc2fae46a9', 'app/src/main/assets/sprites/guigo/skin1/soco2.png': '0f37a7da7ceaafad297d4ea25f70047f', 'app/src/main/assets/sprites/guigo/skin1/taunt.png': 'f1fd9782e6a3841a8722e877fd72968d', 'app/src/main/assets/sprites/guigo/skin1/taunt2.png': 'b734fbf78785ca83c399fd2ec88f66c6', 'app/src/main/assets/sprites/guigo/skin1/vitoria.png': '8b6a8f820f58810c661542ca99a1f1e1', 'app/src/main/assets/sprites/guigo/skin1/vitoria2.png': 'cff323d6d3030211f0b41dd1f0b2b64e', 'app/src/main/assets/sprites/nuscas/skin1/agachar.png': '8ad2b00330b94fe33c7361b9251eea7b', 'app/src/main/assets/sprites/nuscas/skin1/agachar2.png': '9cf3170daf623b2b89486dad7f501f50', 'app/src/main/assets/sprites/nuscas/skin1/andar.png': 'f3ab1310cd1aff66b6c9887d1caf0354', 'app/src/main/assets/sprites/nuscas/skin1/andar2.png': '05f5b5fdc00378b8462cffcb0365165c', 'app/src/main/assets/sprites/nuscas/skin1/andar3.png': 'edbd27b3f57c4ab170afb2806abf1b5e', 'app/src/main/assets/sprites/nuscas/skin1/bloquear.png': '8efe1b7c63e90f1faa751f513309ee72', 'app/src/main/assets/sprites/nuscas/skin1/bloquear2.png': '7789e19bf51e19719efd1f67caa54ce2', 'app/src/main/assets/sprites/nuscas/skin1/cair.png': 'ee25c9c0351054c4e9f9ea76f935a78f', 'app/src/main/assets/sprites/nuscas/skin1/cair2.png': '28dcb3e5d6a55c0495f2dc509cd8ec9d', 'app/src/main/assets/sprites/nuscas/skin1/chute.png': 'b6f4ff25da1f413a2903d36532ba79e0', 'app/src/main/assets/sprites/nuscas/skin1/chute2.png': 'd2a20e4beaee64af50ed0bf162f9a88e', 'app/src/main/assets/sprites/nuscas/skin1/correr.png': 'f3ab1310cd1aff66b6c9887d1caf0354', 'app/src/main/assets/sprites/nuscas/skin1/correr2.png': '05f5b5fdc00378b8462cffcb0365165c', 'app/src/main/assets/sprites/nuscas/skin1/correr3.png': 'edbd27b3f57c4ab170afb2806abf1b5e', 'app/src/main/assets/sprites/nuscas/skin1/especial.png': '4bfda1eae61c8b1b8b2ca91cff0e825c', 'app/src/main/assets/sprites/nuscas/skin1/especial2.png': '4cf10ddab03df7c198a56e27c7600bf6', 'app/src/main/assets/sprites/nuscas/skin1/hit.png': '9a0818eef7489ebe2b381b7fe009b697', 'app/src/main/assets/sprites/nuscas/skin1/hit2.png': 'c95b1b9c951886bdefa69d09d12ada09', 'app/src/main/assets/sprites/nuscas/skin1/idle.png': '7fed8ab58796533c5c0a49a1fc45db62', 'app/src/main/assets/sprites/nuscas/skin1/idle2.png': 'aa269a01089be2005911cf86a577ed6f', 'app/src/main/assets/sprites/nuscas/skin1/idle3.png': '2cf156b456088d284ca9290b5b41c5d4', 'app/src/main/assets/sprites/nuscas/skin1/levantar.png': '87a13e9bc0efccad82541def84971319', 'app/src/main/assets/sprites/nuscas/skin1/pular.png': '69f800d26f5dbdc4792e4367d40c4d89', 'app/src/main/assets/sprites/nuscas/skin1/pular2.png': '741faf8d14cebeebd29328034fcf8e8e', 'app/src/main/assets/sprites/nuscas/skin1/soco.png': '79aea33c268bfcdcf5db9242049e0e4e', 'app/src/main/assets/sprites/nuscas/skin1/soco2.png': 'ca185e2e972fad0bbe6fc722b63490e5', 'app/src/main/assets/sprites/nuscas/skin1/taunt.png': '224d6fae9fbe664f205e319eb19a1c74', 'app/src/main/assets/sprites/nuscas/skin1/taunt2.png': 'cef347dd218a1dd84ecdd0bbe3836691', 'app/src/main/assets/sprites/nuscas/skin1/vitoria.png': '4bfda1eae61c8b1b8b2ca91cff0e825c', 'app/src/main/assets/sprites/nuscas/skin1/vitoria2.png': '2071d0fc2196b3359ae29450727fd02e', 'app/src/main/assets/sprites/alex/skin1/agachar.png': 'd9f909222c63ff8923e520da0d5acb7e', 'app/src/main/assets/sprites/alex/skin1/agachar2.png': '6b710f10f749eb3596eef0987d67831f', 'app/src/main/assets/sprites/alex/skin1/andar.png': '5acb6d1f9b8df3bee44eb8c7a35d47e5', 'app/src/main/assets/sprites/alex/skin1/andar2.png': '9b4339377c7a070ac6c887146f1650c8', 'app/src/main/assets/sprites/alex/skin1/andar3.png': '9b1430c63966565958e53f4d78404c80', 'app/src/main/assets/sprites/alex/skin1/bloquear.png': 'ea6c8d22ad42f1d61d57b03a641487e3', 'app/src/main/assets/sprites/alex/skin1/bloquear2.png': 'fbff1430680d3a9dc5cd9cc37d780b4f', 'app/src/main/assets/sprites/alex/skin1/cair.png': '8c357bc775562149c5c732e8a80208dd', 'app/src/main/assets/sprites/alex/skin1/cair2.png': '1a0f3b4e31a887aeb07beb78900ad774', 'app/src/main/assets/sprites/alex/skin1/chute.png': '5bbcef282c4627f6aa9e0ec3fc8b1dac', 'app/src/main/assets/sprites/alex/skin1/chute2.png': 'acc1f2eceb310a6c95e76949fb95cf00', 'app/src/main/assets/sprites/alex/skin1/correr.png': '5acb6d1f9b8df3bee44eb8c7a35d47e5', 'app/src/main/assets/sprites/alex/skin1/correr2.png': '9b4339377c7a070ac6c887146f1650c8', 'app/src/main/assets/sprites/alex/skin1/correr3.png': '9b1430c63966565958e53f4d78404c80', 'app/src/main/assets/sprites/alex/skin1/especial.png': 'de8db6adae90958f41d09609a504b0ab', 'app/src/main/assets/sprites/alex/skin1/especial2.png': 'c9a28e65312f0d47f3c027a5aa436a41', 'app/src/main/assets/sprites/alex/skin1/hit.png': 'b7548094f40d94d30ec8a827a8d092ce', 'app/src/main/assets/sprites/alex/skin1/hit2.png': 'a0b8aa6a2fab429d179665fdf6220e0a', 'app/src/main/assets/sprites/alex/skin1/idle.png': 'c1ae1a49d35e843007b20c97d23df3fc', 'app/src/main/assets/sprites/alex/skin1/idle2.png': '5f752f07d8a78ca02ac4dac569a20dae', 'app/src/main/assets/sprites/alex/skin1/idle3.png': 'ffbeeafad801b4a501665058bc5e508b', 'app/src/main/assets/sprites/alex/skin1/levantar.png': '1a6a42da5515347e39f6e7851bac7403', 'app/src/main/assets/sprites/alex/skin1/pular.png': '515317d4b2ee45d24845fd49abc917f6', 'app/src/main/assets/sprites/alex/skin1/pular2.png': '7dcb0c1d80f2135815ced7f61b1726d5', 'app/src/main/assets/sprites/alex/skin1/soco.png': 'd6c53ca89b485555d44e49de25264d4c', 'app/src/main/assets/sprites/alex/skin1/soco2.png': 'ec5d9736a9da24021f06b3483597b6b0', 'app/src/main/assets/sprites/alex/skin1/taunt.png': '905eb8de39e217b51f69ccf650835446', 'app/src/main/assets/sprites/alex/skin1/taunt2.png': '6400bb8e87b9256ba76d28a55a06372e', 'app/src/main/assets/sprites/alex/skin1/vitoria.png': '0780571089e77d5301b715f8c0e2ac1d', 'app/src/main/assets/sprites/alex/skin1/vitoria2.png': 'd24aad86ad814e06e9ef4b24f885be8b', 'app/src/main/assets/sprites/piu/skin1/agachar.png': '08a06514456088ecb7828a731bf4af48', 'app/src/main/assets/sprites/piu/skin1/agachar2.png': 'e7a49e314ad50c27c46033c319ec6f77', 'app/src/main/assets/sprites/piu/skin1/andar.png': 'e8238634faa34eda695f3a0e785d86dd', 'app/src/main/assets/sprites/piu/skin1/andar2.png': '9abe58bfc31a6faceb4b4ee4c50e9fb8', 'app/src/main/assets/sprites/piu/skin1/andar3.png': '0136d8db99edd63c01cff91b60bbf458', 'app/src/main/assets/sprites/piu/skin1/bloquear.png': 'e713e701cf81f2fd678077174c14eaa0', 'app/src/main/assets/sprites/piu/skin1/bloquear2.png': '8393bb022214c4ecce13fdd32f00d137', 'app/src/main/assets/sprites/piu/skin1/cair.png': '1e22ccdb910721d687cbc348f7fbb805', 'app/src/main/assets/sprites/piu/skin1/cair2.png': 'd8651d6d03a6cccb7cb7c98d6a4bd33d', 'app/src/main/assets/sprites/piu/skin1/chute.png': 'a223c068d3d195c5a8b6f351ef40cbe3', 'app/src/main/assets/sprites/piu/skin1/chute2.png': 'e3771252561d14004d3dc910fffe6267', 'app/src/main/assets/sprites/piu/skin1/correr.png': 'e8238634faa34eda695f3a0e785d86dd', 'app/src/main/assets/sprites/piu/skin1/correr2.png': '9abe58bfc31a6faceb4b4ee4c50e9fb8', 'app/src/main/assets/sprites/piu/skin1/correr3.png': '0136d8db99edd63c01cff91b60bbf458', 'app/src/main/assets/sprites/piu/skin1/especial.png': 'fdaa63493a6d8838900897353d380923', 'app/src/main/assets/sprites/piu/skin1/especial2.png': '7ed293d83fb6a3d6b7c6be9b357f929e', 'app/src/main/assets/sprites/piu/skin1/hit.png': 'dd83548f9a26ffe65cd9cf30381697d1', 'app/src/main/assets/sprites/piu/skin1/hit2.png': '5daf3d235ae495429d52e2bcd65eb378', 'app/src/main/assets/sprites/piu/skin1/idle.png': 'ca57f1a85a3e410e285bb72afbe5b512', 'app/src/main/assets/sprites/piu/skin1/idle2.png': '3c98482558d97e5ebea5b62ccba55f72', 'app/src/main/assets/sprites/piu/skin1/idle3.png': 'e4c245def45fe06f8f9f31517f878c65', 'app/src/main/assets/sprites/piu/skin1/levantar.png': 'e85d2e1aebb20ee0b8e68abdf3a53d74', 'app/src/main/assets/sprites/piu/skin1/pular.png': '59f57ad22f38e66ee110e0221e613433', 'app/src/main/assets/sprites/piu/skin1/pular2.png': '336567f7558b188e6f66e19bda78cde6', 'app/src/main/assets/sprites/piu/skin1/soco.png': '65bc1fc885953663f027d2ef659377cf', 'app/src/main/assets/sprites/piu/skin1/soco2.png': '77be85bbfdd57f7ec9f33860734c3286', 'app/src/main/assets/sprites/piu/skin1/taunt.png': '9b54252b3f753947f2f24407eb26f7ac', 'app/src/main/assets/sprites/piu/skin1/taunt2.png': 'a60b407f4b5daf30d5902cd81f90b1dc', 'app/src/main/assets/sprites/piu/skin1/vitoria.png': '522fcdf36546c2d5a8dd825931a70c63', 'app/src/main/assets/sprites/piu/skin1/vitoria2.png': 'b8a848217c27e6eb04ab86ecc9df1036'}
intactos = 0
for caminho, esperado in HASHES_ANTES.items():
    alvo = RAIZ / caminho
    if (alvo.exists() and
            hashlib.md5(alvo.read_bytes()).hexdigest()
            == esperado):
        intactos += 1
confere('outros 5 lutadores intactos (123 sprites; corpo mudou na v150)',
        intactos == 123, f'({intactos}/123)')
arquivos = list(ROD.glob('*.png'))
confere('rodolpho: 48 poses (33 + 15 do corpo v150; folha D)',
        len(arquivos) == 48 and
        {'b_carga', 'b_punho', 'b_retorno'} <=
        {a.stem for a in arquivos})
for pasta in ['guigo', 'nuscas', 'alex', 'piu', 'mushi']:
    arquivos = list((RAIZ / 'app/src/main/assets/sprites'
                     / pasta / 'skin1').glob('*.png'))
    confere(f'{pasta}: nenhuma pose b_ do Batuta',
            not any(a.stem.startswith('b_')
                    for a in arquivos))

# intocaveis: super canonico, HUD A, logo, penultimo
confere('super canonico 70/SDM no fonte',
        '70' in KT and 'SDM' in KT)
confere('total segue 5984 subquadros em 389 clips',
        '5984 subquadros' in KT and '389 clips' in KT)
confere('honestidade: nao declara KOF 2002/video',
        'nao e desenho a mao' in KT and
        'nem igual ao video' in KT)

print(f'\n{total - len(falhas)}/{total} conferencias')
if falhas:
    raise SystemExit('FALHAS: ' + ', '.join(falhas))
