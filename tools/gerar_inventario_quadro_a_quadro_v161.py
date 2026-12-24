#!/usr/bin/env python3
"""Gera tools/INVENTARIO-QUADRO-A-QUADRO-V161.md.

Inventario por personagem (ordem Darkness D, Batuta D,
Nuscas D, Alex D, Piu C, Mushi E, Sombra D) e por
estado/clip, classificando cada subquadro:
- quadro sprite distinto: pose unica dentro do clip;
- subquadro derivado: repeticao da mesma pose com
  transformacao de codigo (dx/dy/esc/rot/smear/ghost)
  interpolada pelo motor;
- reuso: pose que aparece em mais de um clip;
- transformacao de codigo: campos dx/dy/escX/escY/rot/
  smear/ghost presentes no clip.
Compara o backup da 0.160.0 com a 0.161.0.
"""
import collections
import hashlib
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = RAIZ / ('app/src/main/java/br/com/darknessmetal7/'
             'guigofighters/MainActivity.kt')
ANTES = RAIZ / ('tools/'
                'MainActivity-antes-v161-quadro-a-quadro.kt.bak')
SAIDA = RAIZ / 'tools/INVENTARIO-QUADRO-A-QUADRO-V161.md'

PERSONAGENS = [
    ('Darkness (folha D)', 'guigo', 'DARKNESS'),
    ('Batuta (folha D)', 'rodolpho', 'BATUTA'),
    ('Nuscas (folha D)', 'nuscas', 'NUSCAS'),
    ('Alex (folha D)', 'alex', 'ALEX'),
    ('Piu (folha C, cordao dourado reto)', 'piu', 'PIU'),
    ('Mushi (folha E)', 'mushi', 'MUSHI'),
    ('Sombra (folha D)', 'sombra', 'SOMBRA'),
]
# golpes de assinatura sem o sufixo do personagem
ASSINATURA = {
    'DARKNESS': 'GARRA|GARRAS|TELEPORTE',
    'BATUTA': 'BATUTA_', 'NUSCAS': 'NUSCAS_',
    'ALEX': 'ALEX_', 'PIU': 'PIU_', 'MUSHI': 'MUSHI_',
    'SOMBRA': 'GARRA|GARRAS|TELEPORTE',
}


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
        poses = [p for p, _ in re.findall(
            r'QuadroAnim\("([^"]+)",\s*(\d+)', body)]
        ticks = sum(int(t) for _, t in re.findall(
            r'QuadroAnim\("([^"]+)",\s*(\d+)', body))
        transf = sum(body.count(k) for k in (
            'dx =', 'dy =', 'escX', 'escY', 'rot =',
            'smear', 'ghost'))
        out[m.group(1)] = {
            'nome': m.group(2), 'poses': poses,
            'ticks': ticks, 'transf': transf,
            'hit': body.count('hit =')}
    return out


def do_personagem(nome_clip, sufixo):
    if nome_clip.endswith('_' + sufixo):
        return True
    return bool(re.search(
        r'CLIP_(' + ASSINATURA[sufixo] + r')', nome_clip)) \
        and sufixo in ('DARKNESS', 'SOMBRA') \
        and nome_clip.startswith(
            ('CLIP_GARRA', 'CLIP_GARRAS', 'CLIP_TELEPORTE')) \
        or (sufixo not in ('DARKNESS', 'SOMBRA')
            and nome_clip.startswith(
                'CLIP_' + ASSINATURA[sufixo]))


def estado(nome_clip):
    n = nome_clip
    for chave, rotulo in (
            ('IDLE', 'idle'), ('ANDAR', 'andar'),
            ('CORRER', 'correr'), ('CORRIDA', 'correr'),
            ('PULAR', 'pular'), ('PRE_PULO', 'pular'),
            ('POUSO', 'pular'), ('AGACHAR', 'agachar'),
            ('DESCER', 'agachar'), ('SUBIR', 'agachar'),
            ('BLOQUEAR', 'bloquear'),
            ('GUARDA', 'bloquear'),
            ('APANHAR', 'apanhar'), ('CAIR', 'cair'),
            ('LEVANTAR', 'levantar'),
            ('ROLAMENTO', 'cair'), ('TONTO', 'tonto'),
            ('TAUNT', 'taunt'), ('VITORIA', 'vitoria'),
            ('ENTRADA', 'entrada'), ('MAX', 'max'),
            ('ESQUIVA', 'esquiva'), ('REC_AEREA', 'esquiva'),
            ('DASH', 'dash'), ('FREDA', 'dash'),
            ('VIRAR', 'virar')):
        if chave in n:
            return rotulo
    return 'golpes'


