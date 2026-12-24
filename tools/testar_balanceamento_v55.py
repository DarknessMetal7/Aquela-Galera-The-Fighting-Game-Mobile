#!/usr/bin/env python3
"""Testes do balanceamento fino 0.55.0 (Mobile).

Sem compilador Kotlin local: audita o MainActivity.kt e
roda o simulador (tools/simular_balanceamento.py), que le
os numeros do codigo:
1. versao 0.55.0/code114, VERSAO_JOGO unica;
2. numeros novos exatos por lutador (vida/velocidade/
   dano/duracao/startup/garras/giro) e arquétipos
   preservados (Batuta mais vida/dano e mais lento, Alex
   mais rapido, Piu mais fragil, Darkness so garra);
3. frame data: nenhum golpe positivo no block (sem
   pressao infinita), vantagem do soco punivel so no
   limite, hitstun cobre o cancelamento das rotas;
4. rotas de combo com escala: nenhuma rota padrao passa
   de 40% da menor vida (nem com MODO MAX +15% passa de
   45%), rekka forte e a maior do Darkness;
5. guarda/energia sem degenerado: chip nao mata antes
   da quebra, defesa perfeita chip zero, especial nao
   se paga sozinho (ganho da rota < custo), cura do Piu
   tem saldo de energia negativo;
6. Monte Carlo (400 partidas/confronto, 2 sementes):
   elenco inteiro entre 35% e 65% de vitorias, nenhum
   confronto acima de 82%, tempo medio de round entre
   9s e 30s, espelho ~50%.
Modelo abstrato de trocas: nao e o motor do jogo e nao
promete equilibrio perfeito/igual KOF.
"""
import pathlib
import random
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / 'tools'))
import simular_balanceamento as S

KT = S.KT
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
falhas = []
total = 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') + f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


confere('versao 0.57.0/code116 (pino atualizado na tontura)',
        'versionName = "0.57.0"' in GRADLE
        and 'versionCode = 116' in GRADLE)
confere('VERSAO_JOGO unica 0.57.0',
        KT.count('private val VERSAO_JOGO = "0.57.0"') == 1)

E = S.ELENCO
esperado = {
    # nome: (vida, velocidade, danoSoco, danoChute)
    'DARKNESS': (110, 460, 6, 8),
    'BATUTA': (132, 315, 9, 13),
    'NUSCAS': (100, 472, 6, 9),
    'PIU': (96, 480, 5, 8),
    'MUSHI': (122, 335, 6, 9),
    'ALEX': (100, 488, 6, 7),
}
for nome, (vida, vel, soco, chute) in esperado.items():
    d = E[nome]
    confere(f'numeros {nome}',
            (d['vidaMax'], d['velocidade'], d['danoSoco'],
             d['danoChute']) == (vida, vel, soco, chute),
            f"vida={d['vidaMax']:.0f} vel={d['velocidade']:.0f} "
            f"soco={d['danoSoco']:.0f} chute={d['danoChute']:.0f}")
confere('garras normais 6/7 no codigo',
        'l.garraDano = if (l.garraEtapa == 2) 7f else 6f' in KT
        and E['DARKNESS'].get('garraCruzado') == 7)
confere('giro do Nuscas 22f/27f no codigo',
        'l.ataqueDur = if (forte) 0.45f else 0.37f' in KT)
confere('startups novos (Batuta/Nuscas/Alex)',
        abs(E['BATUTA']['startup'][0] - 0.09) < 1e-9
        and abs(E['NUSCAS']['startup'][0] - 0.065) < 1e-9
        and abs(E['NUSCAS']['startup'][2] - 0.105) < 1e-9
        and abs(E['ALEX']['startup'][0] - 0.06) < 1e-9)
confere('arquetipos: Batuta mais vida/dano e mais lento',
        E['BATUTA']['vidaMax'] == max(d['vidaMax']
                                      for d in E.values())
        and E['BATUTA']['danoSoco'] == max(d['danoSoco']
                                           for d in E.values())
        and E['BATUTA']['velocidade'] == min(d['velocidade']
                                             for d in E.values()))
confere('arquetipos: Alex mais rapido, Piu mais fragil',
        E['ALEX']['velocidade'] == max(d['velocidade']
                                       for d in E.values())
        and E['PIU']['vidaMax'] == min(d['vidaMax']
                                       for d in E.values()))
