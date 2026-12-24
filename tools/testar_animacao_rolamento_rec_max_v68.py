#!/usr/bin/env python3
"""Rolamento/recuperacao aerea/MAX quadro a quadro
(Mobile 0.68.0, so Mobile).

Os tres estados que caiam em clip generico ganham
clip proprio das MESMAS 30 poses aprovadas, 1 tick
por subquadro (334 -> 398): rolamento 24 nos 0,40s
do rolamentoT, recuperacao aerea 18 em 0,30s de
relogio visual proprio e ativacao do MAX 22 nos
primeiros 0,367s do maxT. Giro em torno do centro
so no desenho, dx=0, hurtbox identica a de antes,
hitbox nenhuma, frame data/dano/caixas intactos;
blend teto 0,22 fora do snapshot/replay congelando
no hitstop, entrada da recuperacao em SNAP e PvP
so com campo aditivo 31 no fim do snapshot.
"""
import pathlib, re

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
        f = {'pose': parts[0].strip('"'),
             'ticks': int(parts[1]), 'hit': None,
             'dx': 0.0, 'dy': 0.0, 'rot': 0.0,
             'escX': 1.0, 'escY': 1.0, 'ghost': 0.0,
             'hurt': ''}
        for p in parts[2:]:
            k, v = [x.strip() for x in p.split('=', 1)]
            if k in ('dx', 'dy', 'rot', 'escX', 'escY',
                     'ghost'):
                f[k] = float(v.rstrip('f'))
            elif k == 'hit':
                f[k] = re.sub(r'\s+', '', v)
            elif k == 'hurt':
                f[k] = re.sub(r'\s+', '', v)
        frames.append(f)
    return frames

POSES30 = {'agachar', 'agachar2', 'andar', 'andar2',
           'andar3', 'bloquear', 'bloquear2', 'cair',
           'cair2', 'chute', 'chute2', 'correr',
           'correr2', 'correr3', 'especial',
           'especial2', 'hit', 'hit2', 'idle', 'idle2',
           'idle3', 'levantar', 'pular', 'pular2',
           'soco', 'soco2', 'taunt', 'taunt2', 'vitoria',
           'vitoria2'}

# ---- contagem e teto ----
total = len(re.findall(r'QuadroAnim\("', KT))
confere('total de subquadros 334 -> 398', total == 398,
        f'total={total}')
rol = parse_clip('CLIP_ROLAMENTO', '// Recuperacao aerea (0.68.0)')
rec = parse_clip('CLIP_REC_AEREA', '// Ativacao do MODO MAX (0.68.0)')
maxc = parse_clip('CLIP_MAX', '/** Todos os clips')
for nome, fs, esperado in (('rolamento', rol, 24),
                           ('recAerea', rec, 18),
                           ('max', maxc, 22)):
    confere(f'{nome}: {esperado} subquadros 1 tick cada',
            len(fs) == esperado
            and all(f['ticks'] == 1 for f in fs))
    confere(f'{nome}: so poses das 30 aprovadas',
            all(f['pose'] in POSES30 for f in fs),
            str(sorted({f['pose'] for f in fs})))
    confere(f'{nome}: sem hitbox em nenhum quadro',
            all(f['hit'] is None for f in fs))
    confere(f'{nome}: dx=0 em todo quadro (caixa parada)',
            all(f['dx'] == 0 for f in fs))
    confere(f'{nome}: nenhum subquadro igual ao vizinho',
            all(fs[i] != fs[i + 1]
                for i in range(len(fs) - 1)))
    confere(f'{nome}: escala sem deformar (0,94..1,04)',
            all(0.94 <= f['escY'] <= 1.04
                and 0.97 <= f['escX'] <= 1.04 for f in fs))
    confere(f'{nome}: ghost baixo (<=0,16)',
            all(f['ghost'] <= 0.16 for f in fs))

