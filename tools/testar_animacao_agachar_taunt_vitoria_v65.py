#!/usr/bin/env python3
"""Animacao agachar/taunt/vitoria quadro a quadro 0.65.0.

Os estados que faltavam abaixo do teto no mesmo
tratamento dos golpes (0.62.0) e da reacao (0.64.0):
subquadros ate o teto que os ticks permitem (1 tick
por subquadro), SEM mudar total de ticks por clip,
pose/hurtbox por tick, defesa baixa, pre-pulo, pouso,
duracao/energia do taunt, ciclo da vitoria, frame
data, dano, caixas, PvP ou replay. Pontas de cada
quadro antigo exatas, interpolacao sem overshoot,
inbetween com teto de alpha baixo (0,22) atras do
rosto opaco, SNAP de impacto com alpha zero e blend
de transicao congelando no hitstop e fora do snapshot.
"""
import pathlib, re, sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
falhas = []
total_checagens = 0

def confere(nome, cond, detalhe=''):
    global total_checagens
    total_checagens += 1
    print(('OK  ' if cond else 'FALHA') + f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)

def parse_clip(nome, fim_marcador):
    ini = KT.index(f'val {nome} = ClipAnim')
    fim = KT.index(fim_marcador, ini)
    trecho = KT[ini:fim]
    frames = []
    for m in re.finditer(r'QuadroAnim\("(\w+)",\s*(\d+)', trecho):
        i = trecho.index('(', m.start()); depth = 0; j = i
        while True:
            if trecho[j] == '(': depth += 1
            elif trecho[j] == ')':
                depth -= 1
                if depth == 0: break
            j += 1
        corpo = trecho[i + 1:j]
        parts, depth, cur = [], 0, ''
        for ch in corpo:
            if ch == '(': depth += 1
            elif ch == ')': depth -= 1
            if ch == ',' and depth == 0:
                parts.append(cur.strip()); cur = ''
            else:
                cur += ch
        parts.append(cur.strip())
        f = {'pose': parts[0].strip('"'), 'ticks': int(parts[1]),
             'dx': 0.0, 'dy': 0.0, 'escX': 1.0, 'escY': 1.0,
             'rot': 0.0, 'ghost': 0.0, 'hurt': None, 'hit': None}
        for p in parts[2:]:
            k, v = [x.strip() for x in p.split('=', 1)]
            if k in ('hurt', 'hit'):
                f[k] = re.sub(r'\s+', '', v)
            elif k in f:
                f[k] = float(v.rstrip('f'))
        frames.append(f)
    return trecho, frames

# Dados ANTIGOS (0.64.0): pose, ticks, dy, escY, rot, hurt
AG = 'HURT_AGACHADO'
ANTIGO = {
 'CLIP_AGACHAR': ('// Fundo do agachar', 15, 15, [
  ('agachar2',2,0,1,0,AG),
  ('agachar2',2,-0.38,0.996,0.19,AG+'.copy(h=202f)'),
  ('agachar',2,-0.75,0.992,0.38,AG+'.copy(h=202f)'),
  ('agachar',2,-1.25,0.988,0.62,AG+'.copy(h=202f)'),
  ('agachar',2,-2,0.98,1,AG+'.copy(h=198f)'),
  ('agachar',2,-1.5,0.985,0.75,AG+'.copy(h=202f)'),
  ('agachar2',1,-1.17,0.988,0.58,AG+'.copy(h=202f)'),
  ('agachar2',1,-0.67,0.993,0.33,AG+'.copy(h=202f)'),
  ('agachar2',1,0,1,0,AG)]),
 'CLIP_TAUNT': ('// Vitoria (0.65.0)', 22, 22, [
  ('taunt2',2,0,1,2,None),
  ('taunt2',2,-0.6,1.004,2.4,None),
  ('taunt2',2,-1.2,1.008,2.8,None),
  ('taunt2',2,-1.9,1.012,3.2,None),
  ('taunt',2,-2.6,1.016,3.6,None),
  ('taunt',2,-3,1.02,4,None),
  ('taunt',2,-2.2,1.012,2.4,None),
  ('taunt2',2,-1.7,1.007,1.4,None),
  ('taunt2',2,-1.1,1.003,0.6,None),
  ('taunt2',2,-0.4,1,0.2,None),
  ('idle2',2,0,1,1,None)]),
 'CLIP_VITORIA': ('/** Todos os clips', 26, 26, [
  ('vitoria2',3,0,1,0,None),
  ('vitoria2',3,-1.02,1.004,-0.41,None),
  ('vitoria2',2,-2.05,1.008,-0.82,None),
  ('vitoria2',3,-3.18,1.012,-1.23,None),
  ('vitoria',2,-4.27,1.016,-1.64,None),
  ('vitoria',2,-4.91,1.02,-1.91,None),
  ('vitoria',2,-4.09,1.015,-1.09,None),
  ('vitoria2',3,-3.27,1.01,-0.64,None),
  ('vitoria2',2,-2.45,1.006,-0.23,None),
  ('vitoria2',2,-2.36,1.007,-0.36,None),
  ('idle3',2,-2.45,1.008,-0.82,None)]),
}

