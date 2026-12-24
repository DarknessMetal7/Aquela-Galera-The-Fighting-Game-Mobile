#!/usr/bin/env python3
"""NUSCAS 3/6: CORPO/TRANSICOES/ENTRADA/TAUNT/
VITORIA/MAX DELE (0.107.0).

Golpes ja eram dele (0.106.0), mas o resto todo
-- idle/andar/correr/pular/apanhar/bloquear/
tonto/agachar/cair/levantar, transicoes curtas
(rolamento/esquiva/rec. aerea/dash tras/virar em
cada postura/descer-subir/dash frente/freada/
pre-pulo/pouso em toda saida/inicio-fim do
andar/entrar-sair da guarda/entrada na corrida)
e entrada/taunt/vitoria/MAX -- ainda lia o clip
generico. Bug real: a vitoria generica usa a
pose vitoria dele, com a JANELA DE COMPUTADOR
verde embutida, e a cutscene do final alternava
vitoria/vitoria2 pro campeao. Quarenta e quatro
clips novos so dele, cada um espelhando o
generico quadro a quadro (mesmos ticks/dx/escX/
smear/ghost/hurt/hit = caixa por tick identica;
pose trocada so por limpa com altura compensada
no escY). Nome com sufixo Nuscas (idleNuscas...)
pra nao cair no ehGolpe de prefixo nuscas* (so
golpe). Excecao documentada: a vitoria dele
vale pro Assombrado copiando tambem (senao a
janela voltava pelo generico). Parse na fonte +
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


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v131) (pino v130) (pino v129) (pino v128) (pino v126) (pino v125) (pino v124) (pino v123) (pino v122) (pino v121) (pino v119) (pino v118) (pino v117) (pino v116) (pino v115) (pino v114) (pino v113) (pino v112) (pino v111) (pino v110) (pino v109) (pino v108) (pino v107) (pino v132) (sem declarar 1.0)',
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
         'andar': 1.0, 'andar2': 1.0, 'andar3': 1.0,
         'correr': 0.959, 'correr2': 0.964, 'correr3': 0.966,
         'pular': 0.939, 'pular2': 0.986, 'hit': 0.93,
         'hit2': 0.952, 'bloquear': 1.016, 'bloquear2': 1.036,
         'agachar': 0.875, 'agachar2': 0.914, 'cair': 0.484,
         'cair2': 0.766, 'levantar': 0.805, 'taunt': 0.98,
         'taunt2': 0.98, 'vitoria': 1.0, 'vitoria2': 1.0,
         'chute': 0.96, 'chute2': 0.96,
         'n_chama': 0.98, 'n_giro_baixo': 0.90,
         'n_giro_alto': 0.96}  # pino v143 folha D
NOVOS = {
    'ENTRADA_NUSCAS': 'TAUNT', 'TAUNT_NUSCAS': 'TAUNT',
    'VITORIA_NUSCAS': 'VITORIA', 'MAX_NUSCAS': 'MAX',
    'IDLE_NUSCAS': 'IDLE', 'ANDAR_NUSCAS': 'ANDAR',
    'CORRER_NUSCAS': 'CORRER', 'PULAR_NUSCAS': 'PULAR',
    'APANHAR_NUSCAS': 'APANHAR',
    'APANHAR_AEREO_NUSCAS': 'APANHAR_AEREO',
    'TONTO_NUSCAS': 'TONTO', 'BLOQUEAR_NUSCAS': 'BLOQUEAR',
    'BLOQUEAR_AGACHADO_NUSCAS': 'BLOQUEAR_AGACHADO',
    'AGACHAR_NUSCAS': 'AGACHAR', 'CAIR_NUSCAS': 'CAIR',
    'LEVANTAR_NUSCAS': 'LEVANTAR',
    'ROLAMENTO_NUSCAS': 'ROLAMENTO',
    'ESQUIVA_NUSCAS': 'ESQUIVA',
    'REC_AEREA_NUSCAS': 'REC_AEREA',
    'DASH_TRAS_NUSCAS': 'DASH_TRAS',
    'VIRAR_NUSCAS': 'VIRAR',
    'VIRAR_AGACHADO_NUSCAS': 'VIRAR_AGACHADO',
    'VIRAR_DEFESA_NUSCAS': 'VIRAR_DEFESA',
    'VIRAR_CORRIDA_NUSCAS': 'VIRAR_CORRIDA',
    'DESCER_NUSCAS': 'DESCER', 'SUBIR_NUSCAS': 'SUBIR',
    'DESCER_DEFESA_NUSCAS': 'DESCER_DEFESA',
    'SUBIR_DEFESA_NUSCAS': 'SUBIR_DEFESA',
    'DASH_FRENTE_NUSCAS': 'DASH_FRENTE',
    'FREDA_NUSCAS': 'FREDA', 'PRE_PULO_NUSCAS': 'PRE_PULO',
    'POUSO_NUSCAS': 'POUSO',
    'POUSO_CORRIDA_NUSCAS': 'POUSO_CORRIDA',
    'POUSO_ANDAR_NUSCAS': 'POUSO_ANDAR',
    'POUSO_AGACHADO_NUSCAS': 'POUSO_AGACHADO',
    'ANDAR_INICIO_NUSCAS': 'ANDAR_INICIO',
    'ANDAR_FIM_NUSCAS': 'ANDAR_FIM',
    'ENTRAR_GUARDA_NUSCAS': 'ENTRAR_GUARDA',
    'SAIR_GUARDA_NUSCAS': 'SAIR_GUARDA',
    'SAIR_GUARDA_PASSO_NUSCAS': 'SAIR_GUARDA_PASSO',
    'ENTRAR_GUARDA_AGACHADO_NUSCAS': 'ENTRAR_GUARDA_AGACHADO',
    'SAIR_GUARDA_AGACHADO_NUSCAS': 'SAIR_GUARDA_AGACHADO',
    'CORRIDA_INICIO_NUSCAS': 'CORRIDA_INICIO',
    'CORRIDA_INICIO_PARADO_NUSCAS': 'CORRIDA_INICIO_PARADO'}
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
    confere(f'{nome}: SEM janela de computador '
            '(especial/especial2/vitoria fora), '
            'leitura propria',
            all(q['pose'] not in
                ('especial', 'especial2', 'vitoria')
                for q in clip) and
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
            'nem esticar rosto)',
            all(abs(a['rot'] - b['rot']) <= 6.0 and
                0.70 <= a['escY'] <= 1.15 and  # pino v143: escY compensa fatorPose D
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

# assinaturas de leitura dele
confere('entrada/MAX/vitoria na folha D (pino v143): '
        'assinatura chama, giro baixo arma e giro '
        'alto roda no pico, vitoria fecha chamando',
        clips['ENTRADA_NUSCAS'][4]['pose'] == 'n_chama' and
        any(q['pose'] == 'n_giro_alto'
            for q in clips['ENTRADA_NUSCAS']) and
        any(q['pose'] == 'n_giro_alto'
            for q in clips['MAX_NUSCAS']) and
        any(q['pose'] == 'n_giro_alto'
            for q in clips['VITORIA_NUSCAS']) and
        clips['VITORIA_NUSCAS'][-1]['pose'] == 'n_chama')
confere('taunt dele e a assinatura chamando (n_chama, '
        'pino v143) e a guarda solta idle3 no idle',
        any(q['pose'] == 'n_chama'
            for q in clips['TAUNT_NUSCAS']) and
        any(q['pose'] == 'idle3'
            for q in clips['IDLE_NUSCAS']))
idle = clips['IDLE_NUSCAS']
idle_b, _ = parse_clip('IDLE')
confere('idle dele: balanco de samambaia MAIOR que '
        'o generico e corpo leve (dy medio menor)',
        (max(q['rot'] for q in idle) -
         min(q['rot'] for q in idle)) >
        (max(q['rot'] for q in idle_b) -
         min(q['rot'] for q in idle_b)) and
        sum(q['dy'] for q in idle) / len(idle) <
        sum(q['dy'] for q in idle_b) / len(idle_b))
tonto = clips['TONTO_NUSCAS']
tonto_b, _ = parse_clip('TONTO')
confere('tonto dele: balanco MAIOR que o generico '
        '(samambaia solta, contrario do tank)',
        max(abs(q['rot']) for q in tonto) >
        max(abs(q['rot']) for q in tonto_b))
apan = clips['APANHAR_NUSCAS']
apan_b, _ = parse_clip('APANHAR')
confere('apanhar dele: recoil girando MAIOR '
        '(|rot| medio maior que o generico)',
        sum(abs(q['rot']) for q in apan) / len(apan) >
        sum(abs(q['rot']) for q in apan_b) / len(apan_b))
confere('pouso/pre-pulo elasticos (escY medio MAIOR '
        'que o generico, sem comprimir peso)',
        sum(q['escY'] for q in clips['POUSO_NUSCAS']) /
        len(clips['POUSO_NUSCAS']) >
        sum(q['escY'] for q in parse_clip('POUSO')[0]) /
        len(parse_clip('POUSO')[0]) and
        sum(q['escY'] for q in clips['PRE_PULO_NUSCAS']) /
        len(clips['PRE_PULO_NUSCAS']) >
        sum(q['escY'] for q in parse_clip('PRE_PULO')[0]) /
        len(parse_clip('PRE_PULO')[0]))
confere('dash frente girando pra frente (lean > '
        'dash tras, que gira pra tras)',
        sum(q['rot'] for q in clips['DASH_FRENTE_NUSCAS']) >
        sum(q['rot'] for q in clips['DASH_TRAS_NUSCAS']))
confere('cutscene do final: campeao Nuscas so na '
        'vitoria2 limpa (janela fora do ending)',
        'LUTADORES[endingIdx]\n'
        '                        .nome == "NUSCAS" ||\n'
        '                        LUTADORES[endingIdx]\n'
        '                        .nome == "MUSHI") '
        '"vitoria2"' in KT)  # v122 raio fora

# --- selecao: soloNuscas so dele (+ excecao vitoria) ---
confere('selecao: soloNuscas = NUSCAS e nao assombrado',
        'val soloNuscas = l.def.nome == "NUSCAS" &&\n'
        '            !l.assombrado' in KT)
for var in NOVOS:
    confere(f'selecao CLIP_{var} ligada (def+lista+uso)',
            KT.count(f'CLIP_{var}') >= 3,
            f'ocorrencias={KT.count("CLIP_" + var)}')
confere('excecao documentada: vitoria dele sem gate '
        'de Assombrado (janela fora), antes do generico',
        'else if (l.def.nome == "NUSCAS")\n'
        '                    CLIP_VITORIA_NUSCAS\n'
        '                else if (soloAlex) '
        'CLIP_VITORIA_ALEX else if (soloPiu) '
        'CLIP_VITORIA_PIU\n'
        '                else if (l.def.nome == "MUSHI")\n'
        '                    CLIP_VITORIA_MUSHI\n'
        '                else CLIP_VITORIA' in KT)  # v122
confere('ramos when dele (apanhar aereo/bloquear '
        'agachado/corrida parado) sem orfanar '
        'Darkness/Batuta',
        '!l.noChao() && soloNuscas ->' in KT and
        KT.count('l.agachado && soloNuscas ->') == 2 and
        'l.animCorridaInicioTipo == 2 && soloNuscas ->'
        in KT)


def clip_espelho(nome, assombrado, estado):
    """Espelho da selecao nova (estados da 0.107.0)."""
    if nome == 'DARKNESS' and not assombrado:
        return estado + 'Darkness'
    if nome == 'BATUTA' and not assombrado:
        return estado + 'Batuta'
    if nome == 'NUSCAS' and estado == 'vitoria':
        return 'vitoriaNuscas'  # excecao: janela fora
    if nome == 'NUSCAS' and not assombrado:
        return estado + 'Nuscas'
    if nome == 'ALEX':
        return estado + 'Alex'  # 0.112.0 corpo dele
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
    casos.append((('ALEX', False, estado),
                  estado + 'Alex'))
    casos.append((('ALEX', True, estado),
                  estado + 'Alex'))
    casos.append((('PIU', False, estado),
                  estado + 'Piu'))
    casos.append((('PIU', True, estado),
                  estado + 'Piu'))
    casos.append((('MUSHI', False, estado), estado))
confere(f'matriz de selecao ({len(casos)} casos: '
        'Nuscas dele, Assombrado generico menos '
        'vitoria limpa, Darkness/Batuta deles, '
        'Alex/Piu deles, Mushi generico)',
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
    n = resto.count(f'"{estado}Nuscas"')
    if n < d:
        sem_irmao.append((estado, d, n))
confere('todo grupo do Darkness tem o irmao Nuscas '
        '(ease/alfa/snap/transicao/caixa-visual)',
        not sem_irmao, f'{sem_irmao}')
confere('corpo dele NAO cai no ehGolpe de prefixo '
        'nuscas* (sufixo, nao prefixo)',
        all(not nome.startswith('nuscas')
            for nome in (e + 'Nuscas' for e in ESTADOS)) and
        'clip.nome.startsWith("nuscas")' in KT and
        'clipAtual.nome.startsWith("nuscas")' in KT)
nus_golpes = [n for n in re.findall(
    r'val CLIP_\w+ = ClipAnim\("(\w+)"', KT)
    if n.startswith('nuscas')]
confere('golpes nuscas* seguem 13 (snap so neles)',
        len(nus_golpes) == 13, f'{sorted(nus_golpes)}')

# --- canonicos/intocaveis ---
confere('super canonico intacto; sem campo novo de '
        'snapshot',
        '"NUSCAS" -> "GIRO SAMAMBAIA TOTAL"' in KT and
        'l.energia -= 70f' in KT and
        'campo 60' not in KT)
confere('Darkness penultimo + Assombrado chefao '
        'intactos (DARKNESS_IDX)',
        'val DARKNESS_IDX' in KT)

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
