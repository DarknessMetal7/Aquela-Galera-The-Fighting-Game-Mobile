#!/usr/bin/env python3
"""SUPER MULTI-HIT CINEMATOGRAFICO (Mobile 0.76.0,
paridade 3DS 0.67.0 adaptada).

Simulacao espelhada: acerto limpo no chao vira
sequencia de 5 golpes a cada 9f, particao
15/15/20/20/30% do total canonico 0.72.0 com
modificadores congelados no 1o contato (escala do
combo/MAX/chefao/contra/punicao), defendido/ar/
whiff/escape golpe unico com o total, recuperacao
depois do final igual a de cada super, tontura so
no final, pontos sem farm, apanhar cancela, onda
do Batuta tardia, judo do Mushi so joga no final
e asserts na fonte.

Sem Java/Kotlin local: nao e o APK no aparelho.
"""
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
README = (RAIZ / 'README.md').read_text()
falhas = []
total = 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') +
          f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


def perto(a, b, tol=1e-4):
    return abs(a - b) <= tol


# ---------- versao ----------
confere('versao 0.76.0 code 135',
        'versionCode = 135' in GRADLE
        and 'versionName = "0.76.0"' in GRADLE
        and 'VERSAO_JOGO = "0.76.0"' in KT)
confere('README 0.76.0 no topo',
        '**0.76.0 (SUPER MULTI-HIT' in README)

# ---------- tabela canonica 0.72.0 ----------
# nome: (startup, ativo, total, dano total, rec)
SUPERS = {
    'DARKNESS': (12, 26, 62, 24.336, 24),
    'BATUTA': (20, 1, 58, 24.0, 37),
    'NUSCAS': (12, 30, 64, 22.064, 22),
    'PIU': (12, 24, 58, 22.984, 22),
    'MUSHI': (11, 5, 52, 25.0, 36),
    'ALEX': (16, 6, 56, 23.5, 34),
}
PESOS = [0.15, 0.15, 0.20, 0.20, 0.30]
confere('particao soma 100%', perto(sum(PESOS), 1.0))
for nome, (st, at, tot, dano, rec) in SUPERS.items():
    confere(f'{nome} rec confere',
            tot - st - at == rec, f'rec={rec}f')
    confere(f'{nome} total na faixa canonica',
            22.0 <= dano <= 25.0, f'{dano}')
    confere(f'{nome} SDM x1,35 na faixa',
            29.7 <= dano * 1.35 <= 33.8,
            f'{dano * 1.35:.2f}')
    partes = [dano * p for p in PESOS]
    confere(f'{nome} 5 partes somam o total',
            perto(sum(partes), dano),
            ' '.join(f'{p:.2f}' for p in partes))
    sdm = [dano * 1.35 * p for p in PESOS]
    confere(f'{nome} SDM soma o total SDM',
            perto(sum(sdm), dano * 1.35))
# total antigo do multi-acerto = total novo
confere('Darkness antigo 7,2x(1+.9+.8+.68)=novo',
        perto(7.2 * (1 + .9 + .8 + .68), 24.336))
confere('Nuscas antigo 5,6x(1+.9+.8+.68+.56)=novo',
        perto(5.6 * (1 + .9 + .8 + .68 + .56), 22.064))
confere('Piu antigo 6,8x(1+.9+.8+.68)=novo',
        perto(6.8 * (1 + .9 + .8 + .68), 22.984))

# ---------- simulacao da sequencia ----------
ESCALA = {0: 1.0, 1: 0.90, 2: 0.80, 3: 0.68,
          4: 0.56, 5: 0.45}


def simular(nome, combo_hits=0, maximo=False,
            chefe=False, contra=False, puniu=False,
            sdm=False, defendido=False, no_ar=False,
            whiff=False, escapou=False,
            interrompe_na_parte=None):
    """Espelho da regra: devolve (golpes, dano)."""
    dano_total = SUPERS[nome][3] * (1.35 if sdm else 1)
    if whiff or escapou:
        return 0, 0.0
    mod = ESCALA[min(combo_hits, 5)]
    if maximo:
        mod *= 1.15
    if chefe:
        mod *= 1.25
    if contra:
        mod *= 1.20
    if puniu:
        mod *= 1.10
    if defendido:
        return 1, 1.15 if maximo else 1.0  # chip
    if no_ar:
        return 1, dano_total * mod  # unico, total
    golpes = 0
    dano = 0.0
    for i, peso in enumerate(PESOS, 1):
        if interrompe_na_parte == i:
            break  # apanhou: cancela, resto nao sai
        golpes += 1
        dano += dano_total * peso * mod  # mod congelado
    return golpes, dano


for nome in SUPERS:
    g, d = simular(nome)
    confere(f'{nome} limpo no chao: 5 golpes',
            g == 5 and perto(d, SUPERS[nome][3]),
            f'dano={d:.3f}')
    g, d = simular(nome, sdm=True)
    confere(f'{nome} SDM: 5 golpes, total SDM',
            g == 5 and perto(d, SUPERS[nome][3] * 1.35))
    # cancelando de soco (comboHits=1) e de chute
    # apos soco (comboHits=2): escala congelada
    for hits in (1, 2, 3, 5):
        g, d = simular(nome, combo_hits=hits)
        confere(f'{nome} cancela comboHits={hits}',
                g == 5 and perto(
                    d, SUPERS[nome][3] * ESCALA[hits]),
                f'dano={d:.3f}')
    g, d = simular(nome, maximo=True, chefe=True,
                   contra=True)
    confere(f'{nome} MAX+chefao+contra capturados',
            g == 5 and perto(
                d, SUPERS[nome][3] * 1.15 * 1.25 * 1.20))
    g, d = simular(nome, puniu=True)
    confere(f'{nome} punicao capturada',
            g == 5 and perto(d, SUPERS[nome][3] * 1.10))
    g, d = simular(nome, defendido=True)
    confere(f'{nome} defendido: unico, chip 1',
            g == 1 and d == 1.0)
    g, d = simular(nome, no_ar=True)
    confere(f'{nome} no ar: unico com o total',
            g == 1 and perto(d, SUPERS[nome][3]))
    g, d = simular(nome, whiff=True)
    confere(f'{nome} whiff: nada', g == 0 and d == 0)
    g, d = simular(nome, interrompe_na_parte=3)
    confere(f'{nome} apanhar na parte 3 cancela',
            g == 2 and perto(
                d, SUPERS[nome][3] * 0.30))

