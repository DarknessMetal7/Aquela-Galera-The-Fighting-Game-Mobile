#!/usr/bin/env python3
"""QUADRO A QUADRO RESTANTE (0.157.0).

Auditoria 433 clips/6630 subquadros; folhas novas
conferidas (tools/folhas-v157/): Sombra corpo
inteiro desenhado (48 quadros) + soco/chute/
especial/taunt/vitoria dos seis nas direcoes
aprovadas D/D/D/D/C/E, 101 poses gravadas, mesmos
nomes de pose. Rejeitados: taunt/vitoria Nuscas/
Piu nas folhas (contaminacao), taunt2/vitoria/
vitoria2 Batuta (sem barba/cortadas) -- seguem
antigas; Nuscas taunt/vitoria = assinatura
n_chama (sem janela de computador). Darkness
calca/garra e Nuscas calca recoloridas so na cor.
Nenhum clip/tick/caixa/dano muda contra o backup
da 0.156.0 (so cabecalho + VERSAO_JOGO no KT).
Honestidade: subquadros intermediarios seguem
derivados por codigo; nao e KOF 2002 nem 100%.
Sem Java/Kotlin local: nao e o APK, sem aparelho.
"""
import hashlib
import pathlib
import re
import zipfile

from PIL import Image

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
ANTES = (RAIZ / 'tools/'
         'MainActivity-antes-v157-quadro-a-quadro.kt.bak'
         ).read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
README = (RAIZ / 'README.md').read_text()
SPRITES = RAIZ / 'app/src/main/assets/sprites'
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


confere('versao 0.157.0 code 216 (sem declarar 1.0)',
        'versionCode = 216' in GRADLE and
        'versionName = "0.157.0"' in GRADLE and
        'VERSAO_JOGO = "0.157.0"' in KT)
confere('README 0.157.0 no topo, nome oficial',
        '> **0.157.0 (QUADRO A QUADRO' in README[:400] and
        'Aquela Galera - The Fighting Game' in README)
confere('backup da 0.156.0 guardado',
        'VERSAO_JOGO = "0.156.0"' in ANTES)

# ---- clips/ticks/caixas intactos ----
a, b = clips(ANTES), clips(KT)
confere('433 clips, corpos identicos ao backup',
        len(a) == len(b) == 433 and a == b,
        f'{len(b)} clips')
sub = sum(v[1].count('QuadroAnim(') for v in b.values())
confere('6630 subquadros', sub == 6630, str(sub))
for trecho in ('HIT_SOCO', 'super', 'VERSAO_JOGO'):
    confere(f'{trecho} presente', trecho in KT)

# ---- sprites: contagem e mudancas ----
pastas = ('guigo', 'rodolpho', 'nuscas', 'alex',
          'piu', 'mushi', 'sombra')
for pasta in pastas:
    confere(f'{pasta} segue com 65 poses',
            len(list((SPRITES / pasta / 'skin1')
                     .glob('*.png'))) == 65)

with zipfile.ZipFile(
        RAIZ / 'tools/'
        'sprites-antes-v157-quadro-a-quadro.zip') as z:
    antes = {n: hashlib.md5(z.read(n)).hexdigest()
             for n in z.namelist() if n.endswith('.png')}
mudadas = {}
for pasta in pastas:
    lista = []
    for p in sorted((SPRITES / pasta / 'skin1')
                    .glob('*.png')):
        h = hashlib.md5(p.read_bytes()).hexdigest()
        if antes.get(f'{pasta}/skin1/{p.name}') != h:
            lista.append(p.stem)
    mudadas[pasta] = lista
    print(pasta, len(lista), lista)
esperado = {'guigo': 10, 'rodolpho': 7, 'nuscas': 10,
            'alex': 10, 'piu': 6, 'mushi': 10,
            'sombra': 48}
confere('101 poses gravadas (48 Sombra + 53 seis)',
        {k: len(v) for k, v in mudadas.items()} ==
        esperado, str({k: len(v)
                       for k, v in mudadas.items()}))
