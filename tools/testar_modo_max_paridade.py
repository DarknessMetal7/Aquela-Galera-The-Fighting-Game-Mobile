#!/usr/bin/env python3
"""Auditoria do MODO MAX (estilo KOF) em paridade:
Mobile 0.46.0/code105, vigente na 0.48.0/code107
(mesma especificacao combinada pro
3DS/R36S). BAIXO+TAUNT com 50 de energia ativa por 8s;
dano causado +15% (normal, especial, unico, direcional,
projetil e chip -- tudo pelo aplicarDano); aura
dourada/vermelha limpa atras do sprite sem borrar o
rosto; pilha MAX+tempo ao lado da energia sem cobrir
retrato/nome/chips; aviso MODO MAX! e som proprio; sem
energia nao gasta nem ativa; ja ativo nao reativa; acaba
sozinho; morrer/round acabar limpa. CPU ativa por chance
por dificuldade (12/30/50%, nunca sempre), decisao
espacada ~3s, so em situacao util; treino/PvP nao
sorteiam (amigo manda BAIXO+TAUNT como ACT tipo 9, host
decide). COMANDOS ensina pt-BR; snapshot PvP aditivo no
fim (campo 27); spoilers 254-256. Alem das checagens no
codigo, simula os numeros da especificacao em Python."""
import pathlib
import random
H = pathlib.Path.home()
MOB = H / 'workspace/jogo-luta-3ds/mobile'
falhas = []


def ok(cond, msg):
    print(('OK  ' if cond else 'FALHA ') + msg)
    if not cond:
        falhas.append(msg)


mob = (MOB / 'app/src/main/java/br/com/darknessmetal7/'
       'guigofighters/MainActivity.kt').read_text()
gradle = (MOB / 'app/build.gradle.kts').read_text()
readme = (MOB / 'README.md').read_text()

ok('versionCode = 107' in gradle and
   'versionName = "0.48.0"' in gradle, 'Mobile 0.48.0/code107')
ok('**0.48.0 (EMPURRÃO CD' in
   readme.splitlines()[2] and
   '**0.47.0 (DARKNESS PENÚLTIMO DO ARCADE' in readme.splitlines()[4],
   'README 0.48.0 no topo, 0.47.0 logo abaixo')
ok(mob.count('"versão 0.48.0"') == 2 and
   '"versão 0.48.0 · toque numa opção"' in mob,
   'textos de versao na tela 0.48.0')

# --- simulacao numerica da especificacao (paridade) ---
class Lutador:
    def __init__(self, energia=30.0, vida=100.0):
        self.energia = energia
        self.vida = vida
        self.max_t = 0.0
        self.ocupado = False
        self.no_chao = True
        self.caido = False


def tentar_ativar_max(l, fase=1):
    # espelho de tentarAtivarMax()
    if fase != 1 or l.vida <= 0 or not l.no_chao or \
            l.ocupado or l.caido:
        return False
    if l.max_t > 0 or l.energia < 50:
        return False
    l.energia -= 50
    l.max_t = 8.0
    return True


def dano(base, atacante, defendido=False, perfeita=False):
    # espelho do aplicarDano(): +15% no dano e no chip
    d = base * (1.15 if atacante.max_t > 0 else 1.0)
    if perfeita:
        return 0.0
    if defendido:
        return 1.15 if atacante.max_t > 0 else 1.0
    return d


# ativacao/custo/duracao
l = Lutador(energia=80)
ok(tentar_ativar_max(l) and l.energia == 30 and l.max_t == 8.0,
   'ativacao: BAIXO+TAUNT gasta 50 e liga 8s')
# nao reativa durante o ativo (nem gasta)
l.energia = 100
ok(not tentar_ativar_max(l) and l.energia == 100
   and l.max_t == 8.0, 'nao reativa durante o ativo, sem gastar')
# acaba sozinho e volta ao normal (pode ativar de novo)
for _ in range(8 * 60 + 1):  # +1 frame: float
    l.max_t = max(0.0, l.max_t - 1 / 60)
ok(l.max_t == 0.0 and tentar_ativar_max(l) and l.energia == 50,
   'acaba sozinho em 8s; depois pode ativar de novo')
