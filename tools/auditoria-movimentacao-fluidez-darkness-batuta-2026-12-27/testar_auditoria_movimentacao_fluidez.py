#!/usr/bin/env python3
"""Auditoria movimentacao/fluidez Darkness+Batuta (2026-12-27).

Prova: pose repetida consecutiva na fase ativa dos golpes, corrida
inicio/virar com a mesma pose 6-7 quadros, emenda do loop de
bloquear saltando dx/rot. Correcao so com pose existente, ticks/
hitbox/dano intactos.
"""
import re, os, sys
ROOT = os.path.expanduser('~/workspace/jogo-luta-3ds/mobile')
SRC = open(f'{ROOT}/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt').read()

def balanced(s, i):
    depth = 0
    for j in range(i, len(s)):
        if s[j] == '(': depth += 1
        elif s[j] == ')':
            depth -= 1
            if depth == 0: return s[i+1:j], j
    raise ValueError('parenteses')

clips = {}
for m in re.finditer(r'val (CLIP_\w+) by lazy \{ ClipAnim\("([^"]+)", listOf\(', SRC):
    body, end = balanced(SRC, m.end() - 1)
    frames = []
    for fm in re.finditer(r'QuadroAnim\("([^"]+)",\s*(\d+)', body):
        fbody, _ = balanced(body, body.index('(', fm.start()))
        def num(key, default=0.0):
            mm = re.search(r'\b' + key + r'\s*=\s*(-?[\d.]+)f?', fbody)
            return float(mm.group(1)) if mm else default
        frames.append(dict(pose=fm.group(1), ticks=int(fm.group(2)),
                           dx=num('dx'), dy=num('dy'), rot=num('rot'),
                           escY=num('escY', 1), hit=('hit =' in fbody)))
    clips[m.group(1)] = frames

falhas = []
def check(cond, msg):
    print(('OK   ' if cond else 'FALHA') + ' ' + msg)
    if not cond: falhas.append(msg)

def runs(fr):
    out, i = [], 0
    while i < len(fr):
        j = i
        while j + 1 < len(fr) and fr[j+1]['pose'] == fr[i]['pose']: j += 1
        if j > i: out.append((i, j, fr[i]['pose']))
        i = j + 1
    return out

def ativo(fr):
    idx = [k for k, f in enumerate(fr) if f['hit']]
    return fr[idx[0]:idx[-1]+1] if idx else []

# Inventario da dupla (nao pode encolher)
DARK = [n for n in clips if n.endswith('_DARKNESS') or n.startswith('CLIP_GARRA') or n.startswith('CLIP_TELEPORTE')]
BAT = [n for n in clips if n.endswith('_BATUTA') or n.startswith('CLIP_BATUTA_')]
check(len(DARK) == 64 and sum(len(clips[n]) for n in DARK) == 976, f'Darkness inventario 64 clips/976 quadros ({len(DARK)}/{sum(len(clips[n]) for n in DARK)})')
check(len(BAT) == 63 and sum(len(clips[n]) for n in BAT) == 928, f'Batuta inventario 63 clips/928 quadros ({len(BAT)}/{sum(len(clips[n]) for n in BAT)})')

# Golpes: fase ativa sem pose repetida consecutiva e com variedade
for n, minimo in [('CLIP_GARRA_BAIXA', 5), ('CLIP_GARRA_REKKA1', 5),
                  ('CLIP_TELEPORTE_SOMBRIO', 4), ('CLIP_GARRA_AEREA_CRUZADA', 4),
                  ('CLIP_GARRA_EMPURRAO_CD', 4), ('CLIP_GARRA_RECUO', 4),
                  ('CLIP_BATUTA_SOCO_PESADO', 5)]:
    fr, act = clips[n], ativo(clips[n])
    check(not [r for r in runs(fr) if r[1] - r[0] >= 2], f'{n} sem run>=3 ({runs(fr)})')
    check(len(set(f["pose"] for f in act)) >= minimo,
          f'{n} ativo distintas {len(set(f["pose"] for f in act))}/{len(act)} >= {minimo}')
check(clips['CLIP_BATUTA_SOCO_PESADO'][6]['pose'] == 't_soco_extensao',
      'soco pesado impacto e extensao, nao especial no chao')

# Corrida inicio/virar: sem a mesma pose 3+ quadros seguidos
for n in ['CLIP_CORRIDA_INICIO_DARKNESS', 'CLIP_CORRIDA_INICIO_PARADO_DARKNESS',
          'CLIP_VIRAR_CORRIDA_DARKNESS', 'CLIP_CORRIDA_INICIO_BATUTA',
          'CLIP_CORRIDA_INICIO_PARADO_BATUTA', 'CLIP_VIRAR_CORRIDA_BATUTA',
          'CLIP_POUSO_CORRIDA_DARKNESS', 'CLIP_FREDA_DARKNESS', 'CLIP_DASH_FRENTE_DARKNESS',
          'CLIP_POUSO_CORRIDA_BATUTA', 'CLIP_FREDA_BATUTA', 'CLIP_DASH_FRENTE_BATUTA']:
    check(not [r for r in runs(clips[n]) if r[1] - r[0] >= 2],
          f'{n} sem run>=3 ({runs(clips[n])})')

# Emenda do loop de bloquear (todos, defeito igual nos irmaos)
for n in sorted(clips):
    if re.match(r'CLIP_BLOQUEAR(_AGACHADO)?(_\w+)?$', n):
        fr = clips[n]; a, b = fr[-1], fr[0]
        check(abs(b['dx'] - a['dx']) <= 0.01 and abs(b['rot'] - a['rot']) <= 0.01,
              f'{n} emenda dx={abs(b["dx"]-a["dx"]):.2f} rot={abs(b["rot"]-a["rot"]):.2f}')

# Versao
gradle = open(f'{ROOT}/app/build.gradle.kts').read()
check('versionCode = 449' in gradle and 'versionName = "0.386.0"' in gradle, 'Mobile 0.386.0/code449')
check('VERSAO_JOGO = "0.386.0"' in SRC, 'VERSAO_JOGO 0.386.0')

print(f'\nFALHAS {len(falhas)}')
sys.exit(1 if falhas else 0)
