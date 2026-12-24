#!/usr/bin/env python3
"""DARKNESS 1/6: CLIPS PROPRIOS DAS GARRAS (0.94.0).

Auditoria do Darkness: toda variante de garra
reusava o clip generico (cruzado = descendente,
gancho = rasgo largo, garra baixa/rasteira em pe
com a caixa nas pernas, rekka 1/2/3 e recuo
iguais, super ciclando o especial), embora a
hitbox ja fosse por etapa (0.29.0). Sete clips
novos so dele (Assombrado copiando segue no
generico), cada um espelhando o clip-base quadro
a quadro: mesmos ticks/dx/hurt/hit por indice
(caixa por tick identica, caixaMundo le o dx),
mudando so pose aprovada/dy/escY/rot. Mais a
correcao dos parenteses da duracao (BAIXO+
cruzado/gancho rasteiro recuperavam 0,03/0,04s
mais rapido que o desenhado). Parse na fonte +
matriz de selecao espelho + duracoes simuladas.
Sem Java/Kotlin local: nao e o APK, nao prova o
aparelho.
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


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v131) (pino v130) (pino v129) (pino v128) (pino v126) (pino v125) (pino v124) (pino v123) (pino v122) (pino v121) (pino v119) (pino v118) (pino v117) (pino v116) (pino v115) (pino v114) (pino v113) (pino v112) (pino v111) (pino v110) (pino v109) (pino v108) (pino v107) (pino v106) (pino v105) (pino v104) (pino v103) (pino v102) (pino v101) (pino v100) (pino v99) (pino v98) (pino v97) (pino v132)',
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
            if trecho[j] == '(':
                prof += 1
            elif trecho[j] == ')':
                prof -= 1
                if prof == 0:
                    break
            j += 1
        args = trecho[m.end():j]

        def num(chave, padrao):
            mm = re.search(chave + r' = (-?[\d.]+)f', args)
            return float(mm.group(1)) if mm else padrao
        hurt = re.search(r'hurt = (HURT_\w+(?:\.copy\([^)]*\))?)',
                         args)
        hit = re.search(r'hit = (\w+)', args)
        quadros.append({
            'pose': m.group(1), 'ticks': int(m.group(2)),
            'dx': num('dx', 0.0), 'dy': num('dy', 0.0),
            'escX': num('escX', 1.0), 'escY': num('escY', 1.0),
            'rot': num('rot', 0.0), 'smear': num('smear', 0.0),
            'ghost': num('ghost', 0.0),
            'hurt': hurt.group(1) if hurt else None,
            'hit': hit.group(1) if hit else None})
    return quadros


NOVOS = {  # clip novo -> clip-base espelhado
    'GARRA_CRUZADA': 'SOCO', 'GARRA_BAIXA': 'SOCO',
    'GARRA_GANCHO': 'CHUTE', 'GARRA_RASTEIRA': 'CHUTE',
    'GARRAS_REKKA2': 'ESPECIAL', 'GARRAS_REKKA3': 'ESPECIAL',
    'GARRA_RECUO': 'ESPECIAL'}
clips = {n: parse_clip(n) for n in NOVOS}
bases = {n: parse_clip(b) for n, b in NOVOS.items()}
FATOR = {'andar4': 1.0, 'andar5': 1.0, 'andar6': 1.0, 'pular3': 0.868, 'pular4': 1.009, 'pular5': 0.816, 'pular6': 0.973, 'hit3': 0.945, 'hit4': 0.932, 'hit5': 0.864, 'hit6': 0.959, 'cair3': 0.886, 'cair4': 0.591, 'cair5': 0.550, 'cair6': 0.805, # pino v150 (corpo novo)
         'correr4': 0.952, 'correr5': 0.995, 'correr6': 0.932, 'agachar3': 0.873, 'bloquear3': 1.007, 'virar': 1.0, 'virar2': 1.016, 'dash': 0.805, 'dash2': 0.832, 'dash3': 0.970, 'dash4': 0.850, 'esquiva': 0.861, 'esquiva2': 0.907, 'esquiva3': 0.927, 'esquiva4': 1.048, 'tonto': 1.0, 'tonto2': 1.0, # pino v151 (corpo2 novo)
                  'idle2': 1.0, 'soco': 0.92, 'soco2': 0.92,
         'especial': 0.97, 'especial2': 0.97,
         'agachar2': 0.914, 'bloquear2': 1.036, 'idle': 1.0, 'idle3': 1.0, 'd_guarda2': 0.97, 'd_garra': 0.97, 'd_cruzado2': 1.0}

# ---------- espelho quadro a quadro do base ----------
for nome, clip in clips.items():
    base = bases[nome]
    confere(f'{nome}: {len(base)} subquadros = base',
            len(clip) == len(base) and
            sum(q['ticks'] for q in clip) ==
            sum(q['ticks'] for q in base))
    confere(f'{nome}: ticks/dx/hurt/hit identicos ao base',
            all(a['ticks'] == b['ticks'] and
                a['dx'] == b['dx'] and
                a['hurt'] == b['hurt'] and
                a['hit'] == b['hit']
                for a, b in zip(clip, base)))
    confere(f'{nome}: ativo nos mesmos indices (5 quadros)',
            [i for i, q in enumerate(clip) if q['hit']] ==
            [i for i, q in enumerate(base) if q['hit']] and
            sum(1 for q in clip if q['hit']) == 5)
    confere(f'{nome}: leitura nova (pose/rot/dy difere)',
            any(a['pose'] != b['pose'] or
                a['rot'] != b['rot'] or a['dy'] != b['dy']
                for a, b in zip(clip, base)))
    alturas = [FATOR[q['pose']] * q['escY'] for q in clip]
    confere(f'{nome}: altura sem salto > 0,10 fora do snap',
            all(abs(alturas[i] - alturas[i + 1]) <= 0.10
                for i in range(len(clip) - 1)),
            f'max={max(abs(alturas[i]-alturas[i+1]) for i in range(len(clip)-1)):.3f}')
    confere(f'{nome}: rot contida, sem esticar rosto',
            all(-8.0 <= q['rot'] <= 11.0 and
                0.85 <= q['escY'] <= 1.06 for q in clip))

confere('os 7 em CLIPS_ANIM',
        all(f'CLIP_{n},' in KT for n in NOVOS) and
        'CLIP_GARRA_RECUO,' in KT)

# ---------- leitura de cada variante ----------
def poses_ativas(nome):
    return {q['pose'] for q in clips[nome] if q['hit']}


confere('cruzado varre de garra D (peito/rosto)',
        poses_ativas('GARRA_CRUZADA') == {'d_garra'} and
        clips['GARRA_CRUZADA'][0]['pose'] == 'idle')
confere('garra baixa e rasteira agachadas (agachar2)',
        poses_ativas('GARRA_BAIXA') == {'agachar2'} and
        poses_ativas('GARRA_RASTEIRA') == {'agachar2'} and
        all(q['dy'] >= 2 for q in clips['GARRA_BAIXA'][:-1]))
confere('gancho/rekka3 sobem lancando (dy cai no ativo)',
        all(clips[n][-8]['dy'] < clips[n][0]['dy'] and
            min(q['dy'] for q in clips[n]) <= -10
            for n in ('GARRA_GANCHO', 'GARRAS_REKKA3')))
confere('rekka2 cruza com garra D',
        poses_ativas('GARRAS_REKKA2') == {'d_garra'})
confere('recuo rasga com tronco pra tras, fecha na guarda',
        all(q['rot'] <= 0 for q in clips['GARRA_RECUO']) and
        clips['GARRA_RECUO'][-2]['pose'] == 'bloquear2')
confere('nenhuma pose nova/fora das aprovadas',
        all(q['pose'] in FATOR
            for c in clips.values() for q in c))

# ---------- selecao: so Darkness, sem Assombrado ----------
confere('garraSolo exige Darkness e nao-Assombrado',
        'val garraSolo = l.def.nome == "DARKNESS" &&' in KT and
        '!l.assombrado' in KT)
for trecho in ('l.golpeBaixo -> CLIP_GARRA_BAIXA',
               'l.garraEtapa == 2 -> CLIP_GARRA_CRUZADA',
               'l.golpeBaixo -> CLIP_GARRA_RASTEIRA',
               'l.garraEtapa == 3 -> CLIP_GARRA_GANCHO',
               'l.ataque == 8 ->',
               'l.garraEtapa == 2 -> CLIP_GARRAS_REKKA2',
               'l.garraEtapa == 3 -> CLIP_GARRAS_REKKA3',
               'l.superSeqEtapa == 5 -> CLIP_GARRAS_REKKA3',
               'l.superSeqEtapa in listOf(2, 4)'):
    confere(f'selecao: {trecho}', trecho in KT)


def clip_espelho(nome, assombrado, ataque, baixo, etapa, seq):
    """Espelho da selecao em quadroAtualFrac."""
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
        return 'garraRekka1'  # 0.95.0
    if solo and ataque == 10 and seq in (0, 1, 3):
        return 'garraRekka1'  # 0.95.0
    if solo and ataque == 1:
        return 'garraDescendente'  # 0.98.0
    if solo and ataque == 2:
        return 'garraLargo'  # 0.98.0
    if solo and ataque in (3, 5, 7, 10):
        return 'garraRekka1'  # 0.98.0 fallback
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
    if nome == 'ALEX':  # 0.111.0 (inclui Assombrado)
        return {1: 'alexSocoBaixo' if baixo else
                'alexSocoPreciso',
                2: 'alexRasteira' if baixo else
                'alexChuteBaixo',
                3: 'alexAvancoBaixo',
                5: 'alexAvancoBaixoForte',
                6: 'alexSumicoCostas',
                7: 'alexAvancoRapido',
                8: 'alexSumicoCurto',
                10: 'alexCorteCostas'}[ataque]
    if ataque == 1:
        return 'soco'
    if ataque == 2:
        return 'chute'
    if nome in ('BATUTA', 'MUSHI'):
        return 'soco'
    return 'especial'


casos = [
    # Darkness: cada variante le a sua direcao
    (('DARKNESS', False, 1, False, 1, 0), 'garraDescendente'),
    (('DARKNESS', False, 1, False, 2, 0), 'garraCruzada'),
    (('DARKNESS', False, 1, True, 1, 0), 'garraBaixa'),
    (('DARKNESS', False, 1, True, 2, 0), 'garraBaixa'),
    (('DARKNESS', False, 2, False, 1, 0), 'garraLargo'),
    (('DARKNESS', False, 2, False, 3, 0), 'garraGancho'),
    (('DARKNESS', False, 2, True, 3, 0), 'garraRasteira'),
    (('DARKNESS', False, 3, False, 1, 0), 'garraRekka1'),
    (('DARKNESS', False, 3, False, 2, 0), 'garrasRekka2'),
    (('DARKNESS', False, 5, False, 3, 0), 'garrasRekka3'),
    (('DARKNESS', False, 7, False, 3, 0), 'garrasRekka3'),
    (('DARKNESS', False, 8, False, 2, 0), 'garraRecuo'),
    (('DARKNESS', False, 10, False, 0, 1), 'garraRekka1'),
    (('DARKNESS', False, 10, False, 0, 2), 'garrasRekka2'),
    (('DARKNESS', False, 10, False, 0, 4), 'garrasRekka2'),
    (('DARKNESS', False, 10, False, 0, 5), 'garrasRekka3'),
    # Assombrado copiando Darkness: generico de sempre
    (('DARKNESS', True, 1, True, 2, 0), 'soco'),
    (('DARKNESS', True, 3, False, 3, 0), 'especial'),
    (('DARKNESS', True, 10, False, 0, 5), 'especial'),
    # Outros lutadores: intactos
    (('BATUTA', False, 1, True, 0, 0), 'batutaSocoBaixo'),
    (('BATUTA', False, 3, False, 0, 0), 'batutaPunhoSismico'),
    (('NUSCAS', False, 2, True, 0, 0), 'nuscasRasteira') ,  # 0.106.0
    (('ALEX', False, 3, False, 0, 0), 'alexAvancoBaixo'),  # 0.111.0
    (('PIU', False, 8, False, 0, 0), 'especial'),
    (('MUSHI', False, 10, False, 0, 5), 'soco'),
]
confere('matriz de selecao (25 casos)',
        all(clip_espelho(*c) == esp for c, esp in casos),
        f'{sum(clip_espelho(*c) == e for c, e in casos)}/25')

# ---------- duracao: parenteses provados ----------
confere('duracao com parenteses na fonte',
        '(if (l.golpeBaixo) 0.03f else 0f) +' in KT and
        '(if (l.garraEtapa == 2) 0.03f else 0f)' in KT and
        '(if (l.golpeBaixo) 0.09f else 0f) +' in KT and
        '(if (l.garraEtapa == 3) 0.04f else 0f)' in KT)


def dur_antes(base, baixo, etapa_acrescimo, etapa):
    # Kotlin sem parenteses: o else engolia o 2o acrescimo
    return base + (baixo if baixo else
                   0 + (etapa_acrescimo if etapa else 0))


def dur_agora(base, baixo, etapa_acrescimo, etapa):
    return base + (baixo or 0) + \
        (etapa_acrescimo if etapa else 0)


# durSoco/durChute do Darkness = padrao 0.25/0.40
confere('BAIXO+cruzado: 0,28 -> 0,31 (desenhado)',
        abs(dur_antes(0.25, 0.03, 0.03, True) - 0.28) < 1e-9 and
        abs(dur_agora(0.25, 0.03, 0.03, True) - 0.31) < 1e-9)
confere('gancho rasteiro: 0,49 -> 0,53 (desenhado)',
        abs(dur_antes(0.40, 0.09, 0.04, True) - 0.49) < 1e-9 and
        abs(dur_agora(0.40, 0.09, 0.04, True) - 0.53) < 1e-9)
confere('demais casos de duracao identicos',
        all(abs(dur_antes(b, bx, ea, e) -
                dur_agora(b, bx, ea, e)) < 1e-9
            for b, bx, ea in ((0.25, 0.03, 0.03),
                              (0.40, 0.09, 0.04))
            for bx2, e in ((0, False), (bx, False), (0, True))
            for bx in (bx2,)))

# ---------- total / snapshot / intocaveis ----------
nomes = re.findall(r'val CLIP_(\w+) = ClipAnim', KT)
soma = sum(len(parse_clip(n)) for n in nomes)
confere('total 5984 subquadros (pino v121), 389 clips',
        soma == 5984 and len(nomes) == 389,
        f'soma={soma} clips={len(nomes)}')
confere('snapshot ja levava etapa/baixo/superSeq',
        'l.garraEtapa = v[51]' in KT and
        'l.golpeBaixo = b(52)' in KT and
        'superSeqEtapa' in KT.split('fun pvpMontarSnapshot')[1]
        .split('fun pvpAplicarSnapshot')[0])
confere('super canonico e penultimo intactos',
        '"DARKNESS" -> "GARRAS DO ECLIPSE"' in KT and
        'val DARKNESS_IDX' in KT)
confere('sem raposa/bola roxa no texto novo',
        'raposa' not in KT.split('0.94.0')[1].split('0.93.0')[0]
        .replace('sem raposa', ''))

print(f'\n{total - len(falhas)}/{total} ok' +
      (f' -- FALHAS: {falhas}' if falhas else ''))
raise SystemExit(1 if falhas else 0)
