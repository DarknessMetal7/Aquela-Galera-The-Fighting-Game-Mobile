#!/usr/bin/env python3
"""PIU 5/6: SONS/EFEITOS DELE + CONVIDADO (0.118.0).

Timbre era triangular generica de menu (forma
3), whiff/impacto/entrada/vitoria/selecao/MAX
genericos, especial/frente/recuo/super no
especial/dash de sempre e trilha compartilhada
com o Nuscas. Bugs reais: taunt/unico so no
"pato" puro (bocejo+rima mortos), Assombrado
copiando grasnava sem gate e o convidado soava
o unico no inicio e de novo na conversao 6->4.
Treze tipos novos so do Piu de verdade (gate
!assombrado; Assombrado segue generico/
assinatura antiga, excecao so os clips limpos
sem teclado/notas), timbre forma 8 bounce,
quack no fecho do taunt/unico/entrada + idle
raro, aneis de bounce tipo 9, trilha de
bounce e paridade do convidado/replay por
inferencia do snapshot, sem campo novo. Parse
na fonte + matriz + simulacao numerica do PCM
e da inferencia do unico (espelho, nao e o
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


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v131) (pino v130) (pino v129) (pino v128) (pino v126) (pino v125) (pino v124) (pino v123) (pino v122) (pino v121) (pino v119) (pino v118) (pino v132) (sem declarar 1.0)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)

NOVOS = ['rodadoPiu', 'impactoRodado',
         'rodadoEspecial', 'rodadoFrente',
         'tropecoRecuo', 'unicoPiu', 'tauntPiu',
         'entradaPiu', 'vitoriaPiu',
         'selecionarPiu', 'maxPiu', 'beatFinal',
         'beatFinalSDM']

# --- timbre/aura ---
confere('timbre dele forma 8 bounce',
        '"PIU" -> TimbreSom(659.3, 8, 0.45, 0.20)'
        in KT and '8 bounce do Piu' in KT and
        '8 -> { // bounce' in KT)
confere('aura azul-ceu dele, sem roxo do Darkness',
        'Color.rgb(29, 78, 216), Color.rgb(24, 24, 32), '
        'Color.rgb(56, 189, 248)' in KT)
confere('timbres dos outros intactos',
        '"BATUTA" -> TimbreSom(73.4, 1, 0.55, 0.55)'
        in KT and
        '"NUSCAS" -> TimbreSom(261.6, 6, 0.45, 0.80)'
        in KT and
        '"ALEX" -> TimbreSom(220.0, 7, 0.55, 0.55)'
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
        flags.get('PIU') == BASE6 | set(NOVOS),
        str(sorted(flags.get('PIU', ()))))
confere('assinatura Nuscas/Alex intactas (6+13)',
        len(flags.get('NUSCAS', ())) == 19 and
        len(flags.get('ALEX', ())) == 19)
confere('assinatura Batuta intacta (6+12)',
        len(flags.get('BATUTA', ())) == 18)
for nome in ['DARKNESS']:  # MUSHI cresceu na v123 (6+14):
    confere(f'assinatura {nome} = 6 antigos + 4 '
            'novos (v126)',
            flags.get(nome) == BASE6 | {
                'entradaDarkness', 'vitoriaDarkness',
                'selecionarDarkness', 'maxDarkness'})
confere('Assombrado SEM assinatura',
        'ASSOMBRADO' not in flags)

# --- duracoes ---
DUR = {}
for tipo in NOVOS + ['soco', 'chute', 'taunt', 'unico',
                     'vitoria', 'selecionar', 'modoMax',
                     'acerto', 'especial', 'super',
                     'superSDM', 'pato']:
    m = re.search(r'"' + tipo + r'" -> \{ dur = '
                  r'([\d.]+)( \+ ([\d.]+) \* forca)?', KT)
    DUR[tipo] = (float(m.group(1)),
                 float(m.group(3)) if m.group(3) else 0.0) \
        if m else None
confere('13 tipos novos na tabela',
        all(DUR[t] for t in NOVOS), str(DUR))
confere('rodado no vazio entre soco e chute',
        DUR['soco'][0] < DUR['rodadoPiu'][0] <
        DUR['chute'][0])
confere('impacto de bounce cresce com a forca',
        DUR['impactoRodado'] == (0.17, 0.14))
confere('taunt/unico dele respiram com quack',
        DUR['tauntPiu'][0] == 0.92 and
        DUR['unicoPiu'][0] == 0.80 and
        DUR['tauntPiu'][0] > DUR['pato'][0] and
        DUR['vitoriaPiu'][0] > DUR['vitoria'][0] and
        DUR['selecionarPiu'][0] >
        DUR['selecionar'][0] and
        DUR['maxPiu'][0] > DUR['modoMax'][0])
confere('super beat final/SDM mais longos',
        DUR['beatFinal'][0] > DUR['super'][0]
        and DUR['beatFinalSDM'][0] >
        DUR['beatFinal'][0])
confere('motivos dele (unico/taunt/entrada/vitoria/'
        'selecao/super)',
        all(f'"{t}" -> doubleArrayOf' in KT for t in
            ['unicoPiu', 'tauntPiu', 'entradaPiu',
             'vitoriaPiu', 'selecionarPiu',
             'beatFinal', 'beatFinalSDM']))
confere('ramo beat + rima + tropeco + quack',
        'beat sintetizado' in KT and
        'sem\n                        // sample de terceiros'
        in KT and 'chiado de tenis tropecando' in KT
        and 'Quack-quack de pato no fecho' in KT and
        'sem voz imitada' in KT)
confere('quack so taunt/unico/entrada (+idle raro)',
        'tipo == "tauntPiu" ||' in KT and
        'tipo == "unicoPiu" ||' in KT and
        'tipo == "entradaPiu") &&' in KT and
        'u >= 0.72' in KT and
        'somLutador(l, "pato", volumeMult = 0.45f)'
        in KT)
confere('barriga/queda incluem rodado/impacto dele',
        'tipo == "rodadoPiu"' in KT and
        '"impactoRodado", "impactoJudo",' in KT)

# --- somLutador + matriz ---
trecho = KT[KT.index('private fun somLutador'):]
trecho = trecho[:trecho.index('\n    /**', 10)]
for regra in ['(tipo == "soco" || tipo == "chute") ->\n'
              '                "rodadoPiu"',
              'tipo == "acerto" -> "impactoRodado"',
              'tipo == "taunt" -> "tauntPiu"',
              'tipo == "unico" -> "unicoPiu"',
              'tipo == "modoMax" -> "maxPiu"',
              'tipo == "super" -> "beatFinal"',
              'tipo == "superSDM" -> "beatFinalSDM"']:
    confere(f'somLutador mapeia {regra.split("->")[-1].strip()}',
            regra in trecho)
confere('7 regras dele com gate !assombrado',
        trecho.count('l.def.nome == "PIU" && '
                     '!l.assombrado') == 7)
confere('garra/pesado/giro/corte intactos',
        '-> "garra"' in trecho and '-> "pesado"' in trecho
        and '-> "giro"' in trecho and '-> "corte"' in trecho)
confere('pato puro saiu do somLutador (so idle)',
        '"pato"' not in trecho)

LUTADORES = ['DARKNESS', 'BATUTA', 'NUSCAS', 'PIU',
             'MUSHI', 'ALEX', 'ASSOMBRADO']
TIPOS = ['soco', 'chute', 'acerto', 'taunt', 'unico',
         'modoMax', 'super', 'superSDM', 'especial',
         'dash', 'defesa', 'pulo', 'passo', 'pouso']


def tipo_final(nome, assombrado, tipo):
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
    if nome == 'PIU' and not assombrado:
        return {'soco': 'rodadoPiu', 'chute': 'rodadoPiu',
                'acerto': 'impactoRodado',
                'taunt': 'tauntPiu',
                'unico': 'unicoPiu',
                'modoMax': 'maxPiu',
                'super': 'beatFinal',
                'superSDM': 'beatFinalSDM'}.get(
                    tipo, tipo)
    return tipo


casos = [(n, a, t) for n in LUTADORES
         for a in (False, True) for t in TIPOS]
matriz = {(n, a, t): tipo_final(n, a, t)
          for n, a, t in casos}
novos_via_mapa = {'rodadoPiu', 'impactoRodado',
                  'tauntPiu', 'unicoPiu', 'maxPiu',
                  'beatFinal', 'beatFinalSDM'}
confere(f'matriz {len(casos)} casos: novo so dele',
        all(v not in novos_via_mapa or
            (n == 'PIU' and not a)
            for (n, a, t), v in matriz.items()))
confere('Assombrado copiando Piu segue generico',
        all(matriz[('PIU', True, t)] == t
            for t in TIPOS))
confere('outros intactos na matriz',
        all(matriz[(n, a, t)] == t or
            (n, t) in [('DARKNESS', 'soco'),
                       ('DARKNESS', 'chute')] or
            n in ('BATUTA', 'NUSCAS', 'ALEX')
            for n, a, t in casos if n != 'PIU'))

# --- disparos host com gate ---
confere('especial dele com som+aneis, resto igual',
        'somLutador(l, "rodadoEspecial",' in KT and
        'else somLutador(l, "especial",' in KT)
confere('frente x recuo dele diferentes',
        '"rodadoFrente"' in KT and
        '"tropecoRecuo"' in KT and
        'else somLutador(l,\n            if (tipo == 7) '
        '"especial" else "dash", 0.65f)' in KT)
confere('unico dele aneis so de verdade',
        'if (!l.assombrado) aneisBounce(l.x,' in KT and
        'somLutador(l, "unico")' in KT)
confere('idle quack com gate !assombrado',
        'if (l.def.nome != "PIU" || l.assombrado)'
        in KT)
confere('selecao/vitoria dele, resto igual',
        '"selecionarPiu"' in KT and
        'else if (l.def.nome == "PIU" && '
        '!l.assombrado)' in KT and
        'else somEfeito(l.def.nome, "vitoria", volume)'
        in KT)
confere('entrada dele 1x/round com aneis',
        'entradaSomPiu1 = false; '
        'entradaSomPiu2 = false' in KT and
        'somLutador(l, "entradaPiu")' in KT)
confere('cutscene vitoria/taunt/selecao dele',
        KT.count('"vitoriaPiu"') >= 5 and
        KT.count('"tauntPiu"') >= 6 and
        KT.count('"selecionarPiu"') >= 3)
confere('nenhuma somEfeito com string a mais',
        not re.search(r'somEfeito\("[A-Z]*",\s*'
                      r'"[a-zA-Z]*",\s*"', KT))
confere('sem campo novo de snapshot/PvP nesta leva',
        'sem campo' in KT[:KT.index('Mobile 0.117.0')])

# --- convidado/replay ---
snap = KT[KT.index('private fun pvpSonsDoSnapshot'):]
snap = snap[:snap.index('private fun pvpSnapshotValido')]
confere('convidado: especial/frente/recuo dele',
        'somLutador(l, "rodadoEspecial",' in snap and
        'somLutador(l, "rodadoFrente", 0.65f)' in snap and
        'somLutador(l, "tropecoRecuo", 0.65f)' in snap)
confere('convidado: unico nao soa no inicio',
        'l.def.nome == "MUSHI") &&' in snap and  # +Mushi v123
        'fun somUnicoPiuSnapshot' in snap and
        'pvpPiuUnicoSoou1 = somUnicoPiuSnapshot('
        in snap and 'l.dancaT > 0f' in snap)
confere('convidado: conversao 6->4 sem duplicar',
        'anterior == 6 &&' in snap and
        'nao taunt de verdade' in snap)
confere('convidado: entrada/vitoria dele',
        'somLutador(l, "entradaPiu")' in snap and
        # 0.126.0 convidado usa somVitoria(vencedor)
        'somVitoria(vencedorSom,' in snap and
        '"vitoriaPiu", volume)' in KT)
confere('convidado: contato limpo solta aneis',
        'aneisBounce(cx, cy, atacante.virado,' in KT)
confere('resets da inferencia dele (seek/PvP)',
        KT.count('pvpPiuUnicoSoou1 = false') >= 2 and
        'pvpPiuUnicoSoou1 = (j1.ataque == 6 &&' in KT)


# simulacao da inferencia do unico (espelho)
def unico_snapshot(ataque, decorrido, startup, danca,
                   ja_soou):
    no_efeito = (ataque == 6 and decorrido >= startup) \
        or (ataque == 4 and danca > 0)
    if not no_efeito:
        return False, False
    return True, not ja_soou


seq = [(6, 0.0, 0.096, 0.0), (6, 0.05, 0.096, 0.0),
       (4, 0.12, 0.096, 0.68), (4, 0.3, 0.096, 0.5),
       (0, 0.0, 0.096, 0.0), (4, 0.1, 0.1, 0.0)]
soou, sons = False, 0
for ataque, dec, start, danca in seq:
    soou, tocou = unico_snapshot(ataque, dec, start,
                                 danca, soou)
    sons += 1 if tocou else 0
confere('inferencia unico: 1 som no efeito, '
        'taunt real nao confunde', sons == 1,
        f'sons={sons}')

# --- efeito visual aneis/trilha ---
confere('anel de bounce tipo 9 (spawn/update/desenho)',
        'private fun aneisBounce' in KT and
        '9 anel de bounce' in KT and
        'anel de bounce (0.118.0)' in KT)
confere('aneis no contato limpo host+convidado',
        KT.count('aneisBounce(contatoX, contatoY,') == 1
        and 'aneisBounce(cx, cy, atacante.virado,' in KT
        and '!defendeu && !escudado &&' in KT)
confere('trilha de bounce so dele, generico intacto',
        'private fun desenharTrilhaBounce' in KT and
        'desenharTrilhaBounce(c, l, altura, s,' in KT and
        'desenharTrilhaSamambaia(c, l, altura, s,' in KT
        and 'desenharRastroPe(c, altura, s, intSmear,'
        in KT)
confere('sem teclado/nota nos tipos dele',
        'sem teclado, sem nota solta' in KT and
        '"rodadoEspecial" -> { dur = 0.44' in KT)

# --- mecanica intacta ---
confere('dano/alcance rodado e unico intactos',
        'l.golpeDano = (if (forte) 16f else 11f) *'
        in KT and '"PIU" -> 0.8f' in KT and
        '"PIU" -> listOf(12f, 24f, 58f, 22.984f)'
        in KT)
confere('super canonico 70/SDM intactos',
        'if (l.energia < 70f)' in KT and
        'l.superSDM = l.vida * 4f <= l.vidaMaxAtual()'
        in KT and '"PIU" -> "BEAT FINAL DA TURMA"'
        in KT)
confere('total clips/subquadros 5984/389',
        '5984 subquadros em 389 clips' in KT)

# --- simulacao PCM (espelho do ramo dele) ---
SR = 22050
NOTAS = {'unicoPiu': [1.0, 1.26, 1.5, 1.26, 1.782, 1.5],
         'tauntPiu': [0.75, 0.67, 0.75, 1.0, 1.26,
                      1.5, 1.26, 1.0],
         'vitoriaPiu': [1.0, 1.335, 1.5, 1.782, 1.5, 2.0],
         'beatFinal': [0.5, 0.75, 1.0, 1.5, 2.0]}


def simula(tipo, dur, f0=1.0, f1=1.0):
    total_am = int(SR * dur)
    semente, suave, fase_a, fase_g = 22222, 0.0, 0.0, 0.0
    saida = []
    notas = NOTAS.get(tipo, [])
    passos = 8
    rima = [523.3, 587.3, 659.3, 587.3, 784.0, 659.3,
            587.3, 523.3]
    forca_beat = {'rodadoPiu': 0.35,
                  'impactoRodado': 0.50}.get(tipo, 1.0)
    for i in range(total_am):
        t, u = i / SR, i / total_am
        semente = (semente * 1103515245 + 12345) \
            & 0x7fffffff
        cru = semente / 1073741824.0 - 1.0
        suave += (cru - suave) * 0.22
        passo_dur = dur / passos
        passo = min(passos - 1, int(u * passos))
        t_passo = t - passo * passo_dur
        bumbo = math.sin(2 * math.pi *
                         (48 + 104 * math.exp(
                             -t_passo * 38)) * t_passo) \
            * math.exp(-t_passo * 22) \
            if passo in (0, 3, 6) else 0.0
        caixa = (cru * 0.8 + suave * 0.5) * \
            math.exp(-t_passo * 40) \
            if passo in (2, 6) else 0.0
        chimbal = (cru - suave) * math.exp(-t_passo * 95)
        baixo = math.sin(2 * math.pi * 55 * t) * \
            math.exp(-t_passo * 14) * 0.42 \
            if passo in (0, 3) else 0.0
        rima_v = 0.0
        if tipo not in ('rodadoPiu', 'impactoRodado',
                        'tropecoRecuo'):
            fase_a += rima[passo % len(rima)] / SR
            rima_v = (math.sin(2 * math.pi * fase_a) +
                      0.42 * math.sin(
                          4 * math.pi * fase_a)) * \
                math.exp(-t_passo * 30) * 0.34
        rodado = 0.0
        if tipo in ('rodadoPiu', 'impactoRodado',
                    'rodadoEspecial', 'rodadoFrente',
                    'tropecoRecuo'):
            rodado = suave * math.sin(math.pi * u) * 0.50
            if tipo == 'impactoRodado':
                rodado += cru * math.exp(-t * 62) * 0.40
        quack = 0.0
        if tipo in ('tauntPiu', 'unicoPiu',
                    'entradaPiu') and u >= 0.72:
            local_q = (u - 0.72) / 0.28
            tq = local_q * 2 if local_q < 0.5 \
                else (local_q - 0.5) * 2
            env_q = math.sin(math.pi * tq) ** 0.7
            freq_q = 540 - 260 * tq + 26 * math.sin(
                2 * math.pi * 43 * t)
            fase_g += freq_q / SR
            quack = math.tanh(
                1.9 * math.sin(2 * math.pi * fase_g) +
                0.95 * math.sin(2 * math.pi * fase_g * 2.76) +
                0.5 * math.sin(2 * math.pi * fase_g * 4.13)) \
                * env_q * 0.72
        extra = (bumbo * 0.58 + caixa * 0.36 +
                 chimbal * (0.22 if passo % 2 else 0.12) +
                 baixo + rima_v) * forca_beat + \
            rodado + quack
        queda = (1.0 - u) ** (1.25 if tipo ==
                              'impactoRodado' else 0.85)
        v = extra * min(1.0, t / 0.006) * \
            (0.40 + 0.60 * queda)
        saida.append(0.82 * math.tanh(v / 0.82))
    return saida


for tipo, dur in [('rodadoPiu', 0.19),
                  ('impactoRodado', 0.31),
                  ('rodadoEspecial', 0.44),
                  ('tropecoRecuo', 0.34),
                  ('unicoPiu', 0.80),
                  ('tauntPiu', 0.92),
                  ('entradaPiu', 0.66),
                  ('vitoriaPiu', 1.02),
                  ('beatFinal', 0.82)]:
    pcm = simula(tipo, dur)
    pico = max(abs(x) for x in pcm)
    rms = math.sqrt(sum(x * x for x in pcm) / len(pcm))
    confere(f'PCM {tipo}: audivel, sem clip',
            0.02 < rms and pico <= 0.82,
            f'rms={rms:.3f} pico={pico:.3f} '
            f'amostras={len(pcm)}')

# quack presente no fecho do taunt/unico/entrada
for tipo, dur in [('tauntPiu', 0.92), ('unicoPiu', 0.80),
                  ('entradaPiu', 0.66)]:
    pcm = simula(tipo, dur)
    fecho = pcm[int(len(pcm) * 0.78):int(len(pcm) * 0.95)]
    rms_fecho = math.sqrt(
        sum(x * x for x in fecho) / len(fecho))
    confere(f'quack audivel no fecho do {tipo}',
            rms_fecho > 0.05, f'rms_fecho={rms_fecho:.3f}')

print(f'\n{total - len(falhas)}/{total} OK'
      + (f' -- FALHAS: {falhas}' if falhas else ''))
raise SystemExit(1 if falhas else 0)
