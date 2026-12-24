#!/usr/bin/env python3
"""CPU LE O RELOGIO E A VIDA (0.135.0, paridade
3DS 0.125.0/R36S v2.05.0). Antes a CPU nao lia
timer nem a diferenca de vida: ganhando de
lavada com 7s pulava pra cima igual ao neutro
e jogava a vantagem fora, perdendo com 7s
defendia/recuava e o tempo acabava, e oponente
em vida de chip nao chamava pressao. Agora
cpuRelogioRegime SEGURANDO +1/+2 / DESESPERO
-1/-2 (vantagem >=12pp nos 15s, forte nos 7s,
margem nos 7s), sinal = fracao da barra (regra
do tempo esgotado daqui), fechamento chip
<=1/12 em qualquer relogio, chance 30/55/80%
(regime leve x0,65), plano interrompido ao
entrar o regime, super/MAX adiantam no
desespero forte. Parse + prova no backup +
simulacao antes/depois. Sem Java/Kotlin local:
nao e o APK."""
import pathlib
import random
import re

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
ANTES = (RAIZ / 'tools/'
         'MainActivity-antes-v135-cpu-relogio-vida'
         '.kt.bak').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
README = (RAIZ / 'README.md').read_text()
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


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)
confere('README 0.142.0 no topo (pino v142) (pino v140) (pino v139) (pino v137) (pino v136)',
        README.startswith('# Aquela Galera') and
        '> **0.154.0 (3 SLOTS DE SAVE' in
        README[:400])

# --- bugs provados no backup ---
confere('bug backup: 0.134.0 sem leitura relogio',
        'VERSAO_JOGO = "0.134.0"' in ANTES and
        'cpuRelogioRegime' not in ANTES and
        'cpuRelogioAjustaPlano' not in ANTES and
        'cpuRelogioFechamento' not in ANTES)
decisao_antes = corpo(ANTES, 'if (cpuT <= 0f) {',
                      'j2.andando = 0')
confere('bug backup: plano cego pro relogio/vida',
        'listOf(2, 2, 3, 5, 0, 6, 7, 10, 10, 9)'
        in decisao_antes and
        'timer' not in decisao_antes and
        'j1.vida' not in decisao_antes)
confere('tempo esgotado decide por fracao (sinal)',
        'val frac1 = j1.vida / j1.vidaMaxAtual()' in KT
        and 'frac1 > frac2 -> j1' in KT)

# --- implementacao ---
helper = corpo(KT, 'private fun cpuRelogioRegime',
               'private fun tipoCastigo')
for trecho in ['modo == Modo.TREINO || tempoInfinito()',
               'timer > 15f',
               'difPct >= 12f -> if (timer <= 7f) 2 else 1',
               'difPct <= -12f -> if (timer <= 7f) -2 else -1',
               'timer <= 7f && difPct > 0f -> 1',
               'timer <= 7f && difPct < 0f -> -1',
               'alvo.vida * 12f <= alvo.vidaMaxAtual()',
               'val segurando = regime > 0 && !fechamento',
               'val pressa = regime < 0 || fechamento',
               '0 -> 0.30f; 2 -> 0.80f; else -> 0.55f',
               'chance *= 0.65f',
               '"BATUTA"',
               'acao in listOf(2, 3, 4, 7, 9, 12) -> 5',
               'acao == 6 || acao == 11 -> 5',
               'acao == 5 || acao == 0',
               'acao == 10 -> 8',
               'acao == 1 && dist > 200f -> 8',
               'fechamento -> 0.14f * escala',
               '-0.07f * regime * escala',
               'cpu.superCpuCd = 61f / 60f']:
    confere(f'helper tem {trecho}', trecho in helper)

cpu = corpo(KT, 'private fun entradaCpu(dt: Float)',
            'private fun nomeSuper')
attract = corpo(KT, 'private fun entradaCpuAttract',
                '// ---- recordes')
confere('CPU da luta ajusta plano pelo relogio',
        'cpuAcao = cpuRelogioAjustaPlano(cpuAcao,' in cpu)
confere('attract espelha leitura do relogio',
        'attractCpuAcao = cpuRelogioAjustaPlano('
        in attract)
confere('canto antes do relogio no plano final',
        cpu.index('cpuCantoAjustaPlano(cpuAcao,') <
        cpu.index('cpuRelogioAjustaPlano(cpuAcao,'))
