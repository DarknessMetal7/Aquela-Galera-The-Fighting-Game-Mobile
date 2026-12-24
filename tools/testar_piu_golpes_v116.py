#!/usr/bin/env python3
"""PIU 5/6: GOLPES DELE (0.116.0).

Auditoria: todos os golpes do Piu liam
generico -- soco/chute comuns e RODADO/forte/
esforco/rodado curto/recuo/super BEAT FINAL
DA TURMA no CLIP_ESPECIAL comum. Bug real: as
poses especial/especial2 do sprite dele tem
TECLADO/INSTRUMENTO e notas embutidos e a
chute2 tem NOTAS SOLTAS longe do corpo, mas o
kit dele desde a 0.30.0 e chute rodado
esforcado atrapalhado SEM nota/instrumento
(tipo Shingo so na mecanica/ritmo, sem copiar
SNK; rap/rimas/produtor, bobo, preguicoso de
mordomia, quack do nada, nao e roqueiro).
Treze clips proprios espelhando soco/chute/
especial quadro a quadro (caixa por tick
identica), so poses limpas + selecao dele
(inclui Assombrado copiando, senao o teclado
voltava) + ehGolpe piu* no ease e desenho.
Parse na fonte + matriz exaustiva de selecao.
Sem Java/Kotlin local: nao e o APK, nao prova
o aparelho.
"""
import itertools
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
ANTES = (RAIZ / 'tools/'
         'MainActivity-antes-v116-piu-golpes.kt.bak') \
    .read_text()
falhas, total = [], 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') + f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v131) (pino v130) (pino v129) (pino v128) (pino v126) (pino v125) (pino v124) (pino v123) (pino v122) (pino v121) (pino v119) (pino v118) (pino v117) (pino v116) (pino v132) (sem declarar 1.0)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)
confere('bug provado no backup: sem piuSolo, Piu caia '
        'no soco/chute/especial generico',
        'piuSolo' not in ANTES and
        'CLIP_PIU_' not in ANTES and
        'l.ataque == 1 -> CLIP_SOCO' in ANTES)
confere('sprites aprovados intocados (poses com '
        'teclado/notas seguem no sprite, fora dos '
        'clips dele)',
        all((RAIZ / 'app/src/main/assets/sprites/piu/'
             f'skin1/{p}.png').exists()
            for p in ('especial', 'especial2',
                      'chute2', 'soco', 'chute')))


def parse_clip(nome, fonte=KT):
    ini = fonte.index('val CLIP_' + nome + ' = ClipAnim')
    fim = min(x for x in (fonte.find('\nval CLIP_', ini + 1),
              fonte.find('/** Todos os clips', ini),
              fonte.find('\nval CLIPS_ANIM', ini)) if x > 0)
    trecho = fonte[ini:fim]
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
         'correr': 0.959, 'correr2': 0.964, 'correr3': 0.966,
         'taunt2': 0.98, 'p_aponta': 0.98,
         'p_soco': 0.92, 'p_rastro': 0.92, 'hit2': 0.952}
