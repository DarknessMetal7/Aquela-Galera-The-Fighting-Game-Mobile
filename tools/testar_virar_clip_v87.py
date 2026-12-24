#!/usr/bin/env python3
"""CLIP PROPRIO DE VIRAR DE LADO (Mobile 0.87.0).

Era a lacuna de animacao que sobrou: cruzar de lado
(oponente pula por cima e pousa atras) trocava o
espelho seco, com so um squash de 0,09s sobre a
guarda ja virada. CLIP_VIRAR novo: 8 subquadros em
8 ticks, guarda -> passo cruzado -> perfil estreito
(escX 0,55) ainda na virada ANTIGA (quadros 0-3),
espelha no ponto mais estreito e abre pra guarda
nova. Virado mecanico troca na hora (facing lock
intacto); clip so desenho, armado no desenharSprite
ao ver o virado mudar sem salto. Caixa por tick
identica (hurtbox do idle/andar real), PvP/replay
sem campo novo (virado ja viajava no snapshot).

Parse do clip na fonte + simulacao da linha do tempo
da virada + asserts de ligacao e intocaveis. Sem
Java/Kotlin local: nao e o APK, nao prova o aparelho.
"""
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


virar = parse_clip('VIRAR')

# ---------- o clip ----------
confere('virar 8 subquadros/8 ticks (0,133s)',
        len(virar) == 8 and
        sum(q['ticks'] for q in virar) == 8 and
        all(q['ticks'] == 1 for q in virar))
confere('virar entra/sai na guarda (idle2 nas pontas)',
        virar[0]['pose'] == 'idle2' and
        virar[-1]['pose'] == 'idle2' and
        virar[0]['escX'] == 1.0 and virar[-1]['escX'] == 1.0)
confere('virar poses so aprovadas (guarda/passo)',
        [q['pose'] for q in virar] ==
        ['idle2', 'idle3', 'andar', 'andar3',
         'andar3', 'andar', 'idle3', 'idle2'])
confere('virar perfil estreito no meio (escX 0,55)',
        virar[3]['escX'] == 0.55 and virar[4]['escX'] == 0.55 and
        min(q['escX'] for q in virar) == 0.55)
confere('virar escX simetrico (fecha e abre igual)',
        all(virar[i]['escX'] == virar[7 - i]['escX']
            for i in range(8)) and
        [q['escX'] for q in virar[:4]] ==
        sorted((q['escX'] for q in virar[:4]), reverse=True))
confere('virar dy/escY/ghost simetricos, rot antissimetrico',
        all(virar[i]['dy'] == virar[7 - i]['dy'] and
            virar[i]['escY'] == virar[7 - i]['escY'] and
            virar[i]['ghost'] == virar[7 - i]['ghost'] and
            virar[i]['rot'] == -virar[7 - i]['rot']
            for i in range(8)))
confere('virar dx=0 e sem hitbox (pe plantado)',
        all(q['dx'] == 0 and not q['hit'] for q in virar))
confere('virar ghost baixo (<=0,09) e escY sem achatar',
        all(q['ghost'] <= 0.09 and q['escY'] >= 1.0
            for q in virar))
confere('virar nao e loop (loop = false)',
        'QuadroAnim("idle2", 1, hurt = HURT_PE)), loop = false)'
        in KT.split('val CLIP_VIRAR')[1][:1400])

# ---------- linha do tempo simulada ----------
# Espelho do motor: arma com T=8/60 no desenho em que o
# virado muda, selecao pelo progresso 1-T/dur e o
# relogio decrementa tambem nesse desenho (dt=1 tick).
from fractions import Fraction
T, dur, dt = Fraction(8, 60), Fraction(8, 60), Fraction(1, 60)
vistos = []
for _ in range(12):
    if T > 0:
        prog = min(Fraction(999, 1000), max(Fraction(0), 1 - T / dur))
        vistos.append(int(prog * 8))
        T -= dt
confere('linha do tempo: quadros 0-7, um por tick',
        vistos == list(range(8)), f'vistos={vistos}')
confere('espelho troca no perfil (0-3 antiga, 4-7 nova)',
        'idxQuadro < clipAtual.quadros.size / 2' in KT and
        'l.animViradaDe else virado' in KT)

# ---------- ligacao na selecao ----------
sel = KT.split('private fun quadroAtualFrac')[1] \
        .split('private fun quadroAtual(')[0]
confere('selecao do virar depois de agachar/correr/dash',
        sel.index('clipAg, ritmo * 0.6f') <
        sel.index('Triple(clipVirar1,') and
        sel.index('CLIP_DASH_TRAS') < sel.index('Triple(clipVirar1,') and
        sel.index('Triple(clipVirar1,') <
        sel.index('indicePassoFrac(clipAnd, l.fasePasso)'))
confere('selecao so parado/andando em pe na luta',
        'l.animViradaT > 0f && l.animViradaTipo == 1' in sel and
        '!l.agachado && !l.defendendo' in sel and
        '!l.correndo && l.dashT <= 0f' in sel and
        'fase == 1' in sel.split('Triple(clipVirar1,')[0][-1200:])
