#!/usr/bin/env python3
"""CPU LE A ENERGIA POR NIVEL (0.142.0,
paridade R36S v2.16.0). Era o penhasco do
recurso proprio (0.138.0) e da ameaca
(0.136.0): a 65 ela segurava o gasto, a 70+
super pronto gastava igual a 35; cancel nem
quase-super lia; oponente a 60/65 igual a 35,
SDM igual a super comum. Agora
cpuSuperGastoNivel 1=mantem/2=perde super/
3=perde SDM, quase-super do oponente 60/65 e
SDM a parte; leitura depois da guarda e
antes do relogio, 30/55/80% nunca sempre,
castigo/chip mandam, desespero/MAX metade,
MAX e cancel descontam. Parse + prova no
backup + simulacao antes/depois. Sem
Java/Kotlin local: nao e o APK."""
import pathlib
import random

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
ANTES = (RAIZ / 'tools/'
         'MainActivity-antes-v142-cpu-energia'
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


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)
confere('README 0.154.0 no topo (pino v154) (pino v153) (pino v152) (pino v151) (pino v150) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143)',
        '> **0.154.0 (3 SLOTS DE SAVE'
        in README[:400])

# --- lacuna provada no backup ---
confere('bug backup: 0.141.0 sem nivel',
        'VERSAO_JOGO = "0.141.0"' in ANTES and
        'cpuSuperGastoNivel' not in ANTES and
        'cpuEnergiaAjustaPlano' not in ANTES and
        'cpuQuaseSuperOponenteNivel' not in ANTES)
recurso_antes = corpo(ANTES,
                      'private fun cpuRecursoAjustaPlano(',
                      'private fun cpuRecursoDeltaSuper(')
confere('bug backup: recurso so quase-super',
        'cpuQuaseSuperNivel(cpu)' in recurso_antes and
        'energia >= 70' not in recurso_antes)
confere('bug backup: quase-super zera a 70+',
        'cpu.energia >= 70f' in corpo(
            ANTES, 'private fun cpuQuaseSuperNivel(',
            'private fun cpuRecursoLeitura('))
ameaca_antes = corpo(ANTES, 'private fun cpuAmeaca(',
                     'private fun cpuAmeacaAjustaPlano(')
confere('bug backup: ameaca so 70+ (60/65=35)',
        'alvo.energia >= 70f' in ameaca_antes and
        '>= 65f' not in ameaca_antes and
        '>= 60f' not in ameaca_antes)
confere('bug backup: cancel sem desconto',
        'cpuEnergiaDescontoCancel' not in ANTES and
        'val chanceCancel = when (difCpu)' in ANTES)

# --- niveis na fonte nova ---
nivel = corpo(KT, 'private fun cpuSuperGastoNivel(',
              'private fun cpuQuaseSuperOponenteNivel(')
confere('nivel: mantem/perde super/perde SDM',
        'cpu.energia - custo >= 70f) return 1' in nivel
        and 'cpu.vida * 4f <=' in nivel and
        ') 3 else 2' in nivel and
        'cpu.energia < 70f) return 0' in nivel)
quase_o = corpo(KT,
                'private fun cpuQuaseSuperOponenteNivel(',
                'private fun cpuSdmOponente(')
confere('quase oponente 60/65, 70+ ameaca',
        'alvo.energia >= 65f -> 2' in quase_o and
        'alvo.energia >= 60f -> 1' in quase_o and
        'alvo.energia >= 70f' in quase_o)
custo = corpo(KT, 'private fun cpuCustoAcao(',
              'private fun cpuCustoTipo(')
confere('custos do plano (30/50/20/unico)',
        '4 -> 30f; 12 -> 50f; 9, 10 -> 20f' in custo
        and '"MUSHI" -> 25f' in custo and
        '"BATUTA" -> 0f' in custo)

ajusta = corpo(KT, 'private fun cpuEnergiaAjustaPlano(',
               'private fun cpuEnergiaDeltaMax(')
confere('ajusta: castigo/chip mandam',
        'tipoCastigo(alvo) != 0' in ajusta and
        'cpuRelogioFechamento(alvo)' in ajusta)
confere('ajusta: segurar nunca veto, metades',
        '0.30f + 0.15f * gasto' in ajusta and
        ajusta.count('segurar *= 0.5f') == 2)
confere('ajusta: respeito gradual 0,35/0,55/SDM',
        '1 -> 0.35f; 2 -> 0.55f' in ajusta and
        'max(fator, 0.30f)' in ajusta and
        'alvo.hitstun > 0f' in ajusta)
confere('cadeia luta+attract depois da guarda',
        KT.count('cpuEnergiaAjustaPlano(') == 3 and
        KT.index('cpuGuardaAjustaPlano(cpuAcao') <
        KT.index('cpuEnergiaAjustaPlano(cpuAcao') <
        KT.index('cpuRelogioAjustaPlano(cpuAcao'))
confere('latch entra/muda + zera no round',
        'cpuEnergiaLeitura(j2, j1)' in KT and
        'cpuEnergiaLeitura(j1, j2)' in KT and
        'cpuEnergiaAtual = 0' in KT and
        'attractEnergiaAtual = 0' in KT)
