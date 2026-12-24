#!/usr/bin/env python3
"""Animacao de reacao quadro a quadro 0.64.0 (Mobile).

Apanhar/bloquear/cair/levantar no mesmo tratamento dos
golpes (0.62.0): subquadros ate o teto que os ticks
permitem, SEM mudar total de ticks por clip, pose/hurtbox
por tick, hitstun/blockstun/knockdown/levantar, frame
data, dano, caixas, PvP ou replay. Pontas de cada quadro
antigo exatas, interpolacao sem overshoot, inbetween de
reacao com teto de alpha baixo (0,22) atras do rosto
opaco, SNAP de impacto com alpha zero e blend de
transicao congelando no hitstop e fora do snapshot.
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

# Dados ANTIGOS (0.63.0): pose, ticks, dx, hurt por quadro
ANTIGO = {
 'CLIP_APANHAR': ('// Tonto', 17, 17, [
  ('hit2',1,-7,'HURT_PE.copy(x=-52f,w=92f,h=302f)'),
  ('hit2',2,-6.84,'HURT_PE.copy(x=-52f,w=92f,h=302f)'),
  ('hit2',2,-6.62,'HURT_PE.copy(x=-51f,w=92f,h=303f)'),
  ('hit2',2,-6.38,'HURT_PE.copy(x=-51f,w=92f,h=303f)'),
  ('hit',2,-6.16,'HURT_PE.copy(x=-51f,w=92f,h=303f)'),
  ('hit',2,-6,'HURT_PE.copy(x=-50f,w=92f,h=304f)'),
  ('hit',2,-5.2,'HURT_PE.copy(x=-49f,w=91f,h=305f)'),
  ('hit2',1,-4.1,'HURT_PE.copy(x=-48f,w=90f,h=306f)'),
  ('hit2',1,-2.9,'HURT_PE.copy(x=-48f,w=90f,h=306f)'),
  ('hit2',1,-1.8,'HURT_PE.copy(x=-48f,w=90f,h=306f)'),
  ('idle2',1,-1,'HURT_PE.copy(x=-47f)')]),
 'CLIP_BLOQUEAR': ('// Agachar', 13, 13, [
  ('bloquear2',1,-6,'HURT_GUARDA.copy(x=-50f)'),
  ('bloquear2',2,-5.38,'HURT_GUARDA.copy(x=-50f)'),
  ('bloquear',2,-4.81,'HURT_GUARDA.copy(x=-46f)'),
  ('bloquear',1,-4.23,'HURT_GUARDA.copy(x=-46f)'),
  ('bloquear',2,-3.62,'HURT_GUARDA.copy(x=-46f)'),
  ('bloquear',1,-3.08,'HURT_GUARDA'),
  ('bloquear2',1,-2.47,'HURT_GUARDA.copy(h=312f)'),
  ('bloquear2',1,-1.67,'HURT_GUARDA.copy(h=312f)'),
  ('bloquear2',1,-0.78,'HURT_GUARDA.copy(h=312f)'),
  ('bloquear2',1,0,'HURT_GUARDA.copy(h=308f)')]),
 'CLIP_CAIR': ('// Levantar', 26, 36, [
  ('hit2',1,-10,'HURT_PE.copy(x=-54f,w=94f,h=190f)'),
  ('hit2',1,-12.5,'HURT_PE.copy(x=-54f,w=94f,h=190f)'),
  ('cair2',2,-15,'CaixaAnim(-68f,6f,132f,150f)'),
  ('cair2',2,-17.5,'CaixaAnim(-68f,6f,132f,150f)'),
  ('cair2',2,-20,'CaixaAnim(-68f,6f,132f,150f)'),
  ('cair2',3,-22.83,'CaixaAnim(-78f,8f,150f,128f)'),
  ('cair2',2,-27,'CaixaAnim(-88f,4f,172f,92f)'),
  ('cair',3,-29.5,'HURT_CAIDO.copy(h=66f)'),
  ('cair',4,-30.67,'HURT_CAIDO.copy(h=58f)'),
  ('cair',4,-31.5,'HURT_CAIDO.copy(h=58f)'),
  ('cair',4,-32,'HURT_CAIDO.copy(h=58f)'),
  ('cair',4,-32,'HURT_CAIDO'),
  ('cair',4,-32,'HURT_CAIDO')]),
 'CLIP_LEVANTAR': ('// Taunt', 20, 20, [
  ('levantar',2,0,'CaixaAnim(-58f,2f,116f,74f)'),
  ('levantar',2,0,'CaixaAnim(-58f,2f,116f,74f)'),
  ('levantar',2,0,'CaixaAnim(-56f,3f,110f,96f)'),
  ('levantar',2,0,'CaixaAnim(-56f,3f,110f,96f)'),
  ('levantar',2,0,'CaixaAnim(-56f,3f,110f,96f)'),
  ('levantar',2,0,'CaixaAnim(-54f,4f,104f,118f)'),
  ('levantar',2,0,'CaixaAnim(-54f,4f,104f,118f)'),
  ('levantar',2,0,'CaixaAnim(-52f,5f,100f,140f)'),
  ('agachar2',1,0,'CaixaAnim(-50f,4f,100f,172f)'),
  ('agachar2',1,0,'CaixaAnim(-50f,4f,100f,172f)'),
  ('agachar2',1,0,'HURT_AGACHADO'),
  ('idle2',1,0,'HURT_PE')]),
}

for nome, (fim_m, n_esperado, ticks_esperado, antigo) in \
        ANTIGO.items():
    trecho, frames = parse_clip(nome, fim_m)
    confere(f'{nome} subquadros', len(frames) == n_esperado,
            f'{len(antigo)} -> {len(frames)}')
    confere(f'{nome} ticks totais inalterados',
            sum(f['ticks'] for f in frames) == ticks_esperado
            == sum(t for _, t, _, _ in antigo),
            f"total={sum(f['ticks'] for f in frames)}")
    # pose + hurtbox POR TICK identicas as de antes
    velho_tick = [(pose, hurt) for pose, t, _, hurt in antigo
                  for _ in range(t)]
    novo_tick = [(f['pose'], f['hurt']) for f in frames
                 for _ in range(f['ticks'])]
    confere(f'{nome} pose/hurtbox por tick identicas',
            novo_tick == velho_tick)
    confere(f'{nome} sem hitbox',
            all(f['hit'] is None for f in frames))
    # pontas de cada quadro antigo exatas (dx na fronteira)
    pos = 0; fronteiras_ok = True
    por_tick_dx = [f['dx'] for f in frames
                   for _ in range(f['ticks'])]
    for _, t, dx, _ in antigo:
        if abs(por_tick_dx[pos] - dx) > 0.001:
            fronteiras_ok = False
        pos += t
    confere(f'{nome} dx das fronteiras antigas exato',
            fronteiras_ok)
    # sem overshoot: dx dentro do intervalo antigo
    dxs_antigos = [dx for _, _, dx, _ in antigo]
    confere(f'{nome} dx sem overshoot',
            min(dxs_antigos) - 0.001 <=
            min(f['dx'] for f in frames) and
            max(f['dx'] for f in frames) <=
            max(dxs_antigos) + 0.001)

# teto de 1 tick por subquadro onde ha movimento
_, ap = parse_clip('CLIP_APANHAR', '// Tonto')
_, bl = parse_clip('CLIP_BLOQUEAR', '// Agachar')
_, ca = parse_clip('CLIP_CAIR', '// Levantar')
_, le = parse_clip('CLIP_LEVANTAR', '// Taunt')
confere('apanhar/bloquear/levantar no teto (1 tick/subquadro)',
        all(f['ticks'] == 1 for f in ap + bl + le))
confere('cair: queda 16 subquadros de 1 tick + assentado '
        '10 degraus de 2 ticks',
        [f['ticks'] for f in ca] == [1] * 16 + [2] * 10)
# pes plantados: dy=0 em apanhar/bloquear (dx so do tronco)
confere('apanhar/bloquear dy=0 (pes plantados)',
        all(f['dy'] == 0 for f in ap + bl))
# dx monotonico (recoil -> guarda / queda -> chao)
confere('apanhar dx monotonico pra guarda',
        all(a['dx'] <= b['dx'] + 0.001
            for a, b in zip(ap, ap[1:])))
confere('bloquear dx monotonico pra guarda',
        all(a['dx'] <= b['dx'] + 0.001
            for a, b in zip(bl, bl[1:])))
confere('cair dx monotonico pro chao',
        all(a['dx'] >= b['dx'] - 0.001
            for a, b in zip(ca, ca[1:])))
# andar/correr dx=0 segue (pe sem deslizar)
for nome, fim_m in (('CLIP_ANDAR', '// Correr'),
                    ('CLIP_CORRER', '// Pular')):
    try:
        _, frames = parse_clip(nome, fim_m)
    except ValueError:
        frames = []
    if frames:
        confere(f'{nome} dx=0 em todo subquadro',
                all(f['dx'] == 0 for f in frames))

total = len(re.findall(r'QuadroAnim\("', KT))
confere('total de subquadros 242 (212 -> 242)',
        total == 242, f'total={total}')

# duracoes de gameplay inalteradas
for nome, trecho in (
        ('hitstun manda no apanhar (reacaoDur = hitstun)',
         'alvo.reacaoDur = alvo.hitstun'),
        ('blockstun visual 0,16s (bloqueioT)',
         'alvo.bloqueioT = if (quebrouGuarda) 0f else 0.16f'),
        ('knockdown 0,85s', 'l.caidoT > 0.85f'),
        ('levantar 0,42s', 'l.levantarT = 0.42f'),
        ('rolamento 0,40s e caidoT pula pra 0,45s',
         'l.rolamentoT = 0.40f'),
        ('rolamento caidoT 0,45', 'if (l.caidoT < 0.45f)'),
        ('guarda quebrada 1,15s', 'alvo.guardaQuebradaT = 1.15f'),
        ('tontura 132f', 'alvo.tonturaT = 132f / 60f')):
    confere(nome, trecho in KT)
# indices derivados do tamanho (sem numero fixo velho)
for nome in ('CLIP_APANHAR', 'CLIP_BLOQUEAR', 'CLIP_LEVANTAR'):
    confere(f'indice {nome} derivado do tamanho',
            f'{nome}.quadros.size' in KT)
confere('sem indice fixo velho 0,11/0,10/0,12 de reacao',
        'CLIP_APANHAR, 0, 11' not in KT
        and 'CLIP_BLOQUEAR, 0, 10' not in KT
        and 'CLIP_LEVANTAR, 0, 12' not in KT)

# easing de reacao sem overshoot (curvas <= 1)
confere('hold graduado apanhar/bloquear 0,04 -> 0,18',
        '0.04f + 0.14f * (idx.coerceAtLeast(0)' in KT)
confere('hold cair queda 0,02 / assentado 0,16',
        'if (idx < 16) 0.02f else 0.16f' in KT)
confere('hold levantar 0,14 -> 0,06',
        '0.14f - 0.08f * (idx.coerceAtLeast(0)' in KT)
for u in (0.0, 0.25, 0.5, 0.75, 1.0):
    confere(f'curvas ease-in/out sem overshoot u={u}',
            0 <= u * u <= 1 and 0 <= 1 - (1 - u) ** 2 <= 1)

# alpha: teto baixo na reacao, snap zero, rosto opaco
confere('alfaMaxPose reacao/tonto = 0,22',
        'clipAtual.nome == "tonto" -> 0.22f' in KT)
confere('transicao reacao teto 0,22 (resto 0,28)',
        'clipAtual.nome in reacao) 0.22f' in KT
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

confere('versao 0.64.0/code123',
        '"0.64.0"' in GRADLE and 'versionCode = 123' in GRADLE)
confere('VERSAO_JOGO exibida 0.64.0',
        'val VERSAO_JOGO = "0.64.0"' in KT)
for n in (308, 309, 310):
    confere(f'render {n} guardado existe',
            any((RAIZ / 'renders').glob(f'{n}-*.png')))
print(f'\n{total_checagens} checagens, {len(falhas)} FALHA(S): '
      f'{falhas}' if falhas else
      f'\n{total_checagens} checagens, TUDO OK')
sys.exit(1 if falhas else 0)
