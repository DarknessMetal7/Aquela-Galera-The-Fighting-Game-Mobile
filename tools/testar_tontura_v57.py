#!/usr/bin/env python3
"""Auditoria da TONTURA (dizzy estilo KOF) Mobile 0.57.0,
especificacao comum de paridade 3DS/R36S (constantes
iguais): medidor enche SO em acerto limpo (projetil/
especial/garra; defendido/chip, agarrao, guarda quebrada
e ja tonto nao enchem), ganho clamp(round(danoFinal*1,35),
3, 20) e contra-ataque x1,5 com teto 24; limiar por
lutador (Darkness/Nuscas 100, Batuta 118, Mushi 105,
Alex 95, Piu 85, Assombrado jogavel 105, chefao 135) e
+25 por tontura ja sofrida no round; decaimento apos
150f/2,5s sem acerto limpo, -1 a cada 3f, nunca em
hitstun/caido/tonto; disparo = tonto 132f/2,2s vulneravel
com aviso TONTURA!, estrelas amarelas girando por codigo,
som proprio e +300 no Arcade; mash de botao/direcao novo
corta 4f com piso de 54f/0,9s (CPU em ritmo deterministico
18/12/8f por dificuldade, sem sorteio); apanhar tonto
encerra, zera e trava ate o combo acabar; K.O. manda;
HUD barrinha amarela TONTURA sob a GUARDA; COMANDOS
ensina pt-BR; snapshot PvP aditivo no fim (campo 30).
Alem dos asserts no fonte, espelha a formula em Python
com os numeros (golpes pra tontar cada arquétipo, rota
de combo, decaimento, mash, anti-loop, contra-ataque)."""
import math
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
K = (RAIZ / 'app/src/main/java/br/com/darknessmetal7'
     '/guigofighters/MainActivity.kt').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
README = (RAIZ / 'README.md').read_text()
falhas = []
total = 0


def ok(cond, nome):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA ') + nome)
    if not cond:
        falhas.append(nome)


# --- espelho numerico da especificacao (paridade) ---
def ganho(dano_final, contra=False):
    # roundToInt do Kotlin = metade pra cima
    g = min(20, max(3, math.floor(dano_final * 1.35 + 0.5)))
    return min(24.0, g * 1.5) if contra else float(g)


LIMIARES = {'DARKNESS': 100, 'BATUTA': 118, 'NUSCAS': 100,
            'MUSHI': 105, 'ALEX': 95, 'PIU': 85,
            'ASSOMBRADO': 105, 'CHEFAO': 135}

ok(ganho(1) == 3 and ganho(2) == 3, 'ganho minimo 3')
ok(ganho(5) == 7 and ganho(8) == 11 and ganho(10) == 14
   and ganho(12) == 16, 'ganho round(dano*1,35)')
ok(ganho(15) == 20 and ganho(30) == 20, 'ganho teto 20')
ok(ganho(8, contra=True) == 16.5
   and ganho(10, contra=True) == 21
   and ganho(12, contra=True) == 24
   and ganho(20, contra=True) == 24,
   'contra-ataque x1,5 com teto 24')

# golpes limpos iguais pra tontar cada arquétipo
esperado_soco5 = {'PIU': 13, 'ALEX': 14, 'DARKNESS': 15,
                  'NUSCAS': 15, 'MUSHI': 15,
                  'ASSOMBRADO': 15, 'BATUTA': 17,
                  'CHEFAO': 20}
for nome, limiar in LIMIARES.items():
    golpes = math.ceil(limiar / ganho(5))
    ok(golpes == esperado_soco5[nome],
       f'{nome} tonta com {golpes} acertos limpos de dano 5')
ok(math.ceil(LIMIARES['PIU'] / ganho(12)) == 6
   and math.ceil(LIMIARES['BATUTA'] / ganho(12)) == 8
   and math.ceil(LIMIARES['CHEFAO'] / ganho(12)) == 9,
   'pesado dano 12: Piu 6, Batuta 8, chefao 9')

# rota de combo com escala 100/90/80/68/56/45%
escala = [1.0, 0.90, 0.80, 0.68, 0.56, 0.45]
rota12 = [ganho(12 * e) for e in escala]
ok(rota12 == [16, 15, 13, 11, 9, 7] and sum(rota12) == 71,
   'rota 6 hits base 12 soma 71 (nao tonta sozinha)')
