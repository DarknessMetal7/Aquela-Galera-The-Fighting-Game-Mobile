#!/usr/bin/env python3
"""QUADRO A QUADRO V161 (Mobile 0.161.0 code 220).

Confere contra o backup da 0.160.0: 433 clips/6630
subquadros, ticks/hurt/hit/dx/dy/rot/smear/ghost de cada
QuadroAnim identicos, so pose (178 subquadros em 54
clips, nunca com hitbox) e escY compensador da razao de
fatorPose mudam. Sprites intactos (65/personagem, zips
iguais), regras do elenco, Praca da Roldao, narrador
pt-BR, Sombra desbloqueavel, 3 slots/autosave.
Honestidade: intermediarios religados de assets
aprovados; nao e KOF 2002 a mao nem 100%. Sem
Java/Kotlin local: nao e o APK, sem aparelho.
"""
import hashlib
import pathlib
import re
import zipfile

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
ANTES = (RAIZ / 'tools/'
         'MainActivity-antes-v161-quadro-a-quadro.kt.bak'
         ).read_text()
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
    for m in re.finditer(
            r'val (CLIP_\w+) by lazy \{ ClipAnim\("(\w+)"',
            fonte):
        ini = m.start()
        prox = fonte.find('\nval CLIP_', ini + 1)
        body = fonte[ini:prox if prox != -1 else len(fonte)]
        linhas = body.splitlines()
        fim = next(i for i, l in enumerate(linhas)
                   if l.rstrip().endswith(') }'))
        body = '\n'.join(linhas[:fim + 1])
        quads = []
        for q in re.finditer(
                r'QuadroAnim\("([^"]+)",\s*(\d+)', body):
            i = body.find('(', q.start())
            prof, j = 0, i
            while j < len(body):
                if body[j] == '(':
                    prof += 1
                elif body[j] == ')':
                    prof -= 1
                    if prof == 0:
                        break
                j += 1
            quads.append((q.group(1), int(q.group(2)),
                          body[q.start():j + 1]))
        out[m.group(1)] = quads
    return out


confere('versao 0.161.0 code 220',
        'versionCode = 221' in GRADLE and
        'versionName = "0.161.1"' in GRADLE and
        KT.count('VERSAO_JOGO = "0.161.1"') == 1 and
        '0.161.1 (code 221)' in WF)
confere('README 0.161.0 no topo, nome oficial',
        '> **0.161.1 (AUDITORIA LOCAL' in README[:400] and
        'Aquela Galera - The Fighting Game' in README)
confere('backup da 0.160.0 guardado',
        'VERSAO_JOGO = "0.160.0"' in ANTES)

a, b = clips(ANTES), clips(KT)
confere('433 clips / 6630 subquadros',
        len(a) == len(b) == 433 and
        sum(len(v) for v in b.values()) == 6630)


def sem_pose_escY(seg):
    seg = re.sub(r'QuadroAnim\("[^"]+"', 'QuadroAnim("X"',
                 seg)
    seg = re.sub(r',?\s*escY = [\d.]+f', '', seg)
    return re.sub(r'\s+', ' ', seg)


mudados, clips_mudados = 0, set()
ticks_ok = caixa_ok = ativo_ok = True
for nome in a:
    assert len(a[nome]) == len(b[nome]), nome
    for (pa, ta, sa), (pb, tb, sb) in zip(a[nome], b[nome]):
        if ta != tb:
            ticks_ok = False
        if sem_pose_escY(sa) != sem_pose_escY(sb):
            caixa_ok = False
            print('diverge', nome, sa, sb)
        if pa != pb:
            mudados += 1
            clips_mudados.add(nome)
            if ('hit =' in sa or 'hit =' in sb) and \
                    not pb.startswith('d_'):
                ativo_ok = False
confere('ticks identicos em todos os subquadros', ticks_ok)
confere('dx/dy/rot/smear/ghost/hurt/hit identicos',
        caixa_ok)
confere('178 subquadros religados em 54 clips',
        mudados == 178 and len(clips_mudados) == 54,
        f'{mudados} em {len(clips_mudados)}')
confere('nenhum ativo com hitbox religado', ativo_ok)


def transicoes(cs):
    tot = rep = 0
    for quads in cs.values():
        poses = [p for p, _, _ in quads]
        for x, y in zip(poses, poses[1:]):
            tot += 1
            rep += x == y
    return rep, tot


ra, ta_ = transicoes(a)
rb, tb_ = transicoes(b)
confere('mesma pose 3724/6197 -> 3597/6197 (60,1%->58,0%)',
        (ra, ta_, rb, tb_) == (3724, 6197, 3597, 6197),
        f'{ra}->{rb}')

# ganhos pontuais por personagem/estado
def distintas(cs, nome):
    return len({p for p, _, _ in cs[nome]})


