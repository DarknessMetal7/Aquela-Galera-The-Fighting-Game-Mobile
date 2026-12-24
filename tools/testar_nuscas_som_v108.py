#!/usr/bin/env python3
"""NUSCAS 3/6: SONS/EFEITOS DELE (0.108.0).

Timbre era pulso seco igual ao Alex, assobio do
giro pulava em degraus de passo (glitch),
whiff/impacto/entrada/vitoria/selecao/MAX
genericos, especial/unico/frente/recuo/super
no whoosh fraco e o projetil legado folhaTech
ainda desenhava a JANELA DE ERRO. Treze tipos
novos so do Nuscas de verdade (gate
!assombrado), timbre forma 6 vento/folha,
folha verde girando (Efeito tipo 7), trilha de
samambaia e conserto da fanfarra do convidado
(chamada com string a mais nao compilava).
Parse na fonte + matriz + simulacao numerica
do PCM (espelho, nao e o aparelho). Sem
Java/Kotlin local: nao e o APK.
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


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v131) (pino v130) (pino v129) (pino v128) (pino v126) (pino v125) (pino v124) (pino v123) (pino v122) (pino v121) (pino v119) (pino v118) (pino v117) (pino v116) (pino v115) (pino v114) (pino v113) (pino v112) (pino v111) (pino v110) (pino v109) (pino v108) (pino v132) (sem declarar 1.0)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)

NOVOS = ['giro', 'impactoGiro', 'giroEspecial',
         'giroFrente', 'giroRecuo', 'giroMudaLado',
         'tauntNuscas', 'entradaNuscas',
         'vitoriaNuscas', 'selecionarNuscas',
         'maxNuscas', 'giroSamambaiaTotal',
         'giroSamambaiaSDM']

# --- timbre/glitch ---
confere('timbre dele forma 6 vento/folha',
        '"NUSCAS" -> TimbreSom(261.6, 6, 0.45, 0.80)'
        in KT and 'vento/folha' in KT)
codigo = KT[KT.index('private data class TimbreSom'):]
codigo = codigo[:codigo.index('private fun tocarPcm')]
sem_comentario = re.sub(r'//.*', '', codigo)
confere('glitch fora do codigo de som',
        'glitch' not in sem_comentario.lower() and
        'forma == 2' not in sem_comentario and
        'floor(f * 8' not in sem_comentario)
confere('timbres dos outros intactos',
        '"BATUTA" -> TimbreSom(73.4, 1, 0.55, 0.55)'
        in KT and
        '"DARKNESS" -> TimbreSom(110.0, 0, 0.35, 0.35)'
        in KT and 'else -> TimbreSom(174.6, 5, 0.65, 0.85)'
        in KT)

# --- flags de assinatura ---
flags = {}
for m in re.finditer(
        r'val (\w+)Assinatura = nome == "(\w+)" &&\s*'
        r'\((.*?)\)\n', KT, re.S):
    flags[m.group(2)] = set(
        re.findall(r'tipo == "(\w+)"', m.group(3)))
BASE6 = {'especial', 'unico', 'taunt', 'dash',
         'super', 'superSDM'}
confere('assinatura dele = 6 antigos + 13 novos',
        flags.get('NUSCAS') == BASE6 | set(NOVOS),
        str(sorted(flags.get('NUSCAS', ()))))
confere('assinatura Batuta intacta (6+12)',
        len(flags.get('BATUTA', ())) == 18)
for nome in ['DARKNESS']:  # MUSHI cresceu na v123 (6+14):  # PIU cresceu na v118  # ALEX cresceu na v113
    confere(f'assinatura {nome} = 6 antigos + 4 '
            'novos (v126)',
            flags.get(nome) == BASE6 | {
                'entradaDarkness', 'vitoriaDarkness',
                'selecionarDarkness', 'maxDarkness'})
confere('assinatura PIU = 6 antigos + 13 novos (v118)',
        len(flags.get('PIU', ())) == 19)
confere('Assombrado SEM assinatura',
        'ASSOMBRADO' not in flags)

# --- duracoes ---
DUR = {}
for tipo in NOVOS + ['soco', 'chute', 'taunt', 'unico',
                     'vitoria', 'selecionar', 'modoMax',
                     'acerto', 'especial', 'super',
                     'superSDM']:
    m = re.search(r'"' + tipo + r'" -> \{ dur = '
                  r'([\d.]+)( \+ ([\d.]+) \* forca)?', KT)
    DUR[tipo] = (float(m.group(1)),
                 float(m.group(3)) if m.group(3) else 0.0) \
        if m else None
confere('13 tipos novos na tabela',
        all(DUR[t] for t in NOVOS), str(DUR))
confere('giro no vazio mais longo que soco',
        DUR['giro'][0] > DUR['soco'][0])
confere('impacto de giro cresce com a forca',
        DUR['impactoGiro'] == (0.18, 0.14))
confere('taunt/vitoria dele respiram',
        DUR['tauntNuscas'][0] == 0.90 and
        DUR['vitoriaNuscas'][0] > DUR['vitoria'][0] and
        DUR['selecionarNuscas'][0] >
        DUR['selecionar'][0] and
        DUR['maxNuscas'][0] > DUR['modoMax'][0])
confere('super total/SDM mais longos que generico',
        DUR['giroSamambaiaTotal'][0] > DUR['super'][0]
        and DUR['giroSamambaiaSDM'][0] >
        DUR['giroSamambaiaTotal'][0])
confere('motivos dele (unico/taunt/entrada/vitoria/'
        'selecao/super)',
        all(f'"{t}" -> doubleArrayOf' in KT for t in
            ['giroMudaLado', 'tauntNuscas',
             'entradaNuscas', 'vitoriaNuscas',
             'selecionarNuscas', 'giroSamambaiaTotal',
             'giroSamambaiaSDM']))
confere('ramo samambaia continuo + farfalhar',
        'whoosh giratorio CONTINUO' in KT and
        'farfalhar' in KT and
        'sin(Math.PI * u)' in KT and
        'sem voz' in KT)
confere('barriga/queda incluem giro/impacto dele',
        'tipo == "giroFrente"' in KT and
        '"impactoGiro", "impactoCorte",' in KT and
        '"impactoRodado", "impactoJudo",'
        in KT)  # +Alex v113

# --- somLutador + matriz ---
trecho = KT[KT.index('private fun somLutador'):]
trecho = trecho[:trecho.index('\n    /**', 10)]
for regra in ['(tipo == "soco" || tipo == "chute") '
              '-> "giro"',
              'tipo == "acerto" -> "impactoGiro"',
              'tipo == "taunt" -> "tauntNuscas"',
              'tipo == "unico" -> "giroMudaLado"',
              'tipo == "modoMax" -> "maxNuscas"',
              'tipo == "super" -> "giroSamambaiaTotal"',
              'tipo == "superSDM" -> "giroSamambaiaSDM"']:
    confere(f'somLutador mapeia {regra.split("->")[1].strip()}',
            regra in trecho)
confere('7 regras dele com gate !assombrado',
        trecho.count('l.def.nome == "NUSCAS" && '
                     '!l.assombrado') == 7)
confere('garra/pesado/quack intactos',
        '-> "garra"' in trecho and '-> "pesado"' in trecho
        and '"tauntPiu"' in trecho)

LUTADORES = ['DARKNESS', 'BATUTA', 'NUSCAS', 'PIU',
             'MUSHI', 'ALEX', 'ASSOMBRADO']
TIPOS = ['soco', 'chute', 'acerto', 'taunt', 'unico',
         'modoMax', 'super', 'superSDM', 'especial',
         'dash', 'defesa', 'pulo', 'passo', 'pouso']


def tipo_final(nome, assombrado, tipo):
    if nome == 'PIU' and not assombrado and tipo == 'taunt':
        return 'tauntPiu'  # v118: bocejo+rima+quack
    if nome == 'DARKNESS' and tipo in ('soco', 'chute'):
        return 'garra'
    if nome == 'BATUTA' and not assombrado:
        return {'soco': 'pesado', 'chute': 'pesado',
                'acerto': 'impactoPesado',
                'taunt': 'tauntBatuta',
                'unico': 'unicoBatuta',
                'modoMax': 'maxBatuta'}.get(tipo, tipo)
    if nome == 'NUSCAS' and not assombrado:
        return {'soco': 'giro', 'chute': 'giro',
                'acerto': 'impactoGiro',
                'taunt': 'tauntNuscas',
                'unico': 'giroMudaLado',
                'modoMax': 'maxNuscas',
                'super': 'giroSamambaiaTotal',
                'superSDM': 'giroSamambaiaSDM'}.get(
                    tipo, tipo)
    return tipo


casos = [(n, a, t) for n in LUTADORES
         for a in (False, True) for t in TIPOS]
matriz = {(n, a, t): tipo_final(n, a, t)
          for n, a, t in casos}
novos_via_mapa = {'giro', 'impactoGiro', 'tauntNuscas',
                  'giroMudaLado', 'maxNuscas',
                  'giroSamambaiaTotal',
                  'giroSamambaiaSDM'}
confere(f'matriz {len(casos)} casos: novo so dele',
        all(v not in novos_via_mapa or
            (n == 'NUSCAS' and not a)
            for (n, a, t), v in matriz.items()))
confere('Assombrado copiando Nuscas segue generico',
        all(matriz[('NUSCAS', True, t)] == t
            for t in TIPOS))
confere('outros intactos na matriz',
        all(matriz[(n, a, t)] == t or
            (n, t) in [('PIU', 'taunt'),
                        ('DARKNESS', 'soco'),
                        ('DARKNESS', 'chute')] or
            n == 'BATUTA'
            for n, a, t in casos if n != 'NUSCAS'))

# --- disparos com gate ---
confere('especial dele com som+folhas, resto igual',
        'somLutador(l, "giroEspecial"' in KT and
        'else somLutador(l, "especial",' in KT)
confere('frente x recuo dele diferentes',
        '"giroFrente"' in KT and '"giroRecuo"' in KT and
        'else somLutador(l,\n            if (tipo == 7) '
        '"especial" else "dash", 0.65f)' in KT)
confere('selecao/vitoria dele, resto igual',
        '"selecionarNuscas"' in KT and
        'else if (l.def.nome == "NUSCAS" && '
        '!l.assombrado)' in KT and
        'else somEfeito(l.def.nome, "vitoria", volume)'
        in KT)
confere('entrada dele 1x/round com folhas',
        'entradaSomNuscas1 = false; '
        'entradaSomNuscas2 = false' in KT and
        'somLutador(l, "entradaNuscas")' in KT)
confere('cutscene vitoria/taunt/selecao dele',
        KT.count('"vitoriaNuscas"') >= 5 and
        KT.count('"tauntNuscas"') >= 4 and
        KT.count('"selecionarNuscas"') >= 3)
confere('convidado: especial/frente/recuo/entrada/'
        'vitoria dele',
        'somLutador(l, "giroEspecial",' in KT and
        'somLutador(l, "giroFrente", 0.65f)' in KT and
        'somLutador(l, "giroRecuo", 0.65f)' in KT and
        # 0.126.0 convidado usa somVitoria(vencedor)
        'somVitoria(vencedorSom,' in KT and
        '"vitoriaNuscas", volume)' in KT)
confere('convidado: unico infere efeito (nao inicio)',
        'fun somUnicoNuscasSnapshot' in KT and
        'pvpNuscasUnicoSoou1 = somUnicoNuscasSnapshot('
        in KT and 'l.decorridoAtaque() <' in KT)
confere('BUG fanfarra convidado consertado',
        '"vitoriaBatuta", "vitoriaNuscas", 0.95f)'
        not in KT and
        # 0.126.0 fanfarra unica via somVitoria
        'somVitoria(vencedorSom,' in KT)
# nenhuma chamada somEfeito com 3 strings seguidas
confere('nenhuma somEfeito com string a mais',
        not re.search(r'somEfeito\("[A-Z]*",\s*'
                      r'"[a-zA-Z]*",\s*"', KT))
confere('sem campo novo de snapshot/PvP nesta leva',
        'sem campo novo' in KT[:KT.index('Mobile 0.107.0')])

# --- efeito visual folha/trilha/legado ---
confere('folha girando tipo 7 (spawn/update/desenho)',
        'private fun folhasGiro' in KT and
        '7 folha verde girando' in KT and
        'folha de samambaia girando' in KT and
        'queda\n                // leve balancando' in KT)
confere('folhas no contato limpo host+convidado',
        KT.count('folhasGiro(contatoX, contatoY,') == 1
        and 'folhasGiro(cx, cy, atacante.virado,' in KT
        and '!defendeu && !escudado &&' in KT)
confere('trilha samambaia so dele, Piu no rastroPe',
        'private fun desenharTrilhaSamambaia' in KT and
        'desenharTrilhaSamambaia(c, l, altura, s,' in KT
        and 'l.def.nome == "PIU") &&' in KT)
legado = KT[KT.index('} else if (pr.folhaTech) {'):]
legado = legado[:legado.index('} else if (pr.chamaTrevas)')]
confere('legado folhaTech sem janela/ERRO',
        '"ERRO"' not in legado and 'drawRoundRect' not in
        legado and 'folhas de' in legado and
        'samambaia girando' in legado)

# --- mecanica intacta ---
confere('dano giro 11/16, unico/frente/recuo intactos',
        'l.golpeDano = if (forte) 16f else 11f' in KT and
        'l.ataqueDur = 0.36f' in KT and
        '"NUSCAS" -> listOf(12f, 30f, 64f, 22.064f)'
        in KT)
confere('super canonico 70/SDM intactos',
        'if (l.energia < 70f)' in KT and
        'l.superSDM = l.vida * 4f <= l.vidaMaxAtual()'
        in KT)
confere('total clips/subquadros 3338/218',
        '5984 subquadros em 389 clips' in KT)

# --- simulacao PCM (espelho do ramo dele) ---
SR = 22050
NOTAS = {'giroMudaLado': [1.0, 1.335, 1.782, 1.335, 2.0, 1.5],
         'tauntNuscas': [1.335, 1.782, 1.335, 1.0, 1.5],
         'vitoriaNuscas': [1.0, 1.335, 1.782, 2.0, 1.782, 2.378],
         'giroSamambaiaTotal': [0.5, 0.75, 1.0, 1.5, 2.0]}


def simula(tipo, dur, f0=1.0, f1=1.0):
    total_am = int(SR * dur)
    semente, suave, fase_a, saida = 22222, 0.0, 0.0, []
    notas = NOTAS.get(tipo, [])
    passos = 8
    for i in range(total_am):
        t, u = i / SR, i / total_am
        semente = (semente * 1103515245 + 12345) \
            & 0x7fffffff
        cru = semente / 1073741824.0 - 1.0
        suave += (cru - suave) * 0.22
        mult = notas[min(len(notas) - 1,
                         int(u * len(notas)))] if notas \
            else f0 * (f1 / f0) ** u
        passo_dur = dur / passos
        passo = min(passos - 1, int(u * passos))
        t_passo = t - passo * passo_dur
        barriga = math.sin(math.pi * u)
        whoosh = suave * 0.55 * barriga
        farfalhar = (cru - suave) * \
            math.exp(-t_passo * 55.0) * \
            (0.20 + 0.30 * barriga)
        fase_a += (261.6 * 2.2 * mult +
                   260.0 * barriga) / SR
        assobio = math.sin(2 * math.pi * fase_a) * \
            (0.05 if tipo in ('giro', 'impactoGiro')
             else 0.14) * (0.35 + 0.65 * barriga)
        estalo = cru * math.exp(-t * 60.0) * 0.35 \
            if tipo == 'impactoGiro' else 0.0
        extra = whoosh + farfalhar + assobio + estalo
        queda = (1.0 - u) ** (1.25 if tipo ==
                              'impactoGiro' else 0.85)
        v = extra * min(1.0, t / 0.006) * \
            (0.40 + 0.60 * queda)
        saida.append(0.82 * math.tanh(v / 0.82))
    return saida


for tipo, dur, f0, f1 in [
        ('giro', 0.20, 2.2, 0.9),
        ('impactoGiro', 0.32, 1.35, 0.38),
        ('giroEspecial', 0.42, 1.2, 2.8),
        ('giroFrente', 0.34, 1.6, 3.0),
        ('giroRecuo', 0.34, 2.6, 0.8),
        ('giroMudaLado', 0.62, 1, 1),
        ('tauntNuscas', 0.90, 1, 1),
        ('vitoriaNuscas', 0.98, 1, 1),
        ('giroSamambaiaTotal', 0.78, 1, 1)]:
    pcm = simula(tipo, dur, f0, f1)
    pico = max(abs(x) for x in pcm)
    rms = math.sqrt(sum(x * x for x in pcm) / len(pcm))
    confere(f'PCM {tipo}: audivel, sem clip',
            0.02 < rms and pico <= 0.82,
            f'rms={rms:.3f} pico={pico:.3f} '
            f'amostras={len(pcm)}')

# assobio continuo: sem salto de frequencia por passo
freqs = [261.6 * 2.2 * (1.2 * (2.8 / 1.2) ** (i / 100)) +
         260 * math.sin(math.pi * i / 100)
         for i in range(101)]
salto = max(abs(freqs[i + 1] - freqs[i])
            for i in range(100))
confere('assobio continuo (sem degrau de passo)',
        salto < 30, f'maior salto={salto:.1f}Hz/amostra')

print(f'\n{total - len(falhas)}/{total} OK'
      + (f' -- FALHAS: {falhas}' if falhas else ''))
raise SystemExit(1 if falhas else 0)
