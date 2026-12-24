#!/usr/bin/env python3
"""BATUTA 2/6: LEITURA SISMICA + ESCAPE DO
AGARRAO FORTE (0.103.0).

Clips (0.100/0.101) e sons (0.102) ja eram dele,
mas o desenho do golpe era generico/compartilhado
(smear identico ao do Mushi, soco na cunha branca,
chute no rastro comum, armadura invisivel ate
apanhar, impacto/disparo sem chao rachado) e o
Agarrão Forte nunca ligava golpeAgarrao: escape
de agarrão nao funcionava contra ele e o judo do
Mushi contra-atacava um command grab.

Agora, so pro Batuta de verdade (Assombrado
copiando segue no generico, Mushi/outros intactos):
trilha sismica, placa da armadura na janela real,
rachadura no chao (Efeito tipo 6) + poeira terrosa
no disparo/contato limpo/armadura absorvida, e o
escape vale igual ao agarrão do Mushi.
Parse na fonte + matriz de selecao + simulacao
numerica (janela da armadura, geometria da
rachadura/trilha, fluxo do escape). Sem
Java/Kotlin local: nao e o APK, nao prova o
aparelho.
"""
import math
import pathlib
import re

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


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v131) (pino v130) (pino v129) (pino v128) (pino v126) (pino v125) (pino v124) (pino v123) (pino v122) (pino v121) (pino v119) (pino v118) (pino v117) (pino v116) (pino v115) (pino v114) (pino v113) (pino v112) (pino v111) (pino v110) (pino v109) (pino v108) (pino v107) (pino v106) (pino v105) (pino v104) (pino v132) (sem declarar 1.0)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)

# --- escape do Agarrão Forte (bug da auditoria) ---
unico = KT[KT.index('private fun golpeUnico'):]
unico = unico[:unico.index('private fun efeitoGolpeUnico')]
confere('golpeUnico liga golpeAgarrao so no Batuta',
        'l.golpeAgarrao = l.def.nome == "BATUTA"' in unico)
efeito = KT[KT.index('"BATUTA" -> {\n                // Perto'):]
efeito = efeito[:efeito.index('"NUSCAS" -> { // giro')]
confere('longe vira ombrada e desliga o agarrão',
        'l.golpeAgarrao = false' in efeito and
        'l.vx = l.virado * 720f' in efeito)
confere('escape detectado nao derruba nem projeta',
        'escapouAgarrao = outro.vida >= vidaAntes' in efeito
        and 'if (!escapouAgarrao) {' in efeito and
        'outro.caido = true' in efeito)
confere('escapado sem som de agarrão (escape manda)',
        'if (!escapouAgarrao) {' in efeito and
        '"agarraoBatuta"' in efeito)
aplicar = KT[KT.index('private fun aplicarDano'):]
confere('escape exige golpeAgarrao (regra de sempre)',
        'val agarrao = atacante.golpeAgarrao &&' in aplicar)
confere('judo nao contra-ataca agarrão (regra de sempre)',
        '!atacante.golpeAgarrao &&' in aplicar)
confere('snapshot ja levava golpeAgarrao (sem campo novo)',
        'l.golpeAgarrao = b(56)' in KT)

# simulacao do fluxo: pegou x escapou x longe
def fluxo(pegou, vida_antes, vida_depois, aviso):
    escapou = pegou and vida_depois >= vida_antes and aviso > 0
    return {'derruba': pegou and not escapou,
            'som_agarrao': pegou and not escapou,
            'ombrada': not pegou}
confere('fluxo pegou: derruba + som do agarrão',
        fluxo(True, 100, 84, 0) ==
        {'derruba': True, 'som_agarrao': True,
         'ombrada': False})
confere('fluxo escapou: sem dano/queda/som de agarrão',
        fluxo(True, 100, 100, 0.9) ==
        {'derruba': False, 'som_agarrao': False,
         'ombrada': False})
confere('fluxo longe: ombrada, sem agarrão',
        fluxo(False, 100, 100, 0) ==
        {'derruba': False, 'som_agarrao': False,
         'ombrada': True})
confere('aviso velho + dano nao vira escape falso',
        fluxo(True, 100, 84, 0.5)['derruba'])

# --- trilha sismica: selecao so Batuta de verdade ---
confere('funcoes novas existem',
        all(f'private fun {f}' in KT for f in
            ['desenharTrilhaSismica', 'desenharArmaduraBatuta',
             'poeiraSismica', 'rachaduraSismica']))
smear = KT[KT.index('if (smearAtual > 0.01f'):]
smear = smear[:smear.index('desenharArmaduraBatuta(c, l,')]
confere('smear dele com gate !assombrado, 8 tipos',
        'l.def.nome == "BATUTA" &&\n                    '
        '!l.assombrado &&\n                    '
        'l.ataque in listOf(1, 2, 3, 5, 6, 7, 8, 10)'
        in smear)
confere('cunha compartilhada Batuta/Mushi acabou',
        '(l.def.nome == "BATUTA" ||' not in smear)
confere('Mushi trilha de judo dele (v123, sem cunha)',
        'l.def.nome == "MUSHI" &&' in smear and
        'desenharTrilhaJudo(c, l, altura, s,' in smear)
confere('garra do Darkness e rastro Nuscas/Piu intactos',
        'desenharTrilhasGarra(c, l, altura, s, intSmear)'
        in smear and 'desenharRastroPe(c, altura, s, intSmear'
        in smear)

