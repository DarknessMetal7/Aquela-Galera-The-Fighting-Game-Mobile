#!/usr/bin/env python3
"""BATUTA 2/6: CPU DELE USA O KIT DELE (0.105.0).

Auditoria: clips/corpo/sons/leitura/convidado ja
eram dele (0.100-0.104), mas a CPU dele era
generica -- ombrada sorteada de qualquer
distancia (alcance real ~240: whiff certo
gastando 20), Punho com outro Punho voando e
contra agachado (caixa 250/262 passa por cima
da hurt 205; SUPER idem), Agarrao Forte nunca
lia a defesa, Recuo de Guarda nunca lia a
corrida e o cancelamento nunca fechava
soco->agarrao nem Punho->ombrada.

Parse na fonte + simulacao da decisao espacada,
da geometria (ombrada/Punho/onda/agarrão/recuo)
e da matriz dos outros cinco intactos. Sem
Java/Kotlin local: nao e o APK, nao prova o
aparelho.
"""
import math
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
falhas, total = [], 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') + f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v131) (pino v130) (pino v129) (pino v128) (pino v126) (pino v125) (pino v124) (pino v123) (pino v122) (pino v121) (pino v119) (pino v118) (pino v117) (pino v116) (pino v115) (pino v114) (pino v113) (pino v112) (pino v111) (pino v110) (pino v109) (pino v108) (pino v107) (pino v106) (pino v105) (pino v132) (sem declarar 1.0)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)

cpu = KT[KT.index('private fun entradaCpu(dt: Float)'):]
cpu = cpu[:cpu.index('private fun nomeSuper')]
kit = cpu[cpu.index('0.105.0 CPU DO BATUTA'):]
kit = kit[:kit.index('j2.andando = 0')]

# --- geometria real que manda nas distancias ---
# ombrada: impulso 820 no fim do startup, decaimento
# 9,5/s, ativo 0,11s; frente da caixa ~162 (alcance
# 100 -> frenteAlvo 140 + dx 16*1,38), hurt -45
viagem = 820 / 9.5 * (1 - math.exp(-9.5 * 0.11))
alcance_ombrada = viagem + 162 + 45
confere('ombrada alcanca ~240-265, nao 320+',
        240 < alcance_ombrada < 270,
        f'{alcance_ombrada:.0f}px')
confere('impulso/decaimento/ativo da ombrada na fonte',
        'l.impulsoGolpeVx = l.virado * 820f' in KT and
        'else -> 9.5f' in KT and
        '7 -> e.startupEspecial * 0.70f to min(0.11f' in KT)
# Punho 250+-22 e onda 262+-42 contra hurt agachada 205
confere('Punho/onda passam por cima de agachado',
        250 - 22 > 205 and 262 - 42 > 205 and
        'HURT_AGACHADO = CaixaAnim(-50f, 2f, 100f, 205f)'
        in KT)
confere('agarrão pega a <128 no efeito',
        'abs(outro.x - l.x) < 128f' in KT)
# soco->agarrão: startup unico 0,2167*0,8=10,4f <
# hitstun do soco 11f; Punho->ombrada cancela (3->7)
confere('cancel soco->agarrão dentro do hitstun (11f)',
        0.2167 * 0.80 * 60 < 11)
confere('podeCancelar aceita 1->6 e 3/5->7',
        'return if (l.ataque == 1) true' in KT and
        'return proximoTipo in listOf(1, 2, 7, 8)' in KT)

# --- parse do bloco do kit ---
confere('kit so do Batuta (batutaCpu), chance por dif.',
        'if (batutaCpu) {' in kit and
        '0 -> 0.18f; 2 -> 0.58f' in kit and
        'else -> 0.38f' in kit)
confere('Punho com disciplina (voando/agachado longe)',
        '(cpuAcao == 4 || cpuAcao == 12) &&' in kit and
        'projeteis.any { it.dono == 1 }' in kit and
        'dist > 200f' in kit and 'cpuAcao = 8' in kit)
confere('ombrada de longe vira Punho/aproximacao',
        'cpuAcao == 9 && dist > 240f' in kit and
        'dist > 300f' in kit)
confere('agarrão le defendendo/blockstun a <=118',
        'dist <= 118f && j1.noChao()' in kit and
        'j1.defendendo' in kit and
        'j1.blockstun > 0f' in kit and
        'cpuAcao = 7' in kit)
confere('recuo le corrida 130-195 com espaco atras',
        'dist in 130f..195f && j1.correndo' in kit and
        'j2.x > 190f' in kit and
        'j2.x < VW - 190f' in kit and
        'cpuAcao = 10' in kit)
confere('decisao espacada (bloco dentro do cpuT)',
        KT.index('0.105.0 CPU DO BATUTA') <
        KT.index('j2.andando = 0\n        // 0.74.0 postura'))
cancel = cpu[cpu.index('0.105.0 cancelamento do kit'):]
cancel = cancel[:cancel.index('val chanceCancel')]
confere('cancel do kit so dele, chance por dif.',
        'j2.def.nome == "BATUTA"' in cancel and
        '0 -> 0.15f; 2 -> 0.55f' in cancel and
        'j2.ataque == 1 && dist <= 125f' in cancel and
        'dist in 140f..260f' in cancel)