rota10 = [ganho(10 * e) for e in escala]
ok(sum(rota10) == 60, 'rota 6 hits base 10 soma 60')
ok(sum(rota12) + ganho(12, contra=True) == 95
   and 95 >= LIMIARES['PIU'] and 95 < LIMIARES['DARKNESS'],
   'rota + contra pesado tonta o Piu, nao o Darkness')

# anti-loop: +25 de limiar por tontura sofrida no round
for vezes in (1, 2, 3):
    ok(LIMIARES['PIU'] + 25 * vezes == 85 + 25 * vezes,
       f'anti-loop Piu {vezes}x tonto: limiar '
       f'{85 + 25 * vezes}')
ok(math.ceil((85 + 25) / ganho(5)) == 16
   and math.ceil((85 + 50) / ganho(5)) == 20,
   '2a tontura do Piu pede 16 socos, 3a pede 20')

# decaimento: 2,5s de espera + -1 a cada 3f (20/s)
def tempo_decay(medidor):
    return 150 / 60 + medidor * 3 / 60


ok(abs(tempo_decay(60) - 5.5) < 1e-9
   and abs(tempo_decay(100) - 7.5) < 1e-9,
   'decaimento 60->0 em 5,5s e 100->0 em 7,5s')

# mash humano: -4f por aperto novo, piso 54f
t, apertos = 132, 0
while t > 54:
    t = max(54, t - 4)
    apertos += 1
ok(apertos == 20 and t == 54,
   'mash perfeito: 20 apertos levam 132f ao piso 54f')
ok(max(54, 56 - 4) == 54 and max(54, 54 - 4) == 54,
   'mash nunca baixa abaixo de 54f/0,9s')

# mash da CPU deterministico por dificuldade
def frames_cpu(intervalo):
    restante, frame, proximo = 132, 0, 0
    while restante > 0:
        frame += 1
        restante -= 1
        if frame >= proximo and restante > 54:
            restante = max(54, restante - 4)
            proximo = frame + intervalo
    return frame


ok(frames_cpu(18) == 116 and frames_cpu(12) == 112
   and frames_cpu(8) == 104,
   'CPU acorda em 116/112/104f (facil/normal/dificil)')
ok(frames_cpu(8) > 54 and frames_cpu(18) < 132,
   'CPU nem acorda instantaneo nem fica os 132f')

# --- fonte: campos e ocupado ---
ok('var tontura = 0f' in K and 'var tonturaT = 0f' in K
   and 'var tonturasRound = 0' in K
   and 'var tonturaTravaCombo = false' in K,
   'campos da tontura no Lutador')
ok('tonturaT > 0f // 0.57.0 tonto: nao ataca/move/defende/pula'
   in K, 'tonto entra no ocupado()')

# limiares exatos da especificacao comum
for trecho in ('l.assombrado -> if (l.chefeForte) 135f else 105f',
               'l.def.nome == "BATUTA" -> 118f',
               'l.def.nome == "MUSHI" -> 105f',
               'l.def.nome == "ALEX" -> 95f',
               'l.def.nome == "PIU" -> 85f',
               'else -> 100f // DARKNESS e NUSCAS',
               'return base + 25f * l.tonturasRound'):
    ok(trecho in K, 'limiar: ' + trecho)

# ganho / disparo / K.O.
ok('(danoFinal * 1.35f).roundToInt()' in K
   and '.coerceIn(3, 20)' in K
   and 'ganho = min(24f, ganho * 1.5f)' in K,
   'ganho clamp(round(danoFinal*1,35),3,20), contra teto 24')
ok('alvo.tonturaT = 132f / 60f' in K
   and 'alvo.tonturasRound++' in K,
   'disparo tonto 132f/2,2s e conta a vez no round')
ok('if (alvo.vida <= 0f) return false // K.O. sempre manda'
   in K, 'golpe que mata nao dispara tontura')
ok('pontuacaoArcade += 300' in K
   and 'tonturaAvisoT = 0.9f' in K,
   '+300 no Arcade e aviso TONTURA!')
ok('if (alvo.guardaQuebradaT > 0f ||' in K
   and 'alvo.tonturaTravaCombo) return false' in K,
   'nao enche com guarda quebrada nem na trava do combo')
ok('alvo.tonturaT = 0f; alvo.tontura = 0f' in K
   and 'alvo.tonturaTravaCombo = true' in K,
   'apanhar tonto encerra, zera e trava anti re-tontura')