confere('golpe/hit/block tem prioridade sobre o virar',
        sel.index('l.ataque in 1..8') < sel.index('Triple(clipVirar1,') and
        sel.index('l.hitstun > 0f') < sel.index('Triple(clipVirar1,') and
        sel.index('l.bloqueioT > 0f') < sel.index('Triple(clipVirar1,'))

# ---------- caixa por tick identica ----------
hurt = KT.split('private fun caixaHurtMundo')[1] \
         .split('private fun caixaHitMundo')[0]
confere('hurtbox do virar = andar/idle real (sem caixa nova)',
        '"virar", "virarDarkness", "virarBatuta", "virarNuscas", "virarAlex", "virarPiu", "virarMushi", "virarAgachado", "virarAgachadoDarkness", "virarAgachadoBatuta", "virarAgachadoNuscas", "virarAgachadoAlex", "virarAgachadoPiu", "virarAgachadoMushi", "virarDefesa", "virarDefesaDarkness", "virarDefesaBatuta", "virarDefesaNuscas", "virarDefesaAlex", "virarDefesaPiu", "virarDefesaMushi",' in hurt and
        'indicePassoFrac(CLIP_ANDAR,' in hurt and
        'indiceLoopFrac(CLIP_IDLE,' in hurt)
push = KT.split('private fun caixaPushMundo')[1] \
         .split('private fun resolverPushbox')[0]
confere('pushbox nao le clip (intacta)',
        'virar' not in push and 'quadroAtual' not in push)

# ---------- armar no desenho (pre-passe) ----------
des = KT.split('private fun desenharSprite')[1]
confere('pre-passe arma antes de selecionar o quadro',
        des.index('pre-passe da VIRADA') <
        des.index('quadroAtualFrac(l, idleForcado)'))
confere('salto de tempo/posicao/def/skin nao arma',
        'dtVirada > 0.25f' in des and
        'abs(x - l.animXAnterior) > 120f' in des and
        'l.def.nome != l.animDefAnterior' in des and
        'l.skin != l.animSkinAnterior' in des)
confere('tipo 1 so em pe parado/andando; resto v88/squash',
        'l.animViradaTipo = when {' in des and
        '!l.correndo && l.dashT <= 0f -> 1' in des and
        'l.evasaoT > 0f ||' in des and
        'in 1..3 -> 8f / 60f' in des)
confere('relogio decrementa no desenho que armou',
        'Decrementa tambem no desenho que armou' in des and
        'if (l.animViradaT > 0f) {' in des)
confere('squash antigo so sem clip (sem dobrar o estreito)',
        'l.animViradaT > 0f && !l.animViradaClip' in des)
confere('virado mecanico intacto (facing lock de sempre)',
        'if (neutroNoChao(j1)) j1.virado =' in KT and
        'l.evasaoT <= 0f' in KT.split('fun neutroNoChao')[1][:400])

# ---------- PvP/replay sem campo novo ----------
snap = KT.split('private fun pvpMontarSnapshot')[1] \
         .split('private fun pvpSonsDoSnapshot')[0]
confere('snapshot sem campo da virada (virado ja viajava)',
        'animVirada' not in snap and 'l.virado = v[6]' in KT)

# ---------- ease/alfa/transicao cobrem o clip ----------
confere('ease do virar sem hold e linear',
        'clip.nome == "virar" ||' in KT and
        'clip.nome == "subirDefesaDarkness" || clip.nome == "subirDefesaBatuta" || clip.nome == "subirDefesaNuscas" || clip.nome == "subirDefesaAlex" || clip.nome == "subirDefesaPiu" || clip.nome == "subirDefesaMushi" -> u' in KT)
confere('alfa da pose vizinha e transicao cobrem virar',
        'clipAtual.nome == "corridaInicioParadoDarkness" || clipAtual.nome == "corridaInicioParadoBatuta" || clipAtual.nome == "corridaInicioParadoNuscas" || clipAtual.nome == "corridaInicioParadoAlex" || clipAtual.nome == "corridaInicioParadoPiu" || clipAtual.nome == "corridaInicioParadoMushi" ->' in KT and
        '"descerDefesa", "descerDefesaDarkness", "descerDefesaBatuta", "descerDefesaNuscas", "descerDefesaAlex", "descerDefesaPiu", "descerDefesaMushi", "subirDefesa", "subirDefesaDarkness", "subirDefesaBatuta", "subirDefesaNuscas", "subirDefesaAlex", "subirDefesaPiu", "subirDefesaMushi",' in KT.split('val reacao = setOf')[1][:6000])  # v101

# ---------- geral ----------
nomes = re.findall(r'val CLIP_(\w+) = ClipAnim', KT)
soma = sum(len(parse_clip(n)) for n in nomes)
confere('total 5984 subquadros (pino v121), 389 clips', soma == 5984,
        f'soma={soma} clips={len(nomes)}')
confere('clip novo em CLIPS_ANIM',
        'CLIP_VIRAR_CORRIDA, CLIP_DASH_FRENTE, CLIP_FREDA,' in KT)
confere('super canonico 70 intacto',
        re.search(r'super.{0,80}70', KT, re.I | re.S) is not None)
confere('sem pose de especial no virar (Darkness so garra)',
        all(q['pose'] not in ('especial', 'especial2', 'soco')
            for q in virar))

print(f'\n{total - len(falhas)}/{total} verdes')
raise SystemExit(1 if falhas else 0)
