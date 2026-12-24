#!/usr/bin/env python3
"""Auditoria da TRAVESSIA COMPLETA do Arcade (Mobile
0.47.0: Darkness penultimo, antes do chefao Assombrado;
travessia auditada na 0.45.0).

Simula em Python, espelhando as regras do MainActivity.kt:
menu -> formato (1v1/2v2/3v3) -> selecao (sem repetir no
time) -> escada de times da CPU -> chefao Assombrado (forte
so o ultimo) -> ending do lider -> pontuacoes/recordes.
Cobre: todas as combinacoes de time do jogador (C(7,N)),
embaralhamentos da escada, eliminacao KOF (vencedor fica
+15%), empate/K.O. duplo/tempo esgotado (os dois saem),
derrota e tentar de novo na mesma etapa, campeao so
vencendo o chefao, anti-farm de pontos (snapshot por
etapa), recorde (qualifica/confirmar 1x/destaque), fluxo
splash->intro->titulo->attract->pontuacoes->titulo e os
guardas novos da 0.45.0 no codigo (fase 3, ending do
campeao, pausa fechada no fim, estilo fixo no desenho).
Sem Java local: e auditoria/simulacao, nao e o APK rodando.
"""
import itertools
import pathlib
import random

H = pathlib.Path.home()
MOB = H / 'workspace/jogo-luta-3ds/mobile'
falhas = []


def ok(cond, msg):
    print(('OK  ' if cond else 'FALHA ') + msg)
    if not cond:
        falhas.append(msg)


mob = (MOB / 'app/src/main/java/br/com/darknessmetal7/'
       'guigofighters/MainActivity.kt').read_text()
gradle = (MOB / 'app/build.gradle.kts').read_text()
readme = (MOB / 'README.md').read_text()

ok('versionCode = 106' in gradle and
   'versionName = "0.47.0"' in gradle, 'Mobile 0.47.0/code106')
ok('**0.47.0 (DARKNESS PENÚLTIMO DO ARCADE' in
   readme.splitlines()[2],
   'README 0.47.0 no topo (0.46.0/travessia seguem abaixo)')
ok(mob.count('"versão 0.47.0"') == 2 and
   '"versão 0.47.0 · toque numa opção"' in mob,
   'textos de versao na tela 0.47.0')

LUTADORES = ['DARKNESS', 'BATUTA', 'NUSCAS', 'PIU', 'MUSHI',
             'ALEX', 'ASSOMBRADO']
DARKNESS = 0
ASSOMBRADO = 6

# ---------- escada (montarEscadaArcade 0.47.0) ----------
# Regra do Guigo: Darkness e SEMPRE o penultimo adversario
# do Arcade, imediatamente antes do chefao Assombrado.
def montar_escada(equipe, formato, rng):
    # espelho exato do Kotlin: poolSemDarkness = amigos
    # 1..5 fora do seu time, embaralhados
    pool = [i for i in range(1, ASSOMBRADO)
            if i not in equipe]
    rng.shuffle(pool)
    oponentes = pool + [DARKNESS]
    if formato == 1:
        times = [[i] for i in oponentes]
    elif formato == 2:
        times = [[pool[0], pool[1]],
                 [pool[2 % len(pool)], pool[3 % len(pool)]],
                 [pool[4 % len(pool)], DARKNESS]]
    elif len(pool) >= 3:
        times = [[pool[0], pool[1], pool[2]],
                 [pool[3 % len(pool)], pool[4 % len(pool)],
                  DARKNESS]]
    else:
        # Excecao documentada: 3v3 com 3 amigos nao-Darkness
        # no seu time -> pool tem so 2; a 1a etapa completa
        # com espelho do 1o amigo do seu time so pra reservar
        # o Darkness pra ultima (pool + Darkness).
        espelho = next(i for i in equipe
                       if 1 <= i < ASSOMBRADO)
        times = [[pool[0], pool[1], espelho],
                 [pool[0], pool[1], DARKNESS]]
    return oponentes, times


