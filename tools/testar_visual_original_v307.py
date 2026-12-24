#!/usr/bin/env python3
"""Teste 0.30.7: visual original de volta (Alex/Nuscas/Mushi).

Confere versao, nomes originais das roupas (1 por lutador, sem
botao ROUPA), os 90 PNGs revertidos byte a byte dos backups
(Alex antes-paleto, Nuscas/Mushi antes-roupa-unica), Darkness/
Batuta/Piu intactos vs backup do estado 0.30.6, boca original
do Alex (igual ao backup de expressoes onde sobrepoe),
proporcao do Darkness (alturaEscala 1.02 + larguraEscala
medida 201/largura idle), 180 PNGs skin1 iguais assets/zip,
tempo 30/60/99/Infinito, Treino infinito, Assombrado de olhos
vermelhos e renders 184-191."""
import io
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
SPR = os.path.join(BASE, 'app/src/main/assets/sprites')

assert 'versionCode = 86' in GRADLE
assert 'versionName = "0.30.7"' in GRADLE
assert KT.count('"versão 0.30.7') == 3
assert 'Mobile 0.30.7 (VISUAL' in KT

# uma roupa so, nomes originais de volta
listas = re.findall(r'skins = listOf\(([^)]*)\)', KT)
esperadas = ['"Trevas Profundas"', '"Clássico"',
             '"Camiseta Verde"', '"Azul Detalhado"',
             '"Camisa Vermelha"', '"Bandana Azul"',
             '"Olhos Vermelhos"']
assert listas == esperadas, listas
assert '"ROUPA' not in KT
assert 'botoes["skinEsq"]' not in KT
assert 'val skin = 1' in KT and 'val skinCpu = 1' in KT

# proporcao do Darkness: altura 1.02 pra todos, largura medida
assert KT.count('alturaEscala = 1.02f') >= 7
for fator in ['larguraEscala = 1.0f', 'larguraEscala = 0.7336f',
              'larguraEscala = 0.8204f', 'larguraEscala = 0.7102f',
              'larguraEscala = 0.6931f']:
    assert fator in KT, fator
# largura idle x fator = 201 (Darkness) pra todos, medido
larg = {'guigo': 1.0, 'rodolpho': 0.7336, 'nuscas': 0.8204,
        'piu': 0.8204, 'mushi': 0.7102, 'alex': 0.6931}
for nome, fator in larg.items():
    im = Image.open(os.path.join(SPR, nome, 'skin1/idle.png'))
    assert abs(im.width * fator - 201) < 1.0, (nome, im.width)
    assert im.height == 440, (nome, im.size)

# assets: so skin1, 180 PNGs, iguais ao sprites.zip
arquivos = sorted(
    os.path.relpath(os.path.join(raiz, arq), SPR)
    for raiz, _, arqs in os.walk(SPR) for arq in arqs)
assert len(arquivos) == 180, len(arquivos)
assert all('/skin1/' in a.replace(os.sep, '/') for a in arquivos)
with zipfile.ZipFile(os.path.join(BASE, 'tools/sprites.zip')) as z:
    assert z.testzip() is None
    assert len(z.namelist()) == 180
    for nome in z.namelist():
        with open(os.path.join(
                SPR, nome.removeprefix('sprites/')), 'rb') as f:
            assert f.read() == z.read(nome), nome


def iguais_ao_backup(zip_path, pers):
    with zipfile.ZipFile(os.path.join(BASE, zip_path)) as z:
        assert z.testzip() is None
        nomes = sorted(
            n for n in z.namelist()
            if n.startswith(f'sprites/{pers}/skin1/'))
        assert len(nomes) == 30, (zip_path, pers, len(nomes))
        for nome in nomes:
            with open(os.path.join(
                    SPR, nome.removeprefix('sprites/')),
                    'rb') as f:
                assert f.read() == z.read(nome), nome


# revertidos byte a byte dos backups originais
iguais_ao_backup('tools/sprites-alex-antes-paleto-mafia.zip',
                 'alex')
iguais_ao_backup('tools/sprites-antes-roupa-unica.zip', 'nuscas')
iguais_ao_backup('tools/sprites-antes-roupa-unica.zip', 'mushi')
# mantidos byte a byte vs estado 0.30.6 (backup da reversao)
for pers in ['guigo', 'rodolpho', 'piu']:
    iguais_ao_backup('tools/sprites-antes-reversao-v307.zip', pers)

# boca original: Alex igual ao backup de expressoes na sobreposicao
with zipfile.ZipFile(os.path.join(
        BASE, 'tools/sprites-antes-expressoes.zip')) as z:
    sobrepoe = [n for n in z.namelist()
                if n.startswith('sprites/alex/skin1/')]
    assert len(sobrepoe) == 23, len(sobrepoe)
    for nome in sobrepoe:
        with open(os.path.join(
                SPR, nome.removeprefix('sprites/')), 'rb') as f:
            assert f.read() == z.read(nome), nome

# backup reversivel do estado 0.30.6 completo
with zipfile.ZipFile(os.path.join(
        BASE, 'tools/sprites-antes-reversao-v307.zip')) as z:
    assert z.testzip() is None
    assert len(z.namelist()) == 180

# tempo 30/60/99/Infinito + treino infinito + olhos vermelhos
assert '999' in KT and 'Infinito' in KT
m = re.search(r'fun corOlhosAssombrado\(skin: Int\): Int = (.+)',
              KT)
assert m and m.group(1).strip() == 'Color.rgb(255, 60, 60)', m

# renders novos existem
for n in range(184, 192):
    assert any(a.startswith(f'{n}-') for a in
               os.listdir(os.path.join(BASE, 'renders'))), n

print('OK 0.30.7: Alex/Nuscas/Mushi originais byte a byte, '
      'Darkness/Batuta/Piu intactos, proporcao do Darkness, '
      '180 PNGs skin1, uma roupa so')
