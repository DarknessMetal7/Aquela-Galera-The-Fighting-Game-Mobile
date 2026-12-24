#!/usr/bin/env python3
"""DARKNESS 1/6: LEITURAS QUE FALTAVAM (0.95.0).

Depois das garras da 0.94.0, o resto dele ainda
lia generico: rekka 1/avanco e super 1/3 no
especial comum, Teleporte Sombrio igual a
qualquer especial, garras aereas com leitura de
chao, Empurrao CD de chute generico e entrada/
taunt/vitoria/MAX iguais aos de todo mundo.
Nove clips novos so dele, cada um espelhando o
clip-base quadro a quadro (mesmos ticks/dx/
hurt/hit = caixa por tick identica), mudando so
pose aprovada/dy/escY/rot (+ghost do teleporte).
Correcoes: clips de garra no hold/curva de golpe
(a 0.94.0 esqueceu) e empurraoCD aditivo no
snapshot (campo 59). Parse na fonte + matriz de
selecao espelho. Sem Java/Kotlin local: nao e o
APK, nao prova o aparelho.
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
    'GARRA_REKKA1': 'ESPECIAL',
    'TELEPORTE_SOMBRIO': 'ESPECIAL',
    'GARRA_AEREA': 'SOCO', 'GARRA_AEREA_CRUZADA': 'CHUTE',
    'GARRA_EMPURRAO_CD': 'CHUTE',
    'ENTRADA_DARKNESS': 'TAUNT', 'TAUNT_DARKNESS': 'TAUNT',
    'VITORIA_DARKNESS': 'VITORIA', 'MAX_DARKNESS': 'MAX'}
clips = {n: parse_clip(n) for n in NOVOS}
bases = {n: parse_clip(b) for n, b in NOVOS.items()}
FATOR = {'andar4': 1.0, 'andar5': 1.0, 'andar6': 1.0, 'pular3': 0.868, 'pular4': 1.009, 'pular5': 0.816, 'pular6': 0.973, 'hit3': 0.945, 'hit4': 0.932, 'hit5': 0.864, 'hit6': 0.959, 'cair3': 0.886, 'cair4': 0.591, 'cair5': 0.550, 'cair6': 0.805, # pino v150 (corpo novo)
         'correr4': 0.952, 'correr5': 0.995, 'correr6': 0.932, 'agachar3': 0.873, 'bloquear3': 1.007, 'virar': 1.0, 'virar2': 1.016, 'dash': 0.805, 'dash2': 0.832, 'dash3': 0.970, 'dash4': 0.850, 'esquiva': 0.861, 'esquiva2': 0.907, 'esquiva3': 0.927, 'esquiva4': 1.048, 'tonto': 1.0, 'tonto2': 1.0, # pino v151 (corpo2 novo)
                  'idle': 1.0, 'idle2': 1.0, 'idle3': 1.0,
         'soco': 0.92, 'soco2': 0.92, 'especial': 0.97,
         'especial2': 0.97, 'agachar2': 0.914,
         'bloquear2': 1.036, 'taunt': 0.98, 'taunt2': 0.98,
         'vitoria': 1.0, 'vitoria2': 1.0, 'idle': 1.0, 'idle3': 1.0, 'd_guarda2': 0.97, 'd_garra': 0.97, 'd_cruzado2': 1.0}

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
    confere(f'{nome}: ativo nos mesmos indices',
            [i for i, q in enumerate(clip) if q['hit']] ==
            [i for i, q in enumerate(base) if q['hit']])
    confere(f'{nome}: leitura nova (pose/rot/dy difere)',
            any(a['pose'] != b['pose'] or
                a['rot'] != b['rot'] or a['dy'] != b['dy']
                for a, b in zip(clip, base)))
    alturas = [FATOR[q['pose']] * q['escY'] for q in clip]
    confere(f'{nome}: altura sem salto > 0,17 (base idem)',
            all(abs(alturas[i] - alturas[i + 1]) <= 0.17
                for i in range(len(clip) - 1)),
            f'max={max(abs(alturas[i]-alturas[i+1]) for i in range(len(clip)-1)):.3f}')
    confere(f'{nome}: rot/escY contidos, pose aprovada',
            all(-9.0 <= q['rot'] <= 11.0 and
                0.85 <= q['escY'] <= 1.05 and
                q['pose'] in FATOR for q in clip))

confere('os 9 em CLIPS_ANIM, MAX segue por ultimo',
        all(f'CLIP_{n},' in KT for n in NOVOS) and
        'CLIP_CORRIDA_INICIO_PARADO_MUSHI,\n    CLIP_MAX)' in KT)  # v122

# ---------- leitura de cada um ----------
r1 = clips['GARRA_REKKA1']
confere('rekka1 arma alto e desce rasgando',
        r1[8]['dy'] < 0 and r1[9]['dy'] < r1[13]['dy'] and
        r1[9]['rot'] > r1[13]['rot'] > 0)
tp = clips['TELEPORTE_SOMBRIO']
confere('teleporte fecha cruzado sumindo, surge de garra',
        all(q['pose'] in ('idle', 'idle2') for q in tp[:9]) and
        tp[8]['ghost'] > tp[0]['ghost'] and
        tp[8]['escY'] < 0.9 and
        all(q['pose'] == 'd_garra'
            for q in tp if q['hit']))
confere('teleporte sem alcance (ataque 6 dele = 0)',
        'l.ataque == 6 && l.def.nome == "BATUTA"' in KT)
ga, gc = clips['GARRA_AEREA'], clips['GARRA_AEREA_CRUZADA']
confere('aereas armam alto e varrem no ar',
        ga[5]['dy'] <= -6 and ga[6]['rot'] >= 10 and
        {q['pose'] for q in gc if q['hit']} == {'d_garra'})
cd = clips['GARRA_EMPURRAO_CD']
confere('CD empurra de garra, tronco atras, fecha guarda',
        all(q['rot'] < 0 for q in cd if q['hit']) and
        {q['pose'] for q in cd if q['hit']} == {'d_garra'} and
        cd[-2]['pose'] == 'bloquear2')
en, ta = clips['ENTRADA_DARKNESS'], clips['TAUNT_DARKNESS']
confere('entrada segura cruzado mais que o taunt',
        sum(q['pose'] == 'idle' for q in en) >
        sum(q['pose'] == 'idle' for q in ta) and
        any(q['pose'] == 'd_garra' for q in en) and
        en[0]['pose'] == 'idle' and
        en[-3]['pose'] == 'd_cruzado2')
vi, mx = clips['VITORIA_DARKNESS'], clips['MAX_DARKNESS']
confere('vitoria comeca cruzado, abre na pose aprovada',
        vi[0]['pose'] == 'idle' and
        any(q['pose'] == 'vitoria' for q in vi))
confere('MAX carrega cruzado e explode de garra',
        any(q['pose'] == 'idle' for q in mx[6:12]) and
        any(q['pose'] == 'd_garra' for q in mx[12:17]) and
        min(q['dy'] for q in mx) <= -6)

# ---------- selecao: so Darkness, sem Assombrado ----------
for trecho in ('l.garraEtapa == 1 -> CLIP_GARRA_REKKA1',
               'l.superSeqEtapa in listOf(0, 1, 3)',
               'CLIP_TELEPORTE_SOMBRIO',
               'l.empurraoCD -> CLIP_GARRA_EMPURRAO_CD',
               '!l.noChao() -> CLIP_GARRA_AEREA',
               'CLIP_GARRA_AEREA_CRUZADA',
               'CLIP_VITORIA_DARKNESS', 'CLIP_TAUNT_DARKNESS',
               'CLIP_ENTRADA_DARKNESS', 'CLIP_MAX_DARKNESS'):
    confere(f'selecao: {trecho}', trecho in KT)
confere('vitoria/taunt/entrada/MAX exigem nao-Assombrado',
        KT.count('!l.assombrado) CLIP_VITORIA_DARKNESS') == 1 and
        KT.count('!l.assombrado) CLIP_TAUNT_DARKNESS') == 1 and
        KT.count('!l.assombrado) CLIP_MAX_DARKNESS') == 1 and
        '"DARKNESS" && !l.assombrado)\n'
        '                    CLIP_ENTRADA_DARKNESS' in KT)


def clip_espelho(nome, assombrado, ataque, baixo, etapa, seq,
                 no_chao=True, cd=False):
    """Espelho da selecao em quadroAtualFrac (ataque)."""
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
    (('DARKNESS', False, 3, False, 1, 0), 'garraRekka1'),
    (('DARKNESS', False, 5, False, 1, 0), 'garraRekka1'),
    (('DARKNESS', False, 7, False, 1, 0), 'garraRekka1'),
    (('DARKNESS', False, 7, False, 2, 0), 'garrasRekka2'),
    (('DARKNESS', False, 10, False, 0, 0), 'garraRekka1'),
    (('DARKNESS', False, 10, False, 0, 1), 'garraRekka1'),
    (('DARKNESS', False, 10, False, 0, 3), 'garraRekka1'),
    (('DARKNESS', False, 10, False, 0, 5), 'garrasRekka3'),
    (('DARKNESS', False, 6, False, 1, 0), 'teleporteSombrio'),
    (('DARKNESS', False, 2, False, 0, 0, True, True),
     'garraEmpurraoCD'),
    (('DARKNESS', False, 1, False, 1, 0, False), 'garraAerea'),
    (('DARKNESS', False, 1, False, 2, 0, False), 'garraCruzada'),
    (('DARKNESS', False, 2, False, 1, 0, False),
     'garraAereaCruzada'),
    (('DARKNESS', False, 2, False, 3, 0, False), 'garraGancho'),
    (('DARKNESS', False, 1, False, 1, 0), 'garraDescendente'),
    (('DARKNESS', False, 2, False, 1, 0), 'garraLargo'),
    # Assombrado copiando Darkness: generico de sempre
    (('DARKNESS', True, 3, False, 1, 0), 'especial'),
    (('DARKNESS', True, 6, False, 1, 0), 'especial'),
    (('DARKNESS', True, 2, False, 0, 0, True, True), 'chute'),
    (('DARKNESS', True, 1, False, 1, 0, False), 'soco'),
    # Outros lutadores: intactos
    (('BATUTA', False, 6, False, 0, 0), 'batutaAgarraoForte'),
    (('ALEX', False, 6, False, 0, 0), 'alexSumicoCostas'),  # 0.111.0
    (('NUSCAS', False, 1, False, 0, 0, False), 'nuscasSocoGiratorio') ,  # 0.106.0
    (('PIU', False, 2, False, 0, 0, True, True), 'chute'),
    (('MUSHI', False, 3, False, 0, 0), 'soco'),
]
confere('matriz de selecao (25 casos)',
        all(clip_espelho(*c) == esp for c, esp in casos),
        f'{sum(clip_espelho(*c) == e for c, e in casos)}/25')

# ---------- correcoes: ease + snapshot ----------
confere('ease: garra/teleporte sao golpe (hold/curva)',
        'clip.nome.startsWith("garra")' in KT and
        'clip.nome == "teleporteSombrio"' in KT)
confere('ease: vitoria/taunt/entrada/MAX dele nos grupos',
        'clip.nome == "vitoriaBatuta" || clip.nome == "vitoriaNuscas" || clip.nome == "vitoriaAlex" || clip.nome == "vitoriaPiu" || clip.nome == "vitoriaMushi" -> 0f' in KT and  # v101
        KT.count('clip.nome == "tauntDarkness"') >= 3 and
        KT.count('clip.nome == "entradaDarkness"') >= 3 and
        KT.count('clip.nome == "maxDarkness"') >= 3)
confere('caixaHurt: maxDarkness = regra do max',
        '"max", "maxDarkness", "maxBatuta", "maxNuscas", "maxAlex", "maxPiu", "maxMushi" ->' in KT)  # v117
confere('snapshot: empurraoCD campo 59 aditivo',
        'b(l.empurraoCD)' in KT.split('pvpCodificarLutador')[1]
        .split('pvpMontarSnapshot')[0] and
        'l.empurraoCD = v.size > 59 && b(59)' in KT)


def snapshot_cd(campos):
    """Espelho do decode: host antigo nao manda o 59."""
    return len(campos) > 59 and campos[59] == '1'


confere('decode CD: novo le, antigo assume false',
        snapshot_cd(['0'] * 59 + ['1']) and
        not snapshot_cd(['0'] * 59) and
        not snapshot_cd(['0'] * 60))

# ---------- total / intocaveis ----------
nomes = re.findall(r'val CLIP_(\w+) = ClipAnim', KT)
soma = sum(len(parse_clip(n)) for n in nomes)
confere('total 5984 subquadros (pino v121), 389 clips',
        soma == 5984 and len(nomes) == 389,
        f'soma={soma} clips={len(nomes)}')
confere('super canonico e penultimo intactos',
        '"DARKNESS" -> "GARRAS DO ECLIPSE"' in KT and
        'val DARKNESS_IDX' in KT)

print(f'\n{total - len(falhas)}/{total} ok' +
      (f' -- FALHAS: {falhas}' if falhas else ''))
raise SystemExit(1 if falhas else 0)