def main():
    antes = clips(ANTES.read_text())
    depois = clips(KT.read_text())
    # reuso: em quantos clips cada pose aparece
    uso = collections.Counter()
    for c in depois.values():
        for p in set(c['poses']):
            uso[p] += 1

    def resumo(cs):
        tot = rep = 0
        for c in cs.values():
            for a, b in zip(c['poses'], c['poses'][1:]):
                tot += 1
                rep += a == b
        return (len(cs),
                sum(len(c['poses']) for c in cs.values()),
                rep, tot)

    la = []
    la.append('# Inventario quadro a quadro — Mobile '
              '0.161.0 (antes 0.160.0)')
    la.append('')
    la.append('Classificacao: **distinto** = poses sprite '
              'unicas no clip; **derivado** = subquadros '
              'que repetem a pose anterior (so '
              'transformacao de codigo interpolada); '
              '**reuso** = poses do clip usadas em mais '
              'de um clip; **transf.** = campos '
              'dx/dy/escX/escY/rot/smear/ghost no clip.')
    la.append('')
    for rotulo, cs in (('antes (0.160.0)', antes),
                       ('depois (0.161.0)', depois)):
        n, sub, rep, tot = resumo(cs)
        la.append(f'- {rotulo}: {n} clips, {sub} '
                  f'subquadros, transicoes na mesma pose '
                  f'{rep}/{tot} ({rep / tot:.1%})')
    la.append('')
    la.append('Sprites: 65 PNGs por personagem (455), '
              'nenhum PNG alterado na 0.161.0. '
              'Duplicatas byte a byte: cair6=levantar '
              'nos seis; no Sombra d_garra=especial, '
              'd_guarda2=especial2, idle2=vitoria2. '
              'cair6 era o unico asset fora de qualquer '
              'clip; agora esta ligado no levantar.')
    la.append('')

    genericos = [k for k in depois if not any(
        do_personagem(k, s) for _, _, s in PERSONAGENS)]
    la.append(f'Clips genericos compartilhados (fallback/'
              f'Sombra copiando): {len(genericos)} — '
              + ', '.join(genericos))
    la.append('')

    for nome, pasta, sufixo in PERSONAGENS:
        arquivos = sorted((RAIZ / 'app/src/main/assets/'
                           'sprites' / pasta / 'skin1')
                          .glob('*.png'))
        hashes = {hashlib.md5(f.read_bytes()).hexdigest()
                  for f in arquivos}
        meus = [k for k in depois
                if do_personagem(k, sufixo)]
        sub_a = sum(len(antes[k]['poses']) for k in meus)
        sub_d = sum(len(depois[k]['poses']) for k in meus)
        dist_a = sum(len(set(antes[k]['poses']))
                     for k in meus)
        dist_d = sum(len(set(depois[k]['poses']))
                     for k in meus)
        la.append(f'## {nome} — pasta {pasta}')
        la.append('')
        la.append(f'- sprites: {len(arquivos)} arquivos, '
                  f'{len(hashes)} hashes distintos')
        la.append(f'- clips proprios/assinatura: '
                  f'{len(meus)}; subquadros {sub_a} -> '
                  f'{sub_d}; soma de poses distintas por '
                  f'clip {dist_a} -> {dist_d}')
        estados = collections.defaultdict(list)
        for k in meus:
            estados[estado(k)].append(k)
        la.append('- estados cobertos: ' + ', '.join(
            f'{e} ({len(v)})' for e, v in
            sorted(estados.items())))
        la.append('')
        la.append('| clip | estado | sub | distinto '
                  'antes->depois | derivado | reuso | '
                  'transf. | hit |')
        la.append('|---|---|---|---|---|---|---|---|')
        for k in meus:
            c = depois[k]
            derivado = sum(
                1 for a, b in zip(c['poses'],
                                  c['poses'][1:])
                if a == b)
            reuso = sum(1 for p in set(c['poses'])
                        if uso[p] > 1)
            la.append(
                f"| {k} | {estado(k)} | "
                f"{len(c['poses'])} | "
                f"{len(set(antes[k]['poses']))}->"
                f"{len(set(c['poses']))} | {derivado} | "
                f"{reuso} | {c['transf']} | {c['hit']} |")
        la.append('')

    la.append('## Lacunas honestas restantes')
    la.append('')
    la.append('- tonto dos sete: 2 poses distintas '
              '(tonto/tonto2) em 36 subquadros; o resto '
              'e transformacao de codigo. Sem terceira '
              'pose aprovada, nao inventamos morph '
              '(borraria o rosto).')
    la.append('- idle do Sombra: 2 poses; idle3 dele e '
              'agachado de garra, nao serve de idle.')
    la.append('- cair6 dos seis e byte-identico a '
              'levantar: religar nao muda o visual '
              'deles (so o do Sombra, onde e distinto).')
    la.append('- 58,0% das transicoes ainda repetem a '
              'mesma pose com inbetween derivado; nao e '
              'desenho a mao quadro a quadro padrao '
              'KOF 2002.')
    SAIDA.write_text('\n'.join(la) + '\n')
    print(f'{SAIDA.name}: {len(la)} linhas')


if __name__ == '__main__':
    main()