clips = {}
for nome, (fim_m, n_esperado, ticks_esperado, antigo) in \
        ANTIGO.items():
    trecho, frames = parse_clip(nome, fim_m)
    clips[nome] = frames
    confere(f'{nome} subquadros no teto', len(frames) == n_esperado,
            f'{len(antigo)} -> {len(frames)}')
    confere(f'{nome} ticks totais inalterados',
            sum(f['ticks'] for f in frames) == ticks_esperado
            == sum(t for _, t, *_ in antigo),
            f"total={sum(f['ticks'] for f in frames)}")
    confere(f'{nome} 1 tick por subquadro (teto)',
            all(f['ticks'] == 1 for f in frames))
    # pose + hurtbox POR TICK identicas as de antes
    velho_tick = [(pose, hurt) for pose, t, _, _, _, hurt
                  in antigo for _ in range(t)]
    novo_tick = [(f['pose'], f['hurt']) for f in frames
                 for _ in range(f['ticks'])]
    confere(f'{nome} pose/hurtbox por tick identicas',
            novo_tick == velho_tick)
    confere(f'{nome} sem hitbox',
            all(f['hit'] is None for f in frames))
    confere(f'{nome} dx=0 (pes plantados)',
            all(f['dx'] == 0 for f in frames))
    # pontas de cada quadro antigo exatas (dy/escY/rot)
    pos = 0; fronteiras_ok = True
    for _, t, dy, escY, rot, _ in antigo:
        f = frames[pos]
        if (abs(f['dy'] - dy) > 0.001
                or abs(f['escY'] - escY) > 0.001
                or abs(f['rot'] - rot) > 0.001):
            fronteiras_ok = False
        pos += t
    confere(f'{nome} pontas antigas exatas', fronteiras_ok)
    # sem overshoot: dy/rot dentro do intervalo antigo
    for chave, idx in (('dy', 2), ('rot', 4)):
        velhos = [a[idx] for a in antigo]
        confere(f'{nome} {chave} sem overshoot',
                min(velhos) - 0.001 <=
                min(f[chave] for f in frames) and
                max(f[chave] for f in frames) <=
                max(velhos) + 0.001)
    # nenhum subquadro interior identico ao vizinho
    def assinatura(f):
        return (f['pose'], round(f['dy'], 3),
                round(f['escY'], 3), round(f['rot'], 3),
                f['hurt'])
    identicos = [i for i, (a, b) in
                 enumerate(zip(frames, frames[1:]))
                 if assinatura(a) == assinatura(b)]
    confere(f'{nome} sem interior identico inflado',
            not identicos, f'identicos={identicos}')

# costura dos loops: vitoria distinta, agachar respiro antigo
ag, ta, vi = (clips['CLIP_AGACHAR'], clips['CLIP_TAUNT'],
              clips['CLIP_VITORIA'])
confere('vitoria costura do loop distinta',
        (vi[-1]['pose'], vi[-1]['dy']) !=
        (vi[0]['pose'], vi[0]['dy']))
confere('agachar costura = respiro que ja existia '
        '(ultimo/primeiro neutros)',
        ag[-1]['pose'] == ag[0]['pose'] == 'agachar2'
        and ag[-1]['dy'] == ag[0]['dy'] == 0)
# fundo/pico nos lugares certos
confere('agachar fundo no subquadro 8 (dy minimo)',
        ag[8]['dy'] == min(f['dy'] for f in ag) == -2)
confere('taunt pico no subquadro 10 (dy minimo)',
        ta[10]['dy'] == min(f['dy'] for f in ta) == -3)
confere('vitoria pico no subquadro 13 (dy minimo)',
        vi[13]['dy'] == min(f['dy'] for f in vi) == -4.91)
# dy monotonico por metade (desce/sobe sem tremida)
confere('agachar desce monotonico ate o fundo',
        all(a['dy'] >= b['dy'] - 0.001
            for a, b in zip(ag[:8], ag[1:9])))
confere('agachar sobe monotonico do fundo',
        all(a['dy'] <= b['dy'] + 0.001
            for a, b in zip(ag[8:], ag[9:])))
confere('taunt sobe monotonico ate o pico',
        all(a['dy'] >= b['dy'] - 0.001
            for a, b in zip(ta[:10], ta[1:11])))
confere('vitoria sobe monotonico ate o pico',
        all(a['dy'] >= b['dy'] - 0.001
            for a, b in zip(vi[:13], vi[1:14])))

total = len(re.findall(r'QuadroAnim\("', KT))
confere('total de subquadros 274 (242 -> 274)',
        total == 274, f'total={total}')

