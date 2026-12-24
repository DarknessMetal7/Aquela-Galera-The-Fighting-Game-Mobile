#!/usr/bin/env python3
"""Testes dos golpes e do pulo mais finos 0.62.0 (Mobile).

Sem compilador Kotlin local: le os clips do MainActivity.kt e
simula a logica, provando:
1. total 190 -> 204 subquadros das MESMAS 30 poses aprovadas
   (soco 16 = 6+5+5, chute 18 = 7+5+6, especial 21 = 9+5+7,
   pular 16 faixas; os outros clips nao mudaram);
2. ticks por fase somando EXATAMENTE os mesmos totais da
   0.61.0 (soco 6/5/5, chute 7/6/6, especial 9/7/7, pular 20):
   frame data, dano, caixas e PvP/replay intactos;
3. os 5 quadros ATIVOS de cada golpe identicos aos da 0.61.0
   (pose, ticks, dx/dy/escala/rotacao/smear/ghost, hurtbox e
   hitbox) e hitbox SO neles;
4. pontas da antecipacao/recuperacao iguais as antigas (o
   SNAP startup->ativo tem o mesmo salto de sempre) e degrau
   de transformacao menor dentro das fases expandidas;
5. SNAP com alpha zero dos dois lados no codigo (snap no
   ultimo quadro da antecipacao, primeiro ativo sem pose
   anterior) e fronteiras de fase derivadas da hitbox
   (inicioAtivo/fimAtivo), valendo pros unicos/direcionais
   (ataque 5-8 usam os mesmos clips);
6. pulo em 16 faixas de vy de 90 (antes 12 de 120): simulacao
   varrendo vy de +1030 a -900 sem degrau de transformacao
   nas fronteiras, rotacao monotona, apice nas faixas 8/9,
   inbetween linear sem hold;
7. hold graduado (antecipacao 0,16->0,04, recuperacao
   0,04->0,18) e ease por fase monotona em 0..1, sem
   overshoot;
8. andar/correr/idle dx=0 em todo quadro (pe nao desliza);
9. versao 0.62.0/code 121 coerente.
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
        mh2 = re.search(r'hit = (\w+)', corpo)
        out.append({
            'pose': m.group(1), 'ticks': int(m.group(2)),
            'dx': campo('dx', 0.0), 'dy': campo('dy', 0.0),
            'escX': campo('escX', 1.0), 'escY': campo('escY', 1.0),
            'rot': campo('rot', 0.0), 'smear': campo('smear', 0.0),
            'ghost': campo('ghost', 0.0),
            'hit': mh2.group(1) if mh2 else '',
            'hurt': re.sub(r'\s+', '', mh.group(1)) if mh else '',
        })
    return out

# 0.61.0: quadros e ticks totais por clip
ANTES = {
    'CLIP_IDLE': (18, 40), 'CLIP_ANDAR': (20, 30),
    'CLIP_CORRER': (18, 18), 'CLIP_PULAR': (12, 20),
    'CLIP_SOCO': (15, 16), 'CLIP_CHUTE': (15, 19),
    'CLIP_ESPECIAL': (15, 23), 'CLIP_APANHAR': (11, 17),
    'CLIP_BLOQUEAR': (10, 13), 'CLIP_AGACHAR': (9, 15),
    'CLIP_CAIR': (13, 36), 'CLIP_LEVANTAR': (12, 20),
    'CLIP_TAUNT': (11, 22), 'CLIP_VITORIA': (11, 26),
}
DEPOIS = dict(ANTES)
DEPOIS.update({'CLIP_PULAR': (16, 20), 'CLIP_SOCO': (16, 16),
               'CLIP_CHUTE': (18, 19), 'CLIP_ESPECIAL': (21, 23)})
# layout antecipacao/ativo/recuperacao e ticks por fase (0.61.0)
GOLPES = {
    'CLIP_SOCO': ((6, 5, 5), (6, 5, 5)),
    'CLIP_CHUTE': ((7, 5, 6), (7, 6, 6)),
    'CLIP_ESPECIAL': ((9, 5, 7), (9, 7, 7)),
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
        total_antes == 190 and total_depois == 204)

for var, qs in CLIPS.items():
    total = sum(q['ticks'] for q in qs)
    confere(f'{var} quadros {ANTES[var][0]}->{len(qs)}',
            len(qs) == DEPOIS[var][0])
    confere(f'{var} ticks totais {total} == 0.61.0 '
            f'{ANTES[var][1]}', total == ANTES[var][1])
    confere(f'{var} so poses aprovadas',
            all(q['pose'] in POSES_30 for q in qs))
    confere(f'{var} ticks >= 1', all(q['ticks'] >= 1 for q in qs))

# ativo da 0.61.0, quadro a quadro (pose, ticks, dx, escX, escY,
# rot, smear, ghost, hurt, hit) -- nao pode mudar NADA
ATIVO_61 = {
 'CLIP_SOCO': [
  ('soco',1,16,1.05,0.99,5,1,0.35,'HURT_PE.copy(x=-46f,h=306f)','HIT_SOCO'),
  ('soco',1,14.88,1.044,0.992,4.62,0.9,0.31,'HURT_PE.copy(x=-47f,h=307f)','HIT_SOCO2'),
  ('soco',1,13.5,1.036,0.995,4,0.76,0.26,'HURT_PE.copy(x=-47f,h=307f)','HIT_SOCO2'),
  ('soco',1,12.12,1.028,0.998,3.38,0.62,0.21,'HURT_PE.copy(x=-47f,h=307f)','HIT_SOCO2'),
  ('soco',1,11,1.02,1,3,0.55,0.18,'HURT_PE.copy(x=-48f,h=308f)','HIT_SOCO2')],
 'CLIP_CHUTE': [
  ('chute',2,13,1.04,1,7,1,0.35,'HURT_PE.copy(x=-46f,h=304f)','HIT_CHUTE'),
  ('chute',1,12.25,1.036,1,6.44,0.9,0.31,'HURT_PE.copy(x=-47f,h=305f)','HIT_CHUTE2'),
  ('chute',1,11.25,1.031,1,5.62,0.76,0.26,'HURT_PE.copy(x=-47f,h=305f)','HIT_CHUTE2'),
  ('chute',1,10.12,1.026,1,4.75,0.62,0.21,'HURT_PE.copy(x=-47f,h=305f)','HIT_CHUTE2'),
  ('chute',1,9,1.02,1,4,0.55,0.18,'HURT_PE.copy(x=-48f,h=306f)','HIT_CHUTE2')],
 'CLIP_ESPECIAL': [
  ('especial',3,18,1.06,1,6,1,0.38,'HURT_PE.copy(x=-45f,h=308f)','HIT_ESP'),
  ('especial',1,16.88,1.054,1,5.44,0.9,0.34,'HURT_PE.copy(x=-46f,h=309f)','HIT_ESP2'),
  ('especial',1,15.25,1.046,1,4.62,0.76,0.29,'HURT_PE.copy(x=-46f,h=309f)','HIT_ESP2'),
  ('especial',1,13.5,1.038,1,3.75,0.62,0.23,'HURT_PE.copy(x=-46f,h=309f)','HIT_ESP2'),
  ('especial',1,12,1.03,1,3,0.55,0.2,'HURT_PE.copy(x=-47f,h=310f)','HIT_ESP2')],
}
# pontas antigas: (dx, rot) do 1o/ultimo da antecipacao e da
# recuperacao -- o salto do SNAP e a chegada na guarda iguais
PONTAS_61 = {
 'CLIP_SOCO': ((-3, -1.5), (-10, -5), (7, 2), (1, 0)),
 'CLIP_CHUTE': ((-2, -1), (-9, -4), (6, 3), (1, 0)),
 'CLIP_ESPECIAL': ((-2, -1.25), (-8, -5), (8, 3), (1, 0)),
}
# maior degrau de dx dentro da fase na 0.61.0 (ant/rec)
DEGRAU_61 = {'CLIP_SOCO': (1.88, 1.75), 'CLIP_CHUTE': (1.88, 1.38),
             'CLIP_ESPECIAL': (1.5, 1.88)}

for var, ((na, nativo, nrec), ticks_fase) in GOLPES.items():
    qs = CLIPS[var]
    ant, ativo, rec = qs[:na], qs[na:na + nativo], qs[na + nativo:]
    soma = tuple(sum(q['ticks'] for q in fase)
                 for fase in (ant, ativo, rec))
    confere(f'{var} layout {na}+{nativo}+{nrec}', len(rec) == nrec)
    confere(f'{var} ticks por fase {soma} == 0.61.0 {ticks_fase}',
            soma == ticks_fase)
    confere(f'{var} hitbox so nos 5 ativos',
            [i for i, q in enumerate(qs) if q['hit']] ==
            list(range(na, na + 5)))
    igual = all(
        (q['pose'], q['ticks'], q['dx'], q['escX'], q['escY'],
         q['rot'], q['smear'], q['ghost'], q['hurt'], q['hit']) == esp
        for q, esp in zip(ativo, ATIVO_61[var]))
    confere(f'{var} ativo identico ao da 0.61.0', igual)
    pontas = tuple((q['dx'], q['rot'])
                   for q in (ant[0], ant[-1], rec[0], rec[-1]))
    confere(f'{var} pontas ant/rec iguais as antigas {pontas}',
            pontas == PONTAS_61[var])
    for nome, fase, teto in (('antecipacao', ant, DEGRAU_61[var][0]),
                             ('recuperacao', rec, DEGRAU_61[var][1])):
        degrau = max(abs(fase[i + 1]['dx'] - fase[i]['dx'])
                     for i in range(len(fase) - 1))
        # soco/recuperacao ja estava no teto de subquadros
        # (5 ticks = 5 quadros): degrau igual, transicao mais
        # fina vem do hold graduado (checado abaixo)
        confere(f'{var} {nome} maior degrau dx {degrau:.2f} '
                f'<= 0.61.0 {teto}', degrau <= teto + 1e-9)
    # antecipacao carrega pra tras e recuperacao volta, sem
    # overshoot alem das pontas
    confere(f'{var} antecipacao dx monotono pra tras',
            all(ant[i + 1]['dx'] < ant[i]['dx']
                for i in range(len(ant) - 1)))
    confere(f'{var} recuperacao dx monotono pra guarda',
            all(rec[i + 1]['dx'] < rec[i]['dx']
                for i in range(len(rec) - 1)))

# fronteiras derivadas da hitbox + SNAP alpha zero no codigo
for trecho, nome in [
    ('val inicioAtivo: Int', 'inicioAtivo derivado da hitbox'),
    ('quadros.indexOfFirst { it.hit != null }', '1o com hit'),
    ('quadros.indexOfLast { it.hit != null } + 1', 'ultimo com hit'),
    ('indiceFaseFrac(clip, 0, iniAtivo,', 'startup dinamico'),
    ('indiceFaseFrac(clip, iniAtivo, fimAtivo,', 'ativo dinamico'),
    ('indiceFaseFrac(clip, fimAtivo,', 'recuperacao dinamica'),
    ('idxQuadro == clipAtual.inicioAtivo - 1', 'snap no fim da ant'),
    ('clipAtual.inicioAtivo until clipAtual.fimAtivo',
     'ativo travado dinamico'),
    ('idxQuadro == clipAtual.inicioAtivo', 'primeiro ativo dinamico'),
    ('val alfaProxPose = if (snapImpacto', 'alpha prox zero no snap'),
    ('val alfaAntPose = if (primeiroAtivo', 'alpha ant zero no ativo'),
    ('val ease = if (snapImpacto) 0f', 'ease zero no snap'),
    ('l.ataque in 1..8 && l.ataque != 4',
     'unicos/direcionais no mesmo caminho de clip'),
    ('l.ataque == 1 -> CLIP_SOCO', 'soco/garra clip'),
    ('l.ataque == 2 -> CLIP_CHUTE', 'chute clip'),
    ('else -> CLIP_ESPECIAL', 'especial/unico/direcional clip'),
]:
    confere(f'codigo: {nome}', trecho in KT)
confere('sem indice fixo velho de golpe (4 / 5..9 / 10, 15)',
        'idxQuadro == 4' not in KT and 'idxQuadro in 5..9' not in KT
        and 'indiceFaseFrac(clip, 10, 15,' not in KT
        and 'idx in 0..4' not in KT and 'idx >= 10' not in KT)

# hold graduado + ease por fase (simulacao da formula do codigo)
confere('codigo: hold graduado ant/rec',
        '0.16f - 0.12f * (idx.toFloat() / n)' in KT and
        '0.04f + 0.14f *' in KT)
for var, ((na, _, nrec), _) in GOLPES.items():
    holds_ant = [0.16 - 0.12 * (i / max(1, na - 1)) for i in range(na)]
    holds_rec = [0.04 + 0.14 * (i / max(1, nrec - 1))
                 for i in range(nrec)]
    confere(f'{var} hold ant {holds_ant[0]:.2f}->{holds_ant[-1]:.2f} '
            f'decrescente, rec {holds_rec[0]:.2f}->{holds_rec[-1]:.2f} '
            f'crescente',
            all(holds_ant[i] > holds_ant[i + 1]
                for i in range(na - 1)) and
            all(holds_rec[i] < holds_rec[i + 1]
                for i in range(nrec - 1)))
def ease(u, fase):
    if fase == 'ant':
        return u * u
    if fase == 'rec':
        return 1 - (1 - u) ** 2
    return u * u * (3 - 2 * u)
confere('ease por fase em 0..1 e monotona (sem overshoot)',
        all(0 <= ease(u / 20, f) <= 1 and
            ease(u / 20, f) <= ease((u + 1) / 20, f) + 1e-9
            for f in ('ant', 'ativo', 'rec') for u in range(20)))

# ---- pulo: 16 faixas de vy de 90, sem degrau ----
pular = CLIPS['CLIP_PULAR']
confere('pular so poses de pulo/agachar aprovadas',
        all(q['pose'] in ('agachar2', 'pular', 'pular2')
            for q in pular))
confere('pular pontas iguais as antigas (impulso/mergulho)',
        (pular[0]['escX'], pular[0]['escY'], pular[0]['rot']) ==
        (0.95, 1.06, -4) and
        (pular[-1]['escX'], pular[-1]['escY'], pular[-1]['rot']) ==
        (1.03, 0.97, 6))
for trecho, nome in [
    ('vy > 765f -> 0', 'faixa 0'), ('vy > 45f -> 8', 'faixa 8 apice'),
    ('vy > -45f -> 9', 'faixa 9 apice'), ('vy > -495f -> 14', 'faixa 14'),
    ('else -> 15', 'faixa 15 mergulho'),
    ('clip.nome == "pular" -> 0f', 'pular sem hold'),
    ('clip.nome == "pular" -> u', 'pular inbetween linear'),
    ('CLIP_AGACHAR, 0, 5,', 'pre-pulo agachar 0-4 intacto'),
    ('CLIP_AGACHAR, 4, 9,', 'pouso agachar 4-8 intacto'),
]:
    confere(f'codigo: {nome}', trecho in KT)
confere('sem faixa velha de pulo (12 de 120)',
        'vy > 720f -> 0' not in KT and 'vy > -480f -> 10' not in KT)

def faixa_vy(vy):
    # mesma tabela do codigo: limiares de 90, fracao na faixa
    limiares = [765, 675, 585, 495, 405, 315, 225, 135, 45,
                -45, -135, -225, -315, -405, -495]
    for i, lim in enumerate(limiares):
        if vy > lim:
            topo = 855 if i == 0 else lim + 90
            return i, min(1.0, max(0.0, (topo - vy) / 90))
    return 15, min(1.0, max(0.0, (-495 - vy) / 90))

def transformacao_vy(vy):
    i, f = faixa_vy(vy)
    q = pular[i]
    prox = pular[i + 1] if i + 1 < len(pular) else q
    return tuple(q[c] + (prox[c] - q[c]) * f
                 for c in ('escX', 'escY', 'rot'))

# varre vy do impulso maximo (Piu 960*1,07) ao mergulho fundo
anterior = None
maior_passo = 0.0
rot_anterior = None
rot_monotona = True
for vy in range(1030, -901, -1):
    atual = transformacao_vy(vy)
    if anterior is not None:
        maior_passo = max(maior_passo,
                          max(abs(a - b) for a, b in
                              zip(atual, anterior)))
    if rot_anterior is not None and atual[2] < rot_anterior - 1e-9:
        rot_monotona = False
    anterior, rot_anterior = atual, atual[2]
confere(f'pulo sem degrau: maior passo por 1 de vy '
        f'{maior_passo:.4f} (rot/esc)', maior_passo < 0.02)
confere('pulo rotacao monotona subida->mergulho', rot_monotona)
# fronteiras: valor logo acima e logo abaixo quase iguais
fronteiras = [765, 675, 585, 495, 405, 315, 225, 135, 45,
              -45, -135, -225, -315, -405, -495]
pior_fronteira = max(
    max(abs(a - b) for a, b in zip(transformacao_vy(lim + 0.5),
                                   transformacao_vy(lim - 0.5)))
    for lim in fronteiras)
confere(f'pulo fronteiras de faixa continuas (pior '
        f'{pior_fronteira:.4f})', pior_fronteira < 0.02)
confere('apice nas faixas 8/9 (vy 45..-45)',
        faixa_vy(46)[0] == 8 and faixa_vy(0)[0] == 9 and
        faixa_vy(-46)[0] == 10)
confere('impulso maximo segura a faixa 0 sem estourar',
        faixa_vy(1030) == (0, 0.0) and faixa_vy(-900)[0] == 15)

# pe plantado intacto
for var in ('CLIP_IDLE', 'CLIP_ANDAR', 'CLIP_CORRER'):
    confere(f'{var} dx=0 em todo quadro (pe plantado)',
            all(q['dx'] == 0 for q in CLIPS[var]))
confere('hurtboxes so das familias ja existentes',
        all(re.fullmatch(
            r'(HURT_(PE|AGACHADO|AR|CAIDO|GUARDA)'
            r'(\.copy\([^)]*\))?|CaixaAnim\([^)]*\)|)',
            q['hurt']) for qs in CLIPS.values() for q in qs))

# versao coerente
confere('versao 0.62.0/code 121',
        'versionCode = 121' in GRADLE and
        'versionName = "0.62.0"' in GRADLE and
        'VERSAO_JOGO = "0.62.0"' in KT)
confere('Darkness so garra / sem bola roxa (texto do jogo)',
        'Darkness so garra' in KT)

print()
if falhas:
    print(f'{len(falhas)} FALHA(S): {falhas}')
    sys.exit(1)
print('TODOS OS TESTES DOS GOLPES E PULO 0.62.0 PASSARAM')
