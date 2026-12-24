#!/usr/bin/env python3
"""MUSHI 6/6: SONS/EFEITOS DELE + CONVIDADO (0.123.0).

Timbre era a quadrada compartilhada com o Batuta
(forma 1), whiff/impacto/defesa/entrada/vitoria/
selecao/MAX genericos, projecao/queda/avanco/
postura/super no especial/dash de sempre e a
aura/trilha ainda ciano eletrico do tema raio
(cunha pesada sem gate de Assombrado, aviso
CONTRA-ATAQUE azul). Catorze tipos novos so do
Mushi de verdade (gate !assombrado; Assombrado
segue generico/assinatura antiga, excecao so o
clip limpo de vitoria, sem raio), timbre forma 9
tatame, aura vermelha da camiseta, aneis de
tatame tipo 10, trilha de projecao, leitura da
postura e paridade do convidado/replay por
inferencia do snapshot, sem campo novo. Parse na
fonte + matriz + simulacao numerica do PCM e da
inferencia do unico (espelho, nao e o aparelho).
Sem Java/Kotlin local: nao e o APK.
"""
import math
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
BAK = (RAIZ / 'tools/'
       'MainActivity-antes-v123-mushi-som.kt.bak').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
falhas, total = [], 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') + f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v131) (pino v130) (pino v129) (pino v128) (pino v126) (pino v125) (pino v124) (pino v132) (sem declarar 1.0)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)

NOVOS = ['palmaJudo', 'impactoJudo', 'defesaJudo',
         'projecaoJudo', 'avancoAgarrao',
         'posturaRecuo', 'unicoMushi', 'tauntMushi',
         'entradaMushi', 'vitoriaMushi',
         'selecionarMushi', 'maxMushi', 'judoLonge',
         'judoLongeSDM']

# --- prova do estado anterior no backup ---
confere('backup: timbre quadrada do Batuta (forma 1)',
        '"MUSHI" -> TimbreSom(196.0, 1, 0.65, 0.60)'
        in BAK)
confere('backup: aura ciano eletrico do raio',
        'Color.rgb(34, 211, 238),\n        pasta = "mushi"'
        in BAK)
confere('backup: nenhum tipo novo dele na tabela',
        all(f'"{t}" -> {{ dur' not in BAK
            for t in NOVOS))
confere('backup: cunha sem gate + aviso azul',
        'l.def.nome == "MUSHI" &&\n                '
        'l.ataque in listOf(3, 5, 6, 7, 10)' in BAK and
        '"CONTRA-ATAQUE!", x, baseY - altura - 29f * s,\n'
        '                24f * s, Color.rgb(125, 211, 252)'
        in BAK)
confere('backup: sem som de entrada/vitoria/'
        'selecao dele (clip ja existia)',
        'entradaSomMushi' not in BAK and
        'somLutador(l, "entradaMushi")' not in BAK and
        '"selecionarMushi"' not in BAK)

# --- timbre/aura ---
confere('timbre dele forma 9 tatame',
        '"MUSHI" -> TimbreSom(196.0, 9, 0.50, 0.55)'
        in KT and '9 tatame do Mushi' in KT and
        '9 -> { // tatame' in KT)
confere('aura vermelha da camiseta, sem ciano dele',
        'Color.rgb(185, 28, 28)' in KT and
        'Color.rgb(34, 211, 238),\n        pasta = "mushi"'
        not in KT)
