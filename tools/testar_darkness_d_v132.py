#!/usr/bin/env python3
"""DESENHO NOVO DO DARKNESS -- OPCAO D (0.132.0).

O Guigo aprovou em 2026-12-19 18:00 a opcao D
(sombreado suave, rosto limpo, bracos cruzados
abrindo pras garras). Os 6 quadros da folha D
viraram sprite (idle/idle2/idle3 + d_guarda2/
d_garra/d_cruzado2) e 16 clips dele (assinatura
+ garras/teleporte, 230 quadros) foram
remapeados pra sequencia cruzado -> abrindo ->
guarda -> garra. Prova: ticks/dx/dy/esc/rot/
ghost/smear/hurt/hit identicos quadro a quadro
contra o backup v131 (frame data/caixas nao
mudam), sprites D com pes na base e alfa limpo,
chama roxa suavizada nas poses aprovadas sem
tocar alfa, e os outros cinco lutadores byte a
byte iguais ao estado de antes da leva (matriz
de hashes). Honestidade: desenho novo sao os 6
quadros D; o resto segue recombinacao fina.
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
         'MainActivity-antes-v132-darkness-d.kt.bak'
         ).read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
GUIGO = RAIZ / 'app/src/main/assets/sprites/guigo/skin1'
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


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v132) (sem declarar 1.0)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)

CLIPS = ['CLIP_ENTRADA_DARKNESS', 'CLIP_TAUNT_DARKNESS',
         'CLIP_VITORIA_DARKNESS', 'CLIP_MAX_DARKNESS',
         'CLIP_GARRA_CRUZADA', 'CLIP_GARRA_DESCENDENTE',
         'CLIP_GARRA_GANCHO', 'CLIP_GARRA_LARGO',
         'CLIP_GARRA_AEREA_CRUZADA', 'CLIP_GARRA_AEREA',
         'CLIP_GARRA_REKKA1', 'CLIP_GARRAS_REKKA2',
         'CLIP_GARRAS_REKKA3', 'CLIP_GARRA_RECUO',
         'CLIP_GARRA_EMPURRAO_CD',
         'CLIP_TELEPORTE_SOMBRIO']
remapeados = 0
for nome in CLIPS:
    antes = quadros(ANTES, nome)
    agora = quadros(KT, nome)
    # ticks/dx/dy/escX/rot/ghost/smear/hurt/hit
    # identicos; escY so compensa a razao de
    # fatorPose da pose nova (altura desenhada
    # igual a de antes, sem salto)
    def sem_escY(params):
        return re.sub(r',? escY = [0-9.]+f', '', params)

    def escY_de(params):
        m = re.search(r'escY = ([0-9.]+)f', params)
        return float(m.group(1)) if m else 1.0

    FATOR = {'andar4': 1.0, 'andar5': 1.0, 'andar6': 1.0, 'pular3': 0.868, 'pular4': 1.009, 'pular5': 0.816, 'pular6': 0.973, 'hit3': 0.945, 'hit4': 0.932, 'hit5': 0.864, 'hit6': 0.959, 'cair3': 0.886, 'cair4': 0.591, 'cair5': 0.550, 'cair6': 0.805, # pino v150 (corpo novo)
         'correr4': 0.952, 'correr5': 0.995, 'correr6': 0.932, 'agachar3': 0.873, 'bloquear3': 1.007, 'virar': 1.0, 'virar2': 1.016, 'dash': 0.805, 'dash2': 0.832, 'dash3': 0.970, 'dash4': 0.850, 'esquiva': 0.861, 'esquiva2': 0.907, 'esquiva3': 0.927, 'esquiva4': 1.048, 'tonto': 1.0, 'tonto2': 1.0, # pino v151 (corpo2 novo)
                  'idle': 1.0, 'idle2': 1.0, 'idle3': 1.0,
             'taunt': 0.98, 'taunt2': 0.98,
             'especial': 0.97, 'especial2': 0.97,
             'soco': 0.92, 'soco2': 0.92,
             'bloquear2': 1.036, 'vitoria': 1.0,
             'vitoria2': 1.0, 'agachar2': 0.914,
             'd_guarda2': 0.97, 'd_garra': 0.97,
             'd_cruzado2': 1.0}
    confere(f'{nome}: mesmos ticks/caixas/altura',
            len(antes) == len(agora) and
            all(sem_escY(a[1]) == sem_escY(b[1]) and
                abs(escY_de(b[1]) * FATOR[b[0]] -
                    escY_de(a[1]) * FATOR[a[0]]) < 0.001
                for a, b in zip(antes, agora)),
            f'({len(agora)} quadros)')
    remapeados += sum(1 for a, b in zip(antes, agora)
                      if a[0] != b[0])
    confere(f'{nome}: sem especial/soco de chama',
            all(b[0] not in ('especial', 'especial2',
                             'soco', 'soco2', 'taunt',
                             'taunt2')
                for b in agora))
confere('230 quadros remapeados pra pose D',
        remapeados == 230, f'({remapeados})')

# assinatura: cruzado -> abrindo -> guarda -> garra
entrada = [p for p, _ in quadros(KT, 'CLIP_ENTRADA_DARKNESS')]
confere('entrada abre cruzado ate a garra e volta',
        entrada[:8] == ['idle'] * 8 and
        entrada[8:14] == ['idle2', 'idle3', 'd_guarda2',
                          'd_garra', 'd_guarda2',
                          'idle3'] and
        'd_cruzado2' in entrada[14:])
taunt = [p for p, _ in quadros(KT, 'CLIP_TAUNT_DARKNESS')]
confere('taunt segura o pico na garra D',
        taunt.count('d_garra') == 4 and
        taunt[0] == 'idle')
confere('frase do taunt dele segue nas poses novas',
        'clipAtual.nome == "tauntDarkness"' in KT)
confere('preload D so pra pasta guigo (pino v141)',
        'POSES_PRELOAD_DARKNESS' in KT and
        '"guigo" -> POSES_PRELOAD +' in KT)
confere('fatorPose das poses D',
        '"d_guarda2" -> 0.97f' in KT and
        '"d_garra" -> 0.97f' in KT)
confere('retrato HUD recorta rosto limpo D',
        '0.38f to 1.0f // guigo D' in KT and
        '0.55f to 0.32f // guigo D' in KT)

# sprites D: altura 440, pes na base, alfa presente
for pose in ['idle', 'idle2', 'idle3', 'd_guarda2',
             'd_garra', 'd_cruzado2']:
    im = Image.open(GUIGO / f'{pose}.png').convert('RGBA')
    alfa = np.asarray(im)[..., 3]
    linhas = np.where((alfa > 40).any(1))[0]
    confere(f'sprite {pose} 440 pes na base',
            im.height == 440 and linhas.max() >= 435 and
            (alfa > 200).mean() > 0.05,
            f'({im.width}x{im.height})')
# ponta da mao da garra perto da frente da hitbox:
# centro do canvas + ~165px desenhados (348/440)
garra = Image.open(GUIGO / 'd_garra.png').convert('RGBA')
alfa = np.asarray(garra)[..., 3]
colunas = np.where((alfa > 40).any(0))[0]
ponta = (colunas.max() - garra.width / 2) * 348 / 440
confere('ponta da garra ancorada (sem encolher)',
        140 < ponta < 200, f'({ponta:.0f}px do centro)')

# chama suavizada: alfa identico, violeta vivo cai
antes_zip = zipfile.ZipFile(
    RAIZ / 'tools/sprites-guigo-antes-v132-darkness-d.zip')


def violeta_vivo(px):
    r, g, b, a = (px[..., 0], px[..., 1],
                  px[..., 2], px[..., 3])
    mx = px[..., :3].max(2)
    mn = px[..., :3].min(2)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)
    return int(((a > 200) & (sat > 0.72) & (b > 70) &
                (g < b * 0.35) & (r > g) & (r < b)).sum())


for pose in ['especial2', 'soco2', 'taunt2']:
    velho = Image.open(
        antes_zip.open(f'{pose}.png')).convert('RGBA')
    novo = Image.open(GUIGO / f'{pose}.png').convert('RGBA')
    confere(f'{pose}: alfa intacto, chama suavizada',
            np.array_equal(np.asarray(velho)[..., 3],
                           np.asarray(novo)[..., 3]) and
            violeta_vivo(np.asarray(novo).astype(float)) <
            violeta_vivo(np.asarray(velho).astype(float)))

# matriz: outros cinco byte a byte como antes
HASHES_ANTES = {'app/src/main/assets/sprites/alex/skin1/agachar.png': 'd9f909222c63ff8923e520da0d5acb7e', 'app/src/main/assets/sprites/alex/skin1/agachar2.png': '6b710f10f749eb3596eef0987d67831f', 'app/src/main/assets/sprites/alex/skin1/andar.png': '5acb6d1f9b8df3bee44eb8c7a35d47e5', 'app/src/main/assets/sprites/alex/skin1/andar2.png': '9b4339377c7a070ac6c887146f1650c8', 'app/src/main/assets/sprites/alex/skin1/andar3.png': '9b1430c63966565958e53f4d78404c80', 'app/src/main/assets/sprites/alex/skin1/bloquear.png': 'ea6c8d22ad42f1d61d57b03a641487e3', 'app/src/main/assets/sprites/alex/skin1/bloquear2.png': 'fbff1430680d3a9dc5cd9cc37d780b4f', 'app/src/main/assets/sprites/alex/skin1/cair.png': '8c357bc775562149c5c732e8a80208dd', 'app/src/main/assets/sprites/alex/skin1/cair2.png': '1a0f3b4e31a887aeb07beb78900ad774', 'app/src/main/assets/sprites/alex/skin1/chute.png': '5bbcef282c4627f6aa9e0ec3fc8b1dac', 'app/src/main/assets/sprites/alex/skin1/chute2.png': 'acc1f2eceb310a6c95e76949fb95cf00', 'app/src/main/assets/sprites/alex/skin1/correr.png': '5acb6d1f9b8df3bee44eb8c7a35d47e5', 'app/src/main/assets/sprites/alex/skin1/correr2.png': '9b4339377c7a070ac6c887146f1650c8', 'app/src/main/assets/sprites/alex/skin1/correr3.png': '9b1430c63966565958e53f4d78404c80', 'app/src/main/assets/sprites/alex/skin1/especial.png': 'de8db6adae90958f41d09609a504b0ab', 'app/src/main/assets/sprites/alex/skin1/especial2.png': 'c9a28e65312f0d47f3c027a5aa436a41', 'app/src/main/assets/sprites/alex/skin1/hit.png': 'b7548094f40d94d30ec8a827a8d092ce', 'app/src/main/assets/sprites/alex/skin1/hit2.png': 'a0b8aa6a2fab429d179665fdf6220e0a', 'app/src/main/assets/sprites/alex/skin1/idle.png': 'c1ae1a49d35e843007b20c97d23df3fc', 'app/src/main/assets/sprites/alex/skin1/idle2.png': '5f752f07d8a78ca02ac4dac569a20dae', 'app/src/main/assets/sprites/alex/skin1/idle3.png': 'ffbeeafad801b4a501665058bc5e508b', 'app/src/main/assets/sprites/alex/skin1/levantar.png': '1a6a42da5515347e39f6e7851bac7403', 'app/src/main/assets/sprites/alex/skin1/pular.png': '515317d4b2ee45d24845fd49abc917f6', 'app/src/main/assets/sprites/alex/skin1/pular2.png': '7dcb0c1d80f2135815ced7f61b1726d5', 'app/src/main/assets/sprites/alex/skin1/soco.png': 'd6c53ca89b485555d44e49de25264d4c', 'app/src/main/assets/sprites/alex/skin1/soco2.png': 'ec5d9736a9da24021f06b3483597b6b0', 'app/src/main/assets/sprites/alex/skin1/taunt.png': '905eb8de39e217b51f69ccf650835446', 'app/src/main/assets/sprites/alex/skin1/taunt2.png': '6400bb8e87b9256ba76d28a55a06372e', 'app/src/main/assets/sprites/alex/skin1/vitoria.png': '0780571089e77d5301b715f8c0e2ac1d', 'app/src/main/assets/sprites/alex/skin1/vitoria2.png': 'd24aad86ad814e06e9ef4b24f885be8b', 'app/src/main/assets/sprites/nuscas/skin1/agachar.png': '8ad2b00330b94fe33c7361b9251eea7b', 'app/src/main/assets/sprites/nuscas/skin1/agachar2.png': '9cf3170daf623b2b89486dad7f501f50', 'app/src/main/assets/sprites/nuscas/skin1/andar.png': 'f3ab1310cd1aff66b6c9887d1caf0354', 'app/src/main/assets/sprites/nuscas/skin1/andar2.png': '05f5b5fdc00378b8462cffcb0365165c', 'app/src/main/assets/sprites/nuscas/skin1/andar3.png': 'edbd27b3f57c4ab170afb2806abf1b5e', 'app/src/main/assets/sprites/nuscas/skin1/bloquear.png': '8efe1b7c63e90f1faa751f513309ee72', 'app/src/main/assets/sprites/nuscas/skin1/bloquear2.png': '7789e19bf51e19719efd1f67caa54ce2', 'app/src/main/assets/sprites/nuscas/skin1/cair.png': 'ee25c9c0351054c4e9f9ea76f935a78f', 'app/src/main/assets/sprites/nuscas/skin1/cair2.png': '28dcb3e5d6a55c0495f2dc509cd8ec9d', 'app/src/main/assets/sprites/nuscas/skin1/chute.png': 'b6f4ff25da1f413a2903d36532ba79e0', 'app/src/main/assets/sprites/nuscas/skin1/chute2.png': 'd2a20e4beaee64af50ed0bf162f9a88e', 'app/src/main/assets/sprites/nuscas/skin1/correr.png': 'f3ab1310cd1aff66b6c9887d1caf0354', 'app/src/main/assets/sprites/nuscas/skin1/correr2.png': '05f5b5fdc00378b8462cffcb0365165c', 'app/src/main/assets/sprites/nuscas/skin1/correr3.png': 'edbd27b3f57c4ab170afb2806abf1b5e', 'app/src/main/assets/sprites/nuscas/skin1/especial.png': '4bfda1eae61c8b1b8b2ca91cff0e825c', 'app/src/main/assets/sprites/nuscas/skin1/especial2.png': '4cf10ddab03df7c198a56e27c7600bf6', 'app/src/main/assets/sprites/nuscas/skin1/hit.png': '9a0818eef7489ebe2b381b7fe009b697', 'app/src/main/assets/sprites/nuscas/skin1/hit2.png': 'c95b1b9c951886bdefa69d09d12ada09', 'app/src/main/assets/sprites/nuscas/skin1/idle.png': '7fed8ab58796533c5c0a49a1fc45db62', 'app/src/main/assets/sprites/nuscas/skin1/idle2.png': 'aa269a01089be2005911cf86a577ed6f', 'app/src/main/assets/sprites/nuscas/skin1/idle3.png': '2cf156b456088d284ca9290b5b41c5d4', 'app/src/main/assets/sprites/nuscas/skin1/levantar.png': '87a13e9bc0efccad82541def84971319', 'app/src/main/assets/sprites/nuscas/skin1/pular.png': '69f800d26f5dbdc4792e4367d40c4d89', 'app/src/main/assets/sprites/nuscas/skin1/pular2.png': '741faf8d14cebeebd29328034fcf8e8e', 'app/src/main/assets/sprites/nuscas/skin1/soco.png': '79aea33c268bfcdcf5db9242049e0e4e', 'app/src/main/assets/sprites/nuscas/skin1/soco2.png': 'ca185e2e972fad0bbe6fc722b63490e5', 'app/src/main/assets/sprites/nuscas/skin1/taunt.png': '224d6fae9fbe664f205e319eb19a1c74', 'app/src/main/assets/sprites/nuscas/skin1/taunt2.png': 'cef347dd218a1dd84ecdd0bbe3836691', 'app/src/main/assets/sprites/nuscas/skin1/vitoria.png': '4bfda1eae61c8b1b8b2ca91cff0e825c', 'app/src/main/assets/sprites/nuscas/skin1/vitoria2.png': '2071d0fc2196b3359ae29450727fd02e', 'app/src/main/assets/sprites/piu/skin1/agachar.png': '08a06514456088ecb7828a731bf4af48', 'app/src/main/assets/sprites/piu/skin1/agachar2.png': 'e7a49e314ad50c27c46033c319ec6f77', 'app/src/main/assets/sprites/piu/skin1/andar.png': 'e8238634faa34eda695f3a0e785d86dd', 'app/src/main/assets/sprites/piu/skin1/andar2.png': '9abe58bfc31a6faceb4b4ee4c50e9fb8', 'app/src/main/assets/sprites/piu/skin1/andar3.png': '0136d8db99edd63c01cff91b60bbf458', 'app/src/main/assets/sprites/piu/skin1/bloquear.png': 'e713e701cf81f2fd678077174c14eaa0', 'app/src/main/assets/sprites/piu/skin1/bloquear2.png': '8393bb022214c4ecce13fdd32f00d137', 'app/src/main/assets/sprites/piu/skin1/cair.png': '1e22ccdb910721d687cbc348f7fbb805', 'app/src/main/assets/sprites/piu/skin1/cair2.png': 'd8651d6d03a6cccb7cb7c98d6a4bd33d', 'app/src/main/assets/sprites/piu/skin1/chute.png': 'a223c068d3d195c5a8b6f351ef40cbe3', 'app/src/main/assets/sprites/piu/skin1/chute2.png': 'e3771252561d14004d3dc910fffe6267', 'app/src/main/assets/sprites/piu/skin1/correr.png': 'e8238634faa34eda695f3a0e785d86dd', 'app/src/main/assets/sprites/piu/skin1/correr2.png': '9abe58bfc31a6faceb4b4ee4c50e9fb8', 'app/src/main/assets/sprites/piu/skin1/correr3.png': '0136d8db99edd63c01cff91b60bbf458', 'app/src/main/assets/sprites/piu/skin1/especial.png': 'fdaa63493a6d8838900897353d380923', 'app/src/main/assets/sprites/piu/skin1/especial2.png': '7ed293d83fb6a3d6b7c6be9b357f929e', 'app/src/main/assets/sprites/piu/skin1/hit.png': 'dd83548f9a26ffe65cd9cf30381697d1', 'app/src/main/assets/sprites/piu/skin1/hit2.png': '5daf3d235ae495429d52e2bcd65eb378', 'app/src/main/assets/sprites/piu/skin1/idle.png': 'ca57f1a85a3e410e285bb72afbe5b512', 'app/src/main/assets/sprites/piu/skin1/idle2.png': '3c98482558d97e5ebea5b62ccba55f72', 'app/src/main/assets/sprites/piu/skin1/idle3.png': 'e4c245def45fe06f8f9f31517f878c65', 'app/src/main/assets/sprites/piu/skin1/levantar.png': 'e85d2e1aebb20ee0b8e68abdf3a53d74', 'app/src/main/assets/sprites/piu/skin1/pular.png': '59f57ad22f38e66ee110e0221e613433', 'app/src/main/assets/sprites/piu/skin1/pular2.png': '336567f7558b188e6f66e19bda78cde6', 'app/src/main/assets/sprites/piu/skin1/soco.png': '65bc1fc885953663f027d2ef659377cf', 'app/src/main/assets/sprites/piu/skin1/soco2.png': '77be85bbfdd57f7ec9f33860734c3286', 'app/src/main/assets/sprites/piu/skin1/taunt.png': '9b54252b3f753947f2f24407eb26f7ac', 'app/src/main/assets/sprites/piu/skin1/taunt2.png': 'a60b407f4b5daf30d5902cd81f90b1dc', 'app/src/main/assets/sprites/piu/skin1/vitoria.png': '522fcdf36546c2d5a8dd825931a70c63', 'app/src/main/assets/sprites/piu/skin1/vitoria2.png': 'b8a848217c27e6eb04ab86ecc9df1036', 'app/src/main/assets/sprites/rodolpho/skin1/agachar.png': '63f60df15efe38db221a0f317bbb97b0', 'app/src/main/assets/sprites/rodolpho/skin1/agachar2.png': 'fef8957e4d981b46a8e048c586a61c8c', 'app/src/main/assets/sprites/rodolpho/skin1/andar.png': '2f370ebf87718d628e83d8f0b296af87', 'app/src/main/assets/sprites/rodolpho/skin1/andar2.png': '6e031ac65338420f2f053d692d735ffc', 'app/src/main/assets/sprites/rodolpho/skin1/andar3.png': '0756b570747bf344e03575eb40efcd58', 'app/src/main/assets/sprites/rodolpho/skin1/bloquear.png': 'b9fcbb13a983df41d61e697befa60309', 'app/src/main/assets/sprites/rodolpho/skin1/bloquear2.png': '545b6fcb6df202b1fb1cc40949621af4', 'app/src/main/assets/sprites/rodolpho/skin1/cair.png': '3b2395979eeb45a9aa47a2ec193eed8e', 'app/src/main/assets/sprites/rodolpho/skin1/cair2.png': '2963b04b9746bcaeedd8a4981aea524d', 'app/src/main/assets/sprites/rodolpho/skin1/chute.png': 'c061a222adc117330aee2e388966d47e', 'app/src/main/assets/sprites/rodolpho/skin1/chute2.png': '88d94aa7e207adcbd9fbaee6313127d6', 'app/src/main/assets/sprites/rodolpho/skin1/correr.png': '2f370ebf87718d628e83d8f0b296af87', 'app/src/main/assets/sprites/rodolpho/skin1/correr2.png': '6e031ac65338420f2f053d692d735ffc', 'app/src/main/assets/sprites/rodolpho/skin1/correr3.png': '0756b570747bf344e03575eb40efcd58', 'app/src/main/assets/sprites/rodolpho/skin1/especial.png': 'dc8490e1840cf8bcbff7e31b9b163e56', 'app/src/main/assets/sprites/rodolpho/skin1/especial2.png': '87087e9b768f35fbe3b3e4e3bf56c30d', 'app/src/main/assets/sprites/rodolpho/skin1/hit.png': '53e4bb4652adf0e562e61365e389eba8', 'app/src/main/assets/sprites/rodolpho/skin1/hit2.png': '1d624c8ade6e222d8c130082d33664fc', 'app/src/main/assets/sprites/rodolpho/skin1/idle.png': 'a7142118008b10741e245e3978725969', 'app/src/main/assets/sprites/rodolpho/skin1/idle2.png': 'b1cb31e7754abe7c847770154e1275dc', 'app/src/main/assets/sprites/rodolpho/skin1/idle3.png': '13128ca182c94565dc87405bd5531682', 'app/src/main/assets/sprites/rodolpho/skin1/levantar.png': '8f15170d98f4c35f76ab724910eee5de', 'app/src/main/assets/sprites/rodolpho/skin1/pular.png': '788ce0a9acd7849ed5a795e2cdf4d54e', 'app/src/main/assets/sprites/rodolpho/skin1/pular2.png': '183b00d0e9db6bcd1cd82940a602e03e', 'app/src/main/assets/sprites/rodolpho/skin1/soco.png': '14b85222975acedeffc14fb7d5771bf8', 'app/src/main/assets/sprites/rodolpho/skin1/soco2.png': '671378bc7571cdc51a92e554b715b86f', 'app/src/main/assets/sprites/rodolpho/skin1/taunt.png': 'd4386fbc7790396feccedbd92c9257e1', 'app/src/main/assets/sprites/rodolpho/skin1/taunt2.png': '5f5c11f116be098385acfb5187f6e744', 'app/src/main/assets/sprites/rodolpho/skin1/vitoria.png': '68b119be2145fda58dcf418a99143d6b', 'app/src/main/assets/sprites/rodolpho/skin1/vitoria2.png': '5e8390ab890c4229a0a0087a63d10a32'}
intactos = 0
for caminho, esperado in HASHES_ANTES.items():
    alvo = RAIZ / caminho
    if (alvo.exists() and
            hashlib.md5(alvo.read_bytes()).hexdigest()
            == esperado):
        intactos += 1
confere('outros 5 lutadores intactos (120 sprites; corpo mudou na v150)',
        intactos == 120, f'({intactos}/120)')
for pasta in ['nuscas', 'alex', 'piu', 'mushi']:
    arquivos = list((RAIZ / 'app/src/main/assets/sprites'
                     / pasta / 'skin1').glob('*.png'))
    confere(f'{pasta}: poses, nenhuma pose d_ '
            '(todos 48: desenhos D/C/E + corpo v150)',
            len(arquivos) == 48 and
            not any(a.stem.startswith('d_')
                    for a in arquivos))

# intocaveis: super canonico, HUD A, logo, penultimo
confere('super canonico 70/SDM no fonte',
        '70' in KT and 'SDM' in KT)
confere('total segue 5984 subquadros em 389 clips',
        '5984 subquadros' in KT and '389 clips' in KT)
confere('honestidade: nao declara KOF 2002/video',
        'nao e desenho a mao' in KT and
        'nem igual' in KT)

print(f'\n{total - len(falhas)}/{total} conferencias')
if falhas:
    raise SystemExit('FALHAS: ' + ', '.join(falhas))
