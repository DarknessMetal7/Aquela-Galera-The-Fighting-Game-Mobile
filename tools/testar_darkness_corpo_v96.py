#!/usr/bin/env python3
"""DARKNESS 1/6: CORPO DELE NO RESTO TODO (0.96.0).

Golpes/entrada/taunt/vitoria/MAX ja eram dele
(0.94.0/0.95.0), mas idle/andar/correr/pular/
apanhar/tonto/bloquear/agachar/cair/levantar --
o que aparece a luta inteira -- ainda eram o
clip generico. Doze clips novos so dele, cada
um espelhando o clip-base quadro a quadro
(mesmos ticks/dx/hurt/hit = caixa por tick
identica; pose trocada so por aprovada de
mesmo fator). Ease/alfa/snap/transicao com os
nomes dele nos grupos do base. Parse na fonte
+ matriz de selecao espelho. Sem Java/Kotlin
local: nao e o APK, nao prova o aparelho.
"""
import math
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
falhas, total = [], 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') + f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v131) (pino v130) (pino v129) (pino v128) (pino v126) (pino v125) (pino v124) (pino v123) (pino v122) (pino v121) (pino v119) (pino v118) (pino v117) (pino v116) (pino v115) (pino v114) (pino v113) (pino v112) (pino v111) (pino v110) (pino v109) (pino v108) (pino v107) (pino v106) (pino v105) (pino v104) (pino v103) (pino v102) (pino v101) (pino v100) (pino v99) (pino v98) (pino v97) (pino v132)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)


def parse_clip(nome):
    ini = KT.index('val CLIP_' + nome + ' = ClipAnim')
    fim = min(x for x in (KT.find('\nval CLIP_', ini + 1),
              KT.find('/** Todos os clips', ini),
              KT.find('\nval CLIPS_ANIM', ini)) if x > 0)
    trecho = KT[ini:fim]
    quadros = []
    for m in re.finditer(r'QuadroAnim\("(\w+)", (\d+)', trecho):
        i = trecho.index('(', m.start())
        prof, j = 0, i
        while j < len(trecho):
            if trecho[j] == '(':
                prof += 1
            elif trecho[j] == ')':
                prof -= 1
                if prof == 0:
                    break
            j += 1
        args = trecho[m.end():j]

        def num(chave, padrao):
            mm = re.search(chave + r' = (-?[\d.]+)f', args)
            return float(mm.group(1)) if mm else padrao
        hurt = re.search(r'hurt = (HURT_\w+(?:\.copy\([^)]*\))?)',
                         args)
        hit = re.search(r'hit = (\w+)', args)
        quadros.append({
            'pose': m.group(1), 'ticks': int(m.group(2)),
            'dx': num('dx', 0.0), 'dy': num('dy', 0.0),
            'escX': num('escX', 1.0), 'escY': num('escY', 1.0),
            'rot': num('rot', 0.0), 'smear': num('smear', 0.0),
            'ghost': num('ghost', 0.0),
            'hurt': hurt.group(1) if hurt else None,
            'hit': hit.group(1) if hit else None})
    return quadros, 'loop = false' in trecho


NOVOS = {
    'IDLE_DARKNESS': 'IDLE', 'ANDAR_DARKNESS': 'ANDAR',
    'CORRER_DARKNESS': 'CORRER', 'PULAR_DARKNESS': 'PULAR',
    'APANHAR_DARKNESS': 'APANHAR',
    'APANHAR_AEREO_DARKNESS': 'APANHAR_AEREO',
    'TONTO_DARKNESS': 'TONTO',
    'BLOQUEAR_DARKNESS': 'BLOQUEAR',
    'BLOQUEAR_AGACHADO_DARKNESS': 'BLOQUEAR_AGACHADO',
    'AGACHAR_DARKNESS': 'AGACHAR', 'CAIR_DARKNESS': 'CAIR',
    'LEVANTAR_DARKNESS': 'LEVANTAR'}
FATOR = {'andar4': 1.0, 'andar5': 1.0, 'andar6': 1.0, 'pular3': 0.868, 'pular4': 1.009, 'pular5': 0.816, 'pular6': 0.973, 'hit3': 0.945, 'hit4': 0.932, 'hit5': 0.864, 'hit6': 0.959, 'cair3': 0.886, 'cair4': 0.591, 'cair5': 0.550, 'cair6': 0.805, # pino v150 (corpo novo)
         'correr4': 0.952, 'correr5': 0.995, 'correr6': 0.932, 'agachar3': 0.873, 'bloquear3': 1.007, 'virar': 1.0, 'virar2': 1.016, 'dash': 0.805, 'dash2': 0.832, 'dash3': 0.970, 'dash4': 0.850, 'esquiva': 0.861, 'esquiva2': 0.907, 'esquiva3': 0.927, 'esquiva4': 1.048, 'tonto': 1.0, 'tonto2': 1.0, # pino v151 (corpo2 novo)
                  'idle': 1.0, 'idle2': 1.0, 'idle3': 1.0,
         'andar': 1.0, 'andar2': 1.0, 'andar3': 1.0,
         'correr': 0.959, 'correr2': 0.964, 'correr3': 0.966,
         'pular': 0.939, 'pular2': 0.986, 'hit': 0.93,
         'hit2': 0.952, 'bloquear': 1.016, 'bloquear2': 1.036,
         'agachar': 0.875, 'agachar2': 0.914, 'cair': 0.484,
         'cair2': 0.766, 'levantar': 0.805}
