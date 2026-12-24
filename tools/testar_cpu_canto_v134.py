#!/usr/bin/env python3
"""CPU LE O CANTO (0.134.0, paridade 3DS
0.127.0/R36S v2.06.0). Antes a CPU nao lia a
posicao no palco (VW 960, parede 50): com o
jogador encurralado o plano generico de perto
sorteava defender/recuar (5), pulo (6, cruzado
10/22/35%), tras+especial (10 x2) e unico (7)
igual ao neutro -- devolvia o canto ou cruzava
por cima soltando o encurralado; o Mushi
projetava o encurralado pra fora e o oki
plantava 155-180px igual ao centro.
Encurralada, defendia andando pra tras (parede)
e fugia de dash pra tras na reacao. Agora
cpuCantoPressao (canto x<150 ou x>VW-150; os
dois no canto = neutro) + cpuCantoAjustaPlano
depois dos kits, chance 30/55/80% por
dificuldade, nunca sempre; CD/cruzado/super/
dash/oki/guarda leem o canto. Parse na fonte +
prova no backup + simulacao antes/depois.
Sem Java/Kotlin local: nao e o APK."""
import pathlib
import random
import re

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
ANTES = (RAIZ / 'tools/'
         'MainActivity-antes-v134-cpu-canto.kt.bak'
         ).read_text()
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


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)
confere('README 0.142.0 no topo (pino v142) (pino v140) (pino v139) (pino v137) (pino v136)',
        README.startswith('# Aquela Galera') and
        '> **0.154.0 (3 SLOTS DE SAVE' in
        README[:400])

# --- bugs provados no backup ---
confere('bug backup: 0.133.0 sem leitura de canto',
        'VERSAO_JOGO = "0.133.0"' in ANTES and
        'cpuCantoPressao' not in ANTES and
        'cpuNoCanto' not in ANTES and
        'cpuCantoAjustaPlano' not in ANTES)
decisao_antes = corpo(ANTES, 'if (cpuT <= 0f) {',
                      'j2.andando = 0')
confere('bug backup: plano de perto devolve canto',
        'listOf(2, 2, 3, 5, 0, 6, 7, 10, 10, 9)'
        in decisao_antes)
confere('bug backup: oki planta igual no canto',
        'dist > 180f' in ANTES and
        'dist < 155f' in ANTES)
confere('bug backup: guarda anda pra parede',
        'j2.defendendo = true; j2.andando = -direcao'
        in ANTES)

# --- implementacao ---
helper = corpo(KT, 'private fun cpuNoCanto',
               'private fun tipoCastigo')
for trecho in ['x < 150f || x > VW - 150f',
               'ele && !ela -> 1',
               'ela && !ele -> -1',
               '0 -> 0.5f; 2 -> 1f; else -> 0.75f',
               '0 -> 0.30f; 2 -> 0.80f; else -> 0.55f',
               '"MUSHI"', '"NUSCAS", "ALEX", "DARKNESS"',
               'acao == 5 && dist <= 220f',
               'acao == 6 && dist <= 220f',
               'dist <= 240f',
               '(acao == 1 || acao == 11)',
               'if (acao == 10) 6 else acao']:
    confere(f'helper tem {trecho}', trecho in helper)

cpu = corpo(KT, 'private fun entradaCpu(dt: Float)',
            'private fun nomeSuper')
attract = corpo(KT, 'private fun entradaCpuAttract',
                '// ---- recordes')
confere('CPU da luta ajusta plano pelo canto',
        'cpuAcao = cpuCantoAjustaPlano(cpuAcao,' in cpu)
confere('attract espelha leitura do canto',
        'attractCpuAcao = cpuCantoAjustaPlano('
        in attract)
confere('oki planta 140-165 pressionando',
        '140f else 155f' in KT and
        '165f else 180f' in KT and
        'dist > okiLonge' in KT and
        'dist < okiPerto' in KT)
confere('CD chama mais pressionando, teto 75%',
        'min(0.75f, chanceCd +' in cpu and
        'min(0.75f,' in attract)
confere('dash tras da reacao cai encurralada',
        'chanceEscaparGuarda *= 1f -' in cpu)
