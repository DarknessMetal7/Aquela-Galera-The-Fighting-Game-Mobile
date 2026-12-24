#!/usr/bin/env python3
"""Aquela Galera - The Fighting Game / Darkness Mobile (2026-12-21).

Escolha do Guigo (21:06 -03): letra D da folha A-E dos quadros
novos do Darkness -- sombreado aprovado com mais contraste de
movimento (cabelao cacheado roxo e dobras do casaco mais
marcados, leitura mais arcade; sem linhas de velocidade da C
nem luz de borda da E).

Este script desenha 15 quadros novos um a um a partir dos
sprites D aprovados (especiais/rekkas/teleporte primeiro,
depois garra baixa/rasteira, idle/entrada/taunt/vitoria/cair):
mechas soltas onduladas atras da silhueta, cachos redesenhados
dentro da massa do cabelao, dobras fortes recortadas ao tecido
escuro e contraste/saturacao so nas mascaras de cabelo/casaco.
Rosto/bigode/cavanhaque/olhos com lapis e maos em garra NAO sao
tocados (conferido: pixel de pele identico ao da base); canvas,
pose, proporcao magrinha e uma skin preservados; nunca punho
fechado nem projetil roxo; nenhum desenho aprovado refeito.

Ligacao: so troca o NOME da pose em subquadros repetidos dos
clips do Darkness (kit de garras, que o Sombra usa copiando o
estilo a partir da pasta guigo). Ticks, dx/dy/escala/rot/ghost/
smear, hit/hurt boxes, dano e frame data intactos -- provado
no teste contra o backup. fatorPose = fator da pose-base.
Backup previo: tools/backup-darkness-direcao-d-2026-12-21/
"""
import math, os, re, shutil
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

MOB = os.path.expanduser('~/workspace/jogo-luta-3ds/mobile')
SPR = f'{MOB}/app/src/main/assets/sprites/guigo/skin1'
KT = f'{MOB}/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt'
BAK = f'{MOB}/tools/backup-darkness-direcao-d-2026-12-21'

# novo -> (base aprovada, direcao do fluxo do cabelao, fatorPose)
NOVOS = {
    # especiais / rekkas / teleporte primeiro
    'd_garra25':    ('d_garra',    (-1.0, 0.05), 0.97),
    'd_garra35':    ('d_garra',    (-0.85, -0.15), 0.97),
    'd_guarda15':   ('d_guarda2',  (-0.9, 0.20), 0.97),
    'd_guarda35':   ('d_guarda2',  (-0.75, 0.35), 0.97),
    # garra baixa / rasteira (clips mais pobres: 4 poses)
    'd_baixa15':    ('agachar3',   (-0.6, 0.45), 0.873),
    'd_baixa25':    ('agachar2',   (-0.8, 0.30), 0.914),
    'd_baixa35':    ('agachar2',   (-0.55, 0.55), 0.914),
    'd_rasteira15': ('agachar3',   (-1.0, 0.15), 0.873),
    'd_rasteira25': ('agachar2',   (-1.0, 0.05), 0.914),
    'd_rasteira35': ('agachar3',   (-0.85, 0.30), 0.873),
    # idle / entrada / taunt / vitoria / cair
    'd_idle45':     ('idle2',      (-0.65, 0.40), 1.0),
    'd_idle55':     ('idle',       (-0.75, 0.30), 1.0),
    'd_cruzado35':  ('d_cruzado2', (-0.6, 0.35), 1.0),
    'd_vitoria35':  ('vitoria2',   (-0.55, 0.50), 1.0),
    'd_cair55':     ('cair',       (-0.7, -0.10), 0.484),
}

# clip -> {indice do subquadro: pose nova} (so repetidas)
LIGAR = {
    'CLIP_GARRA_REKKA1': {8: 'd_guarda35', 12: 'd_garra25', 13: 'd_garra35'},
    'CLIP_GARRAS_REKKA2': {2: 'd_idle45', 8: 'd_guarda15',
                           12: 'd_garra25', 13: 'd_garra35'},
    'CLIP_GARRAS_REKKA3': {8: 'd_guarda35', 12: 'd_garra25', 13: 'd_garra35'},
    'CLIP_GARRA_RECUO': {8: 'd_guarda35', 12: 'd_garra25', 13: 'd_garra35'},
    'CLIP_TELEPORTE_SOMBRIO': {1: 'd_idle55', 8: 'd_idle45',
                               10: 'd_garra25', 14: 'd_garra35'},
    'CLIP_GARRA_EMPURRAO_CD': {6: 'd_guarda35', 11: 'd_garra35'},
    'CLIP_GARRA_CRUZADA': {10: 'd_garra25'},
    'CLIP_GARRA_GANCHO': {11: 'd_garra25'},
    'CLIP_GARRA_AEREA': {10: 'd_garra25'},
    'CLIP_GARRA_AEREA_CRUZADA': {11: 'd_garra25'},
    'CLIP_GARRA_DESCENDENTE': {10: 'd_garra25'},
    'CLIP_GARRA_LARGO': {11: 'd_garra25'},
    'CLIP_GARRA_BAIXA': {3: 'd_baixa15', 5: 'd_baixa25',
                         8: 'd_baixa35', 13: 'd_baixa15'},
    'CLIP_GARRA_RASTEIRA': {3: 'd_rasteira15', 5: 'd_rasteira25',
                            8: 'd_rasteira35', 13: 'd_rasteira15'},
    'CLIP_ENTRADA_DARKNESS': {1: 'd_idle55', 14: 'd_idle45',
                              18: 'd_cruzado35'},
    'CLIP_TAUNT_DARKNESS': {18: 'd_cruzado35'},
    'CLIP_VITORIA_DARKNESS': {10: 'd_vitoria35', 22: 'd_vitoria35'},
    'CLIP_IDLE_DARKNESS': {4: 'd_idle55', 18: 'd_idle45'},
    'CLIP_CAIR_DARKNESS': {15: 'd_cair55', 19: 'd_cair55'},
}