confere('timbres dos outros intactos',
        '"BATUTA" -> TimbreSom(73.4, 1, 0.55, 0.55)'
        in KT and
        '"NUSCAS" -> TimbreSom(261.6, 6, 0.45, 0.80)'
        in KT and
        '"ALEX" -> TimbreSom(220.0, 7, 0.55, 0.55)'
        in KT and
        '"PIU" -> TimbreSom(659.3, 8, 0.45, 0.20)'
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
confere('assinatura dele = 6 antigos + 14 novos',
        flags.get('MUSHI') == BASE6 | set(NOVOS),
        str(sorted(flags.get('MUSHI', ()))))
confere('assinatura Piu/Nuscas/Alex intactas (6+13)',
        len(flags.get('PIU', ())) == 19 and
        len(flags.get('NUSCAS', ())) == 19 and
        len(flags.get('ALEX', ())) == 19)
confere('assinatura Batuta intacta (6+12)',
        len(flags.get('BATUTA', ())) == 18)
confere('assinatura Darkness = 6 antigos + 4 '
        'novos (v126)',
        flags.get('DARKNESS') == BASE6 | {
            'entradaDarkness', 'vitoriaDarkness',
            'selecionarDarkness', 'maxDarkness'})
confere('Assombrado SEM assinatura',
        'ASSOMBRADO' not in flags)

# --- duracoes ---
DUR = {}
for tipo in NOVOS + ['soco', 'chute', 'taunt', 'unico',
                     'vitoria', 'selecionar', 'modoMax',
                     'acerto', 'defesa', 'especial',
                     'super', 'superSDM']:
    m = re.search(r'"' + tipo + r'" -> \{ dur = '
                  r'([\d.]+)( \+ ([\d.]+) \* forca)?', KT)
    DUR[tipo] = (float(m.group(1)),
                 float(m.group(3)) if m.group(3) else 0.0) \
        if m else None
confere('14 tipos novos na tabela',
        all(DUR[t] for t in NOVOS), str(DUR))
confere('palma no vazio entre soco e chute',
        DUR['soco'][0] < DUR['palmaJudo'][0] <
        DUR['chute'][0])
confere('impacto de tatame cresce com a forca',
        DUR['impactoJudo'] == (0.19, 0.15))
confere('defesa dele mais longa que a generica',
        DUR['defesaJudo'][0] > DUR['defesa'][0])
confere('taunt/unico dele respiram (16 passos)',
        DUR['tauntMushi'][0] == 0.96 and
        DUR['unicoMushi'][0] == 0.78 and
        'tipo == "tauntMushi")) 16 else 8' in KT)
confere('vitoria/selecao/MAX dele mais longos',
        DUR['vitoriaMushi'][0] > DUR['vitoria'][0] and
        DUR['selecionarMushi'][0] >
        DUR['selecionar'][0] and
        DUR['maxMushi'][0] > DUR['modoMax'][0])
confere('super judo longe/SDM mais longos',
        DUR['judoLonge'][0] > DUR['super'][0] and
        DUR['judoLongeSDM'][0] > DUR['judoLonge'][0] and
        DUR['judoLongeSDM'][0] > DUR['superSDM'][0])
confere('motivos dele (unico/taunt/entrada/vitoria/'
        'selecao/super)',
        all(f'"{t}" -> doubleArrayOf' in KT for t in
            ['unicoMushi', 'tauntMushi', 'entradaMushi',
             'vitoriaMushi', 'selecionarMushi',
             'judoLonge', 'judoLongeSDM']))
confere('ramo baque + pano + falante/birra',
        'Baque de tatame' in KT and
        'Pegada de pano' in KT and
        'birra manhosa descendo' in KT and
        'extra = fala + baque + pano' in KT)
confere('barriga/queda incluem palma/impacto dele',
        '"impactoJudo",\n                "defesaJudo" '
        '-> 1.25' in KT and
        'tipo == "palmaJudo" ||' in KT and
        'tipo == "posturaRecuo")' in KT)

# --- somLutador: mapeamento + matriz ---
regras = re.findall(
    r'l\.def\.nome == "MUSHI" && !l\.assombrado &&\s*'
    r'\(?tipo == "(\w+)"(?: \|\| tipo == "(\w+)")?\)?'
    r'\s*->\s*"(\w+)"', KT)
confere('8 regras dele com gate !assombrado',
        len(regras) == 8, str(regras))
MAPA = {}
for a, b, destino in regras:
    MAPA[a] = destino
    if b:
        MAPA[b] = destino
confere('mapa whiff/impacto/defesa/taunt/unico/MAX/'
        'super/SDM',
        MAPA == {'soco': 'palmaJudo',
                 'chute': 'palmaJudo',
                 'acerto': 'impactoJudo',
                 'defesa': 'defesaJudo',
                 'taunt': 'tauntMushi',
                 'unico': 'unicoMushi',
                 'modoMax': 'maxMushi',
                 'super': 'judoLonge',
                 'superSDM': 'judoLongeSDM'}, str(MAPA))
confere('garra/pesado/giro/corte/rodado intactos',
        '"garra"' in KT and '"pesado"' in KT and
        '"giro"' in KT and '"corte"' in KT and
        '"rodadoPiu"' in KT)

NOMES = ['DARKNESS', 'BATUTA', 'NUSCAS', 'PIU',
         'MUSHI', 'ALEX', 'ASSOMBRADO']
TIPOS = ['soco', 'chute', 'acerto', 'defesa', 'taunt',
         'unico', 'modoMax', 'super', 'superSDM',
         'especial', 'dash', 'passo', 'pulo', 'pouso']


def som_final(nome, assombrado, tipo):
    # espelho do somLutador pros tipos desta leva
    if nome == 'MUSHI' and not assombrado:
        return MAPA.get(tipo, tipo)
    return tipo


casos = [(n, a, t) for n in NOMES
         for a in (False, True) for t in TIPOS]
novos_so_dele = all(
    som_final(n, a, t) not in NOVOS
    for n, a, t in casos
    if not (n == 'MUSHI' and not a))
confere(f'matriz {len(casos)} casos: novo so dele',
        novos_so_dele)
confere('Assombrado copiando Mushi segue generico',
        all(som_final('MUSHI', True, t) == t
            for t in TIPOS))
confere('outros intactos na matriz',
        all(som_final(n, a, t) == t
            for n, a, t in casos if n != 'MUSHI'))

# --- disparo host ---
confere('especial dele com som+baque, resto igual',
        'baqueTatame(l.x + l.virado * 42f,' in KT and
        'somLutador(l, "projecaoJudo",' in KT and
        'somLutador(l, "rodadoEspecial",' in KT)
confere('frente x recuo dele diferentes',
        'if (tipo == 7) "avancoAgarrao"\n'
        '                else "posturaRecuo", 0.65f'
        in KT)
confere('unico dele baque so de verdade',
        'if (!l.assombrado) baqueTatame(l.x,\n'
        '                    CHAO - 60f, l.virado, 7, 1f)'
        in KT)
confere('contra-ataque projeta com baque dele',
        'if (!alvo.assombrado) baqueTatame(\n'
        '                atacante.x, CHAO - 90f, '
        'alvo.virado,' in KT)
confere('selecao/vitoria dele, resto igual',
        '"selecionarMushi"' in KT and
        'somEfeito("MUSHI", "vitoriaMushi", volume)'
        in KT and '"selecionarPiu"' in KT)
confere('entrada dele 1x/round com baque',
        'entradaSomMushi1 = false; '
        'entradaSomMushi2 = false' in KT and
        KT.count('somLutador(l, "entradaMushi")') == 2)
confere('nenhuma somEfeito com string a mais',
        not re.search(r'somEfeito\("[A-Z]+",\s*'
                      r'"\w+",\s*"', KT))
confere('sem campo novo de snapshot/PvP nesta leva',
        'campo 60' not in KT and
        'pvpMushiUnicoSoou1' in KT)

# --- convidado/replay ---
confere('convidado: especial/frente/recuo dele',
        'somLutador(l, "projecaoJudo",\n'
        '                        if (l.ataque == 5) 1f '
        'else 0.7f)' in KT and
        'somLutador(l, "avancoAgarrao", 0.65f)' in KT and
        'somLutador(l, "posturaRecuo", 0.65f)' in KT)
confere('convidado: unico nao soa no inicio',
        'l.def.nome == "PIU" ||\n'
        '                        l.def.nome == "MUSHI") &&'
        in KT and
        'fun somUnicoMushiSnapshot' in KT)
confere('convidado: entrada/vitoria dele',
        KT.count('somLutador(l, "entradaMushi")') == 2 and
        # 0.126.0 convidado usa somVitoria(vencedor)
        'somVitoria(vencedorSom,' in KT and
        '"vitoriaMushi", volume)' in KT)
confere('convidado: contato limpo solta baque',
        'atacante.def.nome == "MUSHI" &&\n'
        '                    !atacante.assombrado &&' in KT
        and '!defendeu && !escudado &&' in KT)
confere('resets da inferencia dele (seek sem '
        'retroativo)',
        'pvpMushiUnicoSoou1 = j1.ataque == 6 &&' in KT and
        'pvpMushiUnicoSoou2 = somUnicoMushiSnapshot('
        in KT)


def infere_unico(sequencia):
    """Espelho: (ataque, decorrido>=startup) por
    snapshot; 1o snapshot so registra (seek)."""
    sons, ja_soou, primeiro = 0, False, True
    for ataque, no_efeito in sequencia:
        if primeiro:
            ja_soou = ataque == 6 and no_efeito
            primeiro = False
            continue
        if ataque != 6:
            ja_soou = False
            continue
        if ja_soou or not no_efeito:
            continue
        sons += 1
        ja_soou = True
    return sons


confere('inferencia unico: 1 som no efeito, seek '
        'mudo, interrompido mudo',
        infere_unico([(0, False), (6, False),
                      (6, True), (6, True),
                      (0, False)]) == 1 and
        infere_unico([(6, True), (6, True)]) == 0 and
        infere_unico([(0, False), (6, False),
                      (1, False)]) == 0)

# --- efeito visual/trilha/postura ---
confere('anel de tatame tipo 10 (spawn/update/'
        'desenho)',
        'private fun baqueTatame' in KT and
        '10 -> { e.vy *= max(0f, 1f - dt * 3f) }'
        in KT and '10 -> { // anel de tatame' in KT)
confere('baque no contato limpo host+convidado',
        KT.count('baqueTatame(') >= 10,
        f"chamadas={KT.count('baqueTatame(')}")
confere('trilha de judo so dele, generico intacto',
        'private fun desenharTrilhaJudo' in KT and
        'desenharTrilhaJudo(c, l, altura, s,' in KT and
        'desenharTrilhaBounce(c, l, altura, s,' in KT and
        'desenharRastroPe(c, altura, s, intSmear,'
        in KT)
confere('cunha ciano dele saiu; aviso vermelho',
        'Cunha pesada de ombro/agarrão do Mushi'
        not in KT and
        'else Color.rgb(248, 113, 113))' in KT)
confere('leitura da postura na janela real',
        'private fun desenharPosturaJudo' in KT and
        'l.contraT <= 0f || !l.noChao()) return' in KT and
        'desenharPosturaJudo(c, l,' in KT)
confere('sem raio/avental nos tipos dele',
        'sem raio, sem avental' in KT and
        '"projecaoJudo" -> { dur = 0.46' in KT)

# --- mecanica intacta ---
confere('dano/alcance projecao e unico intactos',
        'l.golpeDano = if (forte) 22f else 16f' in KT and
        'else -> 0.55f // MUSHI: postura' in KT and
        '"MUSHI" -> listOf(11f, 5f, 52f, 25f)' in KT)
confere('super canonico 70/SDM intactos',
        'l.energia -= 70f' in KT and
        'l.superSDM = l.vida * 4f <= l.vidaMaxAtual()'
        in KT and
        '"MUSHI" -> "JUDÔ QUE JOGA LONGE"' in KT and
        '0.15f, 0.15f, 0.20f' in KT)
confere('total clips/subquadros 5984/389',
        '5984 subquadros em 389 clips' in KT and
        len(re.findall(r'val CLIP_\w+ = ClipAnim',
                       KT)) == 389)

# --- simulacao PCM (espelho do ramo dele) ---
SR = 22050
SIL = {'tauntMushi': [392, 466, 415, 494, 440, 523,
                      466, 0, 0, 0, 587, 523, 466,
                      330, 392, 440],
       'unicoMushi': [392, 466, 440, 523, 0, 330,
                      392, 440]}
GOLPE = {'palmaJudo', 'impactoJudo', 'defesaJudo',
         'projecaoJudo', 'avancoAgarrao',
         'posturaRecuo'}
BAQUE = {'impactoJudo': 0.62, 'projecaoJudo': 0.55,
         'judoLonge': 0.55, 'judoLongeSDM': 0.55,
         'defesaJudo': 0.42, 'posturaRecuo': 0.42,
         'unicoMushi': 0.42, 'palmaJudo': 0.30,
         'avancoAgarrao': 0.30}


def simula(tipo, dur):
    total_am = int(SR * dur)
    semente, suave, fase_a = 22222, 0.0, 0.0
    saida = []
    silabas = SIL.get(
        tipo, [330, 392, 349, 392, 330, 0, 0, 0]
        if tipo in GOLPE else
        [392, 466, 440, 523, 466, 440, 392, 440])
    passos = 16 if tipo == 'tauntMushi' else 8
    for i in range(total_am):
        t, u = i / SR, i / total_am
        semente = (semente * 1103515245 + 12345) \
            & 0x7fffffff
        cru = semente / 1073741824.0 - 1.0
        suave += (cru - suave) * 0.22
        passo_dur = dur / passos
        passo = min(passos - 1, int(u * passos))
        t_passo = t - passo * passo_dur
        freq = silabas[passo % len(silabas)]
        birra = tipo == 'tauntMushi' and 10 <= passo <= 12
        amigo = (tipo == 'tauntMushi' and passo >= 13) \
            or (tipo == 'unicoMushi' and passo >= 5)
        deslize = 1 - 0.22 * (t_passo / passo_dur) \
            if birra else 1 + 0.14 * (t_passo / passo_dur) \
            if amigo else 1 - 0.10 * (t_passo / passo_dur)
        vibrato = 1 + 0.05 * math.sin(2 * math.pi * 17 * t) \
            if birra else 1.0
        fase_a += freq * deslize * vibrato / SR
        fala = 0.0 if freq <= 0 else math.tanh(
            1.7 * math.sin(2 * math.pi * fase_a) +
            0.8 * math.sin(2 * math.pi * fase_a * 2.76) +
            0.4 * math.sin(2 * math.pi * fase_a * 4.13)) \
            * math.exp(-t_passo * (26 if amigo else 44)) \
            * (0.36 if birra else 0.20 if tipo in GOLPE
               else 0.32)
        baque = math.sin(2 * math.pi *
                         (88 + 52 * math.exp(-t * 11)) * t) \
            * math.exp(-t * (16 if tipo in GOLPE else 9)) \
            * BAQUE.get(tipo, 0.22)
        pano = (cru - suave) * math.exp(-t_passo * 60) \
            * 0.30 if tipo in GOLPE else 0.0
        extra = fala + baque + pano
        queda = (1.0 - u) ** (1.25 if tipo in
                              ('impactoJudo',
                               'defesaJudo') else 0.85)
        v = extra * min(1.0, t / 0.006) * \
            (0.40 + 0.60 * queda)
        saida.append(0.82 * math.tanh(v / 0.82))
    return saida


for tipo, dur in [('palmaJudo', 0.18),
                  ('impactoJudo', 0.34),
                  ('defesaJudo', 0.16),
                  ('projecaoJudo', 0.46),
                  ('posturaRecuo', 0.40),
                  ('unicoMushi', 0.78),
                  ('tauntMushi', 0.96),
                  ('entradaMushi', 0.68),
                  ('vitoriaMushi', 1.04),
                  ('judoLonge', 0.84)]:
    pcm = simula(tipo, dur)
    pico = max(abs(x) for x in pcm)
    rms = math.sqrt(sum(x * x for x in pcm) / len(pcm))
    confere(f'PCM {tipo}: audivel, sem clip',
            0.02 < rms and pico <= 0.82,
            f'rms={rms:.3f} pico={pico:.3f} '
            f'amostras={len(pcm)}')

# pausa do taunt (passos 7-9) bem mais quieta que a
# birra/amigo: a leitura falante dele esta no som
pcm = simula('tauntMushi', 0.96)
n = len(pcm)
pausa = pcm[int(n * 7 / 16):int(n * 10 / 16)]
fecho = pcm[int(n * 13 / 16):]
rms_pausa = math.sqrt(sum(x * x for x in pausa) /
                      len(pausa))
rms_fecho = math.sqrt(sum(x * x for x in fecho) /
                      len(fecho))
confere('taunt: pausa quieta, amigo audivel no fecho',
        rms_fecho > rms_pausa * 1.5,
        f'pausa={rms_pausa:.3f} fecho={rms_fecho:.3f}')

print(f'\n{total - len(falhas)}/{total} OK'
      + (f' -- FALHAS: {falhas}' if falhas else ''))
raise SystemExit(1 if falhas else 0)
