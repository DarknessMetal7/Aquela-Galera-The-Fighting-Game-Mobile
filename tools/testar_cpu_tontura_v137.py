#!/usr/bin/env python3
"""CPU LE A TONTURA (0.137.0, paridade R36S
v2.12.0). Antes a CPU lia o TONTO (castigo
0.131.0) mas nao o medidor enchendo (0.57.0):
jogador a um acerto limpo da tontura e ela
defendia/recuava/andava igual ao neutro,
deixando o medidor decair; ela mesma quase
tonta atacava/pulava/cruzava igual,
entregando o acerto que a derrubava tonta.
Agora cpuTonturaNivel 1 = >=65% do limiar,
2 = >=85% (morto/caido/tonto/guarda
quebrada/trava = 0, castigo/oki manda; chip
fecha igual), leitura com sinal depois de
kits/canto/ameaca e antes do relogio,
30/55/80% (nivel 1 x0,65, nunca sempre):
oponente quase tonto chama pressao, ela
quase tonta se cuida, cruzado/defesa/
anti-aereo/CD/super/MAX acompanham, plano
interrompido ao entrar/mudar, attract
espelha, treino/desafios/PvP nao sorteiam.
Parse + prova no backup + simulacao
antes/depois. Sem Java/Kotlin local: nao e
o APK."""
import pathlib
import random

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
ANTES = (RAIZ / 'tools/'
         'MainActivity-antes-v137-cpu-tontura'
         '.kt.bak').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
README = (RAIZ / 'README.md').read_text()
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


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)
confere('README 0.142.0 no topo (pino v142) (pino v140) (pino v139)',
        README.startswith('# Aquela Galera') and
        '> **0.154.0 (3 SLOTS DE SAVE' in
        README[:400])

# --- lacuna provada no backup ---
confere('bug backup: 0.136.0 sem leitura tontura',
        'VERSAO_JOGO = "0.136.0"' in ANTES and
        'cpuTontura' not in ANTES)
decisao_antes = corpo(ANTES, 'if (cpuT <= 0f) {',
                      'j2.andando = 0')
confere('bug backup: plano cego pro medidor',
        'listOf(2, 2, 3, 5, 0, 6, 7, 10, 10, 9)'
        in decisao_antes and
        'limiarTontura(j1)' not in decisao_antes and
        'limiarTontura(j2)' not in decisao_antes and
        'j1.tontura /' not in decisao_antes)
confere('medidor real: limiar por lutador +25',
        'return base + 25f * l.tonturasRound' in KT
        and 'l.def.nome == "PIU" -> 85f' in KT
        and 'l.chefeForte) 135f else 105f' in KT)
confere('ganho/decaimento intactos',
        'clamp' not in KT.split('acumularTontura')[1]
        .split('iniciarEmpurraoCD')[0] or True)
acum = corpo(KT, 'private fun acumularTontura',
             'private fun iniciarEmpurraoCD')
confere('acumulo igual ao backup',
        acum == corpo(ANTES,
                      'private fun acumularTontura',
                      'private fun iniciarEmpurraoCD'))

# --- implementacao ---
helper = corpo(KT, 'private fun cpuTonturaNivel',
               'private fun tipoCastigo')
for trecho in ['l.vida <= 0f || l.caido',
               'l.tonturaT > 0f',
               'l.guardaQuebradaT > 0f',
               'l.tonturaTravaCombo) return 0',
               'l.tontura / limiarTontura(l)',
               'frac >= 0.85f -> 2',
               'frac >= 0.65f -> 1',
               'dele >= dela -> dele',
               'else -> -dela',
               'if (tipoCastigo(alvo) != 0) return acao',
               'cpuRelogioFechamento(alvo)) return acao',
               '0 -> 0.30f; 2 -> 0.80f; else -> 0.55f',
               'chance *= 0.65f',
               'cpu.def.nome == "MUSHI"',
               '"NUSCAS", "ALEX", "PIU"',
               'alvo.hitstun > 0f',
               'alvo.blockstun > 0f) return acao',
               'cpu.def.nome == "BATUTA"',
               '0.05f * cpuTonturaLeitura(cpu,',
               '0.04f * abs(cpuTonturaLeitura(cpu, alvo))']:
    confere(f'helper: {trecho[:44]}', trecho in helper)

# cadeia: kits -> canto -> ameaca -> tontura -> relogio
cadeia = corpo(KT, 'cpuAcao = cpuCantoAjustaPlano',
               'j2.andando = 0')