confere('guarda planta encurralada (luta+demo)',
        cpu.count('cpuCantoPressao(\n                        j2, j1) < 0') >= 1
        and 'j1, j2) < 0) 0 else -direcao' in attract)
confere('cruzado pressionando 40%, encurralada sobe',
        '} * 0.4f' in cpu and 'min(0.50f,' in cpu)
confere('super Mushi/Alex desconta, castigo nao',
        'j1.tonturaT <= 0f &&' in cpu and
        'j1.guardaQuebradaT <= 0f' in cpu and
        'max(0.03f,' in cpu and
        'j2.tonturaT <= 0f &&' in attract)
confere('COMANDOS ensina o canto em pt-BR',
        'CANTO DO PALCO: a CPU lê o canto' in KT)
confere('sem campo novo de protocolo',
        'cpuCanto' not in corpo(
            KT, 'fun montarSnapshot',
            'fun aplicarSnapshot')
        if 'fun montarSnapshot' in KT else True)

# nenhum clip muda: QuadroAnim identicos ao backup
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


def ajusta(acao, canto, dist, dif, rng, nome='PIU'):
    if canto == 0:
        return acao
    if rng.random() >= [0.30, 0.55, 0.80][dif]:
        return acao
    if canto > 0:
        if nome == 'MUSHI' and acao in (4, 9, 12):
            return rng.choice([2, 3]) if dist <= 175 else 8
        if acao == 7 and nome in ('NUSCAS', 'ALEX',
                                  'DARKNESS'):
            return 2 if dist <= 175 else 8
        if acao == 5 and dist <= 220:
            return rng.choice([2, 3])
        if acao == 6 and dist <= 220:
            return 8
        if acao == 10:
            if nome in ('MUSHI', 'NUSCAS'):
                return rng.choice([2, 3]) \
                    if dist <= 175 else 8
            return 9 if dist <= 240 else 8
        if acao in (1, 11) and dist > 220:
            return 8
        return acao
    return 6 if acao == 10 else acao


for dif, rotulo in enumerate(['facil', 'normal',
                              'dificil']):
    # pressionando de perto: devolver o canto =
    # defender(5)/pulo(6)/tras(10)
    antes = [plano_antes(dif, 120, random.Random(s))
             for s in range(400)]
    depois = [ajusta(plano_antes(dif, 120,
                                 random.Random(s)),
                     1, 120, dif,
                     random.Random(10000 + s))
              for s in range(400)]
    a = sum(x in (5, 6, 10) for x in antes)
    d = sum(x in (5, 6, 10) for x in depois)
    confere(f'{rotulo} pressionando devolve menos',
            d < a, f'({a} -> {d}/400)')
    confere(f'{rotulo} pressionando nao e sempre',
            d > 0, f'({d}/400 restam)')
    # encurralada: recuo (10) vira fuga por cima (6)
    depois_enc = [ajusta(plano_antes(dif, 120,
                                     random.Random(s)),
                         -1, 120, dif,
                         random.Random(20000 + s))
                  for s in range(400)]
    a10 = sum(x == 10 for x in antes)
    d10 = sum(x == 10 for x in depois_enc)
    confere(f'{rotulo} encurralada recua menos',
            d10 < a10, f'({a10} -> {d10}/400)')
    # neutro: plano identico
    neutro = [ajusta(plano_antes(dif, 120,
                                 random.Random(s)),
                     0, 120, dif,
                     random.Random(30000 + s))
              for s in range(50)]
    confere(f'{rotulo} neutro nao muda o plano',
            neutro == [plano_antes(dif, 120,
                                   random.Random(s))
                       for s in range(50)])

# geometria do canto (VW 960, parede 50)
def pressao(x_cpu, x_alvo):
    ela = x_cpu < 150 or x_cpu > 810
    ele = x_alvo < 150 or x_alvo > 810
    return 1 if ele and not ela else \
        -1 if ela and not ele else 0


confere('geometria: pressionando/encurralada/neutro',
        pressao(300, 100) == 1 and
        pressao(100, 300) == -1 and
        pressao(100, 120) == 0 and
        pressao(480, 500) == 0 and
        pressao(700, 900) == 1)

print(f'\n{total - len(falhas)}/{total} ok')
if falhas:
    raise SystemExit('FALHAS: ' + ', '.join(falhas))
