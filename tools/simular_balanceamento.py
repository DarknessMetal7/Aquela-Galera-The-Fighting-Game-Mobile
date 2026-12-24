#!/usr/bin/env python3
"""Simulador de balanceamento do Aquela Galera - The Fighting Game Mobile (0.55.0).

Sem compilador Kotlin local: le os numeros DIRETO do
MainActivity.kt (LutadorDef + estiloMecanica + danos reais
dos especiais em atacar()/golpeUnico()/golpeDirecional())
e simula em Python, com semente fixa:

1. Frame data por golpe (startup/ativo/recuperacao em
   frames de 60Hz, vantagem no block e no hit);
2. Rotas de combo reais (cancelamento so no hit, escala
   100/90/80/68/56/45%, bonus +4 da sequencia 1,1,2,
   rekka de garras do Darkness, critico do Piu a cada 4);
3. Quebra de guarda (dreno dano*1,6 entre 4 e 22, defesa
   perfeita metade, chip fixo 1), economia de energia
   (atacante +dano*0,9, defensor +dano*0,5; especial 30,
   forte 50, direcional/unico 20, MAX 50 por 8s +15%);
4. Monte Carlo de trocas neutras (mesma politica pros
   dois lados): quem acerta primeiro depende de startup +
   tempo de aproximacao (velocidade), defender depende do
   startup (reacao), golpe defendido/errado e punido se a
   recuperacao deixar janela, combo continua com chance
   fixa, energia e gasta em especial/forte/MAX quando da.
   Vence quem zera a vida do outro (teto 60s de round).

LIMITES HONESTOS: e um modelo abstrato de trocas, nao o
motor do jogo -- nao simula posicao/hitbox/pulo/canto/CPU
de verdade. Serve pra achar extremo grosseiro (personagem
muito acima/abaixo do elenco) e conferir que nenhum ajuste
cria degenerado (combo infinito, chip que mata sozinho,
cura infinita), nao pra prometer equilibrio perfeito.
"""
import pathlib
import random
import re
import statistics

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()

NOMES = ['DARKNESS', 'BATUTA', 'NUSCAS', 'PIU', 'MUSHI', 'ALEX']
# Padroes do LutadorDef (Darkness usa os defaults)
PADRAO = dict(vidaMax=100.0, velocidade=420.0, danoSoco=5.0,
              danoChute=8.0, danoEspecial=12.0, durSoco=0.25,
              durChute=0.40, durEspecial=0.4833)


def bloco_def(nome):
    i = KT.index(f'LutadorDef("{nome}"')
    j = KT.index('LutadorDef("', i + 10) if nome != 'ALEX' \
        else KT.index('// Assombrado', i)
    return KT[i:j]


def numero(bloco, campo, padrao):
    m = re.search(rf'{campo} = ([\d.]+)f', bloco)
    return float(m.group(1)) if m else padrao


def estilo(nome):
    """EstiloMecanica: startup/ativo de soco/chute/especial."""
    if nome == 'ALEX':
        m = re.search(r'else -> EstiloMecanica\(([\d.]+)f, '
                      r'([\d.]+)f, ([\d.]+)f, ([\d.]+)f,\s*'
                      r'([\d.]+)f, ([\d.]+)f', KT)
    else:
        m = re.search(rf'"{nome}" -> EstiloMecanica\('
                      r'([\d.]+)f, ([\d.]+)f, ([\d.]+)f, '
                      r'([\d.]+)f,\s*([\d.]+)f, ([\d.]+)f', KT)
    v = [float(x) for x in m.groups()]
    return dict(startup=(v[0], v[2], v[4]),
                ativo=(v[1], v[3], v[5]))


# Dano real do especial/forte em atacar() (nao e danoEspecial
# pra todo mundo): Darkness rekka 7/7/10 e forte 10/10/14
# (so o 1o rasgo custa), Batuta projetil 14/20, Nuscas
# 11/16, Piu 11/16 (critico x1,6 a cada 4, media x1,15),
# Mushi agarrão 16/22, Alex avanco 12/18.
ESP = {'DARKNESS': (7.0, 10.0), 'BATUTA': (14.0, 20.0),
       'NUSCAS': (11.0, 16.0), 'PIU': (11.0 * 1.15, 16.0 * 1.15),
       'MUSHI': (16.0, 22.0), 'ALEX': (12.0, 18.0)}
