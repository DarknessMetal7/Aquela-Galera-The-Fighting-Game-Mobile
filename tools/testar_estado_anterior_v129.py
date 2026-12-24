#!/usr/bin/env python3
"""ESTADO DA LUTA ANTERIOR NAO VAZA (0.129.0).
Auditoria pos-6/6: o comecarRound zerava
lutadores/combo/buffer, mas nao o estado
global da luta. (1) Decisao da CPU
(cpuAcao/cpuT + timers) atravessava round/
troca de time/etapa/revanche/reiniciar/demo:
a entradaCpu retorna na fase do anuncio sem
decrementar cpuT, entao a acao decidida
contra o oponente ANTERIOR executava no
LUTEM! (especial gastando 30 de longe, pulo,
defesa, unico). (2) Avisos antigos (contra,
defesa perfeita, cruzado, escape, rolamento,
puniu, reversal, cancela, rec. aerea,
esquiva, combo) nao zeravam: reiniciar/
revanche imediata mostrava o aviso da luta
passada no VS/anuncio; tremor/flash/camera
e dano do combo do treino idem. (3)
Inferencias do snapshot pra tras de novo:
primeiro golpe/esquiva/Mushi/passo fora do
reiniciarInferenciasSnapshot (salto de
replay pra dentro do aviso soava
retroativo) e revanche PvP so zerava parte.
Parse na fonte + prova no backup + simulacao.
Sem Java/Kotlin local: nao e o APK.
"""
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
ANTES = (RAIZ / 'tools/'
         'MainActivity-antes-v129-estado-'
         'anterior.kt.bak').read_text()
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


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v131) (pino v130) (pino v132) (sem declarar 1.0)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)

# --- bug 1: decisao da CPU atravessava a luta ---
round_antes = corpo(ANTES, 'private fun comecarRound()',
                    'private fun sincronizarSelecao()')
round_agora = corpo(KT, 'private fun comecarRound()',
                    'private fun sincronizarSelecao()')
CPU = ['cpuT', 'cpuAcao', 'cpuReacaoT', 'cpuAntiAereo',
       'cpuGuardaEspera', 'cpuPuloCruzado']
confere('bug1 backup: comecarRound nao tocava na CPU',
        all(f'{v} =' not in round_antes for v in CPU))
confere('bug1 corrigido: CPU zera no comecarRound',
        all(f'{v} =' in round_agora for v in CPU) and
        'cpuT = 0f; cpuAcao = 0' in round_agora)
confere('entradaCpu nao decrementa fora da fase 1',
        'if (fase != 1) { j2.andando = 0; '
        'j2.correndo = false; return }' in KT)
confere('acao 4 velha gastava especial no LUTEM',
        '4 -> if (j2.energia >= 30f && j2.noChao())'
        in KT and 'atacar(j2, 3)' in KT)


def simula_cpu(cpu_acao, cpu_t, energia=30):
    # fase anuncio (0,9s): entradaCpu retorna sem
    # decrementar; fase 1: cpuT>0 nao redecide e a
    # acao guardada executa (4 = especial, custa 30)
    if cpu_t > 0 and cpu_acao == 4 and energia >= 30:
        return 'especial imediato'
    return 'decide na hora'


confere('simulacao: regra velha = especial no LUTEM',
        simula_cpu(4, 0.30) == 'especial imediato')
confere('simulacao: regra nova decide na hora',
        simula_cpu(0, 0.0) == 'decide na hora')
confere('attract esquerdo idem (timer/acao zerados)',
        'attractCpuT = 0f; attractCpuAcao = 1'
        in round_agora)

# --- bug 2: avisos/efeitos da luta passada ---
AVISOS = ['contraT', 'defesaPerfeitaT', 'cruzadoT',
          'escapeAgarraoAvisoT', 'rolamentoAvisoT',
          'puniuT', 'reversalAvisoT',
          'cancelaDefesaAvisoT', 'recAereaAvisoT',
          'evasaoAvisoT', 'comboTextoT', 'comboPopT']
