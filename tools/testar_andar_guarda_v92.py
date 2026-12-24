#!/usr/bin/env python3
"""CLIPS DO INICIO/FIM DO ANDAR E DE ENTRAR/SAIR
DA GUARDA (0.92.0).

Eram as duas lacunas nomeadas que sobraram, e
elas se cruzam: segurar o TRAS e andar pra tras
E defender ao mesmo tempo (andando = -virado +
defendendo), entao comecar a recuar era entrar
na guarda e soltar era sair dela, tudo trocando
de loop seco em fase qualquer do ritmo/passo.
Sete clips de 8 ticks so de desenho (andarInicio,
andarFim, entrarGuarda, sairGuarda,
sairGuardaPasso, entrar/sairGuardaAgachado),
armados no pre-passe ao ver andando/defendendo
mudar sem salto. Caixa por tick identica (dx=0;
quadro real debaixo em caixaHurtMundo). PvP/
replay sem campo novo. Parse na fonte +
simulacoes espelho da matriz de trocas e da
selecao + asserts de ligacao/intocaveis. Sem
Java/Kotlin local: nao e o APK, nao prova o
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
            'rot': num('rot', 0.0), 'smear': num('smear', 0.0),
            'ghost': num('ghost', 0.0),
            'hit': 'hit =' in args})
    return quadros


NOVOS = {
    'andarInicio': 'ANDAR_INICIO',
    'andarFim': 'ANDAR_FIM',
    'entrarGuarda': 'ENTRAR_GUARDA',
    'sairGuarda': 'SAIR_GUARDA',
    'sairGuardaPasso': 'SAIR_GUARDA_PASSO',
    'entrarGuardaAgachado': 'ENTRAR_GUARDA_AGACHADO',
    'sairGuardaAgachado': 'SAIR_GUARDA_AGACHADO',
}
clips = {n: parse_clip(v) for n, v in NOVOS.items()}
FATOR = {'andar4': 1.0, 'andar5': 1.0, 'andar6': 1.0, 'pular3': 0.868, 'pular4': 1.009, 'pular5': 0.816, 'pular6': 0.973, 'hit3': 0.945, 'hit4': 0.932, 'hit5': 0.864, 'hit6': 0.959, 'cair3': 0.886, 'cair4': 0.591, 'cair5': 0.550, 'cair6': 0.805, # pino v150 (corpo novo)
         'correr4': 0.952, 'correr5': 0.995, 'correr6': 0.932, 'agachar3': 0.873, 'bloquear3': 1.007, 'virar': 1.0, 'virar2': 1.016, 'dash': 0.805, 'dash2': 0.832, 'dash3': 0.970, 'dash4': 0.850, 'esquiva': 0.861, 'esquiva2': 0.907, 'esquiva3': 0.927, 'esquiva4': 1.048, 'tonto': 1.0, 'tonto2': 1.0, # pino v151 (corpo2 novo)
                  'idle': 1.0, 'idle2': 1.0, 'idle3': 1.0,
         'andar': 1.0, 'andar2': 1.0, 'andar3': 1.0,
         'bloquear': 1.016, 'bloquear2': 1.036,
         'agachar': 0.875, 'agachar2': 0.914}

# ---------- os clips ----------
for nome, clip in clips.items():
    confere(f'{nome}: 8 subquadros/8 ticks, sem loop',
            len(clip) == 8 and
            sum(q['ticks'] for q in clip) == 8 and
            all(q['ticks'] == 1 for q in clip))
confere('os sete em CLIPS_ANIM, MAX segue por ultimo',
        'CLIP_ANDAR_INICIO, CLIP_ANDAR_FIM,' in KT and
        'CLIP_SAIR_GUARDA_AGACHADO,' in KT and
        'CLIP_CORRIDA_INICIO_PARADO_MUSHI,\n    CLIP_MAX)' in KT)  # v122
for nome, clip in clips.items():
    confere(f'{nome}: dx=0, sem hitbox/smear, esc/ghost contidos',
            all(q['dx'] == 0 and not q['hit'] and
                q['smear'] == 0 and q['ghost'] <= 0.04 and
                q['escY'] <= 1.02 and q['escX'] <= 1.01
                for q in clip))
for nome, clip in clips.items():
    alturas = [FATOR[q['pose']] * q['escY'] for q in clip]
    confere(f'{nome}: altura sem salto maior que 0,08',
            all(abs(alturas[i] - alturas[i + 1]) <= 0.08
                for i in range(len(clip) - 1)),
            f'alturas={[round(a, 3) for a in alturas]}')
confere('pontas: inicio guarda->passo, fim passo->guarda',
        clips['andarInicio'][0]['pose'] == 'idle2' and
        clips['andarInicio'][-1]['pose'] == 'andar5' and  # pino v150
        clips['andarFim'][0]['pose'] == 'andar4' and  # pino v150
        clips['andarFim'][-1]['pose'] == 'idle2')
confere('pontas: guarda sobe/abre, passo e baixa idem',
        clips['entrarGuarda'][0]['pose'] == 'idle2' and
        clips['entrarGuarda'][-1]['pose'] == 'bloquear' and
        clips['sairGuarda'][0]['pose'] == 'bloquear' and
        clips['sairGuarda'][-1]['pose'] == 'idle2' and
        clips['sairGuardaPasso'][-1]['pose'] == 'andar' and
        clips['entrarGuardaAgachado'][0]['pose'] == 'agachar' and
        clips['entrarGuardaAgachado'][-1]['pose'] == 'agachar2' and
        clips['sairGuardaAgachado'][0]['pose'] == 'agachar2' and
        clips['sairGuardaAgachado'][-1]['pose'] == 'agachar')
confere('nenhuma pose de golpe/especial/cair nos sete',
        all(q['pose'] in FATOR
            for c in clips.values() for q in c))
confere('rot contida (sem tombar nem esticar rosto)',
        all(abs(q['rot']) <= 2.5
            for c in clips.values() for q in c))

# ---------- matriz de trocas (espelho do pre-passe) ----------
# tipo: 1 inicio, 2 fim, 3 entrar guarda, 4 sair
# parado, 5 sair no passo, 6 entrar baixa, 7 sair
# baixa, 0 nao arma. (andAntes, defAntes) ->
# (andando, defendendo, agachado)
def tipo(and_antes, def_antes, andando, defendendo, agachado):
    if not def_antes and defendendo:
        return 6 if agachado else 3
    if def_antes and not defendendo:
        return 7 if agachado else (5 if andando else 4)
    if not defendendo and not agachado:
        if and_antes == 0 and andando:
            return 1
        if and_antes and andando == 0:
            return 2
        if and_antes and andando and and_antes != andando:
            return 1
    return 0


casos = [
    # comecar/parar de andar pra frente
    ((0, False, 1, False, False), 1),
    ((1, False, 0, False, False), 2),
    # recuar = entrar na guarda; soltar = sair parado
    ((0, False, -1, True, False), 3),
    ((-1, True, 0, False, False), 4),
    # reversao frente -> guarda e guarda -> passo
    ((1, False, -1, True, False), 3),
    ((-1, True, 1, False, False), 5),
    # guarda baixa: apertar/soltar o TRAS agachado
    ((0, False, -1, True, True), 6),
    ((-1, True, 0, False, True), 7),
    # reversao sem defesa (cruzado) rearma o inicio
    ((1, False, -1, False, False), 1),
    ((-1, False, 1, False, False), 1),
    # sem troca nao arma; agachar sem defesa e postura
    ((0, False, 0, False, False), 0),
    ((1, False, 1, False, False), 0),
    ((-1, True, -1, True, False), 0),
    ((0, False, 0, False, True), 0),
]
confere('matriz de trocas: 14 casos do pre-passe',
        all(tipo(*c) == esp for c, esp in casos),
        f'{[(c, tipo(*c)) for c, _ in casos]}')
# a ordem dos ramos na fonte e a do espelho
des = KT.split('private fun desenharSprite')[1]
pre = des.split('pre-passe do ANDAR/GUARDA')[1] \
         .split('pre-passe do POUSO')[0]
confere('pre-passe: ramos na ordem guarda->andar',
        pre.index('!defAntes && l.defendendo') <
        pre.index('defAntes && !l.defendendo') <
        pre.index('l.animAndandoAnterior == 0') <
        pre.index('l.animAndandoAnterior !=\n                            l.andando'))
confere('pre-passe antes de selecionar o quadro',
        des.index('pre-passe do ANDAR/GUARDA') <
        des.index('quadroAtualFrac(l, idleForcado)') and
        'l.animPassoGuardaT = 8f / 60f' in pre)
confere('nao arma: golpe/hit/blockstun/dash/corrida/pouso/virada',
        all(s in pre for s in (
            'l.ataque == 0', 'l.hitstun <= 0f',
            'l.blockstun <= 0f', 'l.bloqueioT <= 0f',
            'l.dashT <= 0f', '!l.correndo',
            'l.pousoT <= 0.01f', 'l.puloPreT <= 0f',
            'virado != l.animViradoAnterior',
            'l.animAndandoAnterior != 99',
            'l.animDefendendoAnterior >= 0')))
confere('anteriores gravados no fim do desenho',
        'l.animAndandoAnterior = l.andando' in des and
        'l.animDefendendoAnterior =' in des)
confere('salto cancela e relogio anda no desenho que armou',
        des.count('l.animPassoGuardaT = 0f') >= 1 and
        'l.animPassoGuardaT -=' in des and
        'l.animPassoGuardaTipo = 0' in des)

# ---------- selecao: estado tem que continuar ----------
def estado_ok(t, andando, defendendo, agachado):
    return {
        1: bool(andando) and not defendendo and not agachado,
        5: bool(andando) and not defendendo and not agachado,
        2: not andando and not defendendo and not agachado,
        4: not andando and not defendendo and not agachado,
        3: defendendo and not agachado,
        6: defendendo and agachado,
        7: not defendendo and agachado,
    }.get(t, False)


confere('selecao: cada tipo so no estado dele',
        estado_ok(1, 1, False, False) and
        not estado_ok(1, 0, False, False) and
        estado_ok(3, -1, True, False) and
        not estado_ok(3, -1, True, True) and
        estado_ok(6, -1, True, True) and
        estado_ok(7, 0, False, True) and
        not estado_ok(5, 0, False, False) and
        not estado_ok(0, 0, False, False))
sel = KT.split('private fun quadroAtualFrac')[1] \
        .split('private fun quadroAtual(')[0]
confere('selecao depois de postura/freada/pouso, antes da defesa',
        sel.index('CLIP_FREDA') <
        sel.index('CLIP_ANDAR_INICIO') and
        sel.index('CLIP_POUSO_AGACHADO') <
        sel.index('CLIP_ANDAR_INICIO') and
        sel.index('CLIP_SAIR_GUARDA_AGACHADO') <
        sel.index('indiceLoopFrac(clipDef, ritmo * 0.7f)'))
confere('selecao cancela: dash/corrida/cruzado/golpe/hit',
        all(s in sel.split('animPassoGuardaT > 0f')[1]
            .split('if (l.defendendo)')[0] for s in (
                'l.dashT <= 0f', '!l.correndo',
                'l.animViradaTipo == 0', 'l.ataque == 0',
                'l.hitstun <= 0f', 'fase == 1')))
# linha do tempo: 8 ticks, indices 0..7 sem repetir
T, vistos = Fraction(8, 60), []
while T > 0:
    prog = min(Fraction(999, 1000),
               max(Fraction(0), 1 - T / Fraction(8, 60)))
    vistos.append(int(prog * 8))
    T -= Fraction(1, 60)
confere('linha do tempo 8 ticks: 0..7 em ordem',
        vistos == list(range(8)), f'vistos={vistos}')

# ---------- caixa por tick identica ----------
hurt = KT.split('private fun caixaHurtMundo')[1] \
         .split('private fun caixaHitMundo')[0]
confere('caixa: os sete leem o quadro real debaixo',
        '"andarInicio", "andarInicioDarkness", "andarInicioBatuta", "andarInicioNuscas", "andarInicioAlex", "andarInicioPiu", "andarInicioMushi", "andarFim", "andarFimDarkness", "andarFimBatuta", "andarFimNuscas", "andarFimAlex", "andarFimPiu", "andarFimMushi", "entrarGuarda", "entrarGuardaDarkness", "entrarGuardaBatuta", "entrarGuardaNuscas", "entrarGuardaAlex", "entrarGuardaPiu", "entrarGuardaMushi",' in hurt and
        '"sairGuardaAgachado", "sairGuardaAgachadoDarkness", "sairGuardaAgachadoBatuta", "sairGuardaAgachadoNuscas", "sairGuardaAgachadoAlex", "sairGuardaAgachadoPiu", "sairGuardaAgachadoMushi" -> when {' in hurt and
        'l.defendendo -> (if (l.agachado)' in hurt and
        'l.agachado -> CLIP_AGACHAR.quadros[' in hurt and
        'return caixaMundo(l, quadro,' in hurt)
push = KT.split('private fun caixaPushMundo')[1] \
         .split('private fun resolverPushbox')[0]
confere('pushbox nao le clip (intacta)',
        'andarInicio' not in push and
        'entrarGuarda' not in push and
        'quadroAtual' not in push)
confere('fisica intacta: andar/defender mecanicos iguais',
        'l.defendendo = l.noChao() && l.ataque == 0 &&' in KT and
        'animPassoGuarda' not in KT.split('private fun fisica')[1]
            .split('private fun aplicarDano')[0])

# ---------- PvP/replay, ease/alfa/transicao ----------
snap = KT.split('private fun pvpCodificarLutador')[1] \
         .split('private fun pvpMontarSnapshot')[0]
confere('snapshot sem campo novo (estado ja viajava)',
        'animPassoGuarda' not in snap and
        'l.andando.toString()' in snap and
        'b(l.defendendo)' in snap and
        'l.andando = v[9].toInt()' in KT and
        'l.defendendo = b(11)' in KT)
confere('ease: entrar carrega, sair/parar assenta, sem hold',
        'clip.nome == "andarInicio" ||' in KT and
        'clip.nome == "sairGuardaAgachadoDarkness" || clip.nome == "sairGuardaAgachadoBatuta" || clip.nome == "sairGuardaAgachadoNuscas" || clip.nome == "sairGuardaAgachadoAlex" || clip.nome == "sairGuardaAgachadoPiu" || clip.nome == "sairGuardaAgachadoMushi" ->' in KT and
        'clip.nome == "entrarGuardaAgachadoDarkness" || clip.nome == "entrarGuardaAgachadoBatuta" || clip.nome == "entrarGuardaAgachadoNuscas" || clip.nome == "entrarGuardaAgachadoAlex" || clip.nome == "entrarGuardaAgachadoPiu" || clip.nome == "entrarGuardaAgachadoMushi" ->' in KT)
confere('alfa vizinha e transicao cobrem os sete',
        'clipAtual.nome == "andarInicio" ||' in KT and
        'clipAtual.nome == "corridaInicioParadoDarkness" || clipAtual.nome == "corridaInicioParadoBatuta" || clipAtual.nome == "corridaInicioParadoNuscas" || clipAtual.nome == "corridaInicioParadoAlex" || clipAtual.nome == "corridaInicioParadoPiu" || clipAtual.nome == "corridaInicioParadoMushi" ->' in KT and
        '"andarInicio", "andarInicioDarkness", "andarInicioBatuta", "andarInicioNuscas", "andarInicioAlex", "andarInicioPiu", "andarInicioMushi", "andarFim", "andarFimDarkness", "andarFimBatuta", "andarFimNuscas", "andarFimAlex", "andarFimPiu", "andarFimMushi",' in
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
