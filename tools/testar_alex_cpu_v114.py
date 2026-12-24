#!/usr/bin/env python3
"""ALEX 4/6: CPU DELE USA O KIT DELE (0.114.0).

Auditoria: golpes/corpo/sons ja eram dele
(0.111-0.113), mas a CPU dele era generica --
avanco baixo/forte/frente sorteados de qualquer
distancia (alcance real ~292/~321: de mais longe
era whiff certo gastando 20/30/50, e contra
caido/invulneravel o contato consumia o golpe),
unico com chance fixa de 30% sem ler a defesa
(contra caido/no ar/invulneravel o bonus pelas
costas expirava, e jogador no canto fazia ele
surgir na parede e se encurralar), sumico curto
sem ler a corrida e recuando pra parede, o
cancelamento nunca fechava soco->unico nem
avanco que pegou->soco (a sequencia pedia
especial de novo e o podeCancelar recusava), o
unico curto repetia sem nova decisao drenando
20+20, o SUPER saia contra invulneravel e o
attract nao espelhava nada disso.

Parse na fonte + simulacao da decisao espacada,
da geometria (avanco/unico/recuo/super) e da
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


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v131) (pino v130) (pino v129) (pino v128) (pino v126) (pino v125) (pino v124) (pino v123) (pino v122) (pino v121) (pino v119) (pino v118) (pino v117) (pino v116) (pino v115) (pino v114) (pino v132) (sem declarar 1.0)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)

cpu = KT[KT.index('private fun entradaCpu(dt: Float)'):]
cpu = cpu[:cpu.index('private fun nomeSuper')]
kit = cpu[cpu.index('0.114.0 CPU DO ALEX'):]
kit = kit[:kit.index('j2.andando = 0')]

# --- geometria real que manda nas distancias ---
# avanco: impulso 1080 (especial) / 1296 (forte) /
# 1180 (frente), decaimento 4,5/s so dele, ativo
# ~0,09s; frente da caixa ~168 (alcance 104/102 ->
# frenteAlvo ~141 + dx 18*1,38) + hurt do alvo ~40
def viagem(v, ativo):
    return v / 4.5 * (1 - math.exp(-4.5 * ativo))

for nome, v, ativo, caixa, teto in (
        ('especial', 1080, 0.095, 168.8, 280),
        ('frente', 1180, 0.091, 166.8, 280),
        ('forte', 1296, 0.095 * 1.15, 168.8, 305)):
    alcance = viagem(v, ativo) + caixa + 39.5
    confere(f'avanco {nome} alcanca ~{alcance:.0f}, '
            f'teto da CPU {teto} com margem',
            teto < alcance < teto + 25, f'{alcance:.0f}px')
confere('impulsos/ativo/decaimento do avanco na fonte',
        'velEspecial = 1080f' in KT and
        'l.impulsoGolpeVx = l.virado * 1180f' in KT and
        '0.1000f, 0.0950f' in KT and
        'l.ataque == 7) -> 4.5f' in KT)
# unico: surge atras de qualquer distancia, bonus
# pelas costas 0,9s e invuln 0,30s; no canto o
# coerce poe ele na parede (se encurrala)
confere('unico surge atras com bonus/invuln proprios',
        'l.x = (outro.x - outro.virado * 88f)' in KT and
        'l.costasT = 0.9f' in KT and
        'l.invulnT = max(l.invulnT, 0.30f)' in KT)
# recuo: sumico curto protegido, sem dano/caixa
confere('recuo protegido sem dano, arma as costas',
        'l.invulnT = max(l.invulnT, 0.28f)' in KT and
        'l.costasT = max(l.costasT, 0.6f)' in KT and
        '"Sumiço Curto"' in KT)
# super: reaparece atras no frame 14 de qualquer
# distancia da faixa 135-570; o desperdicio era
# contra invulneravel (contato nao aplica)
confere('super reaparece atras (faixa 135-570)',
        'decSuper >= 14f / 60f' in KT and
        '"ALEX" -> 135f to 570f' in cpu)
# cancel: startup unico 0,10*0,8=4,8f < hitstun do
# soco 11f; podeCancelar aceita soco->6, chute->7
# e avanco(3/5/7)->1, mas NAO avanco->3 (o bug)
confere('cancel soco->unico dentro do hitstun (11f)',
        0.1000 * 0.80 * 60 < 11)
confere('podeCancelar aceita 1->6, 2->7, 3/5/7->1',
        'return if (l.ataque == 1) true' in KT and
        'else proximoTipo in listOf(3, 5, 6, 7, 8, 10)'
        in KT and
        'return proximoTipo in listOf(1, 2, 7, 8)' in KT)
# unico curto: startup 0,08 + ataqueT 0,12 = ~0,20s,
# menos que o cpuT do facil (0,30*0,65..1,2)
confere('unico curto (~0,20s) repetia sem decisao',
        0.08 + 0.12 < 0.30 * 1.2 and
        'l.ataqueT = min(l.ataqueT, 0.12f)' in KT)

# --- parse do bloco do kit ---
confere('kit so do Alex, chance por dif.',
        'if (j2.def.nome == "ALEX") {' in kit and
        '0 -> 0.18f; 2 -> 0.58f' in kit and
        'else -> 0.38f' in kit)
confere('unico generico com chance por dif. (era 30% fixo)',
        '0 -> 0.14f; 2 -> 0.42f; else -> 0.28f' in cpu and
        'Random.nextFloat() < 0.30f)\n                cpuAcao = 7'
        not in cpu)
confere('avanco de longe/caido/invuln vira aproximacao',
        '(cpuAcao == 4 || cpuAcao == 9)' in kit and
        'dist > 280f || j1.caido' in kit and
        'cpuAcao == 12' in kit and
        'dist > 305f || j1.caido' in kit and
        'cpuAcao = 8' in kit)
confere('unico sem alvo valido nao gasta; recuo no canto defende',
        'cpuAcao == 7 && (!j1.noChao()' in kit and
        'j1.x !in 150f..(VW - 150f)' in kit and
        'cpuAcao == 10 &&' in kit and
        'cpuAcao = 5' in kit)
confere('unico le defesa/blockstun 120-330 sem se encurralar',
        'dist in 120f..330f && j1.noChao()' in kit and
        'j1.x in 150f..(VW - 150f)' in kit and
        'j1.defendendo' in kit and
        'j1.blockstun > 0f' in kit and
        'cpuAcao = 7' in kit)
confere('avanco baixo rapido le guarda em pe 150-280',
        'dist in 150f..280f' in kit and
        'j1.defendendo && !j1.agachado' in kit and
        'cpuAcao = 9' in kit)
confere('sumico curto le corrida 130-200 com espaco atras',
        'dist in 130f..200f && j1.correndo' in kit and
        'j2.x > 190f' in kit and
        'j2.x < VW - 190f' in kit and
        'cpuAcao = 10' in kit)
confere('decisao espacada (bloco dentro do cpuT)',
        KT.index('0.114.0 CPU DO ALEX') <
        KT.index('j2.andando = 0\n        // 0.74.0 postura'))
cancel = cpu[cpu.index('0.114.0 cancelamento do kit do Alex'):]
cancel = cancel[:cancel.index('val chanceCancel')]
confere('cancel do kit so dele, chance por dif.',
        'j2.def.nome == "ALEX"' in cancel and
        '0 -> 0.15f; 2 -> 0.55f' in cancel and
        'j2.ataque == 1 && dist <= 125f' in cancel and
        'j2.ataque == 2 && dist <= 170f' in cancel and
        '(j2.ataque == 3 || j2.ataque == 5 ||' in cancel)
confere('unico nao repete sem nova decisao',
        'if (j2.def.nome == "ALEX") cpuAcao = 0' in cpu)
confere('super CPU nao gasta contra invulneravel',
        '!(j2.def.nome == "ALEX" &&\n                j1.invulnT > 0f) &&'  # espelho v119: gate do Piu depois
        in KT)
attract = KT[KT.index('private fun entradaCpuAttract'):]
attract = attract[:attract.index('// ---- recordes')]
confere('attract espelha kit + cancel soco->unico',
        '0.114.0 attract espelha o kit dele' in attract and
        'dist > 280f || j2.caido' in attract and
        'dist in 120f..330f && j2.noChao()' in attract and
        'j2.defendendo && !j2.agachado' in attract and
        'dist in 130f..200f && j2.correndo' in attract and
        'podeCancelar(j1, 6)' in attract and
        '!(j1.def.nome == "ALEX" &&\n                j2.invulnT > 0f) &&'  # espelho v119
        in attract)

# --- simulacao da decisao (espelho da regra) ---
def decide(nome='ALEX', acao=9, dist=400, energia=80,
           caido=False, invuln=False, no_chao=True,
           defendendo=False, agachado=False,
           blockstun=0.0, correndo=False,
           cpu_x=700, alvo_x=480, direcao=1,
           sorteio=0.0, sorteio2=0.0, chance=0.38):
    if nome != 'ALEX':
        return acao
    if acao in (4, 9) and (dist > 280 or caido
                           or invuln):
        acao = 8
    if acao == 12 and (dist > 305 or caido or invuln):
        acao = 8
    if acao == 7 and (not no_chao or caido or invuln
                      or not 150 <= alvo_x <= 960 - 150):
        acao = 8
    if acao == 10 and not (cpu_x > 190 if direcao > 0
                           else cpu_x < 960 - 190):
        acao = 5
    if energia >= 20 and 120 <= dist <= 330 and \
            no_chao and not invuln and not caido and \
            150 <= alvo_x <= 960 - 150 and \
            (defendendo or blockstun > 0) and \
            sorteio < chance:
        acao = 7
    elif energia >= 20 and 150 <= dist <= 280 and \
            defendendo and not agachado and no_chao \
            and not caido and not invuln and \
            sorteio2 < chance:
        acao = 9
    elif energia >= 20 and 130 <= dist <= 200 and \
            correndo and no_chao and \
            (cpu_x > 190 if direcao > 0
             else cpu_x < 960 - 190) and \
            sorteio < chance:
        acao = 10
    return acao

confere('avanco de 400 aproxima; dentro do alcance fica',
        decide() == 8 and decide(acao=4) == 8 and
        decide(acao=12, dist=340) == 8 and
        decide(acao=12, dist=305) == 12 and
        decide(dist=280) == 9 and
        decide(acao=4, dist=200) == 4)
confere('avanco contra caido/invulneravel nao gasta',
        decide(acao=4, dist=180, caido=True) == 8 and
        decide(acao=9, dist=180, invuln=True) == 8 and
        decide(acao=12, dist=200, invuln=True) == 8 and
        decide(acao=9, dist=180) == 9)
confere('unico sem alvo valido aproxima; valido fica',
        decide(acao=7, dist=110, no_chao=False) == 8 and
        decide(acao=7, dist=110, caido=True) == 8 and
        decide(acao=7, dist=110, invuln=True) == 8 and
        decide(acao=7, dist=110) == 7)
confere('unico nao se encurrala atras de jogador no canto',
        decide(acao=7, dist=200, alvo_x=90) == 8 and
        decide(acao=7, dist=200, alvo_x=880) == 8 and
        decide(acao=2, dist=200, defendendo=True,
               alvo_x=90, sorteio2=0.9) == 2)
confere('unico le defesa/blockstun, com teto de chance',
        decide(acao=2, dist=200, defendendo=True) == 7 and
        decide(acao=2, dist=200, blockstun=0.1) == 7 and
        decide(acao=2, dist=200, defendendo=True,
               sorteio=0.9, sorteio2=0.9) == 2 and
        decide(acao=2, dist=110, defendendo=True,
               sorteio2=0.9) == 2 and
        decide(acao=2, dist=340, defendendo=True,
               sorteio2=0.9) == 2)
confere('avanco baixo le guarda em pe, nao agachada',
        # jogador no canto veta o unico: sobra o baixo
        decide(acao=2, dist=200, defendendo=True,
               alvo_x=90) == 9 and
        decide(acao=2, dist=200, defendendo=True,
               agachado=True, sorteio=0.9,
               sorteio2=0.0) == 2 and
        decide(acao=2, dist=200, defendendo=True,
               alvo_x=90, sorteio2=0.9) == 2)
confere('sumico curto le corrida so com espaco atras',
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
             'MUSHI')) and
        all(decide(nome=n, acao=4, dist=400) == 4
            for n in ('DARKNESS', 'BATUTA', 'NUSCAS',
                      'PIU', 'MUSHI')) and
        all(decide(nome=n, acao=2, dist=200,
                   defendendo=True) == 2
            for n in ('DARKNESS', 'BATUTA', 'NUSCAS',
                      'PIU', 'MUSHI')))
# frequencia: chance nunca e sempre (facil/normal/dificil)
confere('chances do kit com teto (nunca sempre)',
        0.14 < 0.28 < 0.42 < 1.0 and
        0.18 < 0.38 < 0.58 < 1.0 and
        0.15 < 0.35 < 0.55 < 1.0)

# --- textos dele conferidos ---
confere('selecao segue some e ataca pelas costas',
        'AVANÇO: some e ataca pelas costas' in KT)
confere('COMANDOS ensina baixo/frente/recuo/unico',
        'AVANÇO baixo rápido (só defende agachado)' in KT and
        'frente avanço baixo rápido' in KT and
        'sumiço curto protegido arma ataque pelas costas'
        in KT and
        'troque a direção da guarda!' in KT)

# --- intactos ---
confere('super canonico 70/23,5 e dano dele intactos',
        '"ALEX" -> listOf(16f, 6f, 56f, 23.5f)' in KT and
        'l.energia -= 70f' in KT and
        'danoEspecial = 12f' in KT and
        'l.golpeDano = 11f; l.golpeAlcance = 102f' in KT)
confere('CPU dos outros segue (Batuta/Nuscas/Mushi/Darkness)',
        'if (batutaCpu) {' in cpu and
        'j2.def.nome == "NUSCAS"' in cpu and
        'j2.def.nome == "MUSHI"' in cpu and
        'j2.def.nome == "DARKNESS"' in cpu)
confere('protocolo sem campo novo (CPU nao viaja)',
        'flags and 64 != 0' in KT and
        'chanceKitA' not in KT[KT.index('flags and 64'):]
        .split('private fun')[0])
confere('nomes canonicos nas telas',
        'CORTE PELAS COSTAS' in KT and
        'ALEX FREIRE' in KT and
        'Sumiço pelas Costas' in KT)
cab = KT.split('Mobile 0.114.0')[1].split('Mobile 0.113.0')[0]
confere('sem raposa/fogo no cabecalho da leva',
        'raposa' not in cab.replace('sem raposa', '') and
        'punho de fogo' not in cab.lower())

print(f'\n{total - len(falhas)}/{total} conferencias OK')
if falhas:
    raise SystemExit('FALHAS: ' + ', '.join(falhas))
