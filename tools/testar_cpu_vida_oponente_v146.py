#!/usr/bin/env python3
"""CPU LE A VIDA DO OPONENTE POR NIVEL
(0.146.0, paridade R36S v2.20.0). Espelho da
propria vida (0.144.0) e fim do penhasco do
fechamento (0.135.0): a vida do oponente so
existia em chip e o gasto nem o chip lia --
super/MAX ligados em quem cai num poke, com
a energia atravessando o round. Agora nivel
1=<=35%, 2=<=25% (super mata), 3=chip;
pressao gradual em dois sorteios depois da
propria vida e antes do relogio (nivel 3 nao
dobra o fechamento, SDM pronto nao recebe
pressao), super chama mais na faixa que mata
e desconta no chip (overkill, castigo nao),
MAX desconta 2/3, cancel emenda 1/2.
Parse + prova no backup + simulacao
antes/depois. Sem Java/Kotlin: nao e o APK."""
import pathlib
import random

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
ANTES = (RAIZ / 'tools/'
         'MainActivity-antes-v146-cpu-vida-oponente'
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


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)
confere('README 0.154.0 no topo (pino v154) (pino v153) (pino v152) (pino v151) (pino v150) (pino v149) (pino v148) (pino v147)',
        '> **0.154.0 (3 SLOTS DE SAVE'
        in README[:400])

# --- lacuna provada no backup ---
confere('bug backup: 0.145.0 sem nivel oponente',
        'VERSAO_JOGO = "0.145.0"' in ANTES and
        'cpuVidaOponenteNivel' not in ANTES and
        'cpuVidaOponenteAjustaPlano' not in ANTES and
        'cpuVidaOponenteDeltaSuper' not in ANTES and
        'cpuVidaOponenteDeltaMax' not in ANTES and
        'cpuVidaOponenteBonusCancel' not in ANTES)
confere('bug backup: cadeia sem vida oponente',
        'cpuVidaAjustaPlano(cpuAcao' in ANTES and
        'cpuVidaOponenteAjustaPlano(' not in ANTES)
confere('bug backup: fechamento binario chip',
        'cpuRelogioFechamento' in ANTES and
        'fechamento -> 0.14f * escala' in ANTES)

# --- niveis/pressao na fonte nova ---
nivel = corpo(KT, 'private fun cpuVidaOponenteNivel(',
              'private fun cpuVidaOponentePressao(')
confere('nivel: mesmos degraus da propria vida',
        'cpuVidaNivel(alvo)' in nivel)
pressao = corpo(KT,
                'private fun cpuVidaOponentePressao(',
                'private fun cpuVidaOponenteAjustaPlano(')
confere('pressao: SDM pronto nao recebe, chip manda',
        'cpuSdmOponente(alvo)' in pressao and
        '!cpuRelogioFechamento(alvo)) 0' in pressao)
ajusta = corpo(KT,
               'private fun cpuVidaOponenteAjustaPlano(',
               'private fun cpuVidaOponenteDeltaSuper(')
confere('ajusta: nivel 3 nao dobra fechamento',
        'nivel == 0 || nivel >= 3' in ajusta and
        'tipoCastigo(alvo) != 0' in ajusta)
confere('ajusta: passivo vira pressao',
        'acao != 5 && acao != 0 && acao != 10' in ajusta
        and 'listOf(2, 3).random() else 8' in ajusta)
confere('ajusta: dois sorteios por nivel',
        '0.25f + 0.15f * nivel' in ajusta and
        'nivel == 1) chance *= 0.65f' in ajusta and
        'chance *= 0.85f' in ajusta)
confere('cadeia luta+attract depois da propria vida',
        KT.count('cpuVidaOponenteAjustaPlano(') == 3 and
        KT.index('cpuVidaAjustaPlano(cpuAcao') <
        KT.index('cpuVidaOponenteAjustaPlano(\n'
                 '                cpuAcao') <
        KT.index('cpuRelogioAjustaPlano(cpuAcao')
        and KT.index('cpuVidaAjustaPlano(\n'
                     '                attractCpuAcao') <
        KT.index('cpuVidaOponenteAjustaPlano(\n'
                 '                    attractCpuAcao'))
confere('latch entra/muda + zera no round',
        'cpuVidaOponenteNivel(j1)' in KT and
        'cpuVidaOponenteNivel(j2)' in KT and
        'cpuVidaOponenteAtual = 0' in KT and
        'attractVidaOponenteAtual = 0' in KT)
dsuper = corpo(KT,
               'private fun cpuVidaOponenteDeltaSuper(',
               'private fun cpuVidaOponenteDeltaMax(')