rng = random.Random(47)
problemas = 0
casos = 0
for formato in (1, 2, 3):
    for equipe in itertools.combinations(range(7), formato):
        for _ in range(30):
            casos += 1
            oponentes, times = montar_escada(
                list(equipe), formato, rng)
            pool_esperado = sorted(
                i for i in range(1, ASSOMBRADO)
                if i not in equipe)
            # arcadeOponentes = poolSemDarkness + Darkness
            if sorted(oponentes[:-1]) != pool_esperado:
                problemas += 1
            if oponentes[-1] != DARKNESS or \
                    oponentes.count(DARKNESS) != 1:
                problemas += 1
            if ASSOMBRADO in oponentes:
                problemas += 1
            # contagens: 1v1 pool+Darkness, 2v2 3, 3v3 2
            # etapas pre-chefao; chefao sempre depois
            esperado = {1: len(oponentes), 2: 3, 3: 2}[formato]
            if len(times) != esperado:
                problemas += 1
            ordem = times + [[ASSOMBRADO] * formato]
            if ordem[-1] != [ASSOMBRADO] * formato:
                problemas += 1
            # Darkness SO na ultima etapa pre-chefao e, em
            # time, como ultimo/ancora dela
            for t_antes in times[:-1]:
                if DARKNESS in t_antes:
                    problemas += 1
            if times[-1][-1] != DARKNESS or \
                    times[-1].count(DARKNESS) != 1:
                problemas += 1
            excecao_3v3 = (formato == 3 and
                            len(pool_esperado) == 2)
            for pos, time_cpu in enumerate(times):
                if len(time_cpu) != formato or \
                        len(set(time_cpu)) != formato:
                    problemas += 1
                if ASSOMBRADO in time_cpu:
                    problemas += 1
                for slot, i in enumerate(time_cpu):
                    if i == DARKNESS:
                        continue  # penultimo (espelho se preciso)
                    if i in pool_esperado:
                        continue
                    # unico slot fora do pool: o espelho da
                    # excecao 3v3, so na 1a etapa, ultimo slot
                    if not (excecao_3v3 and pos == 0 and
                            slot == 2 and i == equipe[0]):
                        problemas += 1
ok(problemas == 0,
   f'escada 0.47.0: {casos} casos (todos os times C(7,N) x '
   '30 embaralhamentos): Darkness so na ultima etapa '
   'pre-chefao e ancora em time, chefao Assombrado depois, '
   'contagens 1v1 pool+Darkness / 2v2 3 / 3v3 2, sem '
   'repetir no time')
# 1v1: os tres casos da regra, etapa a etapa
op, t = montar_escada([1], 1, rng)  # amigo nao-Darkness
ok(len(t) == 5 and sorted(x[0] for x in t[:-1]) ==
   [2, 3, 4, 5] and t[-1] == [DARKNESS],
   '1v1 de amigo: 4 amigos embaralhados, Darkness, chefao')
op, t = montar_escada([DARKNESS], 1, rng)
ok(len(t) == 6 and sorted(x[0] for x in t[:-1]) ==
   [1, 2, 3, 4, 5] and t[-1] == [DARKNESS],
   '1v1 de Darkness: outros 5, Darkness espelho, chefao')
op, t = montar_escada([ASSOMBRADO], 1, rng)
ok(len(t) == 6 and sorted(x[0] for x in t[:-1]) ==
   [1, 2, 3, 4, 5] and t[-1] == [DARKNESS],
   '1v1 de Assombrado: 5 amigos, Darkness, chefao espelho')
# excecao 3v3 documentada, com exemplo fechado
op, t = montar_escada([1, 2, 3], 3, rng)
ok(sorted(t[0]) == [1, 4, 5] and sorted(t[1]) == [0, 4, 5]
   and t[1][-1] == DARKNESS and DARKNESS not in t[0],
   'excecao 3v3 (3 amigos nao-Darkness): 1a etapa pool de 2 '
   '+ espelho de amigo do seu time, ultima pool + Darkness')
# fora da excecao, 3v3 nao usa espelho de amigo do seu time
op, t = montar_escada([DARKNESS, 1, 2], 3, rng)
ok(all(i in (3, 4, 5, DARKNESS) for time_cpu in t
       for i in time_cpu) and t[-1][-1] == DARKNESS,
   '3v3 com Darkness no time: so pool + ancora Darkness')

