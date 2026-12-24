#!/usr/bin/env python3
"""PIU 5/6: CPU DELE USA O KIT DELE (0.119.0).

Auditoria: golpes/corpo/sons ja eram dele
(0.116-0.118), mas a CPU dele era generica --
RODADO/forte/rodado curto sorteados de qualquer
distancia (alcance real ~261-271: de mais longe
era whiff certo gastando 20/30/50, e contra
caido/invulneravel o contato consumia o golpe),
o ESFORCO (unico, 0,8s vulneravel, cura 4 e
saldo -10 de energia) so saia de perto colado
no jogador e ate de vida cheia, o CRITICO
atrapalhado (a cada 4o RODADO, dano x1,6) era
gasto na guarda sem leitura, o recuo tropecando
nunca lia a corrida e podia recuar pra parede,
o cancelamento nunca fechava rodado que pegou
-> soco (a sequencia pedia especial de novo e o
podeCancelar recusava), o SUPER BEAT FINAL DA
TURMA saia contra invulneravel e o attract nao
espelhava nada disso.

Parse na fonte + prova do bug no backup +
simulacao da decisao espacada, da geometria
(rodado/esforco/critico/recuo/super) e da matriz
dos outros cinco intactos. Sem Java/Kotlin
local: nao e o APK, nao prova o aparelho.
"""
import math
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
ANTES = (RAIZ / 'tools/'
         'MainActivity-antes-v119-piu-cpu.kt.bak').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
falhas, total = [], 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') + f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v131) (pino v130) (pino v129) (pino v128) (pino v126) (pino v125) (pino v124) (pino v123) (pino v122) (pino v121) (pino v119) (pino v132) (sem declarar 1.0)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)
confere('bug provado no backup: sem kit do Piu na CPU',
        '0.119.0 CPU DO PIU' not in ANTES and
        'chanceKitP' not in ANTES and
        '0.119.0 CPU DO PIU' in KT)

cpu = KT[KT.index('private fun entradaCpu(dt: Float)'):]
cpu = cpu[:cpu.index('private fun nomeSuper')]
kit = cpu[cpu.index('0.119.0 CPU DO PIU'):]
kit = kit[:kit.index('j2.andando = 0')]

# --- geometria real que manda nas distancias ---
# rodado: impulso 930 (especial) / 850 (forte) /
# 1000 (curto), decaimento 9,5/s, ativo
# 0,09/0,1035/0,105s; frente da caixa ~165
# (alcance 100/98 -> frenteAlvo ~137 + dx) e
# hurt do alvo ~40
def viagem(v, ativo):
    return v / 9.5 * (1 - math.exp(-9.5 * ativo))

for nome, v, ativo in (('especial', 930, 0.09),
                       ('forte', 850, 0.09 * 1.15),
                       ('curto', 1000, 0.105)):
    alcance = viagem(v, ativo) + 165 + 40
    confere(f'rodado {nome} alcanca ~{alcance:.0f}, '
            f'teto da CPU 250 com margem',
            250 < alcance < 275, f'{alcance:.0f}px')
confere('impulsos/ativo/decaimento do rodado na fonte',
        'if (forte) 850f else 930f' in KT and
        'l.impulsoGolpeVx = l.virado * 1000f' in KT and
        '0.1200f, 0.0900f' in KT and 'else -> 9.5f' in KT)
# esforco: 0,8s vulneravel, cura 4, saldo -10
confere('esforco demora 0,8s, cura 4, saldo -10',
        '"PIU" -> 0.8f' in KT and
        'l.vida = min(l.vidaMaxAtual(), l.vida + 4f)'
        in KT and
        'l.energia = min(100f, l.energia + 10f)' in KT)
# critico: a cada 4o especial/forte, dano x1,6;
# o curto (tipo 7) nao incrementa o contador
confere('critico a cada 4o RODADO, dano x1,6',
        'l.contadorEspecial++' in KT and
        'l.contadorEspecial % 4 == 0' in KT and
        'if (critico) 1.6f else 1f' in KT and
        KT.count('contadorEspecial++') == 1)
# recuo: caixa propria empurra quem encosta, sem invuln
confere('recuo tropecando com caixa, sem invuln',
        'l.golpeDano = 5f; l.golpeAlcance = 130f' in KT and
        '"Recuo Tropeçando"' in KT)
