#!/usr/bin/env python3
"""CPU LE O CASTIGO E O OKI (0.131.0, paridade
3DS 0.124.0/R36S v2.04.0). Antes ela so lia o
TONTO, e forcado (override 0.57.0 sem chance
por dificuldade nem conta de frames); guarda
quebrada e caido/levantando sorteavam o neutro
normal: recuava/pulava na frente do vulneravel
e no oki atacava o caido no vazio (caido nao
apanha), em recuperacao pro levantar/reversal
punir, sem plantar posicao. Agora UMA decisao
por episodio (iaCastigo), chance castigo
30/55/80 e oki 25/50/75, ferramenta do kit com
conta de frames (piso do mash 54f), oki planta
a 155-180px sem atacar caido. Parse na fonte +
prova no backup + simulacao antes/depois.
Sem Java/Kotlin local: nao e o APK."""
import pathlib
import random

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
ANTES = (RAIZ / 'tools/'
         'MainActivity-antes-v131-castigo-'
         'oki.kt.bak').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
falhas, total = [], 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') +
          f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


def corpo(fonte, inicio, fim):
    return fonte.split(inicio, 1)[1].split(fim, 1)[0]


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v132) (sem declarar 1.0)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)

# --- bugs provados no backup ---
confere('bug backup: sem leitura castigo/oki',
        'cpuCastigoOki' not in ANTES and
        'iaCastigo' not in ANTES)
confere('bug backup: tonto forcado sem sorteio',
        '0.57.0 jogador TONTO: CPU aproveita' in ANTES)
decisao_antes = corpo(ANTES, 'if (cpuT <= 0f) {',
                      'j2.andando = 0')
confere('bug backup: guarda quebrada nao lida',
        'guardaQuebradaT' not in decisao_antes)
confere('bug backup: caido nao lido na decisao',
        'j1.caido' not in decisao_antes.split(
            '0.105.0')[0])

# --- implementacao ---
helper = corpo(KT, 'private fun cpuCastigoOki(',
               'private fun entradaCpu(dt: Float)')
for trecho in ['modo == Modo.TREINO',
               '0.30f; 2 -> 0.80f; else -> 0.55f',
               '0.25f; 2 -> 0.75f; else -> 0.50f',
               '54f / 60f',
               '155f', '180f',
               'alvo.caidoT > 0.71f',
               'alvo.invulnT <= 0f',
               'cpu.def.nome == "MUSHI"',
               'atacar(cpu, 7)', 'atacar(cpu, 6)',
               'atacar(cpu, 3)', 'atacar(cpu, 1)',
               'atacar(cpu, 2)']:
    confere(f'helper tem {trecho}', trecho in helper)
confere('latch solta fora de episodio',
        'if (tipoCastigo(alvo) == 0) cpu.iaCastigo = 0'
        in KT)
confere('latch zera no comecarRound',
        'l.iaCastigo = 0;' in KT)
confere('override forcado do tonto saiu',
        '0.57.0 jogador TONTO: CPU aproveita' not in KT)
cpu = corpo(KT, 'private fun entradaCpu(dt: Float)',
            'private fun nomeSuper')
attract = corpo(KT, 'private fun entradaCpuAttract',
                '// ---- recordes')
confere('CPU da luta chama castigo/oki',
        'cpuCastigoOki(j2, j1, dist, direcao,' in cpu and
        'manterLatchCastigo(j2, j1)' in cpu)
confere('attract espelha castigo/oki',
        'cpuCastigoOki(j1, j2, dist, direcao,' in attract
        and 'manterLatchCastigo(j1, j2)' in attract)
confere('sem campo novo de protocolo',
        'iaCastigo' not in corpo(
            KT, 'fun montarSnapshot', 'fun aplicarSnapshot')
        if 'fun montarSnapshot' in KT else True)

