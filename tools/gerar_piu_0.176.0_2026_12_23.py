#!/usr/bin/env python3
"""Aquela Galera - The Fighting Game / Mobile 0.176.0 (2026-12-23).

Piu (so ele, so Mobile), mesmo metodo honesto das rodadas
Darkness 0.172.0, Batuta 0.173.0, Nuscas 0.174.0 e Alex
0.175.0: intermediarios DERIVADOS declarados (morph/
composite/warp das poses aprovadas dele -- folha C: azul
detalhado, bone azul/branco, cordao dourado reto -- +
variantes p_*v25/v15/v25 ja existentes na pasta dele.
NAO e desenho a mao quadro a quadro, NAO e igual ao
video, NAO declara pronto, sem subir/sem CI/sem link):

Auditoria antes (57 clips dele, 836 slots, 922 ticks,
soma de distintas por clip 496, 0 repeticao
consecutiva; jogo 451 clips): emendas de loop repetidas
no agachar (primeiro=ultimo=agachar2), virar defesa,
virar agachado, esquiva, dash tras e virar. Piores:
tonto 6/36, vitoria 7/26, chute rodado 6/18, taunt 8/22,
rodado esforcado/forte 8/21, entrada 9/22, rodado
curto/recuo 9/21, rasteira/chute aereo 8/18, MAX/
esforco/beat 10/22-21, empurrao 9/18, cair 13/26,
rolamento 12/24, bloquear(-agachado) 7/13, idle 5/8,
pre-pulo 3/5, virar defesa 4/8, virar agachado/entrar
guarda agachado 5/8, corrida inicio/virar corrida 6/10.
Andar/correr 12/12 e pular 16/16 ja distintos.
Faltavam andar pra tras em guarda, impacto na guarda
(pe/agachado) e derrota. Especial (ataque 3, Rodado
Esforcado) JA tinha clip proprio E sequencia diferente
da do ataque 5 (Rodado Forte: startup correr3 x
agachar2) -- dedicado de verdade, so ganhou meios.
Sequencias identicas: soco esforcado = soco baixo e
virar corrida = corrida inicio (diferenciadas).
Defeitos pre-existentes: m_esquiva2_esquiva3 (cabeca
fantasma dupla) e m_esquiva3_agachar2 (braco fantasma)
na esquiva/rolamento, m_tonto_tonto2/m_hit5_tonto no
tonto -- saem; tonto ganha warp de fonte unica.

- CLIP_ANDAR_TRAS_PIU (12/30, espelho do andar):
  recuar defendendo, tronco/guarda do bloquear2 +
  pernas do passo, fase decrescente. Caixa le o
  bloquear antigo.
- CLIP_IMPACTO_GUARDA_PIU/_AGACHADO (13/13 cada,
  espelho dos bloquear, 13 poses distintas).
- CLIP_DERROTA_PIU (26/36, espelho do cair).
- Meios distintos nos piores clips (startup/
  recuperacao dos golpes -- ativo intacto --, tonto,
  vitoria, taunt/entrada/MAX, cair, levantar, esquiva/
  rolamento, idle, dash, pre-pulo, pousos, virar,
  entrar/sair guarda, corrida inicio) e emendas do
  agachar/esquiva corrigidas.

Nenhum tick/hitbox/hurt/dx de slot existente muda: so
o NOME da pose muda por indice; nos novos, ticks/args
espelham o clip-base por indice. fatorPose u_p_* =
interpolacao das fontes; u_p_* entram no preload.

Conferencia visual dos 84 PNGs novos: 4 rejeitados e
refeitos (u_p_andartras02/04/10/12, perna fantasma
herdada dos morphs m_andar_* da fonte; refeitos por
morph entre os composites vizinhos limpos).

Uso: python3 tools/gerar_piu_0.176.0_2026_12_23.py
(idempotente: religa o MainActivity a partir do backup
0.175.0; PNG u_p_* ja gerados nao sao regerados)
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
BAK = os.path.join(AQUI, "MainActivity-antes-0.176.0-"
                   "piu-2026-12-23.kt.bak")
GRADLE = os.path.join(RAIZ, "app/build.gradle.kts")
SKIN = os.path.join(RAIZ, "app/src/main/assets/sprites/piu/skin1")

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
    "u_p_imp01": ("bloquear", "p_bloquearv15", 0.50),
    "u_p_imp02": ("bloquear2", "p_bloquear2v15", 0.50),
    "u_p_impag01": ("agachar3", "p_agachar3v15", 0.50),
    "u_p_impag02": ("agachar", "p_agacharv15", 0.50),
    "u_p_derrota01": ("cair2", "p_cair2v15", 0.35),
    "u_p_derrota02": ("cair4", "p_cair4v15", 0.50),
    "u_p_derrota03": ("cair", "p_cairv15", 0.35),
    "u_p_derrota04": ("cair", "cairv15", 0.50),
    "u_p_derrota05": ("p_cairv15", "cairv15", 0.50),
    "u_p_derrota06": ("cairv15", "cair", 0.80),
    "u_p_derrota07": ("cair", "p_cairv25", 0.50),
    "u_p_especial01": ("correr3", "p_correr3v15", 0.50),
    "u_p_especial02": ("soco2", "p_soco2v15", 0.50),
    "u_p_especial03": ("correr3", "p_correr3v25", 0.50),
    "u_p_especial04": ("correr3", "p_correr3v15", 0.80),
    "u_p_forte01": ("agachar2", "p_agachar2v15", 0.50),
    "u_p_soco01": ("idle2", "p_idle2v15", 0.50),
    "u_p_soco02": ("idle3", "p_idle3v15", 0.35),
    "u_p_aereo01": ("pular2", "p_pular2v15", 0.50),
    "u_p_aereo03": ("pular6", "p_pular6v15", 0.50),
    "u_p_chute01": ("soco2", "p_soco2v15", 0.35),
    "u_p_chute02": ("soco2", "soco2v15", 0.35),
    "u_p_empurrao01": ("correr2", "p_correr2v15", 0.50),
    "u_p_empurrao03": ("correr2", "p_correr2v25", 0.50),
    "u_p_curto01": ("correr", "p_correrv15", 0.50),
    "u_p_curto03": ("correr", "p_correrv25", 0.50),
    "u_p_curto04": ("correr", "p_correrv15", 0.80),
    "u_p_recuo03": ("hit2", "p_hit2v15", 0.50),
    "u_p_aponta01": ("p_aponta", "p_apontav15", 0.50),
    "u_p_aponta02": ("p_aponta", "p_apontav15", 0.35),
    "u_p_aponta03": ("p_aponta", "p_apontav15", 0.65),
    "u_p_aponta04": ("p_aponta", "p_apontav25", 0.50),
    "u_p_taunt02": ("idle", "p_idlev15", 0.50),
    "u_p_max02": ("p_rastro", "p_rastrov15", 0.50),
    "u_p_idle01": ("idle3", "p_idle3v15", 0.50),
    "u_p_idle02": ("idle2", "p_idle2v25", 0.50),
    "u_p_cair01": ("cair3", "p_cair3v15", 0.50),
    "u_p_levantar01": ("cair5", "p_cair5v15", 0.50),
    "u_p_levantar02": ("cair6", "p_cair6v15", 0.50),
    "u_p_levantar03": ("levantar", "p_levantarv15", 0.50),
    "u_p_rolamento01": ("esquiva2", "p_esquiva2v15", 0.50),
    "u_p_rolamento02": ("esquiva3", "p_esquiva3v15", 0.50),
    "u_p_recaerea01": ("hit4", "p_hit4v15", 0.50),
    "u_p_recaerea02": ("pular4", "p_pular4v15", 0.50),
    "u_p_dash01": ("dash3", "p_dash3v15", 0.50),
    "u_p_dash02": ("dash4", "p_dash4v15", 0.50),
    "u_p_dash03": ("dash2", "p_dash2v15", 0.50),
    "u_p_correr01": ("correr6", "correr", 0.50),
    "u_p_correr02": ("correr3", "correr4", 0.50),
    "u_p_correr03": ("correr4", "correr5", 0.50),
    "u_p_correr04": ("correr2", "p_correr2v15", 0.80),
    "u_p_prepulo01": ("pular3", "p_pular3v15", 0.50),
    "u_p_pouso01": ("pular5", "p_pular5v15", 0.50),
    "u_p_entrar01": ("bloquear", "bloquear3", 0.50),
    "u_p_apanha01": ("hit", "p_hitv15", 0.50),
    "u_p_apanha02": ("hit6", "p_hit6v15", 0.50),
    "u_p_virardef01": ("bloquear2", "bloquear3", 0.50),
}

# nome -> (fonte, graus) warp de fonte unica declarado
WARPS = {
    "u_p_tonto01": ("tonto", 1.2),
    "u_p_tonto02": ("tonto2", -1.2),
    "u_p_tonto03": ("tonto", 2.0),
    "u_p_tonto04": ("tonto2", -2.0),
    "u_p_tonto05": ("tonto", 0.7),
    "u_p_tonto06": ("tonto2", -0.7),
    "u_p_tonto07": ("tonto", 1.6),
    "u_p_tonto08": ("tonto2", -1.6),
    "u_p_tonto09": ("hit5", 1.0),
    "u_p_tonto10": ("hit5", -1.0),
    "u_p_agachar_emenda": ("agachar2", 0.8),
    "u_p_virar01": ("virar", 1.0),
    "u_p_virarag01": ("agachar3", 0.8),
    "u_p_virardef02": ("bloquear3", 1.0),
    "u_p_virardef03": ("bloquear3", -1.0),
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
    FATORES[f"u_p_andartras{_i + 1:02d}"] = 1.018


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
    mascara[yy < 228] = 0
    pele = (a[..., 0] > 105) & (a[..., 0] > a[..., 2] + 28)
    lateral = (yy >= 220) & (yy < 305) & \
        (np.abs(xx - largura / 2) > 80)
    mascara[lateral & ndimage.binary_dilation(pele, iterations=3)] = 0
    mascara *= np.clip((yy - 228) / 26, 0, 1)
    a[..., 3] *= mascara
    sombra = (yy > 235) & (u[..., :3].max(axis=2) < 70)
    u[..., 3] = np.where(sombra, 0, u[..., 3])
    u[..., 3] *= np.clip((285 - yy) / 50, 0, 1)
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
    tarefas += [(f"u_p_andartras{i + 1:02d}", "composite", pose)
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
        fim = ")), loop = false) }" if (i == len(quadros_texto) - 1
                                        and not loop) else \
            "))) }" if i == len(quadros_texto) - 1 else ","
        linhas.append("    " + q + fim)
    return "\n".join(linhas) + "\n"


IMPACTO = ["bloquear", "u_p_imp01", "p_bloquearv15",
           "m_bloquear_bloquear3", "bloquear3", "bloquearv15",
           "m_bloquear2_bloquear3", "bloquear2", "u_p_imp02",
           "p_bloquear2v15", "bloquear2v15", "p_bloquear2v25",
           "bloquear2v25"]
IMPACTO_AG = ["agachar3", "u_p_impag01", "p_agachar3v15",
              "agachar3v15", "p_agachar3v25",
              "m_agachar_agachar3", "agachar", "u_p_impag02",
              "p_agacharv15", "m_agachar2_agachar",
              "agachar2", "p_agachar2v15", "agachar2v15"]
DERROTA_TROCAS = {7: "u_p_derrota01", 11: "u_p_derrota02",
                  15: "cairv15", 16: "cairv25",
                  17: "u_p_derrota03", 19: "u_p_derrota04",
                  20: "p_cairv25", 21: "u_p_derrota05",
                  23: "u_p_derrota06", 24: "u_p_derrota07"}

TROCAS = {
    # especial (ataque 3) ja dedicado e diferente do
    # ataque 5: so meios no startup/recuperacao
    "CLIP_PIU_RODADO_ESFORCADO": {1: "u_p_especial01",
                                  3: "u_p_especial03",
                                  5: "p_correr3v25",
                                  7: "u_p_especial04",
                                  15: "u_p_especial02",
                                  17: "soco2v15"},
    "CLIP_PIU_RODADO_FORTE": {1: "u_p_forte01",
                              3: "agachar2v15",
                              5: "p_agachar2v25",
                              7: "agachar2v25",
                              15: "p_soco2v25", 17: "soco2v25"},
    # soco esforcado = soco baixo: diferenciar
    "CLIP_PIU_SOCO_ESFORCADO": {1: "u_p_soco01",
                                3: "idle2v15",
                                12: "u_p_soco02"},
    "CLIP_PIU_SOCO_BAIXO": {1: "p_idle2v25", 3: "idle2v25",
                            12: "p_idle3v25"},
    "CLIP_PIU_SOCO_AEREO": {4: "u_p_aereo01",
                            15: "pular2v15"},
    "CLIP_PIU_CHUTE_RODADO": {1: "u_p_chute01",
                              3: "p_soco2v25", 5: "soco2v15",
                              13: "soco2v25",
                              15: "u_p_chute02"},
    "CLIP_PIU_RASTEIRA": {1: "u_p_impag01",
                          3: "agachar3v15",
                          5: "u_p_forte01",
                          13: "p_agachar3v25",
                          14: "agachar2v15"},
    "CLIP_PIU_CHUTE_AEREO": {4: "u_p_aereo01",
                             6: "p_pular2v25",
                             13: "u_p_aereo03",
                             15: "p_pular6v25",
                             17: "pular2v25"},
    "CLIP_PIU_EMPURRAO_CD": {1: "u_p_empurrao01",
                             3: "u_p_empurrao03",
                             5: "p_correr2v25",
                             13: "u_p_soco02",
                             15: "idle3v15"},
    "CLIP_PIU_ESFORCO": {1: "u_p_soco01",
                         3: "p_idle2v25", 5: "idle2v25",
                         7: "idle2v15", 15: "u_p_idle01",
                         17: "idle3v25"},
    "CLIP_PIU_RODADO_CURTO": {1: "u_p_curto01",
                              3: "u_p_curto03",
                              5: "p_correrv25",
                              7: "u_p_curto04",
                              14: "u_p_empurrao01",
                              16: "p_correr2v25"},
    "CLIP_PIU_RECUO_TROPECANDO": {1: "u_p_chute02",
                                  3: "p_soco2v25",
                                  5: "soco2v25",
                                  7: "soco2v15",
                                  15: "u_p_recuo03",
                                  17: "hit2v15",
                                  19: "idle2v15"},
    "CLIP_PIU_BEAT_FINAL": {1: "u_p_soco01", 3: "idle2v15",
                            5: "p_idle2v25", 7: "idle2v25",
                            15: "u_p_idle01",
                            17: "p_idle3v25"},
    "CLIP_ENTRADA_PIU": {1: "u_p_empurrao01",
                         3: "p_correr2v25",
                         5: "u_p_empurrao03",
                         9: "u_p_aponta01",
                         11: "p_apontav25",
                         13: "u_p_aponta02",
                         15: "u_p_aponta03"},
    "CLIP_TAUNT_PIU": {1: "u_p_taunt02", 5: "u_p_aponta04",
                       7: "p_apontav25", 9: "u_p_aponta02",
                       11: "u_p_aponta03",
                       13: "u_p_aponta01",
                       15: "u_p_aponta01", 21: "idlev15"},
    "CLIP_VITORIA_PIU": {1: "u_p_soco01",
                         3: "p_idle2v25",
                         7: "u_p_aponta01",
                         9: "p_apontav25",
                         11: "u_p_aponta02",
                         13: "u_p_aponta03",
                         15: "u_p_aponta04",
                         18: "u_p_idle01",
                         20: "idle3v15",
                         24: "u_p_aponta04"},
    "CLIP_MAX_PIU": {1: "u_p_soco01", 3: "idle2v25",
                     7: "u_p_aponta02", 9: "p_apontav25",
                     11: "u_p_aponta03", 13: "u_p_max02",
                     15: "p_rastrov25", 18: "u_p_taunt02",
                     20: "idlev25"},
    "CLIP_IDLE_PIU": {5: "u_p_idle01", 6: "idle2v15",
                      7: "u_p_idle02"},
    "CLIP_AGACHAR_PIU": {1: "u_p_forte01",
                         7: "u_p_impag01",
                         10: "agacharv15",
                         13: "p_agachar2v25",
                         14: "u_p_agachar_emenda"},
    "CLIP_BLOQUEAR_PIU": {4: "u_p_imp01", 6: "bloquearv15",
                          10: "u_p_imp02",
                          12: "bloquear2v15"},
    "CLIP_BLOQUEAR_AGACHADO_PIU": {1: "u_p_impag01",
                                   3: "agachar3v15",
                                   5: "p_agachar3v25",
                                   10: "u_p_forte01",
                                   12: "agachar2v15"},
    "CLIP_CAIR_PIU": {3: "u_p_cair01", 6: "u_p_derrota01",
                      10: "u_p_derrota02", 14: "u_p_derrota03",
                      16: "cairv15", 18: "p_cairv25",
                      20: "cairv25", 22: "u_p_derrota04",
                      24: "u_p_derrota05"},
    "CLIP_LEVANTAR_PIU": {1: "u_p_levantar01",
                          3: "cair5v15",
                          7: "u_p_levantar02",
                          11: "u_p_levantar03",
                          13: "levantarv15",
                          17: "u_p_aereo03"},
    # tonto: m_tonto_tonto2/m_hit5_tonto saem; warp
    # de fonte unica u_p_tonto*
    "CLIP_TONTO_PIU": {2: "u_p_tonto05", 3: "u_p_tonto01",
                       7: "u_p_tonto02", 11: "u_p_tonto03",
                       13: "u_p_tonto09", 15: "hit5v15",
                       17: "u_p_tonto10", 19: "u_p_tonto04",
                       23: "u_p_tonto05", 27: "u_p_tonto06",
                       28: "u_p_tonto03", 31: "u_p_tonto07",
                       35: "u_p_tonto08"},
    # fantasmas pre-existentes fora
    "CLIP_ROLAMENTO_PIU": {3: "u_p_rolamento01",
                           5: "u_p_rolamento02",
                           7: "agachar2v15",
                           11: "u_p_levantar03",
                           13: "levantarv15",
                           17: "p_agachar2v25",
                           21: "u_p_levantar03",
                           23: "levantarv25"},
    "CLIP_ESQUIVA_PIU": {4: "u_p_rolamento01",
                         6: "u_p_rolamento02",
                         8: "agachar2v15",
                         11: "u_p_levantar03",
                         13: "levantarv25",
                         17: "p_agachar2v25",
                         21: "levantarv15",
                         25: "p_idle2v25", 26: "idle2v25"},
    "CLIP_REC_AEREA_PIU": {1: "u_p_recaerea01",
                           5: "agachar2v15",
                           7: "p_agachar2v25",
                           9: "u_p_recaerea02",
                           13: "u_p_aereo03",
                           15: "pular6v15",
                           17: "p_pular6v25"},
    "CLIP_DASH_TRAS_PIU": {4: "u_p_dash01", 6: "dash3v15",
                           9: "u_p_dash02",
                           10: "agachar2v25"},
    "CLIP_DASH_FRENTE_PIU": {3: "u_p_dash03", 4: "p_dash2v25", 5: "dash2v15",
                            8: "p_correr2v25", 9: "p_correr3v25"},
    "CLIP_VIRAR_PIU": {1: "p_virar2v25", 3: "u_p_virar01", 5: "virar2v15",
                       6: "idle2v25"},
    "CLIP_VIRAR_AGACHADO_PIU": {2: "u_p_virarag01",
                                4: "agachar2v25",
                                6: "p_agacharv25"},
    "CLIP_VIRAR_DEFESA_PIU": {3: "u_p_virardef01",
                              4: "u_p_virardef02",
                              5: "p_bloquear2v25",
                              6: "u_p_virardef03"},
    # virar corrida = corrida inicio: diferenciar
    "CLIP_VIRAR_CORRIDA_PIU": {6: "u_p_correr01",
                               7: "p_correr2v25",
                               8: "u_p_correr02",
                               9: "u_p_correr03"},
    "CLIP_CORRIDA_INICIO_PIU": {6: "p_correrv25",
                                7: "u_p_correr04",
                                8: "p_correr3v25",
                                9: "u_p_correr03"},
    "CLIP_PRE_PULO_PIU": {1: "u_p_prepulo01", 4: "pular3v15"},
    "CLIP_POUSO_PIU": {2: "u_p_pouso01", 4: "pular5v15",
                       10: "p_idle2v25"},
    "CLIP_POUSO_ANDAR_PIU": {2: "u_p_pouso01",
                             4: "pular5v15"},
    "CLIP_POUSO_AGACHADO_PIU": {2: "u_p_pouso01",
                                8: "agacharv15",
                                10: "p_agacharv25"},
    "CLIP_POUSO_CORRIDA_PIU": {2: "u_p_pouso01",
                               4: "p_pular5v25"},
    "CLIP_ENTRAR_GUARDA_PIU": {5: "u_p_entrar01",
                               6: "u_p_virardef02"},
    "CLIP_ENTRAR_GUARDA_AGACHADO_PIU":
        {4: "u_p_impag01", 6: "agachar3v25",
         7: "p_agachar3v25"},
    "CLIP_SAIR_GUARDA_AGACHADO_PIU": {5: "agachar2v15",
                                      7: "p_agachar2v25"},
    "CLIP_APANHAR_PIU": {5: "u_p_apanha01",
                         12: "u_p_apanha02", 14: "hit6v15"},
    "CLIP_SAIR_GUARDA_PASSO_PIU": {7: "andar6v15"},
    "CLIP_CORRIDA_INICIO_PARADO_PIU": {9: "p_correrv25"},
    "CLIP_APANHAR_AEREO_PIU": {2: "u_p_recaerea01",
                               16: "p_pular6v25"},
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
        "CLIP_ANDAR_TRAS_PIU", "andarTrasPiu",
        espelho("CLIP_ANDAR_PIU",
                [f"u_p_andartras{i + 1:02d}" for i in range(12)]),
        True,
        "// 0.176.0 ANDAR PRA TRAS dele: guarda do\n"
        "// bloquear2 com pernas do passo -- composite\n"
        "// derivado declarado, nao desenho a mao. 12\n"
        "// slots/30 ticks do andar; caixa le o bloquear\n"
        "// antigo (caixaHurtMundo), fase decrescente."))
    novos.append(clip_texto(
        "CLIP_IMPACTO_GUARDA_PIU", "impactoGuardaPiu",
        espelho("CLIP_BLOQUEAR_PIU", IMPACTO), False,
        "// 0.176.0 IMPACTO NA GUARDA dele: recoil do\n"
        "// bloqueioT com sequencia propria, espelho do\n"
        "// bloquear por indice (ticks/hurt/dx iguais),\n"
        "// 13 poses distintas derivadas declaradas."))
    novos.append(clip_texto(
        "CLIP_IMPACTO_GUARDA_AGACHADO_PIU",
        "impactoGuardaAgachadoPiu",
        espelho("CLIP_BLOQUEAR_AGACHADO_PIU", IMPACTO_AG),
        False,
        "// 0.176.0 IMPACTO NA GUARDA BAIXA dele:\n"
        "// idem em pe, espelho do bloquear agachado\n"
        "// por indice, 13 poses distintas."))
    novos.append(clip_texto(
        "CLIP_DERROTA_PIU", "derrotaPiu",
        espelho_trocas("CLIP_CAIR_PIU", DERROTA_TROCAS), False,
        "// 0.176.0 DERROTA dele: caido sem vida assenta\n"
        "// respirando no chao (u_p_derrota* derivados)\n"
        "// e segura o cair final; espelho do cair por\n"
        "// indice (ticks/hurt/dx iguais)."))
    ancora = clips["CLIP_CORRIDA_INICIO_PARADO_PIU"]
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

    src = trocar(src, "    CLIP_CORRIDA_INICIO_PARADO_PIU,\n",
                 "    CLIP_CORRIDA_INICIO_PARADO_PIU,\n"
                 "    CLIP_ANDAR_TRAS_PIU,\n"
                 "    CLIP_IMPACTO_GUARDA_PIU,\n"
                 "    CLIP_IMPACTO_GUARDA_AGACHADO_PIU,\n"
                 "    CLIP_DERROTA_PIU,\n")

    # derrota no caido sem vida
    src = trocar(src,
                 "                else if (soloAlex) CLIP_CAIR_ALEX else if (soloPiu) CLIP_CAIR_PIU",
                 "                else if (soloAlex) CLIP_CAIR_ALEX else if (soloPiu &&\n"
                 "                    l.vida <= 0f)\n"
                 "                CLIP_DERROTA_PIU\n"
                 "                else if (soloPiu) CLIP_CAIR_PIU")

    # impacto na guarda (bloqueioT; loop parado depois)
    src = trocar(src,
                 "                l.agachado && soloPiu ->\n"
                 "                    CLIP_BLOQUEAR_AGACHADO_PIU",
                 "                l.agachado && soloPiu ->\n"
                 "                    CLIP_IMPACTO_GUARDA_AGACHADO_PIU")
    src = trocar(src,
                 "                soloPiu -> CLIP_BLOQUEAR_PIU\n",
                 "                soloPiu ->\n"
                 "                    CLIP_IMPACTO_GUARDA_PIU\n")

    # andar pra tras defendendo (depois do Alex)
    src = trocar(src,
                 "            return Triple(\n"
                 "                CLIP_ANDAR_TRAS_ALEX, i, f)\n"
                 "        }\n"
                 "        if (l.defendendo) {\n",
                 "            return Triple(\n"
                 "                CLIP_ANDAR_TRAS_ALEX, i, f)\n"
                 "        }\n"
                 "        if (soloPiu && l.defendendo &&\n"
                 "                !l.agachado && l.andando != 0 &&\n"
                 "                l.andando != l.virado) {\n"
                 "            // 0.176.0 recuando em guarda: passo\n"
                 "            // pra tras dele (fase decrescente),\n"
                 "            // sem deslizar no loop de bloquear\n"
                 "            val (i, f) = indicePassoFrac(\n"
                 "                CLIP_ANDAR_TRAS_PIU,\n"
                 "                l.fasePasso)\n"
                 "            return Triple(\n"
                 "                CLIP_ANDAR_TRAS_PIU, i, f)\n"
                 "        }\n"
                 "        if (l.defendendo) {\n")

    # caixa do andar pra tras = bloquear antigo
    src = trocar(src,
                 "            // 0.85.0 dash tras so visual: hurtbox e a\n",
                 "            // 0.176.0 andar pra tras so visual:\n"
                 "            // hurtbox+dx do loop de bloquear\n"
                 "            // antigo, identicos por tick\n"
                 "            \"andarTrasPiu\" -> {\n"
                 "                quadro = CLIP_BLOQUEAR_PIU\n"
                 "                    .quadros[indiceLoopFrac(\n"
                 "                        CLIP_BLOQUEAR_PIU,\n"
                 "                        ritmoAnim(l) * 0.7f).first]\n"
                 "                quadro.hurt\n"
                 "            }\n"
                 "            // 0.85.0 dash tras so visual: hurtbox e a\n")

    # ease nos grupos-base
    src = trocar(src,
                 '                clip.nome == "andarTrasAlex" ||',
                 '                clip.nome == "andarTrasAlex" ||\n'
                 '                clip.nome == "andarTrasPiu" ||')
    src = trocar(src,
                 '                clip.nome == "impactoGuardaAlex" ||\n',
                 '                clip.nome == "impactoGuardaAlex" ||\n'
                 '                clip.nome == "impactoGuardaPiu" ||\n'
                 '                clip.nome ==\n'
                 '                    "impactoGuardaAgachadoPiu" ||\n')
    src = trocar(src,
                 '                clip.nome == "derrotaAlex" ||\n',
                 '                clip.nome == "derrotaAlex" ||\n'
                 '                clip.nome == "derrotaPiu" ||\n')

    # fatorPose u_p_* (depois do ultimo u_a_*)
    linhas_fator = ["        // 0.176.0 derivados u_p_* do Piu:"
                    " fator",
                    "        // interpolado das fontes (altura"
                    " nao salta)"]
    for nome in sorted(FATORES):
        linhas_fator.append(f'        "{nome}" -> '
                            f'{FATORES[nome]:.3f}f')
    m = list(re.finditer(r'        "u_a_[^"]+" -> [\d.]+f\n', src))
    assert m, "fatorPose u_a_* nao achei"
    fim = m[-1].end()
    src = src[:fim] + "\n".join(linhas_fator) + "\n" + src[fim:]

    # preload u_p_* no POSES_PRELOAD_PIU (ordem de uso)
    ordem = ([f"u_p_andartras{i + 1:02d}" for i in range(12)] +
             ["u_p_imp01", "u_p_imp02", "u_p_impag01",
              "u_p_impag02", "u_p_especial01", "u_p_especial02",
              "u_p_especial03", "u_p_especial04",
              "u_p_agachar_emenda",
              "u_p_levantar01", "u_p_levantar02",
              "u_p_levantar03", "u_p_aereo03",
              "u_p_cair01", "u_p_derrota01", "u_p_derrota02",
              "u_p_derrota03", "u_p_derrota04", "u_p_derrota05"] +
             [f"u_p_derrota{i + 1:02d}" for i in range(7)] +
             [f"u_p_tonto{i + 1:02d}" for i in range(10)] +
             ["u_p_idle01", "u_p_idle02", "u_p_dash01",
              "u_p_dash02", "u_p_dash03", "u_p_pouso01",
              "u_p_virar01", "u_p_virarag01",
              "u_p_virardef01",
              "u_p_virardef02", "u_p_virardef03",
              "u_p_entrar01", "u_p_correr01", "u_p_correr02",
              "u_p_correr03", "u_p_correr04",
              "u_p_prepulo01",
              "u_p_rolamento01", "u_p_rolamento02", "u_p_recaerea01", "u_p_recaerea02",
              "u_p_forte01",
              "u_p_apanha01", "u_p_apanha02",
              "u_p_soco01", "u_p_soco02", "u_p_aereo01",
              "u_p_chute01",
              "u_p_chute02", "u_p_empurrao01",
              "u_p_empurrao03",
              "u_p_curto01", "u_p_curto03",
              "u_p_curto04", "u_p_recuo03", "u_p_aponta01", "u_p_aponta02",
              "u_p_aponta03", "u_p_aponta04", "u_p_taunt02", "u_p_max02"])
    assert set(ordem) == set(FATORES), (
        set(FATORES) - set(ordem), set(ordem) - set(FATORES))
    linhas_pre = ["        // 0.176.0 derivados u_p_* (andar tras/"
                  "impacto",
                  "        // primeiro: uso constante na luta)"]
    for i in range(0, len(ordem), 4):
        linhas_pre.append("        " + ", ".join(
            f'"{n}"' for n in ordem[i:i + 4]) + ",")
    src = trocar(src,
                 '        "p_virarv25")',
                 '        "p_virarv25",\n' +
                 "\n".join(linhas_pre)[:-1] + ")")

    src = trocar(src, 'VERSAO_JOGO = "0.175.0"',
                 'VERSAO_JOGO = "0.176.0"')
    open(KT, "w", encoding="utf-8").write(src)
    gradle = open(GRADLE, encoding="utf-8").read()
    gradle = gradle.replace("versionCode = 239", "versionCode = 240")
    gradle = gradle.replace('versionName = "0.175.0"',
                            'versionName = "0.176.0"')
    open(GRADLE, "w", encoding="utf-8").write(gradle)
    print("MainActivity + gradle 0.176.0 aplicados")


if __name__ == "__main__":
    gerar_sprites()
    aplicar()
