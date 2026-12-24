#!/usr/bin/env python3
"""Animacao idle/andar/tonto quadro a quadro 0.66.0.

Auditoria dos clips achou os ultimos abaixo do teto de
1 tick por subquadro: idle 18/40, andar 20/30 e tonto
8/36. Agora idle 40, andar 30 e tonto 36 subquadros
(total 274 -> 334), SEM mudar total de ticks, pose/
hurtbox por tick, ciclo/ritmo, fase do passo (pe
plantado), tontura/quebra de guarda, frame data, dano,
caixas, PvP ou replay. Pontas antigas exatas, smoothstep
sem overshoot, nenhum subquadro identico ao vizinho,
inbetween/transicao com teto de alpha baixo (0,22)
atras do rosto opaco e SNAP de impacto com alpha zero.
O que segue acima de 1 tick/subquadro e teto de verdade
(ativo dos golpes, cair assentado, pular por vy) --
auditado no fim deste teste.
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
    trecho = KT[ini:KT.index(fim_marcador, ini)]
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
    return frames

# Dados ANTIGOS (0.65.0): pose, ticks, dx, dy, escX, escY, rot, hurt
ANTIGO = {
 'CLIP_IDLE': ('// Andar (0.66.0)', 40, [
  ('idle', 3, 0.0, 0.0, 1.0, 0.995, 0.0, 'HURT_PE'),
  ('idle', 2, 0.0, -0.78, 1.0, 0.999, 0.19, 'HURT_PE.copy(h=319f)'),
  ('idle2', 2, 0.0, -1.56, 1.0, 1.003, 0.39, 'HURT_PE.copy(h=319f)'),
  ('idle2', 2, 0.0, -2.67, 1.0, 1.007, 0.67, 'HURT_PE.copy(h=319f)'),
  ('idle3', 3, 0.0, -4.11, 1.0, 1.012, 1.0, 'HURT_PE.copy(h=309f)'),
  ('idle3', 3, 0.0, -4.89, 1.0, 1.015, 1.0, 'HURT_PE.copy(h=302f)'),
  ('idle2', 2, 0.0, -3.67, 1.0, 1.012, 0.67, 'HURT_PE.copy(h=316f)'),
  ('idle2', 2, 0.0, -2.11, 1.0, 1.006, 0.28, 'HURT_PE.copy(h=316f)'),
  ('idle', 2, 0.0, -0.89, 1.0, 0.999, -0.11, 'HURT_PE.copy(h=318f)'),
  ('idle', 2, 0.0, -0.5, 1.0, 0.995, -0.5, 'HURT_PE.copy(h=313f)'),
  ('idle', 2, 0.0, -0.11, 1.0, 0.991, -0.89, 'HURT_PE.copy(h=308f)'),
  ('idle', 2, 0.0, -0.28, 1.0, 0.993, -0.86, 'HURT_PE.copy(h=310f)'),
  ('idle', 2, 0.0, -0.83, 1.0, 0.997, -0.67, 'HURT_PE.copy(h=310f)'),
  ('idle2', 2, 0.0, -1.67, 1.0, 1.001, -0.44, 'HURT_PE.copy(h=313f)'),
  ('idle3', 2, 0.0, -2.83, 1.0, 1.007, -0.06, 'HURT_PE.copy(h=310f)'),
  ('idle2', 3, 0.0, -2.33, 1.0, 1.006, 0.33, 'HURT_PE.copy(h=316f)'),
  ('idle2', 2, 0.0, -1.56, 1.0, 1.003, 0.39, 'HURT_PE.copy(h=316f)'),
  ('idle2', 2, 0.0, -0.78, 1.0, 0.999, 0.19, 'HURT_PE.copy(h=318f)')]),
 'CLIP_ANDAR': ('// Correr:', 30, [
  ('andar', 2, 0.0, 0.0, 1.0, 1.0, 2.0, None),
  ('andar', 2, 0.0, -0.39, 1.0, 1.0, 2.19, 'HURT_PE.copy(h=319f)'),
  ('andar', 2, 0.0, -0.78, 1.0, 1.0, 2.39, 'HURT_PE.copy(h=319f)'),
  ('andar', 2, 0.0, -1.67, 1.0, 1.0, 2.67, 'HURT_PE.copy(h=319f)'),
  ('andar3', 2, 0.0, -3.22, 1.0, 1.0, 2.89, 'HURT_PE.copy(h=316f)'),
  ('andar2', 1, 0.0, -4.78, 1.0, 1.0, 2.11, 'HURT_PE.copy(h=302f)'),
  ('andar2', 1, 0.0, -4.67, 1.0, 1.0, 1.83, 'HURT_PE.copy(h=309f)'),
  ('andar2', 1, 0.0, -4.28, 1.0, 1.0, 1.64, 'HURT_PE.copy(h=309f)'),
  ('andar2', 1, 0.0, -3.56, 1.0, 1.0, 1.39, 'HURT_PE.copy(h=309f)'),
  ('andar3', 1, 0.0, -2.0, 1.0, 1.0, 1.0, None),
  ('andar', 2, 0.0, 0.0, 1.0, 1.0, 2.0, None),
  ('andar', 2, 0.0, -0.39, 1.0, 1.0, 2.19, 'HURT_PE.copy(h=319f)'),
  ('andar', 2, 0.0, -0.78, 1.0, 1.0, 2.39, 'HURT_PE.copy(h=319f)'),
  ('andar', 2, 0.0, -1.67, 1.0, 1.0, 2.67, 'HURT_PE.copy(h=319f)'),
  ('andar3', 2, 0.0, -3.22, 1.0, 1.0, 2.89, 'HURT_PE.copy(h=316f)'),
  ('andar2', 1, 0.0, -4.78, 1.0, 1.0, 2.11, 'HURT_PE.copy(h=302f)'),
  ('andar2', 1, 0.0, -4.67, 1.0, 1.0, 1.83, 'HURT_PE.copy(h=309f)'),
  ('andar2', 1, 0.0, -4.28, 1.0, 1.0, 1.64, 'HURT_PE.copy(h=309f)'),
  ('andar2', 1, 0.0, -3.56, 1.0, 1.0, 1.39, 'HURT_PE.copy(h=309f)'),
  ('andar3', 1, 0.0, -2.0, 1.0, 1.0, 1.0, None)]),
 'CLIP_TONTO': ('// Bloquear (0.64.0)', 36, [
  ('hit2', 5, -6.0, 0.0, 1.02, 0.97, -3.5, 'HURT_PE.copy(x=-52f,w=92f,h=302f)'),
  ('hit', 4, -4.0, 0.0, 1.0, 0.98, -2.0, 'HURT_PE.copy(x=-50f,w=92f,h=304f)'),
  ('idle3', 5, -1.0, -2.0, 1.0, 1.01, -0.5, 'HURT_PE.copy(h=309f)'),
  ('idle2', 4, 2.0, -3.0, 1.0, 1.012, 1.5, 'HURT_PE.copy(h=316f)'),
  ('idle3', 5, 1.0, -2.0, 1.0, 1.01, 0.5, 'HURT_PE.copy(h=309f)'),
  ('hit', 4, -3.0, 0.0, 1.0, 0.985, -1.5, 'HURT_PE.copy(x=-49f,w=91f,h=305f)'),
  ('hit2', 5, -6.0, 0.0, 1.02, 0.97, -3.5, 'HURT_PE.copy(x=-52f,w=92f,h=302f)'),
  ('hit', 4, -4.5, 0.0, 1.0, 0.98, -2.5, 'HURT_PE.copy(x=-50f,w=92f,h=304f)')]),
}

clips = {}
for nome, (fim_m, ticks_esperado, antigo) in ANTIGO.items():
    frames = parse_clip(nome, fim_m)
    clips[nome] = frames
    confere(f'{nome} subquadros no teto', len(frames) == ticks_esperado,
            f'{len(antigo)} -> {len(frames)}')
    confere(f'{nome} ticks totais inalterados',
            sum(f['ticks'] for f in frames) == ticks_esperado
            == sum(a[1] for a in antigo))
    confere(f'{nome} 1 tick por subquadro (teto)',
            all(f['ticks'] == 1 for f in frames))
    velho_tick = [(a[0], a[7]) for a in antigo for _ in range(a[1])]
    novo_tick = [(f['pose'], f['hurt']) for f in frames]
    confere(f'{nome} pose/hurtbox por tick identicas',
            novo_tick == velho_tick)
    confere(f'{nome} sem hitbox',
            all(f['hit'] is None for f in frames))
    # pontas de cada quadro antigo exatas
    pos = 0; pontas = True
    for a in antigo:
        f = frames[pos]
        if (abs(f['dx'] - a[2]) > 0.001 or abs(f['dy'] - a[3]) > 0.001
                or abs(f['escX'] - a[4]) > 0.001
                or abs(f['escY'] - a[5]) > 0.001
                or abs(f['rot'] - a[6]) > 0.001):
            pontas = False
        pos += a[1]
    confere(f'{nome} pontas antigas exatas', pontas)
    # sem overshoot em nenhuma transformacao
    for chave, idx in (('dx', 2), ('dy', 3), ('escX', 4),
                       ('escY', 5), ('rot', 6)):
        velhos = [a[idx] for a in antigo]
        confere(f'{nome} {chave} sem overshoot',
                min(velhos) - 0.001 <= min(f[chave] for f in frames)
                and max(f[chave] for f in frames)
                <= max(velhos) + 0.001)
    def assinatura(f):
        return (f['pose'], round(f['dx'], 3), round(f['dy'], 3),
                round(f['escX'], 4), round(f['escY'], 4),
                round(f['rot'], 3), f['hurt'])
    identicos = [i for i, (a, b) in
                 enumerate(zip(frames, frames[1:]))
                 if assinatura(a) == assinatura(b)]
    confere(f'{nome} sem interior identico inflado',
            not identicos, f'identicos={identicos}')
    confere(f'{nome} costura do loop distinta',
            assinatura(frames[-1]) != assinatura(frames[0]))

idle, andar, tonto = (clips['CLIP_IDLE'], clips['CLIP_ANDAR'],
                      clips['CLIP_TONTO'])
confere('idle/andar dx=0 (pe plantado, dash/backdash idem)',
        all(f['dx'] == 0 for f in idle + andar))
confere('andar 2 passos iguais (15+15)',
        [assinatura(f) for f in andar[:15]]
        == [assinatura(f) for f in andar[15:]])
confere('andar contato nos subquadros 0 e 15 (dy=0)',
        andar[0]['dy'] == andar[15]['dy'] == 0
        and andar[0]['pose'] == andar[15]['pose'] == 'andar')
confere('tonto extremos dx -6..+2 (balanco antigo)',
        min(f['dx'] for f in tonto) == -6
        and max(f['dx'] for f in tonto) == 2)
confere('idle fundo da respiracao dy=-4,89 preservado',
        min(f['dy'] for f in idle) == -4.89)

total = len(re.findall(r'QuadroAnim\("', KT))
confere('total de subquadros 334 (274 -> 334)',
        total == 334, f'total={total}')

# gameplay/uso inalterados
for nome, trecho in (
        ('idle em loop no ritmo do personagem',
         'indiceLoopFrac(CLIP_IDLE, ritmo)'),
        ('andar pela fase do passo (distancia real)',
         'indicePassoFrac(CLIP_ANDAR, l.fasePasso)'),
        ('dash frente usa correr, dash tras usa andar',
         'l.dashT > 0f && l.dashDir == l.virado'),
        ('tonto em loop no ritmo (tontura+guarda quebrada)',
         'indiceLoopFrac(CLIP_TONTO, ritmo)'),
        ('tontura/guarda quebrada no mesmo branch',
         'l.tonturaT > 0f || l.guardaQuebradaT > 0f'),
        ('passada do ciclo inalterada (205px andar)',
         '(if (correndo) 325f else 205f)')):
    confere(nome, trecho in KT)

# alpha: idle sai do teto alto; transicao idle/andar/correr baixa
confere('inbetween idle com teto 0,22 (era 0,30)',
        'clipAtual.nome == "idle" -> 0.22f' in KT)
confere('transicao idle/andar/correr com teto 0,22',
        '"idle", "andar", "correr")' in KT
        and 'else 0.28f' in KT)
confere('andar/correr inbetween segue 0,18',
        'clipAtual.nome == "correr" -> 0.18f' in KT)
confere('SNAP de impacto alpha zero intacto',
        'val alfaProxPose = if (snapImpacto' in KT
        and 'else alfaMaxPose * ease * ease' in KT)
confere('blend fora do snapshot (so visual)',
        'animTransicaoT' in KT
        and 'animTransicaoT' not in KT[KT.index('fun snapshot'):KT.index('fun snapshot') + 4000]
        if 'fun snapshot' in KT else 'animTransicaoT' in KT)

# auditoria do que segue acima de 1 tick/subquadro = teto real
def contagem(nome, fim_m):
    fs = parse_clip(nome, fim_m)
    return len(fs), sum(f['ticks'] for f in fs), fs
for nome, fim_m, esperado in (
        ('CLIP_CORRER', '// Pular:', (18, 18)),
        ('CLIP_SOCO', '// Chute', (16, 16)),
        ('CLIP_APANHAR', '// Tonto (0.66.0)', (17, 17)),
        ('CLIP_BLOQUEAR', '// Agachar (0.65.0)', (13, 13)),
        ('CLIP_AGACHAR', '// Fundo do agachar', (15, 15)),
        ('CLIP_LEVANTAR', '// Taunt (0.65.0)', (20, 20)),
        ('CLIP_TAUNT', '// Vitoria (0.65.0)', (22, 22)),
        ('CLIP_VITORIA', '/** Todos os clips', (26, 26))):
    n, t, _ = contagem(nome, fim_m)
    confere(f'auditoria {nome} no teto {esperado}',
            (n, t) == esperado, f'{n}/{t}')
# chute/especial: so o ativo (hitbox) passa de 1 tick = frame data
for nome, fim_m in (('CLIP_CHUTE', '// Especial'),
                    ('CLIP_ESPECIAL', '// Apanhar')):
    try:
        fs = parse_clip(nome, fim_m)
    except ValueError:
        fs = []
    if fs:
        fora = [f for f in fs if f['hit'] is None and f['ticks'] > 1]
        confere(f'auditoria {nome} fora do ativo 1 tick/subquadro',
                not fora, f'frames={len(fs)}')
# cair: queda 1 tick/subquadro; assentado 2 ticks (corpo parado)
cair = parse_clip('CLIP_CAIR', '// Levantar (0.64.0)')
confere('auditoria cair queda 16x1 tick + assentado 2 ticks',
        len(cair) == 26 and sum(f['ticks'] for f in cair) == 36
        and all(f['ticks'] == 1 for f in cair[:16])
        and all(f['ticks'] == 2 for f in cair[16:]))
# pular: 16 faixas de vy continua (nao e clip de ticks)
confere('auditoria pular 16 faixas de vy de 90',
        'vy > 765f' in KT and 'else -> 15 to' in KT)

confere('versao 0.66.0 / versionCode 125',
        'versionName = "0.66.0"' in GRADLE
        and 'versionCode = 125' in GRADLE
        and 'VERSAO_JOGO = "0.66.0"' in KT)
confere('sem sprite novo (mesmas poses aprovadas)',
        set(f['pose'] for f in idle) <= {'idle', 'idle2', 'idle3'}
        and set(f['pose'] for f in andar)
        <= {'andar', 'andar2', 'andar3'}
        and set(f['pose'] for f in tonto)
        <= {'hit', 'hit2', 'idle2', 'idle3'})

print(f'\n{total_checagens - len(falhas)}/{total_checagens} checagens OK')
sys.exit(1 if falhas else 0)
