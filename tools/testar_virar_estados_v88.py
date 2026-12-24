#!/usr/bin/env python3
"""CLIPS DE VIRAR AGACHADO/DEFENDENDO/CORRENDO (0.88.0).

Fecha a lacuna nomeada na 0.87.0: virar de lado
agachado (inclui defesa baixa), defendendo em pe ou
correndo ainda trocava o espelho seco com squash de
0,09s. Tres clips proprios so de desenho (8/8/10
ticks), 1a metade na virada ANTIGA, espelho no
perfil mais estreito. Caixa por tick identica: a
hurtbox le o QUADRO REAL debaixo do clip (hurt + dx,
inclusive o dx do loop de guarda). PvP/replay sem
campo novo. Parse na fonte + simulacoes espelho +
asserts de ligacao/intocaveis. Sem Java/Kotlin local:
nao e o APK, nao prova o aparelho.
"""
import pathlib
import re
from fractions import Fraction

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


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v131) (pino v130) (pino v129) (pino v128) (pino v126) (pino v125) (pino v124) (pino v123) (pino v122) (pino v121) (pino v119) (pino v118) (pino v117) (pino v116) (pino v115) (pino v114) (pino v113) (pino v112) (pino v111) (pino v110) (pino v109) (pino v108) (pino v107) (pino v106) (pino v105) (pino v104) (pino v103) (pino v102) (pino v101) (pino v100) (pino v99) (pino v98) (pino v97) (pino v132) (pino atualizado) (pino atualizado)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)


def parse_clip(nome):
    ini = KT.index('val CLIP_' + nome + ' = ClipAnim')
    fim = min(x for x in (KT.find('\nval CLIP_', ini + 1),
              KT.find('/** Todos os clips', ini),
              KT.find('\nval CLIPS_ANIM', ini)) if x > 0)
    quadros = []
    for q in re.finditer(
            r'QuadroAnim\("(\w+)", (\d+)(.*?)(?:\),|\)\))',
            KT[ini:fim], re.S):
        args = q.group(3)

        def num(chave, padrao):
            mm = re.search(chave + r' = (-?[\d.]+)f', args)
            return float(mm.group(1)) if mm else padrao
        quadros.append({
            'pose': q.group(1), 'ticks': int(q.group(2)),
            'dx': num('dx', 0.0), 'dy': num('dy', 0.0),
            'escX': num('escX', 1.0), 'escY': num('escY', 1.0),
            'rot': num('rot', 0.0), 'ghost': num('ghost', 0.0),
            'hit': 'hit =' in args})
    return quadros


ag = parse_clip('VIRAR_AGACHADO')
df = parse_clip('VIRAR_DEFESA')
co = parse_clip('VIRAR_CORRIDA')
clips = {'agachado': (ag, 8), 'defesa': (df, 8),
         'corrida': (co, 10)}

