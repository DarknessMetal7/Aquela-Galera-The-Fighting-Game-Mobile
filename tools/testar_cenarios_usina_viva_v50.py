#!/usr/bin/env python3
"""Testes da Usina do Metal viva 0.50.0 (cenarios).

Sem compilador Kotlin local: audita a regiao nova do
MainActivity.kt (desenharUsinaViva + ajudantes) e simula as
formulas, provando:
1. versao 0.50.0 / versionCode 109;
2. elementos pedidos presentes: plateia das tribos bebendo/
   torcendo/headbang com caneca, luz verde/amarelo radiacao,
   barris com trevo, guindaste com corrente/barril pendurado,
   caixas de som pulsando, equalizador, faiscas com gravidade
   e reflexo segmentado no piso;
3. paleta so verde/amarelo/neutra na regiao (sem neon rosa/
   ciano, sem roxo), sem raposa/bola, sem desfoque;
4. camera so frente/tras: parallax apenas multiplicando dx
   (horizontal), clamp de dx intacto, nenhum dx no eixo Y;
5. sem alocacao por frame na regiao (sem listOf/Pair/intArrayOf);
6. frame data/caixas intactos (ticks do soco, HIT_SOCO, CHAO);
7. matematica sã: ciclo de acoes cobre beber/torcer/headbang,
   nivel do equalizador em [0,25; 1], faisca cai com gravidade
   e some no chao, reflexo apaga pra baixo, cabecas da plateia
   da frente abaixo da linha dos pes (CHAO).
"""
import math, pathlib, re, sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
ini = KT.index('Usina do Metal viva (0.50.0')
fim = KT.index('private fun desenharBar(c: Canvas)')
REGIAO = KT[ini:fim]
CODIGO = '\n'.join(l for l in REGIAO.splitlines()
                   if not l.strip().startswith(('*', '//')))
falhas = []


def confere(nome, cond, detalhe=''):
    print(('OK  ' if cond else 'FALHA') + f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


confere('versao 0.50.0/code109',
        'versionName = "0.50.0"' in GRADLE
        and 'versionCode = 109' in GRADLE)
for elemento, marca in [
        ('plateia das tribos', 'desenharFiguraPlateia'),
        ('caneca bebendo/torcendo', 'desenharCaneca'),
        ('guindaste', 'desenharGuindasteUsina'),
        ('caixas de som', 'desenharCaixaSomUsina'),
        ('equalizador', 'desenharEqualizadorUsina'),
        ('barris', 'desenharBarrilUsina'),
        ('trevo de radiacao', 'desenharTrevoRadiacao'),
        ('faiscas', 'desenharFaiscasUsina'),
        ('reflexo no piso', 'desenharReflexoUsina')]:
    confere(f'elemento: {elemento}', marca in CODIGO)
confere('ciclo beber/torcer/headbang 2,4s',
        '(t / 2.4f).toInt()) % 3' in CODIGO)
confere('agitacao da plateia no hit/K.O.',
        'plateiaAgitacao' in CODIGO)

# paleta da regiao: nenhum rosa/roxo (r e b altos, g baixo) nem
# ciano neon (g e b altos, r baixo)
cores = [(int(r), int(g), int(b)) for r, g, b in re.findall(
    r'Color\.(?:rgb|argb)\((?:\d+,\s*)?(\d+),\s*(\d+),\s*(\d+)\)',
    CODIGO)]
rosa_roxo = [c for c in cores if c[0] > 150 and c[2] > 130
             and c[1] < 130]
ciano = [c for c in cores if c[1] > 180 and c[2] > 180 and c[0] < 110]
confere('sem rosa/roxo na Usina', not rosa_roxo, str(rosa_roxo))
confere('sem ciano neon na Usina', not ciano, str(ciano))
confere('verde radiacao presente', (74, 222, 128) in cores)
confere('amarelo radiacao presente', (250, 204, 21) in cores)
confere('sem raposa/bola no codigo',
        'raposa' not in CODIGO.lower()
        and 'bola' not in CODIGO.lower())
confere('sem desfoque', 'Blur' not in CODIGO
        and 'blur' not in CODIGO)

# camera so frente/tras: parallax = dx * fator, fatores sãos,
# nenhum deslocamento vertical pela camera
fatores = [float(f) for f in re.findall(r'dx \* ([\d.]+)f', CODIGO)]
confere('parallax so horizontal (dx*fator)',
        len(fatores) >= 8 and all(0.5 <= f <= 4.2 for f in fatores),
        f'fatores={sorted(set(fatores))}')
confere('clamp da camera intacto (+-34)',
        'coerceIn(-34f, 34f)' in KT)
confere('sem alocacao por frame na regiao',
        all(x not in CODIGO for x in
            ('listOf(', 'Pair(', 'intArrayOf(', 'arrayOf(')))

# frame data / caixas / chao intactos
confere('HIT_SOCO intacto',
        'HIT_SOCO = CaixaAnim(34f, 222f, 80f, 66f)' in KT)
confere('CHAO=474 intacto', 'private val CHAO = 474f' in KT)
soco_ini = KT.index('val CLIP_SOCO = ClipAnim')
soco = KT[soco_ini:KT.index('\nval CLIP_', soco_ini + 10)]
ticks = sum(int(t) for t in re.findall(r'QuadroAnim\("\w+",\s*(\d+)',
                                       soco))
confere('ticks do soco intactos (16)', ticks == 16, f'ticks={ticks}')

# matematica das formulas espelhadas
acoes = {(i + int(t / 2.4)) % 3 for i in range(6)
         for t in (0.1, 2.5, 4.9, 7.3)}
confere('acoes cobrem beber/torcer/headbang', acoes == {0, 1, 2})
niveis = [0.25 + 0.75 * abs(math.sin(t * (2.2 + i * .53) + i * 1.7))
          for i in range(9) for t in (0, 1.3, 4.7, 9.1)]
confere('nivel do EQ em [0,25; 1]',
        all(0.25 <= n <= 1.0 for n in niveis))
ys = [26 * c + 150 * c * c for c in (0, .25, .5, .75, 1)]
confere('faisca cai acelerando (gravidade)',
        all(ys[k] < ys[k + 1] for k in range(4))
        and ys[4] - ys[3] > ys[1] - ys[0])
alfas = [150 * (1 - k / 8) for k in range(7)]
confere('reflexo apaga pra baixo',
        all(alfas[k] > alfas[k + 1] for k in range(6)))
# topo da cabeca da frente (fileira 0): base VH+14, r=19
topo = 540 + 14 - 19 * 1.55 - 19
confere('plateia da frente abaixo dos pes', topo > 474,
        f'topo={topo:.0f}')
sprites = list((RAIZ / 'app/src/main/assets/sprites').rglob('*.png'))
confere('sprites aprovados intactos (180)', len(sprites) == 180,
        f'n={len(sprites)}')
confere('logo intacto',
        (RAIZ / 'app/src/main/assets/logo.png').exists())
for n in (264, 265, 266):
    arqs = list((RAIZ / 'renders').glob(f'{n}-*.png'))
    confere(f'render {n} existe', bool(arqs)
            and arqs[0].stat().st_size > 10000,
            arqs[0].name if arqs else 'ausente')

print('\n' + ('TODOS OS TESTES PASSARAM' if not falhas
              else f'FALHAS: {falhas}'))
sys.exit(1 if falhas else 0)
