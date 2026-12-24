#!/usr/bin/env python3
"""BATUTA 2/6: SONS DELE (0.102.0).

A assinatura dele (riff death metal/punk + bumbo/
caixa + gutural sintetizado) ja existia em
especial/unico/taunt/dash/super, mas a auditoria
achou o resto generico: whiff do pesado, impacto,
disparo do Punho/onda repetindo a carga, agarrao
x ombrada no mesmo unico, taunt/unico curtos e
entrada/vitoria/selecao/MAX sem assinatura.
Doze tipos novos so do Batuta de verdade (gate
!assombrado; Assombrado copiando segue no
generico/assinatura antiga, outros intactos).
Parse na fonte + matriz lutador x tipo + simulacao
numerica do PCM (espelho das formulas, nao e o
aparelho). Sem Java/Kotlin local: nao e o APK,
nao prova o aparelho.
"""
import math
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


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v131) (pino v130) (pino v129) (pino v128) (pino v126) (pino v125) (pino v124) (pino v123) (pino v122) (pino v121) (pino v119) (pino v118) (pino v117) (pino v116) (pino v115) (pino v114) (pino v113) (pino v112) (pino v111) (pino v110) (pino v109) (pino v108) (pino v107) (pino v106) (pino v105) (pino v104) (pino v103) (pino v132) (sem declarar 1.0)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)

NOVOS = ['pesado', 'impactoPesado', 'punhoSismico',
         'ondaGigante', 'agarraoBatuta', 'ombradaBatuta',
         'tauntBatuta', 'unicoBatuta', 'entradaBatuta',
         'vitoriaBatuta', 'selecionarBatuta', 'maxBatuta']

# --- flags de assinatura: so o Batuta cresceu ---
flags = {}
for m in re.finditer(
        r'val (\w+)Assinatura = nome == "(\w+)" &&\s*'
        r'\(([^)]*)\)', KT):
    flags[m.group(2)] = set(
        re.findall(r'tipo == "(\w+)"', m.group(3)))
BASE6 = {'especial', 'unico', 'taunt', 'dash',
         'super', 'superSDM'}
confere('assinatura do Batuta = 6 antigos + 12 novos',
        flags.get('BATUTA') == BASE6 | set(NOVOS),
        str(sorted(flags.get('BATUTA', ()))))
for nome in ['DARKNESS']:  # MUSHI cresceu na v123 (6+14):  # PIU cresceu na v118  # NUSCAS v108, ALEX v113
    confere(f'assinatura {nome} = 6 antigos + 4 '
            'novos (v126)',
            flags.get(nome) == BASE6 | {
                'entradaDarkness', 'vitoriaDarkness',
                'selecionarDarkness', 'maxDarkness'})
confere('assinatura PIU = 6 antigos + 13 novos (v118)',
        len(flags.get('PIU', ())) == 19)
confere('Assombrado SEM assinatura (copiando = generico)',
        'ASSOMBRADO' not in flags)

# --- tabela de duracoes dos tipos novos ---
DUR = {}
for tipo in NOVOS + ['soco', 'chute', 'taunt', 'unico',
                     'vitoria', 'selecionar', 'modoMax',
                     'acerto', 'especial']:
    m = re.search(r'"' + tipo + r'" -> \{ dur = '
                  r'([\d.]+)( \+ ([\d.]+) \* forca)?', KT)
    DUR[tipo] = (float(m.group(1)),
                 float(m.group(3)) if m.group(3) else 0.0) \
        if m else None
confere('12 tipos novos na tabela de geracao',
        all(DUR[t] for t in NOVOS), str(DUR))
confere('pesado no vazio mais longo que soco/chute',
        DUR['pesado'][0] > DUR['chute'][0] >
        DUR['soco'][0],
        f"{DUR['pesado']} x {DUR['chute']}/{DUR['soco']}")
confere('taunt/unico dele respiram (0.78/0.72)',
        DUR['tauntBatuta'][0] == 0.78 and
        DUR['unicoBatuta'][0] == 0.72 and
        DUR['tauntBatuta'][0] > DUR['taunt'][0] and
        DUR['unicoBatuta'][0] > DUR['unico'][0])
confere('impacto pesado cresce com a forca',
        DUR['impactoPesado'] == (0.20, 0.16))
confere('onda gigante mais longa que o Punho',
        DUR['ondaGigante'][0] > DUR['punhoSismico'][0])
confere('vitoria/selecao/MAX dele mais longos',
        DUR['vitoriaBatuta'][0] > DUR['vitoria'][0] and
        DUR['selecionarBatuta'][0] >
        DUR['selecionar'][0] and
        DUR['maxBatuta'][0] > DUR['modoMax'][0])
confere('barriga do whoosh inclui pesado/ombrada',
        'tipo == "pesado" || tipo == "ombradaBatuta"'
        in KT)
confere('queda do impacto pesado igual a do acerto',
        '"acerto", "pouso", "ko", "impactoPesado",' in KT
        and '"impactoGiro", "impactoCorte",' in KT and
        '"impactoRodado", "impactoJudo",'
        in KT)  # +Nuscas v108, +Alex v113
