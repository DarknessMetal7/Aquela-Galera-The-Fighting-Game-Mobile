#!/usr/bin/env python3
"""Aquela Galera - The Fighting Game / Mobile 0.177.0 (2026-12-23).

Mushi (so ele, so Mobile), mesmo metodo honesto das rodadas
Darkness 0.172.0, Batuta 0.173.0, Nuscas 0.174.0, Alex
0.175.0 e Piu 0.176.0: intermediarios DERIVADOS declarados
(morph/composite/warp das poses aprovadas dele -- folha E:
camiseta vermelha, cargo cinza -- + variantes m_*v15/v25 e
v15/v25 ja existentes na pasta dele. NAO e desenho a mao
quadro a quadro, NAO e igual ao video, NAO declara pronto,
sem subir/sem CI/sem link):

Auditoria antes (57 clips dele, 806 slots, 880 ticks,
soma de distintas por clip 483, 0 repeticao consecutiva;
jogo 455 clips): emendas de loop repetidas no agachar,
esquiva, virar defesa/agachado, dash tras e virar. Piores:
tonto 6/36, vitoria 8/26, chute judo 6/18, entrada 8/22,
postura recuo 6/16, rasteira/empurrao 7/18, chute aereo
8/18, taunt/MAX 10/22, palma/contra/avanco/judo longe
8/16, cair 13/26, rolamento 12/24, bloquear(-agachado)
7/13, idle 5/8, pre-pulo 3/5, virar defesa 4/8.
Andar/correr 12/12 e pular 16/16 ja distintos. Faltavam
andar pra tras em guarda, impacto na guarda (pe/agachado)
e derrota. Especial (ataque 3, Projecao) tinha clip
proprio mas sequencia IDENTICA a do ataque 5 (Queda
Pesada); palma judo = palma baixa e virar corrida =
corrida inicio tambem identicos (diferenciados).
Fantasmas pre-existentes: m_esquiva2_esquiva3 (bola
fantasma) na esquiva/rolamento, m_tonto_tonto2 e
m_hit5_tonto no tonto -- saem; tonto ganha warp de
fonte unica.

- CLIP_ANDAR_TRAS_MUSHI (12/30, espelho do andar):
  recuar defendendo, tronco/guarda do bloquear2 +
  pernas do passo, fase decrescente. Caixa le o
  bloquear antigo.
- CLIP_IMPACTO_GUARDA_MUSHI/_AGACHADO (13/13 cada,
  espelho dos bloquear, 13 poses distintas).
- CLIP_DERROTA_MUSHI (26/36, espelho do cair).
- Meios distintos nos piores clips (startup/
  recuperacao dos golpes -- ativo intacto --, tonto,
  vitoria, taunt/entrada/MAX, cair, levantar, esquiva/
  rolamento, idle, dash, pre-pulo, pousos, virar,
  entrar/sair guarda, corrida inicio) e emendas do
  agachar/esquiva corrigidas.

Nenhum tick/hitbox/hurt/dx de slot existente muda: so
o NOME da pose muda por indice; nos novos, ticks/args
espelham o clip-base por indice. fatorPose u_m_* =
interpolacao das fontes; u_m_* entram no preload.

Defeito-irmao achado: o clip_texto herdado das
rodadas anteriores fechava o clip com um ")"
extra nos 4 clips (andar-tras/impacto/derrota
de Darkness/Batuta/Nuscas/Alex/Piu -- sintaxe
invalida); esta rodada gera o fechamento
correto. Correcao posterior em 2026-12-23 (sem
mudar versao/ticks/poses/args): os 20
fechamentos dos cinco foram corrigidos no
MainActivity. Varredura completa dos 459 clips
achou ainda 2 do mesmo padrao fora daquele
escopo (CLIP_GARRA_ESPECIAL_DARKNESS e
CLIP_BATUTA_PUNHO_ESPECIAL), corrigidos na
sequencia em 2026-12-23: os 22 fechamentos
com ")" extra foram corrigidos no total
(20 dos cinco + esses 2), sem mudar versao/
ticks/poses/args.
Conferencia visual dos 81 PNGs novos: andar-tras
refeitos (mancha fantasma no quadril herdada do fade
do tronco; corte do tronco mais alto) e u_m_correr03
refeito (pe cortado na borda no morph t=0.50).

Uso: python3 tools/gerar_mushi_0.177.0_2026_12_23.py
(idempotente: religa o MainActivity a partir do backup
0.176.0; PNG u_m_* ja gerados nao sao regerados)
"""
import importlib.util
import os
import re
from multiprocessing import Pool

import numpy as np
from PIL import Image
from scipy import ndimage

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)                     # mobile/
KT = os.path.join(RAIZ, "app/src/main/java/br/com/"
                  "darknessmetal7/guigofighters/MainActivity.kt")
BAK = os.path.join(AQUI, "MainActivity-antes-0.177.0-"
                   "mushi-2026-12-23.kt.bak")
GRADLE = os.path.join(RAIZ, "app/build.gradle.kts")
SKIN = os.path.join(RAIZ, "app/src/main/assets/sprites/mushi/skin1")

spec = importlib.util.spec_from_file_location(
    "morphs", os.path.join(AQUI, "gerar_morphs_fluidez_2026_12_22.py"))
morphs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(morphs)


def caminho(nome):
    return os.path.join(SKIN, nome + ".png")


ANDAR_SEQ = ["andar", "m_andar_andar2", "andar2",
             "m_andar2_andar3", "andar3", "m_andar3_andar4",
             "andar4", "m_andar4_andar5", "andar5",
             "m_andar5_andar6", "andar6", "m_andar6_andar"]

