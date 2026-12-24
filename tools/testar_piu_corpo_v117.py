#!/usr/bin/env python3
"""PIU 5/6: CORPO/TRANSICOES/ENTRADA/TAUNT/
VITORIA/MAX DELE (0.117.0).

Golpes ja eram dele (0.116.0), mas o resto
todo -- idle/andar/correr/pular/apanhar/
bloquear/tonto/agachar/cair/levantar,
transicoes curtas (rolamento/esquiva/rec.
aerea/dash tras/virar em cada postura/
descer-subir/dash frente/freada/pre-pulo/
pouso em toda saida/inicio-fim do andar/
entrar-sair da guarda/entrada na corrida)
e entrada/taunt/vitoria/MAX -- ainda lia o
clip generico. Auditoria visual das 30 poses
dele: SO especial/especial2 (teclado/
instrumento e notas) e chute2 (notas soltas)
sao proibidas; taunt/taunt2/vitoria/vitoria2/
hit/hit2/bloquear/bloquear2 e todas as
outras sao limpas, e a cutscene do final ja
usava so poses limpas pra ele. Quarenta e
quatro clips novos so dele, cada um
espelhando o generico quadro a quadro
(mesmos ticks/dx/escX/smear/ghost/hurt/hit
= caixa por tick identica; pose trocada so
por limpa com altura compensada no escY).
Nome com sufixo Piu (idlePiu...) pra nao
cair no ehGolpe de prefixo piu* (so golpe).
Selecao dele SEM gate de Assombrado
(soloPiu, excecao documentada igual aos
golpes e a Nuscas/Alex: Assombrado copiando
usa os clips limpos). Frase do taunt dele
segue pela pose taunt limpa. Parse na fonte
+ matriz de selecao espelho. Sem Java/Kotlin
local: nao e o APK, nao prova o aparelho.
"""
import itertools
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
ANTES = (RAIZ / 'tools/'
         'MainActivity-antes-v117-piu-corpo.kt.bak') \
    .read_text()
falhas, total = [], 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') + f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v131) (pino v130) (pino v129) (pino v128) (pino v126) (pino v125) (pino v124) (pino v123) (pino v122) (pino v121) (pino v119) (pino v118) (pino v117) (pino v132) (sem declarar 1.0)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)
confere('bug provado no backup: sem soloPiu, corpo '
        'dele caia no generico (idle/taunt/vitoria)',
        'soloPiu' not in ANTES and
        'CLIP_IDLE_PIU' not in ANTES and
        'else if (soloAlex) CLIP_IDLE_ALEX else '
        'CLIP_IDLE' in ANTES)
confere('sprites do Piu (48 poses: opcao C + corpo v150; '
        'teclado/notas fora do sprite e dos clips)',
        len(list((RAIZ / 'app/src/main/assets/sprites/'
                  'piu/skin1').glob('*.png'))) == 48)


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
         'andar': 1.0, 'andar2': 1.0, 'andar3': 1.0,
         'correr': 0.959, 'correr2': 0.964, 'correr3': 0.966,
         'pular': 0.939, 'pular2': 0.986, 'hit': 0.93,
         'hit2': 0.952, 'bloquear': 1.016, 'bloquear2': 1.036,
         'agachar': 0.875, 'agachar2': 0.914, 'cair': 0.484,
         'cair2': 0.766, 'levantar': 0.805, 'taunt': 0.98,
         'taunt2': 0.98, 'p_aponta': 0.98,
         'p_soco': 0.92, 'p_rastro': 0.92, 'vitoria': 1.0, 'vitoria2': 1.0,
         'chute': 0.96, 'chute2': 0.96, 'soco': 0.92,
         'soco2': 0.92}
