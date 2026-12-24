#!/usr/bin/env python3
"""Cortes restantes da animacao 0.67.0 (so Mobile).

Auditoria: clips todos no teto de 1 tick/subquadro
(334 subquadros; ativo chute/especial, cair assentado
e pular por vy = teto de verdade). Os cortes secos
que sobravam eram fora dos clips:
(1) entrada de round generica (levantar + idle) ->
pose assinatura do taunt de cada um nos mesmos 0,9s
de anuncio, chamada/resposta por lado;
(2) troca de estilo do Assombrado seca -> morph da
silhueta antiga atras apagando em 0,30s;
(3) teleporte/sumico/giro troca-lado seco -> fantasma
da pose anterior no lugar antigo em 0,26s.
Tudo so visual: frame data, dano, caixas da luta,
PvP (sem protocolo novo) e replay intactos; mesmas
30 poses aprovadas, sem arte nova.
"""
import pathlib, re, sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
falhas = []
total_checagens = 0

def confere(nome, cond, detalhe=''):
    global total_checagens
    total_checagens += 1
    print(('OK  ' if cond else 'FALHA') + f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)

def parse_clip(nome, fim_marcador):
    ini = KT.index(f'val {nome} = ClipAnim')
    trecho = KT[ini:KT.index(fim_marcador, ini)]
    frames = []
    for m in re.finditer(r'QuadroAnim\("(\w+)",\s*(\d+)', trecho):
        i = trecho.index('(', m.start()); depth = 0; j = i
        while True:
            if trecho[j] == '(': depth += 1
            elif trecho[j] == ')':
                depth -= 1
                if depth == 0: break
            j += 1
        corpo = trecho[i + 1:j]
        parts, depth, cur = [], 0, ''
        for ch in corpo:
            if ch == '(': depth += 1
            elif ch == ')': depth -= 1
            if ch == ',' and depth == 0:
                parts.append(cur.strip()); cur = ''
            else:
                cur += ch
        parts.append(cur.strip())
        f = {'pose': parts[0].strip('"'),
             'ticks': int(parts[1]), 'hit': None}
        for p in parts[2:]:
            k, v = [x.strip() for x in p.split('=', 1)]
            if k == 'hit':
                f[k] = re.sub(r'\s+', '', v)
        frames.append(f)
    return frames

# ---- auditoria: clips continuam no teto (334) ----
total = len(re.findall(r'QuadroAnim\("', KT))
confere('total de subquadros segue 334 (sem clip novo)',
        total == 334, f'total={total}')
for nome, fim_m, esperado in (
        ('CLIP_IDLE', '// Andar (0.66.0)', (40, 40)),
        ('CLIP_ANDAR', '// Correr:', (30, 30)),
        ('CLIP_CORRER', '// Pular:', (18, 18)),
        ('CLIP_SOCO', '// Chute', (16, 16)),
        ('CLIP_APANHAR', '// Tonto (0.66.0)', (17, 17)),
        ('CLIP_TONTO', '// Bloquear (0.64.0)', (36, 36)),
        ('CLIP_BLOQUEAR', '// Agachar (0.65.0)', (13, 13)),
        ('CLIP_AGACHAR', '// Fundo do agachar', (15, 15)),
        ('CLIP_LEVANTAR', '// Taunt (0.65.0)', (20, 20)),
        ('CLIP_TAUNT', '// Vitoria (0.65.0)', (22, 22)),
        ('CLIP_VITORIA', '/** Todos os clips', (26, 26))):
    fs = parse_clip(nome, fim_m)
    confere(f'auditoria {nome} no teto {esperado}',
            (len(fs), sum(f['ticks'] for f in fs)) == esperado
            and all(f['ticks'] == 1 for f in fs))
for nome, fim_m in (('CLIP_CHUTE', '// Especial'),
                    ('CLIP_ESPECIAL', '// Apanhar')):
    fs = parse_clip(nome, fim_m)
    fora = [f for f in fs if f['hit'] is None and f['ticks'] > 1]
    confere(f'auditoria {nome} so ativo acima de 1 tick',
            not fora and sum(1 for f in fs if f['hit']) == 5)
cair = parse_clip('CLIP_CAIR', '// Levantar (0.64.0)')
confere('auditoria cair queda 16x1 + assentado 2 ticks',
        len(cair) == 26 and sum(f['ticks'] for f in cair) == 36
        and all(f['ticks'] == 1 for f in cair[:16])
        and all(f['ticks'] == 2 for f in cair[16:]))
confere('auditoria pular 16 faixas de vy de 90',
        'vy > 765f' in KT and 'else -> 15 to' in KT)

# ---- (1) entrada de round assinatura ----
# simulacao do relogio do anuncio (fase 0, 0,9s)
def intro(lado, fase_t):
    inicio = 0.48 if lado == 0 else 0.367
    if inicio - 0.367 <= fase_t <= inicio:
        return (inicio - fase_t) / 0.367
    return None
confere('entrada: esquerda comeca em faseT 0,48',
        intro(0, 0.48) == 0.0 and intro(0, 0.481) is None)
confere('entrada: direita comeca em faseT 0,367',
        intro(1, 0.367) == 0.0 and intro(1, 0.368) is None)
confere('entrada: esquerda termina em 0,113 (assenta idle)',
        abs(intro(0, 0.113) - 1.0) < 0.001
        and intro(0, 0.112) is None)
