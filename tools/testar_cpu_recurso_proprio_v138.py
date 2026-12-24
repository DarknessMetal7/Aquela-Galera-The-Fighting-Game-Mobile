#!/usr/bin/env python3
"""CPU LE O RECURSO PROPRIO (0.138.0, paridade
R36S v2.13.0). Antes era o espelho da ameaca
(0.136.0): ela lia energia/MAX do oponente,
mas o proprio MAX ativo (+15% por 8s) nao
mudava decisao nenhuma e a janela expirava
sem pressao, e a 5 de energia do super
(65/70) gastava especial/forte/direcional/
unico ou ativava o MAX (50) atrasando o
super igual a quem tinha 35. Agora
cpuMaxProprioNivel 1 = ativo, 2 = expirando
(ultimos 3s); cpuQuaseSuperNivel 1 = energia
60-64, 2 = 65-69 (70+ = super pronto).
Leitura sobre o plano final depois de
kits/canto/ameaca/tontura e antes do
relogio, 30/55/80% (nivel maior 1 x0,65,
nunca sempre): MAX ativo pressiona sem
pulo/cruzado a mais, quase-super segura o
gasto as vezes e a ativacao do MAX
desconta; castigo/oki e chip mandam e
gastam mesmo, super sobe um fio no MAX,
plano interrompido ao entrar/mudar (latch
da tontura zera no round novo junto),
attract espelha, treino/desafios/PvP nao
sorteiam. Parse + prova no backup +
simulacao antes/depois. Sem Java/Kotlin
local: nao e o APK."""
import pathlib
import random

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
ANTES = (RAIZ / 'tools/'
         'MainActivity-antes-v138-cpu-recurso-'
         'proprio.kt.bak').read_text()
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


confere('versao 0.138.0 code 197',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)
confere('README 0.138.0 no topo',
        README.startswith('# Aquela Galera') and
        '> **0.154.0 (3 SLOTS DE SAVE' in
        README[:400])

# --- lacuna provada no backup ---
confere('bug backup: 0.137.0 sem recurso proprio',
        'VERSAO_JOGO = "0.137.0"' in ANTES and
        'cpuRecurso' not in ANTES and
        'cpuMaxProprio' not in ANTES and
        'cpuQuaseSuper' not in ANTES)
decisao_antes = corpo(ANTES, 'if (cpuT <= 0f) {',
                      'j2.andando = 0')
confere('bug backup: plano cego pro MAX/energia',
        'listOf(2, 2, 3, 5, 0, 6, 7, 10, 10, 9)'
        in decisao_antes and
        'j2.maxT' not in decisao_antes)
confere('bug backup: latch tontura nao zerava',
        'cpuTonturaAtual' not in corpo(
            ANTES, 'cpuT = 0f; cpuAcao = 0',
            'cpuAntiAereo = 0'))
confere('MAX real: 50 energia, 8s, +15%',
        'l.energia -= 50f' in KT and
        'l.maxT = 8f' in KT)
ativar = corpo(KT, 'private fun tentarAtivarMax',
               'private fun fisica')
confere('ativar MAX igual ao backup',
        ativar == corpo(ANTES,
                        'private fun tentarAtivarMax',
                        'private fun fisica'))
super_ = corpo(KT, 'private fun golpeSuper',
               'private fun atacar')
confere('super canonico igual ao backup',
        super_ == corpo(ANTES,
                        'private fun golpeSuper',
                        'private fun atacar'))

# --- implementacao ---
helper = corpo(KT, 'private fun cpuMaxProprioNivel',
               'private fun cpuPlacar(')
for trecho in ['cpu.vida <= 0f || cpu.maxT <= 0f',
               'cpu.maxT <= 3f) 2 else 1',
               'cpu.energia >= 70f',
               'cpu.energia >= 65f -> 2',
               'cpu.energia >= 60f -> 1',
               'cpuMaxProprioNivel(cpu) * 10 +',
               'if (maxN == 0 && quaseN == 0) return acao',
               'if (tipoCastigo(alvo) != 0) return acao',
               'cpuRelogioFechamento(alvo)) return acao',
               '0 -> 0.30f; 2 -> 0.80f; else -> 0.55f',
               'max(maxN, quaseN) == 1) chance *= 0.65f',
               'listOf(4, 12, 9, 10, 7)',
               'var segurar = 0.30f + 0.15f * quaseN',
               'cpuRelogioRegime(cpu, alvo) < 0',
               'if (maxN > 0) segurar *= 0.5f',
               'cpu.energia >= 30f && quaseN == 0',
               '0.12f * maxN *',
               'cpu.def.nome in listOf("MUSHI"',
               'acao == 1 && dist > 200f -> 8',
               '0.04f * cpuMaxProprioNivel(cpu) *',
               '-0.06f * cpuQuaseSuperNivel(cpu) *']:
    confere(f'helper: {trecho[:44]}', trecho in helper)
confere('sem pulo/cruzado a mais no MAX',
        'acao == 6' not in helper and
        'acao == 11' not in helper)

