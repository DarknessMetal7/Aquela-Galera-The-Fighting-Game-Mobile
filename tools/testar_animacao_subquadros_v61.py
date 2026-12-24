#!/usr/bin/env python3
"""Testes da animacao quadro a quadro fino 0.61.0 (Mobile).

Sem compilador Kotlin local: le os clips do MainActivity.kt e
simula a logica, provando:
1. clips 155 -> 190 subquadros das MESMAS 30 poses aprovadas
   (nenhum sprite novo, nenhuma pose inventada);
2. soma de ticks igual a da 0.60.0 -- clip inteiro e, nos
   golpes, POR FASE (startup/ativo/recuperacao 5+5+5):
   frame data, dano e PvP intactos, so mais subquadros;
3. hitbox SO nos 5 quadros ativos (5-9) dos golpes;
4. andar/correr/idle dx=0 em todo quadro (pe nao desliza);
5. hurtboxes so as que ja existiam na 0.60.0;
6. indices de fase no codigo coerentes com os novos tamanhos
   (golpe 0-5/5-10/10-15, snap no quadro 4, ativo 5..9,
   taunt/apanhar 11, levantar 12, bloquear 10, agachar
   pre-pulo 0-5 e pouso 4-9, pular 12 faixas de vy);
7. curva por fase sem overshoot (antecipacao ease-in,
   recuperacao ease-out, valores em 0..1);
8. transicao entre estados assenta mesmo com a mesma pose
   (cancel na pose de preparo), sem fantasma duplicado;
9. movimento secundario em 18 faixas com as 5 de cima
   (rosto) travadas e perfil por personagem;
10. simulacao de fluidez: o maior degrau de transformacao
    entre subquadros vizinhos diminuiu vs 0.60.0;
11. versao 0.61.0/code 120 coerente.
"""
import math, pathlib, re, sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
falhas = []

def confere(nome, cond, detalhe=''):
    print(('OK  ' if cond else 'FALHA') + f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)

def quadros(nome_var):
    ini = KT.index(f'val {nome_var} = ClipAnim')
    ab = KT.index('ClipAnim(', ini) + len('ClipAnim')
    prof, j = 0, ab
    while True:
        if KT[j] == '(':
            prof += 1
        elif KT[j] == ')':
            prof -= 1
            if prof == 0:
                break
        j += 1
    trecho = KT[ini:j + 1]
    out = []
    for m in re.finditer(r'QuadroAnim\("(\w+)",\s*(\d+)', trecho):
        i = trecho.index('(', m.start())
        prof, k = 0, i
        while True:
            if trecho[k] == '(':
                prof += 1
            elif trecho[k] == ')':
                prof -= 1
                if prof == 0:
                    break
            k += 1
        corpo = trecho[i:k + 1]
        def campo(nome, padrao):
            mm = re.search(rf'\b{nome} = (-?[\d.]+)f', corpo)
            return float(mm.group(1)) if mm else padrao
        mh = re.search(r'hurt = (CaixaAnim\([^)]*\)|'
                       r'\w+(?:\.copy\([^)]*\))?)', corpo)
        out.append({
            'pose': m.group(1), 'ticks': int(m.group(2)),
            'dx': campo('dx', 0.0), 'dy': campo('dy', 0.0),
            'escX': campo('escX', 1.0), 'escY': campo('escY', 1.0),
            'rot': campo('rot', 0.0),
            'hit': 'hit = HIT_' in corpo,
            'hurt': re.sub(r'\s+', '', mh.group(1)) if mh else '',
        })
    return out