BANIDAS = ('especial', 'especial2', 'chute2')
NOVOS = {
    'ENTRADA_PIU': 'TAUNT', 'TAUNT_PIU': 'TAUNT',
    'VITORIA_PIU': 'VITORIA', 'MAX_PIU': 'MAX',
    'IDLE_PIU': 'IDLE', 'ANDAR_PIU': 'ANDAR',
    'CORRER_PIU': 'CORRER', 'PULAR_PIU': 'PULAR',
    'APANHAR_PIU': 'APANHAR',
    'APANHAR_AEREO_PIU': 'APANHAR_AEREO',
    'TONTO_PIU': 'TONTO', 'BLOQUEAR_PIU': 'BLOQUEAR',
    'BLOQUEAR_AGACHADO_PIU': 'BLOQUEAR_AGACHADO',
    'AGACHAR_PIU': 'AGACHAR', 'CAIR_PIU': 'CAIR',
    'LEVANTAR_PIU': 'LEVANTAR',
    'ROLAMENTO_PIU': 'ROLAMENTO',
    'ESQUIVA_PIU': 'ESQUIVA',
    'REC_AEREA_PIU': 'REC_AEREA',
    'DASH_TRAS_PIU': 'DASH_TRAS',
    'VIRAR_PIU': 'VIRAR',
    'VIRAR_AGACHADO_PIU': 'VIRAR_AGACHADO',
    'VIRAR_DEFESA_PIU': 'VIRAR_DEFESA',
    'VIRAR_CORRIDA_PIU': 'VIRAR_CORRIDA',
    'DESCER_PIU': 'DESCER', 'SUBIR_PIU': 'SUBIR',
    'DESCER_DEFESA_PIU': 'DESCER_DEFESA',
    'SUBIR_DEFESA_PIU': 'SUBIR_DEFESA',
    'DASH_FRENTE_PIU': 'DASH_FRENTE',
    'FREDA_PIU': 'FREDA', 'PRE_PULO_PIU': 'PRE_PULO',
    'POUSO_PIU': 'POUSO',
    'POUSO_CORRIDA_PIU': 'POUSO_CORRIDA',
    'POUSO_ANDAR_PIU': 'POUSO_ANDAR',
    'POUSO_AGACHADO_PIU': 'POUSO_AGACHADO',
    'ANDAR_INICIO_PIU': 'ANDAR_INICIO',
    'ANDAR_FIM_PIU': 'ANDAR_FIM',
    'ENTRAR_GUARDA_PIU': 'ENTRAR_GUARDA',
    'SAIR_GUARDA_PIU': 'SAIR_GUARDA',
    'SAIR_GUARDA_PASSO_PIU': 'SAIR_GUARDA_PASSO',
    'ENTRAR_GUARDA_AGACHADO_PIU': 'ENTRAR_GUARDA_AGACHADO',
    'SAIR_GUARDA_AGACHADO_PIU': 'SAIR_GUARDA_AGACHADO',
    'CORRIDA_INICIO_PIU': 'CORRIDA_INICIO',
    'CORRIDA_INICIO_PARADO_PIU': 'CORRIDA_INICIO_PARADO'}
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
    confere(f'{nome}: SEM teclado/instrumento nem nota '
            'solta (especial/especial2/chute2 fora), '
            'leitura propria',
            all(q['pose'] not in BANIDAS for q in clip) and
            any(a['pose'] != b['pose'] or
                abs(a['rot'] - b['rot']) > 0.5 or
                abs(a['dy'] - b['dy']) > 0.5
                for a, b in zip(clip, base)))

    def saltos(c):
        alt = [FATOR[q['pose']] * q['escY'] for q in c]
        return [abs(alt[i] - alt[i + 1])
                for i in range(len(c) - 1)]
    sn, sb = saltos(clip), saltos(base)
    confere(f'{nome}: altura desenhada sem salto novo',
            max(sn) <= max(sb) + 0.05,  # pino v150: bbox da pose
            f'maxNovo={max(sn):.3f} maxBase={max(sb):.3f}')
    confere(f'{nome}: rot/escY contidos (sem tombar '
            'nem esticar rosto, proporcao magrinha)',
            all(abs(a['rot'] - b['rot']) <= 6.0 and
                0.70 <= a['escY'] <= 1.10 and
                a['pose'] in FATOR
                for a, b in zip(clip, base)))

iguais = []
for a, b in itertools.combinations(NOVOS, 2):
    ca, cb = clips[a], clips[b]
    if len(ca) == len(cb) and all(
            x['pose'] == y['pose'] and
            abs(x['dy'] - y['dy']) <= 0.4 and
            abs(x['rot'] - y['rot']) <= 0.4
            for x, y in zip(ca, cb)):
        iguais.append((a, b))