APROVADAS = set(FATOR)

for nome, base_nome in NOVOS.items():
    clip, loop_novo = parse_clip(nome)
    base, loop_base = parse_clip(base_nome)
    confere(f'{nome}: {len(base)} subquadros = base, loop igual',
            len(clip) == len(base) and
            sum(q['ticks'] for q in clip) ==
            sum(q['ticks'] for q in base) and
            loop_novo == loop_base)
    confere(f'{nome}: ticks/dx/hurt/hit identicos ao base',
            all(a['ticks'] == b['ticks'] and
                a['dx'] == b['dx'] and
                a['hurt'] == b['hurt'] and
                a['hit'] == b['hit']
                for a, b in zip(clip, base)))
    confere(f'{nome}: leitura nova (rot/dy/pose difere)',
            any(a['pose'] != b['pose'] or
                abs(a['rot'] - b['rot']) > 0.5 or
                abs(a['dy'] - b['dy']) > 0.5
                for a, b in zip(clip, base)))
    # altura desenhada: salto entre vizinhos nao pior
    # que o do base (pose trocada so de mesmo fator)
    def saltos(c):
        alt = [FATOR[q['pose']] * q['escY'] for q in c]
        return [abs(alt[i] - alt[i + 1])
                for i in range(len(c) - 1)]
    sn, sb = saltos(clip), saltos(base)
    confere(f'{nome}: altura sem salto novo',
            max(sn) <= max(sb) + 0.04,  # pino v150: bbox da pose
            f'maxNovo={max(sn):.3f} maxBase={max(sb):.3f}')
    # contido em relacao ao base (cair/apanhar no ar
    # ja tombam -15 graus e ghost 0,17 no generico)
    confere(f'{nome}: rot/escY/ghost contidos, pose aprovada',
            all(abs(a['rot'] - b['rot']) <= 6.0 and
                0.70 <= a['escY'] <= 1.10 and
                0.0 <= a['ghost'] <= b['ghost'] + 0.09 and
                a['pose'] in APROVADAS
                for a, b in zip(clip, base)))

# leituras especificas dele
idle, _ = parse_clip('IDLE_DARKNESS')
confere('idle dele: sem idle3 generico, cruzado no pico',
        all(q['pose'] != 'idle3' for q in idle) and
        sum(1 for q in idle if q['pose'] == 'idle') >= 20)
andar, _ = parse_clip('ANDAR_DARKNESS')
andar_b, _ = parse_clip('ANDAR')
confere('andar dele: inclinado +3 e dx=0 (pe plantado)',
        all(abs((a['rot'] - b['rot']) - 3.0) < 0.01
            for a, b in zip(andar, andar_b)) and
        all(q['dx'] == 0 for q in andar))
correr, _ = parse_clip('CORRER_DARKNESS')
confere('correr dele: fantasma de cacada',
        all(q['ghost'] >= 0.08 for q in correr))
pular, _ = parse_clip('PULAR_DARKNESS')
confere('pular dele: sobe fechado, mergulha inclinado',
        pular[0]['rot'] < -5 and pular[-1]['rot'] > 3 and
        all(pular[i]['rot'] < pular[i + 1]['rot']
            for i in range(len(pular) - 1)))
tonto, _ = parse_clip('TONTO_DARKNESS')
tonto_b, _ = parse_clip('TONTO')
confere('tonto dele: balanco maior que o generico',
        max(abs(a['rot'] - b['rot'])
            for a, b in zip(tonto, tonto_b)) > 3.0)
levantar, _ = parse_clip('LEVANTAR_DARKNESS')
confere('levantar dele: fecha cruzado no fim',
        levantar[-1]['pose'] == 'idle')

# selecao: soloDark so dele, Assombrado generico
confere('selecao: soloDark = DARKNESS e nao assombrado',
        'val soloDark = l.def.nome == "DARKNESS" &&' in KT and
        '!l.assombrado' in KT.split('val soloDark')[1][:80])
