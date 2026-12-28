#!/usr/bin/env python3
"""HUD retrato Mobile -- atualizado 2026-12-26 (obsoleto).

A versao 0.30.4 deste teste exigia versao 0.30.4/code 83,
recortes antigos, retrato 80x80 com moldura amarela/vermelha,
chips y148-190, pausa sob o timer e idle.png nas skins 1-5
de cada lutador (crashava em rodolpho/skin2/idle.png). Nada
disso e a realidade aprovada atual:
- uma skin so por lutador (regra; obterSprite fixa
  skinOk = 1 "roupa unica 0.30.6", entao skin2+ inexistente
  nunca e pedida -- o jogo trata caindo sempre na skin1);
- recortes refeitos nas folhas aprovadas (batuta D, nuscas D,
  piu C, mushi E, alex D, sombra D, guigo D e os novos
  0.221/0.223) -- conferidos visualmente em 2026-12-26,
  rosto certo nos 11 jogaveis + Sombra;
- HUD do video: retrato 60x60, moldura roxa (168,85,247) dos
  dois lados, nome ao lado (92/868, base 74), pausa sob o
  retrato direito, chips so de quem esta fora de campo
  (y128-164), combo grande a partir de 3 golpes.
Jhonatan fora do jogavel (aguardando foto boa): o idle dele
existe mas nao entra na conferencia de recorte dos jogaveis.
Versao: so formato/consistencia gradle x VERSAO_JOGO; o pino
exato e do coordenador no bump."""
import os, re, sys
from PIL import Image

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


# Versao: formato e consistencia (pino exato = coordenador)
m_gradle = re.search(r'versionName = "(\d+\.\d+\.\d+)"', GRADLE)
m_kt = re.search(r'VERSAO_JOGO = "(\d+\.\d+\.\d+)"', KT)
confere('versao gradle == VERSAO_JOGO (formato x.y.z)',
        bool(m_gradle and m_kt)
        and m_gradle.group(1) == m_kt.group(1))
confere('versionCode presente',
        bool(re.search(r'versionCode = \d+', GRADLE)))

# Recorte por lutador (fracoes das folhas aprovadas)
esperado = {'rodolpho': (0.46, 0.93), 'nuscas': (0.34, 0.90),
            'piu': (0.50, 0.95), 'mushi': (0.40, 0.95),
            'alex': (0.50, 0.92), 'sombra': (0.42, 0.98),
            'joao': (0.23, 0.77), 'rafael': (0.21, 0.79),
            'gil': (0.17, 0.75), 'pv': (0.20, 0.83)}
bloco = KT.split('private fun recorteRosto', 1)[1][:1200]
for pasta, (x0, x1) in esperado.items():
    confere(f'recorte {pasta} {x0}-{x1}',
            f'"{pasta}" -> {x0:.2f}f to {x1:.2f}f' in bloco)
confere('recorte guigo 0.38-1.0 (else, guigo D)',
        'else -> 0.38f to 1.0f' in bloco)
confere('sem recorte largo antigo (0.03-0.97 espremido)',
        'bmp.width * 0.03f' not in KT
        and 'bmp.width * 0.97f' not in KT)
retrato_kt = KT.split('private fun desenharRetrato', 1)[1][:6000]
confere('retrato quadrado encaixado sem esticar',
        'val srcLado = min(srcX1 - srcX0, bmp.height)' in KT
        and 'Rect(srcX0, 0, srcX0 + srcLado, srcLado)' in KT
        and 'val lado = min(r.width(), r.height())' in retrato_kt)
confere('foto fixa com filtro (sem picotar/borrar)',
        'p.isFilterBitmap = true' in retrato_kt)
confere('fundo roxo do retrato HUD (56,34,92) + caixa (26,12,48)',
        'Color.rgb(56, 34, 92)' in retrato_kt
        and 'Color.rgb(26, 12, 48)' in retrato_kt)
confere('lado direito espelhado (olha pro centro)',
        'if (r.centerX() > 480f)' in retrato_kt)
confere('Sombra: copiado em versao trevas + olhos vermelhos',
        'def.nome == "ASSOMBRADO"' in retrato_kt
        and 'corOlhosAssombrado(skin)' in retrato_kt)