confere('44 leituras distintas entre si', not iguais,
        f'{iguais}')


def medio(nome, chave):
    c = clips[nome]
    return sum(q[chave] for q in c) / len(c)


def medio_base(nome, chave):
    c, _ = parse_clip(nome)
    return sum(q[chave] for q in c) / len(c)


def amplitude(nome, chave):
    c = clips[nome]
    return max(q[chave] for q in c) - min(q[chave] for q in c)


def amplitude_base(nome, chave):
    c, _ = parse_clip(nome)
    return max(q[chave] for q in c) - min(q[chave] for q in c)


# assinaturas de leitura dele
confere('entrada C: correndo (correr2), prepara '
        'idle2, aponta a rima no p_aponta e assenta '
        'idle; taunt aponta no p_aponta '
        '(frase/quack) e fecha idle',
        clips['ENTRADA_PIU'][0]['pose'] == 'correr2' and
        any(q['pose'] == 'idle2'
            for q in clips['ENTRADA_PIU']) and
        any(q['pose'] == 'p_aponta'
            for q in clips['ENTRADA_PIU']) and
        clips['ENTRADA_PIU'][-1]['pose'] == 'idle' and
        any(q['pose'] == 'p_aponta'
            for q in clips['TAUNT_PIU']) and
        clips['TAUNT_PIU'][-1]['pose'] == 'idle')
confere('vitoria C: prepara agachado (idle2), '
        'aponta a rima (p_aponta) e fecha apontando; '
        'MAX carrega idle2, rima no p_aponta e '
        'explode p_rastro sem pose taunt',
        clips['VITORIA_PIU'][0]['pose'] == 'idle2' and
        any(q['pose'] == 'p_aponta'
            for q in clips['VITORIA_PIU']) and
        clips['VITORIA_PIU'][-1]['pose'] == 'p_aponta' and
        clips['MAX_PIU'][0]['pose'] == 'idle2' and
        any(q['pose'] == 'p_rastro'
            for q in clips['MAX_PIU']) and
        all(q['pose'] != 'taunt'
            for q in clips['MAX_PIU']))
confere('idle dele: bounce no beat (dy medio MENOR '
        'que o generico = mais alto/saltitante, '
        'amplitude de dy MAIOR)',
        medio('IDLE_PIU', 'dy') < medio_base('IDLE', 'dy') and
        amplitude('IDLE_PIU', 'dy') >
        amplitude_base('IDLE', 'dy'))
confere('andar/correr/dash frente saltitantes '
        '(dy medio menor que o generico); dash '
        'tras tropecando (amplitude de rot maior)',
        medio('ANDAR_PIU', 'dy') <
        medio_base('ANDAR', 'dy') and
        medio('CORRER_PIU', 'dy') <
        medio_base('CORRER', 'dy') and
        medio('DASH_FRENTE_PIU', 'dy') <
        medio_base('DASH_FRENTE', 'dy') and
        amplitude('DASH_TRAS_PIU', 'rot') >
        amplitude_base('DASH_TRAS', 'rot'))
confere('apanhar dele: recoil tropecando pra tras '
        '(rot medio menor que o generico)',
        medio('APANHAR_PIU', 'rot') <
        medio_base('APANHAR', 'rot'))
tonto = clips['TONTO_PIU']
tonto_b, _ = parse_clip('TONTO')
confere('tonto dele: cambaleio bobo MAIOR que o '
        'generico (amplitude de rot)',
        (max(q['rot'] for q in tonto) -
         min(q['rot'] for q in tonto)) >
        (max(q['rot'] for q in tonto_b) -
         min(q['rot'] for q in tonto_b)))
confere('pouso/pre-pulo elasticos (escY medio '
        'MAIOR que o generico, quicando de volta; '
        'contrario do comprimido do Alex)',
        medio('POUSO_PIU', 'escY') >
        medio_base('POUSO', 'escY') and
        medio('PRE_PULO_PIU', 'escY') >
        medio_base('PRE_PULO', 'escY'))
confere('guarda dele quicando no beat (amplitude '
        'de dy maior) so nas poses limpas '
        'bloquear/bloquear2',
        amplitude('BLOQUEAR_PIU', 'dy') >
        amplitude_base('BLOQUEAR', 'dy') and
        all(q['pose'] in ('bloquear', 'bloquear2')
            for q in clips['BLOQUEAR_PIU']))
