#!/usr/bin/env python3
"""Auditoria desempenho/memoria 2026-12-27 (host, nao e aparelho).
Prova: preload Mobile nao tenta pose inexistente na pasta do
lutador (lista do Batuta na pasta do Darkness = 96 tentativas
inuteis + 96 poses do Batuta sem preload) e o filtro por
assets.list pula a generica que nao existe na pasta."""
import re, os, sys
base = os.path.expanduser('~/workspace/jogo-luta-3ds/mobile')
src = open(f'{base}/app/src/main/java/br/com/darknessmetal7/'
           'guigofighters/MainActivity.kt').read()
lists = {}
for m in re.finditer(r'private val (POSES_PRELOAD\w*)\s*'
                     r'(?::[^=]+)?=\s*listOf\((.*?)\)\n', src, re.S):
    lists[m.group(1)] = re.findall(r'"([^"]+)"', m.group(2))
seg = src[src.index('val listas = defs.map'):
          src.index('def to todas.distinct()')]
mapping = {}
for m in re.finditer(r'"(\w+)" -> (.*?)(?=\n                    '
                     r'"\w+" ->|\n                    else ->)',
                     seg, re.S):
    mapping[m.group(1)] = re.findall(r'POSES_PRELOAD\w*', m.group(2))
assets = f'{base}/app/src/main/assets/sprites'
falhas = 0
def checa(nome, ok):
    global falhas
    print(('OK  ' if ok else 'FALHA'), nome)
    if not ok: falhas += 1
# listas bt7..bt10 so na pasta rodolpho
for n in ('POSES_PRELOAD_TRIPLO7_BATUTA','POSES_PRELOAD_TRIPLO8_BATUTA',
          'POSES_PRELOAD_TRIPLO9_BATUTA','POSES_PRELOAD_TRIPLO10_BATUTA'):
    checa(f'{n} fora do guigo', n not in mapping.get('guigo', []))
    checa(f'{n} no rodolpho', n in mapping.get('rodolpho', []))
    checa(f'{n} 24 poses existem em rodolpho',
          len(lists.get(n, [])) == 24 and all(
              os.path.exists(f'{assets}/rodolpho/skin1/{p}.png')
              for p in lists[n]))
# filtro de existencia no preload
checa('filtro assets.list no preload',
      '"sprites/${def.pasta}/skin1"' in src and 'context.assets.list(' in src)
checa('preload filtra pela lista da pasta',
      'filter { it in existentes }' in src)
# tetos existentes (nao regredir)
checa('teto cache sprites adaptativo', 'tetoCacheAdaptativo' in src)
checa('orcamento preload 92%', 'TETO_CACHE_SPRITES * 92L / 100L' in src)
print('FALHAS', falhas)
sys.exit(1 if falhas else 0)
