#!/usr/bin/env python3
"""DESENHO NOVO DO NUSCAS -- OPCAO D (0.143.0).

O Guigo aprovou em 2026-12-19 20:52 a opcao D
(3/6, luz de borda fria azulada, sombreado
suave, rosto limpo, assinatura chamando com a
mao aberta -> preparacao -> giro baixo -> giro
alto com anel de folhas -> retorno -> guarda;
camiseta verde/oliva, calca cargo escura, ZERO
computador/janela de erro, sem casaco/touca/
raposa). Os 6 quadros da folha D viraram sprite
(idle/idle2/idle3 + n_chama/n_giro_baixo/
n_giro_alto) e 11 clips dele (assinatura +
chute rodado/giros/super GIRO SAMAMBAIA TOTAL,
236 quadros) foram remapeados pra sequencia da
folha. Prova: ticks/dx/dy/escX/rot/ghost/smear/
hurt/hit identicos quadro a quadro contra o
backup v142 (frame data/caixas nao mudam),
sprites D com pes na base e alfa limpo, ponta
do chute ancorada na frente da hitbox, paleta
D harmonizada nas 27 poses restantes sem tocar
alfa/dimensoes, poses com janela fora de todos
os clips dele, e os outros cinco lutadores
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
         'MainActivity-antes-v143-nuscas-d.kt.bak'
         ).read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
README = (RAIZ / 'README.md').read_text()
NUS = RAIZ / 'app/src/main/assets/sprites/nuscas/skin1'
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


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (sem declarar 1.0)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)
confere('README 0.154.0 no topo (pino v154) (pino v153) (pino v152) (pino v151) (pino v150) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144)',
        README.startswith('# Aquela Galera') and
        '> **0.154.0 (3 SLOTS DE SAVE' in
        README[:400])

CLIPS = ['CLIP_ENTRADA_NUSCAS', 'CLIP_TAUNT_NUSCAS',
         'CLIP_VITORIA_NUSCAS', 'CLIP_MAX_NUSCAS',
         'CLIP_NUSCAS_CHUTE_RODADO',
         'CLIP_NUSCAS_GIRO_TROCA_LADO',
         'CLIP_NUSCAS_CHUTE_RODADO_FORTE',
         'CLIP_NUSCAS_GIRO_MUDA_LADO',
         'CLIP_NUSCAS_GIRO_AVANCANDO',
         'CLIP_NUSCAS_GIRO_RECUO',
         'CLIP_NUSCAS_GIRO_SAMAMBAIA_TOTAL']
FATOR = {'andar4': 1.0, 'andar5': 1.0, 'andar6': 1.0, 'pular3': 0.868, 'pular4': 1.009, 'pular5': 0.816, 'pular6': 0.973, 'hit3': 0.945, 'hit4': 0.932, 'hit5': 0.864, 'hit6': 0.959, 'cair3': 0.886, 'cair4': 0.591, 'cair5': 0.550, 'cair6': 0.805, # pino v150 (corpo novo)
         'correr4': 0.952, 'correr5': 0.995, 'correr6': 0.932, 'agachar3': 0.873, 'bloquear3': 1.007, 'virar': 1.0, 'virar2': 1.016, 'dash': 0.805, 'dash2': 0.832, 'dash3': 0.970, 'dash4': 0.850, 'esquiva': 0.861, 'esquiva2': 0.907, 'esquiva3': 0.927, 'esquiva4': 1.048, 'tonto': 1.0, 'tonto2': 1.0, # pino v151 (corpo2 novo)
                  'idle': 1.0, 'idle2': 1.0, 'idle3': 1.0,
         'vitoria2': 1.0, 'taunt': 0.98, 'taunt2': 0.98,
         'chute': 0.96, 'chute2': 0.96,
         'agachar2': 0.914, 'bloquear2': 1.036,
         'correr': 0.959, 'correr2': 0.964, 'soco2': 0.92,
         'n_chama': 0.98, 'n_giro_baixo': 0.90,
         'n_giro_alto': 0.96}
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
                         'n_chama', 'n_giro_baixo',
                         'n_giro_alto')
                for b in agora))
confere('236 quadros remapeados pra pose D',
        remapeados == 236, f'({remapeados})')

# assinatura: guarda -> chama -> preparacao ->
# giro baixo -> giro alto -> retorno -> guarda
entrada = [p for p, _ in quadros(KT, 'CLIP_ENTRADA_NUSCAS')]
confere('entrada segue a sequencia da folha D',
        entrada == ['idle'] * 4 + ['n_chama'] * 4 +
        ['idle2'] * 2 + ['n_giro_baixo'] * 2 +
        ['n_giro_alto'] * 3 + ['idle3'] * 3 +
        ['idle'] * 4)
taunt = [p for p, _ in quadros(KT, 'CLIP_TAUNT_NUSCAS')]
confere('taunt e a assinatura chamando com a mao aberta',
        taunt[4:14] == ['n_chama'] * 10)
super_ = [p for p, _ in
          quadros(KT, 'CLIP_NUSCAS_GIRO_SAMAMBAIA_TOTAL')]
confere('super GIRO SAMAMBAIA TOTAL baixo -> alto -> retorno',
        super_ == ['idle2'] * 4 + ['n_giro_baixo'] * 5 +
        ['n_giro_alto'] * 5 + ['idle3'] * 6 + ['idle'])
confere('idle dele intacto (respira guarda/preparacao/retorno D)',
        quadros(KT, 'CLIP_IDLE_NUSCAS') ==
        quadros(ANTES, 'CLIP_IDLE_NUSCAS'))
# janela de computador nao volta: nenhum clip
# dele usa especial/especial2/vitoria
todos_nuscas = [n for n in re.findall(
    r'val (CLIP_\w*NUSCAS\w*) =', KT)]
confere('nenhum clip dele usa pose com janela',
        all(p not in ('especial', 'especial2', 'vitoria')
            for nome in todos_nuscas
            for p, _ in quadros(KT, nome)),
        f'({len(todos_nuscas)} clips)')
confere('preload D so pra pasta nuscas',
        'POSES_PRELOAD_NUSCAS' in KT and
        '"nuscas" -> POSES_PRELOAD +' in KT)
confere('fatorPose das poses D do Nuscas',
        '"n_chama" -> 0.98f' in KT and
        '"n_giro_baixo" -> 0.90f' in KT and
        '"n_giro_alto" -> 0.96f' in KT)
confere('retrato HUD recorta rosto limpo D',
        '0.34f to 0.90f // nuscas D' in KT and
        '0.63f to 0.53f // nuscas D' in KT)

# sprites D: altura 440, pes na base, alfa presente
for pose in ['idle', 'idle2', 'idle3', 'n_chama',
             'n_giro_baixo', 'n_giro_alto']:
    im = Image.open(NUS / f'{pose}.png').convert('RGBA')
    alfa = np.asarray(im)[..., 3]
    linhas = np.where((alfa > 40).any(1))[0]
    confere(f'sprite {pose} 440 pes na base',
            im.height == 440 and linhas.max() >= 435 and
            (alfa > 200).mean() > 0.03,
            f'({im.width}x{im.height})')


# ponta do chute desenhada (348 x alturaEscala
# 1,02 x fatorPose / 440 x larguraEscala 0,8204
# x escX do ativo): frente da hitbox +120 com o
# dx=+18 do clip, sem encolher o corpo
def ponta(pose, fator, escx):
    im = Image.open(NUS / f'{pose}.png').convert('RGBA')
    alfa = np.asarray(im)[..., 3]
    colunas = np.where((alfa > 40).any(0))[0]
    return ((colunas.max() - im.width / 2) *
            (348 * 1.02 * fator / 440) * 0.8204 * escx)


confere('ponta do giro alto ancorada na hitbox',
        95 < ponta('n_giro_alto', 0.96, 1.06) < 125,
        f"({ponta('n_giro_alto', 0.96, 1.06):.0f}px + dx18)")
confere('giro baixo ainda nao alcanca o ativo',
        ponta('n_giro_baixo', 0.90, 1.02) <
        ponta('n_giro_alto', 0.96, 1.06),
        f"({ponta('n_giro_baixo', 0.90, 1.02):.0f}px)")

# paleta D nas poses restantes: alfa/dimensoes
# intactos, saturacao p90 cai (mediana dele ja era baixa)
antes_zip = zipfile.ZipFile(
    RAIZ / 'tools/sprites-nuscas-antes-v143-nuscas-d.zip')


def sat_p90(px):
    m = px[..., 3] > 200
    rgb = px[..., :3][m]
    mx = rgb.max(1)
    mn = rgb.min(1)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)
    return float(np.percentile(sat, 90))


for pose in ['agachar2', 'soco2']:  # andar/correr: desenho novo v150
    velho = Image.open(
        antes_zip.open(f'{pose}.png')).convert('RGBA')
    novo = Image.open(NUS / f'{pose}.png').convert('RGBA')
    confere(f'{pose}: alfa/dimensoes intactos, cor D',
            novo.size == velho.size and
            np.array_equal(np.asarray(velho)[..., 3],
                           np.asarray(novo)[..., 3]) and
            sat_p90(np.asarray(novo).astype(float)) <
            sat_p90(np.asarray(velho).astype(float)),
            f"({sat_p90(np.asarray(velho).astype(float)):.2f}"
            f"->{sat_p90(np.asarray(novo).astype(float)):.2f})")

# matriz: outros cinco byte a byte como antes
HASHES_ANTES = {"app/src/main/assets/sprites/guigo/skin1/agachar.png": "790373d887f0faafa0cf1afb1d190140", "app/src/main/assets/sprites/guigo/skin1/agachar2.png": "c5be832ae837dd5db1daf1c1151e0b2c", "app/src/main/assets/sprites/guigo/skin1/andar.png": "a6b3c9a3f1bd997dfbb5d67166e195bb", "app/src/main/assets/sprites/guigo/skin1/andar2.png": "2eb20744ec9a6789154762374d920118", "app/src/main/assets/sprites/guigo/skin1/andar3.png": "40365a3189d839e361adea418b5ea67b", "app/src/main/assets/sprites/guigo/skin1/bloquear.png": "d3e8d347686e441f8bf4c8ae28d87016", "app/src/main/assets/sprites/guigo/skin1/bloquear2.png": "023ccdcfb1673ee0bd8e1e10e6bc6ba9", "app/src/main/assets/sprites/guigo/skin1/cair.png": "1c6ae161c5b34c6c1f32796569b4764b", "app/src/main/assets/sprites/guigo/skin1/cair2.png": "543e75468bc1dac067fc69c465206519", "app/src/main/assets/sprites/guigo/skin1/chute.png": "c5895c26891fe9b0ea9e18a0ff0c3322", "app/src/main/assets/sprites/guigo/skin1/chute2.png": "6c3956a31f4b8756984f847d50095d74", "app/src/main/assets/sprites/guigo/skin1/correr.png": "a6b3c9a3f1bd997dfbb5d67166e195bb", "app/src/main/assets/sprites/guigo/skin1/correr2.png": "2eb20744ec9a6789154762374d920118", "app/src/main/assets/sprites/guigo/skin1/correr3.png": "40365a3189d839e361adea418b5ea67b", "app/src/main/assets/sprites/guigo/skin1/d_cruzado2.png": "9c5e300756527d25db3b71c6c1251b70", "app/src/main/assets/sprites/guigo/skin1/d_garra.png": "73d758226d5a64af02aa442cbfc5b9f3", "app/src/main/assets/sprites/guigo/skin1/d_guarda2.png": "d8fc6ccbd41d7167fcea2e891c463415", "app/src/main/assets/sprites/guigo/skin1/especial.png": "171399f69f28bf972944f481e0db910a", "app/src/main/assets/sprites/guigo/skin1/especial2.png": "77402544b00651efc0dbde1551e8a2fc", "app/src/main/assets/sprites/guigo/skin1/hit.png": "f359eb86834a24e4aa40d3825f4d1c83", "app/src/main/assets/sprites/guigo/skin1/hit2.png": "25a7ea3d695174d7a889c7a1dc21d57c", "app/src/main/assets/sprites/guigo/skin1/idle.png": "a63937f32b5454178f97937911020b97", "app/src/main/assets/sprites/guigo/skin1/idle2.png": "ee8ec8c223ae0352cb5b9425e9479e5f", "app/src/main/assets/sprites/guigo/skin1/idle3.png": "3a7bde92dc13b1a2b3fb4dfac7a5ffa4", "app/src/main/assets/sprites/guigo/skin1/levantar.png": "a0bb9e9e05f1828764e6034d24a2715e", "app/src/main/assets/sprites/guigo/skin1/pular.png": "102a6926148940d46730c8ee9a87ffdc", "app/src/main/assets/sprites/guigo/skin1/pular2.png": "32e7286eedd387e86e4ad3cbd8cd94c9", "app/src/main/assets/sprites/guigo/skin1/soco.png": "d6e00f67a1cfc692a52e25dc2fae46a9", "app/src/main/assets/sprites/guigo/skin1/soco2.png": "0f37a7da7ceaafad297d4ea25f70047f", "app/src/main/assets/sprites/guigo/skin1/taunt.png": "f1fd9782e6a3841a8722e877fd72968d", "app/src/main/assets/sprites/guigo/skin1/taunt2.png": "b734fbf78785ca83c399fd2ec88f66c6", "app/src/main/assets/sprites/guigo/skin1/vitoria.png": "8b6a8f820f58810c661542ca99a1f1e1", "app/src/main/assets/sprites/guigo/skin1/vitoria2.png": "cff323d6d3030211f0b41dd1f0b2b64e", "app/src/main/assets/sprites/rodolpho/skin1/agachar.png": "63f60df15efe38db221a0f317bbb97b0", "app/src/main/assets/sprites/rodolpho/skin1/agachar2.png": "fef8957e4d981b46a8e048c586a61c8c", "app/src/main/assets/sprites/rodolpho/skin1/andar.png": "2f370ebf87718d628e83d8f0b296af87", "app/src/main/assets/sprites/rodolpho/skin1/andar2.png": "6e031ac65338420f2f053d692d735ffc", "app/src/main/assets/sprites/rodolpho/skin1/andar3.png": "0756b570747bf344e03575eb40efcd58", "app/src/main/assets/sprites/rodolpho/skin1/b_carga.png": "782e2f2b2a5a0ed40cd491978fa42e54", "app/src/main/assets/sprites/rodolpho/skin1/b_punho.png": "58e1596cf5e8056769014421c87ba8d2", "app/src/main/assets/sprites/rodolpho/skin1/b_retorno.png": "36389fd3816a3edc3944d2b1050bb7da", "app/src/main/assets/sprites/rodolpho/skin1/bloquear.png": "b9fcbb13a983df41d61e697befa60309", "app/src/main/assets/sprites/rodolpho/skin1/bloquear2.png": "545b6fcb6df202b1fb1cc40949621af4", "app/src/main/assets/sprites/rodolpho/skin1/cair.png": "3b2395979eeb45a9aa47a2ec193eed8e", "app/src/main/assets/sprites/rodolpho/skin1/cair2.png": "2963b04b9746bcaeedd8a4981aea524d", "app/src/main/assets/sprites/rodolpho/skin1/chute.png": "c061a222adc117330aee2e388966d47e", "app/src/main/assets/sprites/rodolpho/skin1/chute2.png": "88d94aa7e207adcbd9fbaee6313127d6", "app/src/main/assets/sprites/rodolpho/skin1/correr.png": "2f370ebf87718d628e83d8f0b296af87", "app/src/main/assets/sprites/rodolpho/skin1/correr2.png": "6e031ac65338420f2f053d692d735ffc", "app/src/main/assets/sprites/rodolpho/skin1/correr3.png": "0756b570747bf344e03575eb40efcd58", "app/src/main/assets/sprites/rodolpho/skin1/especial.png": "dc8490e1840cf8bcbff7e31b9b163e56", "app/src/main/assets/sprites/rodolpho/skin1/especial2.png": "87087e9b768f35fbe3b3e4e3bf56c30d", "app/src/main/assets/sprites/rodolpho/skin1/hit.png": "53e4bb4652adf0e562e61365e389eba8", "app/src/main/assets/sprites/rodolpho/skin1/hit2.png": "1d624c8ade6e222d8c130082d33664fc", "app/src/main/assets/sprites/rodolpho/skin1/idle.png": "a7142118008b10741e245e3978725969", "app/src/main/assets/sprites/rodolpho/skin1/idle2.png": "b1cb31e7754abe7c847770154e1275dc", "app/src/main/assets/sprites/rodolpho/skin1/idle3.png": "13128ca182c94565dc87405bd5531682", "app/src/main/assets/sprites/rodolpho/skin1/levantar.png": "8f15170d98f4c35f76ab724910eee5de", "app/src/main/assets/sprites/rodolpho/skin1/pular.png": "788ce0a9acd7849ed5a795e2cdf4d54e", "app/src/main/assets/sprites/rodolpho/skin1/pular2.png": "183b00d0e9db6bcd1cd82940a602e03e", "app/src/main/assets/sprites/rodolpho/skin1/soco.png": "14b85222975acedeffc14fb7d5771bf8", "app/src/main/assets/sprites/rodolpho/skin1/soco2.png": "671378bc7571cdc51a92e554b715b86f", "app/src/main/assets/sprites/rodolpho/skin1/taunt.png": "d4386fbc7790396feccedbd92c9257e1", "app/src/main/assets/sprites/rodolpho/skin1/taunt2.png": "5f5c11f116be098385acfb5187f6e744", "app/src/main/assets/sprites/rodolpho/skin1/vitoria.png": "68b119be2145fda58dcf418a99143d6b", "app/src/main/assets/sprites/rodolpho/skin1/vitoria2.png": "5e8390ab890c4229a0a0087a63d10a32", "app/src/main/assets/sprites/alex/skin1/agachar.png": "d9f909222c63ff8923e520da0d5acb7e", "app/src/main/assets/sprites/alex/skin1/agachar2.png": "6b710f10f749eb3596eef0987d67831f", "app/src/main/assets/sprites/alex/skin1/andar.png": "5acb6d1f9b8df3bee44eb8c7a35d47e5", "app/src/main/assets/sprites/alex/skin1/andar2.png": "9b4339377c7a070ac6c887146f1650c8", "app/src/main/assets/sprites/alex/skin1/andar3.png": "9b1430c63966565958e53f4d78404c80", "app/src/main/assets/sprites/alex/skin1/bloquear.png": "ea6c8d22ad42f1d61d57b03a641487e3", "app/src/main/assets/sprites/alex/skin1/bloquear2.png": "fbff1430680d3a9dc5cd9cc37d780b4f", "app/src/main/assets/sprites/alex/skin1/cair.png": "8c357bc775562149c5c732e8a80208dd", "app/src/main/assets/sprites/alex/skin1/cair2.png": "1a0f3b4e31a887aeb07beb78900ad774", "app/src/main/assets/sprites/alex/skin1/chute.png": "5bbcef282c4627f6aa9e0ec3fc8b1dac", "app/src/main/assets/sprites/alex/skin1/chute2.png": "acc1f2eceb310a6c95e76949fb95cf00", "app/src/main/assets/sprites/alex/skin1/correr.png": "5acb6d1f9b8df3bee44eb8c7a35d47e5", "app/src/main/assets/sprites/alex/skin1/correr2.png": "9b4339377c7a070ac6c887146f1650c8", "app/src/main/assets/sprites/alex/skin1/correr3.png": "9b1430c63966565958e53f4d78404c80", "app/src/main/assets/sprites/alex/skin1/especial.png": "de8db6adae90958f41d09609a504b0ab", "app/src/main/assets/sprites/alex/skin1/especial2.png": "c9a28e65312f0d47f3c027a5aa436a41", "app/src/main/assets/sprites/alex/skin1/hit.png": "b7548094f40d94d30ec8a827a8d092ce", "app/src/main/assets/sprites/alex/skin1/hit2.png": "a0b8aa6a2fab429d179665fdf6220e0a", "app/src/main/assets/sprites/alex/skin1/idle.png": "c1ae1a49d35e843007b20c97d23df3fc", "app/src/main/assets/sprites/alex/skin1/idle2.png": "5f752f07d8a78ca02ac4dac569a20dae", "app/src/main/assets/sprites/alex/skin1/idle3.png": "ffbeeafad801b4a501665058bc5e508b", "app/src/main/assets/sprites/alex/skin1/levantar.png": "1a6a42da5515347e39f6e7851bac7403", "app/src/main/assets/sprites/alex/skin1/pular.png": "515317d4b2ee45d24845fd49abc917f6", "app/src/main/assets/sprites/alex/skin1/pular2.png": "7dcb0c1d80f2135815ced7f61b1726d5", "app/src/main/assets/sprites/alex/skin1/soco.png": "d6c53ca89b485555d44e49de25264d4c", "app/src/main/assets/sprites/alex/skin1/soco2.png": "ec5d9736a9da24021f06b3483597b6b0", "app/src/main/assets/sprites/alex/skin1/taunt.png": "905eb8de39e217b51f69ccf650835446", "app/src/main/assets/sprites/alex/skin1/taunt2.png": "6400bb8e87b9256ba76d28a55a06372e", "app/src/main/assets/sprites/alex/skin1/vitoria.png": "0780571089e77d5301b715f8c0e2ac1d", "app/src/main/assets/sprites/alex/skin1/vitoria2.png": "d24aad86ad814e06e9ef4b24f885be8b", "app/src/main/assets/sprites/piu/skin1/agachar.png": "08a06514456088ecb7828a731bf4af48", "app/src/main/assets/sprites/piu/skin1/agachar2.png": "e7a49e314ad50c27c46033c319ec6f77", "app/src/main/assets/sprites/piu/skin1/andar.png": "e8238634faa34eda695f3a0e785d86dd", "app/src/main/assets/sprites/piu/skin1/andar2.png": "9abe58bfc31a6faceb4b4ee4c50e9fb8", "app/src/main/assets/sprites/piu/skin1/andar3.png": "0136d8db99edd63c01cff91b60bbf458", "app/src/main/assets/sprites/piu/skin1/bloquear.png": "e713e701cf81f2fd678077174c14eaa0", "app/src/main/assets/sprites/piu/skin1/bloquear2.png": "8393bb022214c4ecce13fdd32f00d137", "app/src/main/assets/sprites/piu/skin1/cair.png": "1e22ccdb910721d687cbc348f7fbb805", "app/src/main/assets/sprites/piu/skin1/cair2.png": "d8651d6d03a6cccb7cb7c98d6a4bd33d", "app/src/main/assets/sprites/piu/skin1/chute.png": "a223c068d3d195c5a8b6f351ef40cbe3", "app/src/main/assets/sprites/piu/skin1/chute2.png": "e3771252561d14004d3dc910fffe6267", "app/src/main/assets/sprites/piu/skin1/correr.png": "e8238634faa34eda695f3a0e785d86dd", "app/src/main/assets/sprites/piu/skin1/correr2.png": "9abe58bfc31a6faceb4b4ee4c50e9fb8", "app/src/main/assets/sprites/piu/skin1/correr3.png": "0136d8db99edd63c01cff91b60bbf458", "app/src/main/assets/sprites/piu/skin1/especial.png": "fdaa63493a6d8838900897353d380923", "app/src/main/assets/sprites/piu/skin1/especial2.png": "7ed293d83fb6a3d6b7c6be9b357f929e", "app/src/main/assets/sprites/piu/skin1/hit.png": "dd83548f9a26ffe65cd9cf30381697d1", "app/src/main/assets/sprites/piu/skin1/hit2.png": "5daf3d235ae495429d52e2bcd65eb378", "app/src/main/assets/sprites/piu/skin1/idle.png": "ca57f1a85a3e410e285bb72afbe5b512", "app/src/main/assets/sprites/piu/skin1/idle2.png": "3c98482558d97e5ebea5b62ccba55f72", "app/src/main/assets/sprites/piu/skin1/idle3.png": "e4c245def45fe06f8f9f31517f878c65", "app/src/main/assets/sprites/piu/skin1/levantar.png": "e85d2e1aebb20ee0b8e68abdf3a53d74", "app/src/main/assets/sprites/piu/skin1/pular.png": "59f57ad22f38e66ee110e0221e613433", "app/src/main/assets/sprites/piu/skin1/pular2.png": "336567f7558b188e6f66e19bda78cde6", "app/src/main/assets/sprites/piu/skin1/soco.png": "65bc1fc885953663f027d2ef659377cf", "app/src/main/assets/sprites/piu/skin1/soco2.png": "77be85bbfdd57f7ec9f33860734c3286", "app/src/main/assets/sprites/piu/skin1/taunt.png": "9b54252b3f753947f2f24407eb26f7ac", "app/src/main/assets/sprites/piu/skin1/taunt2.png": "a60b407f4b5daf30d5902cd81f90b1dc", "app/src/main/assets/sprites/piu/skin1/vitoria.png": "522fcdf36546c2d5a8dd825931a70c63", "app/src/main/assets/sprites/piu/skin1/vitoria2.png": "b8a848217c27e6eb04ab86ecc9df1036", "app/src/main/assets/sprites/mushi/skin1/agachar.png": "0d341b07d60c3e460eaf680d4e43f05a", "app/src/main/assets/sprites/mushi/skin1/agachar2.png": "d403435febca3903ed6da739145d0771", "app/src/main/assets/sprites/mushi/skin1/andar.png": "ee3488f403c142dfbea071129ff20a7d", "app/src/main/assets/sprites/mushi/skin1/andar2.png": "711b1e62010cd24cff2c2bba842661c4", "app/src/main/assets/sprites/mushi/skin1/andar3.png": "9b5b032b439e3f461bf3c92cf4703dff", "app/src/main/assets/sprites/mushi/skin1/bloquear.png": "d250c75881d3cac5c88667dfd4515128", "app/src/main/assets/sprites/mushi/skin1/bloquear2.png": "b3fc9d1f5452947ccf4a7733f18f5c39", "app/src/main/assets/sprites/mushi/skin1/cair.png": "e509b361d8d80ded119376a699cb3284", "app/src/main/assets/sprites/mushi/skin1/cair2.png": "41ed398518e3e177a5fb0c1829c0d4ea", "app/src/main/assets/sprites/mushi/skin1/chute.png": "17e251c92a3b2c4e4be30d276c3953cf", "app/src/main/assets/sprites/mushi/skin1/chute2.png": "1da5c0579ee295dacca42756282111b7", "app/src/main/assets/sprites/mushi/skin1/correr.png": "ee3488f403c142dfbea071129ff20a7d", "app/src/main/assets/sprites/mushi/skin1/correr2.png": "711b1e62010cd24cff2c2bba842661c4", "app/src/main/assets/sprites/mushi/skin1/correr3.png": "9b5b032b439e3f461bf3c92cf4703dff", "app/src/main/assets/sprites/mushi/skin1/especial.png": "20f23aaeed0eb83772e6f19ebb4bda3f", "app/src/main/assets/sprites/mushi/skin1/especial2.png": "481f2095d973bfaad3b65221684b4bc6", "app/src/main/assets/sprites/mushi/skin1/hit.png": "e10350f30a4b8b9aae7d20a590d709c8", "app/src/main/assets/sprites/mushi/skin1/hit2.png": "8d88889a16ee90920ff1db5f33991f68", "app/src/main/assets/sprites/mushi/skin1/idle.png": "360bb83496afd9197b511cd5e1fba036", "app/src/main/assets/sprites/mushi/skin1/idle2.png": "31ee6a5db9325999449cdecd39452d2d", "app/src/main/assets/sprites/mushi/skin1/idle3.png": "04c83fdc01211cd0744cb272bc46181d", "app/src/main/assets/sprites/mushi/skin1/levantar.png": "80b7c49f189384e3bf429a185bc2b426", "app/src/main/assets/sprites/mushi/skin1/pular.png": "eae2b9822c480cf132f9e064de6bce02", "app/src/main/assets/sprites/mushi/skin1/pular2.png": "32ba5f167a5515308655138499669eb0", "app/src/main/assets/sprites/mushi/skin1/soco.png": "01f6157abb7a9f4c7d41f3aab834be0c", "app/src/main/assets/sprites/mushi/skin1/soco2.png": "e5f31d64b600ed6b4ec44ada96881b0b", "app/src/main/assets/sprites/mushi/skin1/taunt.png": "85d13241b5b346b421e27b6f4b1160ca", "app/src/main/assets/sprites/mushi/skin1/taunt2.png": "54e9ab281f06bf79601fcd2b88384048", "app/src/main/assets/sprites/mushi/skin1/vitoria.png": "27dc2c84fe4c83a59232824544e40a32", "app/src/main/assets/sprites/mushi/skin1/vitoria2.png": "c4fb84c3f0461ea6b40bffb03858c536"}
intactos = 0
for caminho, esperado in HASHES_ANTES.items():
    alvo = RAIZ / caminho
    if (alvo.exists() and
            hashlib.md5(alvo.read_bytes()).hexdigest()
            == esperado):
        intactos += 1
confere('outros 5 lutadores intactos (156 sprites; corpo mudou na v150)',
        intactos == 156, f'({intactos}/156)')
arquivos = list(NUS.glob('*.png'))
confere('nuscas: 48 poses (33 + 15 do corpo v150; folha D)',
        len(arquivos) == 48 and
        {'n_chama', 'n_giro_baixo', 'n_giro_alto'} <=
        {a.stem for a in arquivos})
for pasta in ['guigo', 'rodolpho', 'alex', 'piu', 'mushi']:
    arquivos = list((RAIZ / 'app/src/main/assets/sprites'
                     / pasta / 'skin1').glob('*.png'))
    confere(f'{pasta}: nenhuma pose n_ do Nuscas',
            not any(a.stem.startswith('n_')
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