def trilha(nome, assombrado, ataque):
    if nome == 'DARKNESS' and ataque in (1, 2, 3, 5, 7, 8, 10):
        return 'garra'
    if nome == 'BATUTA' and not assombrado and \
            ataque in (1, 2, 3, 5, 6, 7, 8, 10):
        return 'sismica'
    if nome == 'MUSHI' and ataque in (3, 5, 6, 7, 10):
        return 'cunha-mushi'
    if nome in ('NUSCAS', 'PIU') and ataque in (2, 3, 5, 7, 8, 10):
        return 'pe-rodado'
    return 'generico'
matriz = {(n, a, t): trilha(n, a, t)
          for n in ['DARKNESS', 'BATUTA', 'NUSCAS', 'PIU',
                    'MUSHI', 'ALEX']
          for a in (False, True) for t in range(1, 11)}
confere('matriz: sismica so Batuta verdadeiro (8 tipos)',
        sum(1 for v in matriz.values() if v == 'sismica') == 8
        and all(trilha('BATUTA', True, t) != 'sismica'
                for t in range(1, 11)))
confere('matriz: Mushi/Darkness/Nuscas/Piu intactos',
        trilha('MUSHI', False, 7) == 'cunha-mushi' and
        trilha('DARKNESS', False, 1) == 'garra' and
        trilha('NUSCAS', False, 2) == 'pe-rodado' and
        trilha('ALEX', False, 1) == 'generico')

# --- armadura: mesma janela do aplicarDano ---
arm = KT[KT.index('private fun desenharArmaduraBatuta'):]
arm = arm[:arm.index('/** Rastro do pe')]
confere('placa so Batuta verdadeiro, ombrada (7), no chao',
        'l.def.nome != "BATUTA" || l.assombrado' in arm and
        'l.ataque != 7 || !l.noChao()' in arm)
confere('janela da placa = janela da armadura',
        'decorrido < l.ataqueStartup' in arm and
        'l.ataqueRecuperacao * 0.5f' in arm and
        'alvo.ataqueRecuperacao * 0.5f' in aplicar)
# ombrada 0.38s: startup/ativo/rec da tabela de tempos
def placa(decorrido, startup=0.13, ativo=0.10, rec=0.15):
    return startup <= decorrido < startup + ativo + rec * 0.5
confere('placa fora no startup, dentro no ativo+meia rec.',
        not placa(0.05) and placa(0.13) and placa(0.30)
        and not placa(0.31) and not placa(0.38))

# --- rachadura tipo 6 + poeira terrosa ---
confere('tipo 6 na camada do chao',
        'e.tipo == 6 // 0.103.0 rachadura no chao' in KT)
desenho = KT[KT.index('private fun desenharEfeitos'):]
desenho = desenho[:desenho.index('private fun desenharRastros')]
confere('desenho tipo 6 com 7 linhas quebradas',
        '6 -> { // rachadura sismica (0.103.0)' in desenho
        and 'for (i in 0 until 7)' in desenho)
confere('poeira terrosa, nao lavanda',
        'Color.rgb(176, 128, 92)' in KT and
        'Color.rgb(203, 190, 220)' in KT)
# geometria: alcance cresce com prog, frente > tras
def comp(frac_dir, prog, tamanho=46.0):
    return tamanho * (0.35 + prog * 1.15) * abs(frac_dir)
confere('rachadura abre com o tempo, frente mais longa',
        comp(1.0, 0.9) > comp(1.0, 0.1) > comp(-0.72, 0.1)
        and comp(1.0, 1.0) <= 46 * 1.5)
# pontos de nascimento, todos com gate
confere('disparo Punho/onda racha (gate !assombrado)',
        'if (!l.assombrado) rachaduraSismica(l.x +' in KT)
confere('contato limpo dele racha; defendido nao',
        '!defendeu && !escudado &&' in KT and
        'atacante.def.nome == "BATUTA" &&' in KT and
        '!atacante.assombrado &&' in KT)
confere('armadura absorvida racha (gate !assombrado)',
        'if (!alvo.assombrado) rachaduraSismica(' in KT)
confere('5 nascimentos de rachadura (pino v104: +2 convidado)',
        KT.count('rachaduraSismica(') == 6)  # def + 5 usos

# --- intactos: frame data/dano/super/comandos ---
confere('super canonico 70/24 intacto',
        '"BATUTA" -> listOf(20f, 1f, 58f, 24f)' in KT)
confere('dano do agarrão 16 e ombrada 13/14 intactos',
        'aplicarDano(outro, l, 16f, 6,' in KT and
        'aplicarDano(outro, l, 13f, 6)' in KT and
        'l.golpeDano = 14f; l.golpeAlcance = 100f' in KT)
confere('COMANDOS ensina armadura e escape do agarrão',
        'arcos laranja no ombro = armadura ativa' in KT and
        'escape de agarrão vale!' in KT)
confere('nomes canonicos nas telas',
        'ONDA SÍSMICA GIGANTE' in KT and
        'BATUTA, O BARBUDO' in KT and
        'Punho Sísmico' in KT)
confere('sem raposa, redemoinho fora (pose especial)',
        'raposa' not in KT.split('Mobile 0.103.0')[1]
        .split('Mobile 0.102.0')[0].replace(
            'sem raposa', ''))

print(f'\n{total - len(falhas)}/{total} conferencias OK')
if falhas:
    raise SystemExit('FALHAS: ' + ', '.join(falhas))
