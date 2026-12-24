#!/usr/bin/env python3
"""CPU LE O RELOGIO DO MAX DO OPONENTE
(0.148.0, paridade R36S v2.22.0). Espelho do
recurso proprio (0.138.0) e fim do binario da
ameaca (0.136.0): o MAX do oponente valia 2
do primeiro ao ultimo frame e super+MAX
tambem 2 -- ela atravessava a janela cheia
de longe sem esperar e ligava o MAX proprio
pra responder janela de 0,5s. Agora nivel
2=cheio (>3s), 1=expirando (ultimos 3s);
ameaca soma base SDM 2/super 1 + nivel, teto
3; espera de longe contra janela cheia
(desespero nao espera, fechamento manda);
MAX proprio so responde janela cheia.
Parse + prova no backup + simulacao
antes/depois. Sem Java/Kotlin: nao e o APK."""
import pathlib
import random

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
ANTES = (RAIZ / 'tools/'
         'MainActivity-antes-v148-cpu-max-oponente'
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


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)
confere('README 0.154.0 no topo (pino v154) (pino v153) (pino v152) (pino v151) (pino v150) (pino v149)',
        '> **0.154.0 (3 SLOTS DE SAVE'
        in README[:400])

# --- lacuna provada no backup ---
confere('bug backup: 0.147.0 sem relogio MAX oponente',
        'VERSAO_JOGO = "0.147.0"' in ANTES and
        'cpuMaxOponenteNivel' not in ANTES)
confere('bug backup: ameaca binaria do MAX',
        'alvo.maxT > 0f -> 2' in ANTES)
confere('bug backup: MAX-resposta sem relogio',
        '0.05f * cpuAmeaca(alvo) * '
        'cpuCantoEscala(dif)' in ANTES)
confere('bug backup: latch so quando sobe',
        'ameacaCpu > cpuAmeacaAtual' in ANTES and
        'ameacaAttract > attractAmeacaAtual'
        in ANTES)

# --- nivel/ameaca na fonte nova ---
nivel = corpo(KT, 'private fun cpuMaxOponenteNivel(',
              'private fun cpuAmeaca(')
confere('nivel: cheio 2, expirando 1 (limiar 3s)',
        'alvo.maxT <= 3f) 1 else 2' in nivel and
        'alvo.maxT <= 0f) return 0' in nivel)
confere('nivel: castigo/oki manda (gate da ameaca)',
        'alvo.tonturaT > 0f' in nivel and
        'alvo.guardaQuebradaT > 0f' in nivel and
        'alvo.caido' in nivel)
ameaca = corpo(KT, 'private fun cpuAmeaca(',
               'private fun cpuAmeacaAjustaPlano(')
confere('ameaca soma base + nivel, teto 3',
        'min(3, base +' in ameaca and
        'cpuMaxOponenteNivel(alvo))' in ameaca and
        'alvo.maxT > 0f -> 2' not in ameaca)
ajusta = corpo(KT,
               'private fun cpuAmeacaAjustaPlano(',
               'private fun cpuAmeacaDeltaSuper(')
confere('espera de longe so janela cheia',
        'cpuMaxOponenteNivel(alvo) == 2' in ajusta
        and 'dist > 320f' in ajusta and
        'acao in listOf(1, 8, 6, 11, 9)' in ajusta)
confere('espera: desespero nao espera, chip manda',
        'cpuRelogioRegime(cpu, alvo) >= 0' in ajusta
        and 'cpuRelogioFechamento(alvo)) return acao'
        in ajusta and
        'alvo.hitstun > 0f' in ajusta)
confere('leitura 30/55/80, ameaca 1 x0,65',
        '0 -> 0.30f; 2 -> 0.80f; else -> 0.55f'
        in ajusta and
        'ameaca == 1) chance *= 0.65f' in ajusta)
dmax = corpo(KT, 'private fun cpuAmeacaDeltaMax(',
             'private fun cpuTonturaNivel(')
confere('MAX proprio so responde janela cheia',
        'cpuMaxOponenteNivel(alvo) == 1' in dmax and
        'val responde = cpuAmeaca(alvo) -' in dmax)
confere('cadeia luta+attract na ameaca (depois canto)',
        KT.count('cpuAmeacaAjustaPlano(') == 3 and
        KT.index('cpuCantoAjustaPlano(cpuAcao') <
        KT.index('cpuAmeacaAjustaPlano(cpuAcao') <
        KT.index('cpuRelogioAjustaPlano(cpuAcao'))
confere('latch entra/muda (cai pro expirando) x2',
        'ameacaCpu != cpuAmeacaAtual' in KT and
        'ameacaAttract != attractAmeacaAtual' in KT
        and 'cpuAmeacaAtual = 0' in KT and
        'attractAmeacaAtual = 0' in KT)
confere('MAX compartilhado herda delta (attract)',
        KT.count('cpuAmeacaDeltaMax(') == 2 and
        'cpuAmeacaDeltaMax(outro,' in KT)
confere('COMANDOS ensina relogio do MAX',
        'RELÓGIO do seu MAX' in KT and
        'últimos 3s ela volta a entrar' in KT)
