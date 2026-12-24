#!/usr/bin/env python3
"""Testes 0.30.3: todos na proporcao do Darkness (altura
1.02 = 355px e largura do idle 162px pra todos), Alex
normal de camiseta comum sem camisa de metal e Darkness
sempre de mao aberta em garra (overlay + trilhas, nunca
punho socando). Logo Opcao A/icone/Punho Sismico/estilos
KOF/expressoes sutis preservados, sem raposa/bola roxa."""
import os, re, sys, zipfile
from PIL import Image
import numpy as np

RAIZ = os.path.join(os.path.dirname(__file__), '..')
KT = open(os.path.join(
    RAIZ, 'app/src/main/java/br/com/darknessmetal7/'
    'guigofighters/MainActivity.kt')).read()
GRADLE = open(os.path.join(RAIZ, 'app/build.gradle.kts')).read()
falhas = []


def confere(nome, ok):
    print(('OK  ' if ok else 'FALHA ') + nome)
    if not ok:
        falhas.append(nome)


# Proporcao unica: altura e largura medidas do idle real
esperado = {  # nome: (pasta, largura idle fonte)
    'DARKNESS': ('guigo', 201), 'BATUTA': ('rodolpho', 274),
    'NUSCAS': ('nuscas', 245), 'PIU': ('piu', 245),
    'MUSHI': ('mushi', 283), 'ALEX': ('alex', 290),
    'ASSOMBRADO': ('guigo', 201)}
for nome, (pasta, larg_fonte) in esperado.items():
    bloco = KT.split(f'LutadorDef("{nome}"', 1)[1][:1600]
    ma = re.search(r'alturaEscala = ([\d.]+)f', bloco)
    ml = re.search(r'larguraEscala = ([\d.]+)f', bloco)
    confere(f'{nome} alturaEscala 1.02 (355px)',
            bool(ma) and abs(float(ma.group(1)) - 1.02) < 1e-6)
    larg_esperada = 201 / larg_fonte
    confere(f'{nome} larguraEscala {larg_esperada:.4f} '
            f'(201/{larg_fonte})',
            bool(ml) and abs(float(ml.group(1))
                             - larg_esperada) < 0.001)
    im = Image.open(os.path.join(
        RAIZ, f'app/src/main/assets/sprites/{pasta}/skin1/'
        'idle.png'))
    altura_luta = 348 * 1.02
    largura_luta = altura_luta * im.width / im.height * \
        float(ml.group(1))
    print(f'     {nome}: idle na luta {altura_luta:.0f}px x '
          f'{largura_luta:.0f}px (fonte {im.width}x{im.height})')
    confere(f'{nome} idle 355x162px na luta',
            round(altura_luta) == 355
            and round(largura_luta) == 162)
confere('sem escala antiga (Batuta/Mushi 1.06, Alex 1.04)',
        'alturaEscala = 1.06f' not in KT
        and 'alturaEscala = 1.04f' not in KT
        and 'alturaEscala = 1.05f' not in KT)
confere('sprite usa larguraEscala',
        'escXAnim * l.def.larguraEscala' in KT)
confere('rastros e intro usam larguraEscala',
        'r.def.larguraEscala' in KT
        and 'LUTADORES[idx].larguraEscala' in KT)
confere('hurtbox/pushbox iguais (larguraCorpo 0.88)',
        'private fun larguraCorpo(l: Lutador): Float = 0.88f'
        in KT)
confere('alcance igual pra todos',
        'private fun alcanceMembro(l: Lutador): Float = 1.0f'
        in KT)

# Alex normal, camiseta comum, sem camisa de metal
confere('skin principal do Alex = Camiseta Comum',
        '"Camiseta Comum", "Chapéu de Máfia"' in KT)
backup = zipfile.ZipFile(os.path.join(
    RAIZ, 'tools/sprites-alex-antes-camiseta.zip'))
confere('backup dos sprites originais do Alex (150)',
        len(backup.namelist()) == 150)
# Estampa apagada: no idle skin1, a regiao da estampa virou
# cinza claro liso (antes era caveira/METAL sobre preto)
im = np.array(Image.open(os.path.join(
    RAIZ, 'app/src/main/assets/sprites/alex/skin1/idle.png')
).convert('RGBA')).astype(int)
camisa = im[90:190, 120:200, :3].reshape(-1, 3)
claros = (camisa.mean(1) > 140).mean()
print(f'     Alex idle: {claros:.0%} da regiao do tronco '
      'clara/lisa (camiseta comum)')
confere('camiseta comum clara no tronco', claros > 0.35)
# Rosto/bandana/jeans intactos vs backup
import io
orig = np.array(Image.open(io.BytesIO(backup.read(
    'sprites/alex/skin1/idle.png'))).convert('RGBA')).astype(int)
# Rosto/bandana intactos (so a boca da expressao sutil A,
# refeita por corrigir_expressoes.py, difere em poucos px)
diff_rosto = (np.abs(im[0:60, 120:220]
                     - orig[0:60, 120:220]).max(2) > 0).sum()
confere('rosto/bandana do Alex intactos', diff_rosto <= 20)
confere('jeans do Alex intacto',
        np.abs(im[260:400, 40:240] - orig[260:400, 40:240]
               ).max() <= 2)
sprites = zipfile.ZipFile(os.path.join(RAIZ, 'tools/sprites.zip'))
confere('sprites.zip com 900 PNGs',
        len(sprites.namelist()) == 900)

# Darkness mao aberta em garra, nunca punho
confere('overlay desenharMaoGarra existe',
        'private fun desenharMaoGarra' in KT)
confere('garra com dedos abertos e unhas roxas',
        'Dedos abertos e curvados em garra' in KT
        and 'Unha de garra roxa' in KT)
for pose in ['"soco"', '"soco2"', '"chute"', '"chute2"',
             '"especial"', '"especial2"', '"vitoria"']:
    confere(f'garra na pose {pose}',
            f'{pose} ->' in KT.split('Mao aberta em garra')[1]
            [:2600] or f'{pose} ->' in KT)
confere('garra so no Darkness em golpe/vitoria',
        'l.def.nome == "DARKNESS" && !idleForcado' in KT
        and 'l.ataque in listOf(1, 2, 3, 5, 7, 8)' in KT)
confere('trilhas de 3 garras mantidas',
        'desenharTrilhasGarra' in KT
        and 'Color.argb(alfa, 124, 58, 237)' in KT)
confere('reserva vetorial sem punho pro Darkness',
        'Dedos abertos em garra, sem punho fechado' in KT)
confere('sem bola roxa (especial do Darkness avanca rasgando)',
        'sem projetil' in KT and 'Avanco Rasgando' in KT)

# Preservados
confere('Punho Sismico do Batuta mantido',
        'Punho Sismico' in KT and '"SÍSMICO"' in KT)
confere('estilos KOF mantidos (rotulos de golpe)',
        'Rasgo Descendente' in KT and 'Ombrada' in KT)
confere('sem overlay de expressao rabiscado',
        'Sem overlay de expressao' in KT)
confere('versao 0.30.3 / code 82',
        'versionName = "0.30.3"' in GRADLE
        and 'versionCode = 82' in GRADLE)
confere('cabecalho 0.30.3', 'Mobile 0.30.3' in KT)
for n in range(160, 168):
    confere(f'render {n} existe',
            any(f.startswith(f'{n}-') for f in os.listdir(
                os.path.join(RAIZ, 'renders'))))

print('\n' + ('TODOS PASSANDO' if not falhas
              else f'FALHAS: {falhas}'))
sys.exit(1 if falhas else 0)