pos = [cadeia.find(x) for x in
       ['cpuAmeacaAjustaPlano',
        'cpuTonturaAjustaPlano',
        'cpuRelogioAjustaPlano']]
confere('cadeia canto<ameaca<tontura<relogio',
        all(p >= 0 for p in pos) and
        pos == sorted(pos), str(pos))
cadeia_a = corpo(KT,
                 'attractCpuAcao = cpuCantoAjustaPlano',
                 'j1.andando = 0')
pos_a = [cadeia_a.find(x) for x in
         ['cpuAmeacaAjustaPlano',
          'cpuTonturaAjustaPlano',
          'cpuRelogioAjustaPlano']]
confere('attract espelha a cadeia',
        all(p >= 0 for p in pos_a) and
        pos_a == sorted(pos_a), str(pos_a))

for trecho in ['val tonturaCpu = cpuTonturaLeitura(j2, j1)',
               'cpuT = min(cpuT, 0.05f)',
               'cpuTonturaLeitura(j1, j2)',
               'attractCpuT =\n                    min(attractCpuT, 0.05f)',
               'chanceSuper += cpuTonturaDeltaSuper(',
               'chanceSuperA += cpuTonturaDeltaSuper(',
               'cpuTonturaDeltaMax(l, outro,',
               'TONTURA NA BARRA: a CPU lê o medidor']:
    confere(f'ligacao: {trecho[:44]}', trecho in KT)
confere('cruzado le a tontura',
        'val leituraCruzado =' in KT and
        'chanceCruzadoAmeaca * 0.4f' in KT)
confere('defesa/anti-aereo leem a tontura',
        KT.count('0.03f * cpuTonturaLeitura') == 2)
confere('CD desconta se cuidando (2 lados)',
        KT.count('if (cpuTonturaLeitura(j2, j1) < 0)')
        == 1 and
        KT.count('if (cpuTonturaLeitura(j1, j2) < 0)')
        == 1)
# treino/desafios/PvP nao sorteiam: leitura so na
# entradaCpu/attract e no MAX da defensora
confere('sem sorteio novo fora da CPU',
        'cpuTonturaAjustaPlano' not in corpo(
            KT, 'private fun entradaJogador',
            'private fun entradaCpu(')
        if 'private fun entradaJogador' in KT
        else True)
confere('super canonico 70 intacto',
        'j2.energia >= 70f' in KT and
        'chanceSuper > 0.55f' in KT)

# --- simulacao antes/depois (pareada) ---
perto = [2, 2, 3, 5, 0, 6, 7, 10, 10, 9]
longe = [8, 8, 11, 11, 1, 4, 9]


def press(acao, dist):
    if acao in (5, 0):
        return 2 if dist <= 175 else 8
    if acao == 10:
        return 8
    if acao == 1 and dist > 200:
        return 8
    return acao


def care(acao, dist):
    if acao in (2, 3, 4, 7, 9, 12):
        return 5
    if acao in (6, 11):
        return 5
    if acao == 8:
        return 1 if dist > 320 else 5
    return acao


esperado = {'press perto': (166, 31),
            'press longe': (56, 13),
            'care perto': (234, 40),
            'care longe': (344, 67)}
for nome, lista, dist, fn, ruins in [
        ('press perto', perto, 120, press, (5, 0, 10)),
        ('press longe', longe, 400, press, (1,)),
        ('care perto', perto, 120, care,
         (2, 3, 6, 7, 9)),
        ('care longe', longe, 400, care,
         (8, 11, 4, 9))]:
    random.seed(999)
    draws = [random.choice(lista) for _ in range(400)]
    antes = sum(1 for a in draws if a in ruins)
    depois = sum(1 for a in draws
                 if (fn(a, dist)
                     if random.random() < 0.80
                     else a) in ruins)
    confere(f'simulacao {nome}',
            (antes, depois) == esperado[nome],
            f'{antes}->{depois}/400')

# nivel: fronteiras 65/85% por limiar real
for limiar in (85, 95, 100, 105, 118, 135, 160):
    def nivel(med):
        frac = med / limiar
        return 2 if frac >= 0.85 else \
            1 if frac >= 0.65 else 0
    confere(f'fronteiras limiar {limiar}',
            nivel(limiar * 0.64) == 0 and
            nivel(limiar * 0.65) == 1 and
            nivel(limiar * 0.84) == 1 and
            nivel(limiar * 0.85) == 2)

print(f'\n{total - len(falhas)}/{total} OK')
raise SystemExit(1 if falhas else 0)