confere('frase do taunt dele segue pela pose taunt '
        'limpa (Qua-qua!...)',
        'pose == "taunt"' in KT and
        '"Qua-qua! Tô me esforçando, calma!"' in KT)
confere('cutscene do final sem teclado/nota pra '
        'ele: campeao vitoria/vitoria2, turma '
        'taunt2/idle/andar (nenhum especial/'
        'especial2/chute2 desenhado direto)',
        'else if (t % 1.8f < 1.15f)\n'
        '                    "vitoria" else "vitoria2"'
        in KT and
        '"especial"' not in KT.split(
            'desenharCutsceneFinal')[1].split(
            'desenharEnding')[0] and
        '"chute2"' not in KT.split(
            'desenharCutsceneFinal')[1].split(
            'desenharEnding')[0].replace(
            '"ALEX")\n                        '
            'if (t % 1.8f < 1.15f) "chute2"', ''))

# --- selecao: soloPiu sem gate de Assombrado ---
confere('selecao: soloPiu = PIU sem gate de '
        'Assombrado (excecao documentada)',
        'val soloPiu = l.def.nome == "PIU"\n' in KT)
for var in NOVOS:
    confere(f'selecao CLIP_{var} ligada (def+lista+uso)',
            KT.count(f'CLIP_{var}') >= 3,
            f'ocorrencias={KT.count("CLIP_" + var)}')
confere('ramos when dele (apanhar/bloquear/'
        'corrida) sem orfanar Darkness/Batuta/'
        'Nuscas/Alex',
        '!l.noChao() && soloPiu ->' in KT and
        KT.count('l.agachado && soloPiu ->') == 2 and
        KT.count('soloPiu -> CLIP_APANHAR_PIU') == 1 and
        KT.count('soloPiu -> CLIP_BLOQUEAR_PIU') == 2 and
        KT.count('soloPiu -> CLIP_CORRIDA_INICIO_PIU')
        == 1 and
        'l.animCorridaInicioTipo == 2 && soloPiu ->'
        in KT)


def clip_espelho(nome, assombrado, estado):
    """Espelho da selecao nova (estados da 0.117.0)."""
    if nome == 'DARKNESS' and not assombrado:
        return estado + 'Darkness'
    if nome == 'BATUTA' and not assombrado:
        return estado + 'Batuta'
    if nome == 'NUSCAS' and estado == 'vitoria':
        return 'vitoriaNuscas'  # excecao: janela fora
    if nome == 'NUSCAS' and not assombrado:
        return estado + 'Nuscas'
    if nome == 'ALEX':
        return estado + 'Alex'  # excecao: branca fora
    if nome == 'PIU':
        return estado + 'Piu'  # excecao: limpos dele
    return estado


ESTADOS = ['entrada', 'taunt', 'vitoria', 'max', 'idle',
           'andar', 'correr', 'pular', 'apanhar',
           'apanharAereo', 'tonto', 'bloquear',
           'bloquearAgachado', 'agachar', 'cair',
           'levantar', 'rolamento', 'esquiva', 'recAerea',
           'dashTras', 'virar', 'virarAgachado',
           'virarDefesa', 'virarCorrida', 'descer', 'subir',
           'descerDefesa', 'subirDefesa', 'dashFrente',
           'freada', 'prePulo', 'pouso', 'pousoCorrida',
           'pousoAndar', 'pousoAgachado', 'andarInicio',
           'andarFim', 'entrarGuarda', 'sairGuarda',
           'sairGuardaPasso', 'entrarGuardaAgachado',
           'sairGuardaAgachado', 'corridaInicio',
           'corridaInicioParado']
casos = []
for estado in ESTADOS:
    casos.append((('PIU', False, estado),
                  estado + 'Piu'))
    casos.append((('PIU', True, estado),
                  estado + 'Piu'))
    casos.append((('ALEX', False, estado),
                  estado + 'Alex'))
    casos.append((('ALEX', True, estado),
                  estado + 'Alex'))
    casos.append((('NUSCAS', False, estado),
                  estado + 'Nuscas'))
    casos.append((('NUSCAS', True, estado),
                  'vitoriaNuscas' if estado == 'vitoria'
                  else estado))
    casos.append((('BATUTA', False, estado),
                  estado + 'Batuta'))
    casos.append((('BATUTA', True, estado), estado))
    casos.append((('DARKNESS', False, estado),
                  estado + 'Darkness'))
    casos.append((('DARKNESS', True, estado), estado))
    casos.append((('MUSHI', False, estado), estado))
