#!/usr/bin/env python3
"""PIU 5/6: CRITICO ARMADO LEGIVEL + ESFORCO
SEM NOTA SOLTA (0.120.0).

Auditoria das telas/estados dele: golpes/
corpo/sons/CPU ja eram dele (0.116-0.119),
mas o CRITICO atrapalhado (a cada 4o RODADO,
dano x1,6, tropeco na recuperacao) era
invisivel na luta -- so contador interno e
rotulo do painel de treino DURANTE o golpe;
Alex armado/Mushi em postura ja tinham texto
sobre a cabeca. E o ESFORCO desenhava notas
musicais soltas (glifos do dancaT, contra o
sem-nota/instrumento do kit desde a 0.30.0)
que seguiam sobre ele apanhando/caido (hit
nao limpava o dancaT).

Agora: aviso CRITICO ARMADO! sobre ele
(host/CPU/treino/attract pelo contador de
verdade; convidado PvP/replay infere do
snapshot que ja viajava, sem campo novo:
conta entradas em RODADO/forte, duracao do
critico ancora/corrige, fase 0 zera,
salto/seek volta a desconhecido sem aviso
falso), esforco le ESFORCO! sem nota solta
e hit limpo limpa o dancaT. COMANDOS/selecao
ensinam; COMANDOS corrige o saldo do esforco.

Parse na fonte + prova do bug no backup +
simulacao da inferencia e da matriz dos
outros cinco intactos. Sem Java/Kotlin
local: nao e o APK, nao prova o aparelho.
"""
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
ANTES = (RAIZ / 'tools/'
         'MainActivity-antes-v120-piu-critico.kt.bak').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
falhas, total = [], 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') + f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v131) (pino v130) (pino v129) (pino v128) (pino v126) (pino v125) (pino v124) (pino v123) (pino v122) (pino v121) (pino v132) (sem declarar 1.0)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)
confere('bug provado no backup: critico invisivel e nota solta',
        'criticoArmadoPiu' not in ANTES and
        'CRÍTICO ARMADO!' not in ANTES and
        '"♪ ♫ ♪"' in ANTES and
        'alvo.dancaT = 0f' not in ANTES)

# --- leitura do estado (host x convidado) ---
leitura = KT[KT.index('private fun criticoArmadoPiu'):]
leitura = leitura[:leitura.index('private fun ehEliminacao')]
confere('leitura so dele, na luta, vivo e nao caido',
        'l.def.nome != "PIU"' in leitura and
        'fase != 1' in leitura and
        'l.vida <= 0f' in leitura and
        'l.caido' in leitura)
confere('host/CPU/treino/attract: contador de verdade %4==3',
        'l.contadorEspecial % 4 == 3' in leitura)
confere('convidado/replay: conta inferida == 3, sem campo novo',
        'ehConvidadoPvp() || replayAtivo' in leitura and
        'pvpPiuCritico1' in leitura and
        'pvpPiuCritico2' in leitura and
        ') == 3' in leitura)
confere('Assombrado copiando entra (mecanica do estilo)',
        'assombrado' not in leitura)

# --- desenho sobre a cabeca ---
desenho = KT[KT.index('0.120.0 esforco dele sem nota solta'):]
desenho = desenho[:desenho.index('return true', desenho.index(
    'CRÍTICO ARMADO!'))]
confere('esforco le ESFORCO! sem glifo de nota',
        '"ESFORÇO!"' in desenho and
        '♪' not in KT and '♫' not in KT)
confere('aviso CRITICO ARMADO! amarelo do beat, sem idle forcado',
        '"CRÍTICO ARMADO!"' in desenho and
        'criticoArmadoPiu(l) && !idleForcado' in desenho and
        'Color.rgb(250, 204, 21)' in desenho)
confere('textos dos outros estados intactos',
        '"CONTRA-ATAQUE!"' in KT and
        '"PELAS COSTAS!"' in KT)

# --- hit limpa o dancaT ---
dano = KT[KT.index('private fun aplicarDano'):]
dano = dano[:dano.index('private fun atualizarProjeteis')]
confere('hit limpo limpa dancaT junto do contraT',
        'alvo.contraT = 0f' in dano and
        'alvo.dancaT = 0f' in dano and
        dano.index('alvo.contraT = 0f') <
        dano.index('alvo.dancaT = 0f'))

# --- inferencia no snapshot ---
snap = KT[KT.index('private fun pvpSonsDoSnapshot'):]
snap = snap[:snap.index('private fun validarSnapshot')
            if 'private fun validarSnapshot' in snap
            else snap.index('/** 0.53.0')]
confere('inferencia conta entrada em RODADO/forte dele',
        'fun contarCriticoPiu' in snap and
        'l.ataque !in listOf(3, 5)' in snap and
        'anterior in listOf(3, 5)' in snap and
        'l.def.nome != "PIU"' in snap)
confere('duracao do critico ancora a conta em 0',
        'l.ataqueDur >= 0.49f' in snap and
        'l.ataqueDur >= 0.59f' in snap and
        'if (foiCritico) return 0' in snap)
confere('fase 0 zera e contradicao volta a desconhecido',
        'if (fase == 0) return 0' in snap and
        'return if (nova == 0) -1 else nova' in snap)
confere('primeiro snapshot ancora fase0/critico, resto -1',
        'fun ancoraCriticoPiu' in snap and
        'pvpPiuCritico1 = ancoraCriticoPiu(j1)' in snap and
        'pvpPiuCritico2 = ancoraCriticoPiu(j2)' in snap)