confere('motivos de notas dele (taunt/unico/entrada/'
        'vitoria/selecao)',
        all(f'"{t}" -> doubleArrayOf' in KT for t in
            ['tauntBatuta', 'unicoBatuta', 'entradaBatuta',
             'vitoriaBatuta', 'selecionarBatuta']))
confere('ramo sismico (tremor de terra + estalo)',
        'leitura sismica dos golpes' in KT and
        '"ondaGigante" -> 34.0' in KT and
        'sem voz imitada' in KT)
confere('gutural fora do MAX/selecao dele',
        'tipo != "maxBatuta"' in KT and
        'tipo != "selecionarBatuta"' in KT)

# --- mapeamento no somLutador + matriz completa ---
trecho = KT[KT.index('private fun somLutador'):]
trecho = trecho[:trecho.index('\n    /**', 10)]
for regra in ['(tipo == "soco" || tipo == "chute") '
              '-> "pesado"',
              'tipo == "acerto" -> "impactoPesado"',
              'tipo == "taunt" -> "tauntBatuta"',
              'tipo == "unico" -> "unicoBatuta"',
              'tipo == "modoMax" -> "maxBatuta"']:
    confere(f'somLutador mapeia {regra.split("->")[1].strip()}',
            regra in trecho)
confere('toda regra dele com gate !assombrado',
        trecho.count('l.def.nome == "BATUTA" && '
                     '!l.assombrado') == 5)
confere('garra do Darkness e quack do Piu intactos',
        '(tipo == "soco" || tipo == "chute") -> "garra"'
        in trecho and '"tauntPiu"' in trecho)

LUTADORES = ['DARKNESS', 'BATUTA', 'NUSCAS', 'PIU',
             'MUSHI', 'ALEX', 'ASSOMBRADO']
TIPOS = ['soco', 'chute', 'acerto', 'taunt', 'unico',
         'modoMax', 'especial', 'dash', 'super',
         'defesa', 'pulo', 'passo', 'pouso']


def tipo_final(nome, assombrado, tipo):
    # espelho do when do somLutador (ordem da fonte)
    if nome == 'PIU' and not assombrado and tipo == 'taunt':
        return 'tauntPiu'  # v118: bocejo+rima+quack
    if nome == 'DARKNESS' and tipo in ('soco', 'chute'):
        return 'garra'
    if nome == 'NUSCAS' and not assombrado:
        return {'soco': 'giro', 'chute': 'giro',
                'acerto': 'impactoGiro',
                'taunt': 'tauntNuscas',
                'unico': 'giroMudaLado',
                'modoMax': 'maxNuscas'}.get(tipo, tipo)
    if nome == 'BATUTA' and not assombrado:
        return {'soco': 'pesado', 'chute': 'pesado',
                'acerto': 'impactoPesado',
                'taunt': 'tauntBatuta',
                'unico': 'unicoBatuta',
                'modoMax': 'maxBatuta'}.get(tipo, tipo)
    return tipo


casos = [(n, a, t) for n in LUTADORES
         for a in (False, True) for t in TIPOS]
matriz = {(n, a, t): tipo_final(n, a, t)
          for n, a, t in casos}
novos_via_mapa = {'pesado', 'impactoPesado',
                  'tauntBatuta', 'unicoBatuta', 'maxBatuta'}
confere(f'matriz {len(casos)} casos: tipo novo so do '
        'Batuta de verdade',
        all(v not in novos_via_mapa or
            (n == 'BATUTA' and not a)
            for (n, a, t), v in matriz.items()))
confere('Assombrado copiando Batuta segue generico',
        all(matriz[('BATUTA', True, t)] == t
            for t in TIPOS))
confere('outros lutadores intactos na matriz',
        all(matriz[(n, a, t)] == tipo_final(n, a, t) and
            (matriz[(n, a, t)] == t or
             (n, t) in [('PIU', 'taunt'),
                        ('DARKNESS', 'soco'),
                        ('DARKNESS', 'chute')])
            for n, a, t in casos if n not in ('BATUTA', 'NUSCAS')))

# --- pontos de disparo com gate ---
confere('disparo Punho/onda so dele, resto especial',
        'if (gigante) "ondaGigante"' in KT and
        'else somLutador(l, "especial",' in KT and
        KT.count('l.def.nome == "BATUTA" && '
                 '!l.assombrado') >= 7)
confere('agarrao x ombrada pelo contato real',
        'val pegouAgarrao =' in KT and
        'if (pegouAgarrao) "agarraoBatuta"' in KT and
        'else "ombradaBatuta")' in KT and
        'else somLutador(l, "unico")' in KT)
confere('ombrada direcional com som proprio',
        'somLutador(l, "ombradaBatuta", 0.65f)' in KT)
confere('selecao dele com assinatura, resto igual',
        'if (def.nome == "BATUTA") "selecionarBatuta"'
        in KT and 'else "selecionar", 0.85f' in KT)
