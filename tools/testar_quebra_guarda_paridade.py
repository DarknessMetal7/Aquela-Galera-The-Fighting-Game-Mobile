#!/usr/bin/env python3
"""Auditoria da QUEBRA DE GUARDA (guard crush) em paridade:
Mobile 0.44.0/code103 (mesma especificacao combinada pro
3DS/R36S). Medidor 100 por lutador; golpe defendido drena
dano*1,6 (min 4, max 22; projetil/especial pelo mesmo
aplicarDano; defesa perfeita drena metade; chip continua;
agarrao fura sem drenar); sem defender por 2s regenera
20/s ate 100 (treino 0,8s/35/s); zerou = GUARDA QUEBRADA!,
som proprio, tonto vulneravel 1,15s sem defender/atacar/
mover (pode apanhar, nao cai sozinho), medidor volta a 55;
CPU com guarda baixa (<30) escapa/cancela defesa/tenta
defesa perfeita mais conforme a dificuldade, sem
perfeicao, e pressiona mais com a guarda do jogador baixa;
+200 no Arcade; COMANDOS ensina pt-BR; snapshot PvP
aditivo no fim (campo 26: medidores/tonto/aviso); HUD
barra fina GUARDA sob a vida sem cobrir retrato/nome/
chips, vermelha piscando abaixo de 30; spoilers 249-251.
Alem das checagens no codigo, simula os numeros da
especificacao (dreno/regen/quebra) em Python."""
import pathlib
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

ok('versionCode = 103' in gradle and
   'versionName = "0.44.0"' in gradle, 'Mobile 0.44.0/code103')
ok(readme.startswith('# Aquela Galera') and
   '**0.44.0 (QUEBRA DE GUARDA' in readme.splitlines()[2],
   'README 0.44.0 no topo')

# --- simulacao numerica da especificacao (paridade) ---
def dreno(dano, perfeita=False):
    d = min(22.0, max(4.0, dano * 1.6))
    return d * 0.5 if perfeita else d
ok(dreno(5) == 8.0 and dreno(1) == 4.0 and dreno(20) == 22.0,
   'simulacao dreno dano*1,6 min4 max22')
ok(dreno(10, perfeita=True) == 8.0 and
   dreno(10, perfeita=True) == dreno(10) / 2,
   'simulacao defesa perfeita drena metade')
# socos de 5 defendidos: 100 -> quebra no 13o (12*8=96)
g, golpes = 100.0, 0
while g > 0:
    g -= dreno(5); golpes += 1
ok(golpes == 13, 'simulacao quebra apos pressao defendida (13 socos)')
# regen: 2s sem defender, depois 20/s ate 100
g, t = 30.0, 0.0
while g < 100.0 and t < 30:
    t += 1 / 60
    if t >= 2.0:
        g = min(100.0, g + 20.0 / 60)
ok(abs(t - 5.5) < 0.05, 'simulacao regen 2s de espera + 20/s (30->100 em 5,5s)')
ok(55 > 30, 'simulacao reset pos-quebra 55 acima do limiar baixo (sem loop)')

# --- medidor / dreno / quebra no codigo ---
ok('var guarda = 100f' in mob and 'var guardaQuebradaT = 0f' in mob
   and 'var guardaSemDefenderT = 0f' in mob,
   'medidor 100 + tonto + relogio de regen')
ok('(danoGolpe * 1.6f).coerceIn(4f, 22f)' in mob and
   'if (perfeita) drenoBase * 0.5f else drenoBase' in mob,
   'dreno dano*1,6 min4 max22, perfeita metade')
ok('val quebrouGuarda = defendeu &&' in mob and
   'drenarGuarda(alvo, atacante, dano, defesaPerfeita)' in mob,
   'so golpe defendido drena (especial/projetil idem, via aplicarDano)')
ok('defesaPerfeita -> 0f // chip zerado' in mob and
   'defendeu -> if (atacante.maxT > 0f) 1.15f else 1f' in mob,
   'chip continua 1 (1,15 so no MODO MAX 0.46.0)')
