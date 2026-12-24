#!/usr/bin/env python3
"""Testes da animacao quadro a quadro perfeita 0.49.0.

Sem compilador Kotlin local: le os clips do MainActivity.kt e
prova, com numeros:
1. contagem de quadros por clip (antes -> depois);
2. soma de ticks igual a anterior -- no clip inteiro e, nos
   golpes, POR FASE (startup/ativo/recuperacao): frame data
   intacto, so mais subquadros discretos das 30 poses aprovadas;
3. hitbox SO nos quadros ativos 3-5 dos golpes, nenhuma fora;
4. andar/correr/idle com dx=0 em todo quadro (pe nao desliza);
5. sem overshoot: a transformacao interpolada (dx/dy/escala/
   rotacao) fica sempre entre os dois quadros, em toda fracao;
6. alpha do inbetween de pose limitado (max 0,35; golpe 0,30),
   ZERO atravessando startup->ativo dos dois lados (snap), e
   continuo na fronteira dos outros quadros;
7. pular pela vy continua (sem degrau de rotacao ao varrer a
   velocidade) e pouso com progressao fundo->guarda;
8. versao 0.49.0 / versionCode 108 e caixas constantes intactas.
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

def quadros(nome_var):
    ini = KT.index(f'val {nome_var} = ClipAnim')
    fim = KT.find('\nval CLIP_', ini + 10)
    if fim < 0:
        fim = KT.index('/** Todos os clips', ini)
    trecho = KT[ini:fim]
    out = []
    for m in re.finditer(r'QuadroAnim\("(\w+)",\s*(\d+)', trecho):
        # corpo do QuadroAnim com parenteses balanceados
        i = trecho.index('(', m.start())
        prof, j = 0, i
        while True:
            if trecho[j] == '(':
                prof += 1
            elif trecho[j] == ')':
                prof -= 1
                if prof == 0:
                    break
            j += 1
        corpo = trecho[i:j + 1]
        def campo(nome, padrao):
            mm = re.search(rf'\b{nome} = (-?[\d.]+)f', corpo)
            return float(mm.group(1)) if mm else padrao
        out.append({
            'pose': m.group(1), 'ticks': int(m.group(2)),
            'dx': campo('dx', 0.0), 'dy': campo('dy', 0.0),
            'escX': campo('escX', 1.0), 'escY': campo('escY', 1.0),
            'rot': campo('rot', 0.0),
            'hit': 'hit = HIT_' in corpo,
        })
    return out

# antes (0.48.0): quadros, ticks totais; golpes: ticks por fase
ANTES = {
    'CLIP_IDLE': (6, 40), 'CLIP_ANDAR': (8, 30),
    'CLIP_CORRER': (8, 18), 'CLIP_PULAR': (5, 20),
    'CLIP_SOCO': (6, 16), 'CLIP_CHUTE': (6, 19),
    'CLIP_ESPECIAL': (6, 23), 'CLIP_APANHAR': (4, 17),
    'CLIP_BLOQUEAR': (3, 13), 'CLIP_AGACHAR': (3, 15),
    'CLIP_CAIR': (6, 36), 'CLIP_LEVANTAR': (5, 20),
    'CLIP_TAUNT': (4, 22), 'CLIP_VITORIA': (4, 26),
}
DEPOIS = {
    'CLIP_IDLE': 10, 'CLIP_ANDAR': 12, 'CLIP_CORRER': 12,
    'CLIP_PULAR': 7, 'CLIP_SOCO': 9, 'CLIP_CHUTE': 9,
    'CLIP_ESPECIAL': 9, 'CLIP_APANHAR': 6, 'CLIP_BLOQUEAR': 5,
    'CLIP_AGACHAR': 5, 'CLIP_CAIR': 8, 'CLIP_LEVANTAR': 7,
    'CLIP_TAUNT': 6, 'CLIP_VITORIA': 6,
}
FASES_ANTES = {  # (startup, ativo, recuperacao) em ticks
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

# 1+2) contagem e ticks (total e por fase) iguais aos de antes
for var, qs in CLIPS.items():
    total = sum(q['ticks'] for q in qs)
    confere(f'{var} quadros {ANTES[var][0]}->{len(qs)}',
            len(qs) == DEPOIS[var])
    confere(f'{var} ticks totais {total} == antes '
            f'{ANTES[var][1]}', total == ANTES[var][1])
    confere(f'{var} ticks desiguais estilo KOF',
            len({q["ticks"] for q in qs}) > 1,
            f'({[q["ticks"] for q in qs]})')
for var, fases in FASES_ANTES.items():
    qs = CLIPS[var]
    soma = tuple(sum(q['ticks'] for q in qs[a:b])
                 for a, b in ((0, 3), (3, 6), (6, 9)))
    confere(f'{var} ticks por fase {soma} == antes {fases}',
            soma == fases)

# 3) hitbox so nos ativos 3-5; nenhuma nos outros clips
for var, qs in CLIPS.items():
    hits = [i for i, q in enumerate(qs) if q['hit']]
    esperado = [3, 4, 5] if var in FASES_ANTES else []
    confere(f'{var} hitbox so em {esperado}', hits == esperado,
            f'(hits={hits})')

# poses: so as 30 aprovadas, e o sprite existe pros 6 lutadores
usadas = {q['pose'] for qs in CLIPS.values() for q in qs}
confere('so poses das 30 aprovadas', usadas <= POSES_30,
        f'({len(usadas)} poses usadas)')
pastas = sorted(p.name for p in
                (RAIZ / 'app/src/main/assets/sprites').iterdir())
faltando = [f'{p}/{pose}' for p in pastas for pose in usadas
            if not (RAIZ / 'app/src/main/assets/sprites' / p /
                    'skin1' / f'{pose}.png').exists()]
confere('sprite de toda pose usada existe nos 6 lutadores',
        not faltando, f'({pastas}; faltando={faltando})')

# 4) dx=0 nos ciclos (pe de apoio ancorado)
for var in ('CLIP_IDLE', 'CLIP_ANDAR', 'CLIP_CORRER'):
    confere(f'{var} dx=0 em todos os quadros',
            all(q['dx'] == 0 for q in CLIPS[var]))

# 5) sem overshoot: ease com hold (igual ao easeInbetween) +
# interpolacao linear ficam entre os extremos, sempre
def ease(clip_nome, frac):
    hold = {'idle': 0.0, 'vitoria': 0.0, 'andar': 0.30,
            'correr': 0.30, 'soco': 0.18, 'chute': 0.18,
            'especial': 0.18}.get(clip_nome, 0.15)
    u = min(1.0, max(0.0, (frac - hold) / (1 - hold)))
    return u * u * (3 - 2 * u)

NOMES = {v: v[5:].lower() for v in CLIPS}
LOOPS = {'CLIP_IDLE', 'CLIP_ANDAR', 'CLIP_CORRER',
         'CLIP_BLOQUEAR', 'CLIP_AGACHAR', 'CLIP_VITORIA'}
pior_fora = 0.0
for var, qs in CLIPS.items():
    pares = [(qs[i], qs[i + 1]) for i in range(len(qs) - 1)]
    if var in LOOPS:
        pares.append((qs[-1], qs[0]))
    for a, b in pares:
        for passo in range(101):
            e = ease(NOMES[var], passo / 100)
            for campo in ('dx', 'dy', 'escX', 'escY', 'rot'):
                v = a[campo] + (b[campo] - a[campo]) * e
                fora = max(min(a[campo], b[campo]) - v,
                           v - max(a[campo], b[campo]), 0.0)
                pior_fora = max(pior_fora, fora)
confere('sem overshoot de transformacao (111 quadros, '
        '101 fracoes/par)', pior_fora == 0.0,
        f'(pior fora={pior_fora})')
# ease monotono e extremos exatos
for nome in set(NOMES.values()):
    vals = [ease(nome, i / 100) for i in range(101)]
    confere(f'ease {nome} monotono 0->1',
            vals[0] == 0 and vals[-1] == 1 and
            all(y >= x for x, y in zip(vals, vals[1:])))

# 6) alpha do inbetween de pose: limite, snap zero, fronteira
confere('alfaMaxPose golpe 0,30 / andar-correr 0,22 / '
        'resto 0,35 no codigo',
        'ehGolpe -> 0.30f' in KT and
        'clipAtual.nome == "correr" -> 0.22f' in KT and
        'else -> 0.35f' in KT)
for trecho, nome in (
        ('val snapImpacto = ehGolpe && idxQuadro == 2',
         'snap no ultimo startup (quadro 2)'),
        ('val ativoTravado = ehGolpe && idxQuadro in 3..5',
         'dx/escX travados nos ativos 3-5'),
        ('val alfaProxPose = if (snapImpacto',
         'alpha da proxima pose ZERO no snap'),
        ('val primeiroAtivo = ehGolpe && idxQuadro == 3',
         'primeiro ativo identificado'),
        ('val alfaAntPose = if (primeiroAtivo',
         'alpha da anterior ZERO no primeiro ativo'),
        ('indiceFaseFrac(clip, 0, 3,', 'startup = quadros 0-2'),
        ('indiceFaseFrac(clip, 3, 6,', 'ativo = quadros 3-5'),
        ('indiceFaseFrac(clip, 6, 9,', 'recuperacao = quadros 6-8'),
        ('indiceFaseFrac(CLIP_APANHAR, 0, 6,', 'apanhar 6 quadros'),
        ('indiceFaseFrac(CLIP_LEVANTAR, 0, 7,', 'levantar 7'),
        ('indiceFaseFrac(CLIP_BLOQUEAR, 0, 5,', 'bloquear 5'),
        ('indiceFaseFrac(CLIP_TAUNT, 0, 6,', 'taunt 6'),
        ('indiceFaseFrac(CLIP_AGACHAR, 2, 5,',
         'pouso com progressao fundo->guarda')):
    confere(nome, trecho in KT)
# matematica do alpha: teto e continuidade na fronteira
for nome, teto in (('idle', 0.35), ('andar', 0.22),
                   ('soco', 0.30)):
    prox = [teto * ease(nome, i / 100) ** 2 for i in range(101)]
    ant = [teto * (1 - ease(nome, i / 100)) ** 2
           for i in range(101)]
    confere(f'alpha {nome} <= {teto} e continuo na fronteira '
            f'(prox fim={prox[-1]:.2f} == ant inicio='
            f'{ant[0]:.2f})',
            max(prox) <= teto and max(ant) <= teto and
            abs(prox[-1] - ant[0]) < 1e-9 and prox[0] == 0
            and ant[-1] == 0)

# 7) pular pela vy continua: varre vy e mede o maior degrau
def quadro_pular(vy):
    faixas = [(620, 900, 280), (380, 620, 240), (150, 380, 230),
              (-150, 150, 300), (-380, -150, 230),
              (-620, -380, 240)]
    for i, (lim, topo, larg) in enumerate(faixas):
        if vy > lim:
            return i, min(1.0, max(0.0, (topo - vy) / larg))
    return 6, min(1.0, max(0.0, (-620 - vy) / 280))

confere('pular sem fracao fixa 0 no codigo',
        '}, 0f) // no ar' not in KT and 'vy > 620f' in KT)
rots = [q['rot'] for q in CLIPS['CLIP_PULAR']]
anterior, maior_degrau = None, 0.0
for vy in range(1050, -1051, -1):
    i, f = quadro_pular(vy)
    prox_rot = rots[i + 1] if i + 1 < len(rots) else rots[i]
    rot = rots[i] + (prox_rot - rots[i]) * ease('pular', f)
    if anterior is not None:
        maior_degrau = max(maior_degrau, abs(rot - anterior))
    anterior = rot
confere('pular: rotacao continua varrendo vy 1050->-1050',
        maior_degrau < 0.05,
        f'(maior degrau por 1px/s = {maior_degrau:.4f} grau; '
        f'antes a pose pulava ate 3 graus no limiar)')
# pouso: progressao visita fundo (2) -> sobe (3) -> guarda (4)
ticks_pouso = [q['ticks'] for q in CLIPS['CLIP_AGACHAR'][2:5]]
visitados = []
for passo in range(101):
    pos = min(passo / 100, 0.999) * sum(ticks_pouso)
    idx = 2
    for t in ticks_pouso:
        if pos < t:
            break
        pos -= t
        idx += 1
    if not visitados or visitados[-1] != idx:
        visitados.append(idx)
confere('pouso visita quadros 2->3->4 sem voltar',
        visitados == [2, 3, 4], f'({visitados})')

# 8) versao, caixas e frame data intactos
confere('versao 0.49.0 / versionCode 108',
        'versionName = "0.49.0"' in GRADLE and
        'versionCode = 108' in GRADLE and 'Mobile 0.49.0' in KT)
for const in ('HIT_SOCO = CaixaAnim(34f, 222f, 80f, 66f)',
              'HIT_SOCO2 = CaixaAnim(34f, 226f, 68f, 58f)',
              'HIT_CHUTE = CaixaAnim(32f, 196f, 84f, 78f)',
              'HIT_CHUTE2 = CaixaAnim(32f, 202f, 72f, 68f)',
              'HIT_ESP = CaixaAnim(34f, 178f, 86f, 94f)',
              'HIT_ESP2 = CaixaAnim(34f, 186f, 74f, 84f)',
              'PUSH_CORPO = CaixaAnim(-40f, 0f, 80f, 252f)',
              'HURT_PE = CaixaAnim(-44f, 4f, 88f, 322f)',
              'durSoco: Float = 0.2500f',
              'durChute: Float = 0.4000f',
              'durEspecial: Float = 0.4833f'):
    confere(f'intacto {const.split(" =")[0]}', const in KT)

print()
if falhas:
    print(f'{len(falhas)} FALHA(S): {falhas}')
    sys.exit(1)
print('TODOS OS TESTES PASSARAM')
