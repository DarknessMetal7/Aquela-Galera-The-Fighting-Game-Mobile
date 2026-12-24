#!/usr/bin/env python3
"""Aquela Galera - The Fighting Game / Darkness Mobile, rodada 2
(2026-12-21, noite). Direcao D escolhida pelo Guigo (21:06 -03):
sombreado aprovado com mais contraste de movimento.

Prioridade: MAX, entrada, cair/KO, idle e clips abaixo da meta
da auditoria (pular 7/8, levantar 7/8, rasteira 7/8). Desenha
22 quadros distintos novos a partir dos aprovados D com o mesmo
edit_d da rodada 1 (mechas/cachos/dobras, contraste so em
cabelo/casaco; rosto e maos em garra pixel-identicos a base;
magrinho, cabelao cacheado roxo, uma skin, nunca punho fechado
nem projetil roxo; nenhum aprovado refeito) e religa SO
subquadros repetidos, alternando base/variante pra zerar (ou
quase) as transicoes na mesma pose dos clips-alvo. So o nome da
pose muda: ticks/dx/dy/escala/rot/ghost/smear/hit/hurt/dano/
frame data/save/PvP/replay/SOCD/Terror intactos (provado no
teste contra o backup). fatorPose = fator da pose-base.

Honestidade: sao intermediarios de movimento secundario na
direcao D, nao poses novas de verdade nem desenho a mao padrao
do video; pose nova que mude o personagem aprovado continua
exigindo folha de 5 variacoes + aprovacao do Guigo.
Backup previo: tools/backup-darkness-rodada2-2026-12-21/
"""
import os, re, shutil, sys, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aplicar_darkness_direcao_d_2026_12_21 import edit_d
from PIL import Image, ImageDraw

MOB = os.path.expanduser('~/workspace/jogo-luta-3ds/mobile')
SPR = f'{MOB}/app/src/main/assets/sprites/guigo/skin1'
KT = f'{MOB}/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt'
BAK = f'{MOB}/tools/backup-darkness-rodada2-2026-12-21'

# novo -> (base aprovada, direcao do fluxo, fatorPose da base)
NOVOS = {
    # MAX / entrada / idle primeiro
    'd_idle85':     ('idle',      (-0.85, 0.45), 1.0),
    'd_idle75':     ('idle2',     (-0.7, 0.5),   1.0),
    'd_cruzado45':  ('d_cruzado2', (-0.75, 0.45), 1.0),
    'd_guarda45':   ('d_guarda2', (-0.8, 0.45),  0.97),
    'd_garra45':    ('d_garra',   (-0.95, -0.05), 0.97),
    'd_agachar45':  ('agachar2',  (-0.7, 0.45),  0.914),
    'd_agachar35':  ('agachar3',  (-0.65, 0.5),  0.873),
    # cair / KO / levantar
    'd_cair05':     ('cair',      (-0.8, 0.05),  0.484),
    'd_cair75':     ('cair2',     (-0.9, 0.35),  0.766),
    'd_cair85':     ('cair5',     (-0.6, 0.4),   0.550),
    'd_cair95':     ('cair6',     (-0.75, 0.4),  0.805),
    'd_levantar25': ('levantar',  (-0.8, 0.4),   0.805),
    # abaixo da meta: pular / rasteira (agachar45) 
    'd_pular35':    ('pular3',    (-0.75, 0.55), 0.868),
    'd_pular65':    ('pular6',    (-0.8, 0.35),  0.973),
    'd_pular75':    ('pular4',    (-0.7, 0.3),   1.009),
    # vitoria / apanhar (transicoes repetidas altas)
    'd_vitoria45':  ('vitoria',   (-0.65, 0.55), 1.0),
    'd_vitoria55':  ('vitoria2',  (-0.7, 0.55),  1.0),
    'd_hit15':      ('hit',       (-0.9, 0.3),   0.930),
    'd_hit25':      ('hit2',      (-0.95, 0.25), 0.952),
    'd_hit35':      ('hit3',      (-0.9, 0.35),  0.945),
    'd_hit45':      ('hit4',      (-0.85, 0.2),  0.932),
    'd_hit65':      ('hit6',      (-0.8, 0.4),   0.959),
}

