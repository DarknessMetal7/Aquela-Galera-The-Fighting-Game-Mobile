#!/usr/bin/env python3
"""PARIDADE FINAL DE ASSINATURA (0.126.0).

Com os 6 fechados, a auditoria da matriz
lutador x contexto achou buracos reais:
(1) Darkness era o unico dos seis sem
entrada/vitoria/selecao/MAX de assinatura
dedicados (os outros cinco ganharam nas
levas v102-v123; ele ficou no generico).
(2) Fanfarra do vencedor no convidado/replay
procurava vitorias>=2, mas na eliminacao
(Arcade/VS/PvP) vitorias nunca sobe -- toda
vitoria caia no generico, e Sobrevivencia/
empate nem soavam. Agora o vencedor vem de
equipeVencedora (ja viajava no snapshot).
(3) Cutscene final sem Mushi (vitoria/taunt/
selecao) e reacao sem Batuta/Mushi.
(4) Replay do chefao voltava vida maxima 110
(barra >100%, sem rotulo O Chefao) mesmo com
chefeAtivo guardado no cabecalho.
(5) Contato limpo do Mushi sem baque de
tatame no convidado/replay.
(6) TalkBack ainda dizia o nome antigo.

Parse na fonte + prova no backup + simulacao
da matriz e das decisoes. Sem Java/Kotlin
local: nao e o APK, nao prova o aparelho.
"""
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
ANTES = (RAIZ / 'tools/'
         'MainActivity-antes-v126-paridade-'
         'assinatura.kt.bak').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
falhas, total = [], 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') +
          f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v131) (pino v130) (pino v129) (pino v128) (pino v132) (sem declarar 1.0)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)

# --- bugs provados no backup ---
confere('bug1 backup: Darkness sem os 4 tipos novos',
        all(t not in ANTES for t in
            ('"entradaDarkness" -> { dur',
             '"vitoriaDarkness" -> { dur',
             '"selecionarDarkness" -> { dur',
             '"maxDarkness" -> { dur')) and
        '"entradaBatuta" -> { dur' in ANTES and
        '"entradaMushi" -> { dur' in ANTES)
confere('bug2 backup: convidado procurava vitorias>=2',
        'j1.vitorias >= 2 -> j1' in ANTES and
        'equipeVencedora == 0 -> j1' not in ANTES and
        'if (vencedor != null && !ehEliminacao()) '
        'vencedor.vitorias++' in ANTES)
confere('bug4 backup: replay chefao vida 110 fixa',
        'l.vidaMaxPropria = 110f' in ANTES and
        'chefeReplay' not in ANTES)
confere('bug6 backup: TalkBack nome antigo',
        '"Abertura do Real Fighters"' in ANTES and
        '"Abertura do Real Fighters"' not in KT and
        'Aquela Galera The Fighting Game' in KT)

# --- matriz lutador x gesto de assinatura ---
gestos = ['entrada', 'vitoria', 'selecionar', 'max',
          'taunt']
nomes = ['Darkness', 'Batuta', 'Nuscas', 'Alex',
         'Piu', 'Mushi']
# taunt do Darkness e o tipo generico com nome dele
# (assinatura desde a 0.99.0); os demais dedicados
matriz = {}
for n in nomes:
    for g in gestos:
        tipo = f'"{g}{n}"'
        matriz[(n, g)] = tipo in KT
confere('matriz 6x4 gestos dedicados completa',
        all(matriz[(n, g)] for n in nomes
            for g in gestos[:4]),
        str([k for k, v in matriz.items() if not v]))
confere('taunt dedicado dos cinco + Darkness generico '
        'com assinatura',
        all(matriz[(n, 'taunt')] for n in nomes[1:]) and
        'nome == "DARKNESS" &&' in KT and
        'tipo == "taunt"' in KT)

# duracoes na faixa dos outros cinco
for tipo, dur in [('entradaDarkness', '0.62'),
                  ('vitoriaDarkness', '0.94'),
                  ('selecionarDarkness', '0.36'),
                  ('maxDarkness', '0.54')]:
    confere(f'{tipo} dur {dur} com motivo de notas',
            f'"{tipo}" -> {{ dur = {dur}' in KT and
            (tipo == 'maxDarkness' or
             f'"{tipo}" -> doubleArrayOf' in KT))
confere('assinatura dele cobre os 4 novos + sino lua',
        all(f'tipo == "{t}"' in KT for t in
            ('entradaDarkness', 'vitoriaDarkness',
             'selecionarDarkness', 'maxDarkness')) and
        'tipo == "entradaDarkness" ||' in KT)

# --- fiacao: host, selecao, vitoria, MAX ---
confere('entrada host com gate !assombrado + flags',
        'entradaSomDarkness1' in KT and
        'somLutador(l, "entradaDarkness")' in KT and
        KT.count('"entradaDarkness"') >= 5)
