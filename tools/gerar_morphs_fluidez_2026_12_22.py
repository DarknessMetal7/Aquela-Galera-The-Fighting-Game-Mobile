#!/usr/bin/env python3
"""Aquela Galera - The Fighting Game / Mobile 0.168.0 (2026-12-22).

Guigo 19:39-19:41 + WhatsApp: animacoes pulavam pose a pose,
faltam quadros do meio, fluidez/suavidade em cada sprite e
fundamental; adicionar bastante quadros, nao travadas.

Metodo: quadros intermediarios DISTINTOS de verdade entre poses
consecutivas dos clips principais, por morph/warp com
correspondencia de silhueta (block-matching de fluxo optico +
warp dos dois lados, cabeca coerente de uma fonte so, sem
crossfade fantasma borrado e sem repetir pose). Intermediario
DERIVADO declarado -- nao e desenho a mao nem igual ao video.
Visual aprovado nao muda (rosto/roupa/proporcao do Darkness).

Insercao sem mudar frame data: ticks totais, dano e hitbox
identicos; ativo intacto (nenhum subquadro com hit muda de
pose). Idle/andar/correr viram ciclo ordenado base->morph->
base (ticks redistribuidos no mesmo total: idle 40, andar 30,
correr 18); nos outros clips principais/assinatura, o slot de
variante v15/v25 ou repetido entre duas poses-base vira o
morph das duas. So o nome da pose muda nos outros clips
(transformacoes/caixas por indice identicas ao backup).

Uso: python3 tools/gerar_morphs_fluidez_2026_12_22.py
(gera PNGs m_<a>_<b>.png quantizados e religa o MainActivity;
idempotente a partir do backup se rodado de novo -- ver MAIN)
"""
import os
import re
import sys
from multiprocessing import Pool

import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates, shift as ndshift

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPR = os.path.join(RAIZ, "app/src/main/assets/sprites")
KT = os.path.join(RAIZ, "app/src/main/java/br/com/darknessmetal7/"
                  "guigofighters/MainActivity.kt")
BAK = os.path.join(RAIZ, "tools/MainActivity-antes-fluidez-"
                   "dificuldade-fichas-2026-12-22.kt.bak")

PASTAS = ["guigo", "rodolpho", "nuscas", "alex", "piu", "mushi",
          "sombra", "joao", "jonathan", "rafael", "gil", "pv"]
DONO = {"Darkness": "guigo", "Batuta": "rodolpho",
        "Nuscas": "nuscas", "Alex": "alex", "Piu": "piu",
        "Mushi": "mushi", "Sombra": "sombra"}
SIG_NOVOS = {  # poseAssinaturaNovo: especial/especial2/taunt2
    "joao": ("js_placa", "js_upgrade", "js_diagnostico"),
    "jonathan": ("jc_abraco", "jc_turno", "jc_pisada"),
    "rafael": ("rn_fala", "rn_compasso", "rn_cutucada"),
    "gil": ("gm_ritmo", "gm_passo", "gm_subida"),
    "pv": ("pv_acelerado", "pv_marcha", "pv_corte")}
MAIN_BASES = {
    "idle", "andar", "correr", "pular", "soco", "chute",
    "especial", "agachar", "bloquear", "bloquearAgachado",
    "apanhar", "apanharAereo", "cair", "levantar", "dashFrente",
    "dashTras", "esquiva", "rolamento", "virar", "virarAgachado",
    "virarDefesa", "virarCorrida", "tonto", "taunt", "vitoria",
    "descer", "subir", "descerDefesa", "subirDefesa", "prePulo",
    "pouso", "pousoCorrida", "pousoAndar", "pousoAgachado",
    "freada", "max", "entrada", "recAerea", "andarInicio",
    "andarFim", "entrarGuarda", "sairGuarda", "sairGuardaPasso",
    "entrarGuardaAgachado", "sairGuardaAgachado", "corridaInicio",
    "corridaInicioParado"}
ASSINATURA = [("garra", "guigo"), ("teleporte", "guigo"),
              ("batuta", "rodolpho"), ("nuscas", "nuscas"),
              ("alex", "alex"), ("piu", "piu"), ("mushi", "mushi")]


# ---------- morph/warp ----------
def _norm(im, H=440):
    im = im.convert("RGBA")
    w = max(1, round(im.width * H / im.height))
    return im.resize((w, H), Image.LANCZOS)