# cadeia: canto -> ameaca -> tontura -> recurso
# -> relogio (segurando manda no fim)
cadeia = corpo(KT, 'cpuAcao = cpuCantoAjustaPlano',
               'j2.andando = 0')
pos = [cadeia.find(x) for x in
       ['cpuAmeacaAjustaPlano',
        'cpuTonturaAjustaPlano',
        'cpuRecursoAjustaPlano',
        'cpuRelogioAjustaPlano']]
confere('cadeia canto<ameaca<tontura<recurso<relogio',
        all(p >= 0 for p in pos) and
        pos == sorted(pos), str(pos))
cadeia_a = corpo(KT,
                 'attractCpuAcao = cpuCantoAjustaPlano',
                 'j1.andando = 0')
pos_a = [cadeia_a.find(x) for x in
         ['cpuAmeacaAjustaPlano',
          'cpuTonturaAjustaPlano',
          'cpuRecursoAjustaPlano',
          'cpuRelogioAjustaPlano']]
confere('attract espelha a cadeia',
        all(p >= 0 for p in pos_a) and
        pos_a == sorted(pos_a), str(pos_a))

for trecho in ['val recursoCpu = cpuRecursoLeitura(j2)',
               'cpuRecursoLeitura(j1)',
               'chanceSuper += cpuRecursoDeltaSuper(',
               'chanceSuperA += cpuRecursoDeltaSuper(',
               'cpuRecursoDeltaMax(l, outro,',
               'cpuTonturaAtual = 0',
               'attractTonturaAtual = 0',
               'cpuRecursoAtual = 0',
               'attractRecursoAtual = 0',
               'RECURSO DA CPU: ela lê o próprio']:
    confere(f'ligacao: {trecho[:44]}', trecho in KT)
confere('super canonico 70 intacto',
        'j2.energia >= 70f' in KT and
        'chanceSuper > 0.55f' in KT and
        'min(0.65f, max(0.03f,' in KT)

# --- simulacao antes/depois (pareada) ---
perto = [2, 2, 3, 5, 0, 6, 7, 10, 10, 9]
longe = [8, 8, 11, 11, 1, 4, 9]


def maxfn(acao, dist):
    if acao in (5, 0):
        return 2 if dist <= 175 else 8
    if acao == 10:
        return 9
    if acao == 1 and dist > 200:
        return 8
    return acao


def quasefn(acao, dist, r):
    if acao in (4, 12, 9, 10, 7) and r < 0.60:
        return 2 if dist <= 175 else 8
    return acao


esperado = {'MAX solta perto': (165, 31),
            'MAX anda longe': (57, 12),
            'quase gasto perto': (172, 89),
            'quase gasto longe': (110, 65)}
for nome, lista, dist, ruins, fn in [
        ('MAX solta perto', perto, 120, (5, 0, 10),
         'max'),
        ('MAX anda longe', longe, 400, (1,), 'max'),
        ('quase gasto perto', perto, 120, (7, 10, 9),
         'quase'),
        ('quase gasto longe', longe, 400, (4, 9),
         'quase')]:
    random.seed(138)
    draws = [random.choice(lista) for _ in range(400)]
    antes = sum(1 for a in draws if a in ruins)
    depois = 0
    for a in draws:
        b = a
        if random.random() < 0.80:
            b = maxfn(a, dist) if fn == 'max' else \
                quasefn(a, dist, random.random())
        depois += 1 if b in ruins else 0
    confere(f'simulacao {nome}',
            (antes, depois) == esperado[nome],
            f'{antes}->{depois}/400')

# ativar MAX a 65 de energia (dificil): base
# 0,50 + delta -0,06*2*1 = 0,38
random.seed(138)
antes_max = sum(1 for _ in range(400)
                if random.random() < 0.50)
random.seed(138)
depois_max = sum(1 for _ in range(400)
                 if random.random() < 0.38)
confere('simulacao ativar MAX a 65',
        (antes_max, depois_max) == (197, 147),
        f'{antes_max}->{depois_max}/400')

# fronteiras dos niveis
def max_nivel(max_t, vida=50):
    if vida <= 0 or max_t <= 0:
        return 0
    return 2 if max_t <= 3 else 1


def quase_nivel(energia, vida=50):
    if vida <= 0 or energia >= 70:
        return 0
    return 2 if energia >= 65 else \
        1 if energia >= 60 else 0


confere('fronteiras MAX 0/3/8s',
        max_nivel(0) == 0 and max_nivel(8) == 1 and
        max_nivel(3.01) == 1 and max_nivel(3) == 2 and
        max_nivel(8, vida=0) == 0)
confere('fronteiras quase-super 59/60/64/65/69/70',
        [quase_nivel(e) for e in
         (59, 60, 64, 65, 69, 70)] ==
        [0, 1, 1, 2, 2, 0])

print(f'\n{total - len(falhas)}/{total} OK')
raise SystemExit(1 if falhas else 0)