def wavy(p0, dire, length, amp, waves, droop=0.22, n=40):
    dx, dy = dire; L = math.hypot(dx, dy); dx, dy = dx / L, dy / L
    px, py = -dy, dx; pts = []
    for i in range(n):
        t = i / (n - 1)
        off = math.sin(t * waves * 2 * math.pi) * amp * t
        pts.append((p0[0] + dx * length * t + px * off,
                    p0[1] + dy * length * t + py * off
                    + droop * length * t * t))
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


def edit_d(path, dire, seed):
    """Direcao D: contraste de movimento mais forte que o passe
    anterior -- mais mechas/cachos/dobras, luz do cabelo mais
    marcada e contraste so em cabelo/casaco (rosto e garra
    intocados)."""
    im = Image.open(path).convert('RGBA'); a = np.asarray(im).copy()
    H, W = im.height, im.width; s = H / 440.0
    hair, coat = masks(a)
    # contraste/saturacao mascarados (folha D: 1.10/1.16 no corpo;
    # aqui so cabelo+casaco, pra nao tocar rosto/maos)
    m = hair | coat
    rgb = a[..., :3].astype(float)
    lum = rgb.mean(axis=2, keepdims=True)
    rgb = lum + (rgb - lum) * 1.16
    rgb = (rgb - 128) * 1.10 + 128
    a[..., :3] = np.where(m[..., None],
                          np.clip(rgb, 0, 255), a[..., :3]).astype('uint8')
    im = Image.fromarray(a); a = np.asarray(im)
    hair, coat = masks(a)
    cols = a[hair][:, :3] if hair.sum() > 50 else np.array([[92, 45, 120]])
    med = np.median(cols, axis=0)
    hi = tuple(min(255, int(c * 1.55) + 28) for c in med) + (255,)
    mid = tuple(min(255, int(c * 1.32) + 18) for c in med) + (255,)
    dark = tuple(max(0, int(c * 0.42)) for c in med) + (255,)
    rng = np.random.default_rng(seed)
    ys, xs = np.where(hair)
    # 1) mechas soltas onduladas atras da silhueta (9, mais longas)
    if len(xs) > 50:
        under = Image.new('RGBA', im.size, (0, 0, 0, 0))
        du = ImageDraw.Draw(under)
        ylo, yhi = np.percentile(ys, 18), np.percentile(ys, 90)
        for k in range(9):
            y = float(rng.uniform(ylo, yhi))
            band = xs[(ys >= y - 6) & (ys <= y + 6)]
            if len(band) == 0:
                continue
            if dire[0] < 0:
                x = float(band.min()) + 6 * s; room = x - 4
            else:
                x = float(band.max()) - 6 * s; room = (W - 4) - x
            ln = min(float(rng.uniform(44, 78)) * s, max(18.0, room * 1.2))
            d2 = (dire[0], dire[1] + (0.55 if room < 34 else 0.0))
            pts = wavy((x, y), d2, ln, 8 * s, 2.6)
            tapered(du, pts, max(2.5, 9.0 * s), dark)
            tapered(du, [(px + 2.5 * s, py - 2 * s) for px, py in pts],
                    max(1.2, 3.4 * s), mid)
            tapered(du, [(px + 4.5 * s, py - 3.5 * s) for px, py in pts],
                    max(1.0, 1.9 * s), hi)
        sil = Image.fromarray(
            (hair * 255).astype('uint8')).filter(ImageFilter.MaxFilter(17))
        ua = np.asarray(under).copy()
        ua[..., 3] = (ua[..., 3].astype(int)
                      * np.asarray(sil) // 255).astype('uint8')
        under = Image.fromarray(ua)
        under.alpha_composite(im)
        im = under; a = np.asarray(im); hair, coat = masks(a)
    # 2) cachos internos redesenhados (14), recortados ao cabelo
    over = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(over)
    ys, xs = np.where(hair)
    if len(xs) > 50:
        for k in range(14):
            x = float(rng.uniform(np.percentile(xs, 6), np.percentile(xs, 90)))
            col = ys[xs == int(x)] if (xs == int(x)).any() else ys
            y = float(np.percentile(col, 10))
            ln = float(rng.uniform(80, 165)) * s
            pts = wavy((x, y), (dire[0] * 0.4, 1), ln, 8 * s, 2.4, droop=0.05)
            tapered(d, pts, max(1.8, 5.0 * s), dark if k % 3 == 0 else hi)
            tapered(d, [(x2 + 3 * s, y2) for x2, y2 in pts],
                    max(1.2, 2.6 * s), mid)
    hm = Image.fromarray(
        (hair * 255).astype('uint8')).filter(ImageFilter.MaxFilter(5))
    oa = np.asarray(over).copy()
    oa[..., 3] = (oa[..., 3].astype(int)
                  * np.asarray(hm) // 255).astype('uint8')
    im.alpha_composite(Image.fromarray(oa))
    # 3) dobras fortes do casaco (14), recortadas ao tecido escuro
    a = np.asarray(im); hair, coat = masks(a)
    over = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(over)
    ys2, xs2 = np.where(coat)
    if len(xs2) > 200:
        for k in range(14):
            x = float(rng.uniform(np.percentile(xs2, 5), np.percentile(xs2, 82)))
            col = ys2[xs2 == int(x)] if (xs2 == int(x)).any() else ys2
            y = float(np.percentile(col, 12))
            ln = float(rng.uniform(42, 95)) * s
            pts = wavy((x, y), (dire[0] * 0.55, 1), ln, 6 * s, 1.8, droop=0.04)
            tapered(d, pts, max(1.6, 4.0 * s),
                    (74, 68, 92, 255) if k % 2 else (4, 3, 8, 255))
            tapered(d, [(x2 + 3 * s, y2) for x2, y2 in pts],
                    max(1.0, 1.8 * s), (118, 104, 148, 200))
    cm = Image.fromarray(
        (coat * 255).astype('uint8')).filter(ImageFilter.MaxFilter(3))
    oa = np.asarray(over).copy()
    oa[..., 3] = (oa[..., 3].astype(int)
                  * np.asarray(cm) // 255).astype('uint8')
    im.alpha_composite(Image.fromarray(oa))
    # protecao final: pixel de pele da base volta identico
    # (rosto/bigode/cavanhaque/maos em garra intocados, mesmo
    # onde dobra/mecha encostou na borda da mascara)
    base = np.asarray(Image.open(path).convert('RGBA'))
    r, g, b, al = [base[..., i].astype(int) for i in range(4)]
    pele = (al > 180) & (r > 110) & (r > g + 18) & (g > b + 8)
    pm = np.asarray(Image.fromarray(
        (pele * 255).astype('uint8')).filter(ImageFilter.MaxFilter(3))) > 0
    out = np.asarray(im).copy()
    out[pm & (base[..., 3] > 180)] = base[pm & (base[..., 3] > 180)]
    return Image.fromarray(out)


def gerar_pngs():
    for i, (novo, (base, dire, _f)) in enumerate(sorted(NOVOS.items())):
        assert not os.path.exists(f'{SPR}/{novo}.png'), novo
        im = edit_d(f'{SPR}/{base}.png', dire, seed=2100 + i * 11)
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
    out = f'{MOB}/tools/folha-contato-darkness-d-2026-12-21.png'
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
    ancora = '"d_virar25", "d_vitoria15", "d_vitoria25")'
    assert ancora in t
    t = t.replace(ancora,
                  '"d_virar25", "d_vitoria15", "d_vitoria25",\n'
                  '        // 2026-12-21 direcao D (escolha do Guigo):\n'
                  '        // especiais primeiro, contraste de movimento\n'
                  '        ' + lista + ')', 1)
    ancora2 = '"d_vitoria25" -> 1f'
    assert ancora2 in t
    linhas = '\n'.join(
        f'        "{n}" -> {NOVOS[n][2]}f' if NOVOS[n][2] != 1.0
        else f'        "{n}" -> 1f' for n in novos)
    t = t.replace(ancora2, ancora2 + '\n'
                  '        // 2026-12-21 direcao D: fator da pose-base\n'
                  + linhas, 1)
    return t


if __name__ == '__main__':
    os.makedirs(BAK, exist_ok=True)
    for origem, destino in ((KT, f'{BAK}/MainActivity.kt.antes'),
                            (f'{MOB}/tools/sprites-guigo.zip',
                             f'{BAK}/sprites-guigo.zip.antes')):
        if not os.path.exists(destino):
            shutil.copy2(origem, destino)
            print('backup', destino)
    gerar_pngs()
    folha_contato()
    t = open(KT, encoding='utf-8').read()
    t, feitos = ligar(t)
    t = preload_e_fator(t)
    open(KT, 'w', encoding='utf-8').write(t)
    for nome in sorted(feitos):
        print(nome, sorted(feitos[nome]))
    print('total subquadros religados:',
          sum(len(v) for v in feitos.values()))
