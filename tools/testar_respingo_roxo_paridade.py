#!/usr/bin/env python3
"""Auditoria do respingo roxo limpo (Mobile 0.35.0/code94 /
R36S v1.11.0): bug do Guigo no render 217 painel ATIVO --
particulas roxas soltas do guigo/soco sobre o rosto do Alex.
Confere: nenhum componente roxo destacado pequeno (<=260 px)
nas poses conferidas, corpo/mao/chama ligada intactos vs
backup, arco grande do especial preservado, Mobile x R36S
byte a byte no guigo, sprites.zip = assets, renders 221/100.
3DS nao entra aqui (outro agente cuida)."""
import hashlib
import io
import json
import pathlib
import sys
import zipfile

import numpy as np
from PIL import Image
from scipy import ndimage

H = pathlib.Path.home()
MOB = H / 'workspace/jogo-luta-3ds/mobile'
SPR = MOB / 'app/src/main/assets/sprites'
GUIGO_M = SPR / 'guigo/skin1'
GUIGO_R = (H / 'workspace/r36s-ports/aquela-galera/gamedata/'
           'sprites/guigo/skin1')
POSES = ['soco', 'soco2', 'especial', 'especial2',
         'chute', 'chute2', 'vitoria', 'vitoria2',
         'taunt', 'taunt2']
COM_RESPINGO = ['soco', 'soco2', 'especial', 'especial2',
                'chute', 'chute2', 'vitoria2', 'taunt2']
falhas = []


def ok(cond, msg):
    print(('OK  ' if cond else 'FALHA ') + msg)
    if not cond:
        falhas.append(msg)


sys.path.insert(0, str(MOB / 'tools'))
from limpar_respingo_roxo_guigo import mascara_respingo  # noqa: E402

gradle = (MOB / 'app/build.gradle.kts').read_text()
r36 = (H / 'workspace/r36s-ports/aquela-galera/src/main.c').read_text()
port = json.loads((H / 'workspace/r36s-ports/aquela-galera/'
                   'port.json').read_text())
ok('versionCode = 94' in gradle and 'versionName = "0.35.0"' in gradle,
   'Mobile 0.35.0/code94')
ok('#define VERSAO "1.11.0"' in r36
   and r36.count('strcmp(VERSAO,"1.11.0")') == 4,
   'R36S v1.11.0 (define + testes internos)')
ok(port['attr']['desc'].startswith('v1.11.0: DEFESA PERFEITA'),
   'port.json v1.11.0 no topo da descricao')

backup = zipfile.ZipFile(
    MOB / 'tools/sprites-antes-limpeza-respingo-roxo-v341.zip')
ok(backup.testzip() is None and len(backup.namelist()) == 180,
   'backup de antes: 180 PNGs integros')

# so as 8 poses com respingo mudaram vs backup; resto intacto
mudaram = []
for nome in backup.namelist():
    atual = (SPR / nome.removeprefix('sprites/')).read_bytes()
    if hashlib.md5(atual).digest() != hashlib.md5(
            backup.read(nome)).digest():
        mudaram.append(nome)
ok(sorted(mudaram) == sorted(
    f'sprites/guigo/skin1/{p}.png' for p in COM_RESPINGO),
   f'so mudaram as 8 poses com respingo ({len(mudaram)})')

# Mobile x R36S: guigo/skin1 byte a byte (30 poses)
iguais = all((GUIGO_M / f.name).read_bytes()
             == (GUIGO_R / f.name).read_bytes()
             for f in GUIGO_M.glob('*.png'))
ok(iguais and len(list(GUIGO_M.glob('*.png'))) == 30,
   'guigo/skin1 Mobile = R36S byte a byte (30 poses)')

# sprites.zip = assets (180)
z = zipfile.ZipFile(MOB / 'tools/sprites.zip')
ok(z.testzip() is None and len(z.namelist()) == 180 and all(
    z.read(n) == (SPR / n.removeprefix('sprites/')).read_bytes()
    for n in z.namelist()), 'sprites.zip 180 PNGs = assets')


def componentes(rgba):
    lab, num = ndimage.label(rgba[:, :, 3] > 10,
                             structure=np.ones((3, 3)))
    tam = ndimage.sum(rgba[:, :, 3] > 10, lab, range(1, num + 1))
    return lab, num, tam