# 0.60.0: quadros e ticks totais por clip
ANTES = {
    'CLIP_IDLE': (14, 40), 'CLIP_ANDAR': (16, 30),
    'CLIP_CORRER': (16, 18), 'CLIP_PULAR': (10, 20),
    'CLIP_SOCO': (12, 16), 'CLIP_CHUTE': (12, 19),
    'CLIP_ESPECIAL': (12, 23), 'CLIP_APANHAR': (9, 17),
    'CLIP_BLOQUEAR': (8, 13), 'CLIP_AGACHAR': (7, 15),
    'CLIP_CAIR': (11, 36), 'CLIP_LEVANTAR': (10, 20),
    'CLIP_TAUNT': (9, 22), 'CLIP_VITORIA': (9, 26),
}
DEPOIS = {
    'CLIP_IDLE': 18, 'CLIP_ANDAR': 20, 'CLIP_CORRER': 18,
    'CLIP_PULAR': 12, 'CLIP_SOCO': 15, 'CLIP_CHUTE': 15,
    'CLIP_ESPECIAL': 15, 'CLIP_APANHAR': 11,
    'CLIP_BLOQUEAR': 10, 'CLIP_AGACHAR': 9, 'CLIP_CAIR': 13,
    'CLIP_LEVANTAR': 12, 'CLIP_TAUNT': 11, 'CLIP_VITORIA': 11,
}
FASES_ANTES = {  # ticks startup/ativo/recuperacao na 0.60.0
    'CLIP_SOCO': (6, 5, 5), 'CLIP_CHUTE': (7, 6, 6),
    'CLIP_ESPECIAL': (9, 7, 7),
}
POSES_30 = {
    'agachar', 'agachar2', 'andar', 'andar2', 'andar3',
    'bloquear', 'bloquear2', 'cair', 'cair2', 'chute', 'chute2',
    'correr', 'correr2', 'correr3', 'especial', 'especial2',
    'hit', 'hit2', 'idle', 'idle2', 'idle3', 'levantar',
    'pular', 'pular2', 'soco', 'soco2', 'taunt', 'taunt2',
    'vitoria', 'vitoria2',
}
CLIPS = {v: quadros(v) for v in ANTES}
total_antes = sum(v[0] for v in ANTES.values())
total_depois = sum(len(qs) for qs in CLIPS.values())
confere(f'subquadros {total_antes} -> {total_depois}',
        total_antes == 155 and total_depois == 190)

for var, qs in CLIPS.items():
    total = sum(q['ticks'] for q in qs)
    confere(f'{var} quadros {ANTES[var][0]}->{len(qs)}',
            len(qs) == DEPOIS[var])
    confere(f'{var} ticks totais {total} == 0.60.0 '
            f'{ANTES[var][1]}', total == ANTES[var][1])
    confere(f'{var} so poses aprovadas',
            all(q['pose'] in POSES_30 for q in qs))
    confere(f'{var} ticks >= 1', all(q['ticks'] >= 1 for q in qs))

for var, fases in FASES_ANTES.items():
    qs = CLIPS[var]
    soma = tuple(sum(q['ticks'] for q in qs[a:b])
                 for a, b in ((0, 5), (5, 10), (10, 15)))
    confere(f'{var} ticks por fase {soma} == antes {fases}',
            soma == fases)
    confere(f'{var} hitbox so nos ativos 5-9',
            [i for i, q in enumerate(qs) if q['hit']] ==
            [5, 6, 7, 8, 9])
for var in ('CLIP_IDLE', 'CLIP_ANDAR', 'CLIP_CORRER'):
    confere(f'{var} dx=0 em todo quadro (pe plantado)',
            all(q['dx'] == 0 for q in CLIPS[var]))
confere('andar/correr metades simetricas (2 passos iguais)',
        [q['pose'] for q in CLIPS['CLIP_ANDAR'][:10]] ==
        [q['pose'] for q in CLIPS['CLIP_ANDAR'][10:]] and
        [q['pose'] for q in CLIPS['CLIP_CORRER'][:9]] ==
        [q['pose'] for q in CLIPS['CLIP_CORRER'][9:]])
confere('agachar fundo no quadro 4 (pre-pulo/pouso)',
        CLIPS['CLIP_AGACHAR'][4]['pose'] == 'agachar')

# hurtboxes: so expressoes que ja existiam (padrao conhecido)
confere('hurtboxes so das familias ja existentes',
        all(re.fullmatch(
            r'(HURT_(PE|AGACHADO|AR|CAIDO|GUARDA)'
            r'(\.copy\([^)]*\))?|CaixaAnim\([^)]*\)|)',
            q['hurt']) for qs in CLIPS.values() for q in qs))

# indices de fase no codigo
for trecho, nome in [
    ('indiceFaseFrac(clip, 0, 5,', 'startup quadros 0-4'),
    ('indiceFaseFrac(clip, 5, 10,', 'ativo quadros 5-9'),
    ('indiceFaseFrac(clip, 10, 15,', 'recuperacao 10-14'),
    ('snapImpacto = ehGolpe && idxQuadro == 4', 'snap no 4'),
    ('ativoTravado = ehGolpe && idxQuadro in 5..9',
     'ativo travado 5..9'),
    ('primeiroAtivo = ehGolpe && idxQuadro == 5',
     'primeiro ativo 5'),
    ('CLIP_TAUNT, 0, 11,', 'taunt 11'),
    ('CLIP_LEVANTAR, 0, 12,', 'levantar 12'),
    ('CLIP_BLOQUEAR, 0, 10,', 'bloquear 10'),
    ('CLIP_AGACHAR, 0, 5,', 'pre-pulo 0-4'),
    ('CLIP_AGACHAR, 4, 9,', 'pouso 4-8'),
]:
    confere(f'codigo: {nome}', trecho in KT)
