#!/usr/bin/env python3
"""DARKNESS 1/6: RASGOS BASICOS DELE + SNAP (0.98.0).

Auditoria da matriz estado x clip dele: corpo,
transicoes, entrada/taunt/vitoria/MAX e variantes
de garra ja eram dele (0.94.0-0.97.0), mas os dois
golpes que ele mais usa ainda caiam no generico --
Rasgo Descendente (GARRA etapa 1 no chao) no
CLIP_SOCO e Rasgo Largo (CHUTE etapa 1 no chao) no
CLIP_CHUTE. Dois clips novos espelhando soco/chute
quadro a quadro (caixa por tick identica) + fallback
dele na selecao + ehGolpe do desenho ganhando
garra*/teleporteSombrio (snap do impacto, ativo
travado, alfa, transicao, cancel no mesmo clip).
Parse na fonte + matriz exaustiva de selecao.
Sem Java/Kotlin local: nao e o APK, nao prova o
aparelho.
"""
import itertools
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


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v131) (pino v130) (pino v129) (pino v128) (pino v126) (pino v125) (pino v124) (pino v123) (pino v122) (pino v121) (pino v119) (pino v118) (pino v117) (pino v116) (pino v115) (pino v114) (pino v113) (pino v112) (pino v111) (pino v110) (pino v109) (pino v108) (pino v107) (pino v106) (pino v105) (pino v104) (pino v103) (pino v102) (pino v101) (pino v100) (pino v99) (pino v132)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)


def parse_clip(nome):
    ini = KT.index('val CLIP_' + nome + ' = ClipAnim')
    fim = min(x for x in (KT.find('\nval CLIP_', ini + 1),
              KT.find('/** Todos os clips', ini),
              KT.find('\nval CLIPS_ANIM', ini)) if x > 0)
    trecho = KT[ini:fim]
    quadros = []
    for m in re.finditer(r'QuadroAnim\("(\w+)", (\d+)', trecho):
        i = trecho.index('(', m.start())
        prof, j = 0, i
        while j < len(trecho):
            prof += (trecho[j] == '(') - (trecho[j] == ')')
            if prof == 0:
                break
            j += 1
        args = trecho[m.end():j]

        def num(chave, padrao):
            mm = re.search(chave + r' = (-?[\d.]+)f', args)
            return float(mm.group(1)) if mm else padrao
        hurt = re.search(
            r'hurt = (HURT_\w+(?:\.copy\([^)]*\))?'
            r'|CaixaAnim\([^)]*\))', args)
        hit = re.search(r'hit = (\w+)', args)
        quadros.append({
            'pose': m.group(1), 'ticks': int(m.group(2)),
            'dx': num('dx', 0.0), 'dy': num('dy', 0.0),
            'escX': num('escX', 1.0), 'escY': num('escY', 1.0),
            'rot': num('rot', 0.0), 'smear': num('smear', 0.0),
            'ghost': num('ghost', 0.0),
            'hurt': hurt.group(1) if hurt else None,
            'hit': hit.group(1) if hit else None})
    return quadros, 'loop = false' in trecho


FATOR = {'andar4': 1.0, 'andar5': 1.0, 'andar6': 1.0, 'pular3': 0.868, 'pular4': 1.009, 'pular5': 0.816, 'pular6': 0.973, 'hit3': 0.945, 'hit4': 0.932, 'hit5': 0.864, 'hit6': 0.959, 'cair3': 0.886, 'cair4': 0.591, 'cair5': 0.550, 'cair6': 0.805, # pino v150 (corpo novo)
         'correr4': 0.952, 'correr5': 0.995, 'correr6': 0.932, 'agachar3': 0.873, 'bloquear3': 1.007, 'virar': 1.0, 'virar2': 1.016, 'dash': 0.805, 'dash2': 0.832, 'dash3': 0.970, 'dash4': 0.850, 'esquiva': 0.861, 'esquiva2': 0.907, 'esquiva3': 0.927, 'esquiva4': 1.048, 'tonto': 1.0, 'tonto2': 1.0, # pino v151 (corpo2 novo)
                  'idle': 1.0, 'idle2': 1.0, 'idle3': 1.0,
         'soco': 0.92, 'soco2': 0.92, 'chute': 0.96,
         'chute2': 0.96, 'especial': 0.97,
         'especial2': 0.97, 'bloquear2': 1.036,
         'agachar2': 0.914, 'idle': 1.0, 'idle3': 1.0, 'd_guarda2': 0.97, 'd_garra': 0.97, 'd_cruzado2': 1.0}