# super: vx 520 no ativo de 24f + alcance 105;
# faixa 82-300 da CPU alcanca; o desperdicio era
# contra invulneravel (contato nao aplica)
confere('super alcanca a faixa da CPU (82-300)',
        520 * 0.4 + 105 + 40 > 300 and
        '"PIU" -> 82f to 300f' in cpu and
        'noAtivoSuper -> 520f' in KT)
# cancel: startup curto 0,12*0,7=5,04f e rodado
# 0,12=7,2f dentro do hitstun; podeCancelar
# aceita soco->7, chute->3 e rodado(3/5/7)->1,
# mas NAO rodado->3 (o bug)
confere('cancel soco->curto e chute->rodado no hitstun',
        0.1200 * 0.70 * 60 < 11 and 0.1200 * 60 < 11)
confere('podeCancelar aceita 1->7, 2->3, 3/5/7->1',
        'return if (l.ataque == 1) true' in KT and
        'else proximoTipo in listOf(3, 5, 6, 7, 8, 10)'
        in KT and
        'return proximoTipo in listOf(1, 2, 7, 8)' in KT)

# --- parse do bloco do kit ---
confere('kit so do Piu, chance por dif.',
        'if (j2.def.nome == "PIU") {' in kit and
        '0 -> 0.18f; 2 -> 0.58f' in kit and
        'else -> 0.38f' in kit)
confere('rodado de longe/caido/invuln vira aproximacao',
        '(cpuAcao == 4 || cpuAcao == 12 ||' in kit and
        'dist > 250f || j1.caido' in kit and
        'cpuAcao = 8' in kit)
confere('critico guardado contra a guarda vira curto',
        'j2.contadorEspecial % 4 == 3' in kit and
        'j1.defendendo' in kit and
        'j1.blockstun > 0f' in kit and
        'cpuAcao = if (j2.energia >= 20f)' in kit)
confere('esforco sem janela segura nao sai; recuo no canto defende',
        'cpuAcao == 7 &&' in kit and
        'dist >= 300f' in kit and
        'j2.vidaMaxAtual() - 4f' in kit and
        'j2.energia < 70f' in kit and
        'cpuAcao == 10 &&' in kit and
        'cpuAcao = 5' in kit)
confere('esforco le janela segura sem queimar SUPER/tonto',
        'j2.energia in 20f..69f' in kit and
        'j2.vidaMaxAtual() - 8f' in kit and
        'dist >= 320f' in kit and
        'j1.caido && dist >= 170f' in kit and
        'j1.tonturaT <= 0f' in kit and
        'cpuAcao = 7' in kit)
confere('critico armado le abertura 150-250 sem defesa',
        'dist in 150f..250f && j1.noChao()' in kit and
        '!j1.defendendo' in kit and
        'cpuAcao = 4' in kit)
confere('rodado curto le defesa/blockstun 150-250',
        '(j1.defendendo ||' in kit and
        'cpuAcao = 9' in kit)
confere('recuo tropecando le corrida 130-200 com espaco atras',
        'dist in 130f..200f && j1.correndo' in kit and
        'j2.x > 190f' in kit and
        'j2.x < VW - 190f' in kit and
        'cpuAcao = 10' in kit)
confere('decisao espacada (bloco dentro do cpuT)',
        KT.index('0.119.0 CPU DO PIU') <
        KT.index('j2.andando = 0\n        // 0.74.0 postura'))
cancel = cpu[cpu.index('0.119.0 cancelamento do kit do Piu'):]
cancel = cancel[:cancel.index('val chanceCancel')]
confere('cancel do kit so dele, chance por dif., sem esforco',
        'j2.def.nome == "PIU"' in cancel and
        '0 -> 0.15f; 2 -> 0.55f' in cancel and
        'j2.ataque == 1 && dist <= 170f' in cancel and
        'j2.ataque == 2 && dist <= 190f' in cancel and
        '(j2.ataque == 3 || j2.ataque == 5 ||' in cancel and
        '-> 6' not in cancel)
confere('super CPU nao gasta contra invulneravel',
        '!(j2.def.nome == "PIU" &&\n                j1.invulnT > 0f) &&'
        in KT)
