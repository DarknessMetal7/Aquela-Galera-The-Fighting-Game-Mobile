#!/usr/bin/env python3
"""PARIDADE FINA PIU/BATUTA (0.158.0).

Restos da 0.157.0: Piu taunt = p_aponta aprovado C
em 431; Batuta taunt = variante do taunt2 D em
431 (antigo era sentado/cortado); vitorias antigas
do Piu/Batuta normalizadas pra 440. Paridade
3DS 0.151.0/R36S v2.33.0: telas/menus/cenarios,
3 slots + autosave menu + Carregar jogo salvo,
Sombra apos zerar, super 70, uma skin, pt-BR.
Clips identicos ao backup da 0.157.0.
Honestidade: reuso + reescala, nao e KOF 2002.
Sem Java/Kotlin local: nao e o APK.
"""
import hashlib
import pathlib
import re
import zipfile

from PIL import Image

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/'
      'darknessmetal7/guigofighters/'
      'MainActivity.kt').read_text()
ANTES = (RAIZ / 'tools/MainActivity-antes-v158-'
         'paridade-piu-batuta.kt.bak').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
README = (RAIZ / 'README.md').read_text()
WF = (RAIZ / '.github/workflows/build.yml').read_text()
SPR = RAIZ / 'app/src/main/assets/sprites'
falhas, total = [], 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') +
          f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


def clips(fonte):
    out = {}
    for part in re.split(r'\n(?=val CLIP_)', fonte):
        m = re.match(r'val (CLIP_\w+) by lazy \{ '
                     r'ClipAnim\("(\w+)"', part)
        if not m:
            continue
        linhas = part.splitlines()
        fim = next(i for i, l in enumerate(linhas)
                   if l.rstrip().endswith(') }'))
        out[m.group(1)] = (m.group(2),
                           '\n'.join(linhas[1:fim + 1]))
    return out


confere('versao 0.158.0 code 217 (sem declarar 1.0)',
        'versionCode = 217' in GRADLE and
        'versionName = "0.158.0"' in GRADLE and
        'VERSAO_JOGO = "0.158.0"' in KT)
confere('README 0.158.0 no topo, nome oficial',
        '> **0.158.0 (PARIDADE FINA' in README[:400]
        and 'Aquela Galera - The Fighting Game'
        in README)
confere('backup da 0.157.0 guardado',
        'VERSAO_JOGO = "0.157.0"' in ANTES)
a, b = clips(ANTES), clips(KT)
confere('433 clips identicos ao backup',
        len(a) == len(b) == 433 and a == b,
        f'{len(b)} clips')
confere('6630 subquadros',
        sum(v[1].count('QuadroAnim(')
            for v in b.values()) == 6630)

# sprites: so 4 poses mudam vs backup v158
with zipfile.ZipFile(
        RAIZ / 'tools/sprites-antes-v158-'
        'paridade-piu-batuta.zip') as z:
    antes = {n: hashlib.md5(z.read(n)).hexdigest()
             for n in z.namelist()
             if n.endswith('.png')}
mudadas = {}
for pasta in ('piu', 'rodolpho'):
    mudadas[pasta] = [
        p.stem for p in sorted(
            (SPR / pasta / 'skin1').glob('*.png'))
        if antes.get(f'{pasta}/skin1/{p.name}') !=
        hashlib.md5(p.read_bytes()).hexdigest()]
confere('so taunt/vitoria Piu+Batuta mudam',
        mudadas == {'piu': ['taunt', 'vitoria'],
                    'rodolpho': ['taunt', 'vitoria']},
        str(mudadas))
for pasta in ('guigo', 'rodolpho', 'nuscas', 'alex',
              'piu', 'mushi', 'sombra'):
    confere(f'{pasta} segue com 65 poses (1 skin)',
            len(list((SPR / pasta / 'skin1')
                     .glob('*.png'))) == 65)
for pasta, pose, altura in (
        ('piu', 'taunt', 431), ('rodolpho', 'taunt', 431),
        ('piu', 'vitoria', 440),
        ('rodolpho', 'vitoria', 440),
        ('piu', 'taunt2', 440),
        ('rodolpho', 'vitoria2', 440)):
    im = Image.open(SPR / pasta / 'skin1' /
                    f'{pose}.png')
    confere(f'{pasta} {pose} altura de tela {altura}',
            im.height == altura, str(im.size))

# zips de subida batem com os sprites locais
for pasta in ('piu', 'rodolpho'):
    with zipfile.ZipFile(
            RAIZ / f'tools/sprites-{pasta}.zip') as z:
        nomes = z.namelist()
        ok = len(nomes) == 65 and all(
            hashlib.md5(z.read(n)).hexdigest() ==
            hashlib.md5((SPR / n.split('/', 1)[1])
                        .read_bytes()).hexdigest()
            for n in nomes)
    confere(f'zip {pasta} = sprites locais', ok)

# regras/paridade no codigo (sem comentarios)
code = re.sub(r'/\*.*?\*/', '', KT, flags=re.S)
for nome, trecho in (
        ('Carregar jogo salvo', 'Carregar jogo salvo'),
        ('3 slots', 'jogo_salvo_slot${i + 1}_zeradas'),
        ('slot ativo', 'jogo_salvo_slot_ativo'),
        ('autosave menu', 'salvarJogoAutomaticamente()'),
        ('Sombra apos zerar', 'sombraLiberado()'),
        ('super 70', 'energia >= 70f'),
        ('uma skin Piu', '"Azul Detalhado"'),
        ('uma skin Batuta', '"Clássico"')):
    confere(nome, trecho in code)
confere('sem nome antigo no codigo',
        'Real Fighters' not in code)
confere('workflow 455 sem 390 velho',
        '455' in WF and '390' not in WF and
        '0.158.0 (code 217)' in WF)
for n in (578, 579, 580):
    confere(f'render-espelho {n} guardado',
            len(list((RAIZ / 'renders')
                     .glob(f'{n}-*.png'))) == 1)

print(f'\n{total - len(falhas)}/{total} OK',
      ('FALHAS: ' + ', '.join(falhas)) if falhas else '')
raise SystemExit(1 if falhas else 0)
