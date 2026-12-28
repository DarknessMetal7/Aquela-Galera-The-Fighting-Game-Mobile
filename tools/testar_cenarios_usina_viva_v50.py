"""Testes da Usina do Metal viva (cenarios), forma atual.

ATUALIZADO 2026-12-26 (CENARIOS_2026_12_26): o teste era da
0.50.0/code109 e cobrava elementos removidos de proposito
em 2026-12-22 (plateia das tribos com caneca, caixas de som,
equalizador, paleta so verde/amarelo radiacao) -- hoje a
Usina e fundo pintado ambar com plateia generica em
silhueta, guindaste, barris, faiscas e reflexo, roxo so
como acento. Tambem pinava HIT_SOCO/CLIP_SOCO antigos e
180 sprites. As assercoes abaixo conferem a forma ATUAL
com a mesma intencao (elementos vivos, paleta sem neon
rosa/ciano, parallax so horizontal, sem alocacao por
frame, CHAO/sprites atuais, matematica das formulas).
Nao e defeito do jogo: e o teste que ficou obsoleto.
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


confere('versao atual 0.262.0/code325',
        'versionName = "0.262.0"' in GRADLE
        and 'versionCode = 325' in GRADLE)
for elemento, marca in [
        ('guindaste', 'desenharGuindasteUsina'),
        ('barris', 'desenharBarrilUsina'),
        ('trevo de radiacao', 'desenharTrevoRadiacao'),
        ('faiscas', 'desenharFaiscasUsina'),
        ('reflexo no piso', 'desenharReflexoUsina'),
        ('plateia silhueta', 'Plateia da frente em silhueta')]:
    confere(f'elemento: {elemento}', marca in REGIAO)
confere('agitacao da plateia no hit/K.O.',
        'plateiaAgitacao' in CODIGO)

# paleta da regiao: nenhum rosa/roxo (r e b altos, g baixo) nem
# ciano neon (g e b altos, r baixo)
cores = [(int(r), int(g), int(b)) for r, g, b in re.findall(
    r'Color\.(?:rgb|argb)\((?:\d+,\s*)?(\d+),\s*(\d+),\s*(\d+)\)',
    CODIGO)]
# roxo so como acento (190,110,255) e permitido desde o
# fundo ambar; rosa neon (r alto, g baixo, b medio) nao
rosa = [c for c in cores if c[0] > 200 and c[2] > 130
        and c[1] < 110]
ciano = [c for c in cores if c[1] > 180 and c[2] > 180 and c[0] < 110]
confere('sem rosa neon na Usina', not rosa, str(rosa))
confere('sem ciano neon na Usina', not ciano, str(ciano))
confere('roxo so acento (190,110,255)',
        all(c == (190, 110, 255) for c in cores
            if c[0] > 150 and c[2] > 130 and c[1] < 130))
confere('amarelo presente', (250, 204, 21) in cores)
confere('sem raposa/bola no codigo',
        'raposa' not in CODIGO.lower()
        and 'bola' not in CODIGO.lower())
confere('sem desfoque', 'Blur' not in CODIGO
        and 'blur' not in CODIGO)

# camera so frente/tras: parallax = dx * fator, fatores sãos,
# nenhum deslocamento vertical pela camera
fatores = [float(f) for f in re.findall(r'dx \* ([\d.]+)f', CODIGO)]
confere('parallax so horizontal (dx*fator)',
        len(fatores) >= 4 and all(0.5 <= f <= 4.2 for f in fatores),
        f'fatores={sorted(set(fatores))}')
confere('clamp da camera intacto (+-34)',
        'coerceIn(-34f, 34f)' in KT)
confere('sem alocacao por frame na regiao',
        all(x not in CODIGO for x in
            ('listOf(', 'Pair(', 'intArrayOf(', 'arrayOf(')))

# chao intacto (frame data atual vive nos clips por
# lutador; o pin antigo HIT_SOCO nao existe mais)
confere('CHAO=474 intacto', 'private val CHAO = 474f' in KT)
confere('CLIP_SOCO existe', 'val CLIP_SOCO by lazy' in KT)

# matematica das formulas espelhadas (faisca/reflexo atuais)
ys = [26 * c + 150 * c * c for c in (0, .25, .5, .75, 1)]
confere('formula da faisca no codigo',
        '26f * cyc + 150f * cyc * cyc' in CODIGO)
confere('faisca cai acelerando (gravidade)',
        all(ys[k] < ys[k + 1] for k in range(4))
        and ys[4] - ys[3] > ys[1] - ys[0])
alfas = [72 * (1 - k / 8) for k in range(7)]
confere('formula do reflexo no codigo',
        '72f * (1f - k / 8f)' in CODIGO)
confere('reflexo apaga pra baixo',
        all(alfas[k] > alfas[k + 1] for k in range(6)))
# topo da cabeca da frente (fileira 0): base VH+52, r=12
topo = 540 + 52 - 12 * 1.55 - 12
confere('plateia da frente abaixo dos pes', topo > 474,
        f'topo={topo:.0f}')
sprites = list((RAIZ / 'app/src/main/assets/sprites').rglob('*.png'))
confere('sprites atuais (5635)', len(sprites) == 5635,
        f'n={len(sprites)}')
confere('logo intacto',
        (RAIZ / 'app/src/main/assets/logo.png').exists())
# renders-espelho antigos nao sao prova; capturas reais
# dos cenarios ficam em capturas-reais/cenarios-2026-12-26
caps = list((RAIZ / 'capturas-reais/cenarios-2026-12-26').glob(
    'antes-mobile-*.png'))
confere('capturas reais antes existem', len(caps) >= 3,
        f'n={len(caps)}')

print('\n' + ('TODOS OS TESTES PASSARAM' if not falhas
              else f'FALHAS: {falhas}'))
sys.exit(1 if falhas else 0)