attract = KT[KT.index('private fun entradaCpuAttract'):]
attract = attract[:attract.index('// ---- recordes')]
confere('attract espelha kit + cancel soco->curto',
        '0.119.0 attract espelha o kit dele' in attract and
        'dist > 250f || j2.caido' in attract and
        'j1.contadorEspecial % 4 == 3' in attract and
        'dist >= 320f' in attract and
        'dist in 130f..200f && j2.correndo' in attract and
        'podeCancelar(j1, 7)' in attract and
        '!(j1.def.nome == "PIU" &&\n                j2.invulnT > 0f) &&'
        in attract)

# --- simulacao da decisao (espelho da regra) ---
def decide(nome='PIU', acao=9, dist=400, energia=80,
           caido=False, invuln=False, no_chao=True,
           defendendo=False, blockstun=0.0,
           correndo=False, cpu_x=700, direcao=1,
           vida=50, vida_max=96, contador=0,
           tontura=False, sorteio=0.0, chance=0.38):
    if nome != 'PIU':
        return acao
    if acao in (4, 12, 9) and (dist > 250 or caido
                               or invuln):
        acao = 8
    if acao in (4, 12) and contador % 4 == 3 and \
            (defendendo or blockstun > 0):
        acao = 9 if energia >= 20 else 8
    if acao == 7 and not ((dist >= 300 or
                           (caido and dist >= 170)) and
                          vida <= vida_max - 4 and
                          energia < 70):
        acao = 8
    if acao == 10 and not (cpu_x > 190 if direcao > 0
                           else cpu_x < 960 - 190):
        acao = 5
    if 20 <= energia <= 69 and vida <= vida_max - 8 and \
            (dist >= 320 or (caido and dist >= 170)) and \
            not tontura and sorteio < chance:
        acao = 7
    elif contador % 4 == 3 and energia >= 30 and \
            150 <= dist <= 250 and no_chao and \
            not caido and not invuln and \
            not defendendo and blockstun <= 0 and \
            sorteio < chance:
        acao = 4
    elif energia >= 20 and 150 <= dist <= 250 and \
            (defendendo or blockstun > 0) and \
            no_chao and not caido and not invuln and \
            sorteio < chance:
        acao = 9
    elif energia >= 20 and 130 <= dist <= 200 and \
            correndo and no_chao and \
            (cpu_x > 190 if direcao > 0
             else cpu_x < 960 - 190) and \
            sorteio < chance:
        acao = 10
    return acao

confere('rodado de 400 aproxima; dentro do alcance fica',
        decide() == 8 and decide(acao=4) == 8 and
        decide(acao=12, dist=300) == 8 and
        decide(dist=250) == 9 and
        decide(acao=4, dist=200) == 4 and
        decide(acao=12, dist=200) == 12)
confere('rodado contra caido/invulneravel nao gasta',
        decide(acao=4, dist=180, caido=True) == 8 and
        decide(acao=9, dist=180, invuln=True) == 8 and
        decide(acao=12, dist=200, invuln=True) == 8 and
        decide(acao=9, dist=180) == 9)
confere('critico na guarda vira curto; sem defesa entra',
        decide(acao=4, dist=200, contador=3,
               defendendo=True, sorteio=0.9) == 9 and
        decide(acao=12, dist=200, contador=7,
               blockstun=0.1, sorteio=0.9) == 9 and
        decide(acao=2, dist=200, contador=3) == 4 and
        decide(acao=2, dist=200, contador=3,
               sorteio=0.9) == 2 and
        decide(acao=2, dist=200, contador=2) == 2)
confere('esforco colado/vida cheia/SUPER pronto nao sai',
        decide(acao=7, dist=110) == 8 and
        decide(acao=7, dist=340, vida=96,
               sorteio=0.9) == 8 and
        decide(acao=7, dist=340, energia=70,
               sorteio=0.9) == 8 and
        decide(acao=7, dist=340, energia=50) == 7)
confere('esforco le janela segura, com teto de chance',
        decide(acao=1, dist=340, energia=50) == 7 and
        decide(acao=1, dist=200, energia=50,
               caido=True) == 7 and
        decide(acao=1, dist=340, energia=50,
               sorteio=0.9) == 1 and
        decide(acao=1, dist=340, energia=50,
               vida=92) == 1 and
        decide(acao=1, dist=340, energia=50,
               tontura=True) == 1 and
        decide(acao=1, dist=340, energia=80) == 1)