NOVOS = {'GARRA_DESCENDENTE': 'SOCO', 'GARRA_LARGO': 'CHUTE'}
soma_novos = 0
for nome, base_nome in NOVOS.items():
    clip, loop_novo = parse_clip(nome)
    base, loop_base = parse_clip(base_nome)
    soma_novos += len(clip)
    confere(f'{nome}: {len(base)} subquadros = base, '
            'ticks e loop iguais',
            len(clip) == len(base) and
            sum(q['ticks'] for q in clip) ==
            sum(q['ticks'] for q in base) and
            loop_novo == loop_base)
    confere(f'{nome}: caixa tick a tick identica '
            '(ticks/dx/escX/smear/ghost/hurt/hit)',
            all(a['ticks'] == b['ticks'] and
                a['dx'] == b['dx'] and
                a['escX'] == b['escX'] and
                a['smear'] == b['smear'] and
                a['ghost'] == b['ghost'] and
                a['hurt'] == b['hurt'] and
                a['hit'] == b['hit']
                for a, b in zip(clip, base)))
    ativos = [i for i, q in enumerate(clip) if q['hit']]
    confere(f'{nome}: 5 quadros ativos, mesmos indices '
            'do base (inicioAtivo/fimAtivo iguais)',
            len(ativos) == 5 and ativos ==
            [i for i, q in enumerate(base) if q['hit']])
    confere(f'{nome}: leitura nova (pose garra D, '
            'rot/dy proprios, assenta em idle2)',
            all(q['pose'] in ('idle2', 'idle3', 'd_guarda2', 'd_garra')
                for q in clip[:-1]) and
            clip[-1]['pose'] == 'idle2' and
            any(abs(a['rot'] - b['rot']) > 1.0
                for a, b in zip(clip, base)) and
            any(abs(a['dy'] - b['dy']) > 1.0
                for a, b in zip(clip, base)))

    def saltos(c):
        alt = [FATOR[q['pose']] * q['escY'] for q in c]
        return [abs(alt[i] - alt[i + 1])
                for i in range(len(c) - 1)]
    # salto so no assentamento final especial2->idle2
    # (fator 0,97 -> 1,0), igual a todos os irmaos de
    # garra (cruzada/gancho/rekka fecham assim)
    confere(f'{nome}: altura interna sem salto '
            '(<= 0,02; final <= 0,04 igual irmaos)',
            max(saltos(clip)[:-1]) <= 0.02 and
            saltos(clip)[-1] <= 0.04,
            f"max={max(saltos(clip)[:-1]):.3f} "
            f"final={saltos(clip)[-1]:.3f}")

desc, _ = parse_clip('GARRA_DESCENDENTE')
largo, _ = parse_clip('GARRA_LARGO')
confere('descendente DESCE: dy do ativo cresce '
        '(-3 -> +5) e rot inclina (7 -> 11)',
        [q['dy'] for q in desc[6:11]] ==
        [-3, -1, 1, 3, 5] and
        [q['rot'] for q in desc[6:11]] == [7, 8, 9, 10, 11])
confere('largo VARRE reto: dy do ativo sobe leve '
        '(-4 -> -2), rot fecha (9 -> 5), abre -9 antes',
        [q['dy'] for q in largo[7:12]] ==
        [-4, -3.5, -3, -2.5, -2] and
        [q['rot'] for q in largo[7:12]] == [9, 8, 7, 6, 5] and
        largo[6]['rot'] == -9)
# distintos dos irmaos que ja existiam
for irmao in ('GARRA_CRUZADA', 'GARRA_AEREA'):
    outro, _ = parse_clip(irmao)
    confere(f'descendente != {irmao} (pose/dy/rot)',
            any(a['pose'] != b['pose'] or
                abs(a['dy'] - b['dy']) > 0.4 or
                abs(a['rot'] - b['rot']) > 0.4
                for a, b in zip(desc, outro)))
for irmao in ('GARRA_GANCHO', 'GARRA_AEREA_CRUZADA',
              'GARRA_EMPURRAO_CD'):
    outro, _ = parse_clip(irmao)
    confere(f'largo != {irmao} (dy/rot)',
            any(abs(a['dy'] - b['dy']) > 0.4 or
                abs(a['rot'] - b['rot']) > 0.4
                for a, b in zip(largo, outro)))