# agarrao: defendeu ja e false nele, entao nao drena
ok('var defendeu = !ignorarDefesa && !agarrao &&' in mob,
   'agarrao fura a defesa e nao drena')
ok('alvo.guarda = 55f' in mob and
   'alvo.guardaQuebradaT = 1.15f' in mob and
   'alvo.blockstun = 0f' in mob and
   'alvo.defendendo = false' in mob,
   'quebra: reset 55, tonto 1,15s, sem blockstun/defesa')
ok('guardaQuebradaT > 0f || // 0.44.0 tonto da quebra'
   in mob, 'tonto ocupado: nao ataca nem move')
ok('alvo.guardaQuebradaT <= 0f &&' in mob,
   'tonto nao defende (pode apanhar, sem cair sozinho)')
ok('"GUARDA QUEBRADA!"' in mob and '"quebraGuarda" ->' in mob,
   'aviso pt-BR + som proprio')
ok('pontuacaoArcade += 200' in mob.split('drenarGuarda')[1][:2000],
   'Arcade +200 ao quebrar a guarda do oponente')

# --- regeneracao / treino ---
ok('val esperaGuarda = if (modo == Modo.TREINO) 0.8f else 2f' in mob
   and 'val taxaGuarda = if (modo == Modo.TREINO) 35f else 20f' in mob
   and 'l.guarda = min(100f, l.guarda + dt * taxaGuarda)' in mob,
   'regen 2s/20s (treino 0,8s/35s) ate 100')
ok('l.guardaSemDefenderT = 0f' in mob and
   'j2.guardaQuebradaT <= 0f' in mob,
   'defender zera o relogio; boneco volta a defender apos o tonto')
ok('l.guarda = 100f; l.guardaSemDefenderT = 0f; '
   'l.guardaQuebradaT = 0f' in mob, 'round novo: guarda cheia')

# --- CPU guarda baixa / pressao ---
ok('val guardaBaixaCpu = j2.guarda < 30f' in mob and
   'chanceEscaparGuarda' in mob,
   'CPU guarda baixa escapa mais (dash pra tras)')
ok('if (l.guarda < 30f) 0.25f else 0f' in mob and
   'min(0.85f, when (difCpuCd)' in mob,
   'CPU guarda baixa cancela defesa mais (teto 85%)')
ok(mob.count('if (j2.guarda < 30f) 0.20f else 0f') == 2 and
   'min(0.75f, when (difCpu)' in mob,
   'CPU guarda baixa tenta defesa perfeita mais (corpo+projetil, teto 75%)')
ok('if (j1.guarda < 30f && dist <= 220f)' in mob and
   'chancePressaoGuarda' in mob and
   '0 -> 0.25f; 2 -> 0.65f; else -> 0.45f' in mob,
   'CPU pressiona mais com a guarda do jogador baixa')

# --- HUD / comandos / PvP ---
ok('private fun barraGuarda' in mob and
   'val x0 = if (esquerda) 114f else 556f' in mob and
   'val y0 = 60f; val y1 = 67f' in mob and  # 0.57.0 empilhada com TONTURA 69-76
   'l.guarda < 30f' in mob and '"GUARDA"' in mob,
   'HUD barra fina GUARDA sob a vida, pisca abaixo de 30')
ok('QUEBRA DE GUARDA: defender drena a barra GUARDA' in mob,
   'COMANDOS ensina em pt-BR')
ok('campos.getOrNull(26)' in mob and
   '"|${j1.guarda},${j2.guarda},"' in mob and
   'guardaQuebradaAvisoT' in mob,
   'PvP snapshot aditivo no fim (campo 26 medidores/tonto/aviso)')

for nome in ['249-quebra-guarda-darkness-alex.png',
             '250-quebra-guarda-batuta-nuscas.png',
             '251-quebra-guarda-cpu-mushi-piu.png']:
    ok((MOB / 'renders' / nome).exists(), f'spoiler {nome}')

print('FALHAS:', len(falhas))
raise SystemExit(1 if falhas else 0)