confere('codigo: apanhar 11 (hitstun e tonto)',
        KT.count('CLIP_APANHAR, 0, 11,') == 2)
confere('codigo: pular 12 faixas de vy',
        'vy > -480f -> 10' in KT and 'else -> 11' in KT)
confere('sem indice velho de golpe (4..7 / 8, 12)',
        'idxQuadro in 4..7' not in KT and
        'indiceFaseFrac(clip, 8, 12,' not in KT)

# curva por fase sem overshoot
def ease(u, idx):
    if idx in range(0, 5):
        return u * u
    if idx >= 10:
        return 1 - (1 - u) ** 2
    return u * u * (3 - 2 * u)
confere('ease por fase em 0..1 e monotona (sem overshoot)',
        all(0 <= ease(u / 20, i) <= 1 and
            ease(u / 20, i) <= ease((u + 1) / 20, i) + 1e-9
            for i in range(15) for u in range(20)))
confere('codigo: ease-in antecipacao / ease-out recuperacao',
        'ehGolpe && idx in 0..4 -> u * u' in KT and
        'ehGolpe && idx >= 10' in KT)

# transicao mesma pose
confere('transicao assenta mesmo com a mesma pose',
        'l.animPoseAnterior != quadro.pose' not in KT and
        'l.animPoseTransicao ==\n                    quadro.pose) 0f'
        in KT)
confere('impacto continua SNAP (apanhar/cair sem blend)',
        'clipAtual.nome == "apanhar"' in KT and
        'impactoSnap' in KT)

# movimento secundario
confere('secundario em 18 faixas, topo 5 travado',
        'val faixas = 18' in KT and 'if (f < 5) 0f' in KT)
for nome in ('DARKNESS', 'BATUTA', 'NUSCAS', 'PIU', 'ALEX'):
    confere(f'perfil de secundario {nome}',
            f'"{nome}" ->' in KT.split('perfilFaixa')[1][:600])
confere('Assombrado herda com mais atraso',
        'if (l.assombrado) 1.15f' in KT)
# peso das faixas: rosto 0, meio > 0, pes 0
pesos = [0 if f < 5 else math.sin(math.pi * (f - 4) / 13)
         for f in range(18)]
confere('peso faixas: rosto 0, meio alto, pes 0',
        all(p == 0 for p in pesos[:5]) and
        max(pesos) > 0.95 and abs(pesos[-1]) < 0.01)

# fluidez: maior degrau de dx/rot entre vizinhos (fora do
# snap startup->ativo, que e intencional) menor que o teto
# da 0.60.0 (dx ate ~5,5 no startup do soco; agora ~2)
for var in ('CLIP_SOCO', 'CLIP_CHUTE', 'CLIP_ESPECIAL'):
    qs = CLIPS[var]
    degraus = [abs(qs[i + 1]['dx'] - qs[i]['dx'])
               for i in range(len(qs) - 1) if i != 4]
    confere(f'{var} maior degrau dx fora do snap '
            f'{max(degraus):.2f} <= 4.1', max(degraus) <= 4.1)
for var in ('CLIP_IDLE', 'CLIP_ANDAR', 'CLIP_CORRER'):
    qs = CLIPS[var]
    # correr: o degrau na troca de passo (i=8, pouso do
    # contato dy -4 -> 0) e intencional, igual a 0.60.0
    degraus = [abs(qs[i + 1]['dy'] - qs[i]['dy'])
               for i in range(len(qs) - 1)
               if not (var == 'CLIP_CORRER' and i == 8)]
    teto = 2.7 if var == 'CLIP_CORRER' else 2.2  # antes 3,0
    confere(f'{var} maior degrau dy {max(degraus):.2f} '
            f'<= {teto}', max(degraus) <= teto)

# versao coerente
confere('versao 0.61.0/code 120',
        'versionCode = 120' in GRADLE and
        'versionName = "0.61.0"' in GRADLE and
        'VERSAO_JOGO = "0.61.0"' in KT)
confere('Darkness so garra / sem bola roxa (texto do jogo)',
        'Darkness so garra' in KT)

print()
if falhas:
    print(f'{len(falhas)} FALHA(S): {falhas}')
    sys.exit(1)
print('TODOS OS TESTES DA ANIMACAO 0.61.0 PASSARAM')
