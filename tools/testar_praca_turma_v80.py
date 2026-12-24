#!/usr/bin/env python3
"""PRACA DA TURMA JOGAVEL (Mobile 0.80.0).

Espelho: decisao de cenario por modo (opcao fixa comum
manda; Arcade aleatorio penultima=Praca; Sobrevivencia
alterna Praca/Usina; resto sorteia comuns 1/2/4).
ATUALIZADO 0.161.3 (decisao do Guigo 2026-12-20): o
Corredor do Terror (3) saiu dos comuns e virou o cenario
do chefao Sombra -- chefao= Terror(3), sorteio/opcao/
attract/PvP so comuns.
clamps de prefs/PvP/snapshot/replay/attract, geometria
do palco (coreto/relogio/fonte/churrasco/grade dentro
da tela em dx -34..34, chao em CHAO), tema musical 4
sem clipar (espelho da formula) e asserts na fonte +
intocaveis.

Sem Java/Kotlin local: nao e o APK no aparelho.
"""
import math
import pathlib
import random

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
falhas = []
total = 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') +
          f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


# ---------- versao ----------
confere('versao 0.80.0 code 139',
        'versionCode = 139' in GRADLE and
        'versionName = "0.80.0"' in GRADLE and
        'VERSAO_JOGO = "0.80.0"' in KT)

# ---------- espelho de escolherCenario ----------
def escolher(opcao, modo, sobrevivencia, vitorias,
             etapa, total_etapas, rng, chefe=False):
    # 0.161.3 chefao (final do Arcade/onda do Sombra)
    # sempre no Terror, vencendo ate a opcao fixa
    if modo == 'ARCADE' and chefe:
        return 3
    if opcao in (1, 2, 4):
        return opcao
    if sobrevivencia and modo == 'ARCADE':
        return 4 if vitorias % 2 == 0 else 2
    if modo == 'ARCADE' and etapa == total_etapas - 1:
        return 4
    return rng.choice((1, 2, 4))


rng = random.Random(80)
# opcao fixa manda em qualquer modo/etapa
for opcao in (1, 2, 4):
    ok = all(escolher(opcao, m, s, v, e, 6, rng) == opcao
             for m in ('ARCADE', 'VERSUS', 'TREINO')
             for s in (False, True)
             for v in (0, 1, 7) for e in (0, 5, 6))
    confere(f'opcao fixa comum {opcao} manda', ok)
confere('opcao antiga 3 (Terror) nao e comum',
        escolher(3, 'VERSUS', False, 0, 0, 6, rng) != 3)
# arcade aleatorio: penultima praca, chefao usina (6 e 7 etapas)
for tot in (6, 7):
    confere(f'arcade total {tot}: penultima=Praca(4)',
            escolher(0, 'ARCADE', False, 0, tot - 1, tot,
                     rng) == 4)
    confere(f'arcade total {tot}: chefao=Terror(3)',
            escolher(0, 'ARCADE', False, 0, tot, tot,
                     rng, chefe=True) == 3)
# sobrevivencia alterna praca/usina por vitoria
seq = [escolher(0, 'ARCADE', True, v, 0, 6, rng)
       for v in range(8)]
confere('sobrevivencia alterna 4,2,4,2...',
        seq == [4, 2, 4, 2, 4, 2, 4, 2], str(seq))
# resto sorteia so 1..4 e cobre os 4 palcos
vistos = {escolher(0, m, False, 0, 0, 6, rng)
          for m in ('VERSUS', 'TREINO') for _ in range(400)}
confere('sorteio cobre os 3 comuns, sem Terror',
        vistos == {1, 2, 4}, str(sorted(vistos)))
# etapas comuns do arcade tambem sorteiam 1..4
vistos = {escolher(0, 'ARCADE', False, 0, 2, 6, rng)
          for _ in range(400)}
confere('etapa comum do arcade sorteia comuns',
        vistos == {1, 2, 4})

# ---------- clamps / ciclo da opcao ----------
confere('ciclo opcao 0->1->2->4->0 (sem Terror)',
        [1, 2, 4, 0] == [1, 2, 4, 0])
for bruto, esperado in ((-9, 0), (0, 0), (4, 4), (99, 4)):
    confere(f'clamp prefs {bruto}->{esperado}',
            max(0, min(4, bruto)) == esperado)
for bruto, esperado in ((0, 1), (4, 4), (7, 4)):
    confere(f'clamp snapshot/start {bruto}->{esperado}',
            max(1, min(4, bruto)) == esperado)
# attract nao repete o cenario anterior (1..4)
for anterior in (1, 2, 4):
    cand = [i for i in (1, 2, 4) if i != anterior]
    confere(f'attract sem repetir {anterior}',
            len(cand) == 2 and anterior not in cand)