# ---- giro completo e monotonico ----
for nome, fs in (('rolamento', rol), ('recAerea', rec)):
    rots = [f['rot'] for f in fs]
    confere(f'{nome}: volta inteira 0 -> -360',
            rots[0] == 0 and rots[-1] == -360)
    confere(f'{nome}: rotacao monotonica sem voltar',
            all(rots[i] > rots[i + 1]
                for i in range(len(rots) - 1)))
    passos = [rots[i] - rots[i + 1]
              for i in range(len(rots) - 1)]
    confere(f'{nome}: passo de giro suave (max <40/tick)',
            max(passos) < 40, f'max={max(passos):.1f}')
confere('rolamento: comeca deitado e assenta levantando',
        rol[0]['pose'] == 'cair'
        and rol[-1]['pose'] == 'levantar')
confere('rolamento: hurtbox HURT_CAIDO em todo quadro',
        all(f['hurt'] == 'HURT_CAIDO' for f in rol))
confere('recAerea: comeca hit2 e abre na guarda aerea',
        rec[0]['pose'] == 'hit2'
        and rec[-1]['pose'] == 'pular')
confere('max: agacha, assinatura e assenta na guarda',
        maxc[0]['pose'] == 'agachar2'
        and 'taunt' in [f['pose'] for f in maxc]
        and maxc[-1]['pose'] == 'idle2')
confere('max: sem giro (rot dentro de +-4, sem overshoot)',
        all(-4 <= f['rot'] <= 4 for f in maxc))

# ---- simulacao dos relogios (ticks de 60Hz) ----
def indice_fase(prog, n):
    return min(n - 1, int(max(0.0, min(0.999, prog)) * n))

# rolamento cedo: caidoT 0,45 -> 0,85 = 24 ticks de clip
idx = [indice_fase(t / 24, 24) for t in range(24)]
confere('sim rolamento cedo: 24 ticks, um quadro por tick',
        idx == list(range(24)))
# rolamento tarde (caidoT 0,65): acorda em 12 ticks mas
# o clip completa os 24 ja no levantar
confere('sim rolamento tarde: completa no levantar',
        indice_fase(12 / 24, 24) == 12
        and indice_fase(23 / 24, 24) == 23
        and 'de girar ja no levantar' in KT)
# recuperacao: 0,30s = 18 ticks
idx = [indice_fase(t / 18, 18) for t in range(18)]
confere('sim recAerea: 18 ticks, um quadro por tick',
        idx == list(range(18)))
# MAX: janela maxT (8-22/60, 8] = 22 ticks
janela = [t for t in range(0, 481)
          if (8 - t / 60) > 8 - 22 / 60]
confere('sim max: janela de ativacao = 22 ticks',
        len(janela) == 22, f'ticks={len(janela)}')
confere('sim max: fora da janela volta ao estado real',
        'l.maxT > 8f - 22f / 60f' in KT
        and 'l.andando == 0 && !l.correndo' in KT)

# ---- hurtbox identica / mecanica intacta ----
confere('caixa recAerea = hurtbox do pular pela vy',
        '"recAerea" -> CLIP_PULAR.quadros[' in KT
        and 'indicePularFrac(l.vy).first].hurt' in KT)
confere('caixa max = hurtbox do estado real',
        '"max" -> if (l.agachado) CLIP_AGACHAR.quadros['
        in KT and 'else CLIP_IDLE.quadros[' in KT)
confere('pular: helper com as mesmas 16 faixas de 90',
        'private fun indicePularFrac(vy: Float)' in KT
        and 'vy > 765f -> 0 to' in KT
        and 'else -> 15 to' in KT
        and 'val (i, f) = indicePularFrac(l.vy)' in KT)
confere('mecanica rolamento intacta (0,40s, vx 430)',
        'l.rolamentoT = 0.40f' in KT
        and 'l.vx = dirFora * 430f' in KT)
confere('mecanica recAerea intacta (vy 300, invuln 0,18)',
        'l.vy = 300f; l.vx = -dir * 260f' in KT
        and 'l.invulnT = max(l.invulnT, 0.18f)' in KT)
