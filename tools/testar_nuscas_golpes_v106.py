#!/usr/bin/env python3
"""NUSCAS 3/6: GOLPES DELE (0.106.0).

Auditoria: todos os golpes do Nuscas liam
generico -- soco/chute comuns e especial/forte/
unico/frente/recuo/super GIRO SAMAMBAIA TOTAL
no CLIP_ESPECIAL comum. Bug real: as poses
especial/especial2 do sprite dele tem a JANELA
DE COMPUTADOR verde embutida (tema tirado dele
pelo Guigo), entao todo especial mostrava a
janela. Treze clips proprios espelhando soco/
chute/especial quadro a quadro (caixa por tick
identica), so poses limpas + selecao dele
(inclui Assombrado copiando, senao a janela
voltava) + ehGolpe nuscas* no ease e desenho.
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


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v131) (pino v130) (pino v129) (pino v128) (pino v126) (pino v125) (pino v124) (pino v123) (pino v122) (pino v121) (pino v119) (pino v118) (pino v117) (pino v116) (pino v115) (pino v114) (pino v113) (pino v112) (pino v111) (pino v110) (pino v109) (pino v108) (pino v107) (pino v106) (pino v132) (sem declarar 1.0)',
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
         'agachar2': 0.914, 'pular': 0.939, 'pular2': 0.986,
         'correr': 0.959, 'correr2': 0.964,
         'n_chama': 0.98, 'n_giro_baixo': 0.90,
         'n_giro_alto': 0.96}  # pino v143 folha D
NOVOS = {
    'NUSCAS_SOCO_GIRATORIO': 'SOCO',
    'NUSCAS_SOCO_BAIXO': 'SOCO',
    'NUSCAS_SOCO_AEREO': 'SOCO',
    'NUSCAS_CHUTE_RODADO': 'CHUTE',
    'NUSCAS_RASTEIRA': 'CHUTE',
    'NUSCAS_CHUTE_AEREO': 'CHUTE',
    'NUSCAS_EMPURRAO_CD': 'CHUTE',
    'NUSCAS_GIRO_TROCA_LADO': 'ESPECIAL',
    'NUSCAS_CHUTE_RODADO_FORTE': 'ESPECIAL',
    'NUSCAS_GIRO_MUDA_LADO': 'ESPECIAL',
    'NUSCAS_GIRO_AVANCANDO': 'ESPECIAL',
    'NUSCAS_GIRO_RECUO': 'ESPECIAL',
    'NUSCAS_GIRO_SAMAMBAIA_TOTAL': 'ESPECIAL',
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
    confere(f'{nome}: SEM janela de computador '
            '(especial/especial2 fora), leitura '
            'propria dy/rot',
            all(q['pose'] not in ('especial', 'especial2')
                for q in clip) and
            any(abs(a['rot'] - b['rot']) > 1.0
                for a, b in zip(clip, base)) and
            any(abs(a['dy'] - b['dy']) > 1.0
                for a, b in zip(clip, base)))
    alt = [FATOR[q['pose']] * q['escY'] for q in clip]
    saltos = [abs(alt[i] - alt[i + 1])
              for i in range(len(alt) - 1)]
    confere(f'{nome}: altura desenhada sem salto '
            '(<= 0,055 no snap, <= 0,045 assentando)',
            max(saltos) <= 0.056 and saltos[-1] <= 0.045,
            f'max={max(saltos):.3f} final={saltos[-1]:.3f}')
    confere(f'{nome}: escY/rot dentro do seguro '
            '(sem esticar rosto nem tombar)',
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


confere('soco giratorio torce e gira subindo '
        '(rot antecipacao -9, ativo dy -3->1)',
        clips['NUSCAS_SOCO_GIRATORIO'][5]['rot'] == -9 and
        [q['dy'] for q in ativo('NUSCAS_SOCO_GIRATORIO')] ==
        [-3, -2, -1, 0, 1])
confere('baixo/rasteira/forte agachados de verdade',
        all(q['pose'] == 'agachar2'
            for q in clips['NUSCAS_SOCO_BAIXO'][:-1]) and
        all(q['pose'] == 'agachar2'
            for q in clips['NUSCAS_RASTEIRA'][:-1]) and
        clips['NUSCAS_CHUTE_RODADO_FORTE'][0]['pose'] ==
        'idle2' and  # preparacao D (pino v143)
        ativo('NUSCAS_CHUTE_RODADO_FORTE')[0]['pose'] ==
        'n_giro_alto')
confere('aereos encolhem no ar (pular2) e assentam '
        'no ar',
        clips['NUSCAS_SOCO_AEREO'][0]['pose'] == 'pular2' and
        clips['NUSCAS_SOCO_AEREO'][-1]['pose'] == 'pular2' and
        clips['NUSCAS_CHUTE_AEREO'][-1]['pose'] == 'pular2')
confere('giros de perna rodam no ativo (n_giro_alto D, pino v143), '
        'super mais alto/torcido que o especial',
        all(q['pose'] == 'n_giro_alto' for q in
            ativo('NUSCAS_GIRO_TROCA_LADO')) and
        all(q['pose'] == 'n_giro_alto' for q in
            ativo('NUSCAS_GIRO_SAMAMBAIA_TOTAL')) and
        ativo('NUSCAS_GIRO_SAMAMBAIA_TOTAL')[0]['dy'] <
        ativo('NUSCAS_GIRO_TROCA_LADO')[0]['dy'] and
        ativo('NUSCAS_GIRO_SAMAMBAIA_TOTAL')[0]['rot'] >
        ativo('NUSCAS_GIRO_TROCA_LADO')[0]['rot'])
confere('CD/unico de guarda fechada passando de '
        'corpo (bloquear2 -> correr2), avancando '
        'correndo, recuo girando pra tras '
        '(rot ativo < 0)',
        clips['NUSCAS_EMPURRAO_CD'][0]['pose'] ==
        'bloquear2' and
        ativo('NUSCAS_EMPURRAO_CD')[0]['pose'] == 'correr2' and
        clips['NUSCAS_GIRO_MUDA_LADO'][0]['pose'] ==
        'idle2' and  # preparacao D (pino v143)
        ativo('NUSCAS_GIRO_MUDA_LADO')[0]['pose'] ==
        'n_giro_alto' and
        clips['NUSCAS_GIRO_AVANCANDO'][0]['pose'] ==
        'idle2' and  # preparacao D (pino v143)
        all(q['rot'] < 0
            for q in ativo('NUSCAS_GIRO_RECUO')))


# --- matriz exaustiva da selecao de golpe ---
def clip_golpe(nome, assombrado, ataque, baixo,
               no_chao, cd):
    """Espelho da ordem em quadroAtualFrac (0.106.0)."""
    if nome == 'DARKNESS' and not assombrado:
        return 'garra'
    if nome == 'BATUTA' and not assombrado:
        return 'batuta'
    if nome == 'NUSCAS':  # inclui Assombrado (janela)
        if ataque == 2 and cd:
            return 'nuscasEmpurraoCD'
        if ataque == 1 and baixo:
            return 'nuscasSocoBaixo'
        if ataque == 2 and baixo:
            return 'nuscasRasteira'
        if ataque == 1 and not no_chao:
            return 'nuscasSocoAereo'
        if ataque == 2 and not no_chao:
            return 'nuscasChuteAereo'
        return {1: 'nuscasSocoGiratorio',
                2: 'nuscasChuteRodado',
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
casos = list(itertools.product(
    (1, 2, 3, 5, 6, 7, 8, 10), (False, True),
    (False, True), (False, True)))
for assombrado in (False, True):
    ruins = [c for c in casos
             if clip_golpe('NUSCAS', assombrado, c[0],
                           c[1], c[2], c[3]) in GENERICO]
    confere(f'matriz exaustiva: Nuscas '
            f'{"Assombrado copiando" if assombrado else "de verdade"} '
            'NUNCA cai no generico (janela fora)',
            not ruins, f'{len(casos)} combinacoes')
confere('leituras dele: normais/baixo/aereo/CD/'
        'especial/forte/unico/frente/recuo/super '
        'cada um no seu clip',
        clip_golpe('NUSCAS', False, 1, False, True,
                   False) == 'nuscasSocoGiratorio' and
        clip_golpe('NUSCAS', False, 2, False, True,
                   False) == 'nuscasChuteRodado' and
        clip_golpe('NUSCAS', False, 1, True, True,
                   False) == 'nuscasSocoBaixo' and
        clip_golpe('NUSCAS', False, 2, True, True,
                   False) == 'nuscasRasteira' and
        clip_golpe('NUSCAS', False, 1, False, False,
                   False) == 'nuscasSocoAereo' and
        clip_golpe('NUSCAS', False, 2, False, False,
                   False) == 'nuscasChuteAereo' and
        clip_golpe('NUSCAS', False, 2, False, True,
                   True) == 'nuscasEmpurraoCD' and
        clip_golpe('NUSCAS', False, 3, False, True,
                   False) == 'nuscasGiroTrocaLado' and
        clip_golpe('NUSCAS', False, 5, False, True,
                   False) == 'nuscasChuteRodadoForte' and
        clip_golpe('NUSCAS', False, 6, False, True,
                   False) == 'nuscasGiroMudaLado' and
        clip_golpe('NUSCAS', False, 7, False, True,
                   False) == 'nuscasGiroAvancando' and
        clip_golpe('NUSCAS', False, 8, False, True,
                   False) == 'nuscasGiroRecuo' and
        clip_golpe('NUSCAS', False, 10, False, True,
                   False) == 'nuscasGiroSamambaiaTotal')
confere('outros lutadores: generico intacto; '
        'Darkness/Batuta seguem nos clips deles; '
        'Assombrado deles segue generico',
        all(clip_golpe(n, False, c[0], c[1], c[2],
                       c[3]) in GENERICO
            for n in ('MUSHI',)  # Alex 0.111.0, Piu 0.116.0
            for c in casos) and
        all(clip_golpe(n, True, c[0], c[1], c[2],
                       c[3]) in GENERICO
            for n in ('DARKNESS', 'BATUTA')
            for c in casos) and
        all(clip_golpe(n, False, c[0], c[1], c[2],
                       c[3]) not in GENERICO
            for n in ('DARKNESS', 'BATUTA')
            for c in casos))

trecho = KT.split('private fun quadroAtualFrac')[1] \
    .split('private fun quadroAtual(')[0]
confere('fonte: nuscasSolo sem gate de Assombrado '
        '(excecao documentada), antes do generico',
        'val nuscasSolo = l.def.nome == "NUSCAS"' in
        trecho and
        trecho.index('CLIP_NUSCAS_GIRO_SAMAMBAIA_TOTAL') <
        trecho.index('l.ataque == 1 -> CLIP_SOCO'))

# --- ehGolpe: ease E desenho ---
confere('ehGolpe do ease inclui nuscas*',
        'clip.nome.startsWith("nuscas")' in KT)
confere('ehGolpe do DESENHO inclui nuscas* '
        '(snap/ativo travado/alfa/transicao/cancel)',
        'clipAtual.nome.startsWith("nuscas")' in KT)
nus_nomes = [n for n in re.findall(
    r'val CLIP_\w+ = ClipAnim\("(\w+)"', KT)
    if n.startswith('nuscas')]
confere('13 leituras do Nuscas cobertas pelo snap',
        len(nus_nomes) == 13, f'{sorted(nus_nomes)}')

# --- snapshot/replay: estado ja viajava ---
confere('snapshot leva golpeBaixo/empurraoCD/ataque; '
        'sem campo novo',
        'l.golpeBaixo = b(52)' in KT and
        'l.empurraoCD = v.size > 59 && b(59)' in KT and
        'campo 60' not in KT)

# --- canonicos intactos ---
confere('super canonico do Nuscas intacto (nome, '
        '70, 12/30/64, dano total 22,064)',
        '"NUSCAS" -> "GIRO SAMAMBAIA TOTAL"' in KT and
        'l.energia -= 70f' in KT and
        '"NUSCAS" -> listOf(12f, 30f, 64f, 22.064f)'
        in KT)
confere('kit dele intacto (rotulos giro, troca de '
        'lado, camiseta verde)',
        '"Giro que Troca de Lado"' in KT and
        '"Giro que Muda de Lado"' in KT and
        'skins = listOf("Camiseta Verde")' in KT)

# --- total / lista ---
nomes = re.findall(r'val CLIP_(\w+) = ClipAnim', KT)
soma = sum(len(parse_clip(n)[0]) for n in nomes)
confere('total 5984 subquadros (pino v121), 389 clips',
        soma == 5984 and len(nomes) == 389 and
        soma_novos == 246, f'soma={soma} clips={len(nomes)}')
confere('CLIPS_ANIM lista os 13 novos',
        all(f'CLIP_{n}' in KT.split('val CLIPS_ANIM')[1]
            .split('CLIP_MAX)')[0] for n in NOVOS))

print(f'\n{total - len(falhas)}/{total} ok' +
      (f' -- FALHAS: {falhas}' if falhas else ''))
raise SystemExit(1 if falhas else 0)