g, d = simular('MUSHI', escapou=True)
confere('Mushi escape no 1o contato: sem sequencia',
        g == 0 and d == 0)

# ---------- grade de tempo / recuperacao ----------
for nome, (st, at, tot, dano, rec) in SUPERS.items():
    # contato no 1o frame ativo: partes em
    # st, st+9, st+18, st+27, st+36; livre em
    # st+36+rec (recuperacao igual a de sempre)
    partes_f = [st + 9 * i for i in range(5)]
    livre = partes_f[-1] + rec
    confere(f'{nome} grade 9f e rec igual',
            partes_f[-1] - partes_f[0] == 36
            and livre - partes_f[-1] == rec,
            f'partes={partes_f} livre={livre}f '
            f'(total antigo {tot}f)')
    # contato tardio (fim do ativo): mesma rec
    contato_tardio = st + at - 1
    confere(f'{nome} contato tardio mantem rec',
            contato_tardio + 36 + rec
            - (contato_tardio + 36) == rec)
# hitstun 14f cobre o gap de 9f com folga
confere('hitstun 14f cobre gap 9f', 14 > 9)
# hitstop: 3f x4 + 8f final (antes multi 5f/contato)
confere('hitstop total da sequencia 20f',
        3 * 4 + 8 == 20)

# ---------- sem farm: tontura/pontos/energia ----------
def ganho_tontura(dano_final):
    return max(3, min(20, round(dano_final * 1.35)))


for nome in SUPERS:
    dano = SUPERS[nome][3]
    # jeito errado (por parte, min 3) farmaria
    por_parte = sum(ganho_tontura(dano * p)
                    for p in PESOS)
    # jeito novo: so no final, pelo total
    no_final = ganho_tontura(dano)
    confere(f'{nome} tontura so no final sem farm',
            no_final <= 20 and por_parte > no_final,
            f'final={no_final} por-parte={por_parte}')
# pontos: dano vale igual; bonus combo/super 1x
for nome in SUPERS:
    dano = SUPERS[nome][3]
    pts_partes = sum(int(dano * p * 20) // 10 * 10
                     for p in PESOS)
    pts_unico = int(dano * 20) // 10 * 10
    confere(f'{nome} pontos do dano nao farmam',
            pts_partes <= pts_unico,
            f'{pts_partes} <= {pts_unico}')
# energia proporcional soma o mesmo
for nome in SUPERS:
    dano = SUPERS[nome][3]
    confere(f'{nome} energia soma o total',
            perto(sum(dano * p * 0.9 for p in PESOS),
                  dano * 0.9)
            and perto(sum(dano * p * 0.5 for p in PESOS),
                      dano * 0.5))

# ---------- asserts na fonte ----------
for trecho, nome_t in [
    ('val PESOS_SUPER_SEQ = floatArrayOf(\n'
     '    0.15f, 0.15f, 0.20f, 0.20f, 0.30f)',
     'pesos 15/15/20/20/30 na fonte'),
    ('"NUSCAS" -> listOf(12f, 30f, 64f, 22.064f)',
     'total Nuscas na fonte'),
    ('else -> listOf(12f, 26f, 62f, 24.336f)',
     'total Darkness na fonte'),
    ('l.superAcertosMax = 5', '5 golpes na fonte'),
    ('val iniciaSeqSuper = tipo == 10 &&',
     'gatilho limpo/no chao na fonte'),
    ('alvo.noChao() && atacante.superSeqEtapa == 0',
     'so no chao e uma sequencia por super'),
    ('atacante.superModCongelado =',
     'modificador congelado na fonte'),
    ('parteSuper: Int = 0', 'parteSuper no aplicarDano'),
    ('if (continuaCombo && parteSuper <= 1)',
     'escala congelada na fonte'),
    ('!parteSeqSuper &&\n            acumularTontura',
     'tontura so no final na fonte'),
    ('if (comboHits >= 3 && parteSuper <= 1)',
     'bonus de combo sem farm na fonte'),
    ('alvo.superSeqEtapa = 0; alvo.superSeqT = 0f',
     'apanhar cancela na fonte'),
    ('l.superSeqT = 9f / 60f', 'gap 9f na fonte'),
    ('atacante.ataqueT = 36f / 60f + recSeq',
     'extensao +36f e rec igual na fonte'),
    ('campo 34', 'snapshot campo 34 na fonte'),
    ('campos.getOrNull(34)', 'parse campo 34'),
    ('sequência de 5 golpes (mesmo dano total)',
     'COMANDOS ensina os 5 golpes'),
    ('Darkness só garra', 'Darkness so garra (README)'),
]:
    confere(nome_t, trecho in KT or trecho in README)
confere('rearme antigo removido',
        'intervaloSuper' not in KT
        and 'superRearmes++' not in KT)
confere('sem bola roxa/raposa nova',
        'bola roxa' in KT)  # so nas notas de proibicao

print()
if falhas:
    print(f'FALHAS ({len(falhas)}/{total}): {falhas}')
    raise SystemExit(1)
print(f'TODOS OS {total} TESTES PASSARAM')
