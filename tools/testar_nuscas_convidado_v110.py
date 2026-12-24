#!/usr/bin/env python3
"""NUSCAS 3/6: CONVIDADO PVP/REPLAY VE AS FOLHAS
DELE INTEIRAS (0.110.0).

Auditoria host x convidado: golpes/corpo/sons/
CPU ja eram dele (0.106-0.109) e o convidado ja
inferia som do giro, folhas da entrada, da
chegada do unico e do contato limpo -- mas
quatro sitios de folhas do host nao tinham par
no snapshot: disparo do especial/forte (3/5),
disparo do giro da frente/recuo (7/8), SAIDA do
unico e CHEGADA da troca de lado no acerto do
especial/frente (trocarDeLado). Agora inferidos
do snapshot que ja viajava, sem campo novo.

Parse na fonte + simulacao da inferencia
(disparo/saida/troca, falsos positivos barrados)
e da matriz dos outros cinco intactos. Sem Java/
Kotlin local: nao e o APK, nao prova o aparelho
nem PvP em dois aparelhos.
"""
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


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v131) (pino v130) (pino v129) (pino v128) (pino v126) (pino v125) (pino v124) (pino v123) (pino v122) (pino v121) (pino v119) (pino v118) (pino v117) (pino v116) (pino v115) (pino v114) (pino v113) (pino v112) (pino v111) (pino v110) (pino v132) (sem declarar 1.0)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)

snap = KT[KT.index('private fun pvpSonsDoSnapshot()'):]
snap = snap[:snap.index('private fun pvpSnapshotValido')]
host = KT[:KT.index('private fun pvpMontarSnapshot()')]

# --- paridade de sitios host x convidado ---
# host: entrada, especial, unico saida+chegada,
# direcional, troca de lado, contato = 7 chamadas
# convidado: as mesmas 7 (direcional vira frente
# + recuo separados) + entrada/contato = 8
confere('folhasGiro: 1 def + 7 host + 8 convidado',
        KT.count('folhasGiro(') == 16 and
        host.count('folhasGiro(') == 8 and
        snap.count('folhasGiro(') == 7 and
        KT.count('folhasGiro(cx, cy') == 1)
confere('disparo especial/forte no convidado = host',
        'folhasGiro(l.x + l.virado * 42f,\n'
        '                        CHAO - 180f - l.y, l.virado,\n'
        '                        if (l.ataque == 5) 10 else 7,\n'
        '                        if (l.ataque == 5) 1.2f else 1f)'
        in snap and
        'if (forte) 10 else 7' in host)
confere('disparo frente/recuo no convidado = host',
        snap.count('folhasGiro(l.x, CHAO - 170f - l.y,\n'
                   '                        l.virado, 7, 1f)') == 1 and
        'folhasGiro(l.x, CHAO - 170f - l.y,\n'
        '                        -l.virado, 7, 1f)' in snap and
        'if (tipo == 7) l.virado else -l.virado' in host)
confere('unico: saida no anterior + chegada no atual',
        'folhasGiro(xAnterior, CHAO - 170f,\n'
        '                    viradoAnterior, 8, 1f)' in snap and
        'if (xAnterior >= 0f && viradoAnterior != 0)'
        in snap)
confere('troca de lado: inferencia completa na fonte',
        'fun folhasTrocaLadoNuscasSnapshot' in snap and
        'l.ataque !in listOf(3, 5, 7)' in snap and
        '!l.ataqueConectou' in snap and
        'l.virado != -viradoAnterior' in snap and
        'xAnterior < xOutroAnterior' in snap and
        'xAnterior > xOutroAnterior' in snap)
confere('ataqueConectou ja viajava (sem campo novo)',
        'b(l.ataqueConectou)' in KT and
        'l.ataqueConectou = b(48)' in KT)
confere('conectou so liga em acerto limpo (host)',
        'if (atacante.ataque == tipo && !defendeu && '
        '!escudado)\n            atacante.ataqueConectou = true'
        in KT)
confere('virado nao vira durante golpe (base da regra)',
        'fun neutroNoChao(l: Lutador) = l.noChao() && '
        'l.ataque == 0' in KT)
confere('anterior registra sempre, zera no salto/PvP',
        'pvpNuscasXAnterior1 = j1.x' in snap and
        'pvpNuscasViradoAnterior2 = j2.virado' in snap and
        KT.count('pvpNuscasXAnterior1 = -1f') == 3 and
        KT.count('pvpNuscasViradoAnterior1 = 0') == 3)
confere('gate: so Nuscas de verdade nos 4 sitios novos',
        snap.count('l.def.nome == "NUSCAS"') >= 5 and
        'l.def.nome != "NUSCAS" || l.assombrado' in snap)

# --- simulacao da inferencia (espelho da regra) ---
def disparo(nome='NUSCAS', assombrado=False, ataque=3,
            anterior=0):
    if ataque == anterior or ataque == 0:
        return None
    if nome == 'NUSCAS' and not assombrado:
        if ataque in (3, 5):
            return ('especial', 10 if ataque == 5 else 7)
        if ataque == 7:
            return ('frente', 7)
        if ataque == 8:
            return ('recuo', 7)
    return None