# nome -> (fonteA, fonteB, t) morph declarado
MORPHS = {
    "u_m_imp01": ("bloquear", "m_bloquearv15", 0.50),
    "u_m_imp02": ("bloquear2", "m_bloquear2v15", 0.50),
    "u_m_impag01": ("agachar3", "m_agachar3v15", 0.50),
    "u_m_impag02": ("agachar", "m_agacharv15", 0.35),  # t diferente do u_m_agachar03
    "u_m_derrota01": ("cair2", "m_cair2v15", 0.35),
    "u_m_derrota02": ("cair4", "m_cair4v15", 0.50),
    "u_m_derrota03": ("cair", "m_cairv15", 0.35),
    "u_m_derrota04": ("cair", "cairv15", 0.50),
    "u_m_derrota05": ("m_cairv15", "cairv15", 0.50),
    "u_m_derrota06": ("cairv15", "cair", 0.80),
    "u_m_derrota07": ("cair", "cairv25", 0.50),
    "u_m_especial01": ("idle2", "m_idle2v15", 0.50),
    "u_m_queda01": ("idle2", "m_idle2v25", 0.50),
    "u_m_idle3_01": ("idle3", "m_idle3v15", 0.50),
    "u_m_idle3_02": ("idle3", "m_idle3v25", 0.50),
    "u_m_idle01": ("idle", "m_idlev15", 0.50),
    "u_m_idle02": ("idle", "m_idlev25", 0.50),
    "u_m_aereo01": ("pular2", "m_pular2v15", 0.50),
    "u_m_aereo02": ("pular2", "m_pular2v25", 0.50),
    "u_m_pular6_01": ("pular6", "m_pular6v15", 0.50),
    "u_m_chute01": ("chute2", "m_chute2v15", 0.50),
    "u_m_chute02": ("chute2", "m_chute2v25", 0.50),
    "u_m_rasteira01": ("agachar2", "agachar3", 0.50),
    "u_m_rasteira02": ("agachar3", "m_agachar3v15", 0.65),  # t diferente do u_m_agachar02
    "u_m_empurrao01": ("correr2", "m_correr2v15", 0.50),
    "u_m_empurrao02": ("correr2", "m_correr2v25", 0.50),
    "u_m_contra01": ("bloquear2", "m_bloquear2v15", 0.35),
    "u_m_contra02": ("bloquear2", "m_bloquear2v25", 0.50),
    "u_m_avanco01": ("correr3", "m_correr3v15", 0.50),
    "u_m_avanco02": ("correr3", "m_correr3v25", 0.50),
    "u_m_judo01": ("m_judo", "m_judov15", 0.50),
    "u_m_judo02": ("m_judo", "m_judov25", 0.50),
    "u_m_agarra01": ("m_agarra", "m_agarrav15", 0.50),
    "u_m_agarra02": ("m_agarra", "m_agarrav25", 0.50),
    "u_m_agachar01": ("agachar2", "m_agachar2v15", 0.50),
    "u_m_agachar02": ("agachar3", "m_agachar3v15", 0.35),
    "u_m_agachar03": ("agachar", "m_agacharv15", 0.50),
    "u_m_cair01": ("hit4", "m_hit4v15", 0.50),
    "u_m_cair02": ("cair3", "m_cair3v15", 0.50),
    "u_m_levantar01": ("cair5", "m_cair5v15", 0.50),
    "u_m_levantar03": ("cair6", "m_cair6v15", 0.50),
    "u_m_levantar04": ("levantar", "m_levantarv25", 0.50),
    "u_m_levantar05": ("levantar", "m_levantarv15", 0.50),
    "u_m_esquiva01": ("esquiva2", "m_esquiva2v15", 0.50),
    "u_m_recaerea01": ("pular4", "m_pular4v15", 0.50),
    "u_m_dash01": ("dash3", "m_dash3v15", 0.50),
    "u_m_dash03": ("dash4", "m_dash4v15", 0.50),
    "u_m_dash04": ("dash2", "m_dash2v15", 0.50),
    "u_m_correr01": ("correr6", "correr", 0.50),
    "u_m_correr02": ("correr3", "correr4", 0.50),
    "u_m_correr03": ("correr4", "correr5", 0.35),  # refeito: pe cortado no t=0.50
    "u_m_pouso01": ("pular5", "m_pular5v15", 0.50),
    "u_m_virardef01": ("bloquear2", "bloquear3", 0.50),
    "u_m_apanha01": ("hit", "m_hitv15", 0.50),
    "u_m_apanha03": ("hit6", "m_hit6v15", 0.50),
}

# nome -> (fonte, graus) warp de fonte unica declarado
WARPS = {
    "u_m_tonto01": ("tonto", 1.2),
    "u_m_tonto02": ("tonto2", -1.2),
    "u_m_tonto03": ("tonto", 2.0),
    "u_m_tonto04": ("tonto2", -2.0),
    "u_m_tonto05": ("tonto", 0.7),
    "u_m_tonto06": ("tonto2", -0.7),
    "u_m_tonto07": ("tonto", 1.6),
    "u_m_tonto08": ("tonto2", -1.6),
    "u_m_tonto09": ("hit5", 1.0),
    "u_m_tonto10": ("hit5", -1.0),
    "u_m_agachar_emenda": ("agachar2", 0.8),
    "u_m_virar01": ("virar2", 1.0),
    "u_m_virardef02": ("bloquear3", 1.0),
    "u_m_virardef03": ("bloquear3", -1.0),
}


def _fatores_backup():
    src = open(BAK, encoding="utf-8").read()
    i = src.index("private fun fatorPose")
    trecho = src[i:src.index("else -> 1f", i)]
    return {m.group(1): float(m.group(2)) for m in
            re.finditer(r'"([^"]+)"\s*->\s*([\d.]+)f', trecho)}


_FB = _fatores_backup()
FATORES = {nome: round((1 - t) * _FB.get(a, 1.0) +
                       t * _FB.get(b, 1.0), 3)
           for nome, (a, b, t) in MORPHS.items()}