# clip -> {indice: pose nova} (so subquadro repetido ou alternancia)
LIGAR = {
    'CLIP_MAX_DARKNESS': {1: 'd_agachar45', 5: 'd_agachar45',
                          7: 'd_idle85', 11: 'd_idle85',
                          21: 'd_idle75'},
    'CLIP_ENTRADA_DARKNESS': {3: 'd_idle85', 6: 'd_idle85',
                              12: 'd_guarda45', 17: 'd_cruzado45'},
    'CLIP_IDLE_DARKNESS': {2: 'd_idle85', 10: 'd_idle85',
                           12: 'd_idle85', 14: 'd_idle85',
                           20: 'd_idle85', 23: 'd_idle85',
                           26: 'd_idle85', 28: 'd_idle85'},
    'CLIP_CAIR_DARKNESS': {1: 'd_hit45', 8: 'd_cair75',
                           12: 'd_cair45', 14: 'd_cair15',
                           18: 'd_cair05', 22: 'd_cair05',
                           24: 'd_cair05'},
    'CLIP_LEVANTAR_DARKNESS': {1: 'd_cair85', 3: 'd_cair85',
                               5: 'd_cair85', 9: 'd_cair95',
                               11: 'd_levantar25', 13: 'd_levantar25',
                               15: 'd_levantar25', 17: 'd_pular65'},
    'CLIP_PULAR_DARKNESS': {1: 'd_pular35', 6: 'd_pular25',
                            10: 'd_pular15', 13: 'd_pular75',
                            15: 'd_pular75'},
    'CLIP_GARRA_RASTEIRA': {11: 'd_agachar45'},
    'CLIP_VITORIA_DARKNESS': {3: 'd_idle85', 8: 'd_vitoria55',
                              12: 'd_vitoria45', 14: 'd_vitoria45',
                              16: 'd_vitoria45', 18: 'd_vitoria55',
                              20: 'd_vitoria55'},
    'CLIP_TAUNT_DARKNESS': {10: 'd_garra45', 15: 'd_cruzado45',
                            17: 'd_cruzado45'},
    'CLIP_BLOQUEAR_AGACHADO_DARKNESS': {1: 'd_agachar35',
                                        3: 'd_agachar35',
                                        5: 'd_agachar35',
                                        12: 'd_agachar45'},
    'CLIP_APANHAR_DARKNESS': {1: 'd_hit25', 3: 'd_hit35',
                              5: 'd_hit15', 7: 'd_hit15',
                              12: 'd_hit65', 14: 'd_hit65'},
    'CLIP_ROLAMENTO_DARKNESS': {9: 'd_agachar45',
                                12: 'd_levantar25',
                                14: 'd_levantar25',
                                19: 'd_agachar45',
                                23: 'd_levantar25'},
}


def gerar_pngs():
    for i, (novo, (base, dire, _f)) in enumerate(sorted(NOVOS.items())):
        assert not os.path.exists(f'{SPR}/{novo}.png'), novo
        im = edit_d(f'{SPR}/{base}.png', dire, seed=3100 + i * 13)
        im.save(f'{SPR}/{novo}.png', optimize=True)
        print('png', novo, '<-', base, im.size)


