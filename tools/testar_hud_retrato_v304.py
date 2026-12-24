#!/usr/bin/env python3
"""Testes 0.30.4: HUD retrato Opcao A aplicado (escolha do
Guigo 2026-12-17) -- foto fixa quadrada de 80px abaixo da
ponta externa da barra, nome ao lado, moldura amarela a
esquerda e vermelha a direita, fundo roxo escuro (26,12,48),
recorte rosto/ombros limpo por lutador (incl. Assombrado),
sem esticar, sem borrao, lado direito espelhado. Logo Opcao
A/icone/expressoes/escala/estilos KOF/Punho Sismico
preservados, sem raposa/bola roxa/sorriso overlay."""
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


# Versao
confere('versao 0.30.4 / code 83',
        'versionName = "0.30.4"' in GRADLE
        and 'versionCode = 83' in GRADLE)
confere('cabecalho 0.30.4', 'Mobile 0.30.4' in KT)
confere('versao exibida 0.30.4 (sem 0.28.1 na tela)',
        KT.count('"versão 0.30.4') == 3
        and '"versão 0.28.1' not in KT)

# Recorte por lutador (fracoes aprovadas no render 157)
esperado = {'rodolpho': (0.50, 0.88), 'nuscas': (0.42, 0.82),
            'piu': (0.42, 0.90), 'mushi': (0.44, 0.86),
            'alex': (0.54, 0.96)}
bloco = KT.split('private fun recorteRosto', 1)[1][:600]
for pasta, (x0, x1) in esperado.items():
    confere(f'recorte {pasta} {x0}-{x1}',
            f'"{pasta}" -> {x0:.2f}f to {x1:.2f}f' in bloco)
confere('recorte guigo/Assombrado 0.32-0.76 (else)',
        'else -> 0.32f to 0.76f' in bloco)
confere('sem recorte largo antigo (0.03-0.97 espremido)',
        'bmp.width * 0.03f' not in KT
        and 'bmp.width * 0.97f' not in KT)
confere('retrato quadrado encaixado sem esticar',
        'val lado = min(r.width(), r.height())' in KT
        and 'Rect(srcX0, 0, srcX0 + srcLado, srcLado)' in KT)
confere('foto fixa com filtro (sem picotar/borrar)',
        'p.isFilterBitmap = true' in KT.split(
            'private fun desenharRetrato', 1)[1][:3000])
confere('fundo roxo escuro (26,12,48)',
        'Color.rgb(26, 12, 48)' in KT)
confere('lado direito espelhado (olha pro centro)',
        'if (r.centerX() > 480f)' in KT.split(
            'private fun desenharRetrato', 1)[1][:3000])
confere('Assombrado em silhueta de rosto + olhos da skin',
        'def.nome == "ASSOMBRADO"' in KT.split(
            'private fun desenharRetrato', 1)[1][:3000]
        and 'corOlhosAssombrado(skin)' in KT.split(
            'private fun desenharRetrato', 1)[1][:4500])
confere('sem corpo inteiro antigo no retrato do chefao',
        'desenharAssombradoForma' not in KT.split(
            'private fun desenharRetrato', 1)[1][:4500])

# Geometria do HUD Opcao A
confere('retrato esquerdo 80x80 abaixo da barra (24,62)',
        'RectF(24f, 62f, 104f, 142f)' in KT)
confere('retrato direito 80x80 abaixo da barra (856,62)',
        'RectF(856f, 62f, 936f, 142f)' in KT)
confere('moldura amarela esquerda / vermelha direita',
        'corMoldura = Color.rgb(250, 204, 21)' in KT
        and 'corMoldura = Color.rgb(248, 113, 113)' in KT)
confere('nome ao lado do retrato (114 / 846, base 100)',
        'nomeExibido(j1), 114f, 100f, 30f' in KT
        and '846f, 100f, 30f' in KT)
confere('pausa no centro sob o timer (fora do retrato)',
        'RectF(456f, 104f, 504f, 140f)' in KT
        and 'RectF(888f, 104f, 944f, 152f)' not in KT)
confere('chips dos times abaixo do retrato (y148-190)',
        'RectF(x, 148f, x + 104f, 190f)' in KT)
confere('combo fora do retrato/chips (200/760, 172/216)',
        'if (comboLado == 0) 200f else 760f' in KT
        and 'if (ehEliminacao()) 216f else 172f' in KT)
confere('ASSOMBRADO/DARKNESS cabem no chip (8f/10f)',
        'nome.length > 8 -> 8f' in KT
        and 'nome.length == 8 -> 10f' in KT)

# Sem colisao geometrica (caixas do HUD)
def colide(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] \
        and b[1] < a[3]
retrato_e, retrato_d = (24, 62, 104, 142), (856, 62, 936, 142)
barra_e, barra_d = (24, 12, 432, 60), (528, 12, 936, 60)
pausa = (456, 104, 504, 140)
chip_e, chip_d = (28, 148, 348, 190), (612, 148, 932, 190)
timer = (436, 8, 524, 82)
for nome, a, b in [
        ('retrato x barra esquerda', retrato_e, barra_e),
        ('retrato x barra direita', retrato_d, barra_d),
        ('retrato x pausa', retrato_d, pausa),
        ('retrato x chips esquerda', retrato_e, chip_e),
        ('retrato x chips direita', retrato_d, chip_d),
        ('pausa x timer', pausa, timer)]:
    confere(f'sem colisao: {nome}', not colide(a, b))

# Recorte real em todas as skins: quadrado dentro do sprite
# e com rosto de verdade (cobertura alfa alta no quadrado)
ROSTO = dict(esperado, guigo=(0.32, 0.76))
for pasta, (x0, x1) in ROSTO.items():
    for skin in range(1, 6):
        im = Image.open(os.path.join(
            RAIZ, f'app/src/main/assets/sprites/{pasta}/'
            f'skin{skin}/idle.png')).convert('RGBA')
        cx0, cx1 = int(im.width * x0), int(im.width * x1)
        lado = min(cx1 - cx0, im.height)
        corte = im.crop((cx0, 0, cx0 + lado, lado))
        alfa = corte.getchannel('A')
        cobertura = sum(1 for v in alfa.getdata() if v > 40) \
            / (lado * lado)
        confere(f'{pasta} skin{skin}: recorte {lado}px '
                f'cobertura {cobertura:.0%}',
                lado >= 80 and cobertura > 0.45)

# Preservado: escala/proporcao, Punho Sismico, estilos, logo
confere('proporcao do Darkness preservada (0.30.3)',
        KT.count('alturaEscala = 1.02f') >= 7
        and 'larguraEscala = 0.7336f' in KT
        and 'larguraEscala = 0.6931f' in KT)
confere('Punho Sismico preservado',
        'botaoEspecial = "SÍSMICO"' in KT)
confere('logo presente (Opcao A intocada)',
        os.path.exists(os.path.join(
            RAIZ, 'app/src/main/assets/logo.png')))
confere('sem raposa (so mencao "sem raposa" em comentario)',
        '"raposa"' not in KT and 'sprites/raposa' not in KT)

print()
if falhas:
    print(f'{len(falhas)} FALHA(S): ' + ', '.join(falhas))
    sys.exit(1)
print('TODOS OS TESTES 0.30.4 PASSARAM')