for pose in POSES:
    atual_p = Image.open(GUIGO_M / f'{pose}.png')
    antes_p = Image.open(io.BytesIO(
        backup.read(f'sprites/guigo/skin1/{pose}.png')))
    atual = np.array(atual_p.convert('RGBA'))
    antes = np.array(antes_p.convert('RGBA'))
    _, nucleo, _ = mascara_respingo(atual)
    _, nucleo_antes, _ = mascara_respingo(antes)
    ok(nucleo == 0, f'{pose}: sem particula roxa solta pequena')
    if pose in COM_RESPINGO:
        ok(nucleo_antes > 0,
           f'{pose}: backup tinha respingo ({nucleo_antes} px)')
    ok(atual_p.size == antes_p.size and atual_p.mode == 'P'
       and atual_p.getpalette() == antes_p.getpalette()
       and atual_p.info.get('transparency')
       == antes_p.info.get('transparency'),
       f'{pose}: tamanho/paleta/transparencia originais')
    # nada novo opaco; o que saiu era roxo ou franja quase invisivel
    saiu = (antes[:, :, 3] > 10) & (atual[:, :, 3] <= 10)
    nasceu = (antes[:, :, 3] <= 10) & (atual[:, :, 3] > 10)
    ok(not nasceu.any(), f'{pose}: nenhum pixel novo desenhado')
    if saiu.any():
        # particula roxa tem contorno escuro: exige media roxa,
        # >=85% roxo/franja e ZERO pixel de pele (mao/rosto)
        px = antes[saiu].astype(int)
        roxo = (px[:, 2] > px[:, 0] + 10) | (px[:, 3] <= 40)
        pele = ((px[:, 0] > 140) & (px[:, 1] > 80)
                & (px[:, 2] < px[:, 0] - 30))
        media = px[:, :3].mean(axis=0)
        ok(roxo.mean() >= 0.85 and not pele.any()
           and media[2] > media[0] + 20,
           f'{pose}: so saiu particula roxa ({saiu.sum()} px, '
           f'{roxo.mean():.0%} roxo/franja, 0 pele)')
    # componente principal (corpo/rosto/mao/chama ligada) intacto
    lab_a, _, tam_a = componentes(antes)
    lab_d, _, tam_d = componentes(atual)
    principal_a = 1 + int(np.argmax(tam_a))
    principal_d = 1 + int(np.argmax(tam_d))
    ok(int(tam_a.max()) == int(tam_d.max())
       and (antes[lab_a == principal_a]
            == atual[lab_d == principal_d]).all(),
       f'{pose}: corpo/rosto/mao/chama ligada pixel a pixel iguais')

# arco grande das garras do especial preservado (5 fragmentos)
for rotulo, rgba in [
        ('antes', np.array(Image.open(io.BytesIO(backup.read(
            'sprites/guigo/skin1/especial.png'))).convert('RGBA'))),
        ('depois', np.array(Image.open(
            GUIGO_M / 'especial.png').convert('RGBA')))]:
    lab, num, tam = componentes(rgba)
    principal = 1 + int(np.argmax(tam))
    grandes = [int(tam[i - 1]) for i in range(1, num + 1)
               if i != principal and tam[i - 1] > 260]
    ok(sorted(grandes) == [264, 271, 699, 956, 1377],
       f'especial {rotulo}: arco grande intacto {sorted(grandes)}')

for rel, tamanho in [
        ('jogo-luta-3ds/mobile/renders/'
         '221-garra-darkness-alex-rosto-limpo.png', (960, 540)),
        ('r36s-ports/aquela-galera/renders/'
         '100-garra-darkness-alex-rosto-limpo.png', (640, 480))]:
    p = H / 'workspace' / rel
    ok(p.exists() and Image.open(p).size == tamanho,
       f'render {rel} {tamanho}')

print()
if falhas:
    print(f'{len(falhas)} FALHA(S): {falhas}')
    raise SystemExit(1)
print('OK respingo roxo: Mobile 0.35.0 / R36S v1.11.0, '
      'rosto do Alex limpo, renders 221/100')