# Duracao real do especial/forte em atacar()
DUR_ESP = {'DARKNESS': (0.34, 0.40), 'BATUTA': (0.58, 0.66),
           'NUSCAS': (0.37, 0.45), 'PIU': (0.40, 0.50),
           'MUSHI': (0.50, 0.60), 'ALEX': (0.38, 0.44)}
# Frente+especial (20 de energia): dano/duracao
FRENTE = {'DARKNESS': (11.0, 0.29), 'BATUTA': (14.0, 0.38),
          'NUSCAS': (9.0, 0.28), 'PIU': (9.0, 0.30),
          'MUSHI': (13.0, 0.40), 'ALEX': (11.0, 0.26)}
# Hitstun/blockstun por tipo (aplicarDano): 11/15/19/23f,
# blockstun = 60% do hitstun
HITSTUN_F = {1: 11, 2: 15, 3: 19, 5: 23, 7: 17}
ESCALA_COMBO = [1.0, 0.90, 0.80, 0.68, 0.56, 0.45]


def lutadores():
    elenco = {}
    for nome in NOMES:
        b = bloco_def(nome)
        d = {c: numero(b, c, PADRAO[c]) for c in PADRAO}
        d.update(estilo(nome))
        d['nome'] = nome
        if nome == 'DARKNESS':
            m = re.search(r'l\.garraDano = if \(l\.garraEtapa'
                          r' == 2\) ([\d.]+)f else ([\d.]+)f', KT)
            d['garraCruzado'] = float(m.group(1))
            d['danoSoco'] = float(m.group(2))
        elenco[nome] = d
    return elenco


ELENCO = lutadores()


def golpes(d):
    """tipo -> (dano, duracao, startup, custo)"""
    nome = d['nome']
    return {
        1: (d['danoSoco'], d['durSoco'], d['startup'][0], 0),
        2: (d['danoChute'], d['durChute'], d['startup'][1], 0),
        3: (ESP[nome][0], DUR_ESP[nome][0],
            d['startup'][2] if nome != 'DARKNESS' else 0.12, 30),
        5: (ESP[nome][1], DUR_ESP[nome][1],
            d['startup'][2] * 1.18 if nome != 'DARKNESS'
            else 0.15, 50),
        7: (FRENTE[nome][0], FRENTE[nome][1],
            d['startup'][2] * 0.70, 20),
    }


def vantagem(d, tipo, no_block):
    """Frames de vantagem de quem bateu (positivo = age
    antes). Aproximacao padrao: contato no 1o frame ativo;
    sobra ativo+recuperacao pro atacante, blockstun (60%
    do hitstun) ou hitstun pro defensor."""
    dano, dur, startup, _ = golpes(d)[tipo]
    ativo = d['ativo'][{1: 0, 2: 1}.get(tipo, 2)]
    if tipo == 5:
        ativo *= 1.15
    if tipo == 7:
        ativo = min(0.11, dur * 0.35)
    if nome_darkness_rekka(d, tipo):
        ativo = 0.075
    restante = dur - startup
    trava = HITSTUN_F[tipo] / 60.0
    if no_block:
        trava *= 0.60
    return (trava - restante) * 60.0


def nome_darkness_rekka(d, tipo):
    return d['nome'] == 'DARKNESS' and tipo in (3, 5)


def rota(d, tipos):
    """Dano de uma rota de combo com escala e bonus 1,1,2.
    Darkness: especial continua 7/7/10 (forte 10/10/14)
    sem custo extra; normais 5 -> cruzado 6 -> gancho 9."""
    total = 0.0
    seq = []
    etapa_garra = 0
    for i, tipo in enumerate(tipos):
        if d['nome'] == 'DARKNESS' and tipo in (3, 5):
            etapa_garra += 1
            base = (10.0 if etapa_garra == 3 else 7.0) \
                if tipo == 3 else \
                (14.0 if etapa_garra == 3 else 10.0)
        elif d['nome'] == 'DARKNESS' and tipo == 1 and i == 1:
            base = d.get('garraCruzado', 7.0)  # cruzado
        elif d['nome'] == 'DARKNESS' and tipo == 2 and i >= 1:
            base = 9.0  # gancho que lanca
        else:
            base = golpes(d)[tipo][0]
        escala = ESCALA_COMBO[min(i, 5)]
        total += base * escala
        seq.append(tipo)
        if seq[-3:] == [1, 1, 2]:
            total += 4.0
    return total


