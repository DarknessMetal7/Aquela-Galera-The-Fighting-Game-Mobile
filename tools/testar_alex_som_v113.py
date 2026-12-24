#!/usr/bin/env python3
"""ALEX 4/6: SONS/EFEITOS DELE + CONVIDADO (0.113.0).

Timbre era pulso seco generico (else), whiff/
impacto/entrada/vitoria/selecao/MAX genericos,
especial/frente/recuo/unico/super no especial/
dash de sempre, aura/faisca laranja de fogo e
trilha cunha generica. Treze tipos novos so do
Alex de verdade (gate !assombrado; Assombrado
copiando segue generico/assinatura antiga,
excecao so do clip limpo de vitoria), timbre
forma 7 lamina, aura azul da bandana, corte
seco tipo 8, trilha de corte e paridade do
convidado/replay por inferencia do snapshot,
sem campo novo. Parse na fonte + matriz +
simulacao numerica do PCM (espelho, nao e o
aparelho). Sem Java/Kotlin local: nao e o APK.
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


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v131) (pino v130) (pino v129) (pino v128) (pino v126) (pino v125) (pino v124) (pino v123) (pino v122) (pino v121) (pino v119) (pino v118) (pino v117) (pino v116) (pino v115) (pino v114) (pino v113) (pino v132) (sem declarar 1.0)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)

NOVOS = ['corte', 'impactoCorte', 'avancoBaixo',
         'avancoFrente', 'sumicoRecuo',
         'sumicoCostas', 'tauntAlex', 'entradaAlex',
         'vitoriaAlex', 'selecionarAlex', 'maxAlex',
         'corteCostas', 'corteCostasSDM']

# --- timbre/aura ---
confere('timbre dele forma 7 lamina',
        '"ALEX" -> TimbreSom(220.0, 7, 0.55, 0.55)'
        in KT and 'lamina' in KT and
        '7 -> { // lamina' in KT)
confere('aura azul da bandana, sem laranja de fogo',
        'Color.rgb(37, 99, 235), // 0.113.0 aura azul'
        in KT)
confere('timbres dos outros intactos',
        '"BATUTA" -> TimbreSom(73.4, 1, 0.55, 0.55)'
        in KT and
        '"NUSCAS" -> TimbreSom(261.6, 6, 0.45, 0.80)'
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
        flags.get('ALEX') == BASE6 | set(NOVOS),
        str(sorted(flags.get('ALEX', ()))))
confere('assinatura Nuscas intacta (6+13)',
        len(flags.get('NUSCAS', ())) == 19)
confere('assinatura Batuta intacta (6+12)',
        len(flags.get('BATUTA', ())) == 18)
for nome in ['DARKNESS']:  # MUSHI cresceu na v123 (6+14):  # PIU cresceu na v118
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
confere('corte no vazio mais curto que soco/chute',
        DUR['corte'][0] < DUR['chute'][0] and
        DUR['corte'][0] <= DUR['soco'][0] + 0.01)
confere('impacto de corte cresce com a forca',
        DUR['impactoCorte'] == (0.16, 0.13))
confere('taunt/vitoria dele respiram',
        DUR['tauntAlex'][0] == 0.92 and
        DUR['vitoriaAlex'][0] > DUR['vitoria'][0] and
        DUR['selecionarAlex'][0] >
        DUR['selecionar'][0] and
        DUR['maxAlex'][0] > DUR['modoMax'][0])
confere('super costas/SDM mais longos que generico',
        DUR['corteCostas'][0] > DUR['super'][0]
        and DUR['corteCostasSDM'][0] >
        DUR['corteCostas'][0])
confere('motivos dele (unico/taunt/entrada/vitoria/'
        'selecao/super)',
        all(f'"{t}" -> doubleArrayOf' in KT for t in
            ['sumicoCostas', 'tauntAlex',
             'entradaAlex', 'vitoriaAlex',
             'selecionarAlex', 'corteCostas',
             'corteCostasSDM']))
confere('ramo corte seco + fio + reverso + pavio',
        'corte seco' in KT and
        'fio de lamina' in KT and
        'whoosh reverso' in KT and
        'Pavio de poser' in KT and 'sem voz' in KT)
confere('barriga/queda incluem corte/impacto dele',
        'tipo == "avancoBaixo"' in KT and
        '"impactoRodado", "impactoJudo",' in KT)  # +Piu v118

# --- somLutador + matriz ---
trecho = KT[KT.index('private fun somLutador'):]
trecho = trecho[:trecho.index('\n    /**', 10)]
for regra in ['(tipo == "soco" || tipo == "chute") '
              '-> "corte"',
              'tipo == "acerto" -> "impactoCorte"',
              'tipo == "taunt" -> "tauntAlex"',
              'tipo == "unico" -> "sumicoCostas"',
              'tipo == "modoMax" -> "maxAlex"',
              'tipo == "super" -> "corteCostas"',
              'tipo == "superSDM" -> "corteCostasSDM"']:
    confere(f'somLutador mapeia {regra.split("->")[1].strip()}',
            regra in trecho)
confere('7 regras dele com gate !assombrado',
        trecho.count('l.def.nome == "ALEX" && '
                     '!l.assombrado') == 7)
confere('garra/pesado/giro/quack intactos',
        '-> "garra"' in trecho and '-> "pesado"' in trecho
        and '-> "giro"' in trecho and '"tauntPiu"' in trecho)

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
    if nome == 'ALEX' and not assombrado:
        return {'soco': 'corte', 'chute': 'corte',
                'acerto': 'impactoCorte',
                'taunt': 'tauntAlex',
                'unico': 'sumicoCostas',
                'modoMax': 'maxAlex',
                'super': 'corteCostas',
                'superSDM': 'corteCostasSDM'}.get(
                    tipo, tipo)
    return tipo


casos = [(n, a, t) for n in LUTADORES
         for a in (False, True) for t in TIPOS]
matriz = {(n, a, t): tipo_final(n, a, t)
          for n, a, t in casos}
novos_via_mapa = {'corte', 'impactoCorte', 'tauntAlex',
                  'sumicoCostas', 'maxAlex',
                  'corteCostas', 'corteCostasSDM'}
confere(f'matriz {len(casos)} casos: novo so dele',
        all(v not in novos_via_mapa or
            (n == 'ALEX' and not a)
            for (n, a, t), v in matriz.items()))
confere('Assombrado copiando Alex segue generico',
        all(matriz[('ALEX', True, t)] == t
            for t in TIPOS))
confere('outros intactos na matriz',
        all(matriz[(n, a, t)] == t or
            (n, t) in [('PIU', 'taunt'),
                        ('DARKNESS', 'soco'),
                        ('DARKNESS', 'chute')] or
            n in ('BATUTA', 'NUSCAS')
            for n, a, t in casos if n != 'ALEX'))

# --- disparos host com gate ---
confere('especial dele com som+cortes, resto igual',
        'somLutador(l, "avancoBaixo",' in KT and
        'else somLutador(l, "especial",' in KT)
confere('frente x recuo dele diferentes',
        '"avancoFrente"' in KT and
        '"sumicoRecuo"' in KT and
        'else somLutador(l,\n            if (tipo == 7) '
        '"especial" else "dash", 0.65f)' in KT)
confere('unico dele cortes saida+chegada',
        KT.count('cortesSecos(l.x,\n                    '
                 'CHAO - 150f, l.virado, 7, 1f)') == 2)
confere('selecao/vitoria dele, resto igual',
        '"selecionarAlex"' in KT and
        'else if (l.def.nome == "ALEX" && '
        '!l.assombrado)' in KT and
        'else somEfeito(l.def.nome, "vitoria", volume)'
        in KT)
confere('entrada dele 1x/round com cortes',
        'entradaSomAlex1 = false; '
        'entradaSomAlex2 = false' in KT and
        'somLutador(l, "entradaAlex")' in KT)
confere('super dele cortes na chegada pelas costas',
        'cortesSecos(l.x,\n                        '
        'CHAO - 150f - l.y, l.virado,\n'
        '                        10, 1.3f)' in KT)
confere('cutscene vitoria/taunt/selecao dele',
        KT.count('"vitoriaAlex"') >= 5 and
        KT.count('"tauntAlex"') >= 4 and
        KT.count('"selecionarAlex"') >= 3)
confere('nenhuma somEfeito com string a mais',
        not re.search(r'somEfeito\("[A-Z]*",\s*'
                      r'"[a-zA-Z]*",\s*"', KT))
confere('sem campo novo de snapshot/PvP nesta leva',
        'sem campo novo' in KT[:KT.index('Mobile 0.112.0')])

# --- convidado/replay ---
snap = KT[KT.index('private fun pvpSonsDoSnapshot'):]
snap = snap[:snap.index('private fun pvpSnapshotValido')]
confere('convidado: especial/frente/recuo dele',
        'somLutador(l, "avancoBaixo",' in snap and
        'somLutador(l, "avancoFrente", 0.65f)' in snap and
        'somLutador(l, "sumicoRecuo", 0.65f)' in snap)
confere('convidado: unico nao soa no inicio',
        'l.def.nome == "MUSHI") &&' in snap and  # +Mushi v123  # +Piu v118
        'fun somUnicoAlexSnapshot' in snap and
        'pvpAlexUnicoSoou1 = somUnicoAlexSnapshot('
        in snap and 'l.decorridoAtaque() <' in snap)
confere('convidado: cortes saida anterior+chegada',
        'cortesSecos(xAnterior, CHAO - 150f,' in snap and
        'pvpAlexXAnterior1 = j1.x' in snap)
confere('convidado: entrada/vitoria dele',
        'somLutador(l, "entradaAlex")' in snap and
        # 0.126.0 convidado usa somVitoria(vencedor)
        'somVitoria(vencedorSom,' in snap and
        '"vitoriaAlex", volume)' in KT)
confere('convidado: contato limpo risca cortes',
        'cortesSecos(cx, cy, atacante.virado,' in KT)
confere('resets da inferencia dele (seek/PvP)',
        KT.count('pvpAlexXAnterior1 = -1f') >= 2 and
        'pvpAlexUnicoSoou1 = false' in KT)

# --- efeito visual corte/trilha ---
confere('corte seco tipo 8 (spawn/update/desenho)',
        'private fun cortesSecos' in KT and
        '8 corte seco' in KT and
        'corte seco (0.113.0): risco' in KT)
confere('cortes no contato limpo host+convidado',
        KT.count('cortesSecos(contatoX, contatoY,') == 1
        and 'cortesSecos(cx, cy, atacante.virado,' in KT
        and '!defendeu && !escudado &&' in KT)
confere('trilha de corte so dele, generico intacto',
        'private fun desenharTrilhaCorte' in KT and
        'desenharTrilhaCorte(c, l, altura, s,' in KT and
        'desenharTrilhaSamambaia(c, l, altura, s,' in KT)
confere('sem fogo/projetil nos tipos dele',
        'sem fogo' in KT and
        '"avancoBaixo" -> { dur = 0.34' in KT)

# --- mecanica intacta ---
confere('dano/alcance avanco e unico intactos',
        'l.golpeDano = l.def.danoEspecial * if (forte) 1.5f else 1f'
        in KT and '"ALEX" -> 0.30f' in KT and
        '"ALEX" -> listOf(16f, 6f, 56f, 23.5f)' in KT)
confere('super canonico 70/SDM intactos',
        'if (l.energia < 70f)' in KT and
        'l.superSDM = l.vida * 4f <= l.vidaMaxAtual()'
        in KT)
confere('total clips/subquadros 5984/389',
        '5984 subquadros em 389 clips' in KT)

# --- simulacao PCM (espelho do ramo dele) ---
SR = 22050
NOTAS = {'sumicoCostas': [1.0, 1.335, 1.782, 2.0, 1.0, 0.75],
         'tauntAlex': [1.0, 1.26, 1.5, 1.782, 2.378,
                       1.782, 1.5, 2.0],
         'vitoriaAlex': [1.0, 1.26, 1.5, 2.0, 1.782, 2.378],
         'corteCostas': [0.5, 0.75, 1.0, 1.5, 2.0]}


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
        corte = (cru - suave) * barriga * \
            (0.62 if tipo == 'corte' else 0.42)
        fase_a += (220.0 * 3.4 * mult +
                   320.0 * barriga) / SR
        fio = math.sin(2 * math.pi * fase_a) * \
            (0.06 if tipo in ('corte', 'impactoCorte')
             else 0.13) * (0.35 + 0.65 * barriga)
        estalo = cru * math.exp(-t * 68.0) * 0.40 \
            if tipo == 'impactoCorte' else 0.0
        reverso = suave * 0.55 * u ** 1.6 * \
            (1.0 if u < 0.72 else 0.25) \
            if tipo in ('sumicoCostas', 'sumicoRecuo') \
            else 0.0
        extra = corte + fio + estalo + reverso
        queda = (1.0 - u) ** (1.25 if tipo ==
                              'impactoCorte' else 0.85)
        v = extra * min(1.0, t / 0.006) * \
            (0.40 + 0.60 * queda)
        saida.append(0.82 * math.tanh(v / 0.82))
    return saida


for tipo, dur, f0, f1 in [
        ('corte', 0.15, 3.0, 1.1),
        ('impactoCorte', 0.29, 1.5, 0.42),
        ('avancoBaixo', 0.34, 1.4, 3.1),
        ('avancoFrente', 0.30, 1.8, 3.4),
        ('sumicoRecuo', 0.32, 3.2, 0.7),
        ('sumicoCostas', 0.60, 1, 1),
        ('tauntAlex', 0.92, 1, 1),
        ('vitoriaAlex', 1.00, 1, 1),
        ('corteCostas', 0.80, 1, 1)]:
    pcm = simula(tipo, dur, f0, f1)
    pico = max(abs(x) for x in pcm)
    rms = math.sqrt(sum(x * x for x in pcm) / len(pcm))
    confere(f'PCM {tipo}: audivel, sem clip',
            0.02 < rms and pico <= 0.82,
            f'rms={rms:.3f} pico={pico:.3f} '
            f'amostras={len(pcm)}')

print(f'\n{total - len(falhas)}/{total} OK'
      + (f' -- FALHAS: {falhas}' if falhas else ''))
raise SystemExit(1 if falhas else 0)
