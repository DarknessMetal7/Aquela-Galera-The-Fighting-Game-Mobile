#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Reversao do visual original (0.30.7, pedido do Guigo).

Alex, Nuscas e Mushi voltam ao visual de ANTES das repinturas
recentes de roupa, byte a byte dos backups, sem repintura nova:
- Alex: sprites-alex-antes-paleto-mafia.zip (skin1, 30 poses) --
  bandana azul, camiseta preta, jeans; boca original nitida
  (identico ao sprites-antes-expressoes.zip nas 23 poses em que
  os dois backups se sobrepoem). Sem paleto, sem chapeu fedora.
- Nuscas e Mushi: sprites-antes-roupa-unica.zip (skin1, 30
  poses cada) -- Nuscas de camiseta verde (sem casaco/touca) e
  Mushi de camisa vermelha (sem avental de tatuador).
Darkness (roupa principal, maos em garra), Batuta e Piu azul
detalhado NAO sao tocados. A proporcao do Darkness e escala no
codigo (alturaEscala 1.02 + larguraEscala que iguala a largura),
entao restaurar os PNGs originais nao muda a proporcao.

Na primeira execucao guarda os 180 PNGs atuais (estado 0.30.6,
com mafioso/casaco/avental) em
tools/sprites-antes-reversao-v307.zip, pra reversao ser
reversivel. Reempacota tools/sprites.zip so com skin1
(6 x 30 = 180 PNGs), na mesma ordem de antes.
"""
import os
import zipfile

RAIZ = os.path.join(os.path.dirname(__file__), '..')
SPRITES = os.path.join(RAIZ, 'app/src/main/assets/sprites')
BACKUP_ATUAL = os.path.join(
    RAIZ, 'tools/sprites-antes-reversao-v307.zip')
SPRITES_ZIP = os.path.join(RAIZ, 'tools/sprites.zip')
PERSONAGENS = ['guigo', 'rodolpho', 'nuscas', 'piu', 'mushi',
               'alex']
FONTES = {
    'alex': os.path.join(
        RAIZ, 'tools/sprites-alex-antes-paleto-mafia.zip'),
    'nuscas': os.path.join(
        RAIZ, 'tools/sprites-antes-roupa-unica.zip'),
    'mushi': os.path.join(
        RAIZ, 'tools/sprites-antes-roupa-unica.zip'),
}


def arquivos_assets():
    saida = []
    for nome in PERSONAGENS:
        pasta = os.path.join(SPRITES, nome, 'skin1')
        for arq in sorted(os.listdir(pasta)):
            if arq.endswith('.png'):
                saida.append(f'sprites/{nome}/skin1/{arq}')
    return saida


def main():
    nomes = arquivos_assets()
    assert len(nomes) == 180, len(nomes)

    # backup reversivel do estado atual (so na 1a vez)
    if not os.path.exists(BACKUP_ATUAL):
        with zipfile.ZipFile(BACKUP_ATUAL, 'w',
                             zipfile.ZIP_DEFLATED) as z:
            for nome in nomes:
                z.write(os.path.join(
                    SPRITES, nome.removeprefix('sprites/')), nome)
        print(f'backup do estado atual: {BACKUP_ATUAL} '
              f'({len(nomes)} PNGs)')

    # restaura byte a byte os 90 PNGs originais
    restaurados = 0
    for pers, fonte in FONTES.items():
        with zipfile.ZipFile(fonte) as z:
            assert z.testzip() is None, fonte
            poses = sorted(
                n for n in z.namelist()
                if n.startswith(f'sprites/{pers}/skin1/')
                and n.endswith('.png'))
            assert len(poses) == 30, (pers, len(poses))
            for nome in poses:
                destino = os.path.join(
                    SPRITES, nome.removeprefix('sprites/'))
                with open(destino, 'wb') as f:
                    f.write(z.read(nome))
                restaurados += 1
        print(f'{pers}: 30 poses restauradas de '
              f'{os.path.basename(fonte)}')
    assert restaurados == 90

    # reempacota sprites.zip (180, mesma ordem)
    with zipfile.ZipFile(SPRITES_ZIP, 'w',
                         zipfile.ZIP_DEFLATED) as z:
        for nome in nomes:
            z.write(os.path.join(
                SPRITES, nome.removeprefix('sprites/')), nome)
    with zipfile.ZipFile(SPRITES_ZIP) as z:
        assert z.testzip() is None
        assert len(z.namelist()) == 180
    print('sprites.zip reempacotado: 180 PNGs skin1')


if __name__ == '__main__':
    main()