# ---------- os clips ----------
for nome, (clip, n) in clips.items():
    confere(f'virar {nome}: {n} subquadros/{n} ticks, sem loop',
            len(clip) == n and
            sum(q['ticks'] for q in clip) == n and
            all(q['ticks'] == 1 for q in clip))
    confere(f'virar {nome}: dx=0, sem hitbox, ghost baixo',
            all(q['dx'] == 0 and not q['hit'] and
                q['ghost'] <= 0.11 for q in clip))
    confere(f'virar {nome}: escX/dy/escY/ghost simetricos',
            all(clip[i]['escX'] == clip[n - 1 - i]['escX'] and
                clip[i]['dy'] == clip[n - 1 - i]['dy'] and
                clip[i]['escY'] == clip[n - 1 - i]['escY'] and
                clip[i]['ghost'] == clip[n - 1 - i]['ghost']
                for i in range(n)))
    confere(f'virar {nome}: perfil mais estreito no meio',
            clip[n // 2 - 1]['escX'] ==
            clip[n // 2]['escX'] ==
            min(q['escX'] for q in clip) and
            [q['escX'] for q in clip[:n // 2]] ==
            sorted((q['escX'] for q in clip[:n // 2]),
                   reverse=True))
    pontas_ok = (clip[0]['pose'] == 'andar' and
                 clip[-1]['pose'] == 'andar4'
                 if nome == 'corrida'  # corpo v150
                 else clip[0]['pose'] == clip[-1]['pose'])
    confere(f'virar {nome}: pontas na pose do estado, escX 1',
            pontas_ok and
            clip[0]['escX'] == 1.0 and clip[-1]['escX'] == 1.0)

confere('agachado so poses baixas aprovadas',
        [q['pose'] for q in ag] ==
        ['agachar', 'agachar', 'agachar2', 'agachar2',
         'agachar2', 'agachar2', 'agachar', 'agachar'] and
        min(q['escX'] for q in ag) == 0.52)
confere('defesa so guarda aprovada, sem baixar',
        [q['pose'] for q in df] ==
        ['bloquear', 'bloquear', 'bloquear2', 'bloquear2',
         'bloquear2', 'bloquear2', 'bloquear', 'bloquear'] and
        min(q['escX'] for q in df) == 0.54)
confere('corrida poses do andar novo q1-q6 (corpo v150)',
        [q['pose'] for q in co] ==
        ['andar', 'andar2', 'andar3', 'andar4', 'andar5',
         'andar6', 'andar', 'andar2', 'andar3', 'andar4'] and
        min(q['escX'] for q in co) == 0.50)
confere('agachado/defesa rot antissimetrico (giro)',
        all(c[i]['rot'] == -c[7 - i]['rot']
            for c in (ag, df) for i in range(8)))
confere('corrida rot simetrico: freia e reacelera',
        [q['rot'] for q in co] ==
        [4, 3, 1, -1, -2, -2, -1, 1, 3, 4])
confere('nenhuma pose de golpe/especial nos tres',
        all(q['pose'] not in ('especial', 'especial2', 'soco',
                              'chute', 'taunt')
            for c in (ag, df, co) for q in c))
confere('tres clips loop = false e em CLIPS_ANIM',
        KT.count('loop = false)') >= 3 and
        'CLIP_VIRAR, CLIP_VIRAR_AGACHADO, CLIP_VIRAR_DEFESA,' in KT and
        'CLIP_VIRAR_CORRIDA, CLIP_DASH_FRENTE, CLIP_FREDA,' in KT)

# ---------- linhas do tempo simuladas ----------
for n in (8, 10):
    T = dur = Fraction(n, 60)
    vistos = []
    for _ in range(n + 3):
        if T > 0:
            prog = min(Fraction(999, 1000),
                       max(Fraction(0), 1 - T / dur))
            vistos.append(int(prog * n))
            T -= Fraction(1, 60)
    confere(f'linha do tempo {n} ticks: um quadro por tick',
            vistos == list(range(n)), f'vistos={vistos}')
confere('espelho troca na metade (antiga -> nova)',
        'clipAtual.nome in setOf("virar",' in KT and
        '"virarCorridaDarkness", "virarCorridaBatuta", "virarCorridaNuscas", "virarCorridaAlex", "virarCorridaPiu", "virarCorridaMushi") &&' in KT and
        'idxQuadro < clipAtual.quadros.size / 2' in KT and
        'l.animViradaDe else virado' in KT)

# ---------- tipo da virada (espelho do when) ----------
def tipo(fase=1, bloqueio=0, blockstun=0, levantar=0, tontura=0,
         guarda=0, evasao=0, rolamento=0, agachado=False,
         defendendo=False, correndo=False, dash=0):
    if (fase != 1 or bloqueio > 0 or blockstun > 0 or
            levantar > 0.02 or tontura > 0 or guarda > 0 or
            evasao > 0 or rolamento > 0):
        return 0
    if agachado:
        return 2
    if defendendo:
        return 3
    if correndo and dash <= 0:
        return 4
    if not correndo and dash <= 0:
        return 1
    return 0


confere('tipo: agachado e defesa baixa viram baixo (2)',
        tipo(agachado=True) == 2 and
        tipo(agachado=True, defendendo=True) == 2)
confere('tipo: defendendo em pe (3), correndo (4), em pe (1)',
        tipo(defendendo=True) == 3 and tipo(correndo=True) == 4 and
        tipo() == 1)
confere('tipo: dash/block/levantando/tonto/evasao = squash (0)',
        tipo(correndo=True, dash=0.1) == 0 and
        tipo(dash=0.1) == 0 and tipo(bloqueio=0.1) == 0 and
        tipo(blockstun=0.1, defendendo=True) == 0 and
        tipo(levantar=0.3) == 0 and tipo(tontura=0.5) == 0 and
        tipo(evasao=0.2) == 0 and tipo(rolamento=0.2) == 0 and
        tipo(fase=0, agachado=True) == 0)
des = KT.split('private fun desenharSprite')[1]
confere('pre-passe arma tipo antes de selecionar o quadro',
        des.index('pre-passe da VIRADA') <
        des.index('quadroAtualFrac(l, idleForcado)') and
        'l.animViradaTipo = when {' in des and
        'l.agachado -> 2' in des and
        'l.defendendo -> 3' in des and
        'l.correndo && l.dashT <= 0f -> 4' in des and
        '4 -> 10f / 60f' in des and
        'in 1..3 -> 8f / 60f' in des)
confere('salto de tempo/posicao/def/skin nao arma (igual v87)',
        'dtVirada > 0.25f' in des and
        'abs(x - l.animXAnterior) > 120f' in des and
        'l.def.nome != l.animDefAnterior' in des and
        'l.skin != l.animSkinAnterior' in des)
confere('squash so sem clip; tipo zera no salto/fim/fallback',
        'l.animViradaT > 0f && !l.animViradaClip' in des and
        des.count('l.animViradaTipo = 0') >= 3)

# ---------- selecao e cancelamentos ----------
sel = KT.split('private fun quadroAtualFrac')[1] \
        .split('private fun quadroAtual(')[0]
confere('selecao estados depois de golpe/hit/block/levantar',
        sel.index('l.ataque in 1..8') <
        sel.index('CLIP_VIRAR_AGACHADO') and
        sel.index('l.hitstun > 0f') <
        sel.index('CLIP_VIRAR_AGACHADO') and
        sel.index('l.bloqueioT > 0f') <
        sel.index('CLIP_VIRAR_AGACHADO') and
        sel.index('l.levantarT > 0.02f') <
        sel.index('CLIP_VIRAR_AGACHADO'))
confere('selecao estados antes de defesa/agachar/correr reais',
        sel.index('CLIP_VIRAR_CORRIDA') <
        sel.index('indiceLoopFrac(clipDef, ritmo * 0.7f)') and
        sel.index('CLIP_VIRAR_CORRIDA') <
        sel.index('clipAg, ritmo * 0.6f') and
        sel.index('CLIP_VIRAR_CORRIDA') <
        sel.index('indicePassoFrac(clipCor'))
confere('so enquanto o estado continua o mesmo',
        'l.animViradaTipo in 2..4' in sel and
        '2 -> l.agachado' in sel and
        '3 -> l.defendendo && !l.agachado' in sel and
        'else -> l.correndo' in sel and
        'l.dashT <= 0f && l.puloPreT <= 0f' in sel and
        'l.pousoT <= 0.01f && fase == 1' in sel)
confere('em pe segue tipo 1 (v87 intacta)',
        'l.animViradaTipo == 1' in sel and
        'Triple(clipVirar1,' in sel)

# ---------- caixa por tick identica ----------
hurt = KT.split('private fun caixaHurtMundo')[1] \
         .split('private fun caixaHitMundo')[0]
confere('hurtbox le o quadro real debaixo (hurt + dx)',
        'var quadro = clip.quadros[idx]' in hurt and
        'quadro = when (clip.nome)' in hurt and
        'return caixaMundo(l, quadro,' in hurt)
confere('quadro real por estado (ritmo/passo de sempre)',
        '"virarAgachado", "virarAgachadoDarkness", "virarAgachadoBatuta", "virarAgachadoNuscas", "virarAgachadoAlex", "virarAgachadoPiu", "virarAgachadoMushi", "descer", "descerDarkness", "descerBatuta", "descerNuscas", "descerAlex", "descerPiu", "descerMushi" ->' in hurt and
        'ritmoAnim(l) * 0.6f' in hurt and
        '"virarDefesa", "virarDefesaDarkness", "virarDefesaBatuta", "virarDefesaNuscas", "virarDefesaAlex", "virarDefesaPiu", "virarDefesaMushi", "descerDefesa", "descerDefesaDarkness", "descerDefesaBatuta", "descerDefesaNuscas", "descerDefesaAlex", "descerDefesaPiu", "descerDefesaMushi",' in hurt and
        'ritmoAnim(l) * 0.7f' in hurt and
        '"virarCorrida", "virarCorridaDarkness", "virarCorridaBatuta", "virarCorridaNuscas", "virarCorridaAlex", "virarCorridaPiu", "virarCorridaMushi" -> CLIP_CORRER.quadros[' in hurt and
        'indicePassoFrac(CLIP_CORRER,' in hurt)
bloquear = parse_clip('BLOQUEAR')
confere('dx do loop de guarda existe (por isso trocar o quadro)',
        any(q['dx'] != 0 for q in bloquear) and
        all(q['dx'] == 0 for q in df))
push = KT.split('private fun caixaPushMundo')[1] \
         .split('private fun resolverPushbox')[0]
confere('pushbox nao le clip (intacta)',
        'virar' not in push and 'quadroAtual' not in push)
confere('virado mecanico intacto (facing lock de sempre)',
        'if (neutroNoChao(j1)) j1.virado =' in KT)

# ---------- PvP/replay, ease/alfa/transicao ----------
snap = KT.split('private fun pvpMontarSnapshot')[1] \
         .split('private fun pvpSonsDoSnapshot')[0]
confere('snapshot sem campo novo (estado ja viajava)',
        'animVirada' not in snap and 'l.virado = v[6]' in KT)
confere('ease sem hold e linear nos tres',
        'clip.nome == "virarAgachado" ||' in KT and
        'clip.nome == "subirDefesaDarkness" || clip.nome == "subirDefesaBatuta" || clip.nome == "subirDefesaNuscas" || clip.nome == "subirDefesaAlex" || clip.nome == "subirDefesaPiu" || clip.nome == "subirDefesaMushi" -> 0f' in KT and
        'clip.nome == "subirDefesaDarkness" || clip.nome == "subirDefesaBatuta" || clip.nome == "subirDefesaNuscas" || clip.nome == "subirDefesaAlex" || clip.nome == "subirDefesaPiu" || clip.nome == "subirDefesaMushi" -> u' in KT)
confere('alfa vizinha e transicao cobrem os tres',
        'clipAtual.nome == "corridaInicioParadoDarkness" || clipAtual.nome == "corridaInicioParadoBatuta" || clipAtual.nome == "corridaInicioParadoNuscas" || clipAtual.nome == "corridaInicioParadoAlex" || clipAtual.nome == "corridaInicioParadoPiu" || clipAtual.nome == "corridaInicioParadoMushi" ->' in KT and
        '"descerDefesa", "descerDefesaDarkness", "descerDefesaBatuta", "descerDefesaNuscas", "descerDefesaAlex", "descerDefesaPiu", "descerDefesaMushi", "subirDefesa", "subirDefesaDarkness", "subirDefesaBatuta", "subirDefesaNuscas", "subirDefesaAlex", "subirDefesaPiu", "subirDefesaMushi",' in
        KT.split('val reacao = setOf')[1][:6000])  # v101

# ---------- geral ----------
nomes = re.findall(r'val CLIP_(\w+) = ClipAnim', KT)
soma = sum(len(parse_clip(n)) for n in nomes)
confere('total 5984 subquadros (pino v121), 389 clips', soma == 5984,
        f'soma={soma} clips={len(nomes)}')
confere('super canonico 70 intacto',
        re.search(r'super.{0,80}70', KT, re.I | re.S) is not None)
confere('sem raposa/bola roxa nos clips novos',
        all('raposa' not in q['pose'] for c in (ag, df, co)
            for q in c))

print(f'\n{total - len(falhas)}/{total} verdes')
raise SystemExit(1 if falhas else 0)
