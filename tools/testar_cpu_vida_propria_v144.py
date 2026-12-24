#!/usr/bin/env python3
"""CPU LE A PROPRIA VIDA POR NIVEL (0.144.0,
paridade R36S v2.18.0). Era o espelho que
faltava do fechamento (0.135.0): oponente em
chip ela lia, a propria vida fora do relogio
nao mudava decisao -- com 5% pulava pra cima
e soltava especial punivel igual a vida
cheia, e o super saltava num penhasco nos
25% do SDM. Agora cpuVidaNivel 1=<=35%,
2=<=25% (SDM), 3=chip (vida*12<=max);
cuidado gradual em dois sorteios depois da
energia e antes do relogio, CD/cruzado
descontam, postura/recuo um fio mais certos,
MAX/cancel chamam mais por nivel e o super
ja chama um fio no nivel 1. Fechamento manda
no cuidado, desespero metade, castigo/oki
manda, attract espelha. Parse + prova no
backup + simulacao antes/depois. Sem
Java/Kotlin local: nao e o APK."""
import pathlib
import random

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
ANTES = (RAIZ / 'tools/'
         'MainActivity-antes-v144-cpu-vida-propria'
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


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)
confere('README 0.154.0 no topo (pino v154) (pino v153) (pino v152) (pino v151) (pino v150) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145)',
        '> **0.154.0 (3 SLOTS DE SAVE'
        in README[:400])

# --- lacuna provada no backup ---
confere('bug backup: 0.143.0 sem nivel',
        'VERSAO_JOGO = "0.143.0"' in ANTES and
        'cpuVidaNivel' not in ANTES and
        'cpuVidaAjustaPlano' not in ANTES and
        'cpuVidaDeltaSuper' not in ANTES and
        'cpuVidaDeltaMax' not in ANTES and
        'cpuVidaBonusCancel' not in ANTES)
confere('bug backup: SDM so no bonus penhasco',
        'if (j2.vida * 4f <= j2.vidaMaxAtual())'
        in ANTES and
        'chanceSuper += 0.14f' in ANTES)
confere('bug backup: cadeia sem vida propria',
        'cpuEnergiaAjustaPlano(cpuAcao' in ANTES
        and 'cpuVidaAjustaPlano(cpuAcao'
        not in ANTES)

# --- niveis na fonte nova ---
nivel = corpo(KT, 'private fun cpuVidaNivel(',
              'private fun cpuVidaCuidado(')
confere('nivel: chip/SDM/35/morto',
        'l.vida * 12f <= l.vidaMaxAtual() -> 3'
        in nivel and
        'l.vida * 4f <= l.vidaMaxAtual() -> 2'
        in nivel and
        'l.vidaMaxAtual() * 35f -> 1' in nivel
        and 'if (l.vida <= 0f) return 0' in nivel)
cuidado = corpo(KT, 'private fun cpuVidaCuidado(',
                'private fun cpuVidaAjustaPlano(')
confere('cuidado: fechamento manda',
        'cpuRelogioFechamento(alvo)) 0' in cuidado
        and 'else cpuVidaNivel(cpu)' in cuidado)
ajusta = corpo(KT, 'private fun cpuVidaAjustaPlano(',
               'private fun cpuVidaDeltaSuper(')
confere('ajusta: castigo/conectada nao solta',
        'tipoCastigo(alvo) != 0' in ajusta and
        'alvo.hitstun > 0f' in ajusta and
        'alvo.blockstun > 0f' in ajusta)
confere('ajusta: nivel1 risco, 2/3 perto',
        '(acao == 2 || acao == 3) &&' in ajusta
        and 'nivel < 2) return acao' in ajusta and
        'listOf(2, 3, 4, 6, 7, 8,' in ajusta)
confere('ajusta: dois sorteios, desespero metade',
        '0.25f + 0.15f * nivel' in ajusta and
        '1 -> chance *= 0.65f' in ajusta and
        '2 -> chance *= 0.85f' in ajusta and
        'chance *= 0.5f' in ajusta)
confere('ajusta: Batuta zona e fuga do canto',
        'cpu.def.nome == "BATUTA"' in ajusta and
        'dist > 300f) return acao' in ajusta and
        'cpuCantoPressao(cpu, alvo) < 0' in ajusta)
confere('cadeia luta+attract depois da energia',
        KT.count('cpuVidaAjustaPlano(') == 3 and
        KT.index('cpuEnergiaAjustaPlano(cpuAcao') <
        KT.index('cpuVidaAjustaPlano(cpuAcao') <
        KT.index('cpuRelogioAjustaPlano(cpuAcao')
        and KT.index(
            'cpuEnergiaAjustaPlano(\n'
            '                attractCpuAcao') <
        KT.index('cpuVidaAjustaPlano(\n'
                 '                attractCpuAcao'))
confere('latch entra/muda + zera no round',
        'cpuVidaNivel(j2)' in KT and
        'cpuVidaNivel(j1)' in KT and
        'cpuVidaAtual = 0' in KT and
        'attractVidaAtual = 0' in KT)
confere('delta super so nivel 1 (degrau)',
        'cpuVidaNivel(cpu) == 1' in corpo(
            KT, 'private fun cpuVidaDeltaSuper(',
            'private fun cpuVidaDeltaMax(') and
        KT.count('cpuVidaDeltaSuper(') == 3)
confere('delta MAX por nivel, compartilhado',
        '0.03f * cpuVidaNivel(cpu)' in KT and
        'cpuVidaDeltaMax(l, difCpuMax)' in KT)