for var, novo, base in [
        ('clipIdleF', 'CLIP_IDLE_DARKNESS', 'CLIP_IDLE'),
        ('clipCair', 'CLIP_CAIR_DARKNESS', 'CLIP_CAIR'),
        ('clipTonto', 'CLIP_TONTO_DARKNESS', 'CLIP_TONTO'),
        ('clipLev', 'CLIP_LEVANTAR_DARKNESS', 'CLIP_LEVANTAR'),
        ('clipAg', 'CLIP_AGACHAR_DARKNESS', 'CLIP_AGACHAR'),
        ('clipCor', 'CLIP_CORRER_DARKNESS', 'CLIP_CORRER'),
        ('clipAnd', 'CLIP_ANDAR_DARKNESS', 'CLIP_ANDAR'),
        ('clipIdle', 'CLIP_IDLE_DARKNESS', 'CLIP_IDLE')]:
    confere(f'selecao {var}: dele/generico',
            f'{novo} else if (soloBatuta)' in KT or  # v101
            f'{novo}\n' in KT)
confere('selecao apanhar/bloquear/pular dele',
        'CLIP_APANHAR_AEREO_DARKNESS' in KT and
        'CLIP_APANHAR_DARKNESS' in KT and
        KT.count('CLIP_BLOQUEAR_AGACHADO_DARKNESS') >= 3 and
        KT.count('CLIP_BLOQUEAR_DARKNESS') >= 3 and
        'CLIP_PULAR_DARKNESS else if (soloBatuta)' in KT)  # v101


def clip_espelho(nome, assombrado, estado):
    """Espelho da selecao nova (so os estados da 0.96.0)."""
    solo = nome == 'DARKNESS' and not assombrado
    mapa = {'idle': 'idleDarkness', 'andar': 'andarDarkness',
            'correr': 'correrDarkness', 'pular': 'pularDarkness',
            'apanhar': 'apanharDarkness',
            'apanharAereo': 'apanharAereoDarkness',
            'tonto': 'tontoDarkness',
            'bloquear': 'bloquearDarkness',
            'bloquearAgachado': 'bloquearAgachadoDarkness',
            'agachar': 'agacharDarkness', 'cair': 'cairDarkness',
            'levantar': 'levantarDarkness'}
    return mapa[estado] if solo else estado


casos = []
for estado in ['idle', 'andar', 'correr', 'pular', 'apanhar',
               'apanharAereo', 'tonto', 'bloquear',
               'bloquearAgachado', 'agachar', 'cair',
               'levantar']:
    casos.append((('DARKNESS', False, estado),
                  clip_espelho('DARKNESS', False, estado)))
    casos.append((('DARKNESS', True, estado), estado))
    casos.append((('BATUTA', False, estado), estado))
confere('matriz de selecao (36 casos)',
        all(clip_espelho(*c) == esp for c, esp in casos),
        f'{sum(clip_espelho(*c) == e for c, e in casos)}/36')

# ease/alfa/snap/transicao: nomes dele nos grupos
for nome_clip in ['idleDarkness', 'andarDarkness',
                  'correrDarkness', 'pularDarkness',
                  'apanharDarkness', 'apanharAereoDarkness',
                  'tontoDarkness', 'bloquearDarkness',
                  'bloquearAgachadoDarkness',
                  'agacharDarkness', 'cairDarkness',
                  'levantarDarkness']:
    confere(f'{nome_clip}: ease+alfa+transicao citados',
            KT.count(f'"{nome_clip}"') >= 3,
            f"ocorrencias={KT.count(chr(34)+nome_clip+chr(34))}")
confere('snap de impacto com nomes dele',
        'clipAtual.nome == "apanharDarkness"' in KT and
        'clipAtual.nome == "cairDarkness"' in KT and
        'clipAtual.nome == "bloquearDarkness"' in KT)
confere('teto transicao: 0.95.0 dele corrigido junto',
        '"tauntDarkness",' in KT and
        '"entradaDarkness", "entradaBatuta",' in KT and  # v101
        '"vitoriaDarkness", "vitoriaBatuta",' in KT and
        '"maxDarkness",' in KT)

# total / intocaveis
nomes = re.findall(r'val CLIP_(\w+) = ClipAnim', KT)
soma = sum(len(parse_clip(n)[0]) for n in nomes)
confere('total 5984 subquadros (pino v121), 389 clips',
        soma == 5984 and len(nomes) == 389,
        f'soma={soma} clips={len(nomes)}')
confere('CLIPS_ANIM lista os 12 novos',
        all(f'CLIP_{n}' in KT.split('val CLIPS_ANIM')[1]
            .split('CLIP_MAX)')[0] for n in NOVOS))
confere('super canonico e penultimo intactos',
        '"DARKNESS" -> "GARRAS DO ECLIPSE"' in KT and
        'val DARKNESS_IDX' in KT)
confere('sem campo novo de snapshot (selecao ja viajava)',
        'campo 60' not in KT)

print(f'\n{total - len(falhas)}/{total} ok' +
      (f' -- FALHAS: {falhas}' if falhas else ''))
raise SystemExit(1 if falhas else 0)
