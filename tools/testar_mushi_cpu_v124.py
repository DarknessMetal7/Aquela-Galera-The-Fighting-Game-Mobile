#!/usr/bin/env python3
"""MUSHI 6/6: CPU DELE USA O KIT DE JUDO (0.124.0).

Auditoria: golpes/corpo/sons ja eram dele
(0.121-0.123), mas a CPU dele era generica com
uma leitura antiga -- projecao/queda pesada/
avanco de agarrao sorteados e convertidos de
qualquer distancia (alcance real ~238-251: de
mais longe era whiff certo gastando 20/30/50, e
contra caido/invulneravel o contato consumia o
golpe), o Contra-Ataque (unico, 25) lia a 55%
fixo em qualquer dificuldade ate contra golpe
aereo/ja ativo colado e tambem saia sorteado
colado sem golpe vindo, o avanco nunca lia a
defesa, a postura recuando nunca lia a corrida
e podia recuar pra parede, o cancelamento
nunca fechava chute que pegou -> projecao (a
sequencia pedia soco e o podeCancelar
recusava), o SUPER JUDO QUE JOGA LONGE saia
contra invulneravel, a CPU adversaria socava
pra dentro da postura dele e o attract nao
espelhava nada disso.

Parse na fonte + prova do bug no backup +
simulacao da decisao espacada, da geometria
(agarrao/contra-ataque/postura/super) e da
matriz dos outros cinco intactos. Sem
Java/Kotlin local: nao e o APK, nao prova o
aparelho.
"""
import math
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
ANTES = (RAIZ / 'tools/'
         'MainActivity-antes-v124-mushi-cpu.kt.bak').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
falhas, total = [], 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') + f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v131) (pino v130) (pino v129) (pino v128) (pino v126) (pino v125) (pino v132) (sem declarar 1.0)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)
confere('bug provado no backup: sem kit do Mushi na CPU',
        '0.124.0 CPU DO MUSHI' not in ANTES and
        'chanceKitM' not in ANTES and
        'Random.nextFloat() < 0.55f) cpuAcao = 7'
        in ANTES and
        '0.124.0 CPU DO MUSHI' in KT and
        'Random.nextFloat() < 0.55f) cpuAcao = 7'
        not in KT)

cpu = KT[KT.index('private fun entradaCpu(dt: Float)'):]
cpu = cpu[:cpu.index('private fun nomeSuper')]
kit = cpu[cpu.index('0.124.0 CPU DO MUSHI'):]
kit = kit[:kit.index('0.124.0 CPU adversaria respeita')]

# --- geometria real que manda nas distancias ---
# agarrao: impulso 770 (projecao) / 680 (queda
# pesada) / 800 (avanco), decaimento 9,5/s,
# ativo 0,08/0,092/0,11s; frente da caixa ~157
# (alcance 96 -> frenteAlvo ~133*1,02 + dx do
# quadro) e hurt do alvo ~40
def viagem(v, ativo):
    return v / 9.5 * (1 - math.exp(-9.5 * ativo))

for nome, v, ativo in (('projecao', 770, 0.08),
                       ('queda pesada', 680, 0.08 * 1.15),
                       ('avanco', 800, 0.11)):
    alcance = viagem(v, ativo) + 157 + 40
    confere(f'agarrao {nome} alcanca ~{alcance:.0f}, '
            f'teto da CPU 230 com margem',
            230 < alcance < 260, f'{alcance:.0f}px')
confere('impulsos/ativo/decaimento do agarrao na fonte',
        'if (forte) 680f else 770f' in KT and
        'l.impulsoGolpeVx = l.virado * 800f' in KT and
        '0.1700f, 0.0800f' in KT and 'else -> 9.5f' in KT)
# contra-ataque: unico 25, startup 0,17*0,8 =
# 8,2f, contraT 0,55s so no fim do startup, so
# projeta corpo a corpo no chao a <200 e
# agarrao nao e contra-atacado
confere('contra-ataque 25, janela 0,55s, <200, sem agarrao',
        '"MUSHI" -> 25f' in KT and
        KT.count('l.contraT = 0.55f') == 2 and
        'abs(atacante.x - alvo.x) < 200f' in KT and
        '!atacante.golpeAgarrao' in KT and
        0.1700 * 0.80 * 60 < 9)
# postura recuando: 20, contraT 0,55s imediato,
# recua -520, sem caixa/dano
confere('postura recuando 20 com contraT, sem dano',
        'l.impulsoGolpeVx = -l.virado * 520f' in KT and
        '"Postura de Contra-Ataque"' in KT)
# super: faixa 0-157 da CPU alcanca (vx 190 no
# preparo de 11f + 300 no ativo de 5f + frente
# do alcance 100 + hurt); desperdicio era
# contra invulneravel (contato nao aplica)
confere('super alcanca a faixa da CPU (0-157)',
        190 * 11 / 60 + 300 * 5 / 60 + 140 + 40 > 157 and
        '"MUSHI" -> 0f to 157f' in cpu and
        'noAtivoSuper -> 300f' in KT)