# ---------- eliminacao (avancarEquipes) ----------
def etapa(equipe_j, equipe_c, resultados):
    """resultados: lista de 'J'/'C'/'E' por luta.
    Devolve (vencedora 0/1/2, lutas jogadas)."""
    ij = ic = 0
    for r in resultados:
        if r != 'J':
            ij += 1
        if r != 'C':
            ic += 1
        if ij >= len(equipe_j) or ic >= len(equipe_c):
            venc = 2 if (ij >= len(equipe_j) and
                         ic >= len(equipe_c)) else \
                0 if ic >= len(equipe_c) else 1
            return venc, ij, ic
    return -1, ij, ic


# exaustivo: toda sequencia termina em no maximo 2N-1 lutas
for n in (1, 2, 3):
    ruins = 0
    for seq in itertools.product('JCE', repeat=2 * n):
        venc, ij, ic = etapa([0] * n, [1] * n, seq)
        if venc == -1:
            ruins += 1
    ok(ruins == 0,
       f'eliminacao {n}v{n}: toda sequencia J/C/empate '
       f'termina (sem softlock) em ate {2 * n} lutas')
ok(etapa([0], [1], 'E')[0] == 2, 'empate 1v1: os dois saem')
ok(etapa([0, 1], [2, 3], 'EE')[0] == 2,
   'empate duplo 2v2: empate do time')
ok(etapa([0, 1, 2], [3, 4, 5], 'JJJ')[0] == 0,
   '3v3 varrida: vencedor fica em campo 3x')
ok(etapa([0, 1, 2], [3, 4, 5], 'JCJCJ')[0] == 0,
   '3v3 alternado fecha na 5a luta')

# ---------- travessia inteira com pontos ----------
class Arcade:
    """Espelho do fluxo: etapa, chefao, campeao, pontos
    com snapshot anti-farm da 0.45.0."""
    def __init__(self, equipe, formato):
        self.equipe = equipe
        self.formato = formato
        self.oponentes, self.times = montar_escada(
            equipe, formato, rng)
        self.etapa = 0
        self.pontos = 0
        self.snap_etapa = -1
        self.snap = 0
        self.campeao = False

    @property
    def chefe(self):
        return self.etapa >= len(self.times)

    def comecar_etapa(self):
        if self.etapa != self.snap_etapa:
            self.snap_etapa = self.etapa
            self.snap = self.pontos
        else:
            self.pontos = self.snap
        self.campeao = False
        return [ASSOMBRADO] * self.formato if self.chefe \
            else self.times[self.etapa]

    def fim_etapa(self, venc, restantes=1):
        self.campeao = self.chefe and venc == 0
        if venc == 0:
            self.pontos += 2000 + restantes * 500 + \
                (5000 if self.chefe else 0)
        return self.campeao

    def avancar(self):
        self.etapa += 1


for formato, equipe in [(1, [0]), (2, [0, 4]), (3, [0, 1, 3]),
                        (1, [ASSOMBRADO]), (3, [ASSOMBRADO, 2, 5])]:
    a = Arcade(equipe, formato)
    etapas = 0
    ordem = []
    while True:
        time_cpu = a.comecar_etapa()
        ordem.append(list(time_cpu))
        etapas += 1
        a.pontos += 1500  # golpes/round da etapa
        if a.fim_etapa(0, restantes=formato):
            break
        a.avancar()
        assert etapas < 20
    ok(a.campeao and time_cpu == [ASSOMBRADO] * formato
       and ordem[-2][-1] == DARKNESS
       and all(DARKNESS not in x for x in ordem[:-2]),
       f'travessia {formato}v{formato} time '
       f'{[LUTADORES[i] for i in equipe]}: {etapas} etapas, '
       f'Darkness penultimo/ancora, chefao por ultimo, '
       f'campeao, {a.pontos} pts')

