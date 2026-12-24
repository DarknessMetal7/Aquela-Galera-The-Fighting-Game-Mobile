#!/usr/bin/env python3
"""ALEX 4/6: CORPO/TRANSICOES/ENTRADA/TAUNT/
VITORIA/MAX DELE (0.112.0).

Golpes ja eram dele (0.111.0), mas o resto
todo -- idle/andar/correr/pular/apanhar/
bloquear/tonto/agachar/cair/levantar,
transicoes curtas (rolamento/esquiva/rec.
aerea/dash tras/virar em cada postura/
descer-subir/dash frente/freada/pre-pulo/
pouso em toda saida/inicio-fim do andar/
entrar-sair da guarda/entrada na corrida)
e entrada/taunt/vitoria/MAX -- ainda lia o
clip generico. Bug real: o generico usa as
poses de CAMISETA BRANCA do sprite aprovado
dele (bloquear2/taunt/taunt2/vitoria/
vitoria2 e ate hit/hit2 do apanhar/tonto/
cair -- a lista da 0.111.0 estava
incompleta) e a cutscene do final desenhava
vitoria2/taunt2 direto pra ele. Quarenta e
quatro clips novos so dele, cada um
espelhando o generico quadro a quadro
(mesmos ticks/dx/escX/smear/ghost/hurt/hit
= caixa por tick identica; pose trocada so
por limpa com altura compensada no escY).
Nome com sufixo Alex (idleAlex...) pra nao
cair no ehGolpe de prefixo alex* (so
golpe). Selecao dele SEM gate de Assombrado
(soloAlex, excecao documentada igual aos
golpes: Assombrado copiando usa os clips
limpos, senao a camiseta branca voltava).
Frase do taunt dele segue pelo nome do clip
(pose taunt e branca). Parse na fonte +
matriz de selecao espelho. Sem Java/Kotlin
local: nao e o APK, nao prova o aparelho.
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


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v131) (pino v130) (pino v129) (pino v128) (pino v126) (pino v125) (pino v124) (pino v123) (pino v122) (pino v121) (pino v119) (pino v118) (pino v117) (pino v116) (pino v115) (pino v114) (pino v113) (pino v112) (pino v132) (sem declarar 1.0)',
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
         'andar': 1.0, 'andar2': 1.0, 'andar3': 1.0,
         'correr': 0.959, 'correr2': 0.964, 'correr3': 0.966,
         'pular': 0.939, 'pular2': 0.986, 'hit': 0.93,
         'hit2': 0.952, 'bloquear': 1.016, 'bloquear2': 1.036,
         'agachar': 0.875, 'agachar2': 0.914, 'cair': 0.484,
         'cair2': 0.766, 'levantar': 0.805, 'taunt': 0.98,
         'taunt2': 0.98, 'vitoria': 1.0, 'vitoria2': 1.0,
         'chute': 0.96, 'chute2': 0.96, 'soco': 0.92,
         'soco2': 0.92}
BANIDAS = ('especial', 'especial2', 'bloquear2', 'taunt',
           'taunt2', 'vitoria', 'vitoria2')  # hit/hit2: apanhar novo v150
NOVOS = {
    'ENTRADA_ALEX': 'TAUNT', 'TAUNT_ALEX': 'TAUNT',
    'VITORIA_ALEX': 'VITORIA', 'MAX_ALEX': 'MAX',
    'IDLE_ALEX': 'IDLE', 'ANDAR_ALEX': 'ANDAR',
    'CORRER_ALEX': 'CORRER', 'PULAR_ALEX': 'PULAR',
    'APANHAR_ALEX': 'APANHAR',
    'APANHAR_AEREO_ALEX': 'APANHAR_AEREO',
    'TONTO_ALEX': 'TONTO', 'BLOQUEAR_ALEX': 'BLOQUEAR',
    'BLOQUEAR_AGACHADO_ALEX': 'BLOQUEAR_AGACHADO',
    'AGACHAR_ALEX': 'AGACHAR', 'CAIR_ALEX': 'CAIR',
    'LEVANTAR_ALEX': 'LEVANTAR',
    'ROLAMENTO_ALEX': 'ROLAMENTO',
    'ESQUIVA_ALEX': 'ESQUIVA',
    'REC_AEREA_ALEX': 'REC_AEREA',
    'DASH_TRAS_ALEX': 'DASH_TRAS',
    'VIRAR_ALEX': 'VIRAR',
    'VIRAR_AGACHADO_ALEX': 'VIRAR_AGACHADO',
    'VIRAR_DEFESA_ALEX': 'VIRAR_DEFESA',
    'VIRAR_CORRIDA_ALEX': 'VIRAR_CORRIDA',
    'DESCER_ALEX': 'DESCER', 'SUBIR_ALEX': 'SUBIR',
    'DESCER_DEFESA_ALEX': 'DESCER_DEFESA',
    'SUBIR_DEFESA_ALEX': 'SUBIR_DEFESA',
    'DASH_FRENTE_ALEX': 'DASH_FRENTE',
    'FREDA_ALEX': 'FREDA', 'PRE_PULO_ALEX': 'PRE_PULO',
    'POUSO_ALEX': 'POUSO',
    'POUSO_CORRIDA_ALEX': 'POUSO_CORRIDA',
    'POUSO_ANDAR_ALEX': 'POUSO_ANDAR',
    'POUSO_AGACHADO_ALEX': 'POUSO_AGACHADO',
    'ANDAR_INICIO_ALEX': 'ANDAR_INICIO',
    'ANDAR_FIM_ALEX': 'ANDAR_FIM',
    'ENTRAR_GUARDA_ALEX': 'ENTRAR_GUARDA',
    'SAIR_GUARDA_ALEX': 'SAIR_GUARDA',
    'SAIR_GUARDA_PASSO_ALEX': 'SAIR_GUARDA_PASSO',
    'ENTRAR_GUARDA_AGACHADO_ALEX': 'ENTRAR_GUARDA_AGACHADO',
    'SAIR_GUARDA_AGACHADO_ALEX': 'SAIR_GUARDA_AGACHADO',
    'CORRIDA_INICIO_ALEX': 'CORRIDA_INICIO',
    'CORRIDA_INICIO_PARADO_ALEX': 'CORRIDA_INICIO_PARADO'}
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
    confere(f'{nome}: SEM punho de fogo nem camiseta '
            'branca (especial/especial2/bloquear2/'
            'taunt/taunt2/vitoria/vitoria2/hit/hit2 '
            'fora), leitura propria',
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
            max(sn) <= max(sb) + 0.04,  # pino v150: bbox da pose
            f'maxNovo={max(sn):.3f} maxBase={max(sb):.3f}')
    confere(f'{nome}: rot/escY contidos (sem tombar '
            'nem esticar rosto, proporcao magrinha)',
            all(abs(a['rot'] - b['rot']) <= 6.0 and
                0.70 <= a['escY'] <= 1.12 and  # pino v145/v150
                a['pose'] in FATOR
                for a, b in zip(clip, base)))

# leituras distintas entre si (mesmo tamanho)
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


# assinaturas de leitura dele
confere('entrada some (a_sumico), aponta poser e '
        'assenta idle; taunt aponta e fecha idle '
        '(assinatura D, pino v145/v150)',
        clips['ENTRADA_ALEX'][0]['pose'] == 'a_sumico' and
        any(q['pose'] == 'a_aponta'
            for q in clips['ENTRADA_ALEX']) and
        clips['ENTRADA_ALEX'][-1]['pose'] == 'idle' and
        any(q['pose'] == 'a_aponta'
            for q in clips['TAUNT_ALEX']) and
        clips['TAUNT_ALEX'][-1]['pose'] == 'idle')
confere('vitoria some e fecha apontando; MAX '
        'prepara, some e corta (assinatura D)',
        any(q['pose'] == 'a_sumico'
            for q in clips['VITORIA_ALEX']) and
        clips['VITORIA_ALEX'][-1]['pose'] == 'a_aponta' and
        clips['MAX_ALEX'][0]['pose'] == 'idle2' and
        any(q['pose'] == 'a_corte' for q in clips['MAX_ALEX']))
confere('idle dele: guarda BAIXA (dy medio maior '
        'que o generico) e inclinada pra frente '
        '(rot medio maior)',
        medio('IDLE_ALEX', 'dy') > medio_base('IDLE', 'dy') and
        medio('IDLE_ALEX', 'rot') >
        medio_base('IDLE', 'rot'))
confere('correr/dash frente baixos inclinados '
        '(dy e rot medios maiores); dash tras '
        'joga pra tras (rot medio menor)',
        medio('CORRER_ALEX', 'dy') >
        medio_base('CORRER', 'dy') and
        medio('DASH_FRENTE_ALEX', 'rot') >
        medio('DASH_TRAS_ALEX', 'rot') and
        medio('DASH_TRAS_ALEX', 'rot') <
        medio_base('DASH_TRAS', 'rot'))
confere('apanhar dele: recoil dramatico pra tras '
        '(rot medio menor; hit/hit2 agora sao o '
        'apanhar novo v150, sem camiseta branca)',
        medio('APANHAR_ALEX', 'rot') <
        medio_base('APANHAR', 'rot') and
        all(q['pose'] not in ('especial', 'especial2',
                              'bloquear2')
            for q in clips['APANHAR_ALEX'] +
            clips['TONTO_ALEX'] + clips['CAIR_ALEX']))
tonto = clips['TONTO_ALEX']
tonto_b, _ = parse_clip('TONTO')
confere('tonto dele: cambaleio dramatico MAIOR '
        'que o generico (amplitude de rot)',
        (max(q['rot'] for q in tonto) -
         min(q['rot'] for q in tonto)) >
        (max(q['rot'] for q in tonto_b) -
         min(q['rot'] for q in tonto_b)))
confere('pouso/pre-pulo comprimindo (escY medio '
        'MENOR que o generico, contrario do '
        'elastico do Nuscas)',
        medio('POUSO_ALEX', 'escY') <
        medio_base('POUSO', 'escY') and
        medio('PRE_PULO_ALEX', 'escY') <
        medio_base('PRE_PULO', 'escY'))
confere('guarda dele so na bloquear limpa '
        '(bloquear2 branca fora de bloquear/'
        'virarDefesa/entrar-sair da guarda)',
        all(q['pose'] != 'bloquear2'
            for nome in ('BLOQUEAR_ALEX',
                         'VIRAR_DEFESA_ALEX',
                         'ENTRAR_GUARDA_ALEX',
                         'SAIR_GUARDA_ALEX',
                         'DESCER_DEFESA_ALEX',
                         'SUBIR_DEFESA_ALEX')
            for q in clips[nome]) and
        any(q['pose'] == 'bloquear'
            for q in clips['BLOQUEAR_ALEX']))
confere('frase do taunt dele segue pelo clip '
        'tauntAlex no soco apontado (pose taunt '
        'branca fora)',
        'clipAtual.nome == "tauntAlex" || clipAtual.nome == "tauntPiu" &&\n'
        '                    pose == "soco"' in KT and
        'Eu já venci um dragão, juro! '
        'Podem concordar!' in KT)
confere('cutscene do final: Alex campeao de '
        'chute2/soco2 e Alex na turma sem '
        'taunt2/vitoria2 brancas',
        '.nome == "ALEX")\n'
        '                        if (t % 1.8f < 1.15f) '
        '"chute2"' in KT and
        KT.count('nome == "ALEX") "soco2"') >= 1 and
        KT.count('.nome == "ALEX") "idle3"') >= 1)

# --- selecao: soloAlex sem gate de Assombrado ---
confere('selecao: soloAlex = ALEX sem gate de '
        'Assombrado (excecao documentada)',
        'val soloAlex = l.def.nome == "ALEX"\n' in KT)
for var in NOVOS:
    confere(f'selecao CLIP_{var} ligada (def+lista+uso)',
            KT.count(f'CLIP_{var}') >= 3,
            f'ocorrencias={KT.count("CLIP_" + var)}')
confere('ramos when dele (apanhar/bloquear/'
        'corrida) sem orfanar Darkness/Batuta/'
        'Nuscas',
        '!l.noChao() && soloAlex ->' in KT and
        KT.count('l.agachado && soloAlex ->') == 2 and
        KT.count('soloAlex -> CLIP_APANHAR_ALEX') == 1 and
        KT.count('soloAlex -> CLIP_BLOQUEAR_ALEX') == 2 and
        KT.count('soloAlex -> CLIP_CORRIDA_INICIO_ALEX')
        == 1 and
        'l.animCorridaInicioTipo == 2 && soloAlex ->'
        in KT)


def clip_espelho(nome, assombrado, estado):
    """Espelho da selecao nova (estados da 0.112.0)."""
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
        return estado + 'Piu'  # 0.117.0 corpo dele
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
    casos.append((('PIU', False, estado),
                  estado + 'Piu'))
    casos.append((('PIU', True, estado),
                  estado + 'Piu'))
    casos.append((('MUSHI', False, estado), estado))
confere(f'matriz de selecao ({len(casos)} casos: '
        'Alex e Assombrado copiando nos limpos '
        'dele, Darkness/Batuta/Nuscas deles, '
        'Piu dele (0.117.0), Mushi generico)',
        all(clip_espelho(*c) == esp for c, esp in casos),
        f'{sum(clip_espelho(*c) == e for c, e in casos)}'
        f'/{len(casos)}')

# --- grupos ease/caixa/desenho: irmao em todo grupo ---
resto = KT.split('\nval CLIPS_ANIM', 1)[1]
sem_irmao = []
for estado in ESTADOS:
    d = resto.count(f'"{estado}Darkness"')
    a = resto.count(f'"{estado}Alex"')
    if a < d:
        sem_irmao.append((estado, d, a))
confere('todo grupo do Darkness tem o irmao Alex '
        '(ease/alfa/snap/transicao/caixa-visual)',
        not sem_irmao, f'{sem_irmao}')
confere('corpo dele NAO cai no ehGolpe de prefixo '
        'alex* (sufixo, nao prefixo)',
        all(not nome.startswith('alex')
            for nome in (e + 'Alex' for e in ESTADOS)) and
        'clip.nome.startsWith("alex")' in KT and
        'clipAtual.nome.startsWith("alex")' in KT)
alex_golpes = [n for n in re.findall(
    r'val CLIP_\w+ = ClipAnim\("(\w+)"', KT)
    if n.startswith('alex')]
confere('golpes alex* seguem 13 (snap so neles)',
        len(alex_golpes) == 13, f'{sorted(alex_golpes)}')

# --- canonicos/intocaveis ---
confere('super canonico intacto; sem campo novo de '
        'snapshot',
        '"ALEX" -> "CORTE PELAS COSTAS"' in KT and
        'l.energia -= 70f' in KT and
        'campo 60' not in KT)
confere('Darkness penultimo + Assombrado chefao '
        'intactos (DARKNESS_IDX); bandana azul, '
        'uma skin',
        'val DARKNESS_IDX' in KT and
        'skins = listOf("Bandana Azul")' in KT)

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
