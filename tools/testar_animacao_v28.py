#!/usr/bin/env python3
"""Testes da animacao fluida 0.28.0 (sem compilador Kotlin local).

Confere no MainActivity.kt:
1. idle/andar/correr tem dx=0 em TODOS os quadros (pe de apoio
   ancorado: interpolar nao desliza o pe);
2. hitbox so nos quadros ativos 2-3 dos golpes e constantes das
   caixas intactas (contato preservado);
3. regras do inbetween no codigo (snap startup->ativo, dx/escX
   travados no ativo, ease com hold);
4. matematica do ease/interpolacao: extremos, monotonicidade,
   hold de verdade e passo maximo por subquadro menor que o
   salto discreto antigo (fluidez medida, nao so afirmada);
5. versao 0.28.0 / versionCode 76.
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

def clip(nome_var):
    ini = KT.index(f'val {nome_var} = ClipAnim')
    fim = KT.index('\nval CLIP_', ini + 10) if '\nval CLIP_' in KT[ini+10:] else len(KT)
    # corta no fim do ClipAnim (loop = false) ou na proxima val
    trecho = KT[ini:fim]
    return trecho

def quadros(nome_var):
    trecho = clip(nome_var)
    # cada QuadroAnim(...) pode quebrar em varias linhas
    partes = re.split(r'QuadroAnim\(', trecho)[1:]
    out = []
    for parte in partes:
        pose = re.match(r'"(\w+)"', parte).group(1)
        ticks = int(re.match(r'"\w+",\s*(\d+)', parte).group(1))
        dx = re.search(r'dx = (-?[\d.]+)f', parte)
        dy = re.search(r'dy = (-?[\d.]+)f', parte)
        out.append({
            'pose': pose, 'ticks': ticks,
            'dx': float(dx.group(1)) if dx else 0.0,
            'dy': float(dy.group(1)) if dy else 0.0,
            'hit': 'hit = HIT_' in parte.split('QuadroAnim')[0],
        })
    return out

# 1) dx zerado nos ciclos de locomocao/idle
for var in ('CLIP_IDLE', 'CLIP_ANDAR', 'CLIP_CORRER'):
    qs = quadros(var)
    confere(f'{var} dx=0 em todos os quadros',
            all(q['dx'] == 0 for q in qs), f'({len(qs)} quadros)')

# 2) hitbox so nos ativos 2-3 + constantes das caixas
for var in ('CLIP_SOCO', 'CLIP_CHUTE', 'CLIP_ESPECIAL'):
    qs = quadros(var)
    hits = [i for i, q in enumerate(qs) if q['hit']]
    confere(f'{var} hitbox so nos quadros 2-3', hits == [2, 3],
            f'(hits={hits})')
for const in ('HIT_SOCO = CaixaAnim(34f, 222f, 80f, 66f)',
              'HIT_CHUTE = CaixaAnim(32f, 196f, 84f, 78f)',
              'HIT_ESP = CaixaAnim(34f, 178f, 86f, 94f)',
              'PUSH_CORPO = CaixaAnim(-40f, 0f, 80f, 252f)',
              'HURT_PE = CaixaAnim(-44f, 4f, 88f, 322f)'):
    confere(f'caixa intacta {const.split(" =")[0]}', const in KT)

# 3) regras do inbetween presentes
for trecho, nome in (
        ('val snapImpacto = ehGolpe && idxQuadro == 1', 'snap no impacto'),
        ('val ativoTravado = ehGolpe && idxQuadro in 2..3',
         'dx/escX travados no ativo'),
        ('fun easeInbetween', 'ease com hold existe'),
        ('l.fasePasso * 12.566f', 'faixas/linhas na fase do passo'),
        ('quadroAtualFrac', 'fracao do quadro'),
        ('val dxVisual = quadro.dx * FATOR_TAMANHO',
         'caixa continua discreta por quadro')):
    confere(nome, trecho in KT)

# 4) matematica do ease (replica fiel do Kotlin)
def ease(clip_nome, frac):
    hold = {'idle': 0.0, 'vitoria': 0.0, 'andar': 0.30,
            'correr': 0.30}.get(clip_nome, 0.18)
    u = min(1.0, max(0.0, (frac - hold) / (1.0 - hold)))
    return u * u * (3 - 2 * u)

for nome in ('idle', 'andar', 'correr', 'soco'):
    vals = [ease(nome, f / 100) for f in range(101)]
    confere(f'ease {nome} extremos 0->1',
            vals[0] == 0 and abs(vals[-1] - 1) < 1e-9)
    confere(f'ease {nome} monotonico',
            all(b >= a for a, b in zip(vals, vals[1:])))
confere('hold andar: pose segurada ate 30% do quadro',
        ease('andar', 0.29) == 0 and ease('andar', 0.31) > 0)

# fluidez medida: maior salto de dy por subquadro (1/8 de quadro)
# no ciclo de andar, discreto (antes) x inbetween (agora)
qs = quadros('CLIP_ANDAR')
salto_discreto = max(abs(qs[(i + 1) % len(qs)]['dy'] - q['dy'])
                     for i, q in enumerate(qs))
salto_suave = 0.0
for i, q in enumerate(qs):
    prox = qs[(i + 1) % len(qs)]['dy']
    ant = q['dy']
    for passo in range(1, 9):
        atual = q['dy'] + (prox - q['dy']) * ease('andar', passo / 8)
        salto_suave = max(salto_suave, abs(atual - ant))
        ant = atual
confere('andar: salto de dy por subquadro bem menor',
        salto_suave < salto_discreto / 2,
        f'(discreto {salto_discreto:.1f}px -> inbetween '
        f'{salto_suave:.2f}px por 1/8 de quadro)')

# 5) versao
confere('versao 0.28.0', 'versionName = "0.28.0"' in GRADLE)
confere('versionCode 76', 'versionCode = 76' in GRADLE)

# balanceamento grosseiro de chaves/parenteses fora de strings
sem_strings = re.sub(r'"(?:\\.|[^"\\])*"', '""', KT)
sem_strings = re.sub(r"'(?:\\.|[^'\\])'", "''", sem_strings)
sem_strings = re.sub(r'//[^\n]*', '', sem_strings)  # ex.: [Begin Action]
sem_strings = re.sub(r'/\*.*?\*/', '', sem_strings, flags=re.S)
for abre, fecha in (('{', '}'), ('(', ')'), ('[', ']')):
    confere(f'balanceamento {abre}{fecha}',
            sem_strings.count(abre) == sem_strings.count(fecha),
            f'({sem_strings.count(abre)} x {sem_strings.count(fecha)})')

print()
if falhas:
    print('FALHOU:', ', '.join(falhas))
    sys.exit(1)
print('todos os testes da animacao 0.28.0 passaram')