confere('plano interrompido ao entrar regime',
        'regimeCpu != cpuRelogioRegimeAtual' in cpu and
        'cpuT = min(cpuT, 0.05f)' in cpu and
        'attractCpuT = min(attractCpuT, 0.05f)'
        in attract)
confere('resets do regime no comecarRound',
        'cpuRelogioRegimeAtual = 0' in KT and
        'attractRelogioRegimeAtual = 0' in KT)
confere('super adianta + delta (luta e demo)',
        'cpuRelogioAdiantaSuper(j2, j1)' in cpu and
        'cpuRelogioAdiantaSuper(j1, j2)' in attract and
        'cpuRelogioDeltaSuper(' in cpu and
        'cpuRelogioDeltaSuper(' in attract)
confere('MAX adianta antes do gate + delta',
        KT.index('cpuRelogioRegime(l, outro) == -2') <
        KT.index('l.maxDecisaoCpuT <= 0f') and
        'min(0.65f, max(0.03f,' in KT)
confere('cruzado le o relogio, teto 50%',
        'chanceCruzadoRelogio' in cpu and
        'chanceCruzado * 0.4f' in cpu)
confere('defesa/anti-aereo um fio segurando',
        'regimeDefesa > 0' in cpu and
        cpu.count('0.05f *') >= 2)
confere('COMANDOS ensina o relogio em pt-BR',
        'RELÓGIO E VIDA: a CPU lê o fim do round' in KT)
confere('sem campo novo de protocolo',
        'cpuRelogio' not in corpo(
            KT, 'fun montarSnapshot',
            'fun aplicarSnapshot')
        if 'fun montarSnapshot' in KT else True)


def quadros(fonte):
    return re.findall(
        r'QuadroAnim\("[a-z0-9_]+", [^)]*\)', fonte)


# pino v143: folhas D Batuta (156) + Nuscas (236)
# quadros (pose/escY); o resto identico
_qa, _qb = quadros(ANTES), quadros(KT)
_dif = sum(1 for a, b in zip(_qa, _qb) if a != b)
confere('QuadroAnim identicos ao backup fora do '
        'folhas D/C/E + corpo v150 (2634, pino v150)',
        len(_qa) == len(_qb) and _dif == 2634,
        f'({len(_qb)} quadros, {_dif} do Batuta D)')
confere('total segue 5984 subquadros em 389 clips',
        '5984 subquadros' in KT and '389 clips' in KT)

# --- espelho do regime (fracao, regra daqui) ---
def regime(timer, frac_cpu, frac_alvo,
           infinito=False, treino=False):
    if treino or infinito or timer > 15:
        return 0
    if frac_cpu <= 0 or frac_alvo <= 0:
        return 0
    dif = (frac_cpu - frac_alvo) * 100
    if dif >= 12:
        return 2 if timer <= 7 else 1
    if dif <= -12:
        return -2 if timer <= 7 else -1
    if timer <= 7 and dif > 0:
        return 1
    if timer <= 7 and dif < 0:
        return -1
    return 0


confere('sem relogio/treino/longe = neutro',
        regime(7, 0.9, 0.1, infinito=True) == 0 and
        regime(7, 0.9, 0.1, treino=True) == 0 and
        regime(60, 0.9, 0.1) == 0)
confere('segurando 15s/7s, desespero 15s/7s',
        regime(15, 0.9, 0.7) == 1 and
        regime(7, 0.9, 0.7) == 2 and
        regime(15, 0.7, 0.9) == -1 and
        regime(7, 0.7, 0.9) == -2)
confere('margem pequena so nos 7s; empate neutro',
        regime(15, 0.90, 0.85) == 0 and
        regime(7, 0.90, 0.85) == 1 and
        regime(7, 0.85, 0.90) == -1 and
        regime(7, 0.9, 0.9) == 0)
# sinal por fracao: 55/90 (61%) contra 63/130 (48%)
# -- hp bruto diria perdendo, fracao (regra daqui)
# diz segurando forte
confere('sinal pela fracao, nao hp bruto',
        regime(7, 55 / 90, 63 / 130) == 2)