confere('Darkness so garra, sem bola roxa (intocado)',
        'GARRAS DAS TREVAS' in KT and 'bola roxa' in KT)

# --- frame data ---
for nome in S.NOMES:
    d = E[nome]
    vants = [S.vantagem(d, t, True) for t in (1, 2, 3, 5, 7)]
    confere(f'nenhum golpe positivo no block: {nome}',
            all(v < 0 for v in vants),
            ' '.join(f'{v:+.1f}f' for v in vants))
    # hitstun do soco (11f) cobre startup do chute (cancel)
    confere(f'cancel soco->chute fecha: {nome}',
            d['startup'][1] * 60 <= 11 + 4,
            f"startup chute {d['startup'][1]*60:.1f}f")

# --- rotas ---
menor_vida = min(d['vidaMax'] for d in E.values())
for nome in S.NOMES:
    d = E[nome]
    rotas = [S.rota(d, [1, 1, 2]), S.rota(d, [1, 2, 3]),
             S.rota(d, [1, 2, 5])]
    if nome == 'DARKNESS':
        rotas += [S.rota(d, [3, 3, 3]), S.rota(d, [5, 5, 5])]
    confere(f'rota maxima < 40% da menor vida: {nome}',
            max(rotas) < 0.40 * menor_vida,
            f"max={max(rotas):.1f} de {menor_vida:.0f}")
    confere(f'rota maxima com MAX < 45%: {nome}',
            max(rotas) * 1.15 < 0.45 * menor_vida)
confere('rekka forte e a maior rota do Darkness',
        S.rota(E['DARKNESS'], [5, 5, 5]) >
        S.rota(E['DARKNESS'], [1, 1, 2]))

# --- guarda / energia ---
for nome in S.NOMES:
    d = E[nome]
    hits, dreno = S.hits_quebra_guarda(S.golpes(d)[3][0])
    confere(f'chip nao mata antes da quebra: {nome}',
            hits * 1.0 < menor_vida,
            f'{hits:.0f} blocks x chip 1')
    # ganho de energia da rota 1,2,ESP < custo do especial
    ganho = S.rota(d, [1, 2, 3]) * 0.9
    confere(f'especial nao se paga sozinho: {nome}',
            ganho < 30, f'ganho {ganho:.1f} < custo 30')
confere('defesa perfeita: chip zero, dreno metade',
        'defesaPerfeita -> 0f' in KT
        and 'drenoBase * 0.5f' in KT)
confere('cura do Piu: saldo de energia negativo',
        'l.energia = min(100f, l.energia + 10f) // custo 20'
        in KT and 'l.vida + 4f' in KT)
confere('escala de combo 100/90/80/68/56/45 intacta',
        S.ESCALA_COMBO == [1.0, 0.90, 0.80, 0.68, 0.56, 0.45]
        and '1 -> 0.90f; 2 -> 0.80f; 3 -> 0.68f' in KT)

# --- Monte Carlo ---
for semente in (20261218, 777):
    taxa, matriz, tempo = S.round_robin(partidas=400,
                                        semente=semente)
    confere(f'Monte Carlo semente {semente}: faixa 35-65%',
            all(0.35 <= taxa[n] <= 0.65 for n in S.NOMES),
            ' '.join(f"{n[:4]}={taxa[n]*100:.1f}%"
                     for n in S.NOMES))
    pior = max(max(v, 1 - v) for v in matriz.values())
    confere(f'Monte Carlo semente {semente}: confronto < 82%',
            pior < 0.82, f'pior={pior*100:.0f}%')
    confere(f'Monte Carlo semente {semente}: tempo 9-30s',
            9 <= tempo <= 30, f'medio={tempo:.1f}s')
rng = random.Random(42)
vitorias = 0.0
for k in range(200):
    v, _ = S.partida(rng, 'DARKNESS', 'DARKNESS')
    vitorias += v if k % 2 == 0 else 1 - v
confere('espelho Darkness x Darkness ~50%',
        0.38 <= vitorias / 200 <= 0.62,
        f'{vitorias/200*100:.0f}%')

print(f'\n{total - len(falhas)}/{total} checagens OK; '
      f'FALHAS: {len(falhas)}')
raise SystemExit(1 if falhas else 0)