# --- matriz exaustiva da selecao de golpe ---
def clip_golpe(nome, assombrado, ataque, baixo, etapa,
               seq, no_chao, cd):
    """Espelho da ordem em quadroAtualFrac (0.98.0)."""
    solo = nome == 'DARKNESS' and not assombrado
    if solo and ataque == 1 and baixo:
        return 'garraBaixa'
    if solo and ataque == 1 and etapa == 2:
        return 'garraCruzada'
    if solo and ataque == 2 and baixo:
        return 'garraRasteira'
    if solo and ataque == 2 and etapa == 3:
        return 'garraGancho'
    if solo and ataque == 8:
        return 'garraRecuo'
    if solo and ataque in (3, 5, 7) and etapa == 2:
        return 'garrasRekka2'
    if solo and ataque in (3, 5, 7) and etapa == 3:
        return 'garrasRekka3'
    if solo and ataque == 10 and seq == 5:
        return 'garrasRekka3'
    if solo and ataque == 10 and seq in (2, 4):
        return 'garrasRekka2'
    if solo and ataque in (3, 5, 7) and etapa == 1:
        return 'garraRekka1'
    if solo and ataque == 10 and seq in (0, 1, 3):
        return 'garraRekka1'
    if solo and ataque == 6:
        return 'teleporteSombrio'
    if solo and ataque == 2 and cd:
        return 'garraEmpurraoCD'
    if solo and ataque == 1 and not no_chao:
        return 'garraAerea'
    if solo and ataque == 2 and not no_chao:
        return 'garraAereaCruzada'
    if solo and ataque == 1:
        return 'garraDescendente'
    if solo and ataque == 2:
        return 'garraLargo'
    if solo and ataque in (3, 5, 7, 10):
        return 'garraRekka1'
    if nome == 'BATUTA' and not assombrado:  # 0.100.0
        return {1: 'batutaSocoBaixo' if baixo else
                'batutaSocoPesado',
                2: 'batutaRasteira' if baixo else
                'batutaChutePesado',
                3: 'batutaPunhoSismico',
                5: 'batutaPunhoSismicoForte',
                6: 'batutaAgarraoForte',
                7: 'batutaOmbrada',
                8: 'batutaRecuoGuarda',
                10: 'batutaOndaGigante'}[ataque]
    if nome == 'NUSCAS':  # 0.106.0 (inclui Assombrado)
        return {1: 'nuscasSocoBaixo' if baixo else
                'nuscasSocoGiratorio',
                2: 'nuscasRasteira' if baixo else
                'nuscasChuteRodado',
                3: 'nuscasGiroTrocaLado',
                5: 'nuscasChuteRodadoForte',
                6: 'nuscasGiroMudaLado',
                7: 'nuscasGiroAvancando',
                8: 'nuscasGiroRecuo',
                10: 'nuscasGiroSamambaiaTotal'}[ataque]
    if ataque == 1:
        return 'soco'
    if ataque == 2:
        return 'chute'
    if nome in ('BATUTA', 'MUSHI'):
        return 'soco'
    return 'especial'


GENERICO = {'soco', 'chute', 'especial'}
casos_ele = list(itertools.product(
    (1, 2, 3, 5, 6, 7, 8, 10), (0, 1, 2, 3),
    (False, True), (0, 1, 2, 3, 4, 5),
    (False, True), (False, True)))
ruins = [c for c in casos_ele
         if clip_golpe('DARKNESS', False, *c[:1], c[2],
                       c[1], c[3], c[4], c[5]) in GENERICO]
confere('matriz exaustiva: Darkness (sem Assombrado) '
        'NUNCA cai no generico em golpe',
        not ruins, f'{len(casos_ele)} combinacoes')
confere('basicos dele: etapa 1 no chao le descendente/'
        'largo; etapa 0 (snapshot velho) idem',
        clip_golpe('DARKNESS', False, 1, False, 1, 0,
                   True, False) == 'garraDescendente' and
        clip_golpe('DARKNESS', False, 2, False, 1, 0,
                   True, False) == 'garraLargo' and
        clip_golpe('DARKNESS', False, 1, False, 0, 0,
                   True, False) == 'garraDescendente' and
        clip_golpe('DARKNESS', False, 2, False, 0, 0,
                   True, False) == 'garraLargo')