confere('bonus cancel teto 95%',
        'cpuVidaBonusCancel(j2, difCpu)' in KT and
        'min(0.95f,' in KT and
        '1f + 0.05f * cpuVidaNivel(cpu)' in KT)
confere('CD/cruzado descontam, attract idem CD',
        KT.count('cpuVidaCuidado(j2, j1)') == 2 and
        KT.count('cpuVidaCuidado(j1, j2)') == 1)
confere('postura/recuo um fio mais certos',
        '0.02f * cpuVidaNivel(j2)' in KT and
        'chanceEscaparGuarda + 0.03f *' in KT)
confere('COMANDOS ensina VIDA DA CPU',
        '"VIDA DA CPU: ela lê a própria vida '
        'por nível' in KT)
confere('sem campo novo protocolo (leitura local)',
        'cpuVidaNivel' in KT and
        'snapshot' not in ajusta)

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


def plano(acao, vida, dif=2, antes=False, rng=None,
          fech=False, desesp=False):
    if antes:
        return acao
    n = 0 if fech else nivel_sim(vida)
    if n == 0:
        return acao
    if acao in (2, 3) and n < 2:
        return acao
    if acao not in (2, 3, 4, 6, 7, 8, 9, 11, 12):
        return acao
    chance = {0: .30, 2: .80}.get(dif, .55)
    if n == 1:
        chance *= .65
    elif n == 2:
        chance *= .85
    if desesp:
        chance *= .5
    if rng.random() >= chance:
        return acao
    if rng.random() >= 0.25 + 0.15 * n:
        return acao
    return 1 if acao == 8 else 5


def conta(fn, n=400):
    return sum(fn() for _ in range(n))


for acao, rot in [(2, 'soco perto'),
                  (4, 'especial'), (6, 'pulo')]:
    for antes in (True, False):
        out = []
        for vida in (100, 35, 20, 5):
            rng = random.Random(42)
            out.append(conta(lambda: plano(
                acao, vida, antes=antes,
                rng=rng) == acao))
        print(rot, 'antes' if antes else 'depois',
              out)
        if antes:
            confere(f'{rot} antes: vida invisivel',
                    out == [400, 400, 400, 400])
        elif acao == 2:
            confere('soco depois: nivel1 nao segura '
                    'perto, 2/3 sim',
                    out == [400, 400, 250, 178])
        else:
            confere(f'{rot} depois: cuidado gradual',
                    out == [400, 323, 250, 178])

rng = random.Random(42)
fech = conta(lambda: plano(4, 5, rng=rng,
                           fech=True) == 4)
rng = random.Random(42)
desesp = conta(lambda: plano(4, 5, rng=rng,
                             desesp=True) == 4)
print('fechamento/desespero especial vida 5%',
      fech, desesp)
confere('fechamento manda, desespero metade',
        fech == 400 and desesp == 283)

for dif, esperado in [(0, [371, 339, 306]),
                      (1, [338, 299, 250]),
                      (2, [323, 250, 178])]:
    out = []
    for vida in (35, 20, 5):
        rng = random.Random(42)
        out.append(conta(lambda: plano(
            4, vida, dif=dif, rng=rng) == 4))
    print('especial dif', dif, out)
    confere(f'escala por dificuldade dif{dif}',
            out == esperado)


def conta_chance(p, seed=7):
    rng = random.Random(seed)
    return conta(lambda: rng.random() < p)


postura = [conta_chance(.88)] + [
    conta_chance(min(.95, .88 + .02 * n))
    for n in (1, 2, 3)]
print('postura dif2', postura)
confere('postura sobe por nivel, teto 95%',
        postura == [354, 359, 368, 373])
maximo = [conta_chance(.50 + .03 * n)
          for n in (0, 1, 2, 3)]
print('MAX dif2', maximo)
confere('MAX chama mais por nivel',
        maximo == [211, 229, 243, 256])
sup_antes = [conta_chance(p)
             for p in (.20, .20, .34, .34)]
sup_depois = [conta_chance(p)
              for p in (.20, .25, .34, .34)]
print('super antes/depois', sup_antes, sup_depois)
confere('super: penhasco vira degrau',
        sup_antes == [93, 93, 147, 147] and
        sup_depois == [93, 112, 147, 147])
confere('cancel dif1/dif2 teto 95%',
        [round(.60 * (1 + .05 * n * .75), 4)
         for n in (0, 1, 2, 3)] ==
        [.6, .6225, .645, .6675] and
        [round(min(.95, .90 * (1 + .05 * n)), 4)
         for n in (0, 1, 2, 3)] ==
        [.9, .945, .95, .95])
confere('cruzado/CD descontam por nivel',
        [round(.35 * (1 - .15 * n), 4)
         for n in (0, 1, 2, 3)] ==
        [.35, .2975, .245, .1925] and
        [round(.55 * (1 - .15 * n), 4)
         for n in (0, 1, 2, 3)] ==
        [.55, .4675, .385, .3025])
confere('limiares 35/25/chip/morto',
        nivel_sim(36) == 0 and nivel_sim(35) == 1
        and nivel_sim(26) == 1 and
        nivel_sim(25) == 2 and
        nivel_sim(9) == 2 and nivel_sim(8) == 3
        and nivel_sim(0) == 0)

print(f'\n{total - len(falhas)}/{total} ok')
raise SystemExit(1 if falhas else 0)