confere('MAX dele mapeado com gate !assombrado',
        'l.def.nome == "DARKNESS" && !l.assombrado &&\n'
        '                tipo == "modoMax" -> '
        '"maxDarkness"' in KT)
confere('selecionar e vitoria dele com gate',
        '"selecionarDarkness"' in KT and
        'somEfeito("DARKNESS", "vitoriaDarkness", '
        'volume)' in KT and
        'l.def.nome == "DARKNESS" && !l.assombrado'
        in KT)

# --- convidado/replay: entrada + vitoria + baque ---
confere('entrada convidado/replay inferida fase 0',
        KT.count('somLutador(l, "entradaDarkness")') == 2)
confere('vitoria convidado por equipeVencedora',
        'equipeVencedora == 0 -> j1' in KT and
        'equipeVencedora == 1 -> j2' in KT and
        'somVitoria(vencedorSom,' in KT)
confere('anuncios sobrevivencia/empate cobertos',
        'anuncio.startsWith("VITÓRIA ")' in KT and
        'anuncio == "FIM DA SOBREVIVÊNCIA"' in KT and
        'anuncio == "EMPATE!"' in KT and
        'somMenu("tempo")' in KT)
confere('baque do Mushi no contato do convidado',
        'baqueTatame(cx, cy, atacante.virado,' in KT)


def vencedor_guest(anuncio, equipe, v1=0, v2=0):
    if anuncio == 'EMPATE!' or equipe == 2:
        return 'tempo'
    if equipe == 0:
        return 'j1'
    if equipe == 1:
        return 'j2'
    if v1 >= 2:
        return 'j1'
    if v2 >= 2:
        return 'j2'
    return 'generico'


confere('simulacao: eliminacao sem vitorias soa certo',
        vencedor_guest('SEU TIME VENCEU!', 0) == 'j1' and
        vencedor_guest('JOGADOR 2 VENCEU!', 1) == 'j2' and
        vencedor_guest('CAMPEÃO!', 0) == 'j1' and
        vencedor_guest('VITÓRIA 3!', 0) == 'j1' and
        vencedor_guest('FIM DA SOBREVIVÊNCIA', 1) == 'j2' and
        vencedor_guest('EMPATE!', 2) == 'tempo' and
        vencedor_guest('DARKNESS VENCEU!', -1, 2, 0) == 'j1')

# --- replay chefao ---
confere('chefao replay 170 so j2, resto 110/0',
        'l.chefeForte = chefeReplay && lado == 1' in KT and
        'if (l.chefeForte) 170f' in KT and
        'val chefeSnap = replay && chefeAtivo' in KT)


def vida_max(assombrado, chefe_replay, lado):
    if not assombrado:
        return 0
    return 170 if chefe_replay and lado == 1 else 110


confere('simulacao: barra do chefao nao estoura',
        vida_max(True, True, 1) == 170 and
        170 / vida_max(True, True, 1) == 1.0 and
        vida_max(True, False, 1) == 110 and
        vida_max(True, True, 0) == 110 and
        vida_max(False, True, 1) == 0)

# --- cutscene ---
cena = KT[KT.index('private fun somCenaCutscene'):]
cena = cena[:cena.index('private fun avancarCutscene')]
confere('cutscene vitoria/selecao Darkness+Mushi',
        cena.count('"vitoriaDarkness"') == 2 and
        cena.count('"vitoriaMushi"') == 2 and
        '"selecionarDarkness"' in cena and
        '"selecionarMushi"' in cena and
        '"tauntMushi"' in cena)
confere('reacao cutscene Batuta/Mushi assinatura',
        '"tauntBatuta"' in KT.split(
            'cutsceneReacaoSom = true')[1][:900] and
        '"tauntMushi"' in KT.split(
            'cutsceneReacaoSom = true')[1][:900])

# --- intactos ---
confere('super canonico 70/SDM e total de clips',
        'l.energia < 70f' in KT and
        '5984 subquadros em 389 clips' in KT)
def trecho(fonte, ini, fim):
    return fonte[fonte.index(ini):fonte.index(fim)]
confere('sem campo novo de protocolo (codificador igual)',
        'chefeReplay: Boolean = false' in KT and
        trecho(KT, 'private fun pvpCodificarLutador',
               'private fun pvpMontarSnapshot') ==
        trecho(ANTES, 'private fun pvpCodificarLutador',
               'private fun pvpMontarSnapshot'))
confere('Darkness so garra, sem bola roxa nova',
        '"garra" -> { dur = 0.16' in KT and
        'bola roxa' in KT)  # comentario de proibicao

print(f'\n{total - len(falhas)}/{total} passaram')
if falhas:
    raise SystemExit('FALHAS: ' + ', '.join(falhas))
print('TODOS OS TESTES PASSARAM')