# sem energia nao gasta nem ativa
pobre = Lutador(energia=49.9)
ok(not tentar_ativar_max(pobre) and pobre.energia == 49.9
   and pobre.max_t == 0.0, 'sem energia: nao gasta nem ativa')
exato = Lutador(energia=50)
ok(tentar_ativar_max(exato) and exato.energia == 0,
   'com exatamente 50 ativa e zera')
# ocupado/no ar/caido/morto nao ativa
for nome, mut in [('ocupado', {'ocupado': True}),
                  ('no ar', {'no_chao': False}),
                  ('caido', {'caido': True}),
                  ('morto', {'vida': 0})]:
    x = Lutador(energia=100)
    for k, v in mut.items():
        setattr(x, k, v)
    ok(not tentar_ativar_max(x) and x.energia == 100,
       f'{nome}: nao ativa nem gasta')
# dano +15%: normal/especial/projetil/chip; perfeita zera
atk = Lutador(energia=100)
tentar_ativar_max(atk)
ok(abs(dano(10, atk) - 11.5) < 1e-9, 'dano normal +15% (10 -> 11,5)')
ok(abs(dano(14, atk) - 16.1) < 1e-9,
   'especial/projetil +15% (14 -> 16,1)')
ok(abs(dano(20, atk) - 23.0) < 1e-9, 'forte +15% (20 -> 23)')
ok(dano(14, atk, defendido=True) == 1.15, 'chip +15% (1 -> 1,15)')
ok(dano(14, atk, perfeita=True) == 0.0,
   'defesa perfeita continua zerando o chip')
sem = Lutador()
ok(dano(10, sem) == 10 and dano(14, sem, defendido=True) == 1.0,
   'sem MAX: dano e chip normais')
# combo/contra multiplicam junto (ordem nao importa)
ok(abs(10 * 1.15 * 1.20 - 13.8) < 1e-9,
   'MAX + contra-ataque multiplicam (10 -> 13,8)')

# CPU: chance por dificuldade, nunca sempre, decisao espacada
rng = random.Random(46)
for dif, chance in [(0, 0.12), (1, 0.30), (2, 0.50)]:
    n = 20000
    acertos = sum(1 for _ in range(n) if rng.random() < chance)
    taxa = acertos / n
    ok(abs(taxa - chance) < 0.02 and taxa < 1.0,
       f'CPU dificuldade {dif}: ativa ~{chance:.0%} por decisao '
       f'(medido {taxa:.1%}), nunca sempre')


def cpu_decide(frac_cpu, frac_jog, dist, jog_travado,
               energia=60, max_t=0.0, cooldown=0.0, sorteio=0.0,
               chance=0.30):
    # espelho da decisao da CPU na fisica()
    if max_t > 0 or energia < 50 or cooldown > 0:
        return False
    util = (frac_cpu < frac_jog - 0.08 or
            (frac_cpu <= 0.45 and dist <= 300) or
            (dist <= 280 and jog_travado))
    return util and sorteio < chance


ok(cpu_decide(0.5, 0.9, 500, False),
   'CPU util: vida menor que a do jogador')
ok(cpu_decide(0.4, 0.42, 250, False),
   'CPU util: vida baixa de perto')
ok(cpu_decide(0.9, 0.9, 200, True),
   'CPU util: pressionando (jogador travado de perto)')
ok(not cpu_decide(0.9, 0.9, 500, False),
   'CPU nao ativa a toa (vida cheia, longe, sem pressao)')
ok(not cpu_decide(0.5, 0.9, 500, False, energia=49),
   'CPU sem energia nao ativa')
ok(not cpu_decide(0.5, 0.9, 500, False, max_t=3.0),
   'CPU ja em MAX nao reativa')
ok(not cpu_decide(0.5, 0.9, 500, False, cooldown=1.0),
   'decisao espacada: cooldown bloqueia repetir')
ok(not cpu_decide(0.5, 0.9, 500, False, sorteio=0.99),
   'sorteio acima da chance: nao ativa (nunca sempre)')

# --- checagens no codigo ---
ok('"taunt" -> if (apertados.contains("baixo")) 9 else 4' in mob,
   'comando BAIXO+TAUNT vira tipo 9 (TAUNT sozinho provoca)')
ok('if (tipo == 9) { tentarAtivarMax(l); return }' in mob,
   'atacar tipo 9 ativa o MAX, nao e golpe nem provocacao')