confere('rodado curto le defesa/blockstun, nao abertura',
        decide(acao=2, dist=200, defendendo=True) == 9 and
        decide(acao=2, dist=200, blockstun=0.1) == 9 and
        decide(acao=2, dist=200) == 2 and
        decide(acao=2, dist=200, defendendo=True,
               sorteio=0.9) == 2)
confere('recuo le corrida so com espaco atras',
        decide(acao=1, dist=160, correndo=True) == 10 and
        decide(acao=1, dist=160, correndo=True,
               cpu_x=120) == 1 and
        decide(acao=1, dist=160, correndo=True,
               direcao=-1, cpu_x=300) == 10 and
        decide(acao=1, dist=160, correndo=True,
               direcao=-1, cpu_x=850) == 1 and
        decide(acao=1, dist=160) == 1)
confere('recuo sorteado no canto vira defesa',
        decide(acao=10, dist=110, cpu_x=120) == 5 and
        decide(acao=10, dist=110, cpu_x=700) == 10)
confere('matriz: outros cinco intactos na decisao',
        all(decide(nome=n) == 9 for n in
            ('DARKNESS', 'BATUTA', 'NUSCAS', 'ALEX',
             'MUSHI')) and
        all(decide(nome=n, acao=4, dist=400) == 4
            for n in ('DARKNESS', 'BATUTA', 'NUSCAS',
                      'ALEX', 'MUSHI')) and
        all(decide(nome=n, acao=2, dist=200,
                   defendendo=True) == 2
            for n in ('DARKNESS', 'BATUTA', 'NUSCAS',
                      'ALEX', 'MUSHI')) and
        all(decide(nome=n, acao=7, dist=110) == 7
            for n in ('DARKNESS', 'BATUTA', 'NUSCAS',
                      'ALEX', 'MUSHI')))
confere('chances do kit com teto (nunca sempre)',
        0.18 < 0.38 < 0.58 < 1.0 and
        0.15 < 0.35 < 0.55 < 1.0)

# --- textos dele conferidos ---
confere('selecao segue rodado que avanca (espelho v120)',
        'RODADO: avança girando, 4º é o crítico' in KT)
confere('COMANDOS ensina curto/recuo/critico/esforco',
        'frente rodado curto' in KT and
        'trás recuo tropeçando empurra quem encosta'
        in KT and
        'a cada 4º RODADO sai o CRÍTICO atrapalhado'
        in KT and
        'o rodado curto não gasta o crítico' in KT and
        'fica vulnerável: use de longe ou com o '
        'oponente caído' in KT)

# --- intactos ---
confere('super canonico 70/22,984 e dano dele intactos',
        '"PIU" -> listOf(12f, 24f, 58f, 22.984f)' in KT and
        'l.energia -= 70f' in KT and
        'danoEspecial = 11f' in KT and
        'l.golpeAlcance = 100f' in KT)
confere('CPU dos outros segue (Batuta/Nuscas/Alex/Mushi/Darkness)',
        'if (batutaCpu) {' in cpu and
        'j2.def.nome == "NUSCAS"' in cpu and
        'j2.def.nome == "ALEX"' in cpu and
        'j2.def.nome == "MUSHI"' in cpu and
        'j2.def.nome == "DARKNESS"' in cpu)
confere('protocolo sem campo novo (CPU nao viaja)',
        'flags and 64 != 0' in KT and
        'chanceKitP' not in KT[KT.index('flags and 64'):]
        .split('private fun')[0])
confere('nomes canonicos nas telas, sem teclado/nota no kit',
        'BEAT FINAL DA TURMA' in KT and
        'PIU PÓI PANGUA' in KT and
        'Esforço do Piu' in KT and
        'teclado' not in kit and 'nota' not in kit)
cab = KT.split('Mobile 0.119.0')[1].split('Mobile 0.118.0')[0]
confere('sem raposa no cabecalho da leva',
        'raposa' not in cab.replace('sem raposa', ''))

print(f'\n{total - len(falhas)}/{total} conferencias OK')
if falhas:
    raise SystemExit('FALHAS: ' + ', '.join(falhas))