confere(f'matriz de selecao ({len(casos)} casos: '
        'Piu e Assombrado copiando nos limpos '
        'dele, Darkness/Batuta/Nuscas/Alex deles, '
        'Mushi generico)',
        all(clip_espelho(*c) == esp for c, esp in casos),
        f'{sum(clip_espelho(*c) == e for c, e in casos)}'
        f'/{len(casos)}')

# --- grupos ease/caixa/desenho: irmao em todo grupo ---
resto = KT.split('\nval CLIPS_ANIM', 1)[1]
sem_irmao = []
for estado in ESTADOS:
    d = resto.count(f'"{estado}Darkness"')
    # 0.126.0 sino de lua extra no som de
    # entrada/vitoria dele nao e grupo de clip
    if estado in ('entrada', 'vitoria'):
        d -= 1
    p = resto.count(f'"{estado}Piu"')
    if p < d:
        sem_irmao.append((estado, d, p))
confere('todo grupo do Darkness tem o irmao Piu '
        '(ease/alfa/snap/transicao/caixa-visual/'
        'reacao/virar-espelho/giro)',
        not sem_irmao, f'{sem_irmao}')
confere('virar dele espelha na 1a metade e '
        'rolamento/esquiva giram pelo dir certo',
        '"virarPiu"' in KT.split(
            'clipAtual.nome in setOf("virar"')[1]
        .split('idxQuadro')[0] and
        '"rolamentoAlex", "rolamentoPiu", "rolamentoMushi" -> '
        'l.rolamentoDir' in KT and
        '"esquivaAlex", "esquivaPiu", "esquivaMushi" -> l.evasaoDir'
        in KT)
confere('corpo dele NAO cai no ehGolpe de prefixo '
        'piu* (sufixo, nao prefixo)',
        all(not nome.startswith('piu')
            for nome in (e + 'Piu' for e in ESTADOS)) and
        'clip.nome.startsWith("piu")' in KT and
        'clipAtual.nome.startsWith("piu")' in KT)
piu_golpes = [n for n in re.findall(
    r'val CLIP_\w+ = ClipAnim\("(\w+)"', KT)
    if n.startswith('piu')]
confere('golpes piu* seguem 13 (snap so neles)',
        len(piu_golpes) == 13, f'{sorted(piu_golpes)}')

# --- canonicos/intocaveis ---
confere('super canonico intacto (BEAT FINAL DA '
        'TURMA, 70, particao); sem campo novo de '
        'snapshot',
        '"PIU" -> "BEAT FINAL DA TURMA"' in KT and
        'l.energia -= 70f' in KT and
        'floatArrayOf(\n    0.15f, 0.15f, 0.20f, '
        '0.20f, 0.30f)' in KT and
        'campo 60' not in KT)
confere('Darkness penultimo + Assombrado chefao '
        'intactos (DARKNESS_IDX); azul detalhado, '
        'uma skin, quack',
        'val DARKNESS_IDX' in KT and
        'skins = listOf("Azul Detalhado")' in KT and
        'somLutador(l, "pato", volumeMult = 0.45f)' in KT)

# --- total / lista ---
nomes = re.findall(r'val CLIP_(\w+) = ClipAnim', KT)
soma = sum(len(parse_clip(n)[0]) for n in nomes)
confere('total 5984 subquadros, 389 clips',
        soma == 5984 and len(nomes) == 389 and
        soma_novos == 646,
        f'soma={soma} clips={len(nomes)} novos={soma_novos}')
confere('CLIPS_ANIM lista os 44 novos',
        all(f'CLIP_{n}' in KT.split('val CLIPS_ANIM')[1]
            .split('CLIP_MAX)')[0] for n in NOVOS))

print(f'\n{total - len(falhas)}/{total} ok' +
      (f' -- FALHAS: {falhas}' if falhas else ''))
raise SystemExit(1 if falhas else 0)