# derrota/empate: tentar de novo na MESMA etapa, sem farm
a = Arcade([0], 1)
a.comecar_etapa(); a.pontos += 900
a.fim_etapa(1)                      # perdeu
a.comecar_etapa()                   # tentar de novo
ok(a.etapa == 0 and a.pontos == 0,
   'anti-farm: perdeu e tentou de novo, pontos voltam ao '
   'inicio da etapa (900 nao acumulam)')
a.pontos += 900; a.fim_etapa(2)     # empate
a.comecar_etapa()
ok(a.pontos == 0, 'anti-farm: empate tambem nao acumula')
a.pontos += 1200; a.fim_etapa(0)    # venceu a etapa
a.avancar(); a.comecar_etapa()
ok(a.pontos == 1200 + 2000 + 500,
   'avancar de etapa guarda golpes + bonus da etapa')
a.pontos += 800                     # reiniciar pela pausa
a.comecar_etapa()
ok(a.pontos == 3700,
   'anti-farm: reiniciar pela pausa volta ao snapshot')
# chefao: perder pra ele nao e campeao; vencer e
while not a.chefe:
    a.fim_etapa(0); a.avancar(); a.comecar_etapa()
a.pontos += 500; a.fim_etapa(1)
ok(not a.campeao, 'perder pro chefao nao marca campeao')
a.comecar_etapa(); a.pontos += 500
ok(a.fim_etapa(0) and a.pontos > 5000,
   'vencer o chefao marca campeao (+5000 de bonus)')

# ---------- recordes ----------
recordes = [('DAR', 30000), ('BAT', 26400), ('NUS', 22800),
            ('PIU', 19200), ('MUS', 15600), ('ALE', 12000),
            ('DAR', 9000), ('BAT', 6600), ('NUS', 4200),
            ('PIU', 2400)]
def qualifica(p):
    return p > 0 and (len(recordes) < 10 or
                      p > recordes[-1][1])
ok(qualifica(2401) and not qualifica(2400)
   and not qualifica(0),
   'recorde qualifica so acima do 10o (e acima de 0)')
pendente = True
def confirmar(ini, pts):
    global pendente
    if not pendente:
        return None
    pendente = False
    novo = (ini, pts)
    recordes.append(novo)
    recordes.sort(key=lambda r: -r[1])
    idx = next(i for i, r in enumerate(recordes) if r is novo)
    del recordes[10:]
    return idx if idx < 10 else -1
ok(confirmar('DAR', 30000) == 1,
   'recorde igual ao 1o destaca a linha NOVA (identidade)')
ok(confirmar('DAR', 30000) is None and len(recordes) == 10,
   'confirmar 2x nao duplica o recorde')

# ---------- fluxo arcade (timers) ----------
fluxo = [('SPLASH', 2.4, 'INTRO'), ('INTRO', 10.6, 'TITULO'),
         ('TITULO', 12.0, 'ATTRACT'),
         ('ATTRACT', 28.0, 'ATTRACT2/PONTUACOES'),
         ('PONTUACOES', 9.0, 'TITULO'),
         ('MENU', 45.0, 'TITULO')]
ok(all(t > 0 for _, t, _ in fluxo),
   'fluxo splash/intro/titulo/attract/pontuacoes/menu: '
   'toda tela ociosa tem saida automatica (sem softlock)')
for trecho in ['tempoTela >= 2.4f', 'tempoTela >= 10.6f',
               'tempoSemToque >= 12f', 'tempoSemToque >= 45f',
               'attractT >= 28f', 'tempoTela >= 9f']:
    ok(trecho in mob, f'codigo: timer {trecho}')

# ---------- guardas da 0.45.0 no codigo ----------
for trecho, msg in [
    ('pontuacaoInicioEtapa = pontuacaoArcade',
     'snapshot de pontos por etapa'),
    ('else pontuacaoArcade = pontuacaoInicioEtapa',
     'tentar de novo/reiniciar restaura o snapshot'),
    ('estiloFixo: Int = -1', 'criarLutador com estilo fixo'),
    ('estiloFixo = estiloVenc',
     'tela de vitoria sem sortear estilo por quadro'),
    ('if (!entradaRecordePendente) return',
     'confirmar recorde idempotente'),
    ('indexOfFirst { it === novo }',
     'destaque do recorde por identidade'),
    ('"pausa" -> if (fase != 3)',
     'pausa nao abre na tela de fim de luta'),
    ('if (campeao) { iniciarEnding(); return }',
     'MENU/TROCAR TIMES do campeao levam ao ending'),
]:
    ok(trecho in mob, 'codigo 0.45.0: ' + msg)
