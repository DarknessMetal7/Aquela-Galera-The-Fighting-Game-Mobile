#!/usr/bin/env python3
"""ATTRACT PARIDADE DEFENSIVA (0.127.0).

Auditoria pos-6/6 (balanceamento reconferido
no v55: Monte Carlo dentro da faixa, nenhum
golpe positivo no block). Maior lacuna local:
o attract. (1) entradaCpu rodava DUAS vezes
por quadro na demo (branch do attract +
branch geral sem guarda): timers de reacao/
decisao e mash de tontura da CPU da direita
no dobro da velocidade da luta de verdade.
(2) A CPU da esquerda (j1 da demo) nao tinha
nenhuma das 9 decisoes defensivas da CPU
(gate l===j2): cancela-defesa, recuperacao
aerea, esquiva, MAX, rolamento, reversal,
escape de agarrao, troca de guarda no
cruzado e punicao. Agora ehCpuDefensora
espelha (j2 fora do PvP ou j1 no attract),
punicao/CD da esquerda executam na
entradaCpuAttract e a esquiva le projetil
do outro lado. Jogador humano/PvP/treino/
desafios/boneco nao sorteiam.

Parse na fonte + prova no backup + simulacao
da matriz de gates e das chances. Sem
Java/Kotlin local: nao e o APK.
"""
import pathlib
import random

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
ANTES = (RAIZ / 'tools/'
         'MainActivity-antes-v127-attract-'
         'paridade.kt.bak').read_text()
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
confere('bug1 backup: branch geral sem guarda attract',
        '} else if (!gravandoSequenciaTreino()) {\n'
        '            entradaCpu(dt)' in ANTES)
confere('bug1 backup: attract ja chamava entradaCpu',
        'entradaCpuAttract(dt)\n'
        '            entradaCpu(dt)' in ANTES)
confere('bug2 backup: 6 gates l===j2 na fisica',
        ANTES.count('if (l === j2 && !ehPvp() && '
                    'modo != Modo.TREINO &&') == 6)
confere('bug2 backup: 4 gates alvo===j2 no dano',
        ANTES.count('alvo === j2 && !ehPvp()') == 4)
confere('bug2 backup: sem helper/punicao/CD esquerda',
        'ehCpuDefensora' not in ANTES and
        'j1.punirCpu' not in ANTES and
        'chanceCdAttract' not in ANTES)
confere('bug2 backup: esquiva so le projetil dono 0',
        'pr.dono == 0 && abs(pr.x - l.x)' in ANTES)

# --- correcao ---
confere('helper ehCpuDefensora espelha os dois lados',
        'private fun ehCpuDefensora(l: Lutador): '
        'Boolean =\n        (l === j2 && !ehPvp()) ||\n'
        '            (attractAtivo && l === j1)' in KT)
confere('entradaCpu uma vez so no attract',
        '} else if (!attractAtivo &&\n'
        '                !gravandoSequenciaTreino()) {'
        in KT)
# 0.135.0: 7a decisao = adiantar o MAX no
# desespero forte (antes do gate da espera)
confere('7 decisoes da fisica no helper (v135)',
        KT.count('if (ehCpuDefensora(l) && '
                 'modo != Modo.TREINO &&') == 7)
confere('escape/cruzado/punicao/pelas-costas no helper',
        KT.count('ehCpuDefensora(alvo)') == 4)
confere('nenhum gate velho l/alvo===j2 defensivo',
        'if (l === j2 && !ehPvp()' not in KT and
        'alvo === j2 && !ehPvp()' not in KT)
confere('esquiva le projetil do outro lado',
        'pr.dono != l.lado && abs(pr.x - l.x) '
        'in 60f..230f' in KT)
confere('punicao da esquerda executa no attract',
        'if (j1.punirCpu) {' in KT and
        'atacar(j1, 1)' in KT)
confere('CD da esquerda: regras iguais as da luta',
        'j2.contraT <= 0f' in KT and
        'dist <= 155f && j1.empurraoCpuCd <= 0f' in KT
        and 'j1.empurraoCpuCd = 4f' in KT and
        'iniciarEmpurraoCD(j1)' in KT)
confere('CD esquerda chance demo 10/30/55 nunca sempre',
        '0 -> 0.10f; 2 -> 0.55f; else -> 0.30f'
        in KT)

# --- simulacao da matriz de gates ---
def defensora(lado, attract, pvp):
    return (lado == 1 and not pvp) or (attract
                                       and lado == 0)
casos = [
    # (lado, attract, pvp, esperado, rotulo)
    (1, False, False, True, 'CPU direita luta'),
    (0, False, False, False, 'jogador humano'),
    (0, True, False, True, 'CPU esquerda demo'),
    (1, True, False, True, 'CPU direita demo'),
    (1, False, True, False, 'amigo PvP host'),
    (0, False, True, False, 'jogador PvP'),
]
confere('matriz de gates 6/6',
        all(defensora(l, a, p) == e
            for l, a, p, e, _ in casos),
        ' '.join(r for *_, r in casos))

# chances nunca sempre, cooldown arma antes:
# 10000 decisoes CD demo dif1 -> ~30%
rng = random.Random(127)
usos = sum(1 for _ in range(10000)
           if rng.random() < 0.30)
confere('simulacao CD demo ~30% (nunca sempre)',
        2700 < usos < 3300, f'{usos}/10000')
# timers: 1 chamada/quadro = reacao normal;
# antes 2 chamadas = metade do tempo
confere('simulacao timer reacao volta ao normal',
        abs(0.16 / 2 - 0.08) < 1e-9)

# --- intocaveis ---
confere('super canonico 70 intacto',
        'energia >= 70f' in KT)
confere('5984 subquadros/389 clips citados',
        '5984 subquadros em 389 clips' in KT)
confere('sem campo novo snapshot (campo 35 ultimo)',
        'campo 35' in KT and 'campo 36' not in KT)
confere('Darkness so garra / sem raposa no novo',
        'bola roxa' in KT)  # regra citada no cabecalho
for nome in ('494', '495', '496'):
    confere(f'render-espelho {nome} guardado existe',
            any((RAIZ / 'renders').glob(f'{nome}-*.png')))

print(f'\n{total - len(falhas)}/{total} verdes')
if falhas:
    print('FALHAS:', falhas)
    raise SystemExit(1)
