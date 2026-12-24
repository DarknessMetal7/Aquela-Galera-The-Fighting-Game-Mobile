#!/usr/bin/env python3
"""MUSHI 6/6: CORPO/TRANSICOES/ENTRADA/TAUNT/
VITORIA/MAX DELE (0.122.0).

Golpes ja eram dele (0.121.0), mas o resto
todo -- idle/andar/correr/pular/apanhar/
bloquear/tonto/agachar/cair/levantar,
transicoes curtas e entrada/taunt/vitoria/
MAX -- ainda lia o clip generico, e a
VITORIA generica mostrava a pose vitoria com
RAIO AZUL embutido (sem raio/escudo/overclock
desde a 0.30.0; camisa vermelha, sem avental
de tatuador). Auditoria visual das 30 poses:
SO especial/especial2/vitoria tem raio;
taunt/taunt2/hit/hit2/bloquear/bloquear2/
vitoria2 sao limpas. Bug escondido: cutscene
do final, campeao Mushi comemorava na pose
vitoria (raio) na cena 1. Quarenta e quatro
clips novos so dele, cada um espelhando o
generico quadro a quadro (mesmos ticks/dx/
escX/smear/ghost/hurt/hit = caixa por tick
identica; pose trocada so por limpa com
altura compensada no escY). Nome com sufixo
Mushi (idleMushi...) pra nao cair no ehGolpe
de prefixo mushi* (so golpe). Selecao so dele
de verdade (soloMushi com gate !assombrado,
padrao Darkness/Batuta) com UMA excecao
documentada igual a do Nuscas: a vitoria dele
vale pro Assombrado copiando, senao o raio
voltava pelo generico. Frase do taunt dele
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
         'MainActivity-antes-v122-mushi-corpo.kt.bak') \
    .read_text()
falhas, total = [], 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') + f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v131) (pino v130) (pino v129) (pino v128) (pino v126) (pino v125) (pino v124) (pino v123) (pino v122) (pino v132) (sem declarar 1.0)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)
confere('bug provado no backup: sem soloMushi, corpo '
        'dele caia no generico e a vitoria generica '
        'usava a pose vitoria do raio',
        'soloMushi' not in ANTES and
        'CLIP_IDLE_MUSHI' not in ANTES and
        'else if (soloPiu) CLIP_IDLE_PIU else '
        'CLIP_IDLE' in ANTES and
        'QuadroAnim("vitoria", 1' in ANTES)
confere('sprites do desenho E (48 poses: 33 + 15 '
        'do corpo v150; raio azul fora de tudo)',
        len(list((RAIZ / 'app/src/main/assets/sprites/'
                  'mushi/skin1').glob('*.png'))) == 48)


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
            r'hurt = (HURT_\w+(?:\.copy\([^)]*\)?)'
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
         'andar': 1.0, 'andar2': 1.0, 'andar3': 1.0,
         'correr': 0.959, 'correr2': 0.964, 'correr3': 0.966,
         'pular': 0.939, 'pular2': 0.986, 'hit': 0.93,
         'hit2': 0.952, 'bloquear': 1.016, 'bloquear2': 1.036,
         'agachar': 0.875, 'agachar2': 0.914, 'cair': 0.484,
         'cair2': 0.766, 'levantar': 0.805, 'taunt': 0.98,
         'taunt2': 0.98, 'vitoria': 1.0, 'vitoria2': 1.0,
         'chute': 0.96, 'chute2': 0.96, 'soco': 0.92,
         'soco2': 0.92}
BANIDAS = ('especial', 'especial2', 'vitoria')
NOVOS = {
    'ENTRADA_MUSHI': 'TAUNT', 'TAUNT_MUSHI': 'TAUNT',
    'VITORIA_MUSHI': 'VITORIA', 'MAX_MUSHI': 'MAX',
    'IDLE_MUSHI': 'IDLE', 'ANDAR_MUSHI': 'ANDAR',
    'CORRER_MUSHI': 'CORRER', 'PULAR_MUSHI': 'PULAR',
    'APANHAR_MUSHI': 'APANHAR',
    'APANHAR_AEREO_MUSHI': 'APANHAR_AEREO',
    'TONTO_MUSHI': 'TONTO', 'BLOQUEAR_MUSHI': 'BLOQUEAR',
    'BLOQUEAR_AGACHADO_MUSHI': 'BLOQUEAR_AGACHADO',
    'AGACHAR_MUSHI': 'AGACHAR', 'CAIR_MUSHI': 'CAIR',
    'LEVANTAR_MUSHI': 'LEVANTAR',
    'ROLAMENTO_MUSHI': 'ROLAMENTO',
    'ESQUIVA_MUSHI': 'ESQUIVA',
    'REC_AEREA_MUSHI': 'REC_AEREA',
    'DASH_TRAS_MUSHI': 'DASH_TRAS',
    'VIRAR_MUSHI': 'VIRAR',
    'VIRAR_AGACHADO_MUSHI': 'VIRAR_AGACHADO',
    'VIRAR_DEFESA_MUSHI': 'VIRAR_DEFESA',
    'VIRAR_CORRIDA_MUSHI': 'VIRAR_CORRIDA',
    'DESCER_MUSHI': 'DESCER', 'SUBIR_MUSHI': 'SUBIR',
    'DESCER_DEFESA_MUSHI': 'DESCER_DEFESA',
    'SUBIR_DEFESA_MUSHI': 'SUBIR_DEFESA',
    'DASH_FRENTE_MUSHI': 'DASH_FRENTE',
    'FREDA_MUSHI': 'FREDA', 'PRE_PULO_MUSHI': 'PRE_PULO',
    'POUSO_MUSHI': 'POUSO',
    'POUSO_CORRIDA_MUSHI': 'POUSO_CORRIDA',
    'POUSO_ANDAR_MUSHI': 'POUSO_ANDAR',
    'POUSO_AGACHADO_MUSHI': 'POUSO_AGACHADO',
    'ANDAR_INICIO_MUSHI': 'ANDAR_INICIO',
    'ANDAR_FIM_MUSHI': 'ANDAR_FIM',
    'ENTRAR_GUARDA_MUSHI': 'ENTRAR_GUARDA',
    'SAIR_GUARDA_MUSHI': 'SAIR_GUARDA',
    'SAIR_GUARDA_PASSO_MUSHI': 'SAIR_GUARDA_PASSO',
    'ENTRAR_GUARDA_AGACHADO_MUSHI': 'ENTRAR_GUARDA_AGACHADO',
    'SAIR_GUARDA_AGACHADO_MUSHI': 'SAIR_GUARDA_AGACHADO',
    'CORRIDA_INICIO_MUSHI': 'CORRIDA_INICIO',
    'CORRIDA_INICIO_PARADO_MUSHI': 'CORRIDA_INICIO_PARADO'}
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
    confere(f'{nome}: SEM raio azul (especial/'
            'especial2/vitoria fora), leitura propria',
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
confere('entrada na assinatura E (retorno, m_judo '
        'com frase) e assenta na guarda; taunt e a '
        'assinatura E e fecha na guarda (v149)',
        clips['ENTRADA_MUSHI'][0]['pose'] == 'idle3' and
        any(q['pose'] == 'm_judo'
            for q in clips['ENTRADA_MUSHI']) and
        clips['ENTRADA_MUSHI'][-1]['pose'] == 'idle' and
        any(q['pose'] == 'm_judo'
            for q in clips['TAUNT_MUSHI']) and
        clips['TAUNT_MUSHI'][-1]['pose'] == 'idle')
confere('vitoria SEM raio: assinatura E (m_judo), '
        'retorno E no meio, fecha na guarda, sem '
        'pose vitoria/taunt; MAX carrega no preparo '
        'E, assinatura E, agarrao E, fecha na '
        'guarda (v149)',
        clips['VITORIA_MUSHI'][0]['pose'] == 'm_judo' and
        any(q['pose'] == 'idle3'
            for q in clips['VITORIA_MUSHI']) and
        clips['VITORIA_MUSHI'][-1]['pose'] == 'idle' and
        all(q['pose'] not in ('vitoria', 'taunt')
            for q in clips['VITORIA_MUSHI']) and
        clips['MAX_MUSHI'][0]['pose'] == 'idle2' and
        any(q['pose'] == 'm_agarra'
            for q in clips['MAX_MUSHI']) and
        all(q['pose'] != 'taunt'
            for q in clips['MAX_MUSHI']))
confere('idle/andar/correr pesados sem quicar '
        '(dy medio MAIOR = mais baixo que o '
        'generico, amplitude de dy MENOR)',
        medio('IDLE_MUSHI', 'dy') > medio_base('IDLE', 'dy') and
        amplitude('IDLE_MUSHI', 'dy') <
        amplitude_base('IDLE', 'dy') and
        medio('ANDAR_MUSHI', 'dy') >
        medio_base('ANDAR', 'dy') and
        amplitude('ANDAR_MUSHI', 'dy') <
        amplitude_base('ANDAR', 'dy') and
        medio('CORRER_MUSHI', 'dy') >
        medio_base('CORRER', 'dy') and
        amplitude('CORRER_MUSHI', 'dy') <
        amplitude_base('CORRER', 'dy'))
confere('guarda cruzada firme (dy medio maior, so '
        'bloquear/bloquear2 limpas); recoil firme '
        '(rot medio maior = menos tombo pra tras)',
        medio('BLOQUEAR_MUSHI', 'dy') >
        medio_base('BLOQUEAR', 'dy') and
        all(q['pose'] in ('bloquear', 'bloquear2')
            for q in clips['BLOQUEAR_MUSHI']) and
        medio('APANHAR_MUSHI', 'rot') >
        medio_base('APANHAR', 'rot'))
confere('tonto cambaleando de birra (amplitude de '
        'rot MAIOR que o generico)',
        amplitude('TONTO_MUSHI', 'rot') >
        amplitude_base('TONTO', 'rot'))
confere('pouso/pre-pulo absorvendo pesado (escY '
        'medio MENOR que o generico, sem quicar '
        'de volta; contrario do elastico do Piu)',
        medio('POUSO_MUSHI', 'escY') <
        medio_base('POUSO', 'escY') and
        medio('PRE_PULO_MUSHI', 'escY') <
        medio_base('PRE_PULO', 'escY'))
confere('cair/levantar pesados assentando (dy '
        'medio maior que o generico)',
        medio('CAIR_MUSHI', 'dy') >
        medio_base('CAIR', 'dy') and
        medio('LEVANTAR_MUSHI', 'dy') >
        medio_base('LEVANTAR', 'dy'))
confere('frase do taunt dele segue pela pose taunt '
        'limpa (Talento eu tenho!...)',
        'pose == "taunt"' in KT and
        '"Talento eu tenho! Vem que eu projeto, '
        'amigo!"' in KT)
cutscene = KT.split('private fun desenharCutsceneFinal')[1] \
    .split('desenharEnding')[0]
confere('cutscene do final sem raio pra ele: '
        'campeao MUSHI na vitoria2 limpa (cena 1), '
        'turma taunt2/idle/andar, nenhum especial/'
        'especial2 desenhado direto',
        '.nome == "MUSHI") "vitoria2"' in cutscene and
        '"especial"' not in cutscene and
        '"especial2"' not in cutscene)

# --- selecao: soloMushi com gate + vitoria excecao ---
confere('selecao: soloMushi = MUSHI com gate '
        '!assombrado (padrao Darkness/Batuta)',
        'val soloMushi = l.def.nome == "MUSHI" &&\n'
        '            !l.assombrado' in KT)
confere('vitoria excecao documentada sem gate '
        '(Assombrado copiando nao volta pro raio, '
        'padrao Nuscas)',
        'else if (l.def.nome == "MUSHI")\n'
        '                    CLIP_VITORIA_MUSHI' in KT)
for var in NOVOS:
    confere(f'selecao CLIP_{var} ligada (def+lista+uso)',
            KT.count(f'CLIP_{var}') >= 3,
            f'ocorrencias={KT.count("CLIP_" + var)}')
confere('ramos when dele (apanhar/bloquear/'
        'corrida) sem orfanar os outros cinco',
        '!l.noChao() && soloMushi ->' in KT and
        KT.count('l.agachado && soloMushi ->') == 2 and
        KT.count('soloMushi -> CLIP_APANHAR_MUSHI') == 1 and
        KT.count('soloMushi -> CLIP_BLOQUEAR_MUSHI') == 2 and
        KT.count('soloMushi -> CLIP_CORRIDA_INICIO_MUSHI')
        == 1 and
        'l.animCorridaInicioTipo == 2 && soloMushi ->'
        in KT)


def clip_espelho(nome, assombrado, estado):
    """Espelho da selecao nova (estados da 0.122.0)."""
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
    if nome == 'MUSHI' and estado == 'vitoria':
        return 'vitoriaMushi'  # excecao: raio fora
    if nome == 'MUSHI' and not assombrado:
        return estado + 'Mushi'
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
    casos.append((('MUSHI', False, estado),
                  estado + 'Mushi'))
    casos.append((('MUSHI', True, estado),
                  'vitoriaMushi' if estado == 'vitoria'
                  else estado))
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
confere(f'matriz de selecao ({len(casos)} casos: '
        'Mushi nos dele, Assombrado copiando so na '
        'vitoria limpa, outros cinco intactos)',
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
    m = resto.count(f'"{estado}Mushi"')
    if m < d:
        sem_irmao.append((estado, d, m))
confere('todo grupo do Darkness tem o irmao Mushi '
        '(ease/alfa/snap/transicao/caixa-visual/'
        'reacao/virar-espelho/giro)',
        not sem_irmao, f'{sem_irmao}')
confere('virar dele espelha na 1a metade e '
        'rolamento/esquiva giram pelo dir certo',
        '"virarMushi"' in KT.split(
            'clipAtual.nome in setOf("virar"')[1]
        .split('idxQuadro')[0] and
        '"rolamentoPiu", "rolamentoMushi" -> '
        'l.rolamentoDir' in KT and
        '"esquivaPiu", "esquivaMushi" -> l.evasaoDir'
        in KT)
confere('corpo dele NAO cai no ehGolpe de prefixo '
        'mushi* (sufixo, nao prefixo)',
        all(not nome.startswith('mushi')
            for nome in (e + 'Mushi' for e in ESTADOS)) and
        'clip.nome.startsWith("mushi")' in KT)
mushi_golpes = [n for n in re.findall(
    r'val CLIP_\w+ = ClipAnim\("(\w+)"', KT)
    if n.startswith('mushi')]
confere('golpes mushi* seguem 13 (snap so neles)',
        len(mushi_golpes) == 13, f'{sorted(mushi_golpes)}')
confere('sons do Piu intactos (irmao Mushi nao '
        'entrou no som; sons dele = proxima leva)',
        'somLutador(l, "entradaPiu")' in KT and
        '"entradaPiu", "entradaMushi"' not in
        KT.split('val CLIPS_ANIM')[1]
        .split('soloMushi')[0])

# --- canonicos/intocaveis ---
confere('super canonico intacto (JUDO QUE JOGA '
        'LONGE, 70, particao); sem campo novo de '
        'snapshot',
        '"MUSHI" -> "JUDÔ QUE JOGA LONGE"' in KT and
        'l.energia -= 70f' in KT and
        'floatArrayOf(\n    0.15f, 0.15f, 0.20f, '
        '0.20f, 0.30f)' in KT and
        'campo 60' not in KT)
confere('Darkness penultimo + Assombrado chefao '
        'intactos (DARKNESS_IDX); camisa vermelha, '
        'uma skin',
        'val DARKNESS_IDX' in KT and
        'skins = listOf("Camisa Vermelha")' in KT)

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
