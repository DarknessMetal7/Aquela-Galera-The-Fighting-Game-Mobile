#!/usr/bin/env python3
"""TONTO V1612 (Mobile 0.161.2 code 222).

Resto conhecido da 0.161.0: o clip do tonto dos sete
(36 subquadros/36 ticks) alternava so tonto/tonto2 --
2 poses distintas + balanco por transformacao.
Auditoria visual das poses em pe existentes: idle/
idle2/idle3/hit6 = guarda erguida (leria recuperado),
bloquear = defesa, virar = costas, andar = passo,
hit = cabeca pra tras (Sombra: aereo) -- rejeitados.
hit5 dos sete = curvado, cabeca baixa, bracos
pendurados, pes no chao: religado nos subquadros
12-17 dos 8 clips de tonto (generico + sete), 48
subquadros, sem PNG novo, so o nome da pose muda
(ticks/dx/dy/escX/escY/rot/smear/ghost/hurt
identicos ao backup da 0.161.1). Sem compensar
escX/escY: hit5 na altura propria (fatorPose 0,864,
mesmo uso do apanhar); uniforme fazia Piu/Nuscas/
Sombra crescerem de repente, so-escY esticava
15,7% o sprite aprovado.
Poses distintas no tonto: 2 -> 3 por lutador.
Honestidade: pose religada de asset existente,
intermediarios derivados por codigo -- nao e desenho
a mao KOF 2002 nem 100%. Sem Java/Kotlin local: nao
e o APK, sem aparelho, sem upload.
"""
import hashlib
import pathlib
import re
import zipfile

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
ANTES = (RAIZ / 'tools/'
         'MainActivity-antes-v1612-tonto.kt.bak').read_text()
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


confere('versao 0.161.3 code 223 (pino atualizado)',
        'versionCode = 223' in GRADLE and
        'versionName = "0.161.3"' in GRADLE and
        KT.count('VERSAO_JOGO = "0.161.3"') == 1)
confere('README 0.161.3 no topo, nome oficial',
        '> **0.161.3 (DECISÕES DO GUIGO' in README[:400] and
        'Aquela Galera - The Fighting Game' in README)
confere('backup da 0.161.1 guardado',
        'VERSAO_JOGO = "0.161.1"' in ANTES)

a, b = clips(ANTES), clips(KT)
confere('433 clips / 6630 subquadros',
        len(a) == len(b) == 433 and
        sum(len(v) for v in b.values()) == 6630,
        f'{len(b)} clips, '
        f'{sum(len(v) for v in b.values())} subquadros')

TONTO = ['CLIP_TONTO', 'CLIP_TONTO_DARKNESS',
         'CLIP_TONTO_SOMBRA', 'CLIP_TONTO_BATUTA',
         'CLIP_TONTO_NUSCAS', 'CLIP_TONTO_ALEX',
         'CLIP_TONTO_PIU', 'CLIP_TONTO_MUSHI']


def sem_pose(seg):
    seg = re.sub(r'QuadroAnim\("[^"]+"', 'QuadroAnim("X"',
                 seg)
    return re.sub(r'\s+', ' ', seg)


mudados, fora, transform_ok, ativo_ok = 0, 0, True, True
for nome in a:
    assert len(a[nome]) == len(b[nome]), nome
    for i, ((pa, ta, sa), (pb, tb, sb)) in enumerate(
            zip(a[nome], b[nome])):
        if ta != tb or sem_pose(sa) != sem_pose(sb):
            transform_ok = False
            print('diverge', nome, i, sa, sb)
        if pa != pb:
            mudados += 1
            # 2026-12-21: intermediarios d_* do Darkness
            # (completar quadros) tambem sao plano
            if pb.startswith('d_') and pb[-2:] in (
                    '15', '25', '35', '45', '55', '65'):
                pass
            elif nome not in TONTO or not 12 <= i <= 17 \
                    or pb != 'hit5' \
                    or pa not in ('tonto', 'tonto2'):
                fora += 1
                print('fora do plano', nome, i, pa, pb)
            if ('hit =' in sa or 'hit =' in sb) and \
                    not pb.startswith('d_'):
                ativo_ok = False
confere('ticks/dx/dy/escX/escY/rot/smear/ghost/'
        'hurt/hit identicos em tudo', transform_ok)
confere('48 subquadros religados (8 clips x 12-17)'
        ' + intermediarios Darkness 2026-12-21',
        mudados == 290 and fora == 0, f'{mudados}')
confere('nenhum ativo com hitbox religado', ativo_ok)

for nome in TONTO:
    antes = {p for p, _, _ in a[nome]}
    depois = {p for p, _, _ in b[nome]}
    ticks = sum(t for _, t, _ in b[nome])
    esperado = {'tonto', 'tonto2', 'hit5'} | (
        {'d_tonto15', 'd_tonto25', 'd_hit55'}
        if nome == 'CLIP_TONTO_DARKNESS' else set())
    confere(f'{nome}: 2 -> {len(esperado)} poses, 36 ticks',
            antes == {'tonto', 'tonto2'} and
            depois == esperado and
            len(b[nome]) == 36 and ticks == 36,
            f'{sorted(antes)} -> {sorted(depois)}')

# hit5 existe nos sete, 65 PNGs cada, igual ao zip
LUT = ['guigo', 'rodolpho', 'nuscas', 'alex', 'piu',
       'mushi', 'sombra']
for lut in LUT:
    pasta = SPR / lut / 'skin1'
    pngs = sorted(pasta.glob('*.png'))
    hit5 = pasta / 'hit5.png'
    with zipfile.ZipFile(
            RAIZ / 'tools' / f'sprites-{lut}.zip') as z:
        nomes = [n for n in z.namelist()
                 if n.endswith('/hit5.png')]
        igual = len(nomes) == 1 and hashlib.sha256(
            z.read(nomes[0])).hexdigest() == \
            hashlib.sha256(hit5.read_bytes()).hexdigest()
    # 2026-12-21: guigo ganhou 35 intermediarios d_*
    total = 100 if lut == 'guigo' else 65
    confere(f'{lut}: {total} PNGs, hit5 igual ao zip',
            len(pngs) == total and hit5.exists() and igual)

# regras que nao podem regredir
confere('Praca da Roldao id4',
        '4 -> "Praça da Roldão"' in KT and
        '4 -> "PRAÇA DA ROLDÃO"' in KT)
confere('narrador pt-BR sem duplicar',
        '"Combinação de $comboHits golpes!"' in KT and
        '"${comboHits} ACERTOS!"' not in KT)
confere('Sombra so depois de zerar, sem relock',
        'private fun sombraLiberado(): Boolean =\n'
        '        arcadeZeradas > 0' in KT)
confere('3 slots + autosave + Carregar jogo salvo',
        'Carregar jogo salvo' in KT and
        'IntArray(3)' in KT and
        'salvarJogoAutomaticamente()' in KT)
confere('uma skin so',
        'skin2' not in KT and 'skin3' not in KT)
confere('fatorPose hit5 0,864 (altura propria)',
        '"hit5" -> 0.864f' in KT and
        '"tonto" -> 1f; "tonto2" -> 1f' in KT)

print(f'\n{total - len(falhas)}/{total} checagens OK')
if falhas:
    print('FALHAS:', falhas)
    raise SystemExit(1)