# --- simulacao: conta do castigo e banda do oki ---
# velocidades/startups reais do elenco (fonte)
ELENCO = {  # nome: (velocidade, startupSoco)
    'DARKNESS': (460, 0.0667), 'BATUTA': (315, 0.0900),
    'NUSCAS': (472, 0.0650), 'PIU': (480, 0.0600),
    'MUSHI': (335, 0.0850), 'ALEX': (488, 0.0600)}
for nome, (vel, startup) in ELENCO.items():
    # de 500px com janela cheia (piso 54f=0,9s):
    # viagem correndo + startup + margem fecha?
    viagem = (500 - 168) / (vel * 2.2)
    confere(f'{nome} chega de 500px no piso do mash',
            viagem + startup + 2 / 60 <= 54 / 60,
            f'({viagem + startup:.2f}s <= 0.90s)')
    # janela curta (0,25s restando) de 500px nao
    # fecha pra ninguem: guarda, nao corre pro
    # despertar (os rapidos chegam de 800px na
    # janela cheia -- corrida ~1050px/s, conta
    # fecha de verdade)
    confere(f'{nome} janela curta nao corre pro despertar',
            viagem + startup + 2 / 60 > 0.25)


def simula_antes(dif, tipo, dist, rng):
    """Decisao generica antiga (listas da fonte):
    retorna 'cobrou', 'atacou_vazio', 'plantou'
    ou 'outro'."""
    if tipo == 1 and dist <= 170:
        return 'cobrou'  # override forcado do tonto
    if dist > 320:
        acao = rng.choice([1, 1, 8, 4] if dif == 0
                          else [8, 8, 11, 11, 1, 4, 9])
    elif dist > 200:
        acao = rng.choice([1, 8, 9, 6] if dif == 0
                          else [8, 11, 11, 8, 9, 6])
    elif dist > 130:
        acao = rng.choice([1, 8, 2, 3, 4, 9, 9, 6])
    else:
        acao = rng.choice([2, 2, 3, 5, 0, 6, 7, 10, 10, 9])
    if tipo == 2 and acao in (2, 3, 4, 6, 7, 9, 10):
        return 'atacou_vazio'
    if tipo == 1 and acao in (2, 3, 4, 7, 9):
        return 'cobrou'
    return 'outro'


def simula_depois(dif, tipo, dist, rng):
    chance = ([0.30, 0.55, 0.80] if tipo == 1
              else [0.25, 0.50, 0.75])[dif]
    if rng.random() >= chance:
        return simula_antes(dif, tipo, dist, rng)
    if tipo == 2:
        return 'plantou' if dist <= 300 else 'outro'
    return 'cobrou'  # ferramenta/corrida com conta


for dif, nome_dif in enumerate(['facil', 'normal',
                                'dificil']):
    for tipo, rotulo, dist in [(1, 'castigo', 200),
                               (2, 'oki', 120)]:
        antes = [simula_antes(dif, tipo, dist,
                              random.Random(s))
                 for s in range(60)]
        depois = [simula_depois(dif, tipo, dist,
                                random.Random(s))
                  for s in range(60)]
        if tipo == 1:
            a = antes.count('cobrou')
            d = depois.count('cobrou')
            confere(f'{nome_dif} castigo cobrou mais',
                    d >= a, f'({a} -> {d}/60)')
        else:
            a = antes.count('atacou_vazio')
            d = depois.count('atacou_vazio')
            confere(f'{nome_dif} oki atacou caido menos',
                    d < a, f'({a} -> {d}/60)')
            p = depois.count('plantou')
            confere(f'{nome_dif} oki plantou na banda',
                    p > 0, f'({p}/60)')

# intocaveis
for trecho in ['5984 subquadros em 389 clips',
               'super canonico']:
    confere(f'intocavel citado: {trecho}', trecho in KT)

print(f'\n{total - len(falhas)}/{total} ok')
if falhas:
    raise SystemExit('FALHAS: ' + ', '.join(falhas))
