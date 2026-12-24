#!/usr/bin/env python3
"""Testes da animacao quadro a quadro + transicoes 0.60.0.

Sem compilador Kotlin local: le os clips do MainActivity.kt e
simula a logica de transicao entre estados, provando:
1. clips 111 -> 155 subquadros das MESMAS 30 poses aprovadas;
2. soma de ticks igual a de antes -- clip inteiro e, nos
   golpes, POR FASE (startup/ativo/recuperacao): frame data
   intacto, so mais subquadros;
3. hitbox SO nos 4 quadros ativos (4-7) dos golpes;
4. andar/correr/idle dx=0 em todo quadro (pe nao desliza);
5. sem overshoot na interpolacao nem no assentamento da
   transicao entre estados;
6. alpha do inbetween limitado e ZERO no snap
   startup->ativo dos dois lados;
7. transicao entre estados cobre levantar->guarda, pouso,
   dash/backdash, hit->guarda, bloqueio->guarda,
   agachar<->em pe, taunt/vitoria e cancel golpe->golpe,
   com alpha max 0,28 apagando atras; impacto (apanhar/
   cair/bloqueio no contato) continua SNAP sem blend;
8. virada no chao neutro com squash <=14% em 0,09s;
9. movimento secundario: 3 faixas do topo (rosto) com dx=0;
10. versao 0.60.0/code 119, caixas e frame data intactos,
    hurtboxes so as que ja existiam.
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
    fim = KT.find('\nval CLIP_', ini + 10)
    if fim < 0:
        fim = KT.index('/** Todos os clips', ini)
    trecho = KT[ini:fim]
    out = []
    for m in re.finditer(r'QuadroAnim\("(\w+)",\s*(\d+)', trecho):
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

# antes (0.59.0): quadros, ticks totais; golpes: ticks/fase
ANTES = {
    'CLIP_IDLE': (10, 40), 'CLIP_ANDAR': (12, 30),
    'CLIP_CORRER': (12, 18), 'CLIP_PULAR': (7, 20),
    'CLIP_SOCO': (9, 16), 'CLIP_CHUTE': (9, 19),
    'CLIP_ESPECIAL': (9, 23), 'CLIP_APANHAR': (6, 17),
    'CLIP_BLOQUEAR': (5, 13), 'CLIP_AGACHAR': (5, 15),
    'CLIP_CAIR': (8, 36), 'CLIP_LEVANTAR': (7, 20),
    'CLIP_TAUNT': (6, 22), 'CLIP_VITORIA': (6, 26),
}
DEPOIS = {
    'CLIP_IDLE': 14, 'CLIP_ANDAR': 16, 'CLIP_CORRER': 16,
    'CLIP_PULAR': 10, 'CLIP_SOCO': 12, 'CLIP_CHUTE': 12,
    'CLIP_ESPECIAL': 12, 'CLIP_APANHAR': 9, 'CLIP_BLOQUEAR': 8,
    'CLIP_AGACHAR': 7, 'CLIP_CAIR': 11, 'CLIP_LEVANTAR': 10,
    'CLIP_TAUNT': 9, 'CLIP_VITORIA': 9,
}
FASES_ANTES = {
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
        total_antes == 111 and total_depois == 155)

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
                 for a, b in ((0, 4), (4, 8), (8, 12)))
    confere(f'{var} ticks por fase {soma} == antes {fases}',
            soma == fases)

for var, qs in CLIPS.items():
    hits = [i for i, q in enumerate(qs) if q['hit']]
    esperado = [4, 5, 6, 7] if var in FASES_ANTES else []
    confere(f'{var} hitbox so em {esperado}', hits == esperado,
            f'(hits={hits})')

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

for var in ('CLIP_IDLE', 'CLIP_ANDAR', 'CLIP_CORRER'):
    confere(f'{var} dx=0 em todos os quadros',
            all(q['dx'] == 0 for q in CLIPS[var]))

# hurtboxes: nenhuma caixa nova, so as que ja existiam
HURT_ANTES = {
    '', 'HURT_PE', 'HURT_AGACHADO', 'HURT_GUARDA', 'HURT_CAIDO',
    'HURT_PE.copy(h=319f)', 'HURT_PE.copy(h=309f)',
    'HURT_PE.copy(h=302f)', 'HURT_PE.copy(h=316f)',
    'HURT_PE.copy(h=318f)', 'HURT_PE.copy(h=308f)',
    'HURT_PE.copy(h=313f)', 'HURT_PE.copy(h=310f)',
    'HURT_PE.copy(x=-46f,h=302f)','HURT_PE.copy(x=-46f,h=304f)',
    'HURT_PE.copy(x=-46f,h=306f)','HURT_PE.copy(x=-46f,h=312f)',
    'HURT_PE.copy(x=-46f,h=311f)','HURT_PE.copy(x=-46f,h=309f)',
    'HURT_PE.copy(x=-40f,h=304f)',
    'HURT_PE.copy(x=-32f,h=306f)','HURT_PE.copy(x=-45f,h=308f)',
    'HURT_PE.copy(x=-45f,h=306f)','HURT_PE.copy(x=-45f,h=314f)',
    'HURT_PE.copy(x=-47f,h=307f)','HURT_PE.copy(x=-47f,h=305f)',
    'HURT_PE.copy(x=-47f,h=306f)','HURT_PE.copy(x=-47f,h=310f)',
    'HURT_PE.copy(x=-47f)','HURT_PE.copy(x=-48f,h=308f)',
    'HURT_PE.copy(x=-48f,h=306f)','HURT_PE.copy(x=-48f,w=90f,h=306f)',
    'HURT_PE.copy(x=-52f,w=92f,h=302f)',
    'HURT_PE.copy(x=-51f,w=92f,h=303f)',
    'HURT_PE.copy(x=-50f,w=92f,h=304f)',
    'HURT_PE.copy(x=-49f,w=91f,h=305f)',
    'HURT_PE.copy(x=-54f,w=94f,h=190f)',
    'HURT_AR.copy(y=30f,h=282f)', 'HURT_AR.copy(y=27f,h=284f)',
    'HURT_AR.copy(y=25f)', 'HURT_AR.copy(y=19f)',
    'HURT_AR.copy(y=16f)', 'HURT_AR.copy(y=14f)',
    'HURT_AR.copy(y=10f)',
    'HURT_GUARDA.copy(x=-50f)', 'HURT_GUARDA.copy(x=-46f)',
    'HURT_GUARDA.copy(h=312f)', 'HURT_GUARDA.copy(h=308f)',
    'HURT_AGACHADO.copy(h=202f)', 'HURT_AGACHADO.copy(h=198f)',
    'HURT_CAIDO.copy(h=66f)', 'HURT_CAIDO.copy(h=58f)',
    'CaixaAnim(-68f,6f,132f,150f)',
    'CaixaAnim(-78f,8f,150f,128f)',
    'CaixaAnim(-88f,4f,172f,92f)',
    'CaixaAnim(-58f,2f,116f,74f)',
    'CaixaAnim(-56f,3f,110f,96f)',
    'CaixaAnim(-54f,4f,104f,118f)',
    'CaixaAnim(-52f,5f,100f,140f)',
    'CaixaAnim(-50f,4f,100f,172f)',
}
novas = {q['hurt'] for qs in CLIPS.values() for q in qs} - HURT_ANTES
confere('nenhuma hurtbox nova nos clips', not novas,
        f'(novas={novas})')

# sem overshoot com o ease novo (holds mais finos)
def ease(clip_nome, frac):
    hold = {'idle': 0.0, 'vitoria': 0.0, 'andar': 0.22,
            'correr': 0.22, 'soco': 0.12, 'chute': 0.12,
            'especial': 0.12}.get(clip_nome, 0.10)
    u = min(1.0, max(0.0, (frac - hold) / (1 - hold)))
    return u * u * (3 - 2 * u)

NOMES = {v: v[5:].lower() for v in CLIPS}
LOOPS = {'CLIP_IDLE', 'CLIP_ANDAR', 'CLIP_CORRER',
         'CLIP_BLOQUEAR', 'CLIP_AGACHAR', 'CLIP_VITORIA'}
pior_fora, maior_degrau_dx = 0.0, 0.0
for var, qs in CLIPS.items():
    pares = [(qs[i], qs[i + 1]) for i in range(len(qs) - 1)]
    if var in LOOPS:
        pares.append((qs[-1], qs[0]))
    for a, b in pares:
        if not (var in FASES_ANTES and
                qs.index(b) == 4 if b in qs else False):
            maior_degrau_dx = max(maior_degrau_dx,
                                  abs(b['dx'] - a['dx']))
        for passo in range(101):
            e = ease(NOMES[var], passo / 100)
            for campo in ('dx', 'dy', 'escX', 'escY', 'rot'):
                v = a[campo] + (b[campo] - a[campo]) * e
                fora = max(min(a[campo], b[campo]) - v,
                           v - max(a[campo], b[campo]), 0.0)
                pior_fora = max(pior_fora, fora)
confere('sem overshoot de transformacao (155 quadros, '
        '101 fracoes/par)', pior_fora == 0.0,
        f'(pior fora={pior_fora})')

# alpha do inbetween: teto novo, snap zero, fronteira continua
for trecho, nome in (
        ('val snapImpacto = ehGolpe && idxQuadro == 3',
         'snap no ultimo startup (quadro 3)'),
        ('val ativoTravado = ehGolpe && idxQuadro in 4..7',
         'dx/escX travados nos ativos 4-7'),
        ('val alfaProxPose = if (snapImpacto',
         'alpha da proxima pose ZERO no snap'),
        ('val primeiroAtivo = ehGolpe && idxQuadro == 4',
         'primeiro ativo identificado'),
        ('val alfaAntPose = if (primeiroAtivo',
         'alpha da anterior ZERO no primeiro ativo'),
        ('ehGolpe -> 0.26f', 'alfaMaxPose golpe 0,26'),
        ('clipAtual.nome == "correr" -> 0.18f',
         'alfaMaxPose andar/correr 0,18'),
        ('else -> 0.30f', 'alfaMaxPose resto 0,30'),
        ('indiceFaseFrac(clip, 0, 4,', 'startup = quadros 0-3'),
        ('indiceFaseFrac(clip, 4, 8,', 'ativo = quadros 4-7'),
        ('indiceFaseFrac(clip, 8, 12,',
         'recuperacao = quadros 8-11'),
        ('indiceFaseFrac(CLIP_APANHAR, 0, 9,', 'apanhar 9'),
        ('indiceFaseFrac(CLIP_LEVANTAR, 0, 10,', 'levantar 10'),
        ('indiceFaseFrac(CLIP_BLOQUEAR, 0, 8,', 'bloquear 8'),
        ('indiceFaseFrac(CLIP_TAUNT, 0, 9,', 'taunt 9'),
        ('indiceFaseFrac(CLIP_AGACHAR, 0, 3,',
         'pre-pulo desce em 3'),
        ('indiceFaseFrac(CLIP_AGACHAR, 3, 7,',
         'pouso fundo->guarda em 4')):
    confere(nome, trecho in KT)
for nome, teto in (('idle', 0.30), ('andar', 0.18),
                   ('soco', 0.26)):
    prox = [teto * ease(nome, i / 100) ** 2 for i in range(101)]
    ant = [teto * (1 - ease(nome, i / 100)) ** 2
           for i in range(101)]
    confere(f'alpha {nome} <= {teto} e continuo na fronteira',
            max(prox) <= teto and max(ant) <= teto and
            abs(prox[-1] - ant[0]) < 1e-9 and prox[0] == 0
            and ant[-1] == 0)

# pular pela vy continua em 10 faixas
def quadro_pular(vy):
    faixas = [(720, 900, 180), (560, 720, 160), (400, 560, 160),
              (240, 400, 160), (80, 240, 160), (-80, 80, 160),
              (-240, -80, 160), (-400, -240, 160),
              (-560, -400, 160)]
    for i, (lim, topo, larg) in enumerate(faixas):
        if vy > lim:
            return i, min(1.0, max(0.0, (topo - vy) / larg))
    return 9, min(1.0, max(0.0, (-560 - vy) / 340))

confere('pular 10 faixas de vy no codigo',
        'vy > 720f' in KT and 'vy > -560f' in KT)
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
        f'(maior degrau/1px/s = {maior_degrau:.4f} grau)')

# pouso visita fundo(3)->sobe(4,5)->guarda(6)
ticks_pouso = [q['ticks'] for q in CLIPS['CLIP_AGACHAR'][3:7]]
visitados = []
for passo in range(101):
    pos = min(passo / 100, 0.999) * sum(ticks_pouso)
    idx = 3
    for t in ticks_pouso:
        if pos < t:
            break
        pos -= t
        idx += 1
    if not visitados or visitados[-1] != idx:
        visitados.append(idx)
confere('pouso visita quadros 3->4->5->6 sem voltar',
        visitados == [3, 4, 5, 6], f'({visitados})')

# ---- simulacao da TRANSICAO ENTRE ESTADOS (espelho do Kotlin) ----
def duracao_transicao(destino, eh_golpe):
    if destino == 'levantar':
        return 0.14
    if destino == 'pular':
        return 0.07
    if destino == 'agachar':
        return 0.08
    if eh_golpe:
        return 0.09
    return 0.11

def transicao(origem, destino, bloqueio_contato=False,
              salto=False, cancel_mesmo_clip=False):
    """Retorna (duracao, alfa_max) ou None se snap/sem blend."""
    eh_golpe = destino in ('soco', 'chute', 'especial')
    impacto = destino in ('apanhar', 'cair') or (
        destino == 'bloquear' and bloqueio_contato)
    if salto or impacto:
        return None
    if origem == destino and not cancel_mesmo_clip:
        return None
    return duracao_transicao(destino, eh_golpe), 0.28

COBERTURA = [
    ('levantar', 'idle', 'levantar->guarda'),
    ('pular', 'agachar', 'pouso'),
    ('idle', 'correr', 'dash pra frente'),
    ('idle', 'andar', 'backdash/recuar'),
    ('correr', 'idle', 'parar de correr'),
    ('apanhar', 'idle', 'hit->recuperacao/guarda'),
    ('bloquear', 'idle', 'bloqueio->guarda'),
    ('idle', 'agachar', 'em pe->agachar'),
    ('agachar', 'idle', 'agachar->em pe'),
    ('idle', 'taunt', 'guarda->taunt'),
    ('taunt', 'idle', 'taunt->guarda'),
    ('idle', 'vitoria', 'guarda->vitoria'),
    ('soco', 'chute', 'cancel soco->chute'),
    ('chute', 'especial', 'cancel chute->especial'),
    ('cair', 'levantar', 'chao->levantar'),
    ('agachar', 'pular', 'pre-pulo->pulo'),
    ('idle', 'soco', 'guarda->startup da garra/soco'),
    ('andar', 'idle', 'andar->parar'),
]
for origem, destino, nome in COBERTURA:
    r = transicao(origem, destino)
    confere(f'transicao {nome} tem blend',
            r is not None and 0.07 <= r[0] <= 0.14 and
            r[1] == 0.28, f'({r})')
confere('cancel mesmo clip (soco->soco) tem blend',
        transicao('soco', 'soco', cancel_mesmo_clip=True)
        is not None)
for origem, destino, nome, kw in (
        ('idle', 'apanhar', 'entrar apanhar = SNAP impacto', {}),
        ('soco', 'cair', 'entrar cair = SNAP impacto', {}),
        ('idle', 'bloquear', 'bloquear no contato = SNAP',
         {'bloqueio_contato': True}),
        ('idle', 'andar', 'salto de tempo/posicao cancela',
         {'salto': True})):
    confere(nome, transicao(origem, destino, **kw) is None)
confere('segurar guarda (bloquear sem contato) tem blend',
        transicao('idle', 'bloquear') is not None)

# alpha do blend apaga monotonicamente e assentamento sem
# overshoot (dx entre anterior e atual, sempre)
pior = 0.0
for prog_i in range(101):
    prog = prog_i / 100
    resto = 1 - prog
    alfa = 0.28 * resto * resto
    assert 0 <= alfa <= 0.28
    for dx_ant, dx_atual in ((16, -3), (0, -10), (-32, 0),
                             (7, 1), (-6, 0)):
        dx = dx_atual + (dx_ant - dx_atual) * resto ** 2 * 0.65
        fora = max(min(dx_ant, dx_atual) - dx,
                   dx - max(dx_ant, dx_atual), 0.0)
        pior = max(pior, fora)
confere('blend: alpha <=0,28 e assentamento sem overshoot',
        pior == 0.0, f'(pior fora={pior})')
for trecho, nome in (
        ('alfaTransicao = 0.28f * resto * resto',
         'alpha transicao 0,28 no codigo'),
        ('val impactoSnap = clipAtual.nome == "apanhar"',
         'impacto snap apanhar/cair/bloqueio no codigo'),
        ('val cancelMesmoClip = !trocouClip && ehGolpe',
         'cancel mesmo clip detectado'),
        ('l.animTransicaoDur = when {',
         'duracao por destino no codigo'),
        ('abs(x - l.animXAnterior) > 120f',
         'salto de posicao cancela blend'),
        ('l.def.nome != l.animDefAnterior',
         'troca de personagem cancela blend')):
    confere(nome, trecho in KT)

# virada: squash <=14%, comeca e termina em 1
escalas = [1 - 0.14 * math.sin(i / 100 * math.pi)
           for i in range(101)]
confere('virada squash entre 0,86 e 1, pontas em 1',
        min(escalas) >= 0.86 - 1e-9 and max(escalas) == 1.0 and
        abs(escalas[0] - 1) < 1e-9 and abs(escalas[-1] - 1) < 1e-9,
        f'(min={min(escalas):.3f})')
confere('virada so no chao neutro no codigo',
        'l.animViradaT = 0.09f' in KT and
        'l.noChao() && l.ataque == 0' in KT)

# faixas secundarias: topo travado, meio balanca, pes ancorados
pesos = [0.0 if f < 3 else math.sin(math.pi * (f - 2) / 10)
         for f in range(12)]
confere('faixas: 3 do topo (rosto) com peso 0',
        pesos[0] == pesos[1] == pesos[2] == 0.0,
        f'({[round(p, 2) for p in pesos]})')
confere('faixas: meio balanca e ultima quase ancorada',
        max(pesos) > 0.99 and pesos[-1] < 0.35)
confere('12 faixas no codigo', 'val faixas = 12' in KT and
        'if (f < 3) 0f' in KT)
confere('smear mais leve (alpha 92)',
        '(92 * intSmear)' in KT)

# versao, caixas e frame data intactos
confere('versao 0.60.0 / versionCode 119',
        'versionName = "0.60.0"' in GRADLE and
        'versionCode = 119' in GRADLE and 'Mobile 0.60.0' in KT and
        'VERSAO_JOGO = "0.60.0"' in KT)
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
