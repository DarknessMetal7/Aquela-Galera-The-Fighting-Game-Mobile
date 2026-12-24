#!/usr/bin/env python3
"""Aquela Galera - The Fighting Game / Darkness Mobile, rodada 3
(2026-12-21, noite). Direcao D escolhida pelo Guigo (21:06 -03):
sombreado aprovado com mais contraste de movimento.

Escopo desta rodada: SOMENTE clips de corpo/transicao fora dos
golpes (agachar, bloquear, dash, esquiva, pouso, pre-pulo,
recuperacao aerea, apanhar aereo, tonto, virar, andar-fim,
freada, MAX, entrar/sair de guarda, subir/descer). Nenhum clip
de garra/especial/super/teleporte e tocado: a folha de
coreografias dos especiais A-E mostrada as 22:06 aguarda a
aprovacao do Guigo, e pose nova de corpo dos especiais nao
entra sem essa resposta.

Desenha 23 quadros distintos novos a partir dos aprovados com o
mesmo edit_d das rodadas 1-2 (mechas/cachos/dobras, contraste so
em cabelo/casaco; rosto e maos em garra pixel-identicos a base;
magrinho, cabelao cacheado roxo, uma skin, nunca punho fechado
nem projetil roxo; nenhum aprovado refeito) e religa SO
subquadros repetidos/alternancia, zerando as transicoes na
mesma pose dos 25 clips-alvo. So o nome da pose muda:
ticks/dx/dy/escala/rot/ghost/smear/hit/hurt/dano/frame data/
save/PvP/replay/SOCD/Terror intactos (provado no teste contra
o backup). fatorPose = fator da pose-base.

Honestidade: sao intermediarios de movimento secundario na
direcao D, nao poses novas de verdade nem desenho a mao padrao
do video; pose nova que mude o personagem aprovado (e a
coreografia dos especiais) continua exigindo folha de 5
variacoes + aprovacao do Guigo.
Backup previo: tools/backup-darkness-rodada3-2026-12-21/
"""
import os, re, shutil, sys, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aplicar_darkness_direcao_d_2026_12_21 import edit_d
from PIL import Image, ImageDraw

MOB = os.path.expanduser('~/workspace/jogo-luta-3ds/mobile')
SPR = f'{MOB}/app/src/main/assets/sprites/guigo/skin1'
KT = f'{MOB}/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt'
BAK = f'{MOB}/tools/backup-darkness-rodada3-2026-12-21'

# novo -> (base aprovada, direcao do fluxo, fatorPose da base)
NOVOS = {
    'd_agachar05':  ('agachar',   (-0.65, 0.5),  0.875),
    'd_agachar55':  ('agachar2',  (-0.85, 0.35), 0.914),
    'd_agachar65':  ('agachar3',  (-0.8, 0.4),   0.873),
    'd_andar65':    ('andar6',    (-0.7, 0.45),  1.0),
    'd_bloquear35': ('bloquear3', (-0.75, 0.4),  1.007),
    'd_bloquear45': ('bloquear',  (-0.85, 0.3),  1.016),
    'd_bloquear55': ('bloquear2', (-0.9, 0.35),  1.036),
    'd_correr65':   ('correr6',   (-0.95, 0.25), 0.932),
    'd_dash15':     ('dash',      (-0.95, 0.2),  0.805),
    'd_dash25':     ('dash2',     (-0.95, 0.15), 0.832),
    'd_dash45':     ('dash3',     (0.7, 0.45),   0.970),
    'd_dash55':     ('dash4',     (0.65, 0.5),   0.850),
    'd_esquiva45':  ('esquiva4',  (-0.8, 0.4),   1.048),
    'd_hit75':      ('hit4',      (-0.95, 0.3),  0.932),
    'd_hit85':      ('hit5',      (-0.85, 0.35), 0.864),
    'd_idle95':     ('idle',      (-0.9, 0.35),  1.0),
    'd_levantar35': ('levantar',  (-0.7, 0.5),   0.805),
    'd_pular05':    ('pular3',    (-0.65, 0.6),  0.868),
    'd_pular85':    ('pular5',    (-0.75, 0.45), 0.816),
    'd_pular95':    ('pular6',    (-0.85, 0.4),  0.973),
    'd_tonto35':    ('tonto',     (-0.6, 0.55),  1.0),
    'd_tonto45':    ('tonto2',    (0.6, 0.55),   1.0),
    'd_virar35':    ('virar2',    (0.7, 0.45),   1.016),
}

