#!/usr/bin/env python3
"""Aquela Galera - The Fighting Game / Mobile 0.175.0 (2026-12-23).

Alex (so ele, so Mobile), mesmo metodo honesto das
rodadas Darkness 0.172.0, Batuta 0.173.0 e Nuscas
0.174.0: intermediarios DERIVADOS declarados (morph/
composite/warp das poses aprovadas dele + variantes
v15/v25 ja existentes na pasta dele -- prefixos reais
conferidos: a_* e variantes sem prefixo -- NAO e
desenho a mao quadro a quadro, NAO e igual ao video,
NAO declara pronto, sem subir/sem CI/sem link):

Auditoria antes (57 clips dele, 836 slots, 922 ticks,
soma de distintas por clip 496): nenhuma repeticao
consecutiva de pose; unica emenda de loop repetida era
o agachar (primeiro=ultimo=agachar2). Piores razoes de
poses distintas: tonto 6/36, vitoria 7/26, soco baixo
5/16, soco preciso 7/16, chute baixo 7/18, empurrao
CD/rasteira/chute aereo 8/18, avanco/sumico 8-9/21,
taunt 9/22, cair 13/26, rolamento 12/24, esquiva
16/27, bloquear(-agachado) 7/13, agachar 8/15, idle
5/8, pre-pulo 3/5, virar defesa 4/8, virar agachado/
entrar guarda agachado 5/8, corrida inicio/virar
corrida 6/10. Andar/correr 12/12 e pular 16/16 ja
estavam distintos. Faltavam, como faltavam pro
Darkness/Batuta/Nuscas: andar pra tras em guarda,
impacto na guarda (pe/agachado) e derrota. Especial:
o ataque 3 dele (Avanco Baixo) JA tem clip proprio
(CLIP_ALEX_AVANCO_BAIXO), mas a sequencia de poses era
identica a do ataque 5 (Avanco Baixo Forte) -- sem
inventar clip novo, o startup/recuperacao dele ganha
poses proprias u_a_especial* (ativo identico),
dedicando o especial de verdade. Sequencias tambem
identicas: sumico costas = sumico curto e virar
corrida = corrida inicio (diferenciadas). Defeito
pre-existente: m_tonto_tonto2 e corpo duplo e estava
em 8 slots do tonto (mais m_hit5_tonto com perna
dupla); morph tonto<->tonto2 e tonto<->hit5 testados
e REJEITADOS (corpo duplo/fantasma) -- tonto ganha
warp de fonte unica (rotacao leve em torno dos pes).
m_esquiva2_esquiva3/m_esquiva3_agachar2 (fantasma)
saem dos slots da esquiva/rolamento. Conferencia
visual dos 87 PNGs novos: 13 rejeitados e refeitos
(antebraco/punho fantasma em aereo02/04, baixo01/03,
agachar_emenda, idle01/02, rasteira01; cunha de
sombra em imp02, entrar01, virar01/02, sumico03),
mais os 4 candidatos de morph do tonto rejeitados
antes de gerar (corpo duplo).

- CLIP_ANDAR_TRAS_ALEX (12 slots/30 ticks, espelho
  do andar): recuar defendendo com guarda de bracos
  cruzados (tronco do bloquear2) + pernas do passo,
  fase decrescente. Caixa le o bloquear antigo.
- CLIP_IMPACTO_GUARDA_ALEX e _AGACHADO (13/13 cada,
  espelho dos bloquear, 13 poses distintas): recoil no
  bloqueioT; loop de guarda parado segue o de antes
  (tambem ganhou variantes distintas).
- CLIP_DERROTA_ALEX (26 slots/36 ticks, espelho do
  cair): caido com vida 0 assenta na derrota dele.
- Meios distintos nos piores clips (tonto, vitoria,
  baixos, empurrao, avanco/sumico, taunt/entrada/MAX,
  cair, levantar, esquiva/rolamento, idle, dash
  frente/tras, pre-pulo, pousos, virar defesa/
  agachado/corrida, entrar/sair guarda, corrida
  inicio, golpes startup/recuperacao -- ativo
  intacto) e emenda do agachar corrigida.

Nenhum tick/hitbox/hurt/dx de slot existente muda: nos
clips mexidos so o NOME da pose muda por indice; nos
novos, ticks/hurt/dx espelham o clip-base por indice.
fatorPose u_a_* = interpolacao das fontes; u_a_* entram
no preload do Alex (ordem de uso).

Uso: python3 tools/gerar_alex_0.175.0_2026_12_23.py
(idempotente: religa o MainActivity a partir do backup
0.174.0; PNG u_a_* ja gerados nao sao regerados)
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
BAK = os.path.join(AQUI, "MainActivity-antes-0.175.0-"
                   "alex-2026-12-23.kt.bak")
GRADLE = os.path.join(RAIZ, "app/build.gradle.kts")
SKIN = os.path.join(RAIZ, "app/src/main/assets/sprites/alex/skin1")

spec = importlib.util.spec_from_file_location(
    "morphs", os.path.join(AQUI, "gerar_morphs_fluidez_2026_12_22.py"))
morphs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(morphs)


def caminho(nome):
    return os.path.join(SKIN, nome + ".png")


# ---------- sprites derivados u_a_* ----------
ANDAR_SEQ = ["andar", "m_andar_andar2", "andar2",
             "m_andar2_andar3", "andar3", "m_andar3_andar4",
             "andar4", "m_andar4_andar5", "andar5",
             "m_andar5_andar6", "andar6", "m_andar6_andar"]

# nome -> (fonteA, fonteB, t) morph declarado
MORPHS = {
    "u_a_imp01": ("bloquear", "a_bloquearv15", 0.50),
    "u_a_imp02": ("bloquear2", "a_bloquear2v15", 0.35),
    "u_a_impag01": ("agachar3", "a_agachar3v15", 0.50),
    "u_a_impag02": ("agachar", "a_agacharv15", 0.50),
    "u_a_derrota01": ("cair2", "a_cair2v15", 0.35),
    "u_a_derrota02": ("cair4", "a_cair4v15", 0.50),
    "u_a_derrota03": ("cair", "a_cairv15", 0.35),
    "u_a_derrota04": ("cair", "cairv15", 0.50),
    "u_a_derrota05": ("a_cairv15", "cairv15", 0.50),
    "u_a_derrota06": ("cairv15", "cair", 0.80),
    "u_a_derrota07": ("cair", "a_cairv25", 0.50),
    "u_a_especial01": ("idle2", "a_idle2v15", 0.50),
    "u_a_especial02": ("idle3", "a_idle3v15", 0.50),
    "u_a_forte01": ("idle2", "idle2v15", 0.50),
    "u_a_sumico01": ("idle2", "a_idle2v25", 0.50),
    "u_a_sumico02": ("idle3", "a_idle3v25", 0.50),
    "u_a_sumico03": ("idle2", "idle2v15", 0.65),
    "u_a_rapido01": ("a_sumico", "a_sumicov15", 0.50),
    "u_a_corte01": ("idle3", "idle3v25", 0.50),
    "u_a_soco01": ("soco2", "a_soco2v15", 0.50),
    "u_a_soco02": ("soco2", "soco2v15", 0.35),
    "u_a_baixo01": ("agachar", "a_agacharv15", 0.35),
    "u_a_baixo02": ("agachar2", "a_agachar2v15", 0.50),
    "u_a_baixo03": ("agachar3", "a_agachar3v15", 0.80),
    "u_a_aereo01": ("pular2", "a_pular2v15", 0.50),
    "u_a_aereo02": ("pular6", "a_pular6v15", 0.50),
    "u_a_aereo03": ("pular2", "a_pular2v15", 0.35),
    "u_a_aereo04": ("pular6", "pular6v15", 0.50),
    "u_a_chute01": ("chute2", "a_chute2v15", 0.50),
    "u_a_chute02": ("chute2", "chute2v15", 0.35),
    "u_a_rasteira01": ("agachar", "a_agacharv25", 0.50),
    "u_a_rasteira02": ("agachar2", "a_agachar2v15", 0.35),
    "u_a_empurrao01": ("correr2", "a_correr2v15", 0.50),
    "u_a_empurrao02": ("soco2", "a_soco2v15", 0.35),
    "u_a_taunt01": ("a_aponta", "a_apontav15", 0.50),
    "u_a_vitoria01": ("idle2", "a_idle2v15", 0.35),
    "u_a_vitoria02": ("a_aponta", "a_apontav15", 0.35),
    "u_a_vitoria03": ("a_aponta", "a_apontav25", 0.50),
    "u_a_vitoria04": ("a_aponta", "a_apontav15", 0.65),
    "u_a_max01": ("idle2", "idle2v15", 0.35),
    "u_a_idle01": ("idle3", "a_idle3v15", 0.35),
    "u_a_idle02": ("idle2", "a_idle2v25", 0.35),
    "u_a_cair01": ("cair2", "a_cair2v15", 0.65),
    "u_a_cair02": ("cair4", "a_cair4v15", 0.65),
    "u_a_cair03": ("cair", "a_cairv15", 0.65),
    "u_a_cair04": ("a_cairv15", "cairv15", 0.35),
    "u_a_levantar01": ("cair5", "a_cair5v15", 0.35),
    "u_a_levantar02": ("cair5", "cair5v15", 0.50),
    "u_a_rolamento01": ("levantar", "a_levantarv15", 0.50),
    "u_a_esquiva01": ("levantar", "a_levantarv15", 0.35),
    "u_a_dash01": ("dash3", "a_dash3v15", 0.50),
    "u_a_dash02": ("dash2", "a_dash2v15", 0.50),
    "u_a_virar01": ("bloquear2", "a_bloquear2v15", 0.65),
    "u_a_virar02": ("bloquear", "a_bloquearv25", 0.50),
    "u_a_virarag01": ("agachar3", "a_agachar3v15", 0.65),
    "u_a_entrar01": ("bloquear2", "a_bloquear2v25", 0.50),
    "u_a_entrarag01": ("agachar3", "a_agachar3v15", 0.35),
    "u_a_correr01": ("correr6", "correr", 0.50),
    "u_a_correr02": ("correr3", "correr4", 0.50),
    "u_a_correr03": ("correr4", "correr5", 0.50),
    "u_a_pouso01": ("pular5", "a_pular5v15", 0.50),
}

# nome -> (fonte, graus) warp de fonte unica declarado
# (morph tonto<->tonto2/hit5 rejeitado: corpo duplo)
WARPS = {
    "u_a_tonto01": ("tonto", 1.2),
    "u_a_tonto02": ("tonto2", -1.2),
    "u_a_tonto03": ("tonto", 2.0),
    "u_a_tonto04": ("tonto2", -2.0),
    "u_a_tonto05": ("tonto", 0.7),
    "u_a_tonto06": ("tonto2", -0.7),
    "u_a_tonto07": ("hit5", 1.0),
    "u_a_tonto08": ("tonto2", -1.6),
    "u_a_tonto09": ("tonto", 1.6),
    "u_a_tonto10": ("tonto2", -0.4),
    # emenda do agachar: morph herdava punho fantasma
    # do m_agachar2_agachar; warp de fonte unica
    "u_a_agachar_emenda": ("agachar2", 0.8),
}


def _fatores_backup():
    src = open(BAK, encoding="utf-8").read()
    i = src.index("private fun fatorPose")
    trecho = src[i:src.index("else -> 1f", i)]
    return {m.group(1): float(m.group(2)) for m in
            re.finditer(r'"([^"]+)"\s*->\s*([\d.]+)f', trecho)}


_FB = _fatores_backup()
# fatorPose u_a_* = interpolacao linear das fontes
# (altura nao salta); andar-tras entre andar (1,0) e
# bloquear2 (1,036); warp = fator da fonte
FATORES = {nome: round((1 - t) * _FB.get(a, 1.0) +
                       t * _FB.get(b, 1.0), 3)
           for nome, (a, b, t) in MORPHS.items()}
for _nome, (_fonte, _graus) in WARPS.items():
    FATORES[_nome] = round(_FB.get(_fonte, 1.0), 3)
for _i in range(12):
    FATORES[f"u_a_andartras{_i + 1:02d}"] = 1.018


def _norm(nome, altura=440):
    im = Image.open(caminho(nome)).convert("RGBA")
    w = max(1, round(im.width * altura / im.height))
    return im.resize((w, altura), Image.LANCZOS)


def andar_tras(pose_passo):
    """Composite declarado: tronco/guarda de bracos
    cruzados do bloquear2 + pernas do passo do andar,
    sem os bracos soltos do andar (mascara lateral de
    pele) e sem as pernas paradas do bloquear.
    Fragmentos removidos."""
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
    # sombra chapada das fontes (cinza ~23) entre as
    # pernas nao e corpo: fora abaixo da cintura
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
    """Warp declarado de fonte unica: rotacao leve em
    torno dos pes (balanco do tonto), sem segunda fonte
    -- sem corpo duplo/fantasma."""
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
    """Pose baixa (fator<0,9) nao precisa de bitmap 440:
    o desenho escala por fatorPose, reduzir na proporcao
    nao muda tamanho/posicao, so a resolucao da fonte.
    Corte lateral simetrico nao desloca o desenho."""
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
    tarefas += [(f"u_a_andartras{i + 1:02d}", "composite", pose)
                for i, pose in enumerate(ANDAR_SEQ)]
    with Pool(4) as pool:
        for nome in pool.imap_unordered(_gerar, tarefas):
            print("sprite", nome)
    for nome, _, _ in tarefas:
        otimizar(nome)
    return [t[0] for t in tarefas]


# ---------- leitura de clips do backup ----------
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


# ---------- sequencias dos clips novos ----------
IMPACTO = ["bloquear", "u_a_imp01", "a_bloquearv15",
           "m_bloquear_bloquear3", "bloquear3", "bloquearv15",
           "m_bloquear2_bloquear3", "bloquear2", "u_a_imp02",
           "a_bloquear2v15", "bloquear2v15", "a_bloquear2v25",
           "bloquear2v25"]
IMPACTO_AG = ["agachar3", "u_a_impag01", "a_agachar3v15",
              "agachar3v15", "a_agachar3v25",
              "m_agachar_agachar3", "agachar", "u_a_impag02",
              "a_agacharv15", "m_agachar2_agachar",
              "agachar2", "a_agachar2v15", "agachar2v15"]
# espelho do cair: so os indices listados mudam de pose
DERROTA_TROCAS = {7: "u_a_derrota01", 11: "u_a_derrota02",
                  15: "cairv15", 16: "cairv25",
                  17: "u_a_derrota03", 19: "u_a_derrota04",
                  20: "a_cairv25", 21: "u_a_derrota05",
                  23: "u_a_derrota06", 24: "u_a_derrota07"}

# trocas de pose por indice em clips existentes
# (so o nome muda; ticks/args/caixas identicos, ativo
# dos golpes intacto)
TROCAS = {
    # especial (ataque 3) ja tinha clip proprio, mas a
    # sequencia era a mesma do ataque 5: startup/
    # recuperacao proprios, ativo (9-13) intacto
    "CLIP_ALEX_AVANCO_BAIXO": {1: "u_a_especial01",
                               3: "a_idle2v25", 5: "idle2v15",
                               7: "idle2v25", 15: "u_a_especial02",
                               17: "a_idle3v25", 19: "idle3v25"},
    "CLIP_ALEX_AVANCO_BAIXO_FORTE": {2: "idle2v25",
                                     4: "u_a_forte01",
                                     6: "a_idle2v25",
                                     16: "idle3v25",
                                     18: "idle3v15"},
    # sumico costas = sumico curto: diferenciar
    "CLIP_ALEX_SUMICO_COSTAS": {1: "idle2v25",
                                3: "u_a_sumico01",
                                5: "a_idle2v25", 15: "idle3v25",
                                17: "u_a_sumico02",
                                19: "a_idle3v25"},
    "CLIP_ALEX_SUMICO_CURTO": {2: "a_idle2v25", 4: "idle2v15",
                               6: "u_a_sumico03", 16: "a_idle3v25",
                               18: "idle3v15"},
    "CLIP_ALEX_AVANCO_RAPIDO": {1: "a_sumicov25",
                                3: "u_a_rapido01",
                                5: "a_sumicov25",
                                7: "a_sumicov15", 15: "idle3v25",
                                17: "idle3v15", 19: "a_idle3v25"},
    "CLIP_ALEX_CORTE_COSTAS": {1: "idle2v25", 3: "a_idle2v25",
                               6: "a_sumicov25", 15: "idle3v25",
                               17: "u_a_corte01",
                               19: "a_idle3v25"},
    "CLIP_ALEX_SOCO_PRECISO": {2: "soco2v15", 4: "u_a_soco01",
                               12: "a_soco2v25",
                               14: "u_a_soco02"},
    "CLIP_ALEX_SOCO_BAIXO": {0: "u_a_baixo01", 2: "agachar3v15",
                             4: "u_a_baixo02", 5: "agachar2v15",
                             11: "u_a_baixo03",
                             13: "a_agachar3v15"},
    "CLIP_ALEX_SOCO_AEREO": {1: "pularv15", 3: "u_a_aereo01",
                             11: "pular6v15", 13: "u_a_aereo02",
                             15: "a_pular2v25"},
    "CLIP_ALEX_CHUTE_BAIXO": {2: "chute2v15", 4: "u_a_chute01",
                              13: "a_chute2v25",
                              15: "u_a_chute02"},
    "CLIP_ALEX_RASTEIRA": {2: "agachar3v15",
                           4: "u_a_rasteira01",
                           5: "agachar2v15", 13: "a_agachar3v15",
                           15: "u_a_rasteira02"},
    "CLIP_ALEX_CHUTE_AEREO": {1: "pularv15", 3: "u_a_aereo03",
                              5: "a_pular2v25",
                              13: "u_a_aereo04", 15: "pular6v15",
                              17: "pular2v15"},
    "CLIP_ALEX_EMPURRAO_CD": {2: "m_correr2_correr3",
                              4: "u_a_empurrao01",
                              6: "a_correr2v25",
                              13: "u_a_empurrao02",
                              15: "soco2v15"},
    "CLIP_ENTRADA_ALEX": {2: "a_sumicov25", 4: "a_sumicov25",
                          9: "a_apontav25", 11: "a_apontav25",
                          16: "idle3v25", 18: "a_idle3v25",
                          21: "a_idlev25"},
    "CLIP_TAUNT_ALEX": {1: "idlev15", 5: "a_apontav25",
                        7: "u_a_taunt01", 9: "a_apontav25",
                        11: "a_apontav25", 16: "idle3v25",
                        18: "a_idle3v25", 21: "a_idlev25"},
    "CLIP_VITORIA_ALEX": {2: "idle2v15", 4: "u_a_vitoria01",
                          7: "a_sumicov25", 9: "a_sumicov25",
                          12: "a_apontav25", 14: "u_a_vitoria02",
                          16: "a_apontav25", 18: "u_a_vitoria03",
                          20: "a_apontav25", 22: "a_apontav15",
                          24: "u_a_vitoria04"},
    "CLIP_MAX_ALEX": {2: "idle2v15", 4: "u_a_max01",
                      7: "a_sumicov25", 9: "a_sumicov15",
                      11: "a_sumicov25", 18: "idle3v25",
                      20: "a_idle3v25"},
    "CLIP_IDLE_ALEX": {5: "u_a_idle01", 6: "idle2v15",
                       7: "u_a_idle02"},
    "CLIP_AGACHAR_ALEX": {2: "agachar2v15", 12: "a_agachar2v25",
                          14: "u_a_agachar_emenda"},
    "CLIP_CAIR_ALEX": {3: "cair3v15", 7: "u_a_cair01",
                       11: "u_a_cair02", 15: "cairv15",
                       17: "a_cairv25", 19: "u_a_cair03",
                       21: "cairv25", 23: "u_a_cair04"},
    "CLIP_LEVANTAR_ALEX": {2: "u_a_levantar01",
                           4: "u_a_levantar02", 8: "cair6v15",
                           12: "a_levantarv25",
                           14: "levantarv25", 17: "pular6v15"},
    # tonto: m_tonto_tonto2 (corpo duplo) e m_hit5_tonto
    # saem; warp de fonte unica u_a_tonto*
    "CLIP_TONTO_ALEX": {2: "u_a_tonto01", 3: "u_a_tonto02",
                        6: "u_a_tonto03", 7: "u_a_tonto04",
                        10: "u_a_tonto05", 11: "u_a_tonto06",
                        14: "hit5v15", 16: "a_hit5v25",
                        17: "u_a_tonto07", 19: "u_a_tonto08",
                        22: "u_a_tonto09", 23: "u_a_tonto10",
                        26: "u_a_tonto01", 27: "u_a_tonto02",
                        30: "u_a_tonto03", 31: "u_a_tonto04",
                        34: "u_a_tonto05", 35: "u_a_tonto06"},
    "CLIP_BLOQUEAR_ALEX": {5: "bloquearv15", 6: "a_bloquearv25",
                           11: "bloquear2v15"},
    "CLIP_BLOQUEAR_AGACHADO_ALEX": {2: "agachar3v15",
                                    4: "a_agachar3v25",
                                    11: "agachar2v15"},
    # m_esquiva3_agachar2 (fantasma) sai do rolamento
    "CLIP_ROLAMENTO_ALEX": {5: "a_esquiva3v15", 7: "agachar2v15",
                            11: "a_levantarv25",
                            13: "u_a_rolamento01",
                            17: "a_agachar2v25",
                            19: "levantarv15",
                            21: "m_levantar_idle2",
                            23: "levantarv25"},
    # m_esquiva2_esquiva3/m_esquiva3_agachar2 saem
    "CLIP_ESQUIVA_ALEX": {4: "a_esquiva3v15", 6: "esquiva3v15",
                          8: "agachar2v15", 11: "a_levantarv25",
                          13: "u_a_esquiva01",
                          16: "a_agachar2v25",
                          19: "levantarv15",
                          21: "levantarv25", 25: "idle2v15",
                          26: "a_idle2v25"},
    "CLIP_REC_AEREA_ALEX": {3: "hit4v15", 6: "agachar2v15",
                            10: "pular4v15", 14: "pular6v15",
                            16: "a_pular6v25"},
    "CLIP_DASH_TRAS_ALEX": {5: "a_esquiva4v15", 6: "u_a_dash01",
                            10: "agachar2v15", 11: "idle2v15"},
    "CLIP_DASH_FRENTE_ALEX": {4: "dash2v15", 6: "u_a_dash02"},
    "CLIP_VIRAR_ALEX": {4: "virar2v15", 7: "idle2v15"},
    "CLIP_VIRAR_AGACHADO_ALEX": {4: "u_a_virarag01",
                                 5: "a_agachar3v15",
                                 7: "a_agacharv15"},
    "CLIP_VIRAR_DEFESA_ALEX": {4: "u_a_virar01",
                               5: "bloquear2v15",
                               6: "u_a_virar02",
                               7: "a_bloquearv15"},
    # virar corrida = corrida inicio: diferenciar
    "CLIP_VIRAR_CORRIDA_ALEX": {6: "u_a_correr01",
                                7: "a_correr2v15",
                                8: "u_a_correr02",
                                9: "u_a_correr03"},
    "CLIP_CORRIDA_INICIO_ALEX": {6: "correr6v15",
                                 7: "a_correr2v15",
                                 8: "a_correr6v15",
                                 9: "a_correr2v25"},
    "CLIP_PRE_PULO_ALEX": {1: "agachar2", 4: "pular3v15"},
    "CLIP_POUSO_ALEX": {3: "pular5v15", 5: "u_a_pouso01",
                        9: "idle2v15", 10: "a_idle2v25"},
    "CLIP_POUSO_ANDAR_ALEX": {3: "pular5v15", 5: "u_a_pouso01"},
    "CLIP_POUSO_AGACHADO_ALEX": {3: "pular5v15",
                                 9: "agacharv15",
                                 10: "a_agacharv25"},
    "CLIP_POUSO_CORRIDA_ALEX": {3: "pular5v15",
                                4: "u_a_pouso01"},
    "CLIP_ENTRAR_GUARDA_ALEX": {6: "u_a_entrar01",
                                7: "a_bloquearv15"},
    "CLIP_ENTRAR_GUARDA_AGACHADO_ALEX":
        {5: "agachar3v15", 6: "a_agachar3v25",
         7: "u_a_entrarag01"},
    "CLIP_SAIR_GUARDA_AGACHADO_ALEX": {6: "agachar2v15",
                                       7: "a_agachar2v25"},
    "CLIP_APANHAR_ALEX": {6: "hitv15", 13: "hit6v15",
                          14: "a_hit6v25"},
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
        "CLIP_ANDAR_TRAS_ALEX", "andarTrasAlex",
        espelho("CLIP_ANDAR_ALEX",
                [f"u_a_andartras{i + 1:02d}" for i in range(12)]),
        True,
        "// 0.175.0 ANDAR PRA TRAS dele: guarda de\n"
        "// bracos cruzados (tronco do bloquear2) com\n"
        "// pernas do passo -- composite derivado\n"
        "// declarado, nao desenho a mao. 12 slots/30\n"
        "// ticks do andar; caixa le o bloquear antigo\n"
        "// (caixaHurtMundo), fase do passo decrescente."))
    novos.append(clip_texto(
        "CLIP_IMPACTO_GUARDA_ALEX", "impactoGuardaAlex",
        espelho("CLIP_BLOQUEAR_ALEX", IMPACTO), False,
        "// 0.175.0 IMPACTO NA GUARDA dele: recoil do\n"
        "// bloqueioT com sequencia propria, espelho do\n"
        "// bloquear por indice (ticks/hurt/dx iguais),\n"
        "// 13 poses distintas derivadas declaradas."))
    novos.append(clip_texto(
        "CLIP_IMPACTO_GUARDA_AGACHADO_ALEX",
        "impactoGuardaAgachadoAlex",
        espelho("CLIP_BLOQUEAR_AGACHADO_ALEX", IMPACTO_AG),
        False,
        "// 0.175.0 IMPACTO NA GUARDA BAIXA dele:\n"
        "// idem em pe, espelho do bloquear agachado\n"
        "// por indice, 13 poses distintas."))
    novos.append(clip_texto(
        "CLIP_DERROTA_ALEX", "derrotaAlex",
        espelho_trocas("CLIP_CAIR_ALEX", DERROTA_TROCAS), False,
        "// 0.175.0 DERROTA dele: caido sem vida assenta\n"
        "// respirando no chao (u_a_derrota* derivados)\n"
        "// e segura o cair final; espelho do cair por\n"
        "// indice (ticks/hurt/dx iguais)."))
    ancora = clips["CLIP_CORRIDA_INICIO_PARADO_ALEX"]
    fim = src.index("\n", ancora[2]) + 1
    src = src[:fim] + "\n".join(novos) + src[fim:]

    # --- trocas de pose por indice (de tras pra frente)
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

    # --- CLIPS_ANIM
    src = trocar(src, "    CLIP_CORRIDA_INICIO_PARADO_ALEX,\n",
                 "    CLIP_CORRIDA_INICIO_PARADO_ALEX,\n"
                 "    CLIP_ANDAR_TRAS_ALEX,\n"
                 "    CLIP_IMPACTO_GUARDA_ALEX,\n"
                 "    CLIP_IMPACTO_GUARDA_AGACHADO_ALEX,\n"
                 "    CLIP_DERROTA_ALEX,\n")

    # --- selecao: derrota no caido sem vida
    src = trocar(src,
                 "                else if (soloNuscas) CLIP_CAIR_NUSCAS else if (soloAlex) CLIP_CAIR_ALEX",
                 "                else if (soloNuscas) CLIP_CAIR_NUSCAS else if (soloAlex &&\n"
                 "                    l.vida <= 0f)\n"
                 "                CLIP_DERROTA_ALEX\n"
                 "                else if (soloAlex) CLIP_CAIR_ALEX")

    # --- selecao: impacto na guarda (bloqueioT e a 1a
    # ocorrencia; o loop de guarda parado vem depois)
    src = trocar(src,
                 "                l.agachado && soloAlex ->\n"
                 "                    CLIP_BLOQUEAR_AGACHADO_ALEX",
                 "                l.agachado && soloAlex ->\n"
                 "                    CLIP_IMPACTO_GUARDA_AGACHADO_ALEX")
    src = trocar(src,
                 "                soloAlex -> CLIP_BLOQUEAR_ALEX\n",
                 "                soloAlex ->\n"
                 "                    CLIP_IMPACTO_GUARDA_ALEX\n")

    # --- selecao: andar pra tras defendendo (depois do
    # Nuscas, antes do loop de guarda parado)
    src = trocar(src,
                 "            return Triple(\n"
                 "                CLIP_ANDAR_TRAS_NUSCAS, i, f)\n"
                 "        }\n"
                 "        if (l.defendendo) {\n",
                 "            return Triple(\n"
                 "                CLIP_ANDAR_TRAS_NUSCAS, i, f)\n"
                 "        }\n"
                 "        if (soloAlex && l.defendendo &&\n"
                 "                !l.agachado && l.andando != 0 &&\n"
                 "                l.andando != l.virado) {\n"
                 "            // 0.175.0 recuando em guarda: passo\n"
                 "            // pra tras dele (fase decrescente),\n"
                 "            // sem deslizar no loop de bloquear\n"
                 "            val (i, f) = indicePassoFrac(\n"
                 "                CLIP_ANDAR_TRAS_ALEX,\n"
                 "                l.fasePasso)\n"
                 "            return Triple(\n"
                 "                CLIP_ANDAR_TRAS_ALEX, i, f)\n"
                 "        }\n"
                 "        if (l.defendendo) {\n")

    # --- caixa do andar pra tras = bloquear antigo
    src = trocar(src,
                 "            // 0.85.0 dash tras so visual: hurtbox e a\n",
                 "            // 0.175.0 andar pra tras so visual:\n"
                 "            // hurtbox+dx do loop de bloquear\n"
                 "            // antigo, identicos por tick\n"
                 "            \"andarTrasAlex\" -> {\n"
                 "                quadro = CLIP_BLOQUEAR_ALEX\n"
                 "                    .quadros[indiceLoopFrac(\n"
                 "                        CLIP_BLOQUEAR_ALEX,\n"
                 "                        ritmoAnim(l) * 0.7f).first]\n"
                 "                quadro.hurt\n"
                 "            }\n"
                 "            // 0.85.0 dash tras so visual: hurtbox e a\n")

    # --- ease: andarTras/impacto/derrota nos grupos-base
    src = trocar(src,
                 '                clip.nome == "andarTrasNuscas" ||',
                 '                clip.nome == "andarTrasNuscas" ||\n'
                 '                clip.nome == "andarTrasAlex" ||')
    src = trocar(src,
                 '                clip.nome == "impactoGuardaNuscas" ||\n',
                 '                clip.nome == "impactoGuardaNuscas" ||\n'
                 '                clip.nome == "impactoGuardaAlex" ||\n'
                 '                clip.nome ==\n'
                 '                    "impactoGuardaAgachadoAlex" ||\n')
    src = trocar(src,
                 '                clip.nome == "derrotaNuscas" ||\n',
                 '                clip.nome == "derrotaNuscas" ||\n'
                 '                clip.nome == "derrotaAlex" ||\n')

    # --- fatorPose u_a_*
    linhas_fator = ["        // 0.175.0 derivados u_a_* do Alex:"
                    " fator",
                    "        // interpolado das fontes (altura"
                    " nao salta)"]
    for nome in sorted(FATORES):
        linhas_fator.append(f'        "{nome}" -> '
                            f'{FATORES[nome]:.3f}f')
    src = trocar(src, '        "u_n_vitoria03" -> 0.980f\n'
                 '        else -> 1f\n',
                 '        "u_n_vitoria03" -> 0.980f\n' +
                 "\n".join(linhas_fator) + "\n        else -> 1f\n")

    # --- preload u_a_* (ordem de uso na luta)
    ordem = ([f"u_a_andartras{i + 1:02d}" for i in range(12)] +
             ["u_a_imp01", "u_a_imp02", "u_a_impag01",
              "u_a_impag02", "u_a_especial01", "u_a_especial02",
              "u_a_agachar_emenda",
              "u_a_levantar01", "u_a_levantar02",
              "u_a_cair01", "u_a_cair02",
              "u_a_cair03", "u_a_cair04"] +
             [f"u_a_derrota{i + 1:02d}" for i in range(7)] +
             [f"u_a_tonto{i + 1:02d}" for i in range(10)] +
             ["u_a_idle01", "u_a_idle02", "u_a_dash01",
              "u_a_dash02", "u_a_pouso01", "u_a_virar01",
              "u_a_virar02", "u_a_virarag01", "u_a_entrar01",
              "u_a_entrarag01", "u_a_correr01", "u_a_correr02",
              "u_a_correr03", "u_a_esquiva01", "u_a_rolamento01",
              "u_a_baixo01", "u_a_baixo02", "u_a_baixo03",
              "u_a_rasteira01", "u_a_rasteira02",
              "u_a_empurrao01", "u_a_empurrao02",
              "u_a_soco01", "u_a_soco02",
              "u_a_chute01", "u_a_chute02",
              "u_a_aereo01", "u_a_aereo02", "u_a_aereo03",
              "u_a_aereo04", "u_a_forte01",
              "u_a_sumico01", "u_a_sumico02", "u_a_sumico03",
              "u_a_rapido01", "u_a_corte01",
              "u_a_taunt01", "u_a_vitoria01", "u_a_vitoria02",
              "u_a_vitoria03", "u_a_vitoria04", "u_a_max01"])
    assert set(ordem) == set(FATORES), (
        set(FATORES) - set(ordem), set(ordem) - set(FATORES))
    linhas_pre = ["        // 0.175.0 derivados u_a_* (andar tras/"
                  "impacto",
                  "        // primeiro: uso constante na luta)"]
    for i in range(0, len(ordem), 4):
        linhas_pre.append("        " + ", ".join(
            f'"{n}"' for n in ordem[i:i + 4]) + ",")
    src = trocar(src,
                 '        "a_virar2v25", "a_virarv25")',
                 '        "a_virar2v25", "a_virarv25",\n' +
                 "\n".join(linhas_pre)[:-1] + ")")

    # --- versao
    src = trocar(src, 'VERSAO_JOGO = "0.174.0"',
                 'VERSAO_JOGO = "0.175.0"')
    open(KT, "w", encoding="utf-8").write(src)
    gradle = open(GRADLE, encoding="utf-8").read()
    gradle = gradle.replace("versionCode = 238", "versionCode = 239")
    gradle = gradle.replace('versionName = "0.174.0"',
                            'versionName = "0.175.0"')
    open(GRADLE, "w", encoding="utf-8").write(gradle)
    print("MainActivity + gradle 0.175.0 aplicados")


if __name__ == "__main__":
    gerar_sprites()
    aplicar()