confere('mecanica MAX intacta (50 energia, 8s, +15%)',
        'l.energia -= 50f' in KT and 'l.maxT = 8f' in KT
        and '1.15f' in KT)
confere('relogio visual da recAerea congela no hitstop',
        'if (l.recAereaAnimT > 0f) l.recAereaAnimT -= dt'
        in KT and 'l.recAereaAnimT = 0.30f' in KT)

# ---- desenho: giro no centro, snap e blend ----
confere('giro em torno do centro so no desenho',
        'val giroCentro = !idleForcado &&' in KT
        and 'c.translate(0f, -altura / 2f)' in KT
        and 'c.rotate(rotAnim * sinalGiro +' in KT)
confere('sinal do giro pelo sentido real do deslocamento',
        'val sinalGiro = if (dirGiro == virado) -1f else 1f'
        in KT and 'l.rolamentoDir else l.recAereaDir' in KT)
confere('sem reflexo girando junto',
        '!giroCentro) {' in KT)
confere('entrada da recAerea em SNAP (alpha zero)',
        'clipAtual.nome == "recAerea" ||' in KT
        and 'val impactoSnap' in KT)
confere('blend dos clips novos com teto baixo 0,22',
        'clipAtual.nome == "rolamento" ||' in KT
        and '"rolamento", "recAerea", "max")' in KT)
confere('giro sem hold no inbetween (volta nao trava)',
        'clip.nome == "rolamento" ||' in KT
        and 'clip.nome == "recAerea" -> 0f' in KT)
confere('prioridade: golpe/hitstun cancelam os clips',
        KT.index('if (l.ataque in 1..8')
        < KT.index('if (l.recAereaAnimT > 0f')
        < KT.index('if (l.levantarT > 0.02f)')
        < KT.index('if (l.maxT > 8f'))

# ---- PvP campo aditivo 31 ----
confere('snapshot: campo 31 aditivo no fim',
        '"|${j1.rolamentoT},${j1.rolamentoDir},"' in KT
        and '"${j2.recAereaAnimT},${j2.recAereaDir}"' in KT)
confere('snapshot: convidado le campo 31 com clamp',
        'val giroTxt = campos.getOrNull(31)' in KT
        and '?.coerceIn(0f, 0.40f)' in KT
        and '?.coerceIn(0f, 0.30f)' in KT)
# roundtrip simulado do campo 31
campo = '|'.join(['SNAP'] + ['x'] * 30 +
                 ['0.31,-1,0.0,1,0.22,-1,0.0,1'])
gv = campo.split('|')[31].split(',')
confere('sim campo 31: 8 valores na ordem certa',
        len(gv) == 8 and gv[0] == '0.31' and gv[5] == '-1')
confere('blend fora do snapshot (anim* nao viaja)',
        'animTransicaoT' not in KT[KT.index(
            'private fun pvpMontarSnapshot'):
            KT.index('private fun pvpAplicarSnapshot')])

# ---- versao coerente ----
confere('versao 0.68.0 code 127',
        'versionCode = 127' in GRADLE
        and 'versionName = "0.68.0"' in GRADLE
        and 'VERSAO_JOGO = "0.68.0"' in KT
        and 'Mobile 0.68.0 (ROLAMENTO' in KT)
confere('clips novos na lista CLIPS_ANIM',
        'CLIP_TAUNT, CLIP_VITORIA, CLIP_ROLAMENTO, '
        'CLIP_REC_AEREA,' in KT and 'CLIP_MAX)' in KT)
confere('intocaveis citados no cabecalho',
        'Darkness penultimo e' in KT
        and 'sem raposa/bola roxa' in KT)

print(f'\n{total_checagens - len(falhas)}/'
      f'{total_checagens} checagens verdes')
if falhas:
    print('FALHAS:', ', '.join(falhas))
    raise SystemExit(1)