ok('private fun tentarAtivarMax(l: Lutador): Boolean' in mob and
   'l.energia -= 50f' in mob and 'l.maxT = 8f' in mob,
   'ativacao custa 50 e dura 8s')
ok('if (l.maxT > 0f || l.energia < 50f)' in mob and
   'somMenu("erro")' in mob,
   'sem energia/ja ativo: bip de erro, nao gasta nem ativa')
ok('fase != 1 || l.vida <= 0f || !l.noChao()' in mob and
   'l.ocupado() || l.caido' in mob,
   'ocupado/no ar/caido/morto nao ativa')
ok('(if (atacante.maxT > 0f) 1.15f else 1f)' in mob,
   'dano causado +15% no aplicarDano (especial/projetil idem)')
ok('defendeu -> if (atacante.maxT > 0f) 1.15f else 1f' in mob,
   'chip +15% no MAX')
ok('aplicarDano(alvo, atacante, pr.dano' in mob,
   'projetil passa pelo aplicarDano (ganha o +15%)')
ok('l.maxT -= dt' in mob and
   'if (l.maxT < 0f || l.vida <= 0f) l.maxT = 0f' in mob,
   'acaba sozinho; morreu limpa na hora')
ok('j1.maxT = 0f; j2.maxT = 0f; modoMaxAvisoT = 0f' in mob,
   'round acabou limpa o MAX dos dois')
ok('l.maxT = 0f; l.maxDecisaoCpuT = 0f' in mob,
   'round novo comeca sem MAX')
ok('modoMaxAvisoT = 0.9f' in mob and '"MODO MAX!"' in mob,
   'aviso MODO MAX!')
ok('"modoMax" -> { dur = 0.42' in mob and
   'somLutador(l, "modoMax", 1f)' in mob,
   'som proprio do MAX')
ok('aura do MODO MAX' in mob and
   'destino.left - 18f * s' in mob and
   'ladoLingua * largura * 0.36f' in mob,
   'aura dourada/vermelha atras do sprite, rosto livre')
ok('private fun desenharMaxHud' in mob and
   'val x0 = if (esquerda) 276f else 572f' in mob and
   '"MAX " +' in mob and 'l.maxT / 8f' in mob,
   'HUD pilha MAX + tempo ao lado da energia')
ok('MODO MAX: BAIXO+TAUNT com 50 de energia = 8s de dano +15%'
   in mob, 'COMANDOS ensina em pt-BR')

# CPU no codigo: chance, util, espacada, sem treino/PvP
ok('l === j2 && !ehPvp() && modo != Modo.TREINO' in mob and
   'l.maxDecisaoCpuT <= 0f' in mob and
   'l.maxDecisaoCpuT = 3f' in mob,
   'CPU decisao espacada ~3s, treino/PvP nao sorteiam')
ok('0 -> 0.12f; 2 -> 0.50f; else -> 0.30f' in mob,
   'CPU chance 12/30/50% por dificuldade, nunca sempre')
ok('fracCpu < fracOutro - 0.08f' in mob and
   'fracCpu <= 0.45f && distMax <= 300f' in mob and
   'outro.blockstun > 0f || outro.hitstun > 0f' in mob,
   'CPU so em situacao util (vida menor/baixa/pressionando)')

# PvP: ACT 9 do amigo + snapshot aditivo campo 27
ok('if (tipo in 1..9)' in mob,
   'PvP host aceita ACT tipo 9 do amigo (host decide)')
ok('campos.getOrNull(27)' in mob and
   '"|${j1.maxT},${j2.maxT},"' in mob and
   'modoMaxAvisoT' in mob,
   'PvP snapshot aditivo no fim (campo 27 tempos/aviso)')
ok('pvpMaxAnterior1' in mob and
   'somLutador(j1, "modoMax", 1f)' in mob,
   'convidado ouve o som na borda da ativacao')

for nome in ['254-modo-max-darkness-alex.png',
             '255-modo-max-batuta-nuscas.png',
             '256-modo-max-cpu-mushi-piu.png']:
    ok((MOB / 'renders' / nome).exists(), f'spoiler {nome}')

print('FALHAS:', len(falhas))
raise SystemExit(1 if falhas else 0)
