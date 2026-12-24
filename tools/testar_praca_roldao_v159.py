#!/usr/bin/env python3
"""PRACA DA ROLDAO (0.159.0): pedido do Guigo.

O cenario da praca (id interno 4) passa a se chamar
Praca da Roldao em tudo que aparece: nomeCenario()
(VS/canto/TalkBack), placa do coreto, OPCOES >
Cenario e COMANDOS. Id 4, chave op_cenario, PvP
START/SNAP numericos, replay e tema 4 intactos.
Sem Java/Kotlin local: nao e o APK.
"""
import pathlib
import re

from PIL import Image, ImageFont

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/'
      'darknessmetal7/guigofighters/'
      'MainActivity.kt').read_text()
ANTES = (RAIZ / 'tools/MainActivity-antes-v159-'
         'praca-roldao.kt.bak').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
README = (RAIZ / 'README.md').read_text()
WF = (RAIZ / '.github/workflows/build.yml').read_text()
falhas, total = [], 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') +
          f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


# codigo sem comentarios (historico pode citar o nome
# antigo; texto visivel nao pode)
code = re.sub(r'/\*.*?\*/', '', KT, flags=re.S)
code = re.sub(r'(?m)^\s*//.*$', '', code)

confere('versao 0.159.0 code 218 (sem declarar 1.0)',
        'versionCode = 218' in GRADLE and
        'versionName = "0.159.0"' in GRADLE and
        'VERSAO_JOGO = "0.159.0"' in KT and
        'Mobile 0.159.0 (PRACA DA ROLDAO)' in KT)
confere('README 0.159.0 no topo, nome oficial',
        '> **0.159.0 (PRAÇA DA ROLDÃO' in README[:400]
        and 'Aquela Galera - The Fighting Game'
        in README)
confere('workflow 0.159.0 code 218, sprites 455',
        '0.159.0 (code 218)' in WF and '455' in WF)
confere('backup da 0.158.0 guardado',
        'VERSAO_JOGO = "0.158.0"' in ANTES and
        '"PRAÇA DA TURMA"' in ANTES)

# nome novo em todos os pontos visiveis
for nome, trecho in (
        ('nomeCenario VS/canto/TalkBack',
         '4 -> "PRAÇA DA ROLDÃO"'),
        ('placa desenhada do coreto',
         'texto(c, "PRAÇA DA ROLDÃO", cx, 212f, 25f,'),
        ('OPCOES > Cenario',
         '4 -> "Praça da Roldão"'),
        ('COMANDOS cenarios',
         'Praça da Roldão (coreto, relógio, fonte')):
    confere(nome, trecho in code)
confere('nome antigo fora do codigo visivel',
        'Praça da Turma' not in code and
        'PRAÇA DA TURMA' not in code)
confere('VS e canto usam nomeCenario()',
        code.count('nomeCenario()') >= 3 and
        'texto(c, nomeCenario(),' in code)
confere('TalkBack fala nomeCenario()',
        'nomeCenario().lowercase()' in code)

# placa: texto novo cabe na faixa de 300px do coreto
fonte = ImageFont.truetype(
    '/usr/share/fonts/truetype/dejavu/'
    'DejaVuSans-Bold.ttf', 25)
larg = fonte.getlength('PRAÇA DA ROLDÃO')
confere('placa cabe na faixa (300px)', larg < 300,
        f'{larg:.0f}px')

# IDs/save/PvP/replay intactos (so o nome muda)
for nome, trecho in (
        ('id interno segue 4 (desenho)',
         'else if (cenario == 4)'),
        ('escolherCenario devolve 4',
         'return if (sobrevivenciaVitorias % 2 == 0) 4'),
        ('opcao fixa comum manda (0.161.3 sem Terror)',
         'if (cenarioOpcao in listOf(1, 2, 4))'),
        ('chave salva op_cenario igual',
         'lerInt("op_cenario", 0)' in code and
         '.putInt("op_cenario", cenarioOpcao)' in code),
        ('PvP host so palco comum (0.161.3)',
         'else listOf(1, 2, 4).random()'),
        ('SNAP numerico com clamp 1..4',
         'cenario = campos[4].toInt().coerceIn(1, 4)'),
        ('tema musical segue o cenario 4',
         'cenario.coerceIn(1, 4)')):
    ok = trecho if isinstance(trecho, bool) \
        else trecho in code
    confere(nome, ok)

# diff contra backup: so cabecalho/versao/4 textos
def linhas_texto(fonte):
    return [l for l in fonte.splitlines()
            if 'Praça da' in l or 'PRAÇA DA' in l]
confere('backup tinha 4 textos com nome antigo',
        len(linhas_texto(ANTES)) == 4 and
        all('Turma' in l or 'TURMA' in l
            for l in linhas_texto(ANTES)))
confere('agora 4 textos, todos Roldao',
        len(linhas_texto(KT)) == 4 and
        all('Roldão' in l or 'ROLDÃO' in l
            for l in linhas_texto(KT)))

for n in (581, 582, 583):
    arqs = list((RAIZ / 'renders').glob(f'{n}-*.png'))
    ok = len(arqs) == 1 and \
        Image.open(arqs[0]).size == (960, 540)
    confere(f'render-espelho {n} guardado 960x540', ok,
            arqs[0].name if arqs else 'ausente')

print(f'\n{total - len(falhas)}/{total} OK',
      ('FALHAS: ' + ', '.join(falhas)) if falhas else '')
raise SystemExit(1 if falhas else 0)