delta_max = corpo(KT, 'private fun cpuEnergiaDeltaMax(',
                  'private fun cpuEnergiaDescontoCancel(')
confere('delta MAX perde super/SDM',
        'cpuSuperGastoNivel(cpu, 50f)' in delta_max and
        '-0.06f * (gasto - 1)' in delta_max and
        'cpuEnergiaDeltaMax(l, outro,' in KT)
confere('cancel desconta, chip fecha',
        'cpuEnergiaDescontoCancel(j2, j1,' in KT and
        '1f - 0.25f * (gasto - 1)' in KT)
confere('COMANDOS ensina ENERGIA NA BARRA',
        '"ENERGIA NA BARRA: a CPU lê a energia '
        'por nível' in KT)
confere('sem campo novo protocolo (leitura local)',
        'cpuEnergiaLeitura' in KT and
        'snapshot' not in ajusta)

# --- simulacao espelho antes/depois ---
def gasto_nivel(en, custo, vida=1.0):
    if custo <= 0 or en < 70:
        return 0
    if en - custo >= 70:
        return 1
    return 3 if vida <= 0.25 else 2


def ajusta_sim(acao, en, opp_en, dist=150, dif=2,
               vida=1.0, opp_vida=1.0, antes=False,
               rng=None):
    base = {0: .30, 2: .80}.get(dif, .55)
    quase = 2 if 65 <= en < 70 else \
        1 if 60 <= en < 65 else 0
    if quase and acao in (4, 12, 9, 10, 7):
        if rng.random() < base * (0.65 if quase == 1
                                  else 1):
            if rng.random() < 0.30 + 0.15 * quase:
                return 2 if dist <= 175 else 8
    if antes:
        return acao
    custo = {4: 30, 12: 50, 9: 20, 10: 20,
             7: 20}.get(acao, 0)
    g = gasto_nivel(en, custo, vida)
    quase_o = 2 if 65 <= opp_en < 70 else \
        1 if 60 <= opp_en < 65 else 0
    sdm = opp_en >= 70 and opp_vida <= 0.25
    if g >= 2 and rng.random() < base * (
            0.85 if g == 2 else 1):
        if rng.random() < 0.30 + 0.15 * g:
            return 2 if dist <= 175 else 8
    if quase_o or sdm:
        fator = {1: .35, 2: .55}.get(quase_o, 0)
        if sdm:
            fator = max(fator, .30)
        if rng.random() < base * fator and \
                acao in (2, 3, 4, 7, 9, 12, 6, 11):
            return 5
    return acao


def conta(fn, n=400):
    return sum(fn() for _ in range(n))


for rot, kw in [('especial', {}),
                ('especial SDM', {'vida': 0.2})]:
    for antes in (True, False):
        out = []
        for en in (35, 60, 65, 70, 100):
            rng = random.Random(42)
            out.append(conta(lambda: ajusta_sim(
                4, en, 35, antes=antes, rng=rng,
                **kw) == 4))
        print(rot, 'antes' if antes else 'depois', out)
        if antes:
            confere(f'{rot} antes: penhasco 65<70=35',
                    out[2] < out[3] == out[0] == 400)
        elif rot == 'especial':
            confere('especial depois: 70 segura, '
                    '100 mantem', out[3] < 300 and
                    out[4] == 400 and out[0] == 400)
        else:
            confere('SDM depois: segura mais',
                    out[3] < 200 and out[4] == 400)

for antes in (True, False):
    out = []
    for opp, ov in [(35, 1), (60, 1), (65, 1),
                    (70, 1), (70, 0.2)]:
        rng = random.Random(7)

        def uma(rng=rng, opp=opp, ov=ov):
            a = 2
            if opp >= 70 and rng.random() < 0.80 * (
                    0.65 if ov > 0.25 else 1):
                a = 5
            return ajusta_sim(a, 35, opp,
                              opp_vida=ov,
                              antes=antes,
                              rng=rng) == 2
        out.append(conta(uma))
    print('risco perto opp 35/60/65/70/SDM',
          'antes' if antes else 'depois', out)
    if antes:
        confere('risco antes: 60/65 igual a 35',
                out[0] == out[1] == out[2] == 400)
    else:
        confere('risco depois: gradual + SDM extra',
                400 > out[1] > out[2] > out[3] >
                out[4] > 0)

confere('MAX a 70 desconta, 65 nao',
        gasto_nivel(70, 50) == 2 and
        gasto_nivel(65, 50) == 0)
confere('cancel 70 desconta, 100 mantem',
        gasto_nivel(70, 30) == 2 and
        gasto_nivel(100, 30) == 1)
confere('limiares 60/65/70/86/100',
        gasto_nivel(86, 16) == 1 and
        gasto_nivel(85, 16) == 2 and
        gasto_nivel(69, 30) == 0)

print(f'\n{total - len(falhas)}/{total} ok')
raise SystemExit(1 if falhas else 0)
