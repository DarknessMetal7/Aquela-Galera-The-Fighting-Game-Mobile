#!/usr/bin/env python3
"""Aquela Galera - The Fighting Game / Mobile 0.173.0 (2026-12-23).

Batuta (so ele, so Mobile), mesmo metodo da rodada
Darkness 0.172.0: intermediarios DERIVADOS declarados
(morph/composite das poses aprovadas dele + variantes
v15/v25 ja existentes na pasta dele -- NAO e desenho a
mao quadro a quadro, NAO e igual ao video, NAO declara
pronto, sem subir/sem CI/sem link de teste):

Auditoria antes (57 clips dele): nenhuma repeticao
consecutiva de pose; unica emenda de loop repetida era
o agachar (primeiro=ultimo). Piores razoes de poses
unicas: tonto 6/36, soco baixo 5/16, rasteira 6/18,
chute pesado/empurrao 7/18, recuo 7/16, bloquear e
bloquear agachado 7/13, cair 13/26, idle 5/8, virar
defesa 4/8, pre-pulo 3/5, pouso 6/11, corrida inicio/
virar corrida 6/10. Andar/correr 12/12 e pular 16/16
ja estavam distintos. Faltavam, como faltavam pro
Darkness: andar pra tras em guarda, impacto na guarda
(pe/agachado), derrota e especial dedicado (o Punho
Sismico reusava a sequencia do soco pesado/onda).

- CLIP_ANDAR_TRAS_BATUTA (12 slots/30 ticks, espelho
  do andar): recuar defendendo com guarda de boxe
  (tronco do bloquear2) + pernas do passo, fase
  decrescente. Caixa le o bloquear antigo.
- CLIP_IMPACTO_GUARDA_BATUTA e _AGACHADO (13/13 cada,
  espelho dos bloquear, 13 poses distintas): recoil no
  bloqueioT; loop de guarda parado segue o de antes
  (tambem ganhou variantes distintas).
- CLIP_DERROTA_BATUTA (26 slots/36 ticks, espelho do
  cair): caido com vida 0 assenta na derrota dele.
- CLIP_BATUTA_PUNHO_ESPECIAL (16/16, espelho do Punho
  Sismico, ativo/hitbox identicos): especial ataque 3
  com startup/recuperacao proprios; forte (5) e onda
  (10) seguem nos clips de antes.
- Meios distintos nos piores clips (tonto, baixos,
  cair, levantar, entrada/taunt/vitoria/MAX, idle,
  dash, pre-pulo, pouso, virar defesa, corrida inicio,
  golpes startup/recuperacao -- ativo intacto) e emenda
  do agachar corrigida.

Nenhum tick/hitbox/hurt/dx de slot existente muda: nos
clips mexidos so o NOME da pose muda por indice; nos
novos, ticks/hurt/dx espelham o clip-base por indice.
fatorPose u_b_* = interpolacao das fontes; u_b_* entram
no preload do Batuta (ordem de uso).

Uso: python3 tools/gerar_batuta_0.173.0_2026_12_23.py
(idempotente: religa o MainActivity a partir do backup
0.172.0; PNG u_b_* ja gerados nao sao regerados)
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
BAK = os.path.join(AQUI, "MainActivity-antes-0.173.0-"
                   "batuta-2026-12-23.kt.bak")
GRADLE = os.path.join(RAIZ, "app/build.gradle.kts")
SKIN = os.path.join(RAIZ, "app/src/main/assets/sprites/rodolpho/skin1")

spec = importlib.util.spec_from_file_location(
    "morphs", os.path.join(AQUI, "gerar_morphs_fluidez_2026_12_22.py"))
morphs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(morphs)


def caminho(nome):
    return os.path.join(SKIN, nome + ".png")


# ---------- sprites derivados u_b_* ----------
ANDAR_SEQ = ["andar", "m_andar_andar2", "andar2",
             "m_andar2_andar3", "andar3", "m_andar3_andar4",
             "andar4", "m_andar4_andar5", "andar5",
             "m_andar5_andar6", "andar6", "m_andar6_andar"]

# nome -> (fonteA, fonteB, t) morph declarado
MORPHS = {
    "u_b_imp01": ("bloquear", "b_bloquearv15", 0.50),
    "u_b_imp03": ("bloquear2", "b_bloquear2v15", 0.50),
    "u_b_impag01": ("agachar3", "agachar", 0.50),
    "u_b_derrota01": ("cair3", "cair2", 0.35),
    "u_b_derrota02": ("cair4", "b_cair4v15", 0.50),
    "u_b_derrota03": ("cair", "cairv15", 0.35),
    "u_b_derrota04": ("cair", "b_cairv15", 0.50),
    "u_b_derrota05": ("b_cairv15", "cairv15", 0.50),
    "u_b_derrota06": ("cairv15", "cair", 0.80),
    "u_b_derrota07": ("cair", "b_cairv25", 0.50),
    "u_b_especial01": ("idle2", "b_carga", 0.65),
    "u_b_especial02": ("b_carga", "b_cargav15", 0.50),
    "u_b_especial03": ("b_retorno", "b_retornov15", 0.50),
    "u_b_agachar_emenda": ("m_agachar2_agachar", "agachar2", 0.55),
    "u_b_levantar01": ("cair5", "b_cair5v15", 0.35),
    "u_b_levantar02": ("cair5", "cair5v15", 0.50),
    "u_b_levantar03": ("b_levantarv15", "b_levantarv25", 0.50),
    "u_b_cair01": ("cair3", "cair2", 0.65),
    "u_b_cair02": ("cair4", "cair", 0.35),
    "u_b_cair03": ("cair", "b_cairv15", 0.35),
    "u_b_cair04": ("cairv15", "b_cairv15", 0.50),
    "u_b_tonto01": ("tonto", "tonto2", 0.20),
    "u_b_tonto02": ("tonto", "tonto2", 0.35),
    "u_b_tonto03": ("tonto", "tonto2", 0.50),
    "u_b_tonto04": ("tonto", "tonto2", 0.65),
    "u_b_tonto05": ("tonto", "tonto2", 0.80),
    "u_b_tonto06": ("tonto2", "tonto", 0.45),
    "u_b_tonto07": ("tonto", "m_tonto_tonto2", 0.35),
    "u_b_tonto08": ("tonto", "m_tonto_tonto2", 0.50),
    "u_b_tonto09": ("tonto", "m_tonto_tonto2", 0.65),
    "u_b_tonto10": ("hit5", "b_hit5v15", 0.50),
    "u_b_entrada01": ("idle", "b_idlev15", 0.50),
    "u_b_taunt01": ("idle3", "b_idle3v15", 0.50),
    "u_b_vitoria01": ("idle3", "b_idle3v15", 0.35),
    "u_b_vitoria02": ("idle", "b_idlev15", 0.35),
    "u_b_max01": ("b_carga", "b_cargav15", 0.35),
    "u_b_max02": ("idle2", "b_carga", 0.50),
    "u_b_max03": ("b_cargav15", "b_carga", 0.80),
    "u_b_dash01": ("dash", "dash2", 0.50),
    "u_b_pouso01": ("pular5", "b_pular5v15", 0.50),
    "u_b_idle01": ("idle3", "idle2", 0.50),
    "u_b_idle02": ("idle2", "idle", 0.50),
    "u_b_virar01": ("bloquear2", "b_bloquear2v15", 0.20),
    "u_b_virar02": ("bloquear", "b_bloquearv15", 0.20),
    "u_b_correr01": ("correr6", "correr", 0.50),
    "u_b_correr02": ("correr3", "correr4", 0.50),
    "u_b_correr03": ("correr4", "correr5", 0.50),
    "u_b_baixo01": ("agachar3", "agachar2", 0.35),
    "u_b_baixo02": ("agachar2", "agachar3", 0.35),
    "u_b_baixo03": ("agachar3", "m_agachar3_agachar2", 0.50),
    "u_b_rasteira01": ("agachar3", "agachar2", 0.80),
    "u_b_rasteira02": ("agachar2", "agachar3", 0.55),
    "u_b_rasteira03": ("m_agachar3_agachar2", "agachar3", 0.35),
    "u_b_chute01": ("chute2", "b_chute2v15", 0.35),
    "u_b_chute02": ("chute2", "b_chute2v15", 0.65),
    "u_b_empurrao01": ("bloquear2", "b_bloquear2v15", 0.35),
    "u_b_empurrao02": ("bloquear2", "b_bloquear2v15", 0.65),
    "u_b_recuo01": ("soco2", "b_soco2v15", 0.50),
    "u_b_agarrao01": ("agachar2", "b_agachar2v15", 0.50),
    "u_b_ombrada01": ("bloquear2", "b_bloquear2v15", 0.40),
    "u_b_ombrada02": ("correr", "b_correrv15", 0.50),
    "u_b_aereo01": ("pular2", "b_pular2v15", 0.50),
    "u_b_aereo02": ("pular2", "pular2v15", 0.20),
    "u_b_aereo03": ("pular2", "b_pular2v15", 0.35),
    "u_b_aereo04": ("pular6", "pular2", 0.35),
}

FATORES = {
    "u_b_imp01": 1.016, "u_b_imp03": 1.036,
    "u_b_impag01": 0.874,
    "u_b_derrota01": 0.844, "u_b_derrota02": 0.591,
    "u_b_derrota03": 0.484, "u_b_derrota04": 0.484,
    "u_b_derrota05": 0.484, "u_b_derrota06": 0.484,
    "u_b_derrota07": 0.484,
    "u_b_especial01": 0.935, "u_b_especial02": 0.900,
    "u_b_especial03": 0.940, "u_b_agachar_emenda": 0.902,
    "u_b_levantar01": 0.550, "u_b_levantar02": 0.550,
    "u_b_levantar03": 0.805,
    "u_b_cair01": 0.808, "u_b_cair02": 0.554,
    "u_b_cair03": 0.484, "u_b_cair04": 0.484,
    "u_b_tonto10": 0.864,
    "u_b_entrada01": 1.0, "u_b_taunt01": 1.0,
    "u_b_vitoria01": 1.0, "u_b_vitoria02": 1.0,
    "u_b_max01": 0.900, "u_b_max02": 0.950, "u_b_max03": 0.900,
    "u_b_dash01": 0.819, "u_b_pouso01": 0.816,
    "u_b_idle01": 1.0, "u_b_idle02": 1.0,
    "u_b_virar01": 1.036, "u_b_virar02": 1.016,
    "u_b_correr01": 0.946, "u_b_correr02": 0.959,
    "u_b_correr03": 0.974,
    "u_b_baixo01": 0.887, "u_b_baixo02": 0.900,
    "u_b_baixo03": 0.884,
    "u_b_rasteira01": 0.900, "u_b_rasteira02": 0.887,
    "u_b_rasteira03": 0.884,
    "u_b_chute01": 0.960, "u_b_chute02": 0.960,
    "u_b_empurrao01": 1.036, "u_b_empurrao02": 1.036,
    "u_b_recuo01": 0.920, "u_b_agarrao01": 0.914,
    "u_b_ombrada01": 1.036, "u_b_ombrada02": 0.959,
    "u_b_aereo01": 0.986, "u_b_aereo02": 0.986,
    "u_b_aereo03": 0.986, "u_b_aereo04": 0.978,
}
for _i in range(1, 10):
    FATORES[f"u_b_tonto{_i:02d}"] = 1.0
for _i in range(12):
    FATORES[f"u_b_andartras{_i + 1:02d}"] = 1.018


def _norm(nome, altura=440):
    im = Image.open(caminho(nome)).convert("RGBA")
    w = max(1, round(im.width * altura / im.height))
    return im.resize((w, altura), Image.LANCZOS)


def andar_tras(pose_passo):
    """Composite declarado: tronco/guarda de boxe do
    bloquear2 + pernas do passo do andar, sem os punhos
    soltos do andar (mascara lateral de pele) e sem as
    pernas paradas do bloquear. Fragmentos removidos."""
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
    u[..., 3] *= np.clip((300 - yy) / 55, 0, 1)
    ua, aa = u[..., 3:4] / 255, a[..., 3:4] / 255
    saida = np.zeros_like(a)
    saida[..., :3] = (u[..., :3] * ua +
                      a[..., :3] * aa * (1 - ua)) / np.maximum(
                          ua + aa * (1 - ua), 1e-6)
    saida[..., 3] = np.maximum(u[..., 3], a[..., 3])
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
    alvo = 440 if fator >= 0.9 else max(200, round(440 * fator * 1.25))
    mudou = False
    if im.height > alvo + 2:
        im = im.resize((max(1, round(im.width * alvo / im.height)),
                        alvo), Image.LANCZOS)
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
    tarefas = [(nome, "morph", dados)
               for nome, dados in MORPHS.items()]
    tarefas += [(f"u_b_andartras{i + 1:02d}", "composite", pose)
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
IMPACTO = ["bloquear", "u_b_imp01", "b_bloquearv15",
           "m_bloquear_bloquear3", "bloquear3", "bloquearv15",
           "m_bloquear2_bloquear3", "bloquear2", "u_b_imp03",
           "b_bloquear2v15", "bloquear2v15", "bloquear2v25",
           "b_bloquear2v25"]
IMPACTO_AG = ["agachar3", "b_agachar3v15", "agachar3v15",
              "agachar3v25", "u_b_impag01", "m_agachar_agachar3",
              "agachar", "agacharv15", "m_agachar2_agachar",
              "agachar2", "b_agachar2v15", "agachar2v15",
              "agachar2v25"]
# espelho do cair: so os indices listados mudam de pose
DERROTA_TROCAS = {7: "u_b_derrota01", 11: "u_b_derrota02",
                  15: "cairv15", 16: "cairv25",
                  17: "u_b_derrota03", 19: "u_b_derrota04",
                  20: "b_cairv25", 21: "u_b_derrota05",
                  23: "u_b_derrota06", 24: "u_b_derrota07"}
# espelho do Punho Sismico: ativo (6-10) identico
ESPECIAL_TROCAS = {2: "u_b_especial01", 4: "u_b_especial02",
                   5: "b_cargav25", 13: "u_b_especial03"}

# trocas de pose por indice em clips existentes
# (so o nome muda; ticks/args/caixas identicos, ativo
# dos golpes intacto)
TROCAS = {
    "CLIP_AGACHAR_BATUTA": {14: "u_b_agachar_emenda"},
    "CLIP_LEVANTAR_BATUTA": {2: "u_b_levantar01",
                             4: "u_b_levantar02",
                             12: "levantarv25",
                             14: "u_b_levantar03"},
    "CLIP_CAIR_BATUTA": {7: "u_b_cair01", 11: "u_b_cair02",
                         15: "cairv15", 19: "u_b_cair03",
                         23: "u_b_cair04"},
    "CLIP_TONTO_BATUTA": {2: "u_b_tonto01", 6: "u_b_tonto02",
                          7: "u_b_tonto07", 10: "u_b_tonto03",
                          14: "hit5v15", 16: "u_b_tonto10",
                          22: "u_b_tonto04", 23: "u_b_tonto08",
                          26: "u_b_tonto05", 30: "u_b_tonto06",
                          31: "u_b_tonto09"},
    "CLIP_ENTRADA_BATUTA": {2: "idlev15", 4: "u_b_entrada01",
                            12: "b_punhov25", 17: "idle3v15",
                            20: "idlev25"},
    "CLIP_TAUNT_BATUTA": {2: "idlev15", 10: "b_punhov25",
                          16: "idle3v15", 18: "u_b_taunt01",
                          20: "idlev25"},
    "CLIP_VITORIA_BATUTA": {2: "idle3v15", 4: "u_b_vitoria01",
                            9: "idle2v15", 15: "b_punhov25",
                            20: "idlev15", 22: "u_b_vitoria02",
                            24: "idle3v25"},
    "CLIP_MAX_BATUTA": {2: "u_b_max01", 4: "b_cargav25",
                        8: "u_b_max02", 11: "u_b_max03",
                        14: "b_punhov25", 18: "idle3v15",
                        20: "idlev15"},
    "CLIP_IDLE_BATUTA": {5: "u_b_idle01", 6: "idle2v15",
                         7: "u_b_idle02"},
    "CLIP_DASH_FRENTE_BATUTA": {1: "agachar2", 4: "dash2v15",
                                6: "u_b_dash01"},
    "CLIP_PRE_PULO_BATUTA": {1: "agachar2", 4: "pular3v15"},
    "CLIP_POUSO_BATUTA": {3: "pular5v15", 5: "u_b_pouso01",
                          9: "idle2v15", 10: "b_idle2v25"},
    "CLIP_VIRAR_DEFESA_BATUTA": {4: "u_b_virar01",
                                 5: "bloquear2v15",
                                 6: "u_b_virar02"},
    "CLIP_CORRIDA_INICIO_BATUTA": {6: "u_b_correr01",
                                   7: "b_correr2v15",
                                   8: "u_b_correr02",
                                   9: "u_b_correr03"},
    "CLIP_VIRAR_CORRIDA_BATUTA": {6: "u_b_correr01",
                                  7: "b_correr2v15",
                                  8: "u_b_correr02",
                                  9: "u_b_correr03"},
    "CLIP_BLOQUEAR_BATUTA": {5: "bloquearv15", 6: "bloquearv25",
                             11: "bloquear2v15"},
    "CLIP_BLOQUEAR_AGACHADO_BATUTA": {2: "agachar3v15",
                                      4: "agachar3v25",
                                      11: "agachar2v15"},
    "CLIP_APANHAR_BATUTA": {6: "hitv15", 13: "hit6v15",
                            14: "b_hit6v25"},
    "CLIP_APANHAR_AEREO_BATUTA": {2: "hit4v15"},
    "CLIP_ESQUIVA_BATUTA": {16: "agachar2v15", 18: "agachar2v25",
                            20: "levantarv15", 22: "levantarv25",
                            26: "idle2v15"},
    "CLIP_ROLAMENTO_BATUTA": {16: "agachar2v15",
                              18: "agachar2v25",
                              20: "levantarv15",
                              22: "levantarv25",
                              23: "b_levantarv25"},
    "CLIP_BATUTA_SOCO_BAIXO": {3: "u_b_baixo01",
                               4: "agachar2v15",
                               11: "u_b_baixo02",
                               13: "u_b_baixo03",
                               14: "agachar2v25"},
    "CLIP_BATUTA_RASTEIRA": {3: "u_b_rasteira01",
                             4: "agachar2v15",
                             12: "u_b_rasteira02",
                             14: "u_b_rasteira03",
                             15: "agachar2v25"},
    "CLIP_BATUTA_CHUTE_PESADO": {2: "chute2v15",
                                 4: "u_b_chute01",
                                 12: "chute2v25",
                                 14: "u_b_chute02"},
    "CLIP_BATUTA_EMPURRAO_CD": {2: "bloquear2v15",
                                4: "u_b_empurrao01",
                                12: "bloquear2v25",
                                14: "u_b_empurrao02"},
    "CLIP_BATUTA_RECUO_GUARDA": {2: "soco2v15",
                                 4: "u_b_recuo01",
                                 12: "bloquear2v15",
                                 13: "b_bloquear2v25"},
    "CLIP_BATUTA_AGARRAO_FORTE": {2: "agachar2v15",
                                  4: "u_b_agarrao01",
                                  13: "especial2v15"},
    "CLIP_BATUTA_OMBRADA": {2: "bloquear2v15",
                            4: "u_b_ombrada01",
                            13: "u_b_ombrada02"},
    "CLIP_BATUTA_SOCO_AEREO": {3: "pular2v15",
                               5: "u_b_aereo01",
                               11: "pular2v25",
                               14: "u_b_aereo02"},
    "CLIP_BATUTA_CHUTE_AEREO": {3: "pular2v15",
                                5: "u_b_aereo03",
                                12: "pular2v25",
                                15: "u_b_aereo04",
                                16: "b_pular2v25"},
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
        "CLIP_ANDAR_TRAS_BATUTA", "andarTrasBatuta",
        espelho("CLIP_ANDAR_BATUTA",
                [f"u_b_andartras{i + 1:02d}" for i in range(12)]),
        True,
        "// 0.173.0 ANDAR PRA TRAS dele: guarda de\n"
        "// boxe (tronco do bloquear2) com pernas do\n"
        "// passo -- composite derivado declarado, nao\n"
        "// desenho a mao. 12 slots/30 ticks do andar;\n"
        "// caixa le o bloquear antigo (caixaHurtMundo),\n"
        "// fase do passo decrescente."))
    novos.append(clip_texto(
        "CLIP_IMPACTO_GUARDA_BATUTA", "impactoGuardaBatuta",
        espelho("CLIP_BLOQUEAR_BATUTA", IMPACTO), False,
        "// 0.173.0 IMPACTO NA GUARDA dele: recoil do\n"
        "// bloqueioT com sequencia propria, espelho do\n"
        "// bloquear por indice (ticks/hurt/dx iguais),\n"
        "// 13 poses distintas derivadas declaradas."))
    novos.append(clip_texto(
        "CLIP_IMPACTO_GUARDA_AGACHADO_BATUTA",
        "impactoGuardaAgachadoBatuta",
        espelho("CLIP_BLOQUEAR_AGACHADO_BATUTA", IMPACTO_AG),
        False,
        "// 0.173.0 IMPACTO NA GUARDA BAIXA dele:\n"
        "// idem em pe, espelho do bloquear agachado\n"
        "// por indice, 13 poses distintas."))
    novos.append(clip_texto(
        "CLIP_DERROTA_BATUTA", "derrotaBatuta",
        espelho_trocas("CLIP_CAIR_BATUTA", DERROTA_TROCAS), False,
        "// 0.173.0 DERROTA dele: caido sem vida assenta\n"
        "// respirando no chao (u_b_derrota* derivados)\n"
        "// e segura o cair final; espelho do cair por\n"
        "// indice (ticks/hurt/dx iguais)."))
    novos.append(clip_texto(
        "CLIP_BATUTA_PUNHO_ESPECIAL", "batutaPunhoEspecial",
        espelho_trocas("CLIP_BATUTA_PUNHO_SISMICO",
                       ESPECIAL_TROCAS), False,
        "// 0.173.0 ESPECIAL dedicado dele (ataque 3):\n"
        "// startup/recuperacao proprios, espelho do\n"
        "// Punho Sismico por indice -- ativo/hitbox/\n"
        "// ticks identicos. Derivado declarado."))
    ancora = clips["CLIP_CORRIDA_INICIO_PARADO_BATUTA"]
    fim = src.index("\n", ancora[2]) + 1
    src = src[:fim] + "\n".join(novos) + src[fim:]

    # --- trocas de pose por indice (de tras pra frente)
    clips = parse_clips(src)
    edicoes = []
    for var, trocas in TROCAS.items():
        quadros = clips[var][3]
        for idx, pose in trocas.items():
            q = quadros[idx]
            edicoes.append((q[3], q[4], texto_quadro(q, pose)))
    for ini, fim_e, texto in sorted(edicoes, reverse=True):
        src = src[:ini] + texto + src[fim_e:]

    # --- CLIPS_ANIM
    src = trocar(src, "    CLIP_CORRIDA_INICIO_PARADO_BATUTA,\n",
                 "    CLIP_CORRIDA_INICIO_PARADO_BATUTA,\n"
                 "    CLIP_ANDAR_TRAS_BATUTA,\n"
                 "    CLIP_IMPACTO_GUARDA_BATUTA,\n"
                 "    CLIP_IMPACTO_GUARDA_AGACHADO_BATUTA,\n"
                 "    CLIP_DERROTA_BATUTA,\n"
                 "    CLIP_BATUTA_PUNHO_ESPECIAL,\n")

    # --- selecao: derrota no caido sem vida
    src = trocar(src,
                 "                CLIP_CAIR_DARKNESS else if (soloBatuta) CLIP_CAIR_BATUTA",
                 "                CLIP_CAIR_DARKNESS else if (soloBatuta &&\n"
                 "                    l.vida <= 0f)\n"
                 "                CLIP_DERROTA_BATUTA\n"
                 "                else if (soloBatuta) CLIP_CAIR_BATUTA")

    # --- selecao: especial dedicado (ataque 3)
    src = trocar(src,
                 "                batutaSolo && l.ataque == 3 ->\n"
                 "                    CLIP_BATUTA_PUNHO_SISMICO",
                 "                // 0.173.0 especial dedicado\n"
                 "                batutaSolo && l.ataque == 3 ->\n"
                 "                    CLIP_BATUTA_PUNHO_ESPECIAL")

    # --- selecao: impacto na guarda (bloqueioT e a 1a
    # ocorrencia; o loop de guarda parado vem depois)
    src = trocar(src,
                 "                l.agachado && soloBatuta ->\n"
                 "                    CLIP_BLOQUEAR_AGACHADO_BATUTA",
                 "                l.agachado && soloBatuta ->\n"
                 "                    CLIP_IMPACTO_GUARDA_AGACHADO_BATUTA")
    src = trocar(src,
                 "                soloBatuta -> CLIP_BLOQUEAR_BATUTA\n",
                 "                soloBatuta ->\n"
                 "                    CLIP_IMPACTO_GUARDA_BATUTA\n")

    # --- selecao: andar pra tras defendendo (depois do
    # dele, antes do loop de guarda parado)
    src = trocar(src,
                 "        if (l.defendendo) {\n"
                 "            val clipDef = when {",
                 "        if (soloBatuta && l.defendendo &&\n"
                 "                !l.agachado && l.andando != 0 &&\n"
                 "                l.andando != l.virado) {\n"
                 "            // 0.173.0 recuando em guarda: passo\n"
                 "            // pra tras dele (fase decrescente),\n"
                 "            // sem deslizar no loop de bloquear\n"
                 "            val (i, f) = indicePassoFrac(\n"
                 "                CLIP_ANDAR_TRAS_BATUTA,\n"
                 "                l.fasePasso)\n"
                 "            return Triple(\n"
                 "                CLIP_ANDAR_TRAS_BATUTA, i, f)\n"
                 "        }\n"
                 "        if (l.defendendo) {\n"
                 "            val clipDef = when {")

    # --- caixa do andar pra tras = bloquear antigo
    src = trocar(src,
                 "            // 0.85.0 dash tras so visual: hurtbox e a\n",
                 "            // 0.173.0 andar pra tras so visual:\n"
                 "            // hurtbox+dx do loop de bloquear\n"
                 "            // antigo, identicos por tick\n"
                 "            \"andarTrasBatuta\" -> {\n"
                 "                quadro = CLIP_BLOQUEAR_BATUTA\n"
                 "                    .quadros[indiceLoopFrac(\n"
                 "                        CLIP_BLOQUEAR_BATUTA,\n"
                 "                        ritmoAnim(l) * 0.7f).first]\n"
                 "                quadro.hurt\n"
                 "            }\n"
                 "            // 0.85.0 dash tras so visual: hurtbox e a\n")

    # --- ease: andarTras/impacto/derrota nos grupos-base
    src = trocar(src,
                 'clip.nome == "andarTrasDarkness" ||',
                 'clip.nome == "andarTrasDarkness" ||\n'
                 '                clip.nome == "andarTrasBatuta" ||')
    src = trocar(src,
                 '                clip.nome == "impactoGuardaDarkness" ||\n',
                 '                clip.nome == "impactoGuardaDarkness" ||\n'
                 '                clip.nome == "impactoGuardaBatuta" ||\n'
                 '                clip.nome ==\n'
                 '                    "impactoGuardaAgachadoBatuta" ||\n')
    src = trocar(src,
                 '                clip.nome == "derrotaDarkness" ||\n',
                 '                clip.nome == "derrotaDarkness" ||\n'
                 '                clip.nome == "derrotaBatuta" ||\n')

    # --- fatorPose u_b_*
    linhas_fator = ["        // 0.173.0 derivados u_b_* do Batuta:"
                    " fator",
                    "        // interpolado das fontes (altura"
                    " nao salta)"]
    for nome in sorted(FATORES):
        linhas_fator.append(f'        "{nome}" -> '
                            f'{FATORES[nome]:.3f}f')
    src = trocar(src, '        "u_vitoria06" -> 1.000f\n'
                 '        else -> 1f\n',
                 '        "u_vitoria06" -> 1.000f\n' +
                 "\n".join(linhas_fator) + "\n        else -> 1f\n")

    # --- preload u_b_* (ordem de uso na luta)
    ordem = ([f"u_b_andartras{i + 1:02d}" for i in range(12)] +
             ["u_b_imp01", "u_b_imp03",
              "u_b_impag01", "u_b_especial01", "u_b_especial02",
              "u_b_especial03", "u_b_agachar_emenda",
              "u_b_levantar01", "u_b_levantar02",
              "u_b_levantar03", "u_b_cair01", "u_b_cair02",
              "u_b_cair03", "u_b_cair04"] +
             [f"u_b_derrota{i + 1:02d}" for i in range(7)] +
             [f"u_b_tonto{i + 1:02d}" for i in range(10)] +
             ["u_b_idle01", "u_b_idle02", "u_b_dash01",
              "u_b_pouso01", "u_b_virar01", "u_b_virar02",
              "u_b_correr01", "u_b_correr02", "u_b_correr03",
              "u_b_baixo01", "u_b_baixo02", "u_b_baixo03",
              "u_b_rasteira01", "u_b_rasteira02",
              "u_b_rasteira03", "u_b_chute01", "u_b_chute02",
              "u_b_empurrao01", "u_b_empurrao02", "u_b_recuo01",
              "u_b_agarrao01", "u_b_ombrada01", "u_b_ombrada02",
              "u_b_aereo01", "u_b_aereo02", "u_b_aereo03",
              "u_b_aereo04", "u_b_entrada01", "u_b_taunt01",
              "u_b_vitoria01", "u_b_vitoria02", "u_b_max01",
              "u_b_max02", "u_b_max03"])
    assert set(ordem) == set(FATORES), (
        set(FATORES) - set(ordem), set(ordem) - set(FATORES))
    linhas_pre = ["        // 0.173.0 derivados u_b_* (andar tras/"
                  "impacto",
                  "        // primeiro: uso constante na luta)"]
    for i in range(0, len(ordem), 4):
        linhas_pre.append("        " + ", ".join(
            f'"{n}"' for n in ordem[i:i + 4]) + ",")
    src = trocar(src,
                 '        "b_soco2v25", "b_socov25", "b_virar2v25", '
                 '"b_virarv25")',
                 '        "b_soco2v25", "b_socov25", "b_virar2v25", '
                 '"b_virarv25",\n' + "\n".join(linhas_pre)[:-1] + ")")

    # --- versao
    src = trocar(src, 'VERSAO_JOGO = "0.172.0"',
                 'VERSAO_JOGO = "0.173.0"')
    open(KT, "w", encoding="utf-8").write(src)
    gradle = open(GRADLE, encoding="utf-8").read()
    gradle = gradle.replace("versionCode = 236", "versionCode = 237")
    gradle = gradle.replace('versionName = "0.172.0"',
                            'versionName = "0.173.0"')
    open(GRADLE, "w", encoding="utf-8").write(gradle)
    print("MainActivity + gradle 0.173.0 aplicados")


if __name__ == "__main__":
    gerar_sprites()
    aplicar()