for _nome, (_fonte, _graus) in WARPS.items():
    FATORES[_nome] = round(_FB.get(_fonte, 1.0), 3)
for _i in range(12):
    FATORES[f"u_m_andartras{_i + 1:02d}"] = round(
        _FB.get("bloquear2", 1.0), 3)


def _norm(nome, altura=440):
    im = Image.open(caminho(nome)).convert("RGBA")
    w = max(1, round(im.width * altura / im.height))
    return im.resize((w, altura), Image.LANCZOS)


def andar_tras(pose_passo):
    """Composite declarado: tronco/guarda do bloquear2
    + pernas do passo do andar, sem bracos soltos do
    andar e sem pernas paradas do bloquear."""
    pernas, tronco = _norm(pose_passo), _norm("bloquear2")
    largura = max(pernas.width, tronco.width) + 40
    tela_p = Image.new("RGBA", (largura, 440), (0, 0, 0, 0))
    tela_p.alpha_composite(pernas, ((largura - pernas.width) // 2, 0))
    tela_t = Image.new("RGBA", (largura, 440), (0, 0, 0, 0))
    tela_t.alpha_composite(tronco, ((largura - tronco.width) // 2, 0))
    a = np.asarray(tela_p).astype(np.float32)
    u = np.asarray(tela_t).astype(np.float32)
    yy, xx = np.mgrid[0:440, 0:largura]
    mascara = np.ones((440, largura), np.float32)
    mascara[yy < 240] = 0  # refacao: sem resto da camiseta do andar
    pele = (a[..., 0] > 105) & (a[..., 0] > a[..., 2] + 28)
    lateral = (yy >= 220) & (yy < 305) & \
        (np.abs(xx - largura / 2) > 80)
    mascara[lateral & ndimage.binary_dilation(pele, iterations=3)] = 0
    mascara *= np.clip((yy - 240) / 20, 0, 1)
    a[..., 3] *= mascara
    sombra = (yy > 235) & (u[..., :3].max(axis=2) < 70)
    u[..., 3] = np.where(sombra, 0, u[..., 3])
    u[..., 3] *= np.clip((262 - yy) / 34, 0, 1)  # 0.177.0 refacao: sem mancha fantasma no quadril
    ua, aa = u[..., 3:4] / 255, a[..., 3:4] / 255
    saida = np.zeros_like(a)
    saida[..., :3] = (u[..., :3] * ua +
                      a[..., :3] * aa * (1 - ua)) / np.maximum(
                          ua + aa * (1 - ua), 1e-6)
    saida[..., 3] = np.maximum(u[..., 3], a[..., 3])
    cinza = (saida[..., :3].max(axis=2) < 42) & \
        (saida[..., :3].max(axis=2) -
         saida[..., :3].min(axis=2) < 9) & (yy > 240)
    saida[..., 3] = np.where(cinza, 0, saida[..., 3])
    rotulos, n = ndimage.label(saida[..., 3] > 60)
    if n > 1:
        tamanhos = ndimage.sum(np.ones_like(rotulos), rotulos,
                               range(1, n + 1))
        maior = 1 + int(np.argmax(tamanhos))
        for i, tam in enumerate(tamanhos, 1):
            if i != maior and tam < 420:
                saida[rotulos == i, 3] = 0
    im = Image.fromarray(np.clip(saida, 0, 255).astype(np.uint8))
    return im.quantize(colors=256, method=Image.FASTOCTREE)


def warp(fonte, graus):
    im = Image.open(caminho(fonte)).convert("RGBA")
    return im.rotate(graus, resample=Image.BICUBIC,
                     center=(im.width / 2, im.height - 8))


def _gerar(tarefa):
    nome, tipo, dados = tarefa
    destino = caminho(nome)
    if os.path.exists(destino) and os.path.getsize(destino) > 2000:
        return nome
    if tipo == "morph":
        a, b, t = dados
        if t < 0.5:
            im = morphs.morph(caminho(a), caminho(b), t)
        else:
            im = morphs.morph(caminho(b), caminho(a), 1 - t)
    elif tipo == "warp":
        im = warp(*dados)
    else:
        im = andar_tras(dados)
    im.convert("RGBA").save(destino, optimize=True)
    return nome


def otimizar(nome):
    caminho_png = caminho(nome)
    im = Image.open(caminho_png).convert("RGBA")
    fator = FATORES[nome]
    alvo = 440 if fator >= 0.9 else max(200, round(440 * fator * 1.15))
    mudou = False
    if im.height > alvo + 2:
        im = im.resize((max(1, round(im.width * alvo / im.height)),
                        alvo), Image.LANCZOS)
        mudou = True
    if im.width > 620:
        im = im.resize((620, max(1, round(
            im.height * 620 / im.width))), Image.LANCZOS)
        mudou = True
    caixa = im.getbbox()
    if caixa:
        centro = im.width / 2
        metade = max(centro - caixa[0], caixa[2] - centro) + 6
        nova_largura = int(min(im.width, 2 * metade))
        if nova_largura < im.width - 16:
            x0 = int(centro - nova_largura / 2)
            im = im.crop((x0, 0, x0 + nova_largura, im.height))
            mudou = True
    if mudou:
        im.save(caminho_png, optimize=True)
        print("otimizado", nome, im.size)


def gerar_sprites():
    for nome, (a, b, _t) in MORPHS.items():
        assert os.path.exists(caminho(a)), (nome, a)
        assert os.path.exists(caminho(b)), (nome, b)
    tarefas = [(nome, "morph", dados)
               for nome, dados in MORPHS.items()]
    tarefas += [(nome, "warp", dados)
                for nome, dados in WARPS.items()]
    tarefas += [(f"u_m_andartras{i + 1:02d}", "composite", pose)
                for i, pose in enumerate(ANDAR_SEQ)]
    with Pool(4) as pool:
        for nome in pool.imap_unordered(_gerar, tarefas):
            print("sprite", nome)
    for nome, _, _ in tarefas:
        otimizar(nome)
    return [t[0] for t in tarefas]


def parse_clips(src):
    out = {}
    for m in re.finditer(r'val (CLIP_\w+) by lazy \{ '
                         r'ClipAnim\("([^"]+)",\s*listOf\(', src):
        i, nivel, j = m.end(), 1, m.end()
        while j < len(src) and nivel:
            nivel += (src[j] == "(") - (src[j] == ")")
            j += 1
        corpo = src[i:j - 1]
        quadros = []
        for q in re.finditer(r'QuadroAnim\("([^"]+)",\s*(\d+)'
                             r'((?:[^()]|\([^()]*\))*)\)', corpo):
            quadros.append((q.group(1), int(q.group(2)),
                            q.group(3), i + q.start(), i + q.end()))
        out[m.group(1)] = (m.group(2), i, j - 1, quadros)
    return out


def texto_quadro(quadro, pose_nova=None):
    pose, ticks, args = quadro[0], quadro[1], quadro[2]
    return f'QuadroAnim("{pose_nova or pose}", {ticks}{args})'


def clip_texto(var, nome, quadros_texto, loop, comentario):
    linhas = [comentario,
              f'val {var} by lazy {{ ClipAnim("{nome}", listOf(']
    for i, q in enumerate(quadros_texto):
        # fechamentos corrigidos (metodo herdado punha ) extra)
        fim = "), loop = false) }" if (i == len(quadros_texto) - 1
                                        and not loop) else \
            ")) }" if i == len(quadros_texto) - 1 else ","
        linhas.append("    " + q + fim)
    return "\n".join(linhas) + "\n"


IMPACTO = ["bloquear", "u_m_imp01", "m_bloquearv25",
           "m_bloquear_bloquear3", "bloquear3", "bloquearv15",
           "m_bloquear2_bloquear3", "bloquear2", "u_m_imp02",
           "m_bloquear2v25", "bloquear2v15", "u_m_contra02",
           "bloquear2v25"]
IMPACTO_AG = ["agachar3", "u_m_impag01", "m_agachar3v25",
              "agachar3v15", "agachar3v25",
              "m_agachar_agachar3", "agachar", "u_m_impag02",
              "m_agacharv25", "m_agachar2_agachar",
              "agachar2", "u_m_agachar01", "m_agachar2v25"]
DERROTA_TROCAS = {7: "u_m_derrota01", 11: "u_m_derrota02",
                  15: "cairv15", 16: "cairv25",
                  17: "u_m_derrota03", 19: "u_m_derrota04",
                  20: "m_cairv25", 21: "u_m_derrota05",
                  23: "u_m_derrota06", 24: "u_m_derrota07"}

TROCAS = {
    # especial (ataque 3, Projecao) = ataque 5 (Queda
    # Pesada): diferenciar startup/recuperacao dos dois
    "CLIP_MUSHI_PROJECAO": {1: "u_m_especial01",
                            2: "idle2v15", 3: "m_idle2v25",
                            4: "idle2v25",
                            11: "u_m_idle3_01",
                            12: "m_idle3v25",
                            13: "idle3v15"},
    "CLIP_MUSHI_QUEDA_PESADA": {1: "u_m_queda01",
                                2: "m_idle2v25",
                                3: "idle2v25",
                                4: "u_m_especial01",
                                11: "idle3v25",
                                12: "u_m_idle3_02",
                                13: "m_idle3v25",
                                15: "idlev25"},
    # palma judo = palma baixa: diferenciar
    "CLIP_MUSHI_PALMA_JUDO": {1: "u_m_especial01",
                              2: "idle2v15",
                              3: "m_idle2v25",
                              4: "idle2v25",
                              11: "u_m_idle3_01",
                              12: "m_idle3v25",
                              13: "idle3v25"},
    "CLIP_MUSHI_PALMA_BAIXA": {1: "idle2v25",
                               2: "u_m_queda01",
                               3: "idle2v15",
                               4: "m_idle2v25",
                               11: "idle3v15",
                               12: "u_m_idle3_02",
                               13: "m_idle3v25"},
    "CLIP_MUSHI_PALMA_AEREA": {3: "u_m_aereo01",
                               4: "m_pular2v25",
                               5: "pular2v15",
                               11: "u_m_aereo02",
                               12: "m_pular6v15",
                               14: "pular2v25",
                               15: "m_pular2v25"},
    "CLIP_MUSHI_CHUTE_JUDO": {1: "u_m_chute01",
                              2: "chute2v15",
                              3: "m_chute2v25",
                              4: "chute2v25",
                              5: "u_m_chute02",
                              12: "chute2v25",
                              13: "u_m_chute02",
                              14: "m_chute2v25",
                              15: "chute2v15",
                              16: "u_m_chute01",
                              17: "m_idlev15"},
    "CLIP_MUSHI_RASTEIRA_JUDO": {1: "u_m_rasteira01",
                                 2: "m_agachar3v15",
                                 3: "u_m_rasteira02",
                                 4: "agachar2v15",
                                 5: "m_agachar2v25",
                                 6: "agachar2v25",
                                 12: "u_m_rasteira01",
                                 13: "agachar3v15",
                                 14: "m_agachar3v25",
                                 15: "agachar3v25",
                                 16: "m_agachar2v25",
                                 17: "idlev15"},
    "CLIP_MUSHI_CHUTE_AEREO": {3: "m_pular2v25",
                               4: "pular2v15",
                               5: "u_m_aereo01",
                               6: "pular2v25",
                               12: "u_m_aereo02",
                               13: "u_m_pular6_01",
                               14: "m_pular6v25",
                               15: "u_m_aereo01",
                               16: "pular2v25",
                               17: "m_pular2v25"},
    "CLIP_MUSHI_EMPURRAO_CD": {1: "u_m_empurrao01",
                               2: "m_correr2v25",
                               3: "u_m_empurrao02",
                               4: "m_correr2v15",
                               5: "u_m_empurrao01",
                               6: "m_correr2v25",
                               12: "u_m_chute01",
                               13: "m_chute2v25",
                               14: "chute2v15",
                               15: "u_m_chute02",
                               16: "chute2v25",
                               17: "idlev25"},
    "CLIP_MUSHI_CONTRA_ATAQUE": {1: "u_m_contra01",
                                 2: "bloquear2v15",
                                 3: "m_bloquear2v25",
                                 4: "bloquear2v25",
                                 5: "u_m_contra02",
                                 11: "u_m_idle3_01",
                                 12: "m_idle3v25",
                                 13: "idle3v15"},
    "CLIP_MUSHI_AVANCO_AGARRAO": {1: "u_m_avanco01",
                                  2: "m_correr3v25",
                                  3: "u_m_avanco02",
                                  4: "m_correr3v15",
                                  5: "u_m_avanco01",
                                  11: "idle3v25",
                                  12: "u_m_idle3_02",
                                  13: "m_idle3v25"},
    "CLIP_MUSHI_POSTURA_RECUO": {1: "u_m_contra01",
                                 2: "bloquear2v15",
                                 3: "m_bloquear2v25",
                                 4: "bloquear2v25",
                                 5: "u_m_contra02",
                                 11: "u_m_judo01",
                                 12: "m_judov25",
                                 13: "u_m_judo02",
                                 15: "m_idlev15"},
    "CLIP_MUSHI_JUDO_LONGE": {1: "u_m_judo01",
                              2: "m_judov25",
                              3: "u_m_judo02",
                              4: "m_judov15",
                              5: "u_m_judo01",
                              11: "u_m_idle3_01",
                              12: "idle3v25",
                              13: "m_idle3v25"},
    "CLIP_ENTRADA_MUSHI": {1: "u_m_idle3_01",
                           2: "idle3v15", 3: "m_idle3v25",
                           4: "idle3v25", 5: "u_m_idle3_02",
                           8: "u_m_judo01", 9: "m_judov25",
                           10: "u_m_judo02",
                           11: "u_m_judo01",
                           12: "m_judov15",
                           14: "m_idle3v15",
                           16: "u_m_idle01",
                           17: "m_idlev25", 18: "idlev15",
                           19: "u_m_idle02", 20: "idlev25",
                           21: "u_m_idle01"},
    "CLIP_TAUNT_MUSHI": {1: "u_m_especial01",
                         2: "idle2v25", 4: "u_m_judo01",
                         5: "m_judov25", 6: "u_m_judo02",
                         7: "u_m_judo01", 8: "m_judov15",
                         9: "u_m_judo02", 10: "m_judov25",
                         11: "u_m_judo01", 12: "m_judov15",
                         13: "u_m_judo02", 14: "m_judov25",
                         15: "u_m_judo01", 16: "m_judov15",
                         18: "u_m_idle3_01",
                         20: "u_m_idle01", 21: "m_idlev25"},
    "CLIP_VITORIA_MUSHI": {0: "u_m_judo01", 1: "m_judov25",
                           2: "u_m_judo02", 3: "m_judov15",
                           4: "u_m_judo01", 5: "m_judov25",
                           6: "u_m_judo02", 7: "m_judov15",
                           8: "u_m_judo01", 9: "m_judov25",
                           11: "u_m_idle3_01",
                           12: "m_idle3v25",
                           13: "idle3v15",
                           14: "u_m_idle3_02",
                           15: "idle3v25",
                           17: "u_m_judo02",
                           18: "m_judov15",
                           19: "u_m_judo01",
                           20: "m_judov25",
                           21: "u_m_judo02",
                           22: "m_judov15",
                           24: "u_m_idle01",
                           25: "m_idlev25"},
    "CLIP_MAX_MUSHI": {1: "u_m_especial01", 2: "idle2v15",
                       3: "m_idle2v25", 4: "idle2v25",
                       6: "u_m_judo01", 7: "m_judov25",
                       8: "u_m_judo02", 9: "u_m_judo01",
                       10: "m_judov15", 11: "u_m_judo02",
                       12: "u_m_agarra01",
                       13: "m_agarrav25",
                       14: "u_m_agarra02",
                       15: "m_agarrav15",
                       17: "u_m_idle01", 18: "m_idlev25",
                       19: "idlev15", 20: "u_m_idle02",
                       21: "idlev25"},
    "CLIP_IDLE_MUSHI": {5: "u_m_idle3_01", 6: "idle2v15",
                        7: "u_m_idle02"},
    "CLIP_AGACHAR_MUSHI": {1: "u_m_agachar01",
                           2: "agachar2v15",
                           7: "u_m_agachar02",
                           10: "u_m_agachar03",
                           12: "m_agachar2v25",
                           13: "agachar2v25",
                           14: "u_m_agachar_emenda"},
    "CLIP_BLOQUEAR_MUSHI": {3: "u_m_imp01",
                            4: "m_bloquearv25",
                            5: "bloquearv15",
                            6: "bloquearv25",
                            9: "u_m_contra01",
                            10: "m_bloquear2v25",
                            11: "bloquear2v15",
                            12: "bloquear2v25"},
    "CLIP_BLOQUEAR_AGACHADO_MUSHI": {1: "u_m_agachar02",
                                    2: "agachar3v15",
                                    3: "m_agachar3v25",
                                    4: "agachar3v25",
                                    5: "u_m_rasteira02",
                                    7: "u_m_agachar03",
                                    9: "u_m_agachar01",
                                    10: "m_agachar2v25",
                                    11: "agachar2v15",
                                    12: "agachar2v25"},
    "CLIP_CAIR_MUSHI": {1: "u_m_cair01", 3: "u_m_cair02",
                        5: "u_m_derrota01",
                        6: "m_cair2v25", 7: "cair2v15",
                        9: "u_m_derrota02",
                        10: "m_cair4v25", 11: "cair4v15",
                        14: "u_m_derrota03",
                        15: "m_cairv25", 16: "cairv15",
                        17: "u_m_derrota07", 18: "cairv25",
                        19: "u_m_derrota04",
                        20: "m_cairv15",
                        21: "u_m_derrota05",
                        22: "u_m_derrota06",
                        23: "u_m_derrota07",
                        24: "u_m_derrota03"},
    "CLIP_LEVANTAR_MUSHI": {1: "u_m_levantar01",
                            2: "m_cair5v25", 3: "cair5v15",
                            4: "cair5v25",
                            7: "u_m_levantar03",
                            8: "m_cair6v25",
                            10: "u_m_levantar04",
                            11: "levantarv15",
                            12: "m_levantarv15",
                            13: "levantarv25",
                            14: "u_m_levantar05",
                            16: "u_m_pular6_01",
                            17: "m_pular6v25",
                            19: "idle2v15"},
    # tonto: m_tonto_tonto2/m_hit5_tonto saem; warp
    # de fonte unica u_m_tonto*
    "CLIP_TONTO_MUSHI": {2: "u_m_tonto05", 3: "u_m_tonto01",
                         6: "u_m_tonto03", 7: "u_m_tonto02",
                         10: "u_m_tonto07",
                         11: "u_m_tonto04",
                         13: "u_m_tonto09", 14: "m_hit5v25",
                         15: "hit5v15", 16: "u_m_tonto10",
                         17: "u_m_tonto06",
                         19: "u_m_tonto08",
                         22: "u_m_tonto05",
                         23: "u_m_tonto01",
                         26: "u_m_tonto03",
                         27: "u_m_tonto02",
                         30: "u_m_tonto07",
                         31: "u_m_tonto04",
                         34: "u_m_tonto05",
                         35: "u_m_tonto08"},
    # fantasma pre-existente fora
    "CLIP_ROLAMENTO_MUSHI": {2: "u_m_esquiva01",
                             3: "m_esquiva2v25",
                             7: "agachar2v15",
                             11: "levantarv15",
                             13: "u_m_levantar05",
                             17: "m_agachar2v25",
                             21: "m_levantarv25",
                             23: "levantarv25"},
    "CLIP_ESQUIVA_MUSHI": {4: "u_m_esquiva01",
                           8: "u_m_agachar01",
                           11: "levantarv15",
                           13: "u_m_levantar05",
                           17: "agachar2v15",
                           21: "m_levantarv25",
                           25: "u_m_especial01",
                           26: "idle2v25"},
    "CLIP_REC_AEREA_MUSHI": {1: "u_m_cair01",
                             5: "u_m_agachar01",
                             7: "agachar2v25",
                             9: "u_m_recaerea01",
                             10: "m_pular4v25",
                             13: "u_m_pular6_01",
                             14: "m_pular6v25",
                             15: "pular6v15",
                             16: "pular6v25",
                             17: "u_m_pular6_01"},
    "CLIP_DASH_TRAS_MUSHI": {4: "u_m_dash01",
                            6: "m_esquiva4v25",
                            7: "m_dash3v25",
                            9: "u_m_dash03",
                            10: "agachar2v15",
                            11: "idle2v25"},
    "CLIP_DASH_FRENTE_MUSHI": {3: "u_m_dash04",
                              4: "m_dash2v25",
                              8: "m_correr2v25",
                              9: "m_correr3v15"},
    "CLIP_VIRAR_MUSHI": {4: "m_virar2v25",
                         5: "u_m_virar01", 7: "idle2v25"},
    "CLIP_VIRAR_AGACHADO_MUSHI": {2: "agachar3v25",
                                 4: "agachar2v15",
                                 5: "m_agachar3v15",
                                 7: "agacharv15"},
    "CLIP_VIRAR_DEFESA_MUSHI": {3: "u_m_virardef01",
                               4: "u_m_virardef02",
                               5: "m_bloquear2v25",
                               6: "u_m_virardef03",
                               7: "bloquearv15"},
    # virar corrida = corrida inicio: diferenciar
    "CLIP_VIRAR_CORRIDA_MUSHI": {6: "u_m_correr01",
                                7: "m_correr2v25",
                                8: "u_m_correr02",
                                9: "u_m_correr03"},
    "CLIP_CORRIDA_INICIO_MUSHI": {6: "m_correr6v15",
                                 7: "m_correr2v25",
                                 8: "m_correr3v25",
                                 9: "u_m_correr03"},
    "CLIP_PRE_PULO_MUSHI": {2: "m_pular3v25",
                           3: "pular3v15"},
    "CLIP_POUSO_MUSHI": {2: "u_m_pouso01",
                        3: "m_pular5v25", 4: "pular5v15",
                        5: "pular5v25",
                        10: "u_m_especial01"},
    "CLIP_POUSO_ANDAR_MUSHI": {2: "u_m_pouso01",
                              3: "m_pular5v25",
                              4: "pular5v15",
                              5: "pular5v25",
                              6: "m_pular5v15"},
    "CLIP_POUSO_AGACHADO_MUSHI": {2: "u_m_pouso01",
                                 3: "m_pular5v25",
                                 8: "u_m_agachar03",
                                 9: "agacharv15",
                                 10: "m_agacharv25"},
    "CLIP_POUSO_CORRIDA_MUSHI": {2: "u_m_pouso01",
                                3: "m_pular5v25",
                                4: "pular5v15",
                                5: "pular5v25",
                                7: "m_correr2v25",
                                8: "m_correr3v15"},
    "CLIP_ENTRAR_GUARDA_MUSHI": {5: "u_m_virardef01",
                                6: "u_m_virardef02",
                                7: "bloquearv15"},
    "CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI":
        {4: "u_m_agachar02", 5: "agachar3v15",
         6: "m_agachar3v25", 7: "agachar3v25"},
    "CLIP_SAIR_GUARDA_AGACHADO_MUSHI": {5: "u_m_agachar01",
                                       6: "m_agachar2v25",
                                       7: "agachar2v25"},
    "CLIP_APANHAR_MUSHI": {5: "u_m_apanha01",
                          6: "m_hitv25", 9: "m_hit5v25",
                          12: "u_m_apanha03",
                          13: "m_hit6v25", 14: "hit6v15"},
    "CLIP_SAIR_GUARDA_PASSO_MUSHI": {7: "m_andar6v15"},
    "CLIP_CORRIDA_INICIO_PARADO_MUSHI": {2: "u_m_idle3_01",
                                        9: "m_correr6v25"},
    "CLIP_APANHAR_AEREO_MUSHI": {1: "u_m_cair01",
                                2: "m_hit4v25",
                                16: "m_pular6v25"},
    "CLIP_FREDA_MUSHI": {5: "m_correr6v25",
                         9: "u_m_especial01"},
}


def trocar(src, velho, novo, quantos=1):
    assert src.count(velho) >= quantos, f"nao achei: {velho[:70]}"
    return src.replace(velho, novo, quantos)


def aplicar():
    src = open(BAK, encoding="utf-8").read()
    clips = parse_clips(src)

    def espelho(base_var, poses):
        quadros = clips[base_var][3]
        assert len(quadros) == len(poses), (base_var, len(quadros),
                                            len(poses))
        return [texto_quadro(q, p) for q, p in zip(quadros, poses)]

    def espelho_trocas(base_var, trocas):
        quadros = clips[base_var][3]
        return [texto_quadro(q, trocas.get(i))
                for i, q in enumerate(quadros)]

    novos = []
    novos.append(clip_texto(
        "CLIP_ANDAR_TRAS_MUSHI", "andarTrasMushi",
        espelho("CLIP_ANDAR_MUSHI",
                [f"u_m_andartras{i + 1:02d}" for i in range(12)]),
        True,
        "// 0.177.0 ANDAR PRA TRAS dele: guarda do\n"
        "// bloquear2 com pernas do passo -- composite\n"
        "// derivado declarado, nao desenho a mao. 12\n"
        "// slots/30 ticks do andar; caixa le o bloquear\n"
        "// antigo (caixaHurtMundo), fase decrescente."))
    novos.append(clip_texto(
        "CLIP_IMPACTO_GUARDA_MUSHI", "impactoGuardaMushi",
        espelho("CLIP_BLOQUEAR_MUSHI", IMPACTO), False,
        "// 0.177.0 IMPACTO NA GUARDA dele: recoil do\n"
        "// bloqueioT com sequencia propria, espelho do\n"
        "// bloquear por indice (ticks/hurt/dx iguais),\n"
        "// 13 poses distintas derivadas declaradas."))
    novos.append(clip_texto(
        "CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI",
        "impactoGuardaAgachadoMushi",
        espelho("CLIP_BLOQUEAR_AGACHADO_MUSHI", IMPACTO_AG),
        False,
        "// 0.177.0 IMPACTO NA GUARDA BAIXA dele:\n"
        "// idem em pe, espelho do bloquear agachado\n"
        "// por indice, 13 poses distintas."))
    novos.append(clip_texto(
        "CLIP_DERROTA_MUSHI", "derrotaMushi",
        espelho_trocas("CLIP_CAIR_MUSHI", DERROTA_TROCAS), False,
        "// 0.177.0 DERROTA dele: caido sem vida assenta\n"
        "// respirando no chao (u_m_derrota* derivados)\n"
        "// e segura o cair final; espelho do cair por\n"
        "// indice (ticks/hurt/dx iguais)."))
    ancora = clips["CLIP_CORRIDA_INICIO_PARADO_MUSHI"]
    fim = src.index("\n", ancora[2]) + 1
    src = src[:fim] + "\n".join(novos) + src[fim:]

    clips = parse_clips(src)
    edicoes = []
    for var, trocas in TROCAS.items():
        quadros = clips[var][3]
        for idx, pose in trocas.items():
            q = quadros[idx]
            assert "hit" not in q[2], (var, idx, "ativo!")
            edicoes.append((q[3], q[4], texto_quadro(q, pose)))
    for ini, fim_e, texto in sorted(edicoes, reverse=True):
        src = src[:ini] + texto + src[fim_e:]

    src = trocar(src, "    CLIP_DERROTA_PIU,\n",
                 "    CLIP_DERROTA_PIU,\n"
                 "    CLIP_ANDAR_TRAS_MUSHI,\n"
                 "    CLIP_IMPACTO_GUARDA_MUSHI,\n"
                 "    CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI,\n"
                 "    CLIP_DERROTA_MUSHI,\n")

    # derrota no caido sem vida
    src = trocar(src,
                 "                else if (soloPiu) CLIP_CAIR_PIU else if (soloMushi) CLIP_CAIR_MUSHI else CLIP_CAIR",
                 "                else if (soloPiu) CLIP_CAIR_PIU else if (soloMushi &&\n"
                 "                    l.vida <= 0f)\n"
                 "                CLIP_DERROTA_MUSHI\n"
                 "                else if (soloMushi) CLIP_CAIR_MUSHI else CLIP_CAIR")

    # impacto na guarda (bloqueioT; loop parado depois)
    src = trocar(src,
                 "                l.agachado && soloPiu ->\n"
                 "                    CLIP_IMPACTO_GUARDA_AGACHADO_PIU\n"
                 "                l.agachado && soloMushi ->\n"
                 "                    CLIP_BLOQUEAR_AGACHADO_MUSHI",
                 "                l.agachado && soloPiu ->\n"
                 "                    CLIP_IMPACTO_GUARDA_AGACHADO_PIU\n"
                 "                l.agachado && soloMushi ->\n"
                 "                    CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI")
    src = trocar(src,
                 "                soloPiu ->\n"
                 "                    CLIP_IMPACTO_GUARDA_PIU\n"
                 "                soloMushi -> CLIP_BLOQUEAR_MUSHI\n",
                 "                soloPiu ->\n"
                 "                    CLIP_IMPACTO_GUARDA_PIU\n"
                 "                soloMushi ->\n"
                 "                    CLIP_IMPACTO_GUARDA_MUSHI\n")

    # andar pra tras defendendo (depois do Piu)
    src = trocar(src,
                 "            return Triple(\n"
                 "                CLIP_ANDAR_TRAS_PIU, i, f)\n"
                 "        }\n"
                 "        if (l.defendendo) {\n",
                 "            return Triple(\n"
                 "                CLIP_ANDAR_TRAS_PIU, i, f)\n"
                 "        }\n"
                 "        if (soloMushi && l.defendendo &&\n"
                 "                !l.agachado && l.andando != 0 &&\n"
                 "                l.andando != l.virado) {\n"
                 "            // 0.177.0 recuando em guarda: passo\n"
                 "            // pra tras dele (fase decrescente),\n"
                 "            // sem deslizar no loop de bloquear\n"
                 "            val (i, f) = indicePassoFrac(\n"
                 "                CLIP_ANDAR_TRAS_MUSHI,\n"
                 "                l.fasePasso)\n"
                 "            return Triple(\n"
                 "                CLIP_ANDAR_TRAS_MUSHI, i, f)\n"
                 "        }\n"
                 "        if (l.defendendo) {\n")

    # caixa do andar pra tras = bloquear antigo
    src = trocar(src,
                 "            // 0.85.0 dash tras so visual: hurtbox e a\n",
                 "            // 0.177.0 andar pra tras so visual:\n"
                 "            // hurtbox+dx do loop de bloquear\n"
                 "            // antigo, identicos por tick\n"
                 "            \"andarTrasMushi\" -> {\n"
                 "                quadro = CLIP_BLOQUEAR_MUSHI\n"
                 "                    .quadros[indiceLoopFrac(\n"
                 "                        CLIP_BLOQUEAR_MUSHI,\n"
                 "                        ritmoAnim(l) * 0.7f).first]\n"
                 "                quadro.hurt\n"
                 "            }\n"
                 "            // 0.85.0 dash tras so visual: hurtbox e a\n")

    # ease nos grupos-base
    src = trocar(src,
                 '                clip.nome == "andarTrasPiu" ||',
                 '                clip.nome == "andarTrasPiu" ||\n'
                 '                clip.nome == "andarTrasMushi" ||')
    src = trocar(src,
                 '                clip.nome == "impactoGuardaPiu" ||\n',
                 '                clip.nome == "impactoGuardaPiu" ||\n'
                 '                clip.nome == "impactoGuardaMushi" ||\n'
                 '                clip.nome ==\n'
                 '                    "impactoGuardaAgachadoMushi" ||\n')
    src = trocar(src,
                 '                clip.nome == "derrotaPiu" ||\n',
                 '                clip.nome == "derrotaPiu" ||\n'
                 '                clip.nome == "derrotaMushi" ||\n')

    # fatorPose u_m_* (depois do ultimo u_p_*)
    linhas_fator = ["        // 0.177.0 derivados u_m_* do Mushi:"
                    " fator",
                    "        // interpolado das fontes (altura"
                    " nao salta)"]
    for nome in sorted(FATORES):
        linhas_fator.append(f'        "{nome}" -> '
                            f'{FATORES[nome]:.3f}f')
    m = list(re.finditer(r'        "u_p_[^"]+" -> [\d.]+f\n', src))
    assert m, "fatorPose u_p_* nao achei"
    fim = m[-1].end()
    src = src[:fim] + "\n".join(linhas_fator) + "\n" + src[fim:]

    # preload u_m_* no POSES_PRELOAD_MUSHI (ordem de uso)
    prioridade = ([f"u_m_andartras{i + 1:02d}" for i in range(12)] +
                  ["u_m_imp01", "u_m_imp02", "u_m_impag01",
                   "u_m_impag02"] +
                  [f"u_m_derrota{i + 1:02d}" for i in range(7)] +
                  [f"u_m_tonto{i + 1:02d}" for i in range(10)])
    ordem = prioridade + sorted(set(FATORES) - set(prioridade))
    assert set(ordem) == set(FATORES)
    linhas_pre = ["        // 0.177.0 derivados u_m_* (andar tras/"
                  "impacto",
                  "        // primeiro: uso constante na luta)"]
    for i in range(0, len(ordem), 4):
        linhas_pre.append("        " + ", ".join(
            f'"{n}"' for n in ordem[i:i + 4]) + ",")
    src = trocar(src,
                 '        "m_virarv25")',
                 '        "m_virarv25",\n' +
                 "\n".join(linhas_pre)[:-1] + ")")

    src = trocar(src, 'VERSAO_JOGO = "0.176.0"',
                 'VERSAO_JOGO = "0.177.0"')
    open(KT, "w", encoding="utf-8").write(src)
    gradle = open(GRADLE, encoding="utf-8").read()
    gradle = gradle.replace("versionCode = 240", "versionCode = 241")
    gradle = gradle.replace('versionName = "0.176.0"',
                            'versionName = "0.177.0"')
    open(GRADLE, "w", encoding="utf-8").write(gradle)
    print("MainActivity + gradle 0.177.0 aplicados")


if __name__ == "__main__":
    gerar_sprites()
    aplicar()
