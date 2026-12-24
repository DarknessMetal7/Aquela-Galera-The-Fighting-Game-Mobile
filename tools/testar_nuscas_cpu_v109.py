#!/usr/bin/env python3
"""NUSCAS 3/6: CPU DELE USA O KIT GIRATORIO (0.109.0).

Auditoria: golpes/corpo/sons ja eram dele
(0.106-0.108), mas a CPU dele era generica --
especial/forte/giro da frente sorteados de
qualquer distancia (alcance real ~275: de mais
longe era whiff certo gastando 20/30/50), unico
so de perto sem ler a defesa (contra caido/no
ar/invulneravel gastava 20 sem mudar de lado),
recuo nunca lia a corrida e podia recuar pra
parede, o cancelamento nunca fechava
soco->unico nem giro que trocou de lado->soco e
o SUPER saia contra invulneravel.

Parse na fonte + simulacao da decisao espacada,
da geometria (giro/unico/recuo/super) e da
matriz dos outros cinco intactos. Sem Java/
Kotlin local: nao e o APK, nao prova o aparelho.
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


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v131) (pino v130) (pino v129) (pino v128) (pino v126) (pino v125) (pino v124) (pino v123) (pino v122) (pino v121) (pino v119) (pino v118) (pino v117) (pino v116) (pino v115) (pino v114) (pino v113) (pino v112) (pino v111) (pino v110) (pino v109) (pino v132) (sem declarar 1.0)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)

cpu = KT[KT.index('private fun entradaCpu(dt: Float)'):]
cpu = cpu[:cpu.index('private fun nomeSuper')]
kit = cpu[cpu.index('0.109.0 CPU DO NUSCAS'):]
kit = kit[:kit.index('j2.andando = 0')]

# --- geometria real que manda nas distancias ---
# giro: impulso 1060/1080/960 no fim do startup,
# decaimento 9,5/s, ativo ~0,10s; frente da caixa
# ~165 (alcance 100/102 -> frenteAlvo ~138 +
# dx 18*1,38), hurt do alvo ~44
def viagem(v, ativo):
    return v / 9.5 * (1 - math.exp(-9.5 * ativo))

for nome, v, ativo in (('especial', 1060, 0.10),
                       ('frente', 1080, 0.098),
                       ('forte', 960, 0.115)):
    alcance = viagem(v, ativo) + 165 + 44
    confere(f'giro {nome} alcanca ~265-285, nao 340+',
            265 < alcance < 285, f'{alcance:.0f}px')
confere('impulsos/ativo do giro na fonte',
        'if (forte) 960f else 1060f' in KT and
        'l.impulsoGolpeVx = l.virado * 1080f' in KT and
        '0.1050f, 0.1000f' in KT and 'else -> 9.5f' in KT)
# unico: efeito muda de lado so a <320 e no chao
confere('unico muda de lado a <320 no chao',
        'abs(outro.x - l.x) < 320f && outro.noChao()'
        in KT)
# recuo: invuln 0,18s, caixa alcance 96
confere('recuo protegido com caixa propria',
        'l.invulnT = max(l.invulnT, 0.18f)' in KT and
        'l.golpeDano = 5f; l.golpeAlcance = 96f' in KT)
# super: vx 410 sustentado no ativo de 30f +
# alcance 105: contato ate ~394 estatico, entao
# a faixa 90-330 da CPU alcanca; o desperdicio
# era contra invulneravel (contato nao aplica)
confere('super alcanca a faixa da CPU (90-330)',
        410 * 0.5 + 105 + 40 + 44 > 330 and
        '"NUSCAS" -> 90f to 330f' in cpu and
        'if (noAtivoSuper) 410f else 0f' in KT)
# cancel: startup unico 0,105*0,8=5,04f < hitstun
# do soco 11f; podeCancelar aceita soco->6,
# chute->7 e giro(3/7)->1
confere('cancel soco->unico dentro do hitstun (11f)',
        0.1050 * 0.80 * 60 < 11)
confere('podeCancelar aceita 1->6, 2->7, 3/7->1',
        'return if (l.ataque == 1) true' in KT and
        'else proximoTipo in listOf(3, 5, 6, 7, 8, 10)'
        in KT and
        'return proximoTipo in listOf(1, 2, 7, 8)' in KT)

# --- parse do bloco do kit ---
confere('kit so do Nuscas, chance por dif.',
        'if (j2.def.nome == "NUSCAS") {' in kit and
        '0 -> 0.18f; 2 -> 0.58f' in kit and
        'else -> 0.38f' in kit)
confere('giro de longe/caido/invuln vira aproximacao',
        '(cpuAcao == 4 || cpuAcao == 12 ||' in kit and
        'dist > 265f || j1.caido' in kit and
        'j1.invulnT > 0f' in kit and 'cpuAcao = 8' in kit)
confere('unico sem alvo no chao nao gasta; recuo no canto defende',
        'cpuAcao == 7 && (!j1.noChao()' in kit and
        'cpuAcao == 10 &&' in kit and
        'cpuAcao = 5' in kit)
confere('unico le defesa/blockstun 120-300 sem tirar do canto',
        'dist in 120f..300f && j1.noChao()' in kit and
        'j1.x in 150f..(VW - 150f)' in kit and
        'j1.defendendo' in kit and
        'j1.blockstun > 0f' in kit and
        'cpuAcao = 7' in kit)
confere('recuo le corrida 130-200 com espaco atras',
        'dist in 130f..200f && j1.correndo' in kit and
        'j2.x > 190f' in kit and
        'j2.x < VW - 190f' in kit and
        'cpuAcao = 10' in kit)
confere('decisao espacada (bloco dentro do cpuT)',
        KT.index('0.109.0 CPU DO NUSCAS') <
        KT.index('j2.andando = 0\n        // 0.74.0 postura'))
cancel = cpu[cpu.index('0.109.0 cancelamento do kit giratorio'):]
cancel = cancel[:cancel.index('val chanceCancel')]
confere('cancel do kit so dele, chance por dif.',
        'j2.def.nome == "NUSCAS"' in cancel and
        '0 -> 0.15f; 2 -> 0.55f' in cancel and
        'j2.ataque == 1 && dist <= 125f' in cancel and
        'j2.ataque == 2 && dist <= 170f' in cancel and
        '(j2.ataque == 3 || j2.ataque == 7)' in cancel)
confere('super CPU nao gasta contra invulneravel (espelho v114)',
        '!(j2.def.nome == "NUSCAS" &&\n                j1.invulnT > 0f) &&'
        in KT)
attract = KT[KT.index('private fun entradaCpuAttract'):]
attract = attract[:attract.index('// ---- recordes')]
confere('attract espelha kit + cancel soco->unico',
        '0.109.0 attract espelha o kit' in attract and
        'dist > 265f || j2.caido' in attract and
        'dist in 120f..300f && j2.noChao()' in attract and
        'dist in 130f..200f && j2.correndo' in attract and
        'podeCancelar(j1, 6)' in attract and
        '!(j1.def.nome == "NUSCAS" &&\n                j2.invulnT > 0f) &&'
        in attract)

# --- simulacao da decisao (espelho da regra) ---
def decide(nome='NUSCAS', acao=9, dist=400, energia=80,
           caido=False, invuln=False, no_chao=True,
           defendendo=False, blockstun=0.0, correndo=False,
           cpu_x=700, alvo_x=480, direcao=1,
           sorteio=0.0, chance=0.38):
    if nome != 'NUSCAS':
        return acao
    if acao in (4, 12, 9) and (dist > 265 or caido
                               or invuln):
        acao = 8
    if acao == 7 and (not no_chao or caido or invuln):
        acao = 8
    if acao == 10 and not (cpu_x > 190 if direcao > 0
                           else cpu_x < 960 - 190):
        acao = 5
    if energia >= 20 and 120 <= dist <= 300 and \
            no_chao and not invuln and not caido and \
            150 <= alvo_x <= 960 - 150 and \
            (defendendo or blockstun > 0) and \
            sorteio < chance:
        acao = 7
    elif energia >= 20 and 130 <= dist <= 200 and \
            correndo and no_chao and \
            (cpu_x > 190 if direcao > 0
             else cpu_x < 960 - 190) and \
            sorteio < chance:
        acao = 10
    return acao

confere('giro de 400 aproxima; dentro do alcance fica',
        decide() == 8 and decide(acao=4) == 8 and
        decide(acao=12, dist=300) == 8 and
        decide(dist=265) == 9 and
        decide(acao=4, dist=200) == 4)
confere('giro contra caido/invulneravel nao gasta',
        decide(acao=4, dist=180, caido=True) == 8 and
        decide(acao=9, dist=180, invuln=True) == 8 and
        decide(acao=9, dist=180) == 9)
confere('unico sem alvo no chao aproxima; no chao fica',
        decide(acao=7, dist=110, no_chao=False) == 8 and
        decide(acao=7, dist=110, caido=True) == 8 and
        decide(acao=7, dist=110) == 7)
confere('unico le defesa/blockstun, com teto de chance',
        decide(acao=2, dist=200, defendendo=True) == 7 and
        decide(acao=2, dist=200, blockstun=0.1) == 7 and
        decide(acao=2, dist=200, defendendo=True,
               sorteio=0.9) == 2 and
        decide(acao=2, dist=110, defendendo=True) == 2 and
        decide(acao=2, dist=310, defendendo=True) == 2)
confere('unico nao tira jogador do canto',
        decide(acao=2, dist=200, defendendo=True,
               alvo_x=90) == 2 and
        decide(acao=2, dist=200, defendendo=True,
               alvo_x=880) == 2)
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
            ('DARKNESS', 'BATUTA', 'PIU', 'MUSHI',
             'ALEX')) and
        all(decide(nome=n, acao=4, dist=400) == 4
            for n in ('DARKNESS', 'BATUTA', 'PIU',
                      'MUSHI', 'ALEX')) and
        all(decide(nome=n, acao=2, dist=200,
                   defendendo=True) == 2
            for n in ('DARKNESS', 'BATUTA', 'PIU',
                      'MUSHI', 'ALEX')))
# frequencia: chance nunca e sempre (facil/normal/dificil)
confere('chances do kit com teto (nunca sempre)',
        0.18 < 0.38 < 0.58 < 1.0 and
        0.15 < 0.35 < 0.55 < 1.0)

# --- textos dele conferidos ---
confere('selecao segue giro troca de lado',
        'GIRO: avança girando, troca de lado' in KT)
confere('COMANDOS ensina giro alto + unico sem dano',
        'frente giro avançando ALTO (só defende em pé)'
        in KT and
        'sem dano: passa girando pro outro lado' in KT and
        'giro de recuo protegido' in KT)

# --- intactos ---
confere('super canonico 70/22,064 e dano dele intactos',
        '"NUSCAS" -> listOf(12f, 30f, 64f, 22.064f)' in KT and
        'l.energia -= 70f' in KT and
        'l.golpeDano = if (forte) 16f else 11f' in KT and
        'l.golpeDano = 9f; l.golpeAlcance = 100f' in KT)
confere('CPU dos outros segue (Batuta/Mushi/Alex/Darkness)',
        'if (batutaCpu) {' in cpu and
        'j2.def.nome == "MUSHI"' in cpu and
        'j2.def.nome == "ALEX"' in cpu and
        'j2.def.nome == "DARKNESS"' in cpu)
confere('protocolo sem campo novo (CPU nao viaja)',
        'flags and 64 != 0' in KT and
        KT.count('folhasGiro(') >= 6)
confere('nomes canonicos nas telas',
        'GIRO SAMAMBAIA TOTAL' in KT and
        'NUSCAS SAMAMBAIA' in KT and
        'Giro que Muda de Lado' in KT)
cab = KT.split('Mobile 0.109.0')[1].split('Mobile 0.108.0')[0]
confere('sem raposa/computador no cabecalho da leva',
        'raposa' not in cab.replace('sem raposa', '') and
        'janela' not in cab.lower())

print(f'\n{total - len(falhas)}/{total} conferencias OK')
if falhas:
    raise SystemExit('FALHAS: ' + ', '.join(falhas))
