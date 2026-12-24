#!/usr/bin/env python3
"""Aquela Galera - The Fighting Game / Darkness Mobile (2026-12-21).

Decisao do Guigo: completar os quadros que faltam, um personagem
de cada vez, sem refazer os aprovados. Este script cria quadros
INTERMEDIARIOS distintos (d_*15/d_*25...) editados pixel a pixel
a partir dos sprites D aprovados do Darkness: cachos redesenhados
dentro da massa do cabelao cacheado roxo, mechas soltas onduladas
saindo da silhueta do cabelo (movimento secundario) e dobras
redesenhadas no casaco. Rosto/bigode/cavanhaque/olhos com lapis e
maos em garra NAO sao tocados; canvas, pose, proporcao magrinha e
uma skin preservados; nunca punho fechado nem projetil roxo.
Nao e pose nova que mude o personagem aprovado (isso exige folha
de 5 variacoes + aprovacao do Guigo) nem desenho a mao padrao do
video: e intermediario de movimento secundario, honesto.

Tambem liga os quadros novos SO nos clips do Darkness
(*_DARKNESS + kit de garras, que o Sombra usa copiando o estilo
Darkness a partir da pasta guigo) onde a mesma pose repetia com
transformacao, preservando ticks, dx/dy/escala/rot/ghost/smear,
hit/hurt boxes e frame data (so o nome da pose muda em
subquadros escolhidos). Atualiza POSES_PRELOAD_DARKNESS e
fatorPose (mesmo fator da pose-base, sem salto de altura).
Backup previo: tools/backup-darkness-completar-2026-12-21/mobile/
"""
import math, os, re, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

MOB = os.path.expanduser('~/workspace/jogo-luta-3ds/mobile')
SPR = f'{MOB}/app/src/main/assets/sprites/guigo/skin1'
KT = f'{MOB}/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt'

# pose-base aprovada -> (quadro intermediario novo, direcao do cabelo)
VARIANTES = {
    'idle':      ('d_idle15',     (-0.8, 0.30)),
    'idle2':     ('d_idle25',     (-0.9, 0.20)),
    'idle3':     ('d_idle35',     (-0.7, 0.35)),
    'd_garra':   ('d_garra15',    (-1.0, 0.10)),
    'd_guarda2': ('d_guarda25',   (-0.9, 0.15)),
    'd_cruzado2':('d_cruzado25',  (-0.8, 0.25)),
    'agachar':   ('d_agachar15',  (-0.7, 0.35)),
    'agachar2':  ('d_agachar25',  (-0.8, 0.30)),
    'bloquear':  ('d_bloquear15', (-0.8, 0.25)),
    'bloquear2': ('d_bloquear25', (-0.9, 0.20)),
    'pular':     ('d_pular15',    (-0.8, 0.50)),
    'pular2':    ('d_pular25',    (-0.9, 0.40)),
    'pular4':    ('d_pular45',    (-0.7, 0.20)),
    'pular5':    ('d_pular55',    (-0.8, 0.30)),
    'cair':      ('d_cair15',     (-0.6, -0.15)),
    'cair2':     ('d_cair25',     (-0.8, 0.20)),
    'cair3':     ('d_cair35',     (-0.8, 0.30)),
    'cair4':     ('d_cair45',     (-0.6, 0.40)),
    'cair6':     ('d_cair65',     (-0.7, 0.30)),
    'levantar':  ('d_levantar15', (-0.7, 0.30)),
    'esquiva':   ('d_esquiva15',  (-0.7, 0.40)),
    'esquiva2':  ('d_esquiva25',  (0.7, 0.50)),
    'esquiva3':  ('d_esquiva35',  (-0.6, 0.50)),
    'tonto':     ('d_tonto15',    (-0.8, 0.40)),
    'tonto2':    ('d_tonto25',    (-0.9, 0.35)),
    'hit5':      ('d_hit55',      (-0.8, 0.35)),
    'virar':     ('d_virar15',    (0.6, 0.35)),
    'virar2':    ('d_virar25',    (-0.6, 0.35)),
    'dash3':     ('d_dash35',     (-1.0, 0.10)),
    'vitoria':   ('d_vitoria15',  (-0.6, 0.45)),
    'vitoria2':  ('d_vitoria25',  (-0.7, 0.40)),
    'andar':     ('d_andar15',    (-1.0, 0.20)),
    'andar4':    ('d_andar45',    (-1.0, 0.15)),
    'correr':    ('d_correr15',   (-1.0, 0.10)),
    'correr4':   ('d_correr45',   (-1.0, 0.15)),
}

