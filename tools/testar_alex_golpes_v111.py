#!/usr/bin/env python3
"""ALEX 4/6: GOLPES DELE (0.111.0).

Auditoria: todos os golpes do Alex liam
generico -- soco/chute comuns e avanco baixo/
forte/sumico/frente/recuo/super CORTE PELAS
COSTAS no CLIP_ESPECIAL comum. Bug real: a
pose especial do sprite dele tem o PUNHO DE
FOGO embutido, mas o kit dele e avanco baixo
preciso sem fogo/projetil (tipo Lin so na
mecanica/ritmo, sem copiar SNK), entao todo
especial mostrava fogo. Treze clips proprios
espelhando soco/chute/especial quadro a
quadro (caixa por tick identica), so poses
limpas (especial/especial2 e as de camiseta
branca bloquear2/taunt2/vitoria2 fora) +
selecao dele (inclui Assombrado copiando,
senao o fogo voltava) + ehGolpe alex* no
ease e desenho. Parse na fonte + matriz
exaustiva de selecao. Sem Java/Kotlin local:
nao e o APK, nao prova o aparelho.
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


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v131) (pino v130) (pino v129) (pino v128) (pino v126) (pino v125) (pino v124) (pino v123) (pino v122) (pino v121) (pino v119) (pino v118) (pino v117) (pino v116) (pino v115) (pino v114) (pino v113) (pino v112) (pino v111) (pino v132) (sem declarar 1.0)',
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
         'a_aponta': 0.98, 'a_sumico': 0.90,
         'a_corte': 0.97,  # pino v145 (desenho D)
         'soco': 0.92, 'soco2': 0.92, 'chute': 0.96,
         'chute2': 0.96, 'especial': 0.97,
         'especial2': 0.97, 'bloquear2': 1.036,
         'agachar2': 0.914, 'pular': 0.939, 'pular2': 0.986,
         'correr': 0.959, 'correr2': 0.964, 'correr3': 0.966}
NOVOS = {
    'ALEX_SOCO_PRECISO': 'SOCO',
    'ALEX_SOCO_BAIXO': 'SOCO',
    'ALEX_SOCO_AEREO': 'SOCO',
    'ALEX_CHUTE_BAIXO': 'CHUTE',
    'ALEX_RASTEIRA': 'CHUTE',
    'ALEX_CHUTE_AEREO': 'CHUTE',
    'ALEX_EMPURRAO_CD': 'CHUTE',
    'ALEX_AVANCO_BAIXO': 'ESPECIAL',
    'ALEX_AVANCO_BAIXO_FORTE': 'ESPECIAL',
    'ALEX_SUMICO_COSTAS': 'ESPECIAL',
    'ALEX_AVANCO_RAPIDO': 'ESPECIAL',
    'ALEX_SUMICO_CURTO': 'ESPECIAL',
    'ALEX_CORTE_COSTAS': 'ESPECIAL',
}
soma_novos = 0
clips = {}
for nome, base_nome in NOVOS.items():
    clip, loop_novo = parse_clip(nome)
    base, loop_base = parse_clip(base_nome)
    clips[nome] = clip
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
    confere(f'{nome}: SEM punho de fogo nem camiseta '
            'branca (especial/especial2/bloquear2/'
            'taunt2/vitoria2 fora), leitura propria '
            'dy/rot',
            all(q['pose'] not in ('especial', 'especial2',
                                  'bloquear2', 'taunt2',
                                  'vitoria2')
                for q in clip) and
            any(abs(a['rot'] - b['rot']) > 1.0
                for a, b in zip(clip, base)) and
            any(abs(a['dy'] - b['dy']) > 1.0
                for a, b in zip(clip, base)))
    alt = [FATOR[q['pose']] * q['escY'] for q in clip]
    saltos = [abs(alt[i] - alt[i + 1])
              for i in range(len(alt) - 1)]
    confere(f'{nome}: altura desenhada sem salto '
            '(<= 0,056 no snap, <= 0,045 assentando)',
            max(saltos) <= 0.056 and saltos[-1] <= 0.046,
            f'max={max(saltos):.3f} final={saltos[-1]:.3f}')
    confere(f'{nome}: escY/rot dentro do seguro '
            '(sem esticar rosto nem tombar; '
            'proporcao magrinha)',
            all(0.85 <= q['escY'] <= 1.12 and
                abs(q['rot']) <= 13 for q in clip))

# leituras distintas entre si (nenhum irmao igual)
iguais = []
for a, b in itertools.combinations(NOVOS, 2):
    ca, cb = clips[a], clips[b]
    if len(ca) == len(cb) and all(
            x['pose'] == y['pose'] and
            abs(x['dy'] - y['dy']) <= 0.4 and
            abs(x['rot'] - y['rot']) <= 0.4
            for x, y in zip(ca, cb)):
        iguais.append((a, b))
confere('13 leituras distintas entre si', not iguais,
        f'{iguais}')


def ativo(nome):
    c = clips[nome]
    i = next(i for i, q in enumerate(c) if q['hit'])
    return c[i:i + 5]


confere('soco preciso seco (rot ativo <= 4, sem '
        'giro) e chute baixo varre baixo '
        '(dy ativo >= 4)',
        all(q['rot'] <= 4 for q in
            ativo('ALEX_SOCO_PRECISO')) and
        all(q['dy'] >= 4 for q in
            ativo('ALEX_CHUTE_BAIXO')))
confere('baixo/avancos agachados de verdade; '
        'forte mais baixo que o avanco comum',
        all(q['pose'] == 'agachar2'
            for q in clips['ALEX_SOCO_BAIXO'][:-1]) and
        clips['ALEX_AVANCO_BAIXO'][0]['pose'] ==
        'agachar2' and
        ativo('ALEX_AVANCO_BAIXO')[0]['pose'] == 'soco' and
        ativo('ALEX_AVANCO_BAIXO_FORTE')[0]['dy'] >
        ativo('ALEX_AVANCO_BAIXO')[0]['dy'])
confere('aereos encolhem no ar (pular2) e assentam '
        'no ar',
        clips['ALEX_SOCO_AEREO'][0]['pose'] == 'pular2' and
        clips['ALEX_SOCO_AEREO'][-1]['pose'] == 'pular2' and
        clips['ALEX_CHUTE_AEREO'][-1]['pose'] == 'pular2')
confere('rasteira varre rente ao chao (dy ativo '
        '>= 7), CD entra correndo, frente ja vem '
        'correndo',
        all(q['dy'] >= 7 for q in ativo('ALEX_RASTEIRA')) and
        clips['ALEX_EMPURRAO_CD'][0]['pose'] == 'correr2' and
        clips['ALEX_AVANCO_RAPIDO'][0]['pose'] == 'correr')
confere('sumico surge correndo baixo, recuo gira '
        'pra tras (rot ativo < 0), super corta '
        'alto (dy ativo < 0, rot >= 8)',
        ativo('ALEX_SUMICO_COSTAS')[0]['pose'] ==
        'correr2' and
        all(q['rot'] < 0
            for q in ativo('ALEX_SUMICO_CURTO')) and
        ativo('ALEX_CORTE_COSTAS')[0]['dy'] < 0 and
        ativo('ALEX_CORTE_COSTAS')[0]['rot'] >= 8)


# --- matriz exaustiva da selecao de golpe ---
def clip_golpe(nome, assombrado, ataque, baixo,
               no_chao, cd):
    """Espelho da ordem em quadroAtualFrac (0.111.0)."""
    if nome == 'DARKNESS' and not assombrado:
        return 'garra'
    if nome == 'BATUTA' and not assombrado:
        return 'batuta'
    if nome == 'NUSCAS':  # inclui Assombrado (janela)
        return 'nuscas'
    if nome == 'ALEX':  # inclui Assombrado (fogo)
        if ataque == 2 and cd:
            return 'alexEmpurraoCD'
        if ataque == 1 and baixo:
            return 'alexSocoBaixo'
        if ataque == 2 and baixo:
            return 'alexRasteira'
        if ataque == 1 and not no_chao:
            return 'alexSocoAereo'
        if ataque == 2 and not no_chao:
            return 'alexChuteAereo'
        return {1: 'alexSocoPreciso',
                2: 'alexChuteBaixo',
                3: 'alexAvancoBaixo',
                5: 'alexAvancoBaixoForte',
                6: 'alexSumicoCostas',
                7: 'alexAvancoRapido',
                8: 'alexSumicoCurto',
                10: 'alexCorteCostas'}[ataque]
    if nome == 'MUSHI' and not assombrado:
        return 'mushi'  # 0.121.0 golpes dele
    if ataque == 1:
        return 'soco'
    if ataque == 2:
        return 'chute'
    if nome in ('BATUTA', 'MUSHI'):
        return 'soco'
    return 'especial'


GENERICO = {'soco', 'chute', 'especial'}
casos = list(itertools.product(
    (1, 2, 3, 5, 6, 7, 8, 10), (False, True),
    (False, True), (False, True)))
for assombrado in (False, True):
    ruins = [c for c in casos
             if clip_golpe('ALEX', assombrado, c[0],
                           c[1], c[2], c[3]) in GENERICO]
    confere(f'matriz exaustiva: Alex '
            f'{"Assombrado copiando" if assombrado else "de verdade"} '
            'NUNCA cai no generico (fogo fora)',
            not ruins, f'{len(casos)} combinacoes')
confere('leituras dele: normais/baixo/aereo/CD/'
        'avanco/forte/unico/frente/recuo/super '
        'cada um no seu clip',
        clip_golpe('ALEX', False, 1, False, True,
                   False) == 'alexSocoPreciso' and
        clip_golpe('ALEX', False, 2, False, True,
                   False) == 'alexChuteBaixo' and
        clip_golpe('ALEX', False, 1, True, True,
                   False) == 'alexSocoBaixo' and
        clip_golpe('ALEX', False, 2, True, True,
                   False) == 'alexRasteira' and
        clip_golpe('ALEX', False, 1, False, False,
                   False) == 'alexSocoAereo' and
        clip_golpe('ALEX', False, 2, False, False,
                   False) == 'alexChuteAereo' and
        clip_golpe('ALEX', False, 2, False, True,
                   True) == 'alexEmpurraoCD' and
        clip_golpe('ALEX', False, 3, False, True,
                   False) == 'alexAvancoBaixo' and
        clip_golpe('ALEX', False, 5, False, True,
                   False) == 'alexAvancoBaixoForte' and
        clip_golpe('ALEX', False, 6, False, True,
                   False) == 'alexSumicoCostas' and
        clip_golpe('ALEX', False, 7, False, True,
                   False) == 'alexAvancoRapido' and
        clip_golpe('ALEX', False, 8, False, True,
                   False) == 'alexSumicoCurto' and
        clip_golpe('ALEX', False, 10, False, True,
                   False) == 'alexCorteCostas')
confere('outros cinco intactos: Mushi dele '
        '(0.121.0; Piu proprio 0.116.0); '
        'Darkness/Batuta/Nuscas nos clips deles; '
        'Assombrado Darkness/Batuta/Mushi '
        'generico, Nuscas limpo',
        all(clip_golpe(n, False, c[0], c[1], c[2],
                       c[3]) not in GENERICO
            for n in ('MUSHI',)
            for c in casos) and
        all(clip_golpe(n, True, c[0], c[1], c[2],
                       c[3]) in GENERICO
            for n in ('DARKNESS', 'BATUTA', 'MUSHI')
            for c in casos) and
        all(clip_golpe(n, False, c[0], c[1], c[2],
                       c[3]) not in GENERICO
            for n in ('DARKNESS', 'BATUTA', 'NUSCAS')
            for c in casos) and
        all(clip_golpe('NUSCAS', True, c[0], c[1],
                       c[2], c[3]) == 'nuscas'
            for c in casos))

trecho = KT.split('private fun quadroAtualFrac')[1] \
    .split('private fun quadroAtual(')[0]
confere('fonte: alexSolo sem gate de Assombrado '
        '(excecao documentada), antes do generico',
        'val alexSolo = l.def.nome == "ALEX"' in
        trecho and
        trecho.index('CLIP_ALEX_CORTE_COSTAS') <
        trecho.index('l.ataque == 1 -> CLIP_SOCO'))

# --- ehGolpe: ease E desenho ---
confere('ehGolpe do ease inclui alex*',
        'clip.nome.startsWith("alex")' in KT)
confere('ehGolpe do DESENHO inclui alex* '
        '(snap/ativo travado/alfa/transicao/cancel)',
        'clipAtual.nome.startsWith("alex")' in KT)
alex_nomes = [n for n in re.findall(
    r'val CLIP_\w+ = ClipAnim\("(\w+)"', KT)
    if n.startswith('alex')]
confere('13 leituras do Alex cobertas pelo snap',
        len(alex_nomes) == 13, f'{sorted(alex_nomes)}')

# --- snapshot/replay: estado ja viajava ---
confere('snapshot leva golpeBaixo/empurraoCD/ataque; '
        'sem campo novo',
        'l.golpeBaixo = b(52)' in KT and
        'l.empurraoCD = v.size > 59 && b(59)' in KT and
        'campo 60' not in KT)

# --- canonicos intactos ---
confere('super canonico do Alex intacto (nome, '
        '70, 16/6/56, dano total 23,5)',
        '"ALEX" -> "CORTE PELAS COSTAS"' in KT and
        'l.energia -= 70f' in KT and
        '"ALEX" -> listOf(16f, 6f, 56f, 23.5f)'
        in KT)
confere('kit dele intacto (rotulos avanco/sumico, '
        'bandana azul, uma skin)',
        '"Avanço Baixo Rápido"' in KT and
        '"Sumiço pelas Costas"' in KT and
        'skins = listOf("Bandana Azul")' in KT)

# --- total / lista ---
nomes = re.findall(r'val CLIP_(\w+) = ClipAnim', KT)
soma = sum(len(parse_clip(n)[0]) for n in nomes)
confere('total 5984 subquadros, 389 clips',
        soma == 5984 and len(nomes) == 389 and
        soma_novos == 246, f'soma={soma} clips={len(nomes)}')
confere('CLIPS_ANIM lista os 13 novos',
        all(f'CLIP_{n}' in KT.split('val CLIPS_ANIM')[1]
            .split('CLIP_MAX)')[0] for n in NOVOS))

print(f'\n{total - len(falhas)}/{total} ok' +
      (f' -- FALHAS: {falhas}' if falhas else ''))
raise SystemExit(1 if falhas else 0)
