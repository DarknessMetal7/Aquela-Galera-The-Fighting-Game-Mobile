#!/usr/bin/env python3
"""CLIPS DO DASH PRA FRENTE E DA FREADA (0.90.0).

Eram as duas lacunas nomeadas: dash pra frente
reusava o CLIP_CORRER pela fase do passo e a
freada/skid nao existia (soltar a corrida trocava
o correr pelo idle/defesa seco). CLIP_DASH_FRENTE
11 subquadros (teto dos 10,2 ticks do Batuta,
progresso pelo dashFrenteT) saindo em passada pra
emendar na corrida; CLIP_FREDA 10 ticks armado no
pre-passe ao ver correndo/dash-frente acabar sem
salto. Caixa por tick identica (dx=0; dash le o
correr pela fase, freada le o quadro real debaixo
com dx). PvP/replay sem campo novo. Parse na fonte
+ simulacoes espelho + asserts de ligacao/
intocaveis. Sem Java/Kotlin local: nao e o APK,
nao prova o aparelho.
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
            'rot': num('rot', 0.0), 'smear': num('smear', 0.0),
            'ghost': num('ghost', 0.0),
            'hit': 'hit =' in args})
    return quadros


dash = parse_clip('DASH_FRENTE')
freada = parse_clip('FREDA')
correr = parse_clip('CORRER')
FATOR = {'andar4': 1.0, 'andar5': 1.0, 'andar6': 1.0, 'pular3': 0.868, 'pular4': 1.009, 'pular5': 0.816, 'pular6': 0.973, 'hit3': 0.945, 'hit4': 0.932, 'hit5': 0.864, 'hit6': 0.959, 'cair3': 0.886, 'cair4': 0.591, 'cair5': 0.550, 'cair6': 0.805, # pino v150 (corpo novo)
         'correr4': 0.952, 'correr5': 0.995, 'correr6': 0.932, 'agachar3': 0.873, 'bloquear3': 1.007, 'virar': 1.0, 'virar2': 1.016, 'dash': 0.805, 'dash2': 0.832, 'dash3': 0.970, 'dash4': 0.850, 'esquiva': 0.861, 'esquiva2': 0.907, 'esquiva3': 0.927, 'esquiva4': 1.048, 'tonto': 1.0, 'tonto2': 1.0, # pino v151 (corpo2 novo)
                  'idle2': 1.0, 'idle3': 1.0, 'andar': 1.0, 'andar2': 1.0,
         'andar3': 1.0, 'correr': 0.959, 'correr2': 0.964,
         'correr3': 0.966}

# ---------- os clips ----------
confere('dashFrente: 11 subquadros/11 ticks, sem loop',
        len(dash) == 11 and
        sum(q['ticks'] for q in dash) == 11 and
        all(q['ticks'] == 1 for q in dash) and
        'CLIP_DASH_FRENTE, CLIP_FREDA,' in KT)
confere('freada: 10 subquadros/10 ticks, sem loop',
        len(freada) == 10 and
        sum(q['ticks'] for q in freada) == 10 and
        all(q['ticks'] == 1 for q in freada))
for nome, clip in (('dashFrente', dash), ('freada', freada)):
    confere(f'{nome}: dx=0, sem hitbox, esc sem esticar',
            all(q['dx'] == 0 and not q['hit'] and
                q['escY'] <= 1.0 and q['escX'] <= 1.015
                for q in clip))
confere('dash: guarda -> impulso -> disparo -> passada',
        [q['pose'] for q in dash] ==
        ['idle2', 'andar', 'andar2', 'andar3', 'andar4',
         'andar5', 'andar6', 'andar', 'andar2',
         'andar3', 'andar4'])  # pino v150
confere('dash: rot sobe ate 9 e sai em passada (4,5)',
        dash[0]['rot'] == 0 and max(q['rot'] for q in dash) == 9
        and dash[-1]['rot'] == 4.5 and
        dash[-1]['pose'] == 'andar4')  # pino v150
confere('dash: smear/ghost no nivel do correr, sem passar',
        max(q['smear'] for q in dash) <=
        max(q['smear'] for q in correr) + 0.001 and
        max(q['ghost'] for q in dash) <=
        max(q['ghost'] for q in correr) + 0.001)
confere('freada: passada -> pe plantado -> tronco tras -> guarda',
        [q['pose'] for q in freada] ==
        ['andar3', 'andar4', 'andar5', 'andar6', 'andar6',
         'andar6', 'andar6', 'idle3', 'idle2', 'idle2'])  # v150
confere('freada: rot cruza de +4,5 pra -5 e assenta em 0',
        freada[0]['rot'] == 4.5 and
        min(q['rot'] for q in freada) == -5 and
        freada[-1]['rot'] == 0 and
        all(freada[i]['rot'] >= freada[i + 1]['rot']
            for i in range(4)))
for nome, clip in (('dashFrente', dash), ('freada', freada)):
    alturas = [FATOR[q['pose']] * q['escY'] for q in clip]
    confere(f'{nome}: altura sem salto maior que 0,06',
            all(abs(alturas[i] - alturas[i + 1]) <= 0.06
                for i in range(len(clip) - 1)),
            f'alturas={[round(a, 3) for a in alturas]}')
confere('nenhuma pose de golpe/especial nos dois',
        all(q['pose'] not in ('especial', 'especial2', 'soco',
                              'chute', 'taunt', 'cair', 'cair2',
                              'agachar', 'bloquear')
            for c in (dash, freada) for q in c))
# dashFrenteT de cada estilo cabe nos 11 subquadros
tempos = [float(x) for x in re.findall(
    r'EstiloMecanica\([\d.]+f, [\d.]+f,\s*[\d.]+f, [\d.]+f,\s*'
    r'[\d.]+f, [\d.]+f, [\d.]+f, ([\d.]+)f,', KT)]
confere('dashFrenteT dos 6 estilos: teto 0,17s = 10,2 ticks',
        len(tempos) == 6 and max(tempos) == 0.17 and
        min(tempos) >= 0.13, f'tempos={tempos}')

# ---------- linhas do tempo simuladas ----------
for nome, ticks in (('dash Batuta 0,17s', Fraction(17, 100)),
                    ('dash Alex 0,13s', Fraction(13, 100)),
                    ('freada 10 ticks', Fraction(10, 60))):
    n = 11 if 'dash' in nome else 10
    T, vistos = ticks, []
    while T > 0:
        prog = min(Fraction(999, 1000),
                   max(Fraction(0), 1 - T / ticks))
        vistos.append(int(prog * n))
        T -= Fraction(1, 60)
    # estilo curto mapeia o progresso nos 11 subquadros
    # (pula alguns, igual ao dashTras): comeca no 0,
    # anda monotonicamente e chega perto do fim
    confere(f'linha do tempo {nome}: comeca 0, anda ate o fim',
            vistos[0] == 0 and vistos[-1] >= n - 2 and
            vistos == sorted(vistos), f'vistos={vistos}')

# ---------- pre-passe da freada ----------
des = KT.split('private fun desenharSprite')[1]
confere('pre-passe arma freada antes de selecionar o quadro',
        des.index('pre-passe da FREDA') <
        des.index('quadroAtualFrac(l, idleForcado)') and
        'l.animCorrendoAnterior == 1' in des and
        'l.animDashFrenteAnterior == 1' in des and
        'l.animFreadaT = 10f / 60f' in des)
pre = des.split('pre-passe da FREDA')[1].split('poseDoLutador')[0]
confere('armar exige fim de corrida/dash sem salto/virada',
        '!saltoVirada' in pre and '!l.correndo' in pre and
        'l.dashT <= 0f' in pre and
        'virado != l.animViradoAnterior' in pre and
        'l.blockstun <= 0f' in pre and
        'l.bloqueioT <= 0f' in pre and
        'l.evasaoT <= 0f' in pre and
        'l.puloPreT <= 0f' in pre and
        '!l.agachado' in pre)
confere('relogio anda, salto cancela, anteriores gravados',
        'l.animFreadaT -= dtVisual.coerceIn(0f, 0.05f)' in des
        and des.count('l.animFreadaT = 0f') >= 1 and
        'l.animCorrendoAnterior =' in des and
        'l.animDashFrenteAnterior =' in des)

# ---------- selecao e cancelamentos ----------
sel = KT.split('private fun quadroAtualFrac')[1] \
        .split('private fun quadroAtual(')[0]
confere('freada depois de golpe/hit/block/postura, antes da defesa',
        sel.index('l.ataque in 1..8') < sel.index('CLIP_FREDA') and
        sel.index('l.hitstun > 0f') < sel.index('CLIP_FREDA') and
        sel.index('l.bloqueioT > 0f') < sel.index('CLIP_FREDA') and
        sel.index('CLIP_SUBIR_DEFESA') < sel.index('CLIP_FREDA') and
        sel.index('CLIP_FREDA') <
        sel.index('indiceLoopFrac(clipDef, ritmo * 0.7f)'))
confere('freada so no neutro de chao (cancela no resto)',
        '!l.correndo && !l.agachado && fase == 1' in sel and
        'l.animPosturaT <= 0f' in sel and
        'l.animViradaTipo == 0' in sel)
confere('dash frente no lugar do correr reusado, progresso do estilo',
        'l.dashT > 0f && l.dashDir == l.virado' in sel and
        'estiloMecanica(l.def).dashFrenteT' in sel and
        sel.index('CLIP_DASH_FRENTE') <
        sel.index('indicePassoFrac(clipCor, l.fasePasso)') and
        'l.correndo || (l.dashT > 0f' not in sel)
confere('dash tras e correr intactos na selecao',
        'CLIP_DASH_TRAS' in sel and
        'indicePassoFrac(clipCor, l.fasePasso)' in sel)

# ---------- caixa por tick identica ----------
hurt = KT.split('private fun caixaHurtMundo')[1] \
         .split('private fun caixaHitMundo')[0]
confere('dash frente: hurtbox do correr pela fase (a de antes)',
        '"dashFrente", "dashFrenteDarkness", "dashFrenteBatuta", "dashFrenteNuscas", "dashFrenteAlex", "dashFrentePiu", "dashFrenteMushi" -> CLIP_CORRER.quadros[' in hurt and
        'indicePassoFrac(CLIP_CORRER,' in hurt)
confere('freada: hurtbox do quadro real debaixo (hurt + dx)',
        '"freada", "freadaDarkness", "freadaBatuta", "freadaNuscas", "freadaAlex", "freadaPiu", "freadaMushi" -> {' in hurt and
        '"freada", "freadaDarkness", "freadaBatuta", "freadaNuscas", "freadaAlex", "freadaPiu", "freadaMushi" -> when {' in hurt and
        'l.defendendo -> (if (l.agachado)' in hurt and
        'l.andando != 0 -> CLIP_ANDAR.quadros[' in hurt and
        'return caixaMundo(l, quadro,' in hurt)
bloquear = parse_clip('BLOQUEAR')
confere('dx do loop de guarda existe (por isso trocar o quadro)',
        any(q['dx'] != 0 for q in bloquear) and
        all(q['dx'] == 0 for q in dash + freada))
push = KT.split('private fun caixaPushMundo')[1] \
         .split('private fun resolverPushbox')[0]
confere('pushbox nao le clip (intacta)',
        'freada' not in push and 'dashFrente' not in push and
        'quadroAtual' not in push)
confere('fisica intacta: dash 3,0x e parar para na hora',
        'val velDash = vel * if (l.dashDir == l.virado) 3.0f' in KT
        and 'animFreada' not in KT.split('private fun fisica')[1]
            .split('private fun aplicarDano')[0])

# ---------- PvP/replay, ease/alfa/transicao ----------
snap = KT.split('private fun pvpMontarSnapshot')[1] \
         .split('private fun pvpSonsDoSnapshot')[0]
confere('snapshot sem campo novo (estado ja viajava)',
        'animFreada' not in snap and 'dashFrente' not in snap and
        'l.dashT = f(25)' in KT and 'l.correndo = b(27)' in KT)
confere('ease: dash hold 0,22, freada sem hold ease-out',
        'clip.nome == "dashFrenteDarkness" || clip.nome == "dashFrenteBatuta" || clip.nome == "dashFrenteNuscas" || clip.nome == "dashFrenteAlex" || clip.nome == "dashFrentePiu" || clip.nome == "dashFrenteMushi" -> 0.22f' in KT and
        'clip.nome == "freadaDarkness" || clip.nome == "freadaBatuta" || clip.nome == "freadaNuscas" || clip.nome == "freadaAlex" || clip.nome == "freadaPiu" || clip.nome == "freadaMushi" -> 0f' in KT and
        'clip.nome == "freada" ||' in KT and
        '1f - (1f - u) * (1f - u)' in KT)  # v91 soma pouso no ease-out
confere('alfa vizinha e transicao cobrem os dois',
        'clipAtual.nome == "dashFrente" ||' in KT and
        'clipAtual.nome == "freada" ||' in KT and
        '"dashFrente", "dashFrenteDarkness", "dashFrenteBatuta", "dashFrenteNuscas", "dashFrenteAlex", "dashFrentePiu", "dashFrenteMushi", "freada", "freadaDarkness", "freadaBatuta", "freadaNuscas", "freadaAlex", "freadaPiu", "freadaMushi",' in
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
        all('raposa' not in q['pose'] for c in (dash, freada)
            for q in c))

print(f'\n{total - len(falhas)}/{total} verdes')
raise SystemExit(1 if falhas else 0)