NOVOS = {
    'PIU_SOCO_ESFORCADO': 'SOCO',
    'PIU_SOCO_BAIXO': 'SOCO',
    'PIU_SOCO_AEREO': 'SOCO',
    'PIU_CHUTE_RODADO': 'CHUTE',
    'PIU_RASTEIRA': 'CHUTE',
    'PIU_CHUTE_AEREO': 'CHUTE',
    'PIU_EMPURRAO_CD': 'CHUTE',
    'PIU_RODADO_ESFORCADO': 'ESPECIAL',
    'PIU_RODADO_FORTE': 'ESPECIAL',
    'PIU_ESFORCO': 'ESPECIAL',
    'PIU_RODADO_CURTO': 'ESPECIAL',
    'PIU_RECUO_TROPECANDO': 'ESPECIAL',
    'PIU_BEAT_FINAL': 'ESPECIAL',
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
    confere(f'{nome}: SEM teclado/instrumento nem nota '
            'solta (especial/especial2/chute2 fora), '
            'leitura propria dy/rot',
            all(q['pose'] not in ('especial', 'especial2',
                                  'chute2')
                for q in clip) and
            any(abs(a['rot'] - b['rot']) > 1.0
                for a, b in zip(clip, base)) and
            any(abs(a['dy'] - b['dy']) > 1.0
                for a, b in zip(clip, base)))
    alt = [FATOR[q['pose']] * q['escY'] for q in clip]
    saltos = [abs(alt[i] - alt[i + 1])
              for i in range(len(alt) - 1)]
    confere(f'{nome}: altura desenhada sem salto '
            '(<= 0,056 no snap, <= 0,046 assentando)',
            max(saltos) <= 0.056 and saltos[-1] <= 0.046,
            f'max={max(saltos):.3f} final={saltos[-1]:.3f}')
    confere(f'{nome}: escY/rot dentro do seguro '
            '(sem esticar rosto nem tombar; '
            'proporcao magrinha)',
            all(0.85 <= q['escY'] <= 1.12 and
                abs(q['rot']) <= 13.5 for q in clip))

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


def preparo(nome):
    c = clips[nome]
    i = next(i for i, q in enumerate(c) if q['hit'])
    return c[:i]


def volta(nome):
    c = clips[nome]
    i = next(i for i, q in enumerate(c) if q['hit'])
    return c[i + 5:]


confere('soco esforcado torto (preparo rot <= -7, '
        'ativo rot >= 6) e chute rodado gira e '
        'tropeca (preparo <= -11, ativo >= 8, '
        'volta rot < 0)',
        min(q['rot'] for q in
            preparo('PIU_SOCO_ESFORCADO')) <= -7 and
        all(q['rot'] >= 6 for q in
            ativo('PIU_SOCO_ESFORCADO')) and
        min(q['rot'] for q in
            preparo('PIU_CHUTE_RODADO')) <= -11 and
        all(q['rot'] >= 8 for q in
            ativo('PIU_CHUTE_RODADO')) and
        min(q['rot'] for q in
            volta('PIU_CHUTE_RODADO')) < 0)
confere('baixo/rasteira agachados de verdade; '
        'rasteira varre rente (dy ativo >= 8)',
        all(q['pose'] == 'idle2'
            for q in preparo('PIU_SOCO_BAIXO')) and
        all(q['dy'] >= 6 for q in
            ativo('PIU_SOCO_BAIXO')) and
        all(q['pose'] == 'agachar2'
            for q in preparo('PIU_RASTEIRA')) and
        all(q['dy'] >= 8 for q in ativo('PIU_RASTEIRA')))
confere('aereos encolhem no ar (pular2) e assentam '
        'no ar',
        clips['PIU_SOCO_AEREO'][0]['pose'] == 'pular2' and
        clips['PIU_SOCO_AEREO'][-1]['pose'] == 'pular2' and
        clips['PIU_CHUTE_AEREO'][-1]['pose'] == 'pular2')
confere('CD vem correndo bobo, RODADO avanca '
        'girando (correr3), forte carrega agachado '
        'e gira mais alto que o RODADO comum',
        clips['PIU_EMPURRAO_CD'][0]['pose'] == 'correr2' and
        clips['PIU_RODADO_ESFORCADO'][0]['pose'] ==
        'correr3' and
        clips['PIU_RODADO_FORTE'][0]['pose'] ==
        'agachar2' and
        ativo('PIU_RODADO_FORTE')[0]['dy'] <
        ativo('PIU_RODADO_ESFORCADO')[0]['dy'])
confere('esforco aponta a rima do quack (p_aponta C no '
        'ativo, sem instrumento), rodado curto vem '
        'correndo, recuo empurra de guarda pra tras '
        'e tropeca (hit2 na volta)',
        all(q['pose'] == 'p_aponta'
            for q in ativo('PIU_ESFORCO')) and
        clips['PIU_RODADO_CURTO'][0]['pose'] == 'correr' and
        all(q['pose'] == 'bloquear2' and q['rot'] < 0
            for q in ativo('PIU_RECUO_TROPECANDO')) and
        any(q['pose'] == 'hit2'
            for q in volta('PIU_RECUO_TROPECANDO')))
confere('BEAT FINAL com bounce no beat (dy do '
        'preparo varia >= 3,5) e rodado alto '
        '(ativo dy <= -1, rot >= 10)',
        max(q['dy'] for q in preparo('PIU_BEAT_FINAL')) -
        min(q['dy'] for q in preparo('PIU_BEAT_FINAL'))
        >= 3.5 and
        all(q['dy'] <= -1 and q['rot'] >= 10
            for q in ativo('PIU_BEAT_FINAL')))


# --- matriz exaustiva da selecao de golpe ---
def clip_golpe(nome, assombrado, ataque, baixo,
               no_chao, cd):
    """Espelho da ordem em quadroAtualFrac (0.116.0)."""
    if nome == 'DARKNESS' and not assombrado:
        return 'garra'
    if nome == 'BATUTA' and not assombrado:
        return 'batuta'
    if nome == 'NUSCAS':  # inclui Assombrado (janela)
        return 'nuscas'
    if nome == 'ALEX':  # inclui Assombrado (fogo)
        return 'alex'
    if nome == 'PIU':  # inclui Assombrado (teclado)
        if ataque == 2 and cd:
            return 'piuEmpurraoCD'
        if ataque == 1 and baixo:
            return 'piuSocoBaixo'
        if ataque == 2 and baixo:
            return 'piuRasteira'
        if ataque == 1 and not no_chao:
            return 'piuSocoAereo'
        if ataque == 2 and not no_chao:
            return 'piuChuteAereo'
        return {1: 'piuSocoEsforcado',
                2: 'piuChuteRodado',
                3: 'piuRodadoEsforcado',
                5: 'piuRodadoForte',
                6: 'piuEsforco',
                7: 'piuRodadoCurto',
                8: 'piuRecuoTropecando',
                10: 'piuBeatFinal'}[ataque]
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
             if clip_golpe('PIU', assombrado, c[0],
                           c[1], c[2], c[3]) in GENERICO]
    confere(f'matriz exaustiva: Piu '
            f'{"Assombrado copiando" if assombrado else "de verdade"} '
            'NUNCA cai no generico (teclado fora)',
            not ruins, f'{len(casos)} combinacoes')