# --- simulacao antes/depois (espelho das listas) ---
def plano_antes(dif, dist, rng):
    if dist > 320:
        return rng.choice([1, 1, 8, 4] if dif == 0
                          else [8, 8, 11, 11, 1, 4, 9])
    if dist > 200:
        return rng.choice([1, 8, 9, 6] if dif == 0
                          else [8, 11, 11, 8, 9, 6])
    if dist > 130:
        return rng.choice([1, 8, 2, 3, 4, 9, 9, 6])
    return rng.choice([2, 2, 3, 5, 0, 6, 7, 10, 10, 9])


def ajusta(acao, reg, fechamento, dist, dif, rng,
           nome='PIU'):
    segurando = reg > 0 and not fechamento
    pressa = reg < 0 or fechamento
    if not segurando and not pressa:
        return acao
    chance = [0.30, 0.55, 0.80][dif]
    if not fechamento and abs(reg) == 1:
        chance *= 0.65
    if rng.random() >= chance:
        return acao
    if segurando:
        if nome == 'BATUTA' and acao in (4, 12) \
                and dist > 300:
            return acao
        if acao in (2, 3, 4, 7, 9, 12):
            return 5
        if acao in (6, 11):
            return 5
        if acao == 8:
            return 5 if dist > 320 else 1
        if acao == 1 and dist > 320:
            return 5
        return acao
    if acao in (5, 0):
        return rng.choice([2, 3]) if dist <= 175 else 8
    if acao == 10:
        return 8
    if acao == 1 and dist > 200:
        return 8
    return acao


for dif, rotulo in enumerate(['facil', 'normal',
                              'dificil']):
    # segurando forte de perto: expor = atacar/
    # pular (2,3,4,6,7,9,11,12)
    antes = [plano_antes(dif, 120, random.Random(s))
             for s in range(400)]
    depois = [ajusta(plano_antes(dif, 120,
                                 random.Random(s)),
                     2, False, 120, dif,
                     random.Random(10000 + s))
              for s in range(400)]
    a = sum(x in (2, 3, 4, 6, 7, 9, 11, 12)
            for x in antes)
    d = sum(x in (2, 3, 4, 6, 7, 9, 11, 12)
            for x in depois)
    confere(f'{rotulo} segurando expoe menos',
            d < a, f'({a} -> {d}/400)')
    confere(f'{rotulo} segurando nao e sempre',
            d > 0, f'({d}/400 restam)')
    # desespero forte de perto: nao correr atras =
    # defender/parado/tras (5,0,10)
    depois_des = [ajusta(plano_antes(dif, 120,
                                     random.Random(s)),
                         -2, False, 120, dif,
                         random.Random(20000 + s))
                  for s in range(400)]
    a2 = sum(x in (5, 0, 10) for x in antes)
    d2 = sum(x in (5, 0, 10) for x in depois_des)
    confere(f'{rotulo} desespero recua menos',
            d2 < a2, f'({a2} -> {d2}/400)')
    confere(f'{rotulo} desespero nao e sempre',
            d2 > 0, f'({d2}/400 restam)')
    # fechamento chip mesmo segurando: pressa
    depois_chip = [ajusta(plano_antes(dif, 120,
                                      random.Random(s)),
                          2, True, 120, dif,
                          random.Random(30000 + s))
                   for s in range(400)]
    d3 = sum(x in (5, 0, 10) for x in depois_chip)
    confere(f'{rotulo} chip fecha mesmo segurando',
            d3 < a2, f'({a2} -> {d3}/400)')
    # neutro sem chip: plano identico
    neutro = [ajusta(plano_antes(dif, 120,
                                 random.Random(s)),
                     0, False, 120, dif,
                     random.Random(40000 + s))
              for s in range(50)]
    confere(f'{rotulo} neutro nao muda o plano',
            neutro == [plano_antes(dif, 120,
                                   random.Random(s))
                       for s in range(50)])
    # segurando de longe: avancar (1,8,9,11) cai
    antes_l = [plano_antes(dif, 400, random.Random(s))
               for s in range(400)]
    depois_l = [ajusta(plano_antes(dif, 400,
                                   random.Random(s)),
                       2, False, 400, dif,
                       random.Random(50000 + s))
                for s in range(400)]
    al = sum(x in (1, 8, 9, 11) for x in antes_l)
    dl = sum(x in (1, 8, 9, 11) for x in depois_l)
    confere(f'{rotulo} segurando longe avanca menos',
            dl < al, f'({al} -> {dl}/400)')

print(f'\n{total - len(falhas)}/{total} ok')
if falhas:
    raise SystemExit('FALHAS: ' + ', '.join(falhas))