ok(mob.count('if (fase != 3) return') == 3,
   'codigo 0.45.0: denovo/menu/trocarTimes so na fase 3')

# ---------- guardas da 0.47.0 no codigo ----------
for trecho, msg in [
    ('val DARKNESS_IDX = LUTADORES.indexOfFirst',
     'indice do Darkness nomeado'),
    ('val poolSemDarkness = (1 until ASSOMBRADO_IDX)',
     'poolSemDarkness = amigos 1..5'),
    ('.filter { it !in equipeJogador }.shuffled()',
     'pool fora do seu time, embaralhado'),
    ('arcadeOponentes = poolSemDarkness + DARKNESS_IDX',
     'arcadeOponentes = pool + Darkness'),
    ('1 -> arcadeOponentes.map { listOf(it) }',
     '1v1 = pool + Darkness, um por etapa'),
    ('poolSemDarkness[4 % poolSemDarkness.size],\n'
     '                    DARKNESS_IDX))',
     '2v2 ultima pre-chefao com Darkness ancora'),
    ('Excecao documentada (so 3v3 com 3 amigos',
     'excecao 3v3 documentada no codigo'),
    ('"PENÚLTIMA LUTA: DARKNESS!"',
     'anuncio solo da penultima luta'),
    ('"DARKNESS ANTES DO CHEFÃO!"',
     'anuncio de time antes do chefao'),
    ('arcadeEtapa >= arcadeTimesCpu.size - 1',
     'anuncio so na ultima etapa pre-chefao'),
]:
    ok(trecho in mob, 'codigo 0.47.0: ' + msg)
ok(mob.count('montarEscadaArcade()') == 2,
   'escada so montada na selecao do Arcade (definicao + '
   '1 chamada; VS CPU/PvP/Treino/attract nao mudam)')
ok('modo = Modo.VERSUS' in mob,
   'attract continua em VERSUS, fora da escada do Arcade')

# ---------- caminho inteiro existe no codigo ----------
for trecho, msg in [
    ('"menu0" -> {', 'menu ARCADE'),
    ('formatoParaArcade = true', 'formato vindo do Arcade'),
    ('montarEscadaArcade()', 'selecao monta a escada'),
    ('chefeAtivo = arcadeEtapa >= arcadeTimesCpu.size',
     'chefao e a etapa depois da escada'),
    ('forte = cpuEhChefaoForte()',
     'Assombrado forte so o ultimo do time do chefao'),
    ('campeao = modo == Modo.ARCADE && chefeAtivo',
     'campeao so vencendo o chefao'),
    ('iniciarEnding()', 'ending depois do chefao'),
    ('endingIdx = equipeJogador.firstOrNull()',
     'ending do lider do time'),
    ('abrirPontuacoes(', 'pontuacoes depois do ending'),
    ('pontuacaoQualifica(pontuacaoArcade)',
     'entrada de iniciais se qualificar'),
    ('"TENTAR DE NOVO ▶"', 'derrota/empate: tentar de novo'),
    ('"⚠ ENFRENTAR O CHEFÃO ▶"', 'aviso antes do chefao'),
    ('"FINAL ▶"', 'botao FINAL do campeao'),
]:
    ok(trecho in mob, 'travessia: ' + msg)
# ending de todos os 7 (textosEnding cobre 1..6 + else=0)
ok(all(f'{i} -> listOf(' in mob for i in range(1, 7)),
   'ending com texto proprio pros 7 lutadores')
ok('raposa' not in mob.lower().split('0.45.0')[1][:400],
   'sem raposa no trecho novo')

print()
if falhas:
    print(f'{len(falhas)} FALHA(S)')
    raise SystemExit(1)
print('TRAVESSIA DO ARCADE OK')
