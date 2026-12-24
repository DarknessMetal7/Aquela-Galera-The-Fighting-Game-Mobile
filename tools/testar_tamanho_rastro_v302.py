#!/usr/bin/env python3
"""Testes estaticos da 0.30.2: faixa de altura coerente
(Piu 0.88 -> 1.00, Batuta = Mushi 1.06), caixas/sombra/
selecao acompanhando alturaEscala e rastro do pe afilado
sem drawArc semicircular no chute/chute rodado."""
import os, re, sys

RAIZ = os.path.join(os.path.dirname(__file__), '..')
KT = open(os.path.join(
    RAIZ, 'app/src/main/java/br/com/darknessmetal7/'
    'guigofighters/MainActivity.kt')).read()
GRADLE = open(os.path.join(RAIZ, 'app/build.gradle.kts')).read()
falhas = []


def confere(nome, ok):
    print(('OK  ' if ok else 'FALHA ') + nome)
    if not ok:
        falhas.append(nome)


# Escalas por lutador (ordem da lista LUTADORES)
esperado = {'DARKNESS': 1.02, 'BATUTA': 1.06, 'NUSCAS': 1.0,
            'PIU': 1.0, 'MUSHI': 1.06, 'ALEX': 1.04,
            'ASSOMBRADO': 1.05}
for nome, esc in esperado.items():
    bloco = KT.split(f'LutadorDef("{nome}"', 1)[1][:1400]
    m = re.search(r'alturaEscala = ([\d.]+)f', bloco)
    confere(f'{nome} alturaEscala {esc}',
            bool(m) and abs(float(m.group(1)) - esc) < 1e-6)
    print(f'     {nome}: idle {round(348 * esc)}px '
          f'(348 x {esc})')
confere('Piu nao encolhe mais (sem 0.88 de altura)',
        'alturaEscala = 0.88f' not in KT)
confere('diferenca maxima da faixa <= 6%',
        max(esperado.values()) / min(esperado.values()) <= 1.06)
confere('Batuta = Mushi (igual aprovado)',
        esperado['BATUTA'] == esperado['MUSHI'])

# Acompanhamento: sprite, caixas, sombra, passada, selecao/VS
confere('sprite usa alturaEscala',
        'ALTURA_LUTADOR * s * l.def.alturaEscala' in KT)
confere('hitbox/hurtbox via caixaMundo com esc',
        KT.count('val esc = l.def.alturaEscala') >= 3)
confere('pushbox usa esc', 'PUSH_CORPO.w / 2f * esc' in KT)
confere('sombra usa alturaEscala',
        'l.def.alturaEscala\n' in KT and 'val larg = 88f' in KT)
confere('selecao/VS normalizam por alturaEscala',
        '1.466f / defEsq.alturaEscala' in KT and
        '1.121f / l.def.alturaEscala' in KT)
confere('passada/alcance usam alturaEscala',
        '* l.def.alturaEscala' in KT and
        '116f * l.def.alturaEscala' in KT)

# Rastro do pe: sem meio circulo no chute/rodado
confere('helper desenharRastroPe existe',
        'fun desenharRastroPe' in KT)
confere('rodado Nuscas/Piu usa rastro (rodado=true)',
        'l.def.aura, rodado = true' in KT)
confere('chute generico usa rastro (rodado=false)',
        'l.def.aura, rodado = false' in KT)
confere('sem drawArc de 150 graus (meio circulo)',
        '-70f, 150f' not in KT)
trecho = KT.split('fun desenharRastroPe', 1)[1][:4200]
confere('rastro sem drawArc', 'drawArc' not in trecho)
confere('rastro segmentado com fade',
        'segmentos = 16' in trecho and 'fade' in trecho)
confere('rastro com speedlines e ponta no pe',
        'Speedlines' in trecho and 'Ponta fina no pe' in trecho)
confere('raio cresce cauda->ponta (nao e circulo)',
        'raioIni' in trecho and 'raioFim' in trecho)

confere('versao 0.30.2 / code 81',
        'versionName = "0.30.2"' in GRADLE and
        'versionCode = 81' in GRADLE)
confere('cabecalho 0.30.2', 'Mobile 0.30.2' in KT)

print('\n' + ('TODOS PASSANDO' if not falhas
              else f'FALHAS: {falhas}'))
sys.exit(1 if falhas else 0)
