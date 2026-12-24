#!/usr/bin/env python3
"""Teste 0.30.8: auditoria limpa (opcoes salvas, botao voltar,
GARRA do Darkness, boneco do treino) + regras travadas
(pt-BR, KOF, proporcao Darkness, visual original, 1 roupa,
HUD A, tempo nas opcoes, logo A/icone intactos, sem raposa
nem bola roxa) + renders-espelho 196-200."""
import hashlib
import os
import zipfile

BASE = os.path.join(os.path.dirname(__file__), '..')
KT = open(os.path.join(
    BASE, 'app/src/main/java/br/com/darknessmetal7/'
    'guigofighters/MainActivity.kt')).read()
GRADLE = open(os.path.join(BASE, 'app/build.gradle.kts')).read()
falhas = []


def ok(cond, nome):
    print(('OK  ' if cond else 'FALHA ') + nome)
    if not cond:
        falhas.append(nome)


ok('versionCode = 87' in GRADLE and '"0.30.8"' in GRADLE,
   'versao 0.30.8 code 87')
ok('Mobile 0.30.8' in KT, 'cabecalho 0.30.8')

# Opcoes salvas
for chave in ('op_tempo', 'op_dificuldade', 'op_som', 'op_musica',
              'op_cenario', 'op_hitbox', 'op_boneco'):
    ok(KT.count(f'"{chave}"') == 2, f'opcao salva {chave}')
ok('carregarOpcoes()\n        carregarRecordes()' in KT,
   'carrega opcoes no init')
ok('salvarOpcoes() // 0.30.8' in KT, 'salva ao tocar nas opcoes')
ok('tempo in listOf(30, 60, 99,' in KT,
   'tempo salvo validado 30/60/99/Infinito')
ok('30 -> 60; 60 -> 99' in KT and '99 -> TEMPO_INFINITO' in KT,
   'tempo nas opcoes 30/60/99/Infinito')

# Botao voltar Android
ok('fun voltarAndroid(): Boolean' in KT, 'voltarAndroid existe')
ok('OnBackInvokedDispatcher.PRIORITY_DEFAULT' in KT,
   'voltar Android 13+')
ok('override fun onBackPressed()' in KT, 'voltar Android antigo')
ok('Tela.TITULO -> return false' in KT, 'so fecha no titulo')
ok('else -> apertar("pausa")' in KT, 'voltar pausa na luta')

# Darkness GARRA nunca SOCO no botao/comandos
ok('if (defLocal.nome == "DARKNESS") "GARRA" else "SOCO"' in KT,
   'botao GARRA pro Darkness/Assombrado copiando')
ok('"DARKNESS: GARRA rasgo pra baixo' in KT,
   'comandos GARRA do Darkness')

# Boneco do treino
ok('"Boneco no treino"' in KT, 'opcao boneco no treino')
ok('bonecoTreino = (bonecoTreino + 1) % 3' in KT,
   'boneco Parado/Defende/CPU')
ok('modo == Modo.TREINO && bonecoTreino != 2' in KT,
   'boneco CPU usa a CPU de verdade')
ok('j2.defendendo = bonecoTreino == 1' in KT,
   'boneco Defende com guarda real')
ok('j1.energia = min(100f, j1.energia + dt * 25f)' in KT,
   'energia recarrega no treino')
ok('for (i in 0..6)' in KT and '118f + i * 48f' in KT,
   'opcoes 7 linhas cabem na tela')

# Regras travadas
ok(KT.count('alturaEscala = 1.02f') >= 1, 'proporcao Darkness')
for roupa in ('"Bandana Azul"', '"Camiseta Verde"',
              '"Camisa Vermelha"'):
    ok(roupa in KT, f'visual original {roupa}')
ok('skins = listOf(' in KT and 'skin2' not in KT.split(
    'val LUTADORES')[1].split(')')[0], 'uma roupa so (skin1)')
ok('RectF(24f, 62f, 104f, 142f)' in KT and
   'RectF(856f, 62f, 936f, 142f)' in KT, 'HUD retrato Opcao A')
ok('botaoEspecial = "GARRAS"' in KT, 'especial GARRAS')
# sem raposa/bola roxa fora dos comentarios historicos
codigo = '\n'.join(l for l in KT.splitlines()
                   if not l.strip().startswith(('*', '//')))
ok('raposa' not in codigo.lower(), 'sem raposa no codigo')
ok('bola roxa' not in codigo.lower(), 'sem bola roxa no codigo')

# Assets: 180 PNGs skin1, logo/icone presentes
spr = os.path.join(BASE, 'app/src/main/assets/sprites')
pngs = [os.path.join(r, f) for r, _, fs in os.walk(spr)
        for f in fs if f.endswith('.png')]
ok(len(pngs) == 180, f'180 PNGs skin1 ({len(pngs)})')
ok(all('skin1' in p for p in pngs), 'so skin1 nos assets')
with zipfile.ZipFile(os.path.join(BASE, 'tools/sprites.zip')) as z:
    nomes = [n for n in z.namelist() if n.endswith('.png')]
ok(len(nomes) == 180 and all('skin1' in n for n in nomes),
   'sprites.zip 180 skin1')
for rel in ('app/src/main/assets/logo.png',
            'app/src/main/res/mipmap-xxxhdpi/ic_launcher.png'):
    caminho = os.path.join(BASE, rel)
    ok(os.path.getsize(caminho) > 1000, f'logo/icone {rel}')

# Renders 196-200 existem e sao 960x540
from PIL import Image
for nome in ('196-opcoes-salvas-boneco-treino.png',
             '197-treino-boneco-defende-garra.png',
             '198-treino-boneco-cpu-mushi-alex.png',
             '199-pausa-botao-voltar-piu-nuscas.png',
             '200-assombrado-copia-garra-piu.png'):
    caminho = os.path.join(BASE, 'renders', nome)
    ok(os.path.exists(caminho) and
       Image.open(caminho).size == (960, 540), f'render {nome}')

print()
if falhas:
    print(f'{len(falhas)} FALHA(S): {falhas}')
    raise SystemExit(1)
print('OK 0.30.8: opcoes salvas, voltar pausa, GARRA, boneco '
      'do treino, regras travadas, renders 196-200')