confere('prioridades dele intactas: baixo/cruzado/'
        'gancho/CD/aerea mandam antes do basico',
        clip_golpe('DARKNESS', False, 1, True, 1, 0,
                   True, False) == 'garraBaixa' and
        clip_golpe('DARKNESS', False, 1, False, 2, 0,
                   True, False) == 'garraCruzada' and
        clip_golpe('DARKNESS', False, 2, False, 3, 0,
                   True, False) == 'garraGancho' and
        clip_golpe('DARKNESS', False, 2, False, 1, 0,
                   True, True) == 'garraEmpurraoCD' and
        clip_golpe('DARKNESS', False, 1, False, 1, 0,
                   False, False) == 'garraAerea' and
        clip_golpe('DARKNESS', False, 2, False, 1, 0,
                   False, False) == 'garraAereaCruzada')
confere('Assombrado copiando Darkness: generico '
        'de sempre (nao herda clip dele)',
        all(clip_golpe('DARKNESS', True, a, b, e, s,
                       ch, cd) in GENERICO
            for a, e, b, s, ch, cd in casos_ele))
confere('outros lutadores: generico intacto',
        all(clip_golpe(n, False, a, b, e, s, ch, cd)
            in GENERICO
            for n in ('PIU',  # Nuscas 0.106.0, Alex 0.111.0
                      'MUSHI')
            for a, e, b, s, ch, cd in casos_ele))

# fonte: fallback dele ANTES do generico na selecao
trecho = KT.split('private fun quadroAtualFrac')[1] \
    .split('private fun quadroAtual(')[0]
for marca in ('CLIP_GARRA_DESCENDENTE', 'CLIP_GARRA_LARGO'):
    confere(f'fonte: {marca} selecionado antes do '
            'generico (l.ataque == 1 -> CLIP_SOCO)',
            trecho.index(marca) <
            trecho.index('l.ataque == 1 -> CLIP_SOCO'))
confere('fonte: garraSolo exige Darkness sem Assombrado',
        'val garraSolo = l.def.nome == "DARKNESS" &&\n'
        '                !l.assombrado' in trecho)

# --- ehGolpe: ease E desenho ---
confere('ehGolpe do ease inclui garra/teleporte',
        'clip.nome.startsWith("garra")' in KT and
        'clip.nome == "teleporteSombrio"' in KT)
confere('ehGolpe do DESENHO inclui garra/teleporte '
        '(era so soco/chute/especial)',
        'clipAtual.nome.startsWith("garra")' in KT and
        'clipAtual.nome == "teleporteSombrio"' in KT)
for uso in ('val snapImpacto = ehGolpe &&',
            'val ativoTravado = ehGolpe &&',
            'val primeiroAtivo = ehGolpe &&',
            'ehGolpe -> 0.26f',
            'ehGolpe -> 0.09f',
            'val cancelMesmoClip = !trocouClip && ehGolpe'):
    confere(f'desenho usa ehGolpe: {uso}', uso in KT)
garra_nomes = [n for n in re.findall(
    r'val CLIP_\w+ = ClipAnim\("(\w+)"', KT)
    if n.startswith('garra') or n == 'teleporteSombrio']
confere('14 leituras de garra cobertas pelo snap',
        len(garra_nomes) == 14, f'{sorted(garra_nomes)}')

# --- snapshot/replay: estado ja viajava, sem campo novo ---
confere('snapshot leva garraEtapa/golpeBaixo/empurraoCD',
        'l.garraEtapa = v[51].toInt().coerceIn(0, 3)' in KT and
        'l.golpeBaixo = b(52)' in KT and
        'l.empurraoCD = v.size > 59 && b(59)' in KT)
confere('sem campo novo de snapshot', 'campo 60' not in KT)

# --- total / lista / intocaveis ---
nomes = re.findall(r'val CLIP_(\w+) = ClipAnim', KT)
soma = sum(len(parse_clip(n)[0]) for n in nomes)
confere('total 5984 subquadros (pino v121), 389 clips',
        soma == 5984 and len(nomes) == 389 and
        soma_novos == 34, f'soma={soma} clips={len(nomes)}')
confere('CLIPS_ANIM lista os 2 novos',
        all(f'CLIP_{n}' in KT.split('val CLIPS_ANIM')[1]
            .split('CLIP_MAX)')[0] for n in NOVOS))
confere('super canonico/penultimo/garra sem bola roxa',
        '"DARKNESS" -> "GARRAS DO ECLIPSE"' in KT and
        'val DARKNESS_IDX' in KT)

print(f'\n{total - len(falhas)}/{total} ok' +
      (f' -- FALHAS: {falhas}' if falhas else ''))
raise SystemExit(1 if falhas else 0)