# so acerto limpo enche (defendido/chip/agarrao fora)
ok('val disparouTontura = !defendeu && !escudado &&' in K
   and '!agarrao && !(ignorarDefesa && tipo == 6) &&' in K
   and 'acumularTontura(alvo, atacante, danoFinal2,' in K,
   'so acerto limpo enche, com danoFinal (combo/MAX)')
ok('acumularTontura(alvo, atacante,' in K
   and 'danoArmadura, contraAtaque = false,' in K,
   'armadura do Batuta enche pelo dano aplicado')

# tonto nao defende/escapa/vira; fisica e decaimento
ok('alvo.tonturaT <= 0f && // 0.57.0 tonto nao defende' in K
   and 'l.tonturaT <= 0f && // 0.57.0 idem tontura' in K,
   'tonto nao defende (aplicarDano e entrada)')
ok('l.tonturaSemAcertoT >= 150f / 60f' in K
   and 'l.tonturaDecaiAcum >= 3f / 60f' in K
   and 'l.tontura = max(0f, l.tontura - 1f)' in K,
   'decaimento apos 150f, -1 a cada 3f')
ok('if (l.tonturaTravaCombo && comboT <= 0f &&' in K,
   'trava solta so com combo acabado e neutro')

# mash humano, remoto e CPU deterministico
ok('l.tonturaT = max(54f / 60f,' in K
   and 'l.tonturaT - 4f / 60f)' in K,
   'mash corta 4f com piso 54f')
ok('if (esq && !estado.prevEsq) mashTontura(l)' in K
   and 'if (baixo && !estado.prevBaixo) mashTontura(l)' in K
   and 'var prevBaixo = false' in K,
   'mash por direcao nova (4 direcoes)')
ok('mashTontura(j1)' in K and 'mashTontura(j2)' in K,
   'mash de botao local e do amigo remoto no host')
ok('0 -> 18f / 60f; 2 -> 8f / 60f' in K
   and 'else -> 12f / 60f' in K,
   'CPU mash deterministico 18/12/8f por dificuldade')
ok('atacar(j2, 4)' not in K and 'atacar(j1, 4)' not in K,
   'CPU nunca provoca (taunt tipo 4 nao sai da CPU)')
ok('// 0.57.0 jogador TONTO: CPU aproveita a janela' in K,
   'CPU pressiona o jogador tonto em vez de provocar')

# reset total, treino, HUD, estrelas, som, comandos
ok('l.tontura = 0f; l.tonturaT = 0f; l.tonturasRound = 0;'
   in K, 'reset total no comecarRound (round/equipe/attract)')
ok('j2.tonturaT <= 0f // 0.57.0 tonto do treino' in K,
   'treino: boneco tonto nao defende, rota treinavel')
ok('barraTontura(c, j1, esquerda = true)' in K
   and 'private fun barraTontura(c: Canvas, l: Lutador,' in K
   and 'texto(c, "TONTURA"' in K
   and 'val y0 = 69f; val y1 = 76f' in K,
   'HUD barrinha amarela TONTURA sob a GUARDA')
ok('private fun desenharEstrelasTontura(c: Canvas,' in K
   and 'desenharEstrelasTontura(c, x,' in K,
   'estrelas amarelas girando desenhadas por codigo')
ok('"tontura" -> { dur = 0.52' in K
   and 'somLutador(alvo, "tontura", 1f)' in K,
   'som proprio sintetizado da tontura')
ok('"TONTURA!"' in K and 'TONTURA: acerto limpo enche' in K
   and 'aperte botões e direções rápido pra acordar antes'
   in K, 'aviso TONTURA! e COMANDOS pt-BR com mash')

# snapshot PvP aditivo campo 30 + validador
ok('// 0.57.0 aditivo no fim (campo 30)' in K
   and '"|${j1.tontura},${j2.tontura}," +' in K
   and 'val tonturaTxt = campos.getOrNull(30)' in K,
   'snapshot PvP campo 30 aditivo no fim')
ok(K.count('val tonturaTxt = campos.getOrNull(30)') == 2,
   'validador e aplicacao do campo 30')

# versao coerente
ok('versionCode = 116' in GRADLE
   and 'versionName = "0.57.0"' in GRADLE,
   'gradle 0.57.0/code116')
ok('private val VERSAO_JOGO = "0.57.0"' in K,
   'VERSAO_JOGO 0.57.0 fonte unica')
ok('**0.57.0 (TONTURA' in README.splitlines()[2],
   'README 0.57.0 no topo')

print(f'\n{total - len(falhas)}/{total} checagens OK')
if falhas:
    print('FALHAS:', falhas)
    raise SystemExit(1)