# cancel: startup avanco 0,17*0,7=7,1f dentro
# do hitstun da palma (11f) e projecao 0,17=
# 10,2f dentro do hitstun do chute (15f);
# podeCancelar aceita 1->7 e 2->3, mas agarrao
# que pegou nao cancela e chute->soco nao
confere('cancel palma->avanco e chute->projecao no hitstun',
        0.1700 * 0.70 * 60 < 11 and 0.1700 * 60 < 15)
confere('podeCancelar aceita 1->7, 2->3; agarrao nao cancela',
        'return if (l.ataque == 1) true' in KT and
        'else proximoTipo in listOf(3, 5, 6, 7, 8, 10)'
        in KT and
        '!l.golpeAgarrao)' in KT)

# --- parse do bloco do kit ---
confere('kit so do Mushi, chance por dif.',
        'if (j2.def.nome == "MUSHI") {' in kit and
        '0 -> 0.18f; 2 -> 0.58f' in kit and
        'else -> 0.38f' in kit)
confere('agarrao de longe/caido/invuln vira aproximacao',
        '(cpuAcao == 4 || cpuAcao == 12 ||' in kit and
        'dist > 230f || j1.caido' in kit and
        'cpuAcao = 8' in kit)
confere('unico sem janela real nao sai; recuo no canto defende',
        'val golpeVindoM' in kit and
        'dist in 100f..185f' in kit and
        '>= 0.10f' in kit and
        'cpuAcao == 7 && !golpeVindoM' in kit and
        'cpuAcao == 10 &&' in kit and
        'cpuAcao = 5' in kit)
confere('contra-ataque le golpe vindo com 25',
        'j2.energia >= 25f' in kit and
        'golpeVindoM &&' in kit and
        'cpuAcao = 7' in kit)
confere('avanco le defesa/blockstun 140-230',
        'dist in 140f..230f' in kit and
        '(j1.defendendo ||' in kit and
        'cpuAcao = 9' in kit)
confere('postura recuando le corrida 130-200 com espaco atras',
        'dist in 130f..200f && j1.correndo' in kit and
        'j2.x > 190f' in kit and
        'j2.x < VW - 190f' in kit and
        'cpuAcao = 10' in kit)
confere('decisao espacada (bloco dentro do cpuT)',
        KT.index('0.124.0 CPU DO MUSHI') <
        KT.index('j2.andando = 0\n        // 0.74.0 postura'))
confere('CPU adversaria respeita a postura, chance por dif.',
        'j1.contraT > 0f && dist <= 190f' in cpu and
        '0 -> 0.25f; 2 -> 0.85f' in cpu and
        'else -> 0.55f' in cpu and
        'j1.contraT <= 0f &&' in cpu)
cancel = cpu[cpu.index('0.124.0 cancelamento do kit do'):]
cancel = cancel[:cancel.index('val chanceCancel')]
confere('cancel do kit so dele, chance por dif., sem unico/postura',
        'j2.def.nome == "MUSHI"' in cancel and
        '0 -> 0.15f; 2 -> 0.55f' in cancel and
        'j2.ataque == 1 && dist <= 170f' in cancel and
        'j2.ataque == 2 && dist <= 190f' in cancel and
        '-> 6' not in cancel and '-> 8' not in cancel)
confere('super CPU nao gasta contra invulneravel',
        '!(j2.def.nome == "MUSHI" &&\n                j1.invulnT > 0f))'
        in KT)
attract = KT[KT.index('private fun entradaCpuAttract'):]
attract = attract[:attract.index('// ---- recordes')]
confere('attract espelha kit + respeito + cancel palma->avanco',
        '0.124.0 attract espelha o kit' in attract and
        'dist > 230f || j2.caido' in attract and
        'val golpeVindoA' in attract and
        'dist in 140f..230f' in attract and
        'dist in 130f..200f && j2.correndo' in attract and
        'j2.contraT > 0f && dist <= 190f' in attract and
        'podeCancelar(j1, 7)' in attract and
        '!(j1.def.nome == "MUSHI" &&\n                j2.invulnT > 0f))'
        in attract)

# --- simulacao da decisao (espelho da regra) ---
def decide(nome='MUSHI', acao=9, dist=400, energia=80,
           caido=False, invuln=False, no_chao=True,
           defendendo=False, blockstun=0.0,
           correndo=False, cpu_x=700, direcao=1,
           ataque_j1=0, agarrao_j1=False,
           restante=0.0, sorteio=0.0, chance=0.38):
    if nome != 'MUSHI':
        return acao
    if acao in (4, 12, 9) and (dist > 230 or caido
                               or invuln):
        acao = 8
    golpe_vindo = (no_chao and ataque_j1 in (1, 2)
                   and not agarrao_j1
                   and 100 <= dist <= 185
                   and restante >= 0.10)
    if acao == 7 and not golpe_vindo:
        acao = 5
    if acao == 10 and not (cpu_x > 190 if direcao > 0
                           else cpu_x < 960 - 190):
        acao = 5
    if energia >= 25 and golpe_vindo and \
            sorteio < chance:
        acao = 7
    elif energia >= 20 and 140 <= dist <= 230 and \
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