confere('delta super: faixa que mata x overkill',
        '1 -> 0.03f * escala' in dsuper and
        '2 -> 0.06f * escala' in dsuper and
        '-0.10f * escala' in dsuper and
        'if (castigo) 0f' in dsuper and
        KT.count('cpuVidaOponenteDeltaSuper(') == 3)
dmax = corpo(KT, 'private fun cpuVidaOponenteDeltaMax(',
             'private fun cpuVidaOponenteBonusCancel(')
confere('delta MAX: desconta 2/3, desespero metade',
        'nivel < 2) return 0f' in dmax and
        '0.03f else 0.08f' in dmax and
        'cpuVidaOponenteDeltaMax(l,' in KT)
confere('bonus cancel 1/2, chip sem dobrar',
        'cpuVidaOponenteBonusCancel(j1,' in KT and
        'nivel == 0 || nivel >= 3) return 1f' in KT and
        '1f + 0.04f * nivel' in KT)
confere('COMANDOS ensina SUA VIDA NA BARRA',
        '"SUA VIDA NA BARRA: a CPU lê a sua vida '
        'por nível' in KT)
confere('sem campo novo protocolo (leitura local)',
        'snapshot' not in ajusta and
        'cpuVidaOponenteNivel' in KT)

# --- simulacao espelho antes/depois ---
def nivel_sim(vida, maximo=100.0):
    if vida <= 0:
        return 0
    if vida * 12 <= maximo:
        return 3
    if vida * 4 <= maximo:
        return 2
    if vida * 100 <= maximo * 35:
        return 1
    return 0


def passivo(vida, dif=2, antes=False, sdm=False):
    rng = random.Random(42)
    mantem = 0
    for _ in range(400):
        acao = 5
        n = nivel_sim(vida)
        if not antes:
            press = 0 if (sdm and n < 3) else n
            if press in (1, 2):
                chance = {0: .30, 1: .55,
                          2: .80}[dif] * (
                    0.65 if press == 1 else 0.85)
                if (rng.random() < chance and
                        rng.random() <
                        0.25 + 0.15 * press):
                    acao = 2
        if n == 3:  # fechamento do relogio
            if rng.random() < {0: .30, 1: .55,
                               2: .80}[dif]:
                acao = 2
        if acao == 5:
            mantem += 1
    return mantem


antes = [passivo(v, antes=True)
         for v in (100, 35, 20, 5)]
depois = [passivo(v) for v in (100, 35, 20, 5)]
print('passivo antes/depois dif2', antes, depois)
confere('passivo antes: vida oponente invisivel',
        antes == [400, 400, 400, 92])
confere('passivo depois: pressao gradual',
        depois == [400, 323, 250, 92])
for dif, esperado in [(0, [400, 371, 339, 270]),
                      (1, [400, 338, 299, 183])]:
    out = [passivo(v, dif) for v in (100, 35, 20, 5)]
    print('passivo dif', dif, out)
    confere(f'escala por dificuldade dif{dif}',
            out == esperado)
confere('SDM pronto nao recebe pressao',
        passivo(20, sdm=True) == 400)


def conta_chance(p, seed=7):
    rng = random.Random(seed)
    return sum(rng.random() < p for _ in range(400))


sup_antes = [conta_chance(p)
             for p in (.20, .20, .20, .34)]
sup_depois = [conta_chance(p) for p in
              (.20, .23, .26, .24, .34)]
print('super antes/depois', sup_antes, sup_depois)
confere('super: faixa que mata, chip degrau baixo',
        sup_antes == [93, 93, 93, 147] and
        sup_depois == [93, 104, 119, 107, 147])
max_antes = [conta_chance(p)
             for p in (.50, .50, .50, .64)]
max_depois = [conta_chance(p) for p in
              (.50, .50, .47, .56)]
print('MAX antes/depois', max_antes, max_depois)
confere('MAX: nao liga pra fechar quem cai',
        max_antes == [211, 211, 211, 267] and
        max_depois == [211, 211, 200, 243])
confere('cancel bonus 1/2, chip 1',
        [round(1 + .04 * n, 4) if n in (1, 2)
         else 1.0 for n in (0, 1, 2, 3)] ==
        [1.0, 1.04, 1.08, 1.0])
confere('limiares 35/25/chip/morto',
        nivel_sim(36) == 0 and nivel_sim(35) == 1
        and nivel_sim(26) == 1 and
        nivel_sim(25) == 2 and
        nivel_sim(9) == 2 and nivel_sim(8) == 3
        and nivel_sim(0) == 0)

print(f'\n{total - len(falhas)}/{total} ok')
raise SystemExit(1 if falhas else 0)