def wavy(p0, dire, length, amp, waves, droop=0.25, n=40):
    dx, dy = dire; L = math.hypot(dx, dy); dx, dy = dx / L, dy / L
    px, py = -dy, dx; pts = []
    for i in range(n):
        t = i / (n - 1)
        off = math.sin(t * waves * 2 * math.pi) * amp * t
        pts.append((p0[0] + dx * length * t + px * off,
                    p0[1] + dy * length * t + py * off + droop * length * t * t))
    return pts

def tapered(d, pts, width, col):
    for i in range(len(pts) - 1):
        t = i / (len(pts) - 1); w = max(1.0, width * (1 - t * 0.78))
        d.line([pts[i], pts[i + 1]], fill=col, width=int(round(w)))

def masks(a):
    r, g, b, al = [a[..., i].astype(int) for i in range(4)]
    hair = (al > 180) & (b > 38) & (r > g + 8) & (b > g + 14) & (b >= r - 18)
    lum = a[..., :3].astype(int).mean(axis=2)
    coat = (al > 180) & (lum < 58) & (~hair)
    h = al.shape[0]; coat[:int(h * 0.38), :] = False
    return hair, coat

def edit(path, dire, seed):
    im = Image.open(path).convert('RGBA'); a = np.asarray(im)
    H, W = im.height, im.width; s = H / 440.0
    hair, coat = masks(a)
    cols = a[hair][:, :3] if hair.sum() > 50 else np.array([[92, 45, 120]])
    med = np.median(cols, axis=0)
    hi = tuple(min(255, int(c * 1.38) + 18) for c in med) + (255,)
    mid = tuple(min(255, int(c * 1.25) + 15) for c in med) + (255,)
    dark = tuple(max(0, int(c * 0.45)) for c in med) + (255,)
    rng = np.random.default_rng(seed)
    ys, xs = np.where(hair)
    # 1) mechas soltas onduladas saindo da silhueta do cabelo
    #    (atras do corpo: desenhadas antes, ancoradas na massa)
    if len(xs) > 50:
        under = Image.new('RGBA', im.size, (0, 0, 0, 0))
        du = ImageDraw.Draw(under)
        ylo, yhi = np.percentile(ys, 22), np.percentile(ys, 88)
        for k in range(6):
            y = float(rng.uniform(ylo, yhi))
            band = xs[(ys >= y - 6) & (ys <= y + 6)]
            if len(band) == 0:
                continue
            if dire[0] < 0:
                x = float(band.min()) + 6 * s
                room = x - 4
            else:
                x = float(band.max()) - 6 * s
                room = (W - 4) - x
            ln = min(float(rng.uniform(34, 60)) * s, max(16.0, room * 1.15))
            d2 = (dire[0], dire[1] + (0.55 if room < 34 else 0.0))
            pts = wavy((x, y), d2, ln, 7 * s, 2.4, droop=0.22)
            tapered(du, pts, max(2.5, 8.0 * s), dark)
            pts2 = [(px + 2.5 * s, py - 2 * s) for px, py in pts]
            tapered(du, pts2, max(1.2, 3.0 * s), mid)
            pts3 = [(px + 4.5 * s, py - 3.5 * s) for px, py in pts]
            tapered(du, pts3, max(1.0, 1.6 * s), hi)
        # mecha nunca solta no ar (respingo): recorta a silhueta
        # dilatada ~9px, so a franja ondulada ligada ao cabelo sai
        sil = Image.fromarray(
            (hair * 255).astype('uint8')).filter(
            ImageFilter.MaxFilter(15))
        ua = np.asarray(under).copy()
        ua[..., 3] = (ua[..., 3].astype(int) *
                      np.asarray(sil) // 255).astype('uint8')
        under = Image.fromarray(ua)
        under.alpha_composite(im)
        im = under; a = np.asarray(im); hair, coat = masks(a)
    # 2) cachos internos redesenhados, recortados a mascara do cabelo
    over = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(over)
    ys, xs = np.where(hair)
    if len(xs) > 50:
        for k in range(10):
            x = float(rng.uniform(np.percentile(xs, 8), np.percentile(xs, 88)))
            col = ys[xs == int(x)] if (xs == int(x)).any() else ys
            y = float(np.percentile(col, 12))
            ln = float(rng.uniform(70, 150)) * s
            pts = wavy((x, y), (dire[0] * 0.35, 1), ln, 7 * s, 2.2, droop=0.05)
            tapered(d, pts, max(1.6, 4.2 * s), dark if k % 3 == 0 else hi)
            tapered(d, [(x2 + 3 * s, y2) for x2, y2 in pts],
                    max(1.2, 2.2 * s), mid)
    hm = Image.fromarray((hair * 255).astype('uint8')).filter(ImageFilter.MaxFilter(5))
    oa = np.asarray(over).copy()
    oa[..., 3] = (oa[..., 3].astype(int) * np.asarray(hm) // 255).astype('uint8')
    im.alpha_composite(Image.fromarray(oa))
    # 3) dobras do casaco redesenhadas, recortadas ao tecido escuro
    over = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(over)
    ys2, xs2 = np.where(coat)
    if len(xs2) > 200:
        for k in range(10):
            x = float(rng.uniform(np.percentile(xs2, 6), np.percentile(xs2, 80)))
            col = ys2[xs2 == int(x)] if (xs2 == int(x)).any() else ys2
            y = float(np.percentile(col, 15))
            ln = float(rng.uniform(35, 80)) * s
            pts = wavy((x, y), (dire[0] * 0.5, 1), ln, 5 * s, 1.6, droop=0.04)
            tapered(d, pts, max(1.4, 3.2 * s),
                    (56, 52, 70, 255) if k % 2 else (5, 4, 9, 255))
    cm = Image.fromarray((coat * 255).astype('uint8')).filter(ImageFilter.MaxFilter(3))
    oa = np.asarray(over).copy()
    oa[..., 3] = (oa[..., 3].astype(int) * np.asarray(cm) // 255).astype('uint8')
    im.alpha_composite(Image.fromarray(oa))
    return im

def gerar_pngs():
    for i, (base, (novo, dire)) in enumerate(sorted(VARIANTES.items())):
        im = edit(f'{SPR}/{base}.png', dire, seed=700 + i * 7)
        im.save(f'{SPR}/{novo}.png', optimize=True)
        print('png', novo, '<-', base, im.size)

# ---- ligacao nos clips do Darkness ----
# clips do kit de garras (Darkness; Sombra copia o estilo a partir
# da pasta guigo, entao os d_* existem pra ele tambem)
KIT = ('CLIP_GARRA', 'CLIP_GARRAS', 'CLIP_TELEPORTE_SOMBRIO')

def eh_darkness(nome):
    return nome.endswith('_DARKNESS') or nome.startswith(KIT)

def ligar(t):
    # cada clip: val CLIP_X by lazy { ClipAnim("nome", listOf( ... )) }
    # fronteira = proximo "val CLIP_" ou fim do bloco de clips
    ini = [m.start() for m in re.finditer(r'val CLIP_[A-Z0-9_]+ by lazy', t)]
    trocas = {}
    for j in range(len(ini) - 1, -1, -1):
        start = ini[j]
        end = ini[j + 1] if j + 1 < len(ini) else start + 20000
        bloco = t[start:end]
        nome = re.search(r'val (CLIP_[A-Z0-9_]+)', bloco).group(1)
        if not eh_darkness(nome):
            continue
        quadros = list(re.finditer(r'QuadroAnim\("([^"]+)"', bloco))
        poses = [q.group(1) for q in quadros]
        # sequencias (runs) da mesma pose
        runs = []
        for idx, po in enumerate(poses):
            if runs and runs[-1][0] == po:
                runs[-1][1].append(idx)
            else:
                runs.append([po, [idx]])
        substituir = set()
        for po, idxs in runs:
            if po not in VARIANTES:
                continue
            L = len(idxs)
            if L == 2:
                substituir.add(idxs[1])
            elif L >= 3:
                # miolo da sequencia vira o intermediario
                a = L // 3; b = max(a + 1, (2 * L) // 3)
                substituir.update(idxs[a:b])
        # ciclos sem sequencia repetida (andar/correr/tonto):
        # ocorrencias alternadas da pose viram o intermediario
        if nome in ('CLIP_ANDAR_DARKNESS', 'CLIP_CORRER_DARKNESS',
                    'CLIP_TONTO_DARKNESS', 'CLIP_VIRAR_DARKNESS'):
            cont = {}
            for idx, po in enumerate(poses):
                if po in VARIANTES:
                    cont[po] = cont.get(po, 0) + 1
                    if cont[po] % 2 == 0:
                        substituir.add(idx)
        if not substituir:
            continue
        novo_bloco = bloco
        for idx in sorted(substituir, reverse=True):
            q = quadros[idx]; po = poses[idx]
            novo_bloco = (novo_bloco[:q.start()] +
                          f'QuadroAnim("{VARIANTES[po][0]}"' +
                          novo_bloco[q.end():])
            trocas.setdefault(nome, []).append((po, VARIANTES[po][0]))
        t = t[:start] + novo_bloco + t[end:]  # ordem reversa: sem drift
    return t, trocas

def preload_e_fator(t):
    novos = sorted(v[0] for v in VARIANTES.values())
    lista = ',\n        '.join(
        ', '.join(f'"{n}"' for n in novos[i:i + 4])
        for i in range(0, len(novos), 4))
    velho = '''    private val POSES_PRELOAD_DARKNESS = listOf(
        "d_guarda2", "d_garra", "d_cruzado2")'''
    novo_txt = '''    private val POSES_PRELOAD_DARKNESS = listOf(
        "d_guarda2", "d_garra", "d_cruzado2",
        // 2026-12-21 intermediarios do Darkness
        // (cabelao/casaco em movimento, sem pose nova)
        ''' + lista + ')'
    assert velho in t, 'POSES_PRELOAD_DARKNESS nao achado'
    t = t.replace(velho, novo_txt, 1)
    # fatorPose: mesmo fator da pose-base
    fatores = {}
    seg = t[t.find('private fun fatorPose'):]
    seg = seg[:seg.find('else -> 1f')]
    for m in re.finditer(r'"([a-z0-9_]+)"(?:, "[a-z0-9_]+")* -> ([0-9.]+)f', seg):
        fatores.setdefault(m.group(1), m.group(2))
    # andar* = 1f em bloco; idle* caem no else 1f
    linhas = []
    for base, (novo, _) in sorted(VARIANTES.items()):
        f = fatores.get(base, '1')
        linhas.append(f'        "{novo}" -> {f}f')
    ancora = '        "d_cruzado2" -> 1f\n'
    assert ancora in t
    t = t.replace(ancora, ancora +
                  '        // 2026-12-21 intermediarios: fator da\n'
                  '        // pose-base, altura nao salta no clip\n' +
                  '\n'.join(linhas) + '\n', 1)
    return t

if __name__ == '__main__':
    if '--proto' in sys.argv:
        nomes = ['idle', 'd_garra', 'agachar2', 'cair', 'esquiva2',
                 'virar', 'vitoria', 'correr4']
        tiles = []
        for n in nomes:
            novo, dire = VARIANTES[n]
            tiles += [(n, Image.open(f'{SPR}/{n}.png').convert('RGBA')),
                      (novo, edit(f'{SPR}/{n}.png', dire, seed=700))]
        cw, ch, cols = 300, 340, 4
        sheet = Image.new('RGBA', (cols * cw, 4 * ch), (42, 42, 52, 255))
        dd = ImageDraw.Draw(sheet)
        for i, (label, im) in enumerate(tiles):
            th = im.copy(); th.thumbnail((cw - 12, ch - 36))
            x, y = (i % cols) * cw, (i // cols) * ch
            sheet.alpha_composite(th, (x + 6, y + 30))
            dd.text((x + 6, y + 8), label, fill=(255, 255, 0, 255))
        sheet.convert('RGB').save('/tmp/proto-darkness2.jpg', quality=88)
        print('proto ok'); sys.exit(0)
    gerar_pngs()
    if '--pngs-only' in sys.argv:
        sys.exit(0)
    t = open(KT).read()
    t, trocas = ligar(t)
    t = preload_e_fator(t)
    open(KT, 'w').write(t)
    total = 0
    for nome in sorted(trocas):
        total += len(trocas[nome])
        print(nome, len(trocas[nome]),
              sorted(set(v for _, v in trocas[nome])))
    print('subquadros religados:', total)