def folha_contato():
    nomes = sorted(NOVOS)
    cw, ch, cols = 300, 360, 5
    rows = (len(nomes) + cols - 1) // cols
    sheet = Image.new('RGBA', (cols * cw, rows * ch), (42, 42, 52, 255))
    dd = ImageDraw.Draw(sheet)
    for i, nome in enumerate(nomes):
        base = NOVOS[nome][0]
        for j, arq in enumerate((base, nome)):
            im = Image.open(f'{SPR}/{arq}.png').convert('RGBA')
            im.thumbnail((cw // 2 - 8, ch - 44))
            x = (i % cols) * cw + j * (cw // 2) + 4
            y = (i // cols) * ch + 34
            sheet.alpha_composite(im, (x, y))
        dd.text(((i % cols) * cw + 6, (i // cols) * ch + 8),
                f'{base} -> {nome}', fill=(255, 255, 0, 255))
    out = f'{MOB}/tools/folha-contato-darkness-rodada2-d-2026-12-21.png'
    sheet.convert('RGB').save(out)
    print('folha de contato (guardada, nao mostrar):', out)


def ligar(t):
    ini = [m.start() for m in re.finditer(r'val CLIP_[A-Z0-9_]+ by lazy', t)]
    feitos = {}
    for j in range(len(ini) - 1, -1, -1):
        start = ini[j]
        end = ini[j + 1] if j + 1 < len(ini) else start + 20000
        bloco = t[start:end]
        nome = re.search(r'val (CLIP_[A-Z0-9_]+)', bloco).group(1)
        if nome not in LIGAR:
            continue
        quadros = list(re.finditer(r'QuadroAnim\("([^"]+)"', bloco))
        novo_bloco = bloco
        for idx in sorted(LIGAR[nome], reverse=True):
            q = quadros[idx]
            novo_bloco = (novo_bloco[:q.start()]
                          + f'QuadroAnim("{LIGAR[nome][idx]}"'
                          + novo_bloco[q.end():])
            feitos.setdefault(nome, []).append(
                (idx, q.group(1), LIGAR[nome][idx]))
        t = t[:start] + novo_bloco + t[end:]
    assert set(feitos) == set(LIGAR), (set(LIGAR) - set(feitos))
    return t, feitos


def preload_e_fator(t):
    novos = sorted(NOVOS)
    lista = ',\n        '.join(
        ', '.join(f'"{n}"' for n in novos[i:i + 4])
        for i in range(0, len(novos), 4))
    ancora = '"d_rasteira25", "d_rasteira35", "d_vitoria35")'
    assert t.count(ancora) == 1
    t = t.replace(ancora,
                  '"d_rasteira25", "d_rasteira35", "d_vitoria35",\n'
                  '        // 2026-12-21 rodada 2 direcao D: MAX/\n'
                  '        // entrada/cair-KO/idle/pular/levantar\n'
                  '        ' + lista + ')', 1)
    ancora2 = '"d_vitoria35" -> 1f'
    assert t.count(ancora2) == 1
    linhas = '\n'.join(
        f'        "{n}" -> {NOVOS[n][2]}f' if NOVOS[n][2] != 1.0
        else f'        "{n}" -> 1f' for n in novos)
    t = t.replace(ancora2, ancora2 + '\n'
                  '        // 2026-12-21 rodada 2 D: fator da base\n'
                  + linhas, 1)
    return t


def regerar_zip_e_workflow():
    nomes = sorted(f for f in os.listdir(SPR) if f.endswith('.png'))
    zpath = f'{MOB}/tools/sprites-guigo.zip'
    with zipfile.ZipFile(zpath, 'w', zipfile.ZIP_DEFLATED) as z:
        for n in nomes:
            z.write(f'{SPR}/{n}', f'sprites/guigo/skin1/{n}')
    print('zip regerado:', len(nomes), 'PNGs')
    total = len(nomes) + 11 * 65
    wf = f'{MOB}/.github/workflows/build.yml'
    t = open(wf, encoding='utf-8').read()
    t = t.replace('Darkness 115 PNGs', f'Darkness {len(nomes)} PNGs')
    t = t.replace('830 no total', f'{total} no total')
    t = t.replace('(esperado: 830)', f'(esperado: {total})')
    t = t.replace('-ne 830', f'-ne {total}')
    t = t.replace('esperado 830', f'esperado {total}')
    assert '830' not in t, 'sobrou 830 no workflow'
    open(wf, 'w', encoding='utf-8').write(t)
    print('workflow esperando', total, 'sprites')


if __name__ == '__main__':
    os.makedirs(BAK, exist_ok=True)
    for origem, destino in (
            (KT, f'{BAK}/MainActivity.kt.antes'),
            (f'{MOB}/tools/sprites-guigo.zip',
             f'{BAK}/sprites-guigo.zip.antes'),
            (f'{MOB}/.github/workflows/build.yml',
             f'{BAK}/build.yml.antes'),
            (f'{MOB}/README.md', f'{BAK}/README.md.antes'),
            (f'{MOB}/tools/MANIFESTO-SUBIDA-MOBILE-2026-12-21.md',
             f'{BAK}/MANIFESTO.antes.md')):
        if not os.path.exists(destino):
            shutil.copy2(origem, destino)
            print('backup', destino)
    gerar_pngs()
    folha_contato()
    t = open(KT, encoding='utf-8').read()
    t, feitos = ligar(t)
    t = preload_e_fator(t)
    open(KT, 'w', encoding='utf-8').write(t)
    regerar_zip_e_workflow()
    for nome in sorted(feitos):
        print(nome, sorted(feitos[nome]))
    print('total subquadros religados:',
          sum(len(v) for v in feitos.values()))