# clip -> {indice: pose} (so subquadro repetido ou alternancia;
# nenhum clip de golpe/especial/super/teleporte)
LIGAR = {
    'CLIP_AGACHAR_DARKNESS': {3: 'd_agachar45', 7: 'd_agachar35'},
    'CLIP_ANDAR_FIM_DARKNESS': {3: 'd_andar65', 7: 'd_idle85'},
    'CLIP_APANHAR_AEREO_DARKNESS': {1: 'd_hit45', 16: 'd_pular65'},
    'CLIP_BLOQUEAR_DARKNESS': {2: 'd_bloquear35', 5: 'd_bloquear45',
                               7: 'd_bloquear15', 12: 'd_bloquear55'},
    'CLIP_DASH_FRENTE_DARKNESS': {3: 'd_dash25', 5: 'd_dash25',
                                  6: 'd_dash15'},
    'CLIP_DASH_TRAS_DARKNESS': {6: 'd_esquiva45', 7: 'd_dash45',
                                9: 'd_dash55'},
    'CLIP_DESCER_DARKNESS': {7: 'd_agachar35'},
    'CLIP_DESCER_DEFESA_DARKNESS': {7: 'd_agachar35'},
    'CLIP_ENTRAR_GUARDA_AGACHADO_DARKNESS': {4: 'd_agachar35',
                                             5: 'd_agachar65',
                                             6: 'd_agachar35'},
    'CLIP_ESQUIVA_DARKNESS': {12: 'd_levantar25', 14: 'd_levantar35',
                              19: 'd_agachar45', 23: 'd_levantar25'},
    'CLIP_FREDA_DARKNESS': {4: 'd_correr65'},
    'CLIP_MAX_DARKNESS': {3: 'd_agachar55', 9: 'd_idle95'},
    'CLIP_POUSO_AGACHADO_DARKNESS': {10: 'd_agachar05'},
    'CLIP_POUSO_ANDAR_DARKNESS': {2: 'd_pular85', 4: 'd_pular85',
                                  6: 'd_pular85'},
    'CLIP_POUSO_CORRIDA_DARKNESS': {3: 'd_pular85', 5: 'd_pular85'},
    'CLIP_POUSO_DARKNESS': {2: 'd_pular85', 4: 'd_pular85',
                            6: 'd_pular85', 10: 'd_idle85'},
    'CLIP_PRE_PULO_DARKNESS': {2: 'd_pular35', 3: 'd_pular05'},
    'CLIP_REC_AEREA_DARKNESS': {1: 'd_hit75', 7: 'd_agachar45',
                                11: 'd_pular75', 13: 'd_pular65',
                                15: 'd_pular95', 17: 'd_pular65'},
    'CLIP_SAIR_GUARDA_AGACHADO_DARKNESS': {1: 'd_agachar35',
                                           7: 'd_agachar45'},
    'CLIP_SAIR_GUARDA_DARKNESS': {5: 'd_idle95', 7: 'd_idle85'},
    'CLIP_SUBIR_DARKNESS': {1: 'd_agachar65'},
    'CLIP_SUBIR_DEFESA_DARKNESS': {1: 'd_agachar35'},
    'CLIP_TONTO_DARKNESS': {14: 'd_hit85', 20: 'd_tonto35',
                            29: 'd_tonto45'},
    'CLIP_VIRAR_AGACHADO_DARKNESS': {2: 'd_agachar35',
                                     6: 'd_agachar65'},
    'CLIP_VIRAR_DARKNESS': {5: 'd_virar35'},
}


def gerar_pngs():
    for i, (novo, (base, dire, _f)) in enumerate(sorted(NOVOS.items())):
        assert not os.path.exists(f'{SPR}/{novo}.png'), novo
        im = edit_d(f'{SPR}/{base}.png', dire, seed=4100 + i * 17)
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
    out = f'{MOB}/tools/folha-contato-darkness-rodada3-d-2026-12-21.png'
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
    ancora = '"d_vitoria45", "d_vitoria55")'
    assert t.count(ancora) == 1
    t = t.replace(ancora,
                  '"d_vitoria45", "d_vitoria55",\n'
                  '        // 2026-12-21 rodada 3 direcao D: corpo/\n'
                  '        // transicoes fora dos golpes (especiais\n'
                  '        // aguardam folha A-E do Guigo)\n'
                  '        ' + lista + ')', 1)
    ancora2 = '"d_vitoria55" -> 1f'
    assert t.count(ancora2) == 1
    linhas = '\n'.join(
        f'        "{n}" -> {NOVOS[n][2]}f' if NOVOS[n][2] != 1.0
        else f'        "{n}" -> 1f' for n in novos)
    t = t.replace(ancora2, ancora2 + '\n'
                  '        // 2026-12-21 rodada 3 D: fator da base\n'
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
    t = t.replace('Darkness 137 PNGs', f'Darkness {len(nomes)} PNGs')
    t = t.replace('852 no total', f'{total} no total')
    t = t.replace('(esperado: 852)', f'(esperado: {total})')
    t = t.replace('-ne 852', f'-ne {total}')
    t = t.replace('esperado 852', f'esperado {total}')
    assert '852' not in t, 'sobrou 852 no workflow'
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
             f'{BAK}/MANIFESTO.antes.md'),
            (f'{MOB}/tools/testar_darkness_direcao_d_2026_12_21.py',
             f'{BAK}/testar_direcao_d.antes.py'),
            (f'{MOB}/tools/testar_darkness_rodada2_d_2026_12_21.py',
             f'{BAK}/testar_rodada2.antes.py')):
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
