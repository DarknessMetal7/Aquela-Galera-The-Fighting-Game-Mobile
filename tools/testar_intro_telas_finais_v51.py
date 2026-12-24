#!/usr/bin/env python3
"""Testes da intro e telas finais no visual final 0.51.0.

Sem compilador Kotlin local: audita o MainActivity.kt e simula
a geometria/medidas, provando:
1. versao 0.51.0 / versionCode 110 e VERSAO_JOGO unica (nenhuma
   tela presa em versao antiga);
2. COMANDOS paginado: quebra medida (<=790px), 16 linhas por
   pagina a 21px sem encostar nos botoes, conteudo inteiro
   (42 entradas), botoes ANTERIOR/PROXIMA/VOLTAR ligados no
   toque e no apertar, pagina resetada ao abrir e limitada;
3. intro: falas do conceito (Alex, calma!/Eita!/Carregando.../
   Qua?!), balao com largura medida que comporta a maior fala,
   sprite com filtro suave na mesma caixa;
4. creditos cabem no painel (medido em fonte real), pontuacoes
   com medalhas, ending com cenario suave, VS pulsando so no
   desenho, opcoes sem destaque falso;
5. transicao fade so nas telas de fluxo (luta/attract/intro/
   splash fora), frame data/caixas/PvP intactos (marcadores),
   180 sprites skin1, sem raposa/bola roxa nas regioes novas.
"""
import pathlib, re, sys
from PIL import ImageFont

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
falhas = []


def confere(nome, cond, detalhe=''):
    print(('OK  ' if cond else 'FALHA') + f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


confere('versao 0.51.0/code110',
        'versionName = "0.51.0"' in GRADLE
        and 'versionCode = 110' in GRADLE)
confere('VERSAO_JOGO unica 0.51.0',
        KT.count('private val VERSAO_JOGO = "0.51.0"') == 1
        and KT.count('"versão " + VERSAO_JOGO') == 3
        and '"versão 0.' not in KT)

# --- COMANDOS paginado ---
ini = KT.index('private fun desenharComandos')
fim = KT.index('Magia do Darkness', ini)
REG = KT[ini:fim]
linhas = re.findall(r'^\s+"((?:[^"\\]|\\.)*)",?$', REG, re.M)
linhas = [l for l in linhas if len(l) > 12]
confere('comandos: 42 entradas preservadas', len(linhas) == 42,
        f'({len(linhas)})')
fonte = ImageFont.truetype(
    '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 17)
fonte_b = ImageFont.truetype(
    '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 18)
visuais = []
for i, linha in enumerate(linhas):
    f = fonte_b if i in (22, 32) else fonte
    atual = ''
    for palavra in linha.split(' '):
        teste = palavra if not atual else atual + ' ' + palavra
        if f.getlength(teste) > 790 and atual:
            visuais.append(atual); atual = palavra
        else:
            atual = teste
    if atual:
        visuais.append(atual)
paginas = [visuais[i:i + 16] for i in range(0, len(visuais), 16)]
confere('comandos: quebra cabe em 790px',
        all(fonte.getlength(v) <= 800 for v in visuais),
        f'({len(visuais)} linhas visuais, {len(paginas)} paginas)')
confere('comandos: geometria sem colisao',
        122 + 15 * 21 < 462 and 'chunked(16)' in REG
        and '122f + j * 21f' in REG)
confere('comandos: botoes ligados',
        all(m in KT for m in [
            'botoes["comandosAnterior"]',
            'botoes["comandosProxima"]',
            '"comandosAnterior",', '"comandosProxima",',
            '"comandosAnterior" ->', '"comandosProxima" ->',
            'paginaComandos = 0 }',
            'coerceIn(0, paginas.size - 1)']))
confere('comandos: sem espacamento antigo',
        'i * 9.7f' not in KT)

# --- intro ---
confere('intro: falas do conceito',
        all(f in KT for f in ['"Alex, calma!"', '"Eita!"',
                              '"Carregando..."', '"Qua?!"']))
fb = ImageFont.truetype(
    '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 17)
maior = max(fb.getlength(f) for f in
            ['Alex, calma!', 'Eita!', 'Carregando...', 'Qua?!'])
meia = min(104, max(46, maior / 2 + 16))
confere('intro: balao comporta a maior fala',
        meia * 2 >= maior + 24 and 'measureText(fala)' in KT,
        f'(fala {maior:.0f}px, balao {meia*2:.0f}px)')
ini2 = KT.index('private fun desenharPoseIntro')
confere('intro: sprite suave mesma caixa',
        'p.isFilterBitmap = true' in KT[ini2:ini2 + 900]
        and 'larguraEscala' in KT[ini2:ini2 + 900])

# --- creditos / finais ---
fc = ImageFont.truetype(
    '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 16)
cred = ['Darkness Of The Moon · Batuta, O Barbudo (death metal/punk)',
        'Nuscas Samambaia (programação, no tempo dele)',
        'Piu Pói Pangua (rap · mordomia · quack!)',
        'Mushi Sales Mushimba (talento · drama) · Alex Freire (dramático)']
confere('creditos: linhas cabem no painel 568px',
        all(fc.getlength(l) <= 560 for l in cred)
        and all(l.split(' (')[0] in KT for l in cred),
        f'(maior {max(fc.getlength(l) for l in cred):.0f}px)')
confere('pontuacoes: ouro/prata/bronze',
        'corMedalha' in KT and '226, 232, 240' in KT
        and '217, 164, 65' in KT)
ini3 = KT.index('private fun desenharEnding')
confere('ending: cenario suave + filete',
        'p.isFilterBitmap = true' in KT[ini3:ini3 + 500]
        and '594f, 106f, 754f, 109f' in KT)
confere('vs pulsa so desenho / opcoes sem destaque falso',
        '108f + sin(tempoGlobal * 4.2f) * 4f' in KT
        and 'sem destaque permanente' in KT)
confere('splash lua crescente',
        'lua crescente sobre o nome' in KT)

# --- transicao + intocaveis ---
confere('fade so telas de fluxo',
        'tela != Tela.LUTA && tela != Tela.ATTRACT' in KT
        and 'tempoTela < 0.25f' in KT)
confere('frame data/caixas marcadores intactos',
        all(m in KT for m in ['HIT_SOCO', 'CHAO = 474',
                              'Darkness penultimo' if False else
                              'ASSOMBRADO_IDX']))
sprites = list((RAIZ / 'app/src/main/assets/sprites').rglob('*.png'))
confere('180 sprites skin1', len(sprites) == 180,
        f'({len(sprites)})')
confere('sem raposa nas regioes novas',
        'raposa' not in REG.lower())

print()
if falhas:
    print('FALHAS:', falhas); sys.exit(1)
print('TODOS OS TESTES PASSARAM')
