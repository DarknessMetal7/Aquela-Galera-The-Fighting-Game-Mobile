#!/usr/bin/env python3
"""CPU LE A GUARDA POR NIVEL (0.140.0,
paridade R36S v2.15.0). Era a lacuna depois
do placar (0.139.0): a guarda era o unico
medidor lido so em penhasco binario (<30
desde a 0.44.0) -- oponente com guarda 31, a
2 defendidos da quebra, decidia identico a
cheia 100 e em 29 tudo mudava de uma vez;
ela com guarda 31 atacava/pulava igual a
cheia. Agora cpuGuardaNivel: 1 = <65,
2 = <50, 3 = <35 (quebrada/morto = 0,
castigo/oki manda). Leitura sobre o plano
final depois de kits/canto/ameaca/tontura/
recurso/placar e antes do relogio, 30/55/80%
(nivel 1 x0,65, nivel 2 x0,85, nunca sempre):
oponente descendo chama pressao crescente
que drena (Mushi sem bonus: agarrao nao
drena), ela descendo mais se cuida (desespero
metade), empate pressiona; castigo/chip
mandam, bonus do <30 continuam, CD/defesa/
cruzado/super leem o nivel, plano
interrompido ao entrar/mudar, attract
espelha, treino/desafios/PvP nao sorteiam.
De quebra a linha AMEACA do COMANDOS estava
sem aspa de fechamento (nao compilava).
Parse + prova no backup + simulacao
antes/depois. Sem Java/Kotlin local: nao e
o APK."""
import pathlib
import random

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
ANTES = (RAIZ / 'tools/'
         'MainActivity-antes-v140-cpu-guarda'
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


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)
confere('README 0.142.0 no topo (pino v142)',
        README.startswith('# Aquela Galera') and
        '> **0.154.0 (3 SLOTS DE SAVE' in
        README[:400])

# --- lacuna provada no backup ---
confere('bug backup: 0.139.0 sem nivel',
        'VERSAO_JOGO = "0.139.0"' in ANTES and
        'cpuGuardaNivel' not in ANTES and
        'cpuGuardaAjustaPlano' not in ANTES)
decisao_antes = corpo(ANTES, 'if (cpuT <= 0f) {',
                      'j2.andando = 0')
confere('bug backup: so penhasco <30 no plano',
        'j1.guarda < 30f && dist <= 220f'
        in decisao_antes and
        'guarda < 65' not in decisao_antes and
        'guarda < 50' not in decisao_antes and
        'guarda < 35' not in decisao_antes)
confere('bug backup: AMEACA sem aspa final',
        'ameace de verdade!,\n' in ANTES and
        'coragem dela!",\n' in KT)  # pino v148: linha nova, aspa fechada
super_ = corpo(KT, 'private fun golpeSuper',
               'private fun atacar')
confere('super canonico igual ao backup',
        super_ == corpo(ANTES,
                        'private fun golpeSuper',
                        'private fun atacar'))
# dreno/regen/quebra da guarda intactos
for trecho in ['alvo.guarda = 55f',
               'alvo.guardaQuebradaT = 1.15f']:
    confere(f'guarda intacta: {trecho}',
            trecho in KT and trecho in ANTES)

# --- implementacao ---
helper = corpo(KT, 'private fun cpuGuardaNivel(',
               'private fun tipoCastigo')
for trecho in ['l.vida <= 0f ||',
               'l.guardaQuebradaT > 0f) return 0',
               'l.guarda < 35f -> 3',
               'l.guarda < 50f -> 2',
               'l.guarda < 65f -> 1',
               'cpuGuardaNivel(alvo) * 10 +',
               'if (dele == 0 && dela == 0) return acao',
               'if (tipoCastigo(alvo) != 0) return acao',
               'cpuRelogioFechamento(alvo)) return acao',
               '0 -> 0.30f; 2 -> 0.80f; else -> 0.55f',
               '1 -> chance *= 0.65f',
               '2 -> chance *= 0.85f',
               'cpuRelogioRegime(cpu, alvo) < 0',
               'chance *= 0.5f',
               'if (dele >= dela) {',
               'cpu.def.nome == "MUSHI" &&',
               'acao in listOf(4, 9, 12)',
               'listOf("NUSCAS", "ALEX", "PIU",',
               'cpu.def.nome != "MUSHI" &&',
               '0.04f * dele *',
               'acao == 5 || acao == 0',
               'acao == 10 -> 8',
               'acao == 1 && dist > 200f -> 8',
               'alvo.hitstun > 0f ||',
               'alvo.blockstun > 0f) return acao',
               'cpu.def.nome == "BATUTA" &&',
               'acao in listOf(2, 3, 4, 7, 9, 12) -> 5',
               'acao == 6 || acao == 11 -> 5',
               'if (dist > 320f) 1 else 5',
               'if (castigo) return 0f',
               '0.02f * cpuGuardaNivel(alvo) *']:
    confere(f'helper: {trecho[:44]}', trecho in helper)

# cadeia: canto -> ameaca -> tontura -> recurso
# -> placar -> guarda -> relogio
cadeia = corpo(KT, 'cpuAcao = cpuCantoAjustaPlano',
               'j2.andando = 0')
pos = [cadeia.find(x) for x in
       ['cpuAmeacaAjustaPlano',
        'cpuTonturaAjustaPlano',
        'cpuRecursoAjustaPlano',
        'cpuPlacarAjustaPlano',
        'cpuGuardaAjustaPlano',
        'cpuRelogioAjustaPlano']]
confere('cadeia ...<placar<guarda<relogio',
        all(p >= 0 for p in pos) and
        pos == sorted(pos), str(pos))