def hits_quebra_guarda(dano):
    dreno = min(22.0, max(4.0, dano * 1.6))
    return -(-100 // dreno), dreno


# ---------------- Monte Carlo de trocas ----------------
# Politica igual pros dois: pesos de escolha no neutro.
# Especial/forte/frente so com energia; MAX com 50 e vida
# abaixo de 65% (ou energia cheia), igual uso sensato.
PESOS = [(1, 32), (2, 20), (7, 11), (3, 16), (5, 7), (0, 14)]


def escolher(rng, energia, vida_frac, max_t):
    opcoes = []
    for tipo, peso in PESOS:
        custo = {3: 30, 5: 50, 7: 20}.get(tipo, 0)
        if energia >= custo:
            opcoes.append((tipo, peso))
    if energia >= 50 and max_t <= 0 and vida_frac < 0.65:
        opcoes.append((9, 14))  # MODO MAX
    total = sum(p for _, p in opcoes)
    r = rng.random() * total
    for tipo, peso in opcoes:
        r -= peso
        if r <= 0:
            return tipo
    return 1


class Estado:
    def __init__(self, d):
        self.d = d
        self.vida = d['vidaMax']
        self.energia = 30.0
        self.max_t = 0.0
        self.guarda = 100.0


def aplicar(atk, alvo, tipo, escala=1.0, defendido=False):
    """Aplica um hit (ou chip) e devolve o dano de vida."""
    dano = golpes(atk.d)[tipo][0] * escala
    if atk.max_t > 0:
        dano *= 1.15
    if defendido:
        chip = 1.15 if atk.max_t > 0 else 1.0
        alvo.vida -= chip
        dreno = min(22.0, max(4.0, dano * 1.6))
        alvo.guarda -= dreno
        atk.energia = min(100, atk.energia + dano * 0.9)
        alvo.energia = min(100, alvo.energia + dano * 0.5)
        if alvo.guarda <= 0 and alvo.vida > 0:
            alvo.guarda = 55.0
            return chip, True  # guarda quebrada: tonto 1,15s
        return chip, False
    alvo.vida -= dano
    atk.energia = min(100, atk.energia + dano * 0.9)
    alvo.energia = min(100, alvo.energia + dano * 0.5)
    return dano, False


def combo_apos(rng, atk, alvo, tipo_inicial):
    """Continuacao de combo com chance fixa por elo (mesma
    pros dois): soco->chute->especial, rekka do Darkness
    continua etapa a etapa. Devolve tempo gasto."""
    tempo = 0.0
    elo = 1
    tipo = tipo_inicial
    while elo <= 4 and alvo.vida > 0:
        # proximo elo da rota padrao
        if atk.d['nome'] == 'DARKNESS' and tipo in (3, 5):
            proximo = tipo  # rekka: mesmo botao, etapa+1
            if elo >= 3:
                break
        elif tipo == 1:
            proximo = 2
        elif tipo == 2:
            proximo = 3 if atk.energia >= 30 else 7 \
                if atk.energia >= 20 else 0
        else:
            proximo = 1 if tipo in (3, 7) else 0
        if not proximo:
            break
        if rng.random() > 0.62:  # execucao humana/CPU
            break
        custo = {3: 30, 7: 20}.get(proximo, 0)
        if atk.d['nome'] == 'DARKNESS' and proximo in (3, 5):
            custo = 0  # continuacao da rekka nao cobra
        if atk.energia < custo:
            break
        atk.energia -= custo
        escala = ESCALA_COMBO[min(elo, 5)]
        if atk.d['nome'] == 'DARKNESS' and proximo in (3, 5):
            # dano da etapa (2a/3a) em vez do golpe generico
            etapa = elo + 1
            base = (10.0 if etapa == 3 else 7.0) \
                if proximo == 3 else \
                (14.0 if etapa == 3 else 10.0)
            dano = base * escala * (1.15 if atk.max_t > 0 else 1)
            alvo.vida -= dano
            atk.energia = min(100, atk.energia + dano * 0.9)
            alvo.energia = min(100, alvo.energia + dano * 0.5)
        else:
            aplicar(atk, alvo, proximo, escala)
        tempo += golpes(atk.d)[proximo][1] * 0.7
        tipo = proximo
        elo += 1
    return tempo


def troca(rng, a, b):
    """Uma troca neutra: os dois escolhem, quem chega
    primeiro (startup + aproximacao pela velocidade)
    tenta acertar; o outro defende com chance pela
    reacao ao startup. Devolve tempo da troca."""
    ta = escolher(rng, a.energia, a.vida / a.d['vidaMax'], a.max_t)
    tb = escolher(rng, b.energia, b.vida / b.d['vidaMax'], b.max_t)
    # MODO MAX nao e golpe: ativa e a troca segue sem ele
    for est, t in ((a, ta), (b, tb)):
        if t == 9:
            est.energia -= 50
            est.max_t = 8.0
    if ta == 9:
        ta = 0
    if tb == 9:
        tb = 0
    if ta == 0 and tb == 0:
        return 0.45  # os dois recuaram/esperaram
    # tempo ate o contato: decisao (jitter humano/CPU, os
    # dois nao apertam no mesmo instante) + startup +
    # fechar distancia (os dois se aproximam, entao a
    # velocidade pesa menos que o valor cru)
    def chegada(est, tipo):
        if tipo == 0:
            return 9e9
        # especial do Batuta e projetil: viaja, mas de longe
        viagem = 0.16 if (est.d['nome'] == 'BATUTA'
                          and tipo in (3, 5)) else 0.0
        return rng.uniform(0, 0.28) + golpes(est.d)[tipo][2] \
            + viagem + 70.0 / est.d['velocidade'] * 0.5
    ca, cb = chegada(a, ta), chegada(b, tb)
    if ca <= cb:
        atk, alvo, tipo, outro_tipo = a, b, ta, tb
    else:
        atk, alvo, tipo, outro_tipo = b, a, tb, ta
    custo = {3: 30, 5: 50, 7: 20}.get(tipo, 0)
    atk.energia -= custo
    startup = golpes(atk.d)[tipo][2]
    # defender: startup maior = mais tempo de reacao;
    # agarrão do Mushi fura defesa (escape 40% no normal)
    agarrao = atk.d['nome'] == 'MUSHI' and tipo in (3, 5, 7)
    if agarrao:
        defendido = rng.random() < 0.40  # escapou do agarrão
        if defendido:
            return golpes(atk.d)[tipo][1] + 0.25
    else:
        p_def = min(0.80, 0.38 + startup * 2.2)
        # chegou bem antes: o outro desiste do golpe e defende
        if abs(ca - cb) > 0.15 and outro_tipo != 0:
            p_def = min(0.88, p_def + 0.15)
        defendido = rng.random() < p_def
    tempo = golpes(atk.d)[tipo][1] + 0.35
    if defendido:
        _, quebrou = aplicar(atk, alvo, tipo, defendido=True)
        if quebrou:
            # tonto: combo gratis de abertura
            aplicar(atk, alvo, 1)
            tempo += combo_apos(rng, atk, alvo, 1) + 0.6
            return tempo
        # punicao: recuperacao do atacante depois do
        # blockstun cobre o startup do soco do defensor?
        vant = vantagem(atk.d, tipo, True)
        startup_soco_f = alvo.d['startup'][0] * 60
        if vant < -startup_soco_f and rng.random() < 0.55:
            aplicar(alvo, atk, 1)
            tempo += combo_apos(rng, alvo, atk, 1)
        return tempo
    # acertou: contra-ataque se o outro estava no startup
    escala = 1.20 if outro_tipo != 0 else 1.0
    aplicar(atk, alvo, tipo, escala)
    tempo += combo_apos(rng, atk, alvo, tipo)
    return tempo


def partida(rng, nome_a, nome_b):
    a, b = Estado(ELENCO[nome_a]), Estado(ELENCO[nome_b])
    tempo = 0.0
    while tempo < 60.0 and a.vida > 0 and b.vida > 0:
        dt = troca(rng, a, b)
        tempo += dt
        for est in (a, b):
            est.max_t = max(0.0, est.max_t - dt)
            # guarda regenera fora de pressao (aprox.)
            est.guarda = min(100.0, est.guarda + dt * 7.0)
            # Piu: cura do unico entra como troca rara
            if est.d['nome'] == 'PIU' and est.energia >= 40 \
                    and est.vida < est.d['vidaMax'] - 8 \
                    and rng.random() < 0.05:
                est.energia -= 10  # custo 20, volta 10
                est.vida = min(est.d['vidaMax'], est.vida + 4)
    if a.vida == b.vida:
        return 0.5, tempo
    return (1.0 if a.vida > b.vida else 0.0), tempo


def round_robin(partidas=400, semente=20261218):
    rng = random.Random(semente)
    vitorias = {n: 0.0 for n in NOMES}
    jogos = {n: 0 for n in NOMES}
    tempos = []
    matriz = {}
    for i, na in enumerate(NOMES):
        for nb in NOMES[i + 1:]:
            va = 0.0
            for k in range(partidas):
                # alterna o lado pra nao favorecer ninguem
                if k % 2 == 0:
                    v, t = partida(rng, na, nb)
                else:
                    v, t = partida(rng, nb, na)
                    v = 1.0 - v
                va += v
                tempos.append(t)
            matriz[(na, nb)] = va / partidas
            vitorias[na] += va
            vitorias[nb] += partidas - va
            jogos[na] += partidas
            jogos[nb] += partidas
    taxa = {n: vitorias[n] / jogos[n] for n in NOMES}
    return taxa, matriz, statistics.mean(tempos)


if __name__ == '__main__':
    print('== Frame data (frames 60Hz) ==')
    print(f"{'lutador':10} {'vida':>4} {'vel':>4} "
          f"{'soco s/a/r vantB':>20} {'chute s/a/r vantB':>20} "
          f"{'esp s/a/r vantB':>20}")
    for nome in NOMES:
        d = ELENCO[nome]
        celulas = []
        for tipo in (1, 2, 3):
            dano, dur, startup, _ = golpes(d)[tipo]
            ativo = d['ativo'][{1: 0, 2: 1}.get(tipo, 2)]
            if nome_darkness_rekka(d, tipo):
                ativo = 0.075
            recup = dur - startup - ativo
            celulas.append(
                f"{startup*60:4.1f}/{ativo*60:3.1f}/"
                f"{recup*60:4.1f} {vantagem(d, tipo, True):+5.1f}")
        print(f"{nome:10} {d['vidaMax']:4.0f} "
              f"{d['velocidade']:4.0f} " +
              ' '.join(f"{c:>20}" for c in celulas))
    print('\n== Rotas de combo (dano total) ==')
    for nome in NOMES:
        d = ELENCO[nome]
        print(f"{nome:10} 1,1,2={rota(d, [1, 1, 2]):5.1f}  "
              f"1,2,ESP={rota(d, [1, 2, 3]):5.1f}  "
              f"1,2,FORTE={rota(d, [1, 2, 5]):5.1f}  "
              + (f"  rekka ESP={rota(d, [3, 3, 3]):5.1f}  "
                 f"rekka FORTE={rota(d, [5, 5, 5]):5.1f}"
                 if nome == 'DARKNESS' else ''))
    print('\n== Quebra de guarda / energia ==')
    for nome in NOMES:
        d = ELENCO[nome]
        hs, _ = hits_quebra_guarda(d['danoSoco'])
        he, _ = hits_quebra_guarda(golpes(d)[3][0])
        print(f"{nome:10} blocks p/ quebrar: soco={hs:.0f} "
              f"especial={he:.0f}  energia/hit soco="
              f"{d['danoSoco']*0.9:.1f}")
    print('\n== Monte Carlo round-robin (400/confronto) ==')
    taxa, matriz, tempo_medio = round_robin()
    for nome in sorted(NOMES, key=lambda n: -taxa[n]):
        print(f"{nome:10} {taxa[nome]*100:5.1f}% de vitorias")
    print(f"tempo medio de round simulado: {tempo_medio:.1f}s")
    print('matriz (linha vence coluna):')
    print('          ' + ' '.join(f"{n[:4]:>5}" for n in NOMES))
    for na in NOMES:
        linha = []
        for nb in NOMES:
            if na == nb:
                linha.append('    -')
            elif (na, nb) in matriz:
                linha.append(f"{matriz[(na, nb)]*100:5.0f}")
            else:
                linha.append(f"{(1-matriz[(nb, na)])*100:5.0f}")
        print(f"{na:10}" + ' '.join(linha))
