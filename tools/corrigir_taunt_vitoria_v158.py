#!/usr/bin/env python3
"""PARIDADE FINA PIU/BATUTA (0.158.0).

Restos conhecidos da 0.157.0 (folhas rejeitadas):
- Piu taunt: desenho antigo 138x259 (baixo, borrado
  ao escalar pra tela 431). Vira a pose aprovada
  Piu C p_aponta (apontando = provocacao, bone,
  cordao reto, azul detalhado), reescalada pra
  altura de tela do taunt (431 = 440*0.98), pes na
  base. Mesmo precedente do Nuscas (taunt/vitoria
  = assinatura aprovada n_chama).
- Batuta taunt: desenho antigo sentado/cortado na
  cintura (sem pernas). Vira variante do taunt2
  aprovado D (corpo inteiro, barba cheia, chifres
  de metal), reescalado pra 431.
- Piu vitoria (194x352) e Batuta vitoria (172x264):
  poses boas (Piu agachado rindo; Batuta bracos
  pra cima, barba cheia) mas em resolucao antiga,
  borradas ao escalar pra 440. Normalizadas pra
  altura de tela 440 com Lanczos + nitidez suave;
  mesma pose/rosto/roupa, so resolucao.
taunt2/vitoria2 dos dois ja eram 440 e ficam.
Nenhum clip/tick/caixa/dano muda. Honestidade:
reuso de pose aprovada + reescala declarada, nao
e desenho novo quadro a quadro KOF 2002.
"""
import pathlib

from PIL import Image, ImageFilter

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SPR = RAIZ / 'app/src/main/assets/sprites'


def reescala(origem, destino, altura):
    im = Image.open(origem).convert('RGBA')
    largura = round(im.width * altura / im.height)
    nova = im.resize((largura, altura), Image.LANCZOS)
    nova = nova.filter(ImageFilter.UnsharpMask(
        radius=2, percent=60, threshold=2))
    nova.save(destino)
    print(destino.relative_to(RAIZ), im.size,
          '->', nova.size)


# Piu taunt = p_aponta aprovado C em 431
reescala(SPR / 'piu/skin1/p_aponta.png',
         SPR / 'piu/skin1/taunt.png', 431)
# Batuta taunt = taunt2 aprovado D em 431
reescala(SPR / 'rodolpho/skin1/taunt2.png',
         SPR / 'rodolpho/skin1/taunt.png', 431)
# Vitorias antigas normalizadas pra 440
reescala(SPR / 'piu/skin1/vitoria.png',
         SPR / 'piu/skin1/vitoria.png', 440)
reescala(SPR / 'rodolpho/skin1/vitoria.png',
         SPR / 'rodolpho/skin1/vitoria.png', 440)
