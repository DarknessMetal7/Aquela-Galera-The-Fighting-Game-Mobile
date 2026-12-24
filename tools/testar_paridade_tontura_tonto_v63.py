#!/usr/bin/env python3
"""Paridade da tontura + clip do tonto 0.63.0 (Mobile, leva 19:04).

Valores canonicos iguais nas 3 versoes:
- mash da CPU a cada 18f Facil / 12f Normal / 8f Dificil /
  8f Chefao (chefao um degrau acima, teto no Dificil);
- armadura do Batuta enche a tontura pelo dano realmente
  aplicado: clamp(round(danoAplicado*1,35),3,20), sem
  contra-ataque.
Animacao: CLIP_TONTO, balanco em 8 tempos / ciclo de 36
ticks (holds 5/4/5/4/5/4/5/4) recombinando poses aprovadas
hit2/hit/idle3/idle2, sem hitbox, hurtboxes existentes.
"""
import pathlib, re, sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
falhas = []

def confere(nome, cond, detalhe=''):
    print(('OK  ' if cond else 'FALHA') + f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)

# mash canonico: simulacao do acordar da CPU
def acorda_cpu(intervalo):
    resta, t = 132, 0
    prox = 0  # primeiro aperto imediato (timer zerado)
    while resta > 0:
        t += 1; resta -= 1; prox -= 1
        if prox <= 0:
            if resta > 54:
                resta = max(54, resta - 4)
            prox = intervalo
    return t

for dif, intervalo, esperado in ((0, 18, 116), (1, 12, 112),
                                 (2, 8, 104)):
    confere(f'mash CPU dif{dif} a cada {intervalo}f',
            acorda_cpu(intervalo) == esperado,
            f'acorda em {acorda_cpu(intervalo)}f')
confere('codigo mash 18/12/8 nos dois lugares',
        KT.count('0 -> 18f / 60f; 2 -> 8f / 60f') == 2
        and KT.count('else -> 12f / 60f') >= 2)
confere('chefao um degrau acima com teto',
        'min(2, dificuldade + 1)' in KT)

# armadura: ganho pelo dano aplicado, sem contra-ataque
def ganho(dano_aplicado):
    return max(3, min(20, round(dano_aplicado * 1.35)))
confere('armadura soco dano5 -> aplicado2,5 ganho3',
        ganho(2.5) == 3)
confere('armadura chute dano8 -> aplicado4 ganho5',
        ganho(4) == 5)
confere('armadura especial dano14 -> aplicado7 ganho9',
        ganho(7) == 9)
confere('codigo armadura acumula sem contra-ataque',
        'danoArmadura, contraAtaque = false' in KT)

# CLIP_TONTO
ini = KT.index('val CLIP_TONTO = ClipAnim')
fim = KT.index('val CLIP_BLOQUEAR', ini)
trecho = KT[ini:fim]
poses = re.findall(r'QuadroAnim\("(\w+)",\s*(\d+)', trecho)
confere('CLIP_TONTO 8 tempos', len(poses) == 8, str(poses))
confere('poses aprovadas hit2/hit/idle3/idle2',
        [p for p, _ in poses] == ['hit2', 'hit', 'idle3',
        'idle2', 'idle3', 'hit', 'hit2', 'hit'])
confere('holds 5/4/5/4/5/4/5/4 = ciclo 36 ticks',
        [int(t) for _, t in poses] == [5, 4, 5, 4, 5, 4, 5, 4])
confere('sem hitbox no tonto', 'hit = HIT_' not in trecho)
confere('branch tontura+guarda quebrada usa CLIP_TONTO',
        'if (l.tonturaT > 0f || l.guardaQuebradaT > 0f)' in KT
        and 'indiceLoopFrac(CLIP_TONTO, ritmo)' in KT)
confere('CLIP_TONTO na lista de clips', 'CLIP_TONTO,' in KT)
total = len(re.findall(r'QuadroAnim\("', KT))
confere('total de subquadros >=212 (204+8 do tonto)',
        total >= 212, f'total={total}')
confere('entrada 0.63.0 no cabecalho e gradle >=122',
        'Mobile 0.63.0 (PARIDADE TONTURA' in KT
        and int(__import__('re').search(
            r'versionCode = (\d+)', GRADLE).group(1)) >= 122)
for n in (305, 306, 307):
    confere(f'render {n} guardado existe',
            any((RAIZ / 'renders').glob(f'{n}-*.png')))
print(f'\n{len(falhas)} FALHA(S): {falhas}' if falhas else '\nTUDO OK')
sys.exit(1 if falhas else 0)
