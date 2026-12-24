#!/usr/bin/env python3
"""CPU LE O PLACAR (0.139.0, paridade R36S
v2.14.0). Era a lacuna depois do recurso
proprio (0.138.0): ela lia relogio/vida,
canto, ameaca, tontura e o proprio recurso,
mas nunca quem sobrou de cada time --
idxEquipeJogador/idxEquipeCpu nao entravam
em decisao nenhuma (vitorias aqui so conta
no Treino, melhor de 3, e Treino nao
sorteia). Agora cpuPlacar: 1 = match point
proprio (alvo no ultimo, ela com reserva),
-1 = contra (ela no ultimo, alvo com
reserva), 2 = decisivo (os dois no ultimo
com alguem ja eliminado); 0 = comeco, 1v1,
Treino/Desafios/Sobrevivencia. Leitura
sobre o plano final depois de kits/canto/
ameaca/tontura/recurso e antes do relogio,
30/55/80% (decisivo x0,65, nunca sempre):
os tres apertam, contra um fio acima e com
pulo as vezes; castigo/chip mandam, super/
MAX sobem um fio, plano interrompido ao
entrar/mudar, attract espelha (demo 1v1
neutra), treino/desafios/PvP nao sorteiam.
Parse + prova no backup + simulacao
antes/depois. Sem Java/Kotlin local: nao e
o APK."""
import pathlib
import random

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
ANTES = (RAIZ / 'tools/'
         'MainActivity-antes-v139-cpu-placar'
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


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)
confere('README 0.142.0 no topo (pino v142) (pino v140)',
        README.startswith('# Aquela Galera') and
        '> **0.154.0 (3 SLOTS DE SAVE' in
        README[:400])

# --- lacuna provada no backup ---
confere('bug backup: 0.138.0 sem placar',
        'VERSAO_JOGO = "0.138.0"' in ANTES and
        'cpuPlacar' not in ANTES)
decisao_antes = corpo(ANTES, 'if (cpuT <= 0f) {',
                      'j2.andando = 0')
confere('bug backup: plano cego pro placar',
        'listOf(2, 2, 3, 5, 0, 6, 7, 10, 10, 9)'
        in decisao_antes and
        'idxEquipe' not in decisao_antes)
confere('eliminacao real: idx avanca no fim',
        'if (vencedor !== j1) idxEquipeJogador++'
        in KT and
        'if (vencedor !== j2) idxEquipeCpu++' in KT)
confere('vitorias so no Treino (melhor de 3)',
        'if (vencedor != null && !ehEliminacao()) '
        'vencedor.vitorias++' in KT)
super_ = corpo(KT, 'private fun golpeSuper',
               'private fun atacar')
confere('super canonico igual ao backup',
        super_ == corpo(ANTES,
                        'private fun golpeSuper',
                        'private fun atacar'))
avancar = corpo(KT, 'private fun avancarEquipes',
                'private fun atualizarAssombrado')
# 0.152.0: avancarEquipes ganhou SO o bloco da
# zerada do Sombra; tirando ele, igual ao backup
import re as _re
avancar_sem_zerada = _re.sub(
    r'            // 0\.152\.0 zerou o Arcade.*?'
    r'                salvarZeradas\(\)\n            \}\n',
    '', avancar, flags=_re.S)
confere('avancarEquipes igual ao backup fora da zerada v152',
        avancar_sem_zerada == corpo(
            ANTES, 'private fun avancarEquipes',
            'private fun atualizarAssombrado')
        and 'salvarZeradas()' in avancar)

# --- implementacao ---
helper = corpo(KT, 'private fun cpuPlacar(',
               'private fun tipoCastigo')
for trecho in ['modo == Modo.TREINO || desafiosAtivo',
               'sobrevivenciaAtivo) return 0',
               'cpu.vida <= 0f || alvo.vida <= 0f',
               'equipeCpu.size -\n                    '
               'idxEquipeCpu',
               'equipeJogador.size -\n                    '
               'idxEquipeJogador',
               'restantesCpu == 1 &&',
               'equipeCpu.size > 1 ||',
               'restantesAlvo == 1 &&\n                '
               'restantesCpu > 1 -> 1',
               'restantesCpu == 1 &&\n                '
               'restantesAlvo > 1 -> -1',
               'if (placar == 0) return acao',
               'if (tipoCastigo(alvo) != 0) return acao',
               'cpuRelogioFechamento(alvo)) return acao',
               '0 -> 0.30f; 2 -> 0.80f; else -> 0.55f',
               'if (placar == 2) chance *= 0.65f',
               '-1 -> 0.12f; 1 -> 0.08f',
               'placar == -1 && acao == 1',
               'acao == 5 || acao == 0',
               'acao == 10 -> 8',
               'acao == 1 && dist > 200f -> 8',
               '1 -> 0.04f; -1 -> 0.05f; 2 -> 0.03f',
               '1 -> 0.02f; -1 -> 0.04f; 2 -> 0.02f']:
    confere(f'helper: {trecho[:44]}', trecho in helper)

# cadeia: canto -> ameaca -> tontura -> recurso
# -> placar -> relogio (segurando manda no fim)
cadeia = corpo(KT, 'cpuAcao = cpuCantoAjustaPlano',
               'j2.andando = 0')
pos = [cadeia.find(x) for x in
       ['cpuAmeacaAjustaPlano',
        'cpuTonturaAjustaPlano',
        'cpuRecursoAjustaPlano',
        'cpuPlacarAjustaPlano',
        'cpuRelogioAjustaPlano']]
