#!/usr/bin/env python3
"""Renders-espelho 359-361 (Mobile 0.81.0 blindagem).
Paineis explicativos + luta na praca com sprites reais.
NAO sao capturas do aparelho. Guardados, nao mostrar
ainda (regra 3 imagens/3h)."""
import pathlib
from PIL import Image, ImageDraw

RAIZ = pathlib.Path(__file__).resolve().parent.parent
OUT = RAIZ / 'renders'
VW, VH = 960, 540

# reaproveita o espelho da praca/HUD/lutador da v80
fonte_v80 = (RAIZ / 'tools/gerar_renders_v80_praca.py') \
    .read_text().split('# 356 luta na praca')[0]
ns = {'__file__': str(RAIZ / 'tools/gerar_renders_v80_praca.py')}
exec(fonte_v80, ns)
praca, lutador, hud = ns['praca'], ns['lutador'], ns['hud']
texto, fonte = ns['texto'], ns['fonte']

AMARELO = (250, 204, 21)
ROXO = (216, 180, 254)
VERDE = (74, 222, 128)
VERMELHO = (248, 113, 113)
BRANCO = (255, 255, 255)


def painel(im, titulo):
    d = ImageDraw.Draw(im, 'RGBA')
    d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 165))
    d.rounded_rectangle([60, 46, 900, 494], 18,
                        fill=(18, 14, 36, 240),
                        outline=AMARELO, width=3)
    texto(d, titulo, 480, 86, 30, AMARELO)
    return d


def linha(d, y, rotulo, valor, cor=VERDE):
    d.text((110, y), rotulo, font=fonte(21),
           fill=BRANCO, anchor='lm')
    d.text((850, y), valor, font=fonte(21),
           fill=cor, anchor='rm')


# 359 luta normal na praca: blindagem nao muda o jogo
im = praca(dx=12)
lutador(im, 'guigo', 'soco', 330)
lutador(im, 'alex', 'bloquear', 650, flip=True)
hud(im, '▲ DARKNESS 86%', '■ ALEX 64%')
d = ImageDraw.Draw(im, 'RGBA')
d.rounded_rectangle([180, 492, 780, 530], 10,
                    fill=(10, 6, 24, 220),
                    outline=AMARELO, width=2)
texto(d, '0.81.0 BLINDAGEM: visual e gameplay iguais',
      480, 511, 20, AMARELO)
im.save(OUT / '359-luta-praca-blindagem.png')

# 360 PvP + replay: tetos durante a leitura
im = praca(dx=-14, t=2.6)
d = painel(im, 'PVP E REPLAY SEM ESTOURAR MEMÓRIA')
linha(d, 150, 'Linha gigante do amigo (flood)',
      'descartada sem guardar')
linha(d, 196, 'Memória guardada na leitura',
      'máx. 8 KB', AMARELO)
linha(d, 242, 'Fila de envio com amigo travado',
      'teto 512')
linha(d, 288, 'Replay corrompido/bomba .gz',
      'para nos tetos')
linha(d, 334, 'Quadros do replay', 'máx. 12.000',
      AMARELO)
linha(d, 380, 'Salvar replay 2x ao mesmo tempo',
      'um por vez, sem misturar')
texto(d, 'Protocolo igual: amigo na versão antiga continua jogando',
      480, 452, 19, ROXO)
im.save(OUT / '360-pvp-replay-blindagem.png')

# 361 save + anti-crash
im = praca(dx=20, t=3.4)
d = painel(im, 'SAVE E ANTI-CRASH')
linha(d, 150, 'Uma opção salva com tipo estranho',
      'só ela volta ao padrão')
linha(d, 196, 'Suas outras opções e desafios',
      'ficam intactos')
linha(d, 242, 'Recordes estranhos',
      'saneados, tabela estável')
linha(d, 288, 'Erro esporádico recuperado',
      'não expulsa mais da luta')
linha(d, 334, 'Só 30 erros seguidos (0,5 s)',
      'voltam pro título', AMARELO)
linha(d, 380, 'Toque, controle, voltar, desenho',
      'todos com rede de segurança')
texto(d, 'Frame data, dano, caixas e balanceamento: intocados',
      480, 452, 19, ROXO)
im.save(OUT / '361-save-anticrash-blindagem.png')
print('renders 359-361 gerados (espelho, nao captura)')