confere('seek/replay e inicio do PvP zeram a conta',
        KT.count('pvpPiuCritico1 = -1') >= 3 and
        KT.count('pvpPiuCritico2 = -1') >= 3)
confere('protocolo sem campo novo (contador nao viaja)',
        'contadorEspecial' not in
        KT[KT.index('private fun pvpCodificarLutador'):
           KT.index('private fun pvpMontarSnapshot')])

# duracoes reais do rodado que ancoram a inferencia
confere('duracoes na fonte: normal 0,40/0,50 critico +0,10',
        'l.ataqueDur = (if (forte) 0.50f else 0.40f) +' in KT and
        'if (critico) 0.10f else 0f // tropeco' in KT and
        'l.contadorEspecial % 4 == 0' in KT)


# --- simulacao da inferencia (espelho da regra) ---
def contar(fase, nome, ataque, anterior, dur, conta):
    if fase == 0:
        return 0
    if nome != 'PIU' or ataque not in (3, 5) or \
            anterior in (3, 5):
        return conta
    foi_critico = (ataque == 3 and dur >= 0.49) or \
        (ataque == 5 and dur >= 0.59)
    if foi_critico:
        return 0
    if conta < 0:
        return -1
    nova = (conta + 1) % 4
    return -1 if nova == 0 else nova


def ancora(fase, nome, ataque, dur):
    if fase == 0:
        return 0
    if nome == 'PIU' and ((ataque == 3 and dur >= 0.49) or
                          (ataque == 5 and dur >= 0.59)):
        return 0
    return -1


# round inteiro acompanhado: armado antes do 4o
conta = ancora(0, 'PIU', 0, 0)
seq = []
for _ in range(4):
    seq.append(conta == 3)  # armado antes de gastar
    conta = contar(1, 'PIU', 3, 0, 0.50 if conta == 3
                   else 0.40, conta)
confere('simulacao: armado so antes do 4o RODADO',
        seq == [False, False, False, True] and conta == 0,
        str(seq))
# forte critico tambem ancora; curto (7) nao conta
conta = contar(1, 'PIU', 7, 0, 0.30, 3)
confere('simulacao: rodado curto nao gasta o critico',
        conta == 3)
conta = contar(1, 'PIU', 5, 2, 0.60, 3)
confere('simulacao: forte critico ancora em 0', conta == 0)
# seek no meio: desconhecido ate ancorar no critico
conta = ancora(1, 'PIU', 0, 0)
confere('simulacao: seek sem aviso falso', conta == -1)
conta = contar(1, 'PIU', 3, 0, 0.40, conta)
confere('simulacao: normal nao ancora (segue -1)', conta == -1)
conta = contar(1, 'PIU', 3, 0, 0.50, conta)
confere('simulacao: critico observado ancora em 0', conta == 0)
conta = ancora(1, 'PIU', 5, 0.60)
confere('simulacao: seek caindo no critico ancora', conta == 0)
# snapshot perdido: contradicao volta a desconhecido
conta = contar(1, 'PIU', 3, 0, 0.40, 3)
confere('simulacao: contradicao (normal fechando 0) vira -1',
        conta == -1)
# outros lutadores nao contam nem ancoram
confere('simulacao: outros cinco nao contam',
        all(contar(1, n, 3, 0, 0.50, 2) == 2
            for n in ('DARKNESS', 'BATUTA', 'NUSCAS',
                      'ALEX', 'MUSHI')) and
        all(ancora(1, n, 3, 0.50) == -1
            for n in ('DARKNESS', 'BATUTA', 'NUSCAS',
                      'ALEX', 'MUSHI')))
# mesmo ataque repetido no snapshot nao conta de novo
confere('simulacao: rodado em andamento nao reconta',
        contar(1, 'PIU', 3, 3, 0.40, 1) == 1 and
        contar(1, 'PIU', 5, 3, 0.60, 1) == 1)
# fase 0 do round novo zera dos dois lados
confere('simulacao: round novo zera a conta',
        contar(0, 'PIU', 0, 3, 0, 3) == 0 and
        ancora(0, 'PIU', 0, 0) == 0)

# --- textos ensinando ---
confere('selecao ensina o 4o critico',
        'RODADO: avança girando, 4º é o crítico' in KT)
confere('COMANDOS ensina o aviso e o saldo do esforco',
        'o aviso CRÍTICO ARMADO! sobre ele mostra' in KT and
        'também no convidado e no replay' in KT and
        'cura um pouco e devolve 10 de energia' in KT and
        'saldo -10' in KT and
        'recupera um pouco de vida e energia' not in KT)

# --- intactos ---
confere('super canonico 70/22,984 e dano dele intactos',
        '"PIU" -> listOf(12f, 24f, 58f, 22.984f)' in KT and
        'if (critico) 1.6f else 1f' in KT and
        'l.vida = min(l.vidaMaxAtual(), l.vida + 4f)' in KT)
confere('total 5984 subquadros em 345 clips (pino v121)',
        '5984 subquadros em 389 clips' in KT)
cab = KT.split('Mobile 0.120.0')[1].split('Mobile 0.119.0')[0]
confere('cabecalho honesto sem prometer 100%',
        'nao desenho a mao quadro a quadro' in cab and
        'sem' in cab and 'prometer 100%' in cab and
        'raposa' in cab)

print(f'\n{total - len(falhas)}/{total} conferencias OK')
raise SystemExit(1 if falhas else 0)