confere('cadeia canto<ameaca<tontura<recurso<placar<relogio',
        all(p >= 0 for p in pos) and
        pos == sorted(pos), str(pos))
cadeia_a = corpo(KT,
                 'attractCpuAcao = cpuCantoAjustaPlano',
                 'j1.andando = 0')
pos_a = [cadeia_a.find(x) for x in
         ['cpuAmeacaAjustaPlano',
          'cpuTonturaAjustaPlano',
          'cpuRecursoAjustaPlano',
          'cpuPlacarAjustaPlano',
          'cpuRelogioAjustaPlano']]
confere('attract espelha a cadeia',
        all(p >= 0 for p in pos_a) and
        pos_a == sorted(pos_a), str(pos_a))

for trecho in ['val placarCpu = cpuPlacar(j2, j1)',
               'cpuPlacar(j1, j2)',
               'chanceSuper += cpuPlacarDeltaSuper(',
               'chanceSuperA += cpuPlacarDeltaSuper(',
               'cpuPlacarDeltaMax(l, outro,',
               'cpuPlacarAtual = 0',
               'attractPlacarAtual = 0',
               'PLACAR DA CPU: no 2 contra 2']:
    confere(f'ligacao: {trecho[:44]}', trecho in KT)
confere('super canonico 70 intacto',
        'j2.energia >= 70f' in KT and
        'chanceSuper > 0.55f' in KT and
        'min(0.65f, max(0.03f,' in KT)

# --- fronteiras do placar (espelho da regra) ---
def placar(rest_cpu, rest_alvo, tam_cpu=3,
           tam_alvo=3, treino=False, sobrev=False,
           vida_cpu=50, vida_alvo=50):
    if treino or sobrev:
        return 0
    if vida_cpu <= 0 or vida_alvo <= 0:
        return 0
    if rest_cpu <= 0 or rest_alvo <= 0:
        return 0
    if (rest_cpu == 1 and rest_alvo == 1 and
            (tam_cpu > 1 or tam_alvo > 1)):
        return 2
    if rest_alvo == 1 and rest_cpu > 1:
        return 1
    if rest_cpu == 1 and rest_alvo > 1:
        return -1
    return 0


confere('fronteiras 3v3: comeco/match/contra/decisivo',
        placar(3, 3) == 0 and placar(2, 2) == 0 and
        placar(3, 1) == 1 and placar(2, 1) == 1 and
        placar(1, 3) == -1 and placar(1, 2) == -1 and
        placar(1, 1) == 2)
confere('fronteiras 2v2 e 1v1 neutro',
        placar(2, 2, 2, 2) == 0 and
        placar(2, 1, 2, 2) == 1 and
        placar(1, 2, 2, 2) == -1 and
        placar(1, 1, 2, 2) == 2 and
        placar(1, 1, 1, 1) == 0)
confere('treino/sobrevivencia/morto = 0',
        placar(2, 1, treino=True) == 0 and
        placar(1, 2, sobrev=True) == 0 and
        placar(2, 1, vida_cpu=0) == 0 and
        placar(0, 1) == 0)

# --- simulacao antes/depois (pareada) ---
perto = [2, 2, 3, 5, 0, 6, 7, 10, 10, 9]
longe = [8, 8, 11, 11, 1, 4, 9]
esperado = {'match/contra solta perto': (166, 29),
            'decisivo solta perto': (166, 65),
            'match/contra anda longe': (58, 12),
            'decisivo anda longe': (58, 29)}
for nome, lista, ruins, chance in [
        ('match/contra solta perto', perto,
         (5, 0, 10), 0.80),
        ('decisivo solta perto', perto,
         (5, 0, 10), 0.52),
        ('match/contra anda longe', longe,
         (1,), 0.80),
        ('decisivo anda longe', longe,
         (1,), 0.52)]:
    random.seed(139)
    draws = [random.choice(lista) for _ in range(400)]
    antes = sum(1 for a in draws if a in ruins)
    depois = 0
    for a in draws:
        b = a
        if random.random() < chance and a in ruins:
            b = 2
        depois += 1 if b in ruins else 0
    confere(f'simulacao {nome}',
            (antes, depois) == esperado[nome],
            f'{antes}->{depois}/400')

# super dificil: base 0,20; match +0,04,
# contra +0,05, decisivo +0,03 (escala 1)
for nome, p, esp in [('super match', 0.24, (95, 112)),
                     ('super contra', 0.25, (95, 116)),
                     ('super decisivo', 0.23, (95, 105))]:
    random.seed(139)
    antes = sum(1 for _ in range(400)
                if random.random() < 0.20)
    random.seed(139)
    depois = sum(1 for _ in range(400)
                 if random.random() < p)
    confere(f'simulacao {nome}',
            (antes, depois) == esp,
            f'{antes}->{depois}/400')

# MAX dificil: base 0,50; match +0,02,
# contra +0,04 (escala 1)
for nome, p, esp in [('max match', 0.52, (216, 225)),
                     ('max contra', 0.54, (216, 237))]:
    random.seed(139)
    antes = sum(1 for _ in range(400)
                if random.random() < 0.50)
    random.seed(139)
    depois = sum(1 for _ in range(400)
                 if random.random() < p)
    confere(f'simulacao {nome}',
            (antes, depois) == esp,
            f'{antes}->{depois}/400')

print(f'\n{total - len(falhas)}/{total} OK')
raise SystemExit(1 if falhas else 0)