cadeia_a = corpo(
    KT, 'attractCpuAcao = cpuCantoAjustaPlano',
    'j1.andando = 0')
pos_a = [cadeia_a.find(x) for x in
         ['cpuAmeacaAjustaPlano',
          'cpuTonturaAjustaPlano',
          'cpuRecursoAjustaPlano',
          'cpuPlacarAjustaPlano',
          'cpuGuardaAjustaPlano',
          'cpuRelogioAjustaPlano']]
confere('attract espelha a cadeia',
        all(p >= 0 for p in pos_a) and
        pos_a == sorted(pos_a), str(pos_a))

for trecho in ['val guardaCpu = cpuGuardaLeitura(j2, j1)',
               'cpuGuardaLeitura(j1, j2)',
               'chanceSuper += cpuGuardaDeltaSuper(',
               'chanceSuperA += cpuGuardaDeltaSuper(',
               'cpuGuardaAtual = 0',
               'attractGuardaAtual = 0',
               '0.03f * cpuGuardaNivel(j1) *',
               '0.03f *\n                        cpuGuardaNivel(j2) *',
               '0.02f * cpuGuardaNivel(j2) *',
               '0.15f * cpuGuardaNivel(j2) *',
               'GUARDA NA BARRA: a CPU lê o medidor']:
    confere(f'ligacao: {trecho[:44]}', trecho in KT)
confere('bonus antigos do <30 continuam',
        'j1.guarda < 30f && dist <= 220f' in KT and
        'val guardaBaixaCpu = j2.guarda < 30f' in KT and
        'if (j2.guarda < 30f) 0.20f else 0f' in KT)
confere('super canonico 70 intacto',
        'j2.energia >= 70f' in KT and
        'chanceSuper > 0.55f' in KT and
        'min(0.65f, max(0.03f,' in KT)


# --- fronteiras do nivel (espelho da regra) ---
def nivel(guarda, vida=50, quebrada=False):
    if vida <= 0 or quebrada:
        return 0
    if guarda < 35:
        return 3
    if guarda < 50:
        return 2
    if guarda < 65:
        return 1
    return 0


confere('fronteiras 65/50/35',
        nivel(100) == 0 and nivel(65) == 0 and
        nivel(64.9) == 1 and nivel(50) == 1 and
        nivel(49.9) == 2 and nivel(35) == 2 and
        nivel(34.9) == 3 and nivel(31) == 3 and
        nivel(29) == 3 and nivel(0) == 3)
confere('quebrada/morto = 0 (castigo manda)',
        nivel(10, quebrada=True) == 0 and
        nivel(10, vida=0) == 0)

# --- simulacao antes/depois (pareada) ---
# antes: guarda 100/60/45/31 decidia igual (so
# o <30 mudava); depois chance dificil 0,80
# com nivel 1 x0,65 e nivel 2 x0,85
perto = [2, 2, 3, 5, 0, 6, 7, 10, 10, 9]
longe = [8, 8, 11, 11, 1, 4, 9]
casos = [
    ('solta perto g60', perto, (5, 0, 10),
     0.80 * 0.65, 2, (160, 73)),
    ('solta perto g45', perto, (5, 0, 10),
     0.80 * 0.85, 2, (160, 50)),
    ('solta perto g31', perto, (5, 0, 10),
     0.80, 2, (160, 24)),
    ('anda longe g60', longe, (1,),
     0.80 * 0.65, 8, (55, 23)),
    ('anda longe g45', longe, (1,),
     0.80 * 0.85, 8, (55, 11)),
    ('anda longe g31', longe, (1,),
     0.80, 8, (55, 5)),
    ('risco proprio g60', perto, (2, 3, 6, 7, 9),
     0.80 * 0.65, 5, (240, 124)),
    ('risco proprio g45', perto, (2, 3, 6, 7, 9),
     0.80 * 0.85, 5, (240, 81)),
    ('risco proprio g31', perto, (2, 3, 6, 7, 9),
     0.80, 5, (240, 51)),
]
for nome, lista, ruins, chance, troca, esp in casos:
    random.seed(140)
    draws = [random.choice(lista) for _ in range(400)]
    antes = sum(1 for a in draws if a in ruins)
    depois = 0
    for a in draws:
        b = a
        if random.random() < chance and a in ruins:
            b = troca
        depois += 1 if b in ruins else 0
    confere(f'simulacao {nome}',
            (antes, depois) == esp,
            f'{antes}->{depois}/400')

# super dificil: base 0,20 + 0,02/nivel
for nome, p, esp in [('super g60', 0.22, (75, 82)),
                     ('super g45', 0.24, (75, 87)),
                     ('super g31', 0.26, (75, 95))]:
    random.seed(140)
    antes = sum(1 for _ in range(400)
                if random.random() < 0.20)
    random.seed(140)
    depois = sum(1 for _ in range(400)
                 if random.random() < p)
    confere(f'simulacao {nome}',
            (antes, depois) == esp,
            f'{antes}->{depois}/400')

# cruzado dificil: 0,35 x (1-0,15/nivel proprio)
for nome, p, esp in [
        ('cruzado g60', 0.35 * 0.85, (132, 113)),
        ('cruzado g45', 0.35 * 0.70, (132, 91)),
        ('cruzado g31', 0.35 * 0.55, (132, 72))]:
    random.seed(140)
    antes = sum(1 for _ in range(400)
                if random.random() < 0.35)
    random.seed(140)
    depois = sum(1 for _ in range(400)
                 if random.random() < p)
    confere(f'simulacao {nome}',
            (antes, depois) == esp,
            f'{antes}->{depois}/400')

print(f'\n{total - len(falhas)}/{total} OK')
raise SystemExit(1 if falhas else 0)