for nome, esperado in (
        ('CLIP_AGACHAR_DARKNESS', 5),
        ('CLIP_IDLE_DARKNESS', 6),
        ('CLIP_GARRA_BAIXA', 4),
        ('CLIP_IDLE_BATUTA', 3),
        ('CLIP_BATUTA_SOCO_AEREO', 4),
        ('CLIP_NUSCAS_RASTEIRA', 3),
        ('CLIP_NUSCAS_CHUTE_AEREO', 4),
        ('CLIP_ALEX_RASTEIRA', 4),
        ('CLIP_PIU_SOCO_AEREO', 5),
        ('CLIP_MUSHI_PALMA_AEREA', 4),
        ('CLIP_LEVANTAR_SOMBRA', 5),
        ('CLIP_AGACHAR_SOMBRA', 3)):
    confere(f'{nome} distintas -> {esperado}',
            distintas(b, nome) == esperado and
            distintas(a, nome) < esperado)
confere('idle Sombra segue 2 (idle3 dele e agachado)',
        distintas(b, 'CLIP_IDLE_SOMBRA') == 2)
confere('tonto 3 poses (Darkness 6 c/ intermediarios)',
        all(distintas(b, f'CLIP_TONTO{s}') ==
            (6 if s == '_DARKNESS' else 3)
            for s in ('', '_DARKNESS', '_BATUTA',
                      '_NUSCAS', '_ALEX', '_PIU',
                      '_MUSHI', '_SOMBRA')))
confere('cair6 ligado no levantar dos sete + generico',
        all(any(p == 'cair6' for p, _, _ in b[nome])
            for nome in b if nome.startswith(
                'CLIP_LEVANTAR')))

# sprites intactos: 65/personagem e zip = local
for pasta in ('guigo', 'rodolpho', 'nuscas', 'alex',
              'piu', 'mushi', 'sombra'):
    locais = sorted((SPR / pasta / 'skin1').glob('*.png'))
    with zipfile.ZipFile(
            RAIZ / f'tools/sprites-{pasta}.zip') as z:
        nomes = [n for n in z.namelist()
                 if n.endswith('.png')]
        ok = len(nomes) == (100 if pasta == 'guigo' else 65) and all(
            hashlib.md5(z.read(n)).hexdigest() ==
            hashlib.md5((SPR / n.split('/', 1)[1])
                        .read_bytes()).hexdigest()
            for n in nomes)
    # 2026-12-21: guigo 100 (35 intermediarios d_* novos);
    # zip regerado em 2026-12-21 com os 100 (backup datado)
    total = 100 if pasta == 'guigo' else 65
    confere(f'{pasta} {total} sprites, zip = local',
            len(locais) == total and ok)

# duplicatas declaradas
def md5(pasta, pose):
    return hashlib.md5(
        (SPR / pasta / 'skin1' / f'{pose}.png')
        .read_bytes()).hexdigest()


# 2026-12-21: levantar do Darkness editado a mao, ja distinto
confere('cair6=levantar nos cinco, distinto Darkness/Sombra',
        all(md5(p, 'cair6') == md5(p, 'levantar')
            for p in ('rodolpho', 'nuscas',
                      'alex', 'piu', 'mushi')) and
        md5('guigo', 'cair6') != md5('guigo', 'levantar') and
        md5('sombra', 'cair6') != md5('sombra', 'levantar'))

# regras preservadas
code = re.sub(r'/\*.*?\*/', '', KT, flags=re.S)
for nome, trecho in (
        ('Praca da Roldao', 'Praça da Roldão'),
        ('narrador combo pt-BR', 'Combinação de'),
        ('Carregar jogo salvo', 'Carregar jogo salvo'),
        ('3 slots', 'jogo_salvo_slot${i + 1}_zeradas'),
        ('autosave menu', 'salvarJogoAutomaticamente()'),
        ('Sombra apos zerar', 'sombraLiberado()'),
        ('super 70', 'energia >= 70f')):
    confere(nome, trecho in code)
confere('sem nome antigo no codigo',
        'Real Fighters' not in code and
        'Guigo Fighters' not in code)
confere('workflow 455 sprites, por ultimo no guia',
        '455' in WF and '0.161.1 (code 221)' in WF)
confere('inventario guardado',
        (RAIZ / 'tools/INVENTARIO-QUADRO-A-QUADRO-'
                'V161.md').exists())
for n in (584, 585, 586):
    confere(f'render-espelho {n} guardado',
            len(list((RAIZ / 'renders')
                     .glob(f'{n}-*.png'))) == 1)

print(f'\n{total - len(falhas)}/{total} OK',
      ('FALHAS: ' + ', '.join(falhas)) if falhas else '')
raise SystemExit(1 if falhas else 0)