confere('entrada: direita termina no LUTEM (faseT 0)',
        abs(intro(1, 0.0) - 1.0) < 0.001)
confere('entrada: 0,367s = 22 ticks do clip de taunt',
        abs(0.367 * 60 - 22) < 0.1)
confere('entrada: levantar 0,42s antes, sem sobrepor',
        abs(0.9 - 0.42 - 0.48) < 0.001)
for nome, trecho in (
        ('entrada so na fase 0, sem caido',
         'if (fase == 0 && !l.caido)'),
        ('entrada chamada/resposta por lado',
         'val inicioIntro = if (l.lado == 0) 0.48f'),
        ('entrada usa clip de taunt existente',
         'indiceFaseFrac(CLIP_TAUNT, 0,\n'
         '                    CLIP_TAUNT.quadros.size, progIntro)'),
        ('anuncio segue 0,9s e VS 1,9s',
         'fase = 4; faseT = 1.9f' in KT
         and '} else { fase = 0; faseT = 0.9f }' in KT),
        ('taunt de verdade segue ataque 4',
         'if (l.ataque == 4 && l.ataqueDur > 0f)'),
        ('levantar do round intacto',
         'l.levantarT = 0.42f')):
    confere(nome, trecho in KT if isinstance(trecho, str)
            else trecho)

# ---- (2)+(3) morph e fantasma ----
for nome, trecho in (
        ('morph so Assombrado, mesmo lugar, fase 1-2',
         'l.assombrado && trocouDef && !saltoPosicao &&\n'
         '                    fase in 1..2'),
        ('morph guarda def antiga e dura 0,30s',
         'l.animEspecialDef = l.animDefAnterior'
         in KT and 'l.animEspecialDur = 0.30f' in KT),
        ('fantasma so salto de posicao na fase 1',
         'saltoPosicao && !trocouDef && fase == 1'),
        ('fantasma guarda pose/lugar/virada antigos',
         'l.animEspecialPose = l.animPoseAnterior' in KT
         and 'l.animEspecialX = l.animXAnterior' in KT
         and 'l.animEspecialVirado =' in KT),
        ('fantasma dura 0,26s',
         'l.animEspecialDur = 0.26f'),
        ('alpha morph 0,45 / fantasma 0,28 ao quadrado',
         '0.45f else 0.28f) * restoEsp * restoEsp'),
        ('salto de tempo/skin cancela o especial',
         'if (saltoTempo ||\n'
         '                    l.skin != l.animSkinAnterior'),
        ('round novo limpa fantasma/morph',
         'l.animEspecialT = 0f // 0.67.0 sem fantasma'),
        ('nao empilha com blend de estado',
         '!impactoSnap && l.animEspecialT <= 0f'),
        ('morph desenha def antiga na pose atual',
         'LUTADORES.firstOrNull {\n'
         '                    it.nome == l.animEspecialDef }'),
        ('fantasma desenha no lugar antigo',
         'else l.animEspecialX'),
        ('especial atras do corpo opaco (antes do save)',
         KT.index('MORPH/FANTASMA dos cortes especiais')
         < KT.index('c.translate(x + avancoVisual + deslocX')),
        ('flash pula o especial',
         'if (!piscando && !idleForcado &&\n'
         '                alfaEspecial > 0.01f'),
        ('SNAP de impacto segue alpha zero',
         'val alfaProxPose = if (snapImpacto')):
    confere(nome, trecho in KT if isinstance(trecho, str)
            else trecho)

# estado so visual: fora do snapshot PvP/replay
ini_snap = KT.index('fun pvpMontarSnapshot')
fim_snap = KT.index('fun pvpAplicarSnapshot')
confere('animEspecial fora do snapshot PvP/replay',
        'animEspecial' not in KT[ini_snap:fim_snap])
confere('sem campo novo de protocolo (snapshot igual)',
        'animEspecial' not in KT[KT.index('fun pvpSnapshotValido'):
                                 KT.index('fun pvpAplicarSnapshot')])

# gameplay intocado: trocas/teleportes originais iguais
for nome, trecho in (
        ('troca de estilo por tempo segue 8s',
         'l.trocaEstiloT = 8f'),
        ('especial do Assombrado alterna estilo igual',
         'val proximoIdx = (l.estiloIdx + 1) % ASSOMBRADO_IDX'),
        ('teleporte Darkness igual',
         'l.x = (outro.x - outro.virado * 92f)'),
        ('sumico Alex igual',
         'l.x = (outro.x - outro.virado * 88f)'),
        ('giro Nuscas igual',
         'l.x = (outro.x + l.virado * 96f)'),
        ('trocarDeLado igual',
         'l.x = (outro.x + dirAntes * 98f)')):
    confere(nome, trecho in KT)

confere('versao 0.67.0 / versionCode 126',
        'versionName = "0.67.0"' in GRADLE
        and 'versionCode = 126' in GRADLE
        and 'VERSAO_JOGO = "0.67.0"' in KT)
poses = set(re.findall(r'QuadroAnim\("(\w+)"', KT))
confere('sem pose nova (mesmas 30 aprovadas)',
        len(poses) <= 30, f'poses={sorted(poses)}')

print(f'\n{total_checagens - len(falhas)}/{total_checagens} '
      'checagens OK')
sys.exit(1 if falhas else 0)