confere('sem campo novo protocolo (leitura local)',
        'snapshot' not in nivel and
        'cpuMaxOponenteNivel' in KT)
confere('QuadroAnim intactos (5984 subquadros)',
        KT.count('QuadroAnim(') ==
        ANTES.count('QuadroAnim('))

# --- simulacao espelho antes/depois ---
PERTO = [2, 2, 3, 5, 0, 6, 7, 10, 10, 9]
LONGE = [8, 8, 11, 11, 1, 4, 9]
RISCO = {2, 3, 4, 7, 9, 12, 6, 11}
APROX = {1, 8, 6, 11, 9}


def nivel_sim(max_t):
    return 0 if max_t <= 0 else (1 if max_t <= 3
                                 else 2)


def ameaca_sim(max_t, depois, super_=False,
               sdm=False):
    if not depois:
        if max_t > 0 or sdm:
            return 2
        return 1 if super_ else 0
    base = 2 if sdm else (1 if super_ else 0)
    return min(3, base + nivel_sim(max_t))


def sim(lista, dist, metrica, max_t, dif=2,
        depois=False, super_=False, regime=0):
    rng = random.Random(42)
    n = 0
    for _ in range(400):
        acao = rng.choice(lista)
        ameaca = ameaca_sim(max_t, depois, super_)
        if ameaca:
            chance = {0: .30, 1: .55,
                      2: .80}[dif]
            if ameaca == 1:
                chance *= .65
            if (depois and nivel_sim(max_t) == 2
                    and dist > 320 and regime >= 0
                    and acao in APROX):
                acao = 5 if rng.random() < chance \
                    else acao
            elif rng.random() < chance:
                if acao in (2, 3, 4, 7, 9, 12, 6, 11):
                    acao = 5
                elif acao == 8:
                    acao = 1 if dist > 320 else 5
        if acao in metrica:
            n += 1
    return n


antes_perto = [sim(PERTO, 150, RISCO, t)
               for t in (8, 3, 0.5)]
depois_perto = [sim(PERTO, 150, RISCO, t,
                    depois=True)
                for t in (8, 3, 0.5)]
print('perto risco antes/depois',
      antes_perto, depois_perto)
confere('perto antes: relogio invisivel 46/46/46',
        antes_perto == [46, 46, 46])
confere('perto depois: expirando volta a entrar',
        depois_perto == [46, 112, 112] and
        sim(PERTO, 150, RISCO, 0,
            depois=True) == 231)
antes_longe = [sim(LONGE, 400, APROX, t)
               for t in (8, 3, 0.5)]
depois_longe = [sim(LONGE, 400, APROX, t,
                    depois=True)
                for t in (8, 3, 0.5)]
print('longe aproxima antes/depois',
      antes_longe, depois_longe)
confere('longe antes: atravessa janela 213/213/213',
        antes_longe == [213, 213, 213])
confere('longe depois: espera cheia, entra expirando',
        depois_longe == [76, 251, 251])
confere('desespero nao espera (213)',
        sim(LONGE, 400, APROX, 8, depois=True,
            regime=-2) == 213)
for dif, esp_perto, esp_longe in [
        (0, [157, 186], [233, 305]),
        (1, [105, 149], [158, 275])]:
    perto = [sim(PERTO, 150, RISCO, t, dif=dif,
                 depois=True) for t in (8, 0.5)]
    longe = [sim(LONGE, 400, APROX, t, dif=dif,
                 depois=True) for t in (8, 0.5)]
    print('dif', dif, 'perto/longe', perto, longe)
    confere(f'escala por dificuldade dif{dif}',
            perto == esp_perto and
            longe == esp_longe)
confere('nunca sempre (espera/respeito < 400)',
        depois_longe[0] > 0 and
        depois_perto[0] > 0)
confere('ameaca soma: super+cheio 3, exp 1/2',
        ameaca_sim(8, True, super_=True) == 3 and
        ameaca_sim(0.5, True, super_=True) == 2 and
        ameaca_sim(0.5, True) == 1 and
        ameaca_sim(8, True) == 2 and
        ameaca_sim(8, True, sdm=True) == 3 and
        ameaca_sim(0, True) == 0)
confere('limiares 3s/morto',
        nivel_sim(8) == 2 and nivel_sim(3.1) == 2
        and nivel_sim(3) == 1 and
        nivel_sim(0.5) == 1 and nivel_sim(0) == 0)


def conta(p, seed=7):
    rng = random.Random(seed)
    return sum(rng.random() < p for _ in range(400))


# MAX-resposta dif2: base .50 + delta .05*responde
max_antes = [conta(p) for p in (.60, .60, .60)]
max_depois = [conta(p) for p in (.60, .50, .65, .55)]
print('MAX-resposta antes/depois',
      max_antes, max_depois)
confere('MAX-resposta: nao liga pra janela acabando',
        max_antes == [257, 257, 257] and
        max_depois == [257, 211, 269, 237])
# super proprio desconta -0.05*ameaca (base .20)
confere('super: desconto cai no expirando',
        conta(.20 - .10) == 44 and
        conta(.20 - .05) == 71)

print(f'\n{total - len(falhas)}/{total} ok')
raise SystemExit(1 if falhas else 0)