confere('agarrao de 400 aproxima; dentro do alcance fica',
        decide() == 8 and decide(acao=4) == 8 and
        decide(acao=12, dist=300) == 8 and
        decide(dist=230) == 9 and
        decide(acao=4, dist=200) == 4 and
        decide(acao=12, dist=200) == 12)
confere('agarrao contra caido/invulneravel nao gasta',
        decide(acao=4, dist=180, caido=True) == 8 and
        decide(acao=9, dist=180, invuln=True) == 8 and
        decide(acao=12, dist=200, invuln=True) == 8 and
        decide(acao=9, dist=180) == 9)
confere('contra-ataque le golpe vindo, com teto de chance',
        decide(acao=2, dist=150, ataque_j1=2,
               restante=0.12) == 7 and
        decide(acao=2, dist=150, ataque_j1=2,
               restante=0.12, sorteio=0.9) == 2 and
        decide(acao=2, dist=150, ataque_j1=1,
               restante=0.05) == 2 and
        decide(acao=2, dist=150, ataque_j1=2,
               restante=0.12, no_chao=False) == 2 and
        decide(acao=2, dist=150, ataque_j1=2,
               restante=0.12, agarrao_j1=True) == 2 and
        decide(acao=2, dist=200, ataque_j1=2,
               restante=0.12) == 2)
confere('unico sorteado sem janela vira defesa',
        decide(acao=7, dist=110) == 5 and
        decide(acao=7, dist=110, ataque_j1=1,
               restante=0.12) == 7 and
        decide(acao=7, dist=110, energia=20) == 5)
confere('avanco le defesa/blockstun, nao abertura',
        decide(acao=2, dist=200, defendendo=True) == 9 and
        decide(acao=2, dist=200, blockstun=0.1) == 9 and
        decide(acao=2, dist=200) == 2 and
        decide(acao=2, dist=200, defendendo=True,
               sorteio=0.9) == 2 and
        decide(acao=2, dist=260, defendendo=True) == 2)
confere('postura le corrida so com espaco atras',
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
            ('DARKNESS', 'BATUTA', 'NUSCAS', 'PIU',
             'ALEX')) and
        all(decide(nome=n, acao=4, dist=400) == 4
            for n in ('DARKNESS', 'BATUTA', 'NUSCAS',
                      'PIU', 'ALEX')) and
        all(decide(nome=n, acao=2, dist=200,
                   defendendo=True) == 2
            for n in ('DARKNESS', 'BATUTA', 'NUSCAS',
                      'PIU', 'ALEX')) and
        all(decide(nome=n, acao=7, dist=110) == 7
            for n in ('DARKNESS', 'BATUTA', 'NUSCAS',
                      'PIU', 'ALEX')))
confere('chances do kit com teto (nunca sempre)',
        0.18 < 0.38 < 0.58 < 1.0 and
        0.15 < 0.35 < 0.55 < 1.0 and
        0.25 < 0.55 < 0.85 < 1.0)

# --- textos dele conferidos ---
confere('selecao segue projecoes de perto',
        'AGARRÃO: projeções de judô de perto' in KT)
confere('COMANDOS ensina kit e como defender da postura',
        'frente avanço de agarrão projeta de médio '
        'alcance' in KT and
        'trás postura recuando de contra-ataque' in KT and
        'agarrão não é contra-atacado' in KT and
        'espere a janela passar' in KT and
        'escape de agarrão vale' in KT)

# --- intactos ---
confere('super canonico 70/25 e dano dele intactos',
        '"MUSHI" -> listOf(11f, 5f, 52f, 25f)' in KT and
        'l.energia -= 70f' in KT and
        'danoEspecial = 16f' in KT and
        'l.golpeAlcance = 96f' in KT)
confere('CPU dos outros segue (Darkness/Batuta/Nuscas/Alex/Piu)',
        'if (batutaCpu) {' in cpu and
        'j2.def.nome == "NUSCAS"' in cpu and
        'j2.def.nome == "ALEX"' in cpu and
        'j2.def.nome == "PIU"' in cpu and
        'j2.def.nome == "DARKNESS"' in cpu)
confere('protocolo sem campo novo (CPU nao viaja)',
        'flags and 64 != 0' in KT and
        'chanceKitM' not in KT[KT.index('flags and 64'):]
        .split('private fun')[0])
confere('nomes canonicos nas telas, sem raio no kit',
        'JUDÔ QUE JOGA LONGE' in KT and
        'MUSHI SALES MUSHIMBA' in KT and
        'Contra-Ataque de Judô' in KT and
        'raio' not in kit.replace('sem raio', ''))
cab = KT.split('Mobile 0.124.0')[1].split('Mobile 0.123.0')[0]
confere('sem raposa no cabecalho da leva',
        'raposa' not in cab.replace('sem raposa', ''))

print(f'\n{total - len(falhas)}/{total} conferencias OK')
if falhas:
    raise SystemExit('FALHAS: ' + ', '.join(falhas))
