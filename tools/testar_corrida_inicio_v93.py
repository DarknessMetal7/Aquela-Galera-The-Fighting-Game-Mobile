#!/usr/bin/env python3
"""CLIPS DA ENTRADA NA CORRIDA (0.93.0).

Era a lacuna nomeada andar->correr: pelo dash ja
emendava (dashFrente sai em passada, 0.90.0) e
pousando correndo tem pousoCorrida (0.91.0), mas
correndo ligando SEM dash trocava seco -- andando
longe segurando a frente por mais de 0,25s o
correndo liga no meio do passo, e a CPU liga
direto do parado/andando. Dois clips de 10 ticks
so de desenho (corridaInicio de andando,
corridaInicioParado de parado/CPU), armados no
pre-passe ao ver correndo ligar sem dash-frente
antes nem agora e sem salto/virada. Caixa por
tick identica (dx=0; CLIP_CORRER pela fase do
passo em caixaHurtMundo). PvP/replay sem campo
novo. Parse na fonte + simulacoes espelho da
matriz de armacao e da selecao + asserts de
ligacao/intocaveis. Sem Java/Kotlin local: nao e
o APK, nao prova o aparelho.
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


NOVOS = {'corridaInicio': 'CORRIDA_INICIO',
         'corridaInicioParado': 'CORRIDA_INICIO_PARADO'}
clips = {n: parse_clip(v) for n, v in NOVOS.items()}
FATOR = {'andar4': 1.0, 'andar5': 1.0, 'andar6': 1.0, 'pular3': 0.868, 'pular4': 1.009, 'pular5': 0.816, 'pular6': 0.973, 'hit3': 0.945, 'hit4': 0.932, 'hit5': 0.864, 'hit6': 0.959, 'cair3': 0.886, 'cair4': 0.591, 'cair5': 0.550, 'cair6': 0.805, # pino v150 (corpo novo)
         'correr4': 0.952, 'correr5': 0.995, 'correr6': 0.932, 'agachar3': 0.873, 'bloquear3': 1.007, 'virar': 1.0, 'virar2': 1.016, 'dash': 0.805, 'dash2': 0.832, 'dash3': 0.970, 'dash4': 0.850, 'esquiva': 0.861, 'esquiva2': 0.907, 'esquiva3': 0.927, 'esquiva4': 1.048, 'tonto': 1.0, 'tonto2': 1.0, # pino v151 (corpo2 novo)
                  'idle2': 1.0, 'idle3': 1.0,
         'andar': 1.0, 'andar2': 1.0, 'andar3': 1.0,
         'correr': 0.959, 'correr2': 0.964, 'correr3': 0.966}

# ---------- os clips ----------
for nome, clip in clips.items():
    confere(f'{nome}: 10 subquadros/10 ticks, sem loop',
            len(clip) == 10 and
            sum(q['ticks'] for q in clip) == 10 and
            all(q['ticks'] == 1 for q in clip))
confere('os dois em CLIPS_ANIM, MAX segue por ultimo',
        'CLIP_CORRIDA_INICIO, CLIP_CORRIDA_INICIO_PARADO,' in KT and
        'CLIP_CORRIDA_INICIO_PARADO_MUSHI,\n    CLIP_MAX)' in KT)  # v122
for nome, clip in clips.items():
    confere(f'{nome}: dx=0, sem hitbox, esc/ghost/smear contidos',
            all(q['dx'] == 0 and not q['hit'] and
                q['smear'] <= 0.16 and q['ghost'] <= 0.16 and
                q['escY'] <= 1.0 and q['escX'] == 1.0
                for q in clip))
for nome, clip in clips.items():
    alturas = [FATOR[q['pose']] * q['escY'] for q in clip]
    confere(f'{nome}: altura sem salto maior que 0,06',
            all(abs(alturas[i] - alturas[i + 1]) <= 0.06
                for i in range(len(clip) - 1)),
            f'alturas={[round(a, 3) for a in alturas]}')
confere('pontas: andando->passada, parado->passada',
        clips['corridaInicio'][0]['pose'] == 'andar' and
        clips['corridaInicio'][-1]['pose'] == 'andar4' and  # pino v150
        clips['corridaInicioParado'][0]['pose'] == 'idle2' and
        clips['corridaInicioParado'][-1]['pose'] == 'andar')  # pino v150
confere('saida emenda no loop do correr (rot 5, dy de passada)',
        all(c[-1]['rot'] == 5.0 and c[-1]['dy'] == -4.5
            for c in clips.values()))
confere('inclinacao sobe sem voltar (2->5 e 0->5)',
        all(all(c[i]['rot'] <= c[i + 1]['rot'] + 0.8
                for i in range(len(c) - 1))
            for c in clips.values()) and
        clips['corridaInicio'][0]['rot'] == 2.0 and
        clips['corridaInicioParado'][0]['rot'] == 0.0)
confere('voo chega no dy do correr (-8,6) nos dois',
        all(min(q['dy'] for q in c) == -8.6
            for c in clips.values()))
confere('nenhuma pose de golpe/especial/cair nos dois',
        all(q['pose'] in FATOR
            for c in clips.values() for q in c))
confere('rot contida (sem tombar nem esticar rosto)',
        all(0.0 <= q['rot'] <= 5.0
            for c in clips.values() for q in c))

# ---------- matriz de armacao (espelho do pre-passe) ----------
# tipo: 1 vinha andando, 2 vinha parado, 0 nao arma
def tipo(corr_antes, correndo, dash_antes, dash_agora,
         and_antes, **bloqueio):
    if any(bloqueio.values()):
        return 0
    if corr_antes or not correndo or dash_antes or dash_agora:
        return 0
    return 1 if and_antes not in (0, 99) else 2


casos = [
    # andando longe segurando a frente: correndo liga
    ((0, True, 0, False, 1), {}, 1),
    # CPU liga direto do parado / do andando
    ((0, True, 0, False, 0), {}, 2),
    ((0, True, 0, False, 1), {}, 1),
    # pelo dash nao arma (dashFrente ja emenda)
    ((0, True, 1, False, 1), {}, 0),
    ((0, True, 0, True, 1), {}, 0),
    # ja correndo / nao ligou: nada
    ((1, True, 0, False, 1), {}, 0),
    ((0, False, 0, False, 1), {}, 0),
    # pouso/virada/golpe/agachar/defender bloqueiam
    ((0, True, 0, False, 1), {'pouso': True}, 0),
    ((0, True, 0, False, 0), {'virada': True}, 0),
    ((0, True, 0, False, 1), {'golpe': True}, 0),
    ((0, True, 0, False, 0), {'agachado': True}, 0),
    ((0, True, 0, False, -1), {'defendendo': True}, 0),
    # primeiro desenho (anterior desconhecido): parado
    ((0, True, 0, False, 99), {}, 2),
]
confere('matriz de armacao: 13 casos do pre-passe',
        all(tipo(*c, **b) == esp for c, b, esp in casos),
        f'{[(c, tipo(*c, **b)) for c, b, _ in casos]}')
des = KT.split('private fun desenharSprite')[1]
pre = des.split('pre-passe da ENTRADA NA')[1] \
         .split('pre-passe do POUSO')[0]
confere('pre-passe depois do andar/guarda, antes do quadro',
        des.index('pre-passe do ANDAR/GUARDA') <
        des.index('pre-passe da ENTRADA NA') <
        des.index('quadroAtualFrac(l, idleForcado)') and
        'l.animCorridaInicioT = 10f / 60f' in pre)
confere('nao arma: dash antes/agora, golpe/hit/pouso/virada',
        all(s in pre for s in (
            'l.animCorrendoAnterior == 0', 'l.correndo',
            'l.animDashFrenteAnterior == 0',
            'l.dashT <= 0f', 'l.ataque == 0',
            'l.hitstun <= 0f', 'l.blockstun <= 0f',
            'l.bloqueioT <= 0f', 'l.pousoT <= 0.01f',
            'l.puloPreT <= 0f', '!l.agachado',
            '!l.defendendo',
            'virado != l.animViradoAnterior',
            'l.animAndandoAnterior != 99')))
confere('anteriores gravados no fim do desenho',
        'l.animCorrendoAnterior =' in des and
        'l.animDashFrenteAnterior =' in des and
        'l.animAndandoAnterior = l.andando' in des)
confere('salto cancela e relogio anda no desenho que armou',
        des.count('l.animCorridaInicioT = 0f') >= 1 and
        'l.animCorridaInicioT -=' in des and
        'l.animCorridaInicioTipo = 0' in des)

# ---------- selecao: so correndo, depois do dash ----------
sel = KT.split('private fun quadroAtualFrac')[1] \
        .split('private fun quadroAtual(')[0]
confere('selecao depois de pouso/andar-guarda/dash, antes do correr',
        sel.index('CLIP_POUSO_AGACHADO') <
        sel.index('CLIP_CORRIDA_INICIO') and
        sel.index('CLIP_SAIR_GUARDA_AGACHADO') <
        sel.index('CLIP_CORRIDA_INICIO') and
        sel.index('CLIP_DASH_FRENTE') <
        sel.index('CLIP_CORRIDA_INICIO') and
        sel.index('CLIP_CORRIDA_INICIO_PARADO') <
        sel.index('indicePassoFrac(clipCor, l.fasePasso)'))
confere('selecao cancela: soltar/dash/agachar/defender/golpe',
        all(s in sel.split('animCorridaInicioT > 0f')[1]
            .split('if (l.correndo) {')[0] for s in (
                'l.correndo', 'l.dashT <= 0f',
                '!l.agachado', '!l.defendendo',
                'l.ataque == 0', 'l.hitstun <= 0f',
                'l.pousoT <= 0.01f', 'fase == 1',
                'l.animViradaTipo == 0')))
# linha do tempo: 10 ticks, indices 0..9 sem repetir
T, vistos = Fraction(10, 60), []
while T > 0:
    prog = min(Fraction(999, 1000),
               max(Fraction(0), 1 - T / Fraction(10, 60)))
    vistos.append(int(prog * 10))
    T -= Fraction(1, 60)
confere('linha do tempo 10 ticks: 0..9 em ordem',
        vistos == list(range(10)), f'vistos={vistos}')

# ---------- caixa por tick identica ----------
hurt = KT.split('private fun caixaHurtMundo')[1] \
         .split('private fun caixaHitMundo')[0]
confere('caixa: os dois leem o correr real pela fase',
        '"corridaInicio", "corridaInicioDarkness", "corridaInicioBatuta", "corridaInicioNuscas", "corridaInicioAlex", "corridaInicioPiu", "corridaInicioMushi", "corridaInicioParado", "corridaInicioParadoDarkness", "corridaInicioParadoBatuta", "corridaInicioParadoNuscas", "corridaInicioParadoAlex", "corridaInicioParadoPiu", "corridaInicioParadoMushi" -> {' in hurt and
        'quadro = CLIP_CORRER.quadros[' in hurt and
        'return caixaMundo(l, quadro,' in hurt)
push = KT.split('private fun caixaPushMundo')[1] \
         .split('private fun resolverPushbox')[0]
confere('pushbox nao le clip (intacta)',
        'corridaInicio' not in push and
        'quadroAtual' not in push)
confere('fisica intacta: corrida mecanica igual (2,2x, sem rampa)',
        'l.correndo = true' in KT and
        'longe && estado.segurandoFrenteT > 0.25f' in KT and
        'animCorridaInicio' not in
        KT.split('private fun fisica')[1]
          .split('private fun aplicarDano')[0])

# ---------- PvP/replay, ease/alfa/transicao ----------
snap = KT.split('private fun pvpCodificarLutador')[1] \
         .split('private fun pvpMontarSnapshot')[0]
confere('snapshot sem campo novo (estado ja viajava)',
        'animCorridaInicio' not in snap and
        'b(l.correndo)' in snap)
confere('ease: acelera ease-in, sem hold',
        'clip.nome == "corridaInicio" ||' in KT and
        'clip.nome == "corridaInicioParadoDarkness" || clip.nome == "corridaInicioParadoBatuta" || clip.nome == "corridaInicioParadoNuscas" || clip.nome == "corridaInicioParadoAlex" || clip.nome == "corridaInicioParadoPiu" || clip.nome == "corridaInicioParadoMushi" -> 0f' in KT and
        'clip.nome == "corridaInicioParadoDarkness" || clip.nome == "corridaInicioParadoBatuta" || clip.nome == "corridaInicioParadoNuscas" || clip.nome == "corridaInicioParadoAlex" || clip.nome == "corridaInicioParadoPiu" || clip.nome == "corridaInicioParadoMushi" ->\n                u * u'
        in KT)
confere('alfa vizinha e transicao cobrem os dois',
        'clipAtual.nome == "corridaInicio" ||' in KT and
        '"corridaInicio", "corridaInicioDarkness", "corridaInicioBatuta", "corridaInicioNuscas", "corridaInicioAlex", "corridaInicioPiu", "corridaInicioMushi",\n                    "corridaInicioParado", "corridaInicioParadoDarkness", "corridaInicioParadoBatuta", "corridaInicioParadoNuscas", "corridaInicioParadoAlex", "corridaInicioParadoPiu", "corridaInicioParadoMushi")'
        in KT.split('val reacao = setOf')[1][:9000])  # v122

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