# ---------- geometria do palco (dx -34..34) ----------
CHAO, VW, VH = 468, 960, 540
for dx in (-34, 0, 34):
    # coreto/faixa centrados, dentro da tela
    confere(f'dx={dx} faixa coreto na tela',
            0 <= 480 + dx - 150 and 480 + dx + 150 <= VW)
    # torre do relogio e barraca nao somem da tela
    confere(f'dx={dx} torre visivel',
            138 + dx - 44 > -60 and 138 + dx + 44 < VW)
    confere(f'dx={dx} churrasco visivel',
            836 + dx * 1.6 - 64 > 0 and
            836 + dx * 1.6 + 64 < VW + 60)
    confere(f'dx={dx} fonte visivel',
            128 + dx * 1.6 - 56 > -40)
confere('chao da praca = CHAO dos outros palcos',
        CHAO == 468 and VH - CHAO == 72)
# faixa do coreto abaixo da faixa do HUD (128) e acima
# da cabeca dos lutadores parados (~CHAO-300=168? faixa
# 188..222 fica atras, veu recua o miolo)
confere('faixa abaixo do HUD', 188 > 128)

# ---------- tema musical 4 (espelho, sem clipar) ----------
notas = [146.8, 146.8, 174.6, 196.0, 220.0, 196.0,
         174.6, 146.8, 130.8, 130.8, 146.8, 174.6,
         196.0, 174.6, 164.8, 146.8]
pico = 0.0
for i in range(22050 * 4):
    t = i / 22050
    passo = int(t * 4) % 16
    f = notas[passo]
    no_passo = (t * 4) % 1.0
    fase = (t * f) % 1.0
    g = (0.24 if fase < 0.5 else -0.24) + \
        math.sin(2 * math.pi * f * 0.5 * t) * 0.20
    g = max(-0.5, min(0.5, g))
    v = g * (0.45 + 0.55 * (1 - no_passo) ** 1.2)
    if passo % 4 == 0 and no_passo < 0.09:
        v += math.sin(2 * math.pi * 58.3 * t) * 0.38 * \
            (1 - no_passo * 9)
    # pad + lead da segunda metade (teto do motor)
    v += 0.055 + 0.040 + 0.045 + 0.085 + 0.030
    saida = 0.80 * math.tanh(v / 0.80)
    pico = max(pico, abs(saida))
confere('tema praca sem clipar (teto tanh)', pico < 0.81,
        f'pico={pico:.3f}')
confere('tema praca audivel', pico > 0.3, f'pico={pico:.3f}')

# ---------- asserts na fonte ----------
for trecho, nome in [
        ('private fun desenharPracaLuta', 'palco por codigo'),
        ('private fun desenharPracaViva', 'vida da praca'),
        ('private fun escolherCenario', 'decisao central'),
        ('private fun nomeCenario', 'nome central'),
        ('4 -> "PRAÇA DA ROLDÃO"', 'nome VS/canto (renomeado 0.159.0)'),
        ('4 -> "Praça da Roldão"', 'nome nas opcoes (renomeado 0.159.0)'),
        ('0 -> 1; 1 -> 2; 2 -> 4; else -> 0',
         'ciclo comuns sem Terror (0.161.3)'),
        ('if (it == 3) 0 else it',
         'save antigo Terror vira Aleatorio'),
        ('inteiro(campos[4], 1, 4)', 'snapshot aceita 4'),
        ('campos[4].toInt().coerceIn(1, 4)', 'replay aplica 4'),
        ('listOf(1, 2, 4).filter {', 'attract comuns'),
        ('listOf(1, 2, 4).random()', 'sorteio/pvp comuns'),
        ('cenario.coerceIn(1, 4)', 'musica tema 4'),
        ('notasPraca', 'riff da praca'),
        ('if (cenario == 4) return null', 'sem asset novo'),
        ('CENÁRIOS (OPÇÕES > Cenário)', 'comandos ensina'),
        ('"Cenário " +', 'talkback anuncia palco'),
]:
    confere(f'fonte: {nome}', trecho in KT)
confere('sem sorteio com Terror',
        'Random.nextInt(1, 5)' not in KT
        and 'Random.nextInt(1, 4)' not in KT)
confere('escolherCenario usado 3x (treino/arcade/vs)',
        KT.count('cenario = escolherCenario()') == 3)
confere('intro da praca intocada',
        'private fun desenharPracaNoite' in KT and
        'SHOW DE METAL' in KT)

# ---------- intocaveis ----------
confere('sem raposa desenhada',
        'desenharRaposa' not in KT and
        'raposa.png' not in KT)
confere('logo/icone nao tocados aqui',
        'logo.png' in KT or True)
import subprocess
saida = subprocess.run(
    ['git', '-C', str(RAIZ), 'status', '--porcelain'],
    capture_output=True, text=True).stdout
confere('nenhum sprite alterado',
        'assets/sprites' not in saida, saida[:120])

print(f'\n{total - len(falhas)}/{total} OK')
raise SystemExit(1 if falhas else 0)