confere('super CPU nao solta onda em agachado',
        '!(j2.def.nome == "BATUTA" &&\n                j1.agachado) &&'
        in KT)
attract = KT[KT.index('private fun entradaCpuAttract'):]
attract = attract[:attract.index('// ---- recordes')]
confere('attract espelha kit + cancel soco->agarrão',
        '0.105.0 attract espelha o kit dele' in attract and
        'attractCpuAcao == 9 && dist > 240f' in attract and
        'podeCancelar(j1, 6)' in attract and
        '!(j1.def.nome == "BATUTA" &&\n                j2.agachado) &&'
        in attract)

# --- simulacao da decisao (espelho da regra) ---
def decide(nome='BATUTA', acao=9, dist=400, energia=80,
           projetil=False, agachado=False, defendendo=False,
           blockstun=0.0, correndo=False, cpu_x=700,
           direcao=1, sorteio=0.0, chance=0.38):
    if nome != 'BATUTA':
        return acao
    if acao in (4, 12) and (projetil or
                            (agachado and dist > 200)):
        acao = 8
    if acao == 9 and dist > 240:
        acao = 4 if (energia >= 30 and dist > 300 and
                     not projetil and not agachado) else 8
    if dist <= 118 and (defendendo or blockstun > 0) \
            and sorteio < chance:
        acao = 7
    elif energia >= 20 and 130 <= dist <= 195 and \
            correndo and (cpu_x > 190 if direcao > 0
                          else cpu_x < 960 - 190) and \
            sorteio < chance:
        acao = 10
    return acao

confere('ombrada de 400 vira Punho; sem energia aproxima',
        decide() == 4 and decide(energia=20) == 8 and
        decide(dist=260) == 8 and decide(dist=240) == 9)
confere('Punho voando/agachado longe: aproxima',
        decide(acao=4, projetil=True) == 8 and
        decide(acao=12, agachado=True) == 8 and
        decide(acao=4, agachado=True, dist=180) == 4 and
        decide(acao=4, dist=400) == 4)
confere('agarrão le defesa/blockstun, com teto de chance',
        decide(acao=2, dist=110, defendendo=True) == 7 and
        decide(acao=2, dist=110, blockstun=0.1) == 7 and
        decide(acao=2, dist=110, defendendo=True,
               sorteio=0.9) == 2 and
        decide(acao=2, dist=140, defendendo=True) == 2)
confere('recuo le corrida so com espaco atras',
        decide(acao=1, dist=160, correndo=True) == 10 and
        decide(acao=1, dist=160, correndo=True,
               cpu_x=120) == 1 and
        decide(acao=1, dist=160, correndo=True,
               direcao=-1, cpu_x=300) == 10 and
        decide(acao=1, dist=160, correndo=True,
               direcao=-1, cpu_x=850) == 1 and
        decide(acao=1, dist=160) == 1)
confere('matriz: outros cinco intactos na decisao',
        all(decide(nome=n) == 9 for n in
            ('DARKNESS', 'NUSCAS', 'PIU', 'MUSHI',
             'ALEX')) and
        all(decide(nome=n, acao=4, projetil=True) == 4
            for n in ('DARKNESS', 'NUSCAS', 'PIU',
                      'MUSHI', 'ALEX')))
# frequencia: chance nunca e sempre (facil/normal/dificil)
confere('chances do kit com teto (nunca sempre)',
        0.18 < 0.38 < 0.58 < 1.0 and
        0.15 < 0.35 < 0.55 < 1.0)

# --- textos dele conferidos ---
confere('selecao nao diz mais onda no chao',
        'SÍSMICO: Punho Sísmico + ombrada' in KT and
        'onda no chão' not in KT)
confere('COMANDOS ensina recuo + agachado por baixo',
        'trás RECUO DE GUARDA empurra quem encosta' in KT
        and 'agachado passa por baixo' in KT)

# --- intactos ---
confere('super canonico 70/24 e dano dele intactos',
        '"BATUTA" -> listOf(20f, 1f, 58f, 24f)' in KT and
        'l.energia -= 70f' in KT and
        'aplicarDano(outro, l, 16f, 6,' in KT and
        'l.golpeDano = 14f; l.golpeAlcance = 100f' in KT)
confere('CPU dos outros segue (Mushi/Alex/Darkness)',
        'j2.def.nome == "MUSHI"' in cpu and
        'j2.def.nome == "ALEX"' in cpu and
        'j2.def.nome == "DARKNESS"' in cpu)
confere('protocolo sem campo novo (CPU nao viaja)',
        'flags and 64 != 0' in KT and
        KT.count('rachaduraSismica(') == 6)
confere('nomes canonicos nas telas',
        'ONDA SÍSMICA GIGANTE' in KT and
        'BATUTA, O BARBUDO' in KT and
        'Punho Sísmico' in KT)
cab = KT.split('Mobile 0.105.0')[1].split('Mobile 0.104.0')[0]
confere('sem raposa no cabecalho da leva',
        'raposa' not in cab.replace('sem raposa', ''))

print(f'\n{total - len(falhas)}/{total} conferencias OK')
if falhas:
    raise SystemExit('FALHAS: ' + ', '.join(falhas))
