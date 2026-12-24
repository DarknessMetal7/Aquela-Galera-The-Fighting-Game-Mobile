#!/usr/bin/env python3
"""Teste 0.30.6: uma roupa so por personagem.

Confere versao, listas de 1 nome, selecao sem botao ROUPA,
CPU/attract/PvP sempre skin 1, Assombrado de olhos vermelhos
fixos, assets/sprites.zip so com skin1 (180 PNGs) iguais entre
si, Darkness/Batuta byte a byte iguais ao backup das 900 e
Alex/Mushi/Nuscas/Piu alterados nas 30 poses sem mudar o
tamanho dos sprites. Workflow esperando 180."""
import os
import re
import zipfile

from PIL import Image

BASE = os.path.join(os.path.dirname(__file__), '..')
KT = open(os.path.join(
    BASE, 'app/src/main/java/br/com/darknessmetal7/'
    'guigofighters/MainActivity.kt'), encoding='utf-8').read()
GRADLE = open(os.path.join(BASE, 'app/build.gradle.kts'),
              encoding='utf-8').read()
WF = open(os.path.join(BASE, '.github/workflows/build.yml'),
          encoding='utf-8').read()
SPR = os.path.join(BASE, 'app/src/main/assets/sprites')

assert 'versionCode = 85' in GRADLE
assert 'versionName = "0.30.6"' in GRADLE
assert KT.count('"versão 0.30.6') == 3
assert 'Mobile 0.30.6 (UMA ROUPA' in KT

# listas com exatamente 1 nome, os nomes da roupa unica
listas = re.findall(r'skins = listOf\(([^)]*)\)', KT)
assert len(listas) == 7, listas
esperadas = ['"Trevas Profundas"', '"Clássico"',
             '"Casaco e Touca"', '"Azul Detalhado"',
             '"Tatuador Vermelho e Preto"',
             '"Paletó e Chapéu de Máfia"', '"Olhos Vermelhos"']
assert listas == esperadas, listas

# sem botao ROUPA nem handler/prioridade de troca de skin
assert '"ROUPA' not in KT
assert 'botoes["skinEsq"]' not in KT
assert 'botoes["skinDir"]' not in KT
assert 'nome == "skinEsq"' not in KT
assert 'startsWith("skin")' not in KT

# nada sorteia skin; selecao/CPU/attract sempre 1
assert 'Random.nextInt' not in ''.join(
    linha for linha in KT.splitlines() if 'skins.size' in linha)
assert 'val skin = 1' in KT and 'val skinCpu = 1' in KT
assert 'equipeSkinsCpu.add(1)' in KT
assert 'skinEscolhida[selJogador] = 1' in KT
assert 'Lutador(LUTADORES[indice], x, lado, 1)' in KT
assert 'Lutador(LUTADORES[estilo], x, lado, 1)' in KT
# PvP: qualquer skin recebida e limitada a 1
assert KT.count('1, 1)') >= 3

# Assombrado: olhos vermelhos fixos pra qualquer skin
m = re.search(r'fun corOlhosAssombrado\(skin: Int\): Int = (.+)', KT)
assert m and m.group(1).strip() == 'Color.rgb(255, 60, 60)', m

# assets: so skin1, 6 x 30 = 180, iguais ao sprites.zip
arquivos = sorted(
    os.path.relpath(os.path.join(raiz, arq), SPR)
    for raiz, _, arqs in os.walk(SPR) for arq in arqs)
assert len(arquivos) == 180, len(arquivos)
assert all('/skin1/' in a.replace(os.sep, '/') for a in arquivos)
with zipfile.ZipFile(os.path.join(BASE, 'tools/sprites.zip')) as z:
    assert z.testzip() is None
    nomes_zip = sorted(z.namelist())
    assert len(nomes_zip) == 180
    for nome in nomes_zip:
        with open(os.path.join(SPR, nome.removeprefix('sprites/')), 'rb') as f:
            assert f.read() == z.read(nome), nome

# backup reversivel das 900 + comparacao pose a pose
with zipfile.ZipFile(os.path.join(
        BASE, 'tools/sprites-antes-roupa-unica.zip')) as z:
    assert z.testzip() is None
    assert len(z.namelist()) == 900
    for nome in ['guigo', 'rodolpho']:
        for pose in range(30):
            arq = sorted(n for n in z.namelist()
                         if n.startswith(f'sprites/{nome}/skin1/'))[pose]
            with open(os.path.join(SPR, arq.removeprefix('sprites/')), 'rb') as f:
                assert f.read() == z.read(arq), arq
    for nome in ['alex', 'mushi', 'nuscas', 'piu']:
        antes = sorted(n for n in z.namelist()
                       if n.startswith(f'sprites/{nome}/skin1/'))
        assert len(antes) == 30
        for arq in antes:
            with open(os.path.join(SPR, arq.removeprefix('sprites/')), 'rb') as f:
                novo = f.read()
            assert novo != z.read(arq), arq
            import io
            assert (Image.open(io.BytesIO(novo)).size ==
                    Image.open(io.BytesIO(z.read(arq))).size), arq

# workflow espera 180
assert '-ne 180' in WF and 'esperado: 180' in WF
assert '-ne 900' not in WF

# renders novos existem
for n in range(175, 184):
    assert any(a.startswith(f'{n}-') for a in
               os.listdir(os.path.join(BASE, 'renders'))), n

print('OK 0.30.6: roupa unica, sem botao ROUPA, sempre skin 1, '
      '180 PNGs skin1, Darkness/Batuta intactos')