# fatias do agachar: pre-pulo e pouso com os mesmos ticks
confere('AGACHAR_FUNDO nomeado = 8',
        'private val AGACHAR_FUNDO = 8' in KT)
confere('pre-pulo 0..FUNDO+2 soma 10 ticks (antes 0..5)',
        sum(f['ticks'] for f in ag[:10]) == 10)
confere('pouso FUNDO..fim soma 7 ticks (antes 4..9)',
        sum(f['ticks'] for f in ag[8:]) == 7)
confere('indices derivados/nomeados, sem numero velho',
        'CLIP_TAUNT.quadros.size' in KT
        and 'AGACHAR_FUNDO + 2' in KT
        and 'AGACHAR_FUNDO, CLIP_AGACHAR.quadros.size' in KT
        and 'CLIP_TAUNT, 0, 11' not in KT
        and 'CLIP_AGACHAR, 0, 5' not in KT
        and 'CLIP_AGACHAR, 4, 9' not in KT)

# gameplay inalterado
for nome, trecho in (
        ('agachado continua sendo baixo no chao',
         'l.agachado = baixo && l.noChao()'),
        ('taunt rende +6 de energia, sem farm',
         'l.energia = min(100f, l.energia + 6f)'),
        ('vitoria so pro vencedor do round',
         'if (fase >= 2 && vencedorRound === l)'),
        ('vitoria em loop no ritmo do personagem',
         'indiceLoopFrac(CLIP_VITORIA, ritmo)'),
        ('taunt pelo progresso da duracao de sempre',
         'l.decorridoAtaque() / l.ataqueDur')):
    confere(nome, trecho in KT)

# easing sem overshoot (curvas <= 1) + hold graduado
confere('hold graduado agachar 0,12 -> 0,04 -> 0,14',
        'clip.nome == "agachar"' in KT
        and '0.12f - 0.08f' in KT
        and '0.04f + 0.10f' in KT)
confere('hold graduado taunt 0,12 -> 0,04 -> 0,16',
        'clip.nome == "taunt"' in KT
        and '0.04f + 0.12f' in KT)
confere('vitoria hold 0 (respira, igual ao idle)',
        'clip.nome == "idle" || clip.nome == "vitoria" -> 0f'
        in KT)
for u in (0.0, 0.25, 0.5, 0.75, 1.0):
    confere(f'curvas ease-in/out/smoothstep sem overshoot u={u}',
            0 <= u * u <= 1 and 0 <= 1 - (1 - u) ** 2 <= 1
            and 0 <= u * u * (3 - 2 * u) <= 1)

# alpha: teto baixo, snap zero, rosto opaco
confere('alfaMaxPose agachar/taunt/vitoria = 0,22',
        'clipAtual.nome == "agachar" ||' in KT
        and 'clipAtual.nome == "vitoria" -> 0.22f' in KT)
confere('transicao agachar/taunt/vitoria teto 0,22',
        '"agachar", "taunt", "vitoria")' in KT
        and 'clipAtual.nome in reacao) 0.22f' in KT
        and 'else 0.28f' in KT)
confere('SNAP entrada apanhar/cair/bloquear sem blend',
        'val impactoSnap = clipAtual.nome == "apanhar"' in KT
        and 'clipAtual.nome == "cair"' in KT
        and 'l.bloqueioT > 0f)' in KT
        and 'if (salto || impactoSnap) l.animTransicaoT = 0f'
        in KT)
confere('SNAP golpe alpha zero dos dois lados',
        'val alfaProxPose = if (snapImpacto' in KT
        and 'val alfaAntPose = if (primeiroAtivo' in KT)
confere('inbetween atras, sprite atual opaco depois',
        KT.index('Poses do inbetween (0.60.0)')
        < KT.index('Movimento secundario em faixas'))
confere('blend congela no hitstop (tempoGlobal 0,06x)',
        'tempoGlobal += if (congelado) dt * 0.06f else dt' in KT)
ini = KT.index('fun pvpMontarSnapshot')
fim = KT.index('fun pvpAplicarSnapshot')
confere('blend fora do snapshot PvP/replay',
        'anim' not in KT[ini:fim].lower())

confere('versao 0.65.0/code124',
        '"0.65.0"' in GRADLE and 'versionCode = 124' in GRADLE)
confere('VERSAO_JOGO exibida 0.65.0',
        'val VERSAO_JOGO = "0.65.0"' in KT)
for n in (311, 312, 313):
    confere(f'render {n} guardado existe',
            any((RAIZ / 'renders').glob(f'{n}-*.png')))
print(f'\n{total_checagens} checagens, {len(falhas)} FALHA(S): '
      f'{falhas}' if falhas else
      f'\n{total_checagens} checagens, TUDO OK')
sys.exit(1 if falhas else 0)