def _canvas(im, W, H=440):
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.alpha_composite(im, ((W - im.width) // 2, H - im.height))
    return np.asarray(out).astype(np.float32)


def _flow(a, b):
    # block matching vetorizado: para cada deslocamento, mapa
    # de diferenca + soma por bloco via imagem integral
    H, W = a.shape[:2]

    def feat(x):
        al = x[..., 3:4] / 255.0
        f = np.concatenate([x[..., :3] * al, x[..., 3:4] * 2.0],
                           axis=2) / 2.0
        return np.asarray(Image.fromarray(
            np.clip(f, 0, 255).astype(np.uint8)).resize(
            (W // 2, H // 2), Image.BILINEAR)).astype(np.float32)

    fa, fb = feat(a), feat(b)
    h, w = fa.shape[:2]
    bs, step, R = 12, 8, 20
    ys = list(range(0, h - bs + 1, step))
    xs = list(range(0, w - bs + 1, step))
    if ys[-1] != h - bs: ys.append(h - bs)
    if xs[-1] != w - bs: xs.append(w - bs)
    pad = np.pad(fb, ((R, R), (R, R), (0, 0)))
    melhor = np.full((len(ys), len(xs)), 1e18, np.float32)
    fy = np.zeros((len(ys), len(xs)), np.float32)
    fx = np.zeros_like(fy)
    for dy in range(-R, R + 1, 2):
        for dx in range(-R, R + 1, 2):
            dif = np.abs(pad[R + dy:R + dy + h,
                             R + dx:R + dx + w] - fa).mean(axis=2)
            integral = np.pad(dif, ((1, 0), (1, 0))).cumsum(0).cumsum(1)
            soma = (integral[bs:, bs:] - integral[:-bs, bs:]
                    - integral[bs:, :-bs] + integral[:-bs, :-bs])
            bloco = soma[np.ix_(ys, xs)] / (bs * bs)
            ganha = bloco < melhor
            melhor = np.where(ganha, bloco, melhor)
            fy = np.where(ganha, dy * 2, fy)
            fx = np.where(ganha, dx * 2, fx)
    alfa_bloco = fa[..., 3]
    integral = np.pad(alfa_bloco, ((1, 0), (1, 0))).cumsum(0).cumsum(1)
    soma = (integral[bs:, bs:] - integral[:-bs, bs:]
            - integral[bs:, :-bs] + integral[:-bs, :-bs])
    conf = np.where(soma[np.ix_(ys, xs)] > 8,
                    1.0 / (1.0 + melhor / 12.0), 0).astype(np.float32)

    def smooth(v):
        num = gaussian_filter(v * conf, 1.6)
        den = gaussian_filter(conf, 1.6)
        return np.where(den > 1e-4, num / np.maximum(den, 1e-4), 0)

    def up(v):
        return np.asarray(Image.fromarray(
            v.astype(np.float32), mode="F").resize(
            (W, H), Image.BICUBIC)).astype(np.float32)

    return (gaussian_filter(up(smooth(fy)), 6),
            gaussian_filter(up(smooth(fx)), 6))


def _warp(img, fy, fx, t):
    H, W = img.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    sy, sx = yy - t * fy, xx - t * fx
    return np.stack([map_coordinates(img[..., c], [sy, sx],
                                     order=1, mode="constant",
                                     cval=0) for c in range(4)],
                    axis=2)


def _centro_topo(a):
    al = a[:int(a.shape[0] * 0.45), :, 3]
    ys, xs = np.mgrid[0:al.shape[0], 0:al.shape[1]]
    w = al.sum()
    return np.array([(ys * al).sum() / w, (xs * al).sum() / w])


def morph(pa, pb, t=0.5):
    ia, ib = _norm(Image.open(pa)), _norm(Image.open(pb))
    W = max(ia.width, ib.width) + 160
    a, b = _canvas(ia, W), _canvas(ib, W)
    d = np.clip(_centro_topo(b) - _centro_topo(a), -120, 120)
    b_al = np.stack([ndshift(b[..., c], (-d[0], -d[1]), order=1,
                             mode="constant") for c in range(4)],
                    axis=2)
    fab, fba = _flow(a, b_al), _flow(b_al, a)
    wa = _warp(a, fab[0], fab[1], t)
    wb = _warp(b_al, fba[0], fba[1], 1 - t)
    aa, ab = wa[..., 3:4] / 255.0, wb[..., 3:4] / 255.0
    # vencedor regional coerente (sem fantasma/crossfade)
    lr = gaussian_filter(np.log((aa[..., 0] + 0.02) /
                                (ab[..., 0] + 0.02)), 10)
    wgt = (1 / (1 + np.exp(-lr * 2.2)))[..., None]
    alpha = np.maximum(aa, ab)
    rgb = wa[..., :3] * wgt + wb[..., :3] * (1 - wgt)
    out = np.concatenate([rgb, alpha * 255], axis=2)
    # cabeca coerente de uma fonte so (rosto nunca duplo):
    # topo usa o warp de A, com transicao suave pra o mix
    H = out.shape[0]
    banda = np.clip((np.arange(H) - H * 0.26) / (H * 0.12),
                    0, 1)[:, None, None]
    out = wa * (1 - banda) + out * banda
    out[..., 3] = np.where(out[..., 3] < 28, 0,
                           np.maximum(out[..., 3],
                                      200 * (out[..., 3] > 90)))
    out = np.stack([ndshift(out[..., c], (t * d[0], t * d[1]),
                            order=1, mode="constant")
                    for c in range(4)], axis=2)
    wi = round(ia.width + (ib.width - ia.width) * t)
    x0 = (W - wi) // 2
    im = Image.fromarray(np.clip(out[:, x0:x0 + wi], 0, 255)
                         .astype(np.uint8))
    return im.quantize(colors=256, method=Image.FASTOCTREE)


def _gerar(tarefa):
    pasta, nome, pa, pb = tarefa
    destino = os.path.join(SPR, pasta, "skin1", nome + ".png")
    if os.path.exists(destino) and os.path.getsize(destino) > 2000:
        return destino
    morph(pa, pb).save(destino, optimize=True)
    return destino


# ---------- clips ----------
def parse_clips(src):
    """[(nome_var, nome_clip, ini, fim, [(pose,ticks,hit,ini,fim)])]
    ini/fim = span do listOf(...) no fonte."""
    out = []
    for m in re.finditer(r"val (CLIP_\w+) by lazy \{ ClipAnim\("
                         r"\"([^\"]+)\", listOf\(", src):
        ini = m.end(); prof, i = 1, ini
        while prof > 0:
            if src[i] == "(": prof += 1
            elif src[i] == ")": prof -= 1
            i += 1
        corpo = src[ini:i - 1]
        quadros = []
        for q in re.finditer(r'QuadroAnim\("([^"]+)",\s*(\d+)',
                             corpo):
            # span completo do QuadroAnim(...)
            prof, j = 0, q.start() + len("QuadroAnim")
            while True:
                if corpo[j] == "(": prof += 1
                elif corpo[j] == ")":
                    prof -= 1
                    if prof == 0: break
                j += 1
            seg = corpo[q.start():j + 1]
            quadros.append([q.group(1), int(q.group(2)),
                            "hit =" in seg, ini + q.start(),
                            ini + j + 1, seg])
        out.append([m.group(1), m.group(2), ini, i - 1, quadros])
    return out


def dono_clip(nome_clip):
    for suf, pasta in DONO.items():
        if nome_clip.endswith(suf) and \
                nome_clip[:-len(suf)] in MAIN_BASES:
            return nome_clip[:-len(suf)], pasta
    if nome_clip in MAIN_BASES:
        return nome_clip, None  # generico: todas as pastas
    for pre, pasta in ASSINATURA:
        if nome_clip.startswith(pre):
            return "assinatura", pasta
    return None, None


def existe(pasta, pose):
    return os.path.exists(os.path.join(SPR, pasta, "skin1",
                                       pose + ".png"))


def base_pose(pose, pasta):
    p = re.sub(r"v(15|25)$", "", pose)
    m = re.match(r"^([a-z])_(.+?)(15|25|35|45|55|65|75|85|95)$", p)
    if m:
        cand = f"{m.group(1)}_{m.group(2)}"
        if existe(pasta, cand):
            return cand
        if existe(pasta, m.group(2)):
            return m.group(2)
    if not existe(pasta, p) and re.match(r"^[a-z]_", p) and \
            existe(pasta, p[2:]):
        return p[2:]  # d_bloquear2/b_idle2 -> bloquear2/idle2
    return p


CRUZAMENTOS = {frozenset(x) for x in [
    ("idle2", "agachar2"), ("idle3", "agachar2"),
    ("idle2", "bloquear"), ("idle2", "bloquear3"),
    ("idle3", "bloquear3"), ("soco2", "idle2"),
    ("chute2", "idle2"), ("especial2", "idle2"),
    ("taunt2", "idle2"), ("taunt", "idle2"),
    ("vitoria2", "idle3"), ("vitoria", "idle3"),
    ("hit6", "idle2"), ("hit5", "tonto"), ("hit5", "tonto2"),
    ("cair6", "levantar"), ("cair5", "levantar"),
    ("levantar", "pular6"), ("levantar", "idle2"),
    ("esquiva3", "levantar"), ("esquiva4", "levantar"),
    ("esquiva3", "agachar2"), ("agachar2", "levantar"),
    ("dash", "idle2"), ("dash4", "idle3"), ("virar", "idle2"),
    ("virar2", "idle2"), ("pular6", "idle2"),
    ("pular5", "idle3"), ("pular3", "idle3"),
    ("dash", "correr"), ("esquiva", "idle2")]}


def par_sensato(a, b):
    """Morph so entre poses da mesma familia ou cruzamento
    explicito (agachar->correr etc. viraria monstro)."""
    if frozenset((a, b)) in CRUZAMENTOS:
        return True
    fam = lambda p: re.sub(r"\d+$", "", p)
    if fam(a) == fam(b):
        return True
    # pose de assinatura (d_garra, b_punho...) <-> guarda idle
    if ("_" in a) != ("_" in b):
        outro = b if "_" in a else a
        return outro in ("idle", "idle2", "idle3")
    return False


def main():
    src = open(BAK, encoding="utf-8").read()
    clips = parse_clips(src)
    # nome canonico do morph por par nao-ordenado
    morph_nome = {}

    def nome_morph(a, b):
        chave = frozenset((a, b))
        if chave not in morph_nome:
            morph_nome[chave] = f"m_{a}_{b}"
        return morph_nome[chave]

    tarefas = {}  # (pasta, nome) -> (pa, pb)
    trocas = []   # (ini_pose, fim_pose, novo_nome) no fonte
    reescritas = []  # (ini, fim, texto listOf novo)
    stats = {"clips": 0, "slots": 0}

    def pedir_morph(pastas, a, b):
        nome = nome_morph(a, b)
        for pasta in pastas:
            pa_pose, pb_pose = a, b
            if pasta in SIG_NOVOS:
                sig = SIG_NOVOS[pasta]
                mapa = {"especial": sig[0], "especial2": sig[1],
                        "taunt2": sig[2], "vitoria2": sig[2]}
                pa_pose = mapa.get(a, a); pb_pose = mapa.get(b, b)
            if existe(pasta, pa_pose) and existe(pasta, pb_pose):
                tarefas[(pasta, nome)] = (
                    os.path.join(SPR, pasta, "skin1",
                                 pa_pose + ".png"),
                    os.path.join(SPR, pasta, "skin1",
                                 pb_pose + ".png"))
        return nome

    for var, nome_clip, ini, fim, quadros in clips:
        base, pasta = dono_clip(nome_clip)
        if base is None:
            continue
        pastas = PASTAS if pasta is None else [pasta]
        pasta_ref = pasta or "guigo"
        stats["clips"] += 1
        if base in ("idle", "andar", "correr"):
            if base == "idle":
                padrao = ["idle", ("idle", "idle2"), "idle2",
                          ("idle2", "idle3"), "idle3",
                          ("idle2", "idle3"), "idle2",
                          ("idle", "idle2")]
                ticks = [7, 3, 7, 3, 7, 3, 7, 3]
            else:
                bases = [base] + [f"{base}{i}" for i in range(2, 7)]
                padrao, ticks = [], []
                for i, b in enumerate(bases):
                    padrao.append(b)
                    padrao.append((b, bases[(i + 1) % 6]))
                    ticks += [3, 2] if base == "andar" else [2, 1]
            linhas = []
            for k, item in enumerate(padrao):
                if isinstance(item, tuple):
                    pose = pedir_morph(pastas, item[0], item[1])
                else:
                    pose = item
                # transformacao/caixa amostradas do clip antigo
                # na mesma fracao do ciclo (ticks totais iguais)
                frac = sum(ticks[:k]) / sum(ticks)
                velho = quadros[min(len(quadros) - 1,
                                    int(frac * len(quadros)))]
                resto = re.sub(r'QuadroAnim\("[^"]+",\s*\d+',
                               f'QuadroAnim("{pose}", {ticks[k]}',
                               velho[5], count=1)
                linhas.append("    " + resto.replace("\n", " ")
                              .strip())
            reescritas.append((ini, fim,
                               "\n" + ",\n".join(linhas)))
            stats["slots"] += len(padrao)
            continue
        bases = [base_pose(q[0], pasta_ref) for q in quadros]
        for i, q in enumerate(quadros):
            if q[2]:  # ativo com hitbox: intacto
                continue
            pose = q[0]
            variante = pose != bases[i]
            repetido = (i > 0 and pose == quadros[i - 1][0]) or \
                (i + 1 < len(quadros) and
                 pose == quadros[i + 1][0])
            # tonto alternava tonto/tonto2 a cada tick: 1 em 4
            # vira o morph (extremos continuam aparecendo)
            tonto_alt = base == "tonto" and i % 4 == 3 and \
                pose in ("tonto", "tonto2")
            # ultimo hold da pose-base antes da transicao
            # (chute2 -> chute ativo): a base ja apareceu no
            # hold, o ultimo subquadro vira o morph
            borda_hold = i > 0 and bases[i - 1] == bases[i] and \
                i + 1 < len(bases) and bases[i + 1] != bases[i]
            if not (variante or repetido or tonto_alt
                    or borda_hold):
                continue
            # morph EXATAMENTE entre a pose deste slot e a
            # proxima pose-base (slot de variante/repetido na
            # borda da transicao): soco2v15 -> soco vira
            # morph(soco2, soco); variante no meio do hold
            # (soco2, soco2v15, soco2) fica como movimento
            # secundario, sem inventar transicao
            prev, prox = bases[i], (bases[i + 1]
                                    if i + 1 < len(bases)
                                    else None)
            if tonto_alt:
                prev, prox = "tonto", "tonto2"
            if not prev or not prox or prev == prox:
                continue
            if not par_sensato(prev, prox):
                continue
            if not all(existe(p, prev) and existe(p, prox)
                       for p in pastas if p not in SIG_NOVOS):
                continue
            nome = pedir_morph(pastas, prev, prox)
            # span so do nome da pose dentro do QuadroAnim
            trecho = src[q[3]:q[4]]
            m = re.search(r'QuadroAnim\("([^"]+)"', trecho)
            trocas.append((q[3] + m.start(1), q[3] + m.end(1),
                           nome))
            stats["slots"] += 1

    print(f"clips principais/assinatura: {stats['clips']}, "
          f"slots com morph/ciclo novo: {stats['slots']}, "
          f"pares unicos: {len(morph_nome)}, "
          f"PNGs a gerar: {len(tarefas)}")
    lista = [(p, n, pa, pb) for (p, n), (pa, pb)
             in sorted(tarefas.items())]
    with Pool(4) as pool:
        for k, destino in enumerate(
                pool.imap_unordered(_gerar, lista), 1):
            if k % 50 == 0 or k == len(lista):
                print(f"  morphs {k}/{len(lista)}")

    # fatorPose dos morphs = media dos fatores das poses-base
    ini_f = src.index("private fun fatorPose")
    trecho_f = src[ini_f:src.index("else -> 1f", ini_f)]
    fatores = {}
    for nomes, val in re.findall(
            r'((?:"[a-z0-9_]+",?\s*)+)->\s*([\d.]+)f', trecho_f):
        for n in re.findall(r'"([a-z0-9_]+)"', nomes):
            fatores[n] = float(val)
    linhas_f = []
    for chave, nome in sorted(morph_nome.items(),
                              key=lambda kv: kv[1]):
        a, b = sorted(chave)
        f = (fatores.get(a, 1.0) + fatores.get(b, 1.0)) / 2
        linhas_f.append(f'        "{nome}" -> {f:.3f}f')
    bloco_f = ("        // 0.168.0 morphs de fluidez: fator =\n"
               "        // media das poses-base (altura nao salta)\n"
               + "\n".join(linhas_f) + "\n")

    # aplica trocas de tras pra frente (spans do backup)
    novo = src
    edicoes = [(i, f, n) for i, f, n in trocas] + reescritas
    pos_else = src.index("else -> 1f", ini_f)
    edicoes.append((pos_else, pos_else, bloco_f))
    for i, f, texto in sorted(edicoes, key=lambda e: -e[0]):
        novo = novo[:i] + texto + novo[f:]
    open(KT, "w", encoding="utf-8").write(novo)
    print("MainActivity religado:", len(trocas), "slots,",
          len(reescritas), "ciclos reescritos,",
          len(linhas_f), "fatores")


if __name__ == "__main__":
    main()