confere('rejeitadas seguem antigas (Batuta/Piu)',
        not {'taunt2', 'vitoria', 'vitoria2'} &
        set(mudadas['rodolpho']) and
        not {'taunt', 'taunt2', 'vitoria', 'vitoria2'} &
        set(mudadas['piu']))
confere('assinatura/idle dos sete intactos',
        all(not {'idle', 'idle2', 'idle3'} &
            set(mudadas[p]) for p in pastas))

# Sombra: sem duplicatas exatas do corpo derivado
def hashes(pasta):
    out = {}
    for p in (SPRITES / pasta / 'skin1').glob('*.png'):
        out.setdefault(
            hashlib.md5(p.read_bytes()).hexdigest(),
            []).append(p.stem)
    return [v for v in out.values() if len(v) > 1]

dups_sombra = hashes('sombra')
print('duplicatas sombra:', dups_sombra)
confere('Sombra sem duplicata andar=virar etc',
        all(set(d) != {'andar', 'virar'} and
            'cair6' not in d or 'levantar' not in d
            for d in dups_sombra))

# tela de cada pose nova = 440*fatorPose
FATOR = {'soco': 0.92, 'soco2': 0.92, 'chute': 0.96,
         'chute2': 0.96, 'especial': 0.97,
         'especial2': 0.97, 'taunt': 0.98,
         'taunt2': 0.98, 'vitoria': 1.0,
         'vitoria2': 1.0, 'andar': 1.0,
         'correr': 0.959, 'cair': 0.484,
         'cair6': 0.805, 'esquiva2': 0.907}
ok_tela = True
for pasta, poses in mudadas.items():
    for pose in poses:
        if pose in FATOR:
            im = Image.open(
                SPRITES / pasta / 'skin1' / f'{pose}.png')
            if im.height != round(440 * FATOR[pose]):
                ok_tela = False
                print('tela errada', pasta, pose, im.size)
confere('altura de tela = 440*fatorPose', ok_tela)

# identidade: Darkness sem calca branca; Nuscas
# especial sem janela verde de computador
def fracao_clara(pasta, pose):
    im = Image.open(
        SPRITES / pasta / 'skin1' / f'{pose}.png'
    ).convert('RGBA')
    px = [p for p in im.getdata() if p[3] > 40]
    claros = [p for p in px
              if max(p[:3]) > 150 and
              max(p[:3]) - min(p[:3]) < 42]
    return len(claros) / max(1, len(px))

for pose in ('soco', 'chute', 'vitoria'):
    f = fracao_clara('guigo', pose)
    confere(f'Darkness {pose} sem calca branca',
            f < 0.02, f'{f:.3f}')

def fracao_verde_vivo(pasta, pose):
    im = Image.open(
        SPRITES / pasta / 'skin1' / f'{pose}.png'
    ).convert('RGBA')
    px = [p for p in im.getdata() if p[3] > 40]
    verdes = [p for p in px
              if p[1] > 150 and p[1] > p[0] + 60]
    return len(verdes) / max(1, len(px))

# especial do Nuscas tem folhas de samambaia verdes
# (tema dele); a janela era retangulo verde vivo
# grande -- vitoria/taunt nao podem ter verde vivo
for pose in ('taunt', 'vitoria', 'vitoria2'):
    f = fracao_verde_vivo('nuscas', pose)
    confere(f'Nuscas {pose} sem janela de computador',
            f < 0.01, f'{f:.3f}')

# folhas e renders guardados
folhas = list((RAIZ / 'tools/folhas-v157').glob('*.webp'))
confere('4 folhas v157 guardadas', len(folhas) == 4,
        str(len(folhas)))
for n in (575, 576, 577):
    confere(f'render-espelho {n} guardado',
            len(list((RAIZ / 'renders')
                     .glob(f'{n}-*.png'))) == 1)

print(f'\n{total - len(falhas)}/{total} OK',
      ('FALHAS: ' + ', '.join(falhas)) if falhas else '')
raise SystemExit(1 if falhas else 0)
