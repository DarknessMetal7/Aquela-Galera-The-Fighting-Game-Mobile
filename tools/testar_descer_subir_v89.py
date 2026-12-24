#!/usr/bin/env python3
"""CLIPS DE DESCER/SUBIR (0.89.0) -- agachar <-> em pe.

Era a lacuna de animacao que sobrou: apertar/soltar
o BAIXO trocava o loop do idle pelo do agachar (e a
guarda em pe pela guarda baixa) seco, em fase
qualquer do ritmo, com so o fantasma de transicao
de 0,08s e o squash de 2%. Quatro clips proprios de
8 ticks so de desenho: DESCER/SUBIR (neutro) e
DESCER_DEFESA/SUBIR_DEFESA (sem soltar o TRAS,
inclusive trocando a postura no blockstun), SUBIR
espelho exato do DESCER. Caixa por tick identica:
dx=0 e a hurtbox le o QUADRO REAL debaixo do clip
(hurt + dx, inclusive o dx do loop de guarda).
PvP/replay sem campo novo. Parse na fonte +
simulacoes espelho + asserts de ligacao/intocaveis.
Sem Java/Kotlin local: nao e o APK, nao prova o
aparelho.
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


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v131) (pino v130) (pino v129) (pino v128) (pino v126) (pino v125) (pino v124) (pino v123) (pino v122) (pino v121) (pino v119) (pino v118) (pino v117) (pino v116) (pino v115) (pino v114) (pino v113) (pino v112) (pino v111) (pino v110) (pino v109) (pino v108) (pino v107) (pino v106) (pino v105) (pino v104) (pino v103) (pino v102) (pino v101) (pino v100) (pino v99) (pino v98) (pino v97) (pino v132) (pino atualizado)',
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


descer = parse_clip('DESCER')
subir = parse_clip('SUBIR')
descer_d = parse_clip('DESCER_DEFESA')
subir_d = parse_clip('SUBIR_DEFESA')
clips = {'descer': descer, 'subir': subir,
         'descerDefesa': descer_d, 'subirDefesa': subir_d}
FATOR = {'andar4': 1.0, 'andar5': 1.0, 'andar6': 1.0, 'pular3': 0.868, 'pular4': 1.009, 'pular5': 0.816, 'pular6': 0.973, 'hit3': 0.945, 'hit4': 0.932, 'hit5': 0.864, 'hit6': 0.959, 'cair3': 0.886, 'cair4': 0.591, 'cair5': 0.550, 'cair6': 0.805, # pino v150 (corpo novo)
         'correr4': 0.952, 'correr5': 0.995, 'correr6': 0.932, 'agachar3': 0.873, 'bloquear3': 1.007, 'virar': 1.0, 'virar2': 1.016, 'dash': 0.805, 'dash2': 0.832, 'dash3': 0.970, 'dash4': 0.850, 'esquiva': 0.861, 'esquiva2': 0.907, 'esquiva3': 0.927, 'esquiva4': 1.048, 'tonto': 1.0, 'tonto2': 1.0, # pino v151 (corpo2 novo)
                  'idle': 1.0, 'idle2': 1.0, 'idle3': 1.0,
         'agachar': 0.875, 'agachar2': 0.914,
         'bloquear': 1.016, 'bloquear2': 1.036}

# ---------- os clips ----------
for nome, clip in clips.items():
    confere(f'{nome}: 8 subquadros/8 ticks, sem loop',
            len(clip) == 8 and
            sum(q['ticks'] for q in clip) == 8 and
            all(q['ticks'] == 1 for q in clip))
    confere(f'{nome}: dx=0, sem hitbox, ghost baixo',
            all(q['dx'] == 0 and not q['hit'] and
                q['ghost'] <= 0.07 for q in clip))
    confere(f'{nome}: escY nao estica o rosto (<=1,03)',
            all(q['escY'] <= 1.03 for q in clip) and
            all(q['escX'] <= 1.02 for q in clip))

confere('descer: guarda -> dobra -> fundo aprovado',
        [q['pose'] for q in descer] ==
        ['idle2', 'idle3', 'idle3', 'agachar2',
         'agachar2', 'agachar', 'agachar', 'agachar'])
confere('descerDefesa: guarda em pe -> guarda baixa',
        [q['pose'] for q in descer_d] ==
        ['bloquear', 'bloquear2', 'bloquear2', 'agachar2',
         'agachar2', 'agachar', 'agachar', 'agachar'])
for nome, ida, volta in (('neutro', descer, subir),
                         ('defesa', descer_d, subir_d)):
    confere(f'subir {nome} e o espelho exato do descer',
            all(volta[i]['pose'] == ida[7 - i]['pose'] and
                volta[i]['dy'] == ida[7 - i]['dy'] and
                volta[i]['escX'] == ida[7 - i]['escX'] and
                volta[i]['escY'] == ida[7 - i]['escY'] and
                volta[i]['rot'] == ida[7 - i]['rot'] and
                volta[i]['ghost'] == ida[7 - i]['ghost']
                for i in range(8)))
for nome, clip in (('descer', descer),
                   ('descerDefesa', descer_d)):
    alturas = [FATOR[q['pose']] * q['escY'] for q in clip]
    confere(f'{nome}: altura desce em degraus sem salto',
            alturas[0] >= 0.97 and alturas[-1] == 0.72 and
            all(alturas[i] - alturas[i + 1] <= 0.12
                for i in range(7)) and
            all(alturas[i] >= alturas[i + 1] - 0.01
                for i in range(7)),
            f'alturas={[round(a, 3) for a in alturas]}')
confere('nenhuma pose de golpe/especial nos quatro',
        all(q['pose'] not in ('especial', 'especial2', 'soco',
                              'chute', 'taunt', 'cair', 'cair2')
            for c in clips.values() for q in c))
confere('quatro clips em CLIPS_ANIM, loop = false',
        'CLIP_DESCER, CLIP_SUBIR,' in KT and
        'CLIP_DESCER_DEFESA, CLIP_SUBIR_DEFESA,' in KT)  # v91 soma pre-pulo/pouso antes do MAX

# ---------- linha do tempo simulada ----------
T = dur = Fraction(8, 60)
vistos = []
for _ in range(11):
    if T > 0:
        prog = min(Fraction(999, 1000),
                   max(Fraction(0), 1 - T / dur))
        vistos.append(int(prog * 8))
        T -= Fraction(1, 60)
confere('linha do tempo 8 ticks: um quadro por tick',
        vistos == list(range(8)), f'vistos={vistos}')

# ---------- tipo da postura (espelho do when) ----------
def tipo(agachado, defendendo):
    if agachado and defendendo:
        return 3
    if agachado:
        return 1
    if defendendo:
        return 4
    return 2


confere('tipo: descer/subir neutro e defendendo',
        tipo(True, False) == 1 and tipo(False, False) == 2 and
        tipo(True, True) == 3 and tipo(False, True) == 4)
des = KT.split('private fun desenharSprite')[1]
confere('pre-passe arma postura antes de selecionar o quadro',
        des.index('pre-passe da POSTURA') <
        des.index('quadroAtualFrac(l, idleForcado)') and
        'l.animAgachadoAnterior >= 0' in des and
        'l.agachado && l.defendendo -> 3' in des and
        'l.animPosturaT = 8f / 60f' in des)
confere('armar exige neutro de verdade (blockstun arma)',
        'l.bloqueioT <= 0f' in des and
        'l.tonturaT <= 0f' in des and
        'l.evasaoT <= 0f' in des and
        'l.rolamentoT <= 0f' in des and
        'l.puloPreT <= 0f' in des and
        'l.pousoT <= 0.01f && l.dashT <= 0f' in des and
        'l.blockstun' not in
        des.split('pre-passe da POSTURA')[1]
           .split('pre-passe da FREDA')[0])
confere('salto nao arma; relogio anda e zera no salto/fim',
        'dtVirada > 0.25f' in des and
        'abs(x - l.animXAnterior) > 120f' in des and
        des.count('l.animPosturaTipo = 0') >= 2 and
        'l.animPosturaT -= dtVisual.coerceIn(0f, 0.05f)' in des and
        'l.animAgachadoAnterior =' in des)

# ---------- selecao e cancelamentos ----------
sel = KT.split('private fun quadroAtualFrac')[1] \
        .split('private fun quadroAtual(')[0]
confere('selecao depois de golpe/hit/block/levantar/virar',
        sel.index('l.ataque in 1..8') <
        sel.index('CLIP_DESCER') and
        sel.index('l.hitstun > 0f') <
        sel.index('CLIP_DESCER') and
        sel.index('l.bloqueioT > 0f') <
        sel.index('CLIP_DESCER') and
        sel.index('l.levantarT > 0.02f') <
        sel.index('CLIP_DESCER') and
        sel.index('CLIP_VIRAR_AGACHADO') <
        sel.index('CLIP_DESCER'))
confere('selecao antes de defesa/agachar/correr reais',
        sel.index('CLIP_SUBIR_DEFESA') <
        sel.index('indiceLoopFrac(clipDef, ritmo * 0.7f)') and
        sel.index('CLIP_SUBIR_DEFESA') <
        sel.index('clipAg, ritmo * 0.6f'))
confere('so enquanto a postura continua a mesma',
        '1 -> l.agachado && !l.defendendo' in sel and
        '2 -> !l.agachado && !l.defendendo' in sel and
        '3 -> l.agachado && l.defendendo' in sel and
        '4 -> !l.agachado && l.defendendo' in sel and
        '!l.correndo && fase == 1' in sel and
        'l.animViradaTipo == 0' in sel)

# ---------- caixa por tick identica ----------
hurt = KT.split('private fun caixaHurtMundo')[1] \
         .split('private fun caixaHitMundo')[0]
confere('hurtbox le o quadro real debaixo (hurt + dx)',
        '"descer", "descerDarkness", "descerBatuta", "descerNuscas", "descerAlex", "descerPiu", "descerMushi", "subir", "subirDarkness", "subirBatuta", "subirNuscas", "subirAlex", "subirPiu", "subirMushi", "descerDefesa", "descerDefesaDarkness", "descerDefesaBatuta", "descerDefesaNuscas", "descerDefesaAlex", "descerDefesaPiu", "descerDefesaMushi",' in hurt and
        '"virarAgachado", "virarAgachadoDarkness", "virarAgachadoBatuta", "virarAgachadoNuscas", "virarAgachadoAlex", "virarAgachadoPiu", "virarAgachadoMushi", "descer", "descerDarkness", "descerBatuta", "descerNuscas", "descerAlex", "descerPiu", "descerMushi" ->' in hurt and
        '"virarDefesa", "virarDefesaDarkness", "virarDefesaBatuta", "virarDefesaNuscas", "virarDefesaAlex", "virarDefesaPiu", "virarDefesaMushi", "descerDefesa", "descerDefesaDarkness", "descerDefesaBatuta", "descerDefesaNuscas", "descerDefesaAlex", "descerDefesaPiu", "descerDefesaMushi",' in hurt and
        'return caixaMundo(l, quadro,' in hurt)
bloquear = parse_clip('BLOQUEAR')
confere('dx do loop de guarda existe (por isso trocar o quadro)',
        any(q['dx'] != 0 for q in bloquear) and
        all(q['dx'] == 0 for q in descer_d + subir_d))
push = KT.split('private fun caixaPushMundo')[1] \
         .split('private fun resolverPushbox')[0]
confere('pushbox nao le clip (intacta)',
        'descer' not in push and 'quadroAtual' not in push)
confere('agachado mecanico intacto (troca na hora)',
        'l.agachado = baixo && l.noChao()' in KT)

# ---------- PvP/replay, ease/alfa/transicao ----------
snap = KT.split('private fun pvpMontarSnapshot')[1] \
         .split('private fun pvpSonsDoSnapshot')[0]
confere('snapshot sem campo novo (estado ja viajava)',
        'animPostura' not in snap and
        'b(l.agachado), b(l.defendendo)' in KT)
confere('ease sem hold e linear nos quatro',
        'clip.nome == "descer" ||' in KT and
        'clip.nome == "subirDefesaDarkness" || clip.nome == "subirDefesaBatuta" || clip.nome == "subirDefesaNuscas" || clip.nome == "subirDefesaAlex" || clip.nome == "subirDefesaPiu" || clip.nome == "subirDefesaMushi" -> 0f' in KT and
        'clip.nome == "subirDefesaDarkness" || clip.nome == "subirDefesaBatuta" || clip.nome == "subirDefesaNuscas" || clip.nome == "subirDefesaAlex" || clip.nome == "subirDefesaPiu" || clip.nome == "subirDefesaMushi" -> u' in KT)
confere('alfa vizinha e transicao cobrem os quatro',
        'clipAtual.nome == "corridaInicioParadoDarkness" || clipAtual.nome == "corridaInicioParadoBatuta" || clipAtual.nome == "corridaInicioParadoNuscas" || clipAtual.nome == "corridaInicioParadoAlex" || clipAtual.nome == "corridaInicioParadoPiu" || clipAtual.nome == "corridaInicioParadoMushi" ->' in KT and
        '"descerDefesa", "descerDefesaDarkness", "descerDefesaBatuta", "descerDefesaNuscas", "descerDefesaAlex", "descerDefesaPiu", "descerDefesaMushi", "subirDefesa", "subirDefesaDarkness", "subirDefesaBatuta", "subirDefesaNuscas", "subirDefesaAlex", "subirDefesaPiu", "subirDefesaMushi",' in
        KT.split('val reacao = setOf')[1][:6000])  # v101

# ---------- geral ----------
nomes = re.findall(r'val CLIP_(\w+) = ClipAnim', KT)
soma = sum(len(parse_clip(n)) for n in nomes)
confere('total 5984 subquadros (pino v121), 389 clips',
        soma == 5984 and len(nomes) == 389,
        f'soma={soma} clips={len(nomes)}')
confere('super canonico 70 intacto',
        re.search(r'super.{0,80}70', KT, re.I | re.S) is not None)
confere('sem raposa/bola roxa nos clips novos',
        all('raposa' not in q['pose']
            for c in clips.values() for q in c))

print(f'\n{total - len(falhas)}/{total} verdes')
raise SystemExit(1 if falhas else 0)