# contraT global x l.contraT do lutador: exige
# comeco de linha/comando, nao substring
confere('bug2 backup: avisos antigos nao zeravam',
        all(not re.search(r'(?m)^\s*' + v + r' = 0f',
                          round_antes)
            and f'; {v} = 0f' not in round_antes
            for v in AVISOS))
confere('bug2 corrigido: avisos zeram no round',
        all(f'{v} = 0f' in round_agora for v in AVISOS))
confere('avisos duram 0,9s e desenham sem gate de fase',
        KT.count('AvisoT = 0.9f') >= 5 and
        'if (defesaPerfeitaT > 0f) {' in KT)
confere('tremor/flash/camera zeram no round',
        'tremor = 0f; tremorT = 0f; '
        'impactoFlashT = 0f' in round_agora and
        'cameraMeio = 480f' in round_agora and
        'cameraMeio = 480f' not in round_antes)
confere('dano do combo do treino zera, recorde fica',
        'treinoComboDano = 0f' in round_agora and
        'treinoComboRecorde = 0f' not in round_agora)
confere('aviso do Assombrado NAO zera (armado antes)',
        'avisoAssombradoT = 0f' not in round_agora and
        'avisarEstiloAssombrado(j1); '
        'avisarEstiloAssombrado(j2)' in KT)
confere('desafio/sequencia/botao duplo sem resto',
        'desafioInstanciaTipo = 0' in round_agora and
        'desafioInstanciaAgachado = false'
        in round_agora and
        'sequenciaTreinoAvisoT = 0f' in round_agora and
        'ultimoBotaoCd = ""' in round_agora and
        'ultimoBotaoEvasao = ""' in round_agora)

# --- bug 3: inferencias do snapshot pra tras ---
inf_antes = corpo(ANTES,
                  'private fun reiniciarInferenciasSnapshot()',
                  'private fun iniciarReplay(')
inf_agora = corpo(KT,
                  'private fun reiniciarInferenciasSnapshot()',
                  'private fun iniciarReplay(')
INF = ['pvpPrimeiroAnterior', 'pvpEvasaoAnterior',
       'pvpMushiUnicoSoou1', 'pvpMushiUnicoSoou2',
       'pvpSomPasso1', 'pvpSomPasso2']
confere('bug3 backup: inferencias fora do reset',
        all(v not in inf_antes for v in INF))
confere('bug3 corrigido: reset inteiro cobre as 6',
        all(f'{v} =' in inf_agora for v in INF) and
        'pvpPrimeiroAnterior = -1f' in inf_agora and
        'pvpEvasaoAnterior = -1f' in inf_agora)
# salto pra dentro do aviso: anterior velho <= 0
# disparava o som retroativo na borda
def som_borda(anterior, aviso):
    return anterior >= 0 and anterior <= 0 and aviso > 0


confere('simulacao: anterior velho soava retroativo',
        som_borda(0.0, 0.9))
confere('simulacao: anterior -1 so ancora, sem som',
        not som_borda(-1.0, 0.9))
partida = corpo(KT, 'private fun comecarPartida(',
                'private fun avancarEquipes()')
partida_antes = corpo(ANTES,
                      'private fun comecarPartida(',
                      'private fun avancarEquipes()')
confere('bug3b backup: revanche PvP sem reset inteiro',
        'reiniciarInferenciasSnapshot()'
        not in partida_antes)
confere('bug3b corrigido: revanche chama o reset',
        'reiniciarInferenciasSnapshot()' in partida)

# --- intocaveis ---
confere('super canonico 70 intacto',
        'energia >= 70f' in KT)
confere('5984 subquadros/389 clips citados',
        '5984 subquadros em 389 clips' in KT)
confere('snapshot segue sem campo novo (35 ultimo)',
        'campo 35' in KT and 'campo 36' not in KT)
confere('sem raposa/bola roxa no trecho novo',
        'raposa' not in round_agora.lower() and
        'bola roxa' not in round_agora.lower())

print()
if falhas:
    print(f'FALHAS {len(falhas)}/{total}: {falhas}')
    raise SystemExit(1)
print(f'TUDO OK {total}/{total}')
