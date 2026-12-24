#!/usr/bin/env python3
"""Renders-espelho 365-367 (Mobile 0.83.0 biblioteca
de replays). Espelho da tela nova + paineis de
regras/fluxo. NAO sao capturas do aparelho.
Guardados, nao mostrar ainda (regra 3 imagens/3h)."""
import pathlib
from PIL import Image, ImageDraw

RAIZ = pathlib.Path(__file__).resolve().parent.parent
OUT = RAIZ / 'renders'
VW, VH = 960, 540

fonte_v80 = (RAIZ / 'tools/gerar_renders_v80_praca.py') \
    .read_text().split('# 356 luta na praca')[0]
ns = {'__file__': str(RAIZ / 'tools/gerar_renders_v80_praca.py')}
exec(fonte_v80, ns)
praca, lutador, hud = ns['praca'], ns['lutador'], ns['hud']
texto, fonte = ns['texto'], ns['fonte']

AMARELO = (250, 204, 21)
ROXO = (216, 180, 254)
ROXO2 = (200, 180, 230)
VERDE = (74, 222, 128)
VERMELHO = (239, 68, 68)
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


# 365 espelho da tela REPLAYS (lista, 5 por pagina)
im = praca(dx=6, t=1.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(8, 5, 22, 205))
d.text((54, 40), 'REPLAYS', font=fonte(44),
       fill=BRANCO, anchor='lm')
d.polygon([(56, 76), (300, 76), (286, 86), (48, 86)],
          fill=(220, 38, 38))
d.text((56, 104), '7 de 12 guardados · ★ fixado não sai sozinho',
       font=fonte(17), fill=ROXO2, anchor='lm')
itens = [
    ('1º', 'DARKNESS × ALEX · VS CPU 1 VS 1',
     '18/12 às 21:42 · 1:18 de luta · 412 KB', False),
    ('2º', 'DARKNESS × ASSOMBRADO · ARCADE…',
     '18/12 às 21:30 · 2:04 de luta · 655 KB', True),
    ('3º', 'MUSHI × PIU · VS JOGADOR 2 VS 2',
     '17/12 às 20:15 · 3:41 de luta · 1,2 MB', False),
    ('4º', 'BATUTA × NUSCAS · ARCADE 3 VS 3',
     '17/12 às 19:58 · 4:12 de luta · 1,4 MB', False),
    ('5º', 'DARKNESS × ALEX · VS CPU 1 VS 1…',
     '16/12 às 22:03 · 0:47 de luta · 260 KB', False),
]
for k, (num, rotulo, sub, fav) in enumerate(itens):
    y = 136 + k * 60
    d.rounded_rectangle([52, y, 908, y + 52], 10,
                        fill=(34, 24, 62, 235),
                        outline=AMARELO if fav else (110, 80, 180),
                        width=2)
    d.text((84, y + 26), num, font=fonte(20),
           fill=AMARELO if k == 0 else ROXO2, anchor='lm')
    d.text((128, y + 17), rotulo, font=fonte(20),
           fill=BRANCO, anchor='lm')
    d.text((128, y + 39), sub, font=fonte(15),
           fill=ROXO2, anchor='lm')
    d.rounded_rectangle([596, y + 8, 716, y + 44], 9,
                        fill=(109, 40, 217, 255),
                        outline=AMARELO, width=2)
    texto(d, '▶ ASSISTIR', 656, y + 27, 17, BRANCO)
    d.rounded_rectangle([726, y + 8, 786, y + 44], 9,
                        fill=(90, 60, 4, 230) if fav
                        else (20, 10, 38, 230),
                        outline=AMARELO if fav else (139, 92, 246),
                        width=2)
    texto(d, '★' if fav else '☆', 756, y + 27, 24,
          AMARELO if fav else ROXO2)
    d.rounded_rectangle([796, y + 8, 892, y + 44], 9,
                        fill=(40, 8, 16, 230),
                        outline=VERMELHO, width=2)
    texto(d, 'APAGAR', 844, y + 27, 17, (252, 165, 165))
d.text((291, 489), 'página 1 de 2', font=fonte(17),
       fill=ROXO2, anchor='mm')
d.rounded_rectangle([380, 464, 580, 514], 10,
                    fill=(34, 24, 62, 235),
                    outline=(139, 92, 246), width=2)
texto(d, '◀  VOLTAR', 480, 490, 22, BRANCO)
d.rounded_rectangle([748, 464, 908, 514], 10,
                    fill=(34, 24, 62, 235),
                    outline=(139, 92, 246), width=2)
texto(d, 'PRÓXIMA ▶', 828, 490, 20, BRANCO)
im.save(OUT / '365-biblioteca-replays-lista.png')

# 366 apagar com confirmacao + tetos/estrela
im = praca(dx=-8, t=2.4)
d = painel(im, 'APAGAR E FIXAR — SEM ACIDENTE (0.83.0)')
# linha em confirmacao (espelho)
d.rounded_rectangle([92, 118, 868, 170], 10,
                    fill=(60, 8, 16, 245),
                    outline=VERMELHO, width=2)
d.text((116, 145), 'Apagar esse replay pra sempre?',
       font=fonte(20), fill=BRANCO, anchor='lm')
d.rounded_rectangle([520, 126, 680, 162], 9,
                    fill=(153, 27, 27, 255),
                    outline=VERMELHO, width=2)
texto(d, 'SIM, APAGAR', 600, 145, 18, BRANCO)
d.rounded_rectangle([692, 126, 852, 162], 9,
                    fill=(20, 10, 38, 255),
                    outline=(139, 92, 246), width=2)
texto(d, 'NÃO, VOLTA', 772, 145, 18, BRANCO)
linha(d, 222, 'Guardados de uma vez', 'até 12 lutas · 64 MB')
linha(d, 268, 'Encheu a lista', 'sai a mais antiga', AMARELO)
linha(d, 314, '★ fixado com estrela', 'não sai sozinho')
linha(d, 360, 'Luta que acabou de fechar',
      'nunca é a apagada', AMARELO)
linha(d, 406, 'Voltar do Android',
      'cancela a confirmação')
texto(d, 'Apagar pede confirmação na própria linha',
      480, 458, 19, ROXO)
im.save(OUT / '366-biblioteca-replays-apagar-fixar.png')

# 367 fluxo completo + migracao + corrompido
im = praca(dx=14, t=3.1)
d = painel(im, 'DA LUTA PRA LISTA — E DE VOLTA (0.83.0)')
linha(d, 150, 'Luta fechou (Arcade/VS/PvP)',
      'guarda um arquivo novo')
linha(d, 196, 'MENU > REPLAYS',
      'lista com data, duração e tamanho', AMARELO)
linha(d, 242, 'ASSISTIR',
      'pausa · ±5s · 0,5×/1×/2×')
linha(d, 288, 'Sair do replay',
      'volta pra lista, não pro menu', AMARELO)
linha(d, 334, 'Replay da versão antiga',
      'migra sozinho pra lista')
linha(d, 380, 'Arquivo corrompido',
      'sai da lista com aviso', VERMELHO)
texto(d, 'Treino e demonstração continuam sem gravar',
      480, 452, 19, ROXO)
im.save(OUT / '367-biblioteca-replays-fluxo.png')
print('renders 365-367 gerados (espelho, nao captura)')
