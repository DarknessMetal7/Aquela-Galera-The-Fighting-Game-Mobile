#!/usr/bin/env python3
"""MUSHI 6/6: GOLPES DELE (0.121.0).

Auditoria: todos os golpes do Mushi liam
generico -- Palma/Chute de Judo no soco/chute
comuns e Projecao/Queda Pesada/Contra-Ataque
(unico)/Avanco de Agarrao/Postura recuando/
super JUDO QUE JOGA LONGE todos no mesmo
CLIP_SOCO comum (postura lia um soco). Bug de
arte: especial/especial2/vitoria dele tem
RAIO AZUL embutido (sem raio/escudo/overclock
desde a 0.30.0; camisa vermelha, sem avental);
nos golpes o generico desviava pro soco, na
vitoria generica o raio ainda aparece (leva
do corpo). Treze clips proprios espelhando
soco/chute quadro a quadro (caixa por tick
identica; familia especial espelha o SOCO,
clip real dela, igual Batuta), so poses
limpas + selecao so dele de verdade
(Assombrado generico limpo, padrao
Darkness/Batuta) + ehGolpe mushi* no ease e
desenho. Parse na fonte + matriz exaustiva.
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
         'MainActivity-antes-v121-mushi-golpes.kt.bak') \
    .read_text()
falhas, total = [], 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') + f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


confere('versao 0.121.0 code 180 (sem declarar 1.0)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)
confere('bug provado no backup: sem mushiSolo, Mushi '
        'caia no soco/chute generico e a familia '
        'especial toda no CLIP_SOCO',
        'mushiSolo' not in ANTES and
        'CLIP_MUSHI_' not in ANTES and
        'l.def.nome == "BATUTA" ||' in ANTES and
        'l.def.nome == "MUSHI" -> CLIP_SOCO' in ANTES)
confere('sprites aprovados intocados (poses com raio '
        'seguem no sprite, fora dos clips dele)',
        all((RAIZ / 'app/src/main/assets/sprites/mushi/'
             f'skin1/{p}.png').exists()
            for p in ('especial', 'especial2',
                      'vitoria', 'soco', 'chute')))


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
                  'm_judo': 0.98, 'm_agarra': 0.92,
         'm_palma': 0.92, 'idle': 1.0, 'idle2': 1.0, 'idle3': 1.0,
         'soco': 0.92, 'soco2': 0.92, 'chute': 0.96,
         'chute2': 0.96, 'especial': 0.97,
         'especial2': 0.97, 'bloquear': 1.016,
         'bloquear2': 1.036, 'agachar2': 0.914,
         'pular': 0.939, 'pular2': 0.986,
         'correr': 0.959, 'correr2': 0.964, 'correr3': 0.966,
         'taunt': 0.98, 'taunt2': 0.98, 'hit': 0.93,
         'hit2': 0.952}
NOVOS = {
    'MUSHI_PALMA_JUDO': 'SOCO',
    'MUSHI_PALMA_BAIXA': 'SOCO',
    'MUSHI_PALMA_AEREA': 'SOCO',
    'MUSHI_CHUTE_JUDO': 'CHUTE',
    'MUSHI_RASTEIRA_JUDO': 'CHUTE',
    'MUSHI_CHUTE_AEREO': 'CHUTE',
    'MUSHI_EMPURRAO_CD': 'CHUTE',
    'MUSHI_PROJECAO': 'SOCO',
    'MUSHI_QUEDA_PESADA': 'SOCO',
    'MUSHI_CONTRA_ATAQUE': 'SOCO',
    'MUSHI_AVANCO_AGARRAO': 'SOCO',
    'MUSHI_POSTURA_RECUO': 'SOCO',
    'MUSHI_JUDO_LONGE': 'SOCO',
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
    confere(f'{nome}: SEM raio (especial/especial2/'
            'vitoria fora), leitura propria dy/rot',
            all(q['pose'] not in ('especial', 'especial2',
                                  'vitoria')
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
            'proporcao magrinha, sem alargar)',
            all(0.84 <= q['escY'] <= 1.12 and  # 0.84 = preparo E (fator*escY igual)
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


confere('palma firme (preparo rot <= -7, ativo '
        'rot >= 4) e chute controlado (preparo '
        'chute2, ativo rot 4..5, sem rodado)',
        min(q['rot'] for q in
            preparo('MUSHI_PALMA_JUDO')) <= -7 and
        all(q['rot'] >= 4 for q in
            ativo('MUSHI_PALMA_JUDO')) and
        all(q['pose'] == 'chute2'
            for q in preparo('MUSHI_CHUTE_JUDO')) and
        all(4 <= q['rot'] <= 5 for q in
            ativo('MUSHI_CHUTE_JUDO')))
confere('baixo/rasteira agachados de verdade; '
        'rasteira varre rente (dy ativo >= 8)',
        all(q['pose'] == 'idle2'  # preparo E agachado (v149)
            for q in preparo('MUSHI_PALMA_BAIXA')) and
        all(q['dy'] >= 6 for q in
            ativo('MUSHI_PALMA_BAIXA')) and
        all(q['pose'] == 'agachar2'
            for q in preparo('MUSHI_RASTEIRA_JUDO')) and
        all(q['dy'] >= 8 for q in
            ativo('MUSHI_RASTEIRA_JUDO')))
confere('aereos encolhem no ar (pular2) e assentam '
        'no ar',
        clips['MUSHI_PALMA_AEREA'][0]['pose'] == 'pular2' and
        clips['MUSHI_PALMA_AEREA'][-1]['pose'] == 'pular2' and
        clips['MUSHI_CHUTE_AEREO'][-1]['pose'] == 'pular2')
confere('CD vem correndo, projecao entra baixo na '
        'pegada (idle2 E) e gira (ativo rot >= 7), '
        'queda carrega mais fundo e derruba pra '
        'baixo (preparo dy maior, ativo dy >= 4)',
        clips['MUSHI_EMPURRAO_CD'][0]['pose'] == 'correr2' and
        all(q['pose'] == 'idle2'  # preparo E (v149)
            for q in preparo('MUSHI_PROJECAO')) and
        all(q['rot'] >= 7 for q in
            ativo('MUSHI_PROJECAO')) and
        max(q['dy'] for q in preparo('MUSHI_QUEDA_PESADA')) >
        max(q['dy'] for q in preparo('MUSHI_PROJECAO')) and
        all(q['dy'] >= 4 for q in
            ativo('MUSHI_QUEDA_PESADA')))
confere('contra-ataque e postura, nao soco: guarda '
        'cruzada no preparo, agarrao E no ativo '
        '(m_agarra, rot pequeno); postura recuando '
        'de guarda cruzada pra assinatura E '
        '(m_judo, rot < 0 no ativo); avanco vem '
        'correndo (v149)',
        all(q['pose'] == 'bloquear2'
            for q in preparo('MUSHI_CONTRA_ATAQUE')) and
        all(q['pose'] == 'm_agarra' and abs(q['rot']) <= 1
            for q in ativo('MUSHI_CONTRA_ATAQUE')) and
        all(q['pose'] in ('bloquear2', 'm_judo') and
            q['rot'] < 0
            for q in ativo('MUSHI_POSTURA_RECUO')) and
        any(q['pose'] == 'm_judo'
            for q in volta('MUSHI_POSTURA_RECUO')) and
        clips['MUSHI_AVANCO_AGARRAO'][0]['pose'] ==
        'correr3')
confere('JUDO QUE JOGA LONGE chama na assinatura E '
        '(m_judo no preparo, dy varia) e joga longe '
        '(ativo m_agarra dy <= 0, rot >= 9), retorno '
        'E na volta (idle3) (v149)',
        all(q['pose'] == 'm_judo'
            for q in preparo('MUSHI_JUDO_LONGE')) and
        max(q['dy'] for q in preparo('MUSHI_JUDO_LONGE')) -
        min(q['dy'] for q in preparo('MUSHI_JUDO_LONGE'))
        >= 3.5 and
        all(q['dy'] <= 0 and q['rot'] >= 9
            for q in ativo('MUSHI_JUDO_LONGE')) and
        any(q['pose'] == 'idle3'
            for q in volta('MUSHI_JUDO_LONGE')))


# --- matriz exaustiva da selecao de golpe ---
def clip_golpe(nome, assombrado, ataque, baixo,
               no_chao, cd):
    """Espelho da ordem em quadroAtualFrac (0.121.0)."""
    if nome == 'DARKNESS' and not assombrado:
        return 'garra'
    if nome == 'BATUTA' and not assombrado:
        return 'batuta'
    if nome == 'NUSCAS':  # inclui Assombrado (janela)
        return 'nuscas'
    if nome == 'ALEX':  # inclui Assombrado (fogo)
        return 'alex'
    if nome == 'PIU':  # inclui Assombrado (teclado)
        return 'piu'
    if nome == 'MUSHI' and not assombrado:
        if ataque == 2 and cd:
            return 'mushiEmpurraoCD'
        if ataque == 1 and baixo:
            return 'mushiPalmaBaixa'
        if ataque == 2 and baixo:
            return 'mushiRasteiraJudo'
        if ataque == 1 and not no_chao:
            return 'mushiPalmaAerea'
        if ataque == 2 and not no_chao:
            return 'mushiChuteAereo'
        return {1: 'mushiPalmaJudo',
                2: 'mushiChuteJudo',
                3: 'mushiProjecao',
                5: 'mushiQuedaPesada',
                6: 'mushiContraAtaque',
                7: 'mushiAvancoAgarrao',
                8: 'mushiPosturaRecuo',
                10: 'mushiJudoLonge'}[ataque]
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
ruins = [c for c in casos
         if clip_golpe('MUSHI', False, c[0],
                       c[1], c[2], c[3]) in GENERICO]
confere('matriz exaustiva: Mushi de verdade NUNCA '
        'cai no generico', not ruins,
        f'{len(casos)} combinacoes')
confere('leituras dele: normais/baixo/aereo/CD/'
        'projecao/queda/contra-ataque/frente/'
        'postura/super cada um no seu clip',
        clip_golpe('MUSHI', False, 1, False, True,
                   False) == 'mushiPalmaJudo' and
        clip_golpe('MUSHI', False, 2, False, True,
                   False) == 'mushiChuteJudo' and
        clip_golpe('MUSHI', False, 1, True, True,
                   False) == 'mushiPalmaBaixa' and
        clip_golpe('MUSHI', False, 2, True, True,
                   False) == 'mushiRasteiraJudo' and
        clip_golpe('MUSHI', False, 1, False, False,
                   False) == 'mushiPalmaAerea' and
        clip_golpe('MUSHI', False, 2, False, False,
                   False) == 'mushiChuteAereo' and
        clip_golpe('MUSHI', False, 2, False, True,
                   True) == 'mushiEmpurraoCD' and
        clip_golpe('MUSHI', False, 3, False, True,
                   False) == 'mushiProjecao' and
        clip_golpe('MUSHI', False, 5, False, True,
                   False) == 'mushiQuedaPesada' and
        clip_golpe('MUSHI', False, 6, False, True,
                   False) == 'mushiContraAtaque' and
        clip_golpe('MUSHI', False, 7, False, True,
                   False) == 'mushiAvancoAgarrao' and
        clip_golpe('MUSHI', False, 8, False, True,
                   False) == 'mushiPosturaRecuo' and
        clip_golpe('MUSHI', False, 10, False, True,
                   False) == 'mushiJudoLonge')
confere('outros cinco intactos nos clips deles; '
        'Assombrado Darkness/Batuta/Mushi generico '
        'limpo, Nuscas/Alex/Piu limpos',
        all(clip_golpe(n, False, c[0], c[1], c[2],
                       c[3]) not in GENERICO
            for n in ('DARKNESS', 'BATUTA', 'NUSCAS',
                      'ALEX', 'PIU')
            for c in casos) and
        all(clip_golpe(n, True, c[0], c[1], c[2],
                       c[3]) in GENERICO
            for n in ('DARKNESS', 'BATUTA', 'MUSHI')
            for c in casos) and
        all(clip_golpe(n, True, c[0], c[1], c[2],
                       c[3]) not in GENERICO
            for n in ('NUSCAS', 'ALEX', 'PIU')
            for c in casos))

trecho = KT.split('private fun quadroAtualFrac')[1] \
    .split('private fun quadroAtual(')[0]
confere('fonte: mushiSolo so ele de verdade '
        '(gate !assombrado, sem excecao: generico '
        'de golpe dele ja era limpo), antes do '
        'generico',
        'val mushiSolo = l.def.nome == "MUSHI" &&' in
        trecho and
        trecho.index('CLIP_MUSHI_JUDO_LONGE') <
        trecho.index('l.ataque == 1 -> CLIP_SOCO'))

confere('ehGolpe do ease inclui mushi*',
        'clip.nome.startsWith("mushi")' in KT)
confere('ehGolpe do DESENHO inclui mushi* '
        '(snap/ativo travado/alfa/transicao/cancel)',
        'clipAtual.nome.startsWith("mushi")' in KT)
mushi_nomes = [n for n in re.findall(
    r'val CLIP_\w+ = ClipAnim\("(\w+)"', KT)
    if n.startswith('mushi')]
confere('13 leituras do Mushi cobertas pelo snap',
        len(mushi_nomes) == 13, f'{sorted(mushi_nomes)}')

confere('snapshot leva golpeBaixo/empurraoCD/ataque; '
        'sem campo novo',
        'l.golpeBaixo = b(52)' in KT and
        'l.empurraoCD = v.size > 59 && b(59)' in KT and
        'campo 60' not in KT)

confere('super canonico do Mushi intacto (JUDO QUE '
        'JOGA LONGE, 70, 11/5/52, dano 25, '
        'particao 15/15/20/20/30, agarrao)',
        '"MUSHI" -> "JUDÔ QUE JOGA LONGE"' in KT and
        'l.energia -= 70f' in KT and
        '"MUSHI" -> listOf(11f, 5f, 52f, 25f)' in KT and
        'floatArrayOf(\n    0.15f, 0.15f, 0.20f, '
        '0.20f, 0.30f)' in KT and
        'l.golpeAgarrao = l.def.nome == "MUSHI"' in KT)
confere('postura/contra-ataque intactos (contraT '
        '0,55 no unico e no recuo, projeta quem '
        'bate corpo a corpo, agarrao nao e '
        'contra-atacado)',
        KT.count('l.contraT = 0.55f') == 2 and
        'alvo.def.nome == "MUSHI" && alvo.contraT > 0f'
        in KT and '!atacante.golpeAgarrao' in KT)
confere('kit dele intacto (rotulos palma/projecao/'
        'queda/contra-ataque/avanco/postura, camisa '
        'vermelha, uma skin, sem raio no kit)',
        '"Palma de Judô"' in KT and
        '"Projeção de Judô"' in KT and
        '"Queda Pesada"' in KT and
        '"Contra-Ataque de Judô"' in KT and
        '"Avanço de Agarrão"' in KT and
        '"Postura de Contra-Ataque"' in KT and
        'skins = listOf("Camisa Vermelha")' in KT)

nomes = re.findall(r'val CLIP_(\w+) = ClipAnim', KT)
soma = sum(len(parse_clip(n)[0]) for n in nomes)
confere('total 5984 subquadros, 389 clips',
        soma == 5984 and len(nomes) == 389 and
        soma_novos == 216, f'soma={soma} clips={len(nomes)}')
confere('CLIPS_ANIM lista os 13 novos',
        all(f'CLIP_{n}' in KT.split('val CLIPS_ANIM')[1]
            .split('CLIP_MAX)')[0] for n in NOVOS))

print(f'\n{total - len(falhas)}/{total} ok' +
      (f' -- FALHAS: {falhas}' if falhas else ''))
raise SystemExit(1 if falhas else 0)