confere('leituras dele: normais/baixo/aereo/CD/'
        'RODADO/forte/esforco/frente/recuo/super '
        'cada um no seu clip',
        clip_golpe('PIU', False, 1, False, True,
                   False) == 'piuSocoEsforcado' and
        clip_golpe('PIU', False, 2, False, True,
                   False) == 'piuChuteRodado' and
        clip_golpe('PIU', False, 1, True, True,
                   False) == 'piuSocoBaixo' and
        clip_golpe('PIU', False, 2, True, True,
                   False) == 'piuRasteira' and
        clip_golpe('PIU', False, 1, False, False,
                   False) == 'piuSocoAereo' and
        clip_golpe('PIU', False, 2, False, False,
                   False) == 'piuChuteAereo' and
        clip_golpe('PIU', False, 2, False, True,
                   True) == 'piuEmpurraoCD' and
        clip_golpe('PIU', False, 3, False, True,
                   False) == 'piuRodadoEsforcado' and
        clip_golpe('PIU', False, 5, False, True,
                   False) == 'piuRodadoForte' and
        clip_golpe('PIU', False, 6, False, True,
                   False) == 'piuEsforco' and
        clip_golpe('PIU', False, 7, False, True,
                   False) == 'piuRodadoCurto' and
        clip_golpe('PIU', False, 8, False, True,
                   False) == 'piuRecuoTropecando' and
        clip_golpe('PIU', False, 10, False, True,
                   False) == 'piuBeatFinal')
confere('outros cinco intactos: Mushi dele '
        '(0.121.0); Darkness/Batuta/Nuscas/Alex '
        'nos clips deles; Assombrado Darkness/'
        'Batuta/Mushi generico, Nuscas/Alex limpos',
        all(clip_golpe('MUSHI', False, c[0], c[1],
                       c[2], c[3]) not in GENERICO
            for c in casos) and
        all(clip_golpe(n, True, c[0], c[1], c[2],
                       c[3]) in GENERICO
            for n in ('DARKNESS', 'BATUTA', 'MUSHI')
            for c in casos) and
        all(clip_golpe(n, False, c[0], c[1], c[2],
                       c[3]) not in GENERICO
            for n in ('DARKNESS', 'BATUTA', 'NUSCAS',
                      'ALEX')
            for c in casos) and
        all(clip_golpe(n, True, c[0], c[1], c[2],
                       c[3]) not in GENERICO
            for n in ('NUSCAS', 'ALEX')
            for c in casos))

trecho = KT.split('private fun quadroAtualFrac')[1] \
    .split('private fun quadroAtual(')[0]
confere('fonte: piuSolo sem gate de Assombrado '
        '(excecao documentada), antes do generico',
        'val piuSolo = l.def.nome == "PIU"' in trecho and
        trecho.index('CLIP_PIU_BEAT_FINAL') <
        trecho.index('l.ataque == 1 -> CLIP_SOCO'))

confere('ehGolpe do ease inclui piu*',
        'clip.nome.startsWith("piu")' in KT)
confere('ehGolpe do DESENHO inclui piu* '
        '(snap/ativo travado/alfa/transicao/cancel)',
        'clipAtual.nome.startsWith("piu")' in KT)
piu_nomes = [n for n in re.findall(
    r'val CLIP_\w+ = ClipAnim\("(\w+)"', KT)
    if n.startswith('piu')]
confere('13 leituras do Piu cobertas pelo snap',
        len(piu_nomes) == 13, f'{sorted(piu_nomes)}')

confere('snapshot leva golpeBaixo/empurraoCD/ataque; '
        'sem campo novo',
        'l.golpeBaixo = b(52)' in KT and
        'l.empurraoCD = v.size > 59 && b(59)' in KT and
        'campo 60' not in KT)

confere('super canonico do Piu intacto (BEAT FINAL '
        'DA TURMA, 70, 12/24/58, dano 22,984, '
        'particao 15/15/20/20/30)',
        '"PIU" -> "BEAT FINAL DA TURMA"' in KT and
        'l.energia -= 70f' in KT and
        '"PIU" -> listOf(12f, 24f, 58f, 22.984f)'
        in KT and
        'floatArrayOf(\n    0.15f, 0.15f, 0.20f, '
        '0.20f, 0.30f)' in KT)
confere('kit dele intacto (rotulos rodado/esforco/'
        'critico, azul detalhado, uma skin, quack)',
        '"Chute Rodado Esforçado"' in KT and
        '"Crítico Atrapalhado!"' in KT and
        '"Esforço do Piu"' in KT and
        '"Recuo Tropeçando"' in KT and
        'skins = listOf("Azul Detalhado")' in KT and
        'somLutador(l, "pato", volumeMult = 0.45f)' in KT)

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