confere('vitoria dele via somVitoria, resto igual',
        'private fun somVitoria(l: Lutador' in KT and
        'somVitoria(j1, volVitoria)' in KT and
        'somVitoria(j2, volVitoria)' in KT and
        'else somEfeito(l.def.nome, "vitoria", volume)'
        in KT)
confere('cutscene vitoria/taunt/selecao dele',
        KT.count('"vitoriaBatuta"') >= 4 and
        'else if (nome == "BATUTA") "tauntBatuta"'
        in KT)
confere('entrada dele no inicio da pose, 1x/round',
        'entradaSomBatuta1 = false; '
        'entradaSomBatuta2 = false' in KT and
        'somLutador(l, "entradaBatuta")' in KT and
        'val inicioIntro = if (l.lado == 0) 0.48f'
        in KT)
confere('convidado/replay infere entrada e vitoria',
        'if (fase == 0 && pvpSomFase != 0 &&' in KT and
        'val vencedorSom = when {' in KT)
confere('sem campo novo de snapshot/PvP nesta leva',
        'sem campo novo' in KT[:KT.index('Mobile 0.101.0')])

# --- mecanica intacta (so som) ---
confere('dano Punho 14/20, agarrao 16, ombrada 14',
        'l.golpeDano = if (forte) 20f else 14f' in KT and
        'aplicarDano(outro, l, 16f, 6,' in KT and
        'l.golpeDano = 14f; l.golpeAlcance = 100f; '
        'l.golpeEmpurrao = 720f' in KT)
confere('super canonico 70 intacto',
        'if (l.energia < 70f)' in KT)
confere('total de clips/subquadros (5984/389, pino v121)',
        '5984 subquadros em 389 clips' in KT)
confere('timbres de todos intactos',
        '"BATUTA" -> TimbreSom(73.4, 1, 0.55, 0.55)'
        in KT and
        '"DARKNESS" -> TimbreSom(110.0, 0, 0.35, 0.35)'
        in KT and
        '"ASSOMBRADO" -> TimbreSom(65.4, 0, 0.25, 0.55)'
        in KT)

# --- simulacao numerica do PCM (espelho) ---
SR = 22050


def simula_sismico(tipo, dur):
    grave = {'ondaGigante': 34.0,
             'impactoPesado': 46.0}.get(tipo, 52.0)
    total_am = int(SR * dur)
    semente, suave, saida = 22222, 0.0, []
    for i in range(total_am):
        t, u = i / SR, i / total_am
        semente = (semente * 1103515245 + 12345) \
            & 0x7fffffff
        cru = semente / 1073741824.0 - 1.0
        suave += (cru - suave) * 0.22
        tremor = math.sin(2 * math.pi *
                          (grave + 38.0 *
                           math.exp(-t * 9.0)) * t) * \
            math.exp(-t * (14.0 if tipo == 'pesado'
                           else 8.0))
        terra = suave * math.sin(math.pi * u) * (
            0.55 if tipo in ('pesado', 'ombradaBatuta')
            else 0.38)
        estalo = cru * math.exp(-t * 70.0) * 0.45 \
            if tipo in ('impactoPesado',
                        'agarraoBatuta') else 0.0
        extra = tremor * (0.34 if tipo == 'pesado'
                          else 0.58) + terra + estalo
        queda = (1.0 - u) ** (1.25 if tipo ==
                              'impactoPesado' else 0.85)
        barriga = math.sin(math.pi * u) if tipo in (
            'pesado', 'ombradaBatuta') else 1.0
        v = extra * min(1.0, t / 0.006) * \
            (0.40 + 0.60 * queda) * barriga
        saida.append(0.82 * math.tanh(v / 0.82))
    return saida


for tipo, dur in [('pesado', 0.24),
                  ('impactoPesado', 0.36),
                  ('punhoSismico', 0.34),
                  ('ondaGigante', 0.55),
                  ('agarraoBatuta', 0.42),
                  ('ombradaBatuta', 0.32)]:
    pcm = simula_sismico(tipo, dur)
    pico = max(abs(x) for x in pcm)
    rms = math.sqrt(sum(x * x for x in pcm) / len(pcm))
    confere(f'PCM sismico {tipo}: audivel, sem clip',
            0.03 < rms and pico <= 0.82,
            f'rms={rms:.3f} pico={pico:.3f} '
            f'amostras={len(pcm)}')


def energia_grave(pcm):
    # media movel longa ~ energia de baixa frequencia
    n = 220
    acc = [sum(pcm[max(0, i - n):i + 1]) /
           len(pcm[max(0, i - n):i + 1])
           for i in range(0, len(pcm), 20)]
    return sum(x * x for x in acc) / len(acc)


confere('onda gigante mais grave que o pesado',
        energia_grave(simula_sismico('ondaGigante',
                                     0.55)) >
        energia_grave(simula_sismico('pesado', 0.24)))

print(f'\n{total - len(falhas)}/{total} OK'
      + (f' -- FALHAS: {falhas}' if falhas else ''))
raise SystemExit(1 if falhas else 0)
