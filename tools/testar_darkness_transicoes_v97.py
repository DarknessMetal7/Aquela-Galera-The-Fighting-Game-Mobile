#!/usr/bin/env python3
"""DARKNESS 1/6: TRANSICOES CURTAS DELE (0.97.0).

Corpo/golpes/entrada/taunt/vitoria/MAX ja eram
dele (0.94.0-0.96.0), mas virar em cada postura,
descer/subir defendendo (inclusive blockstun/
mixup), esquiva/rolamento/recuperacao aerea,
pouso em toda saida, dash frente/tras, freada,
pre-pulo, inicio/fim do andar, entrar/sair da
guarda e entrada na corrida ainda reusavam o
clip generico. Vinte e oito clips novos so dele,
cada um espelhando o base quadro a quadro
(mesmos ticks/dx/hurt/hit/loop = caixa por tick
identica). Parse na fonte + matriz de selecao
espelho + ordem de prioridades. Sem Java/Kotlin
local: nao e o APK, nao prova o aparelho.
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


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v131) (pino v130) (pino v129) (pino v128) (pino v126) (pino v125) (pino v124) (pino v123) (pino v122) (pino v121) (pino v119) (pino v118) (pino v117) (pino v116) (pino v115) (pino v114) (pino v113) (pino v112) (pino v111) (pino v110) (pino v109) (pino v108) (pino v107) (pino v106) (pino v105) (pino v104) (pino v103) (pino v102) (pino v101) (pino v100) (pino v99) (pino v98) (pino v132)',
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


NOVOS = {
    'ROLAMENTO_DARKNESS': 'ROLAMENTO',
    'ESQUIVA_DARKNESS': 'ESQUIVA',
    'REC_AEREA_DARKNESS': 'REC_AEREA',
    'DASH_TRAS_DARKNESS': 'DASH_TRAS',
    'VIRAR_DARKNESS': 'VIRAR',
    'VIRAR_AGACHADO_DARKNESS': 'VIRAR_AGACHADO',
    'VIRAR_DEFESA_DARKNESS': 'VIRAR_DEFESA',
    'VIRAR_CORRIDA_DARKNESS': 'VIRAR_CORRIDA',
    'DESCER_DARKNESS': 'DESCER', 'SUBIR_DARKNESS': 'SUBIR',
    'DESCER_DEFESA_DARKNESS': 'DESCER_DEFESA',
    'SUBIR_DEFESA_DARKNESS': 'SUBIR_DEFESA',
    'DASH_FRENTE_DARKNESS': 'DASH_FRENTE',
    'FREDA_DARKNESS': 'FREDA',
    'PRE_PULO_DARKNESS': 'PRE_PULO',
    'POUSO_DARKNESS': 'POUSO',
    'POUSO_CORRIDA_DARKNESS': 'POUSO_CORRIDA',
    'POUSO_ANDAR_DARKNESS': 'POUSO_ANDAR',
    'POUSO_AGACHADO_DARKNESS': 'POUSO_AGACHADO',
    'ANDAR_INICIO_DARKNESS': 'ANDAR_INICIO',
    'ANDAR_FIM_DARKNESS': 'ANDAR_FIM',
    'ENTRAR_GUARDA_DARKNESS': 'ENTRAR_GUARDA',
    'SAIR_GUARDA_DARKNESS': 'SAIR_GUARDA',
    'SAIR_GUARDA_PASSO_DARKNESS': 'SAIR_GUARDA_PASSO',
    'ENTRAR_GUARDA_AGACHADO_DARKNESS':
        'ENTRAR_GUARDA_AGACHADO',
    'SAIR_GUARDA_AGACHADO_DARKNESS': 'SAIR_GUARDA_AGACHADO',
    'CORRIDA_INICIO_DARKNESS': 'CORRIDA_INICIO',
    'CORRIDA_INICIO_PARADO_DARKNESS': 'CORRIDA_INICIO_PARADO'}
FATOR = {'andar4': 1.0, 'andar5': 1.0, 'andar6': 1.0, 'pular3': 0.868, 'pular4': 1.009, 'pular5': 0.816, 'pular6': 0.973, 'hit3': 0.945, 'hit4': 0.932, 'hit5': 0.864, 'hit6': 0.959, 'cair3': 0.886, 'cair4': 0.591, 'cair5': 0.550, 'cair6': 0.805, # pino v150 (corpo novo)
         'correr4': 0.952, 'correr5': 0.995, 'correr6': 0.932, 'agachar3': 0.873, 'bloquear3': 1.007, 'virar': 1.0, 'virar2': 1.016, 'dash': 0.805, 'dash2': 0.832, 'dash3': 0.970, 'dash4': 0.850, 'esquiva': 0.861, 'esquiva2': 0.907, 'esquiva3': 0.927, 'esquiva4': 1.048, 'tonto': 1.0, 'tonto2': 1.0, # pino v151 (corpo2 novo)
                  'idle': 1.0, 'idle2': 1.0, 'idle3': 1.0,
         'andar': 1.0, 'andar2': 1.0, 'andar3': 1.0,
         'correr': 0.959, 'correr2': 0.964, 'correr3': 0.966,
         'pular': 0.939, 'pular2': 0.986, 'hit': 0.93,
         'hit2': 0.952, 'bloquear': 1.016, 'bloquear2': 1.036,
         'agachar': 0.875, 'agachar2': 0.914, 'cair': 0.484,
         'cair2': 0.766, 'levantar': 0.805}
soma_novos = 0
for nome, base_nome in NOVOS.items():
    clip, loop_novo = parse_clip(nome)
    base, loop_base = parse_clip(base_nome)
    soma_novos += len(clip)
    confere(f'{nome}: {len(base)} subquadros = base, loop igual',
            len(clip) == len(base) and
            sum(q['ticks'] for q in clip) ==
            sum(q['ticks'] for q in base) and
            loop_novo == loop_base)
    confere(f'{nome}: caixa tick a tick identica '
            '(ticks/dx/hurt/hit), dx=0, sem hitbox',
            all(a['ticks'] == b['ticks'] and
                a['dx'] == b['dx'] == 0 and
                a['hurt'] == b['hurt'] and
                a['hit'] == b['hit'] is None
                for a, b in zip(clip, base)))
    confere(f'{nome}: leitura nova (pose/rot/dy/ghost difere)',
            any(a['pose'] != b['pose'] or
                abs(a['rot'] - b['rot']) > 0.4 or
                abs(a['dy'] - b['dy']) > 0.4 or
                a['ghost'] > b['ghost'] + 0.01
                for a, b in zip(clip, base)))
    def saltos(c):
        alt = [FATOR[q['pose']] * q['escY'] for q in c]
        return [abs(alt[i] - alt[i + 1])
                for i in range(len(c) - 1)]
    sn, sb = saltos(clip), saltos(base)
    confere(f'{nome}: altura sem salto novo, pose mesmo fator',
            all(a <= b + 0.01 for a, b in zip(sn, sb)) and
            all(FATOR[a['pose']] == FATOR[b['pose']]
                for a, b in zip(clip, base)),
            f'maxNovo={max(sn):.3f} maxBase={max(sb):.3f}')
    confere(f'{nome}: rot/ghost/esc contidos',
            all(abs(a['rot'] - b['rot']) <= 1.6 and
                0.0 <= a['ghost'] <= b['ghost'] + 0.031 and
                abs(a['escY'] - b['escY']) <= 0.011 and
                a['escX'] <= b['escX'] + 0.011
                for a, b in zip(clip, base)))
    # pontas assentam no base (sem pop na troca de estado);
    # pre-pulo e a excecao: termina inclinado pro impulso
    pontas = [0, -1] if nome != 'PRE_PULO_DARKNESS' else [0]
    confere(f'{nome}: pontas = transformacao do base',
            all(abs(clip[i]['dy'] - base[i]['dy']) < 0.01 and
                abs(clip[i]['rot'] - base[i]['rot']) < 0.01 and
                abs(clip[i]['escX'] - base[i]['escX']) < 0.01 and
                abs(clip[i]['escY'] - base[i]['escY']) < 0.01
                for i in pontas))
confere('28 clips novos somam 293 subquadros',
        soma_novos == 293 and len(NOVOS) == 28,
        f'soma={soma_novos}')

# leituras especificas dele
for nome in ['VIRAR_DARKNESS', 'VIRAR_AGACHADO_DARKNESS',
             'VIRAR_DEFESA_DARKNESS', 'VIRAR_CORRIDA_DARKNESS']:
    clip, _ = parse_clip(nome)
    base, _ = parse_clip(NOVOS[nome])
    meio = len(clip) // 2
    confere(f'{nome}: perfil do meio mais estreito que o base',
            clip[meio]['escX'] < base[meio]['escX'] - 0.02 and
            clip[meio - 1]['escX'] < base[meio - 1]['escX'] - 0.02)
    confere(f'{nome}: escX simetrico (espelho no meio)',
            all(abs(clip[i]['escX'] -
                    clip[-1 - i]['escX']) < 0.01
                for i in range(len(clip))))
for nome in ['ROLAMENTO_DARKNESS', 'ESQUIVA_DARKNESS',
             'REC_AEREA_DARKNESS']:
    clip, _ = parse_clip(nome)
    base, _ = parse_clip(NOVOS[nome])
    confere(f'{nome}: giro = base, fecha -360 monotonico',
            all(a['rot'] == b['rot']
                for a, b in zip(clip, base)) and
            clip[-1]['rot'] == -360 and
            all(clip[i]['rot'] > clip[i + 1]['rot']
                for i in range(len(clip) - 1)))
esquiva, _ = parse_clip('ESQUIVA_DARKNESS')
confere('esquiva dele: entra e sai de bracos cruzados',
        esquiva[0]['pose'] == 'idle' and
        esquiva[-1]['pose'] == 'idle')
# pouso: entrada comum identica nas 4 saidas dele
pousos = [parse_clip(n)[0] for n in
          ['POUSO_DARKNESS', 'POUSO_CORRIDA_DARKNESS',
           'POUSO_ANDAR_DARKNESS', 'POUSO_AGACHADO_DARKNESS']]
confere('pouso dele: entrada comum (4 quadros) identica',  # pino v150
        all(p[:4] == pousos[0][:4] for p in pousos) and
        len({p[-1]['pose'] for p in pousos}) >= 3)
confere('pouso parado dele: assenta cruzado',
        pousos[0][-1]['pose'] == 'idle')
# descer/subir dele seguem espelho um do outro
for desce, sobe in [('DESCER_DARKNESS', 'SUBIR_DARKNESS'),
                    ('DESCER_DEFESA_DARKNESS',
                     'SUBIR_DEFESA_DARKNESS')]:
    d, _ = parse_clip(desce)
    s, _ = parse_clip(sobe)
    confere(f'{desce}/{sobe}: espelho de poses',
            all(d[i]['pose'] == s[-1 - i]['pose']
                for i in range(len(d))))

# selecao: soloDark so dele; Assombrado/outros no generico
confere('selecao: soloDark = DARKNESS e nao assombrado',
        'val soloDark = l.def.nome == "DARKNESS" &&' in KT and
        '!l.assombrado' in KT.split('val soloDark')[1][:80])
for nome in NOVOS:
    confere(f'selecao {nome}: citado def+lista+selecao',
            KT.count(f'CLIP_{nome}') >= 3,
            f"ocorrencias={KT.count('CLIP_' + nome)}")


def clip_espelho(nome_lut, assombrado, base_nome):
    solo = nome_lut == 'DARKNESS' and not assombrado
    return base_nome + '_DARKNESS' if solo else base_nome


casos = []
for base_nome in NOVOS.values():
    casos.append((('DARKNESS', False, base_nome),
                  base_nome + '_DARKNESS'))
    casos.append((('DARKNESS', True, base_nome), base_nome))
    casos.append((('BATUTA', False, base_nome), base_nome))
confere('matriz de selecao (84 casos: ele/Assombrado/outro)',
        all(clip_espelho(*c) == esp for c, esp in casos),
        f'{sum(clip_espelho(*c) == e for c, e in casos)}/84')

# caixa: nomes dele nos mesmos ramos do base em
# caixaHurtMundo (rolamento/esquiva caem no else com
# hurt HURT_CAIDO espelhado, provado acima)
caixa = KT.split('private fun caixaHurtMundo')[1] \
    .split('private fun caixaHitMundo')[0]
NOMES = {'ROLAMENTO': 'rolamento', 'ESQUIVA': 'esquiva',
         'REC_AEREA': 'recAerea', 'DASH_TRAS': 'dashTras',
         'VIRAR': 'virar', 'VIRAR_AGACHADO': 'virarAgachado',
         'VIRAR_DEFESA': 'virarDefesa',
         'VIRAR_CORRIDA': 'virarCorrida', 'DESCER': 'descer',
         'SUBIR': 'subir', 'DESCER_DEFESA': 'descerDefesa',
         'SUBIR_DEFESA': 'subirDefesa',
         'DASH_FRENTE': 'dashFrente', 'FREDA': 'freada',
         'PRE_PULO': 'prePulo', 'POUSO': 'pouso',
         'POUSO_CORRIDA': 'pousoCorrida',
         'POUSO_ANDAR': 'pousoAndar',
         'POUSO_AGACHADO': 'pousoAgachado',
         'ANDAR_INICIO': 'andarInicio', 'ANDAR_FIM': 'andarFim',
         'ENTRAR_GUARDA': 'entrarGuarda',
         'SAIR_GUARDA': 'sairGuarda',
         'SAIR_GUARDA_PASSO': 'sairGuardaPasso',
         'ENTRAR_GUARDA_AGACHADO': 'entrarGuardaAgachado',
         'SAIR_GUARDA_AGACHADO': 'sairGuardaAgachado',
         'CORRIDA_INICIO': 'corridaInicio',
         'CORRIDA_INICIO_PARADO': 'corridaInicioParado'}
for var, nome in NOMES.items():
    if var in ('ROLAMENTO', 'ESQUIVA'):
        clip, _ = parse_clip(var + '_DARKNESS')
        confere(f'caixa {nome}Darkness: HURT_CAIDO no else',
                all(q['hurt'] == 'HURT_CAIDO' for q in clip))
    else:
        confere(f'caixa {nome}Darkness: mesmo ramo do base',
                f'"{nome}Darkness"' in caixa)
# ease/alfa/transicao/giro/virado: nome citado nos grupos
for var, nome in NOMES.items():
    confere(f'{nome}Darkness: ease+alfa+transicao citados',
            KT.count(f'"{nome}Darkness"') >= 5,
            f"ocorrencias={KT.count(chr(34)+nome+'Darkness'+chr(34))}")
confere('viradoEfetivo com virar dele (1a metade antiga)',
        '"virarDarkness"' in KT.split('val viradoEfetivo')[1][:600] and  # v101
        '"virarCorridaDarkness"' in
        KT.split('val viradoEfetivo')[1][:600])
confere('giro em torno do centro com nomes dele',
        '"rolamentoDarkness", "rolamentoBatuta", "rolamentoNuscas", "rolamentoAlex", "rolamentoPiu", "rolamentoMushi" -> l.rolamentoDir' in KT and  # v101
        '"esquivaDarkness", "esquivaBatuta", "esquivaNuscas", "esquivaAlex", "esquivaPiu", "esquivaMushi" -> l.evasaoDir' in KT)
confere('snap de impacto da recAerea dele',
        'clipAtual.nome == "recAereaDarkness"' in KT)

# prioridades/cancelamentos da selecao intactos:
# ordem dos ramos em quadroAtualFrac nao mudou
trecho = KT.split('private fun quadroAtualFrac')[1] \
    .split('private fun quadroAtual(')[0]
marcas = ['if (l.caido)', 'l.ataque in 1..8',
          'if (l.hitstun > 0f)', 'l.tonturaT > 0f',
          'l.recAereaAnimT > 0f', 'l.evasaoT > 0f',
          'l.levantarT > 0.02f', 'if (l.bloqueioT > 0f)',
          'l.animViradaTipo in 2..4', 'l.animPosturaT > 0f',
          'l.animFreadaT > 0f', 'if (l.puloPreT > 0f',
          'if (l.pousoT > 0.01f', 'l.animPassoGuardaT > 0f',
          'if (l.defendendo)', 'if (!l.noChao())',
          'if (l.agachado)',
          'l.dashT > 0f && l.dashDir == l.virado',
          'l.animCorridaInicioT > 0f', 'val clipCor = if (soloDark)',
          'l.dashDir != l.virado', 'l.animViradaTipo == 1',
          'if (l.andando != 0']
pos = [trecho.index(m) for m in marcas]
confere('prioridades da selecao na ordem de sempre',
        pos == sorted(pos), f'{len(marcas)} ramos')
confere('cancelamentos: dash/pulo/pouso/MAX barram transicao',
        trecho.count('l.dashT <= 0f') >= 5 and
        trecho.count('l.pousoT <= 0.01f') >= 4 and
        '!(l.maxT > 8f - 22f / 60f)' in trecho)

# total / intocaveis / snapshot
nomes = re.findall(r'val CLIP_(\w+) = ClipAnim', KT)
soma = sum(len(parse_clip(n)[0]) for n in nomes)
confere('total 5984 subquadros (pino v121), 389 clips',
        soma == 5984 and len(nomes) == 389,
        f'soma={soma} clips={len(nomes)}')
confere('CLIPS_ANIM lista os 28 novos',
        all(f'CLIP_{n}' in KT.split('val CLIPS_ANIM')[1]
            .split('CLIP_MAX)')[0] for n in NOVOS))
confere('super canonico e penultimo intactos',
        '"DARKNESS" -> "GARRAS DO ECLIPSE"' in KT and
        'val DARKNESS_IDX' in KT)
confere('sem campo novo de snapshot (selecao ja viajava)',
        'campo 60' not in KT)

print(f'\n{total - len(falhas)}/{total} ok' +
      (f' -- FALHAS: {falhas}' if falhas else ''))
raise SystemExit(1 if falhas else 0)