confere('nome exibido do chefao e SOMBRA',
        'if (l.assombrado) "SOMBRA"' in KT)

# Geometria do HUD do video
confere('retrato esquerdo 60x60 (24,50)-(84,110)',
        'RectF(24f, 50f, 84f, 110f)' in KT)
confere('retrato direito 60x60 (876,50)-(936,110)',
        'RectF(876f, 50f, 936f, 110f)' in KT)
confere('moldura roxa dos dois lados (168,85,247)',
        KT.count('corMoldura = Color.rgb(168, 85, 247)') == 2)
confere('nome ao lado do retrato (92 / 868, base 74)',
        'texto(c, nomeExibido(j1), 92f, 74f, 21f' in KT
        and '868f, 74f, 21f' in KT)
confere('pausa sob o retrato direito (896,116)-(932,146)',
        'RectF(896f, 116f, 932f, 146f)' in KT)
confere('chips so fora de campo, y128-164',
        'RectF(x, 128f, x + 40f, 164f)' in KT
        and 'if (i == idxEquipeJogador) continue' in KT)
confere('combo grande so >=3, fora do retrato (168/792)',
        'if (comboHits >= 3 && comboT > 0f)' in KT
        and '168f else 792f' in KT)

# Sem colisao geometrica (caixas do HUD atual)
def colide(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] \
        and b[1] < a[3]
retrato_e, retrato_d = (24, 50, 84, 110), (876, 50, 936, 110)
barra_e, barra_d = (28, 10, 428, 26), (532, 10, 932, 26)
pausa = (896, 116, 932, 146)
chip_e, chip_d = (24, 128, 64, 164), (844, 128, 884, 164)
timer = (452, 6, 508, 54)
for nome, a, b in [
        ('retrato x barra esquerda', retrato_e, barra_e),
        ('retrato x barra direita', retrato_d, barra_d),
        ('retrato x pausa', retrato_d, pausa),
        ('retrato x chips esquerda', retrato_e, chip_e),
        ('retrato x chips direita', retrato_d, chip_d),
        ('pausa x chip direita', pausa, chip_d),
        ('pausa x timer', pausa, timer)]:
    confere(f'sem colisao: {nome}', not colide(a, b))

# Uma skin so: o jogo fixa skinOk=1 e so a skin1 existe;
# skin2+ inexistente nunca e pedida (nada de crash/fallback)
confere('obterSprite fixa skin1 (roupa unica)',
        'val skinOk = 1 // roupa unica' in KT)
ROSTO = dict(esperado, guigo=(0.38, 1.0))
for pasta, (x0, x1) in ROSTO.items():
    caminho = os.path.join(
        RAIZ, f'app/src/main/assets/sprites/{pasta}/'
        'skin1/idle.png')
    confere(f'{pasta} skin1/idle.png existe',
            os.path.exists(caminho))
    if not os.path.exists(caminho):
        continue
    im = Image.open(caminho).convert('RGBA')
    cx0, cx1 = int(im.width * x0), int(im.width * x1)
    lado = min(cx1 - cx0, im.height)
    corte = im.crop((cx0, 0, cx0 + lado, lado))
    alfa = corte.getchannel('A')
    cobertura = sum(1 for v in alfa.getdata() if v > 40) \
        / (lado * lado)
    confere(f'{pasta} skin1: recorte {lado}px '
            f'cobertura {cobertura:.0%}',
            lado >= 80 and cobertura > 0.45)

# Preservado: proporcao, Punho Sismico, logo, sem raposa
confere('proporcao alturaEscala 1.02f do elenco',
        KT.count('alturaEscala = 1.02f') >= 7)
confere('Punho Sismico preservado',
        'botaoEspecial = "SÍSMICO"' in KT)
confere('logo presente',
        os.path.exists(os.path.join(
            RAIZ, 'app/src/main/assets/logo.png')))
confere('sem raposa (so mencao "sem raposa" em comentario)',
        '"raposa"' not in KT and 'sprites/raposa' not in KT)

print()
if falhas:
    print(f'{len(falhas)} FALHA(S): ' + ', '.join(falhas))
    sys.exit(1)
print('TODOS OS TESTES HUD RETRATO MOBILE PASSARAM')