def unico_saida_chegada(nome='NUSCAS', assombrado=False,
                        ataque=6, ja_soou=False,
                        decorrido=0.2, startup=0.105,
                        x_ant=300.0, virado_ant=1):
    if nome != 'NUSCAS' or assombrado or ataque != 6:
        return []
    if ja_soou or decorrido < startup:
        return []
    sitios = []
    if x_ant >= 0 and virado_ant != 0:
        sitios.append('saida')
    sitios.append('chegada')
    return sitios


def troca(nome='NUSCAS', assombrado=False, ataque=3,
          conectou=True, x=598.0, outro_x=500.0,
          x_ant=430.0, outro_ant=500.0,
          virado=-1, virado_ant=1):
    if (nome != 'NUSCAS' or assombrado or
            ataque not in (3, 5, 7) or not conectou or
            x_ant < 0 or outro_ant < 0 or
            virado_ant == 0 or virado != -virado_ant):
        return False
    return ((x_ant < outro_ant and x > outro_x) or
            (x_ant > outro_ant and x < outro_x))


confere('disparo: especial/forte/frente/recuo soltam',
        disparo() == ('especial', 7) and
        disparo(ataque=5) == ('especial', 10) and
        disparo(ataque=7) == ('frente', 7) and
        disparo(ataque=8) == ('recuo', 7))
confere('disparo: sem transicao nao repete; cancel solta',
        disparo(anterior=3) is None and
        disparo(anterior=1) == ('especial', 7) and
        disparo(ataque=1) is None and
        disparo(ataque=10) is None)
confere('unico: saida+chegada; salto so chegada',
        unico_saida_chegada() == ['saida', 'chegada'] and
        unico_saida_chegada(x_ant=-1, virado_ant=0) ==
        ['chegada'])
confere('unico: interrompido/ja soou nao solta nada',
        unico_saida_chegada(decorrido=0.05) == [] and
        unico_saida_chegada(ja_soou=True) == [])
confere('troca: acerto limpo cruzando solta (2 lados)',
        troca() and
        troca(ataque=7) and troca(ataque=5) and
        troca(x=402.0, x_ant=570.0, virado=1,
              virado_ant=-1))
confere('troca: whiff/defendido nao solta',
        not troca(conectou=False) and
        not troca(virado=1) and
        not troca(ataque=8) and not troca(ataque=6) and
        not troca(ataque=10))
confere('troca: sem cruzar ou sem anterior nao solta',
        not troca(x=470.0) and
        not troca(x_ant=-1, outro_ant=-1,
                  virado_ant=0) and
        not troca(x=598.0, x_ant=598.0, virado=-1,
                  virado_ant=-1))
confere('matriz: outros cinco + Assombrado intactos',
        all(disparo(nome=n, ataque=a) is None
            for n in ('DARKNESS', 'BATUTA', 'PIU',
                      'MUSHI', 'ALEX')
            for a in (3, 5, 7, 8)) and
        disparo(assombrado=True) is None and
        all(unico_saida_chegada(nome=n) == []
            for n in ('DARKNESS', 'BATUTA', 'PIU',
                      'MUSHI', 'ALEX')) and
        unico_saida_chegada(assombrado=True) == [] and
        all(not troca(nome=n)
            for n in ('DARKNESS', 'BATUTA', 'PIU',
                      'MUSHI', 'ALEX')) and
        not troca(assombrado=True))

# --- intactos ---
confere('super canonico 70/22,064 e dano dele intactos',
        '"NUSCAS" -> listOf(12f, 30f, 64f, 22.064f)' in KT and
        'l.energia -= 70f' in KT and
        'l.golpeDano = if (forte) 16f else 11f' in KT and
        'l.golpeDano = 9f; l.golpeAlcance = 100f' in KT and
        'l.golpeTrocaLado = true' in KT)
confere('host das folhas intacto (7 sitios de sempre)',
        'if (l.def.nome == "NUSCAS" && !l.assombrado)\n'
        '            folhasGiro(l.x, CHAO - 170f - l.y,'
        in host and
        'trocarDeLado(l, outro)' in host)
confere('protocolo sem campo novo (flags ate 64)',
        'flags and 64 != 0' in KT and
        'flags and 128' not in KT)
confere('total de clips/subquadros intacto no cabecalho',
        '3338 subquadros em 218 clips' in KT)
cab = KT.split('Mobile 0.110.0')[1].split('Mobile 0.109.0')[0]
confere('sem raposa/computador no cabecalho da leva',
        'raposa' not in cab.replace('sem raposa', '') and
        'janela' not in cab.lower())

print(f'\n{total - len(falhas)}/{total} conferencias OK')
if falhas:
    raise SystemExit('FALHAS: ' + ', '.join(falhas))
