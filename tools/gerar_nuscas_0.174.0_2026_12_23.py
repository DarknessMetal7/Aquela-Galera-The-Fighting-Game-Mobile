#!/usr/bin/env python3
"""Aquela Galera - The Fighting Game / Mobile 0.174.0 (2026-12-23).

Nuscas (so ele, so Mobile), mesmo metodo honesto das
rodadas Darkness 0.172.0 e Batuta 0.173.0: intermediarios
DERIVADOS declarados (morph/composite das poses aprovadas
dele + variantes v15/v25 ja existentes na pasta dele --
prefixos reais conferidos: n_* e variantes sem prefixo --
NAO e desenho a mao quadro a quadro, NAO e igual ao
video, NAO declara pronto, sem subir/sem CI/sem link):

Auditoria antes (57 clips dele, 836 slots, 922 ticks,
soma de distintas por clip 516): nenhuma repeticao
consecutiva de pose; unica emenda de loop repetida era
o agachar (primeiro=ultimo=agachar2). Piores razoes de
poses distintas: tonto 6/36, soco baixo 5/16, rasteira
6/18, empurrao CD 7/18, taunt 9/22, soco giratorio 7/16,
chute aereo 8/18, soco aereo 8/16, cair 13/26, rolamento
12/24, virar defesa 4/8, giros 11/21, agachar 8/15,
vitoria 14/26, bloquear(-agachado) 7/13, MAX 13/22,
esquiva 16/27, levantar 12/20, corrida inicio/virar
corrida 6/10, pre-pulo 3/5, idle 5/8. Andar/correr
12/12 e pular 16/16 ja estavam distintos. Faltavam, como
faltavam pro Darkness/Batuta: andar pra tras em guarda,
impacto na guarda (pe/agachado) e derrota. Especial:
o ataque 3 dele (Giro Troca Lado) JA tem clip proprio
(CLIP_NUSCAS_GIRO_TROCA_LADO), mas a sequencia de poses
era identica a de 5 outros golpes (forte 5, muda lado 6,
avancando 7, recuo 8, Samambaia Total 10; so os args
mudavam) -- sem inventar clip novo, o startup/
recuperacao dele ganha poses proprias u_n_especial*
(ativo identico), dedicando o especial de verdade.

- CLIP_ANDAR_TRAS_NUSCAS (12 slots/30 ticks, espelho
  do andar): recuar defendendo com guarda de bracos
  cruzados (tronco do bloquear2) + pernas do passo,
  fase decrescente. Caixa le o bloquear antigo.
- CLIP_IMPACTO_GUARDA_NUSCAS e _AGACHADO (13/13 cada,
  espelho dos bloquear, 13 poses distintas): recoil no
  bloqueioT; loop de guarda parado segue o de antes
  (tambem ganhou variantes distintas).
- CLIP_DERROTA_NUSCAS (26 slots/36 ticks, espelho do
  cair): caido com vida 0 assenta na derrota dele.
- Meios distintos nos piores clips (tonto, baixos,
  empurrao, taunt/vitoria/MAX/entrada, cair, levantar,
  esquiva/rolamento, idle, dash frente/tras, pre-pulo,
  pousos, virar defesa/agachado, entrar/sair guarda,
  corrida inicio, golpes startup/recuperacao -- ativo
  intacto) e emenda do agachar corrigida.

Nenhum tick/hitbox/hurt/dx de slot existente muda: nos
clips mexidos so o NOME da pose muda por indice; nos
novos, ticks/hurt/dx espelham o clip-base por indice.
fatorPose u_n_* = interpolacao das fontes; u_n_* entram
no preload do Nuscas (ordem de uso).

Uso: python3 tools/gerar_nuscas_0.174.0_2026_12_23.py
(idempotente: religa o MainActivity a partir do backup
0.173.0; PNG u_n_* ja gerados nao sao regerados)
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
BAK = os.path.join(AQUI, "MainActivity-antes-0.174.0-"
                   "nuscas-2026-12-23.kt.bak")
GRADLE = os.path.join(RAIZ, "app/build.gradle.kts")
SKIN = os.path.join(RAIZ, "app/src/main/assets/sprites/nuscas/skin1")

spec = importlib.util.spec_from_file_location(
    "morphs", os.path.join(AQUI, "gerar_morphs_fluidez_2026_12_22.py"))
morphs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(morphs)


def caminho(nome):
    return os.path.join(SKIN, nome + ".png")


# ---------- sprites derivados u_n_* ----------
ANDAR_SEQ = ["andar", "m_andar_andar2", "andar2",
             "m_andar2_andar3", "andar3", "m_andar3_andar4",
             "andar4", "m_andar4_andar5", "andar5",
             "m_andar5_andar6", "andar6", "m_andar6_andar"]

# nome -> (fonteA, fonteB, t) morph declarado
MORPHS = {
    "u_n_imp01": ("bloquear", "n_bloquearv15", 0.50),
    "u_n_imp02": ("bloquear2", "n_bloquear2v15", 0.50),
    "u_n_impag01": ("agachar3", "n_agachar3v15", 0.50),
    "u_n_impag02": ("agachar", "n_agacharv15", 0.50),
    "u_n_derrota01": ("cair2", "n_cair2v15", 0.35),
    "u_n_derrota02": ("cair4", "n_cair4v15", 0.50),
    "u_n_derrota03": ("cair", "n_cairv15", 0.35),
    "u_n_derrota04": ("cair", "cairv15", 0.50),
    "u_n_derrota05": ("n_cairv15", "cairv15", 0.50),
    "u_n_derrota06": ("cairv15", "cair", 0.80),
    "u_n_derrota07": ("cair", "n_cairv25", 0.50),
    "u_n_especial01": ("idle2", "n_idle2v15", 0.50),
    "u_n_especial02": ("n_giro_baixo", "n_giro_baixov15", 0.35),
    "u_n_especial03": ("idle3", "n_idle3v15", 0.50),
    "u_n_agachar_emenda": ("m_agachar2_agachar", "agachar2", 0.55),
    "u_n_levantar01": ("cair5", "n_cair5v15", 0.35),
    "u_n_levantar02": ("cair5", "cair5v15", 0.50),
    "u_n_levantar03": ("n_levantarv15", "n_levantarv25", 0.50),
    "u_n_cair01": ("cair2", "n_cair2v15", 0.65),
    "u_n_cair02": ("cair4", "n_cair4v15", 0.65),
    "u_n_cair03": ("cair", "n_cairv15", 0.65),
    "u_n_cair04": ("n_cairv15", "cairv15", 0.35),
    "u_n_tonto01": ("tonto", "hit5", 0.10),
    "u_n_tonto02": ("tonto", "hit5", 0.16),
    "u_n_tonto03": ("tonto", "hit5", 0.22),
    "u_n_tonto04": ("tonto", "hit5", 0.28),
    "u_n_tonto05": ("tonto", "hit5", 0.34),
    "u_n_tonto06": ("tonto", "hit5", 0.40),
    "u_n_tonto07": ("tonto", "hit5", 0.46),
    "u_n_tonto08": ("tonto", "hit5", 0.52),
    "u_n_tonto09": ("tonto", "hit5", 0.58),
    "u_n_tonto10": ("hit5", "n_hit5v15", 0.50),
    "u_n_entrada01": ("n_chama", "n_chamav15", 0.50),
    "u_n_taunt01": ("n_chama", "n_chamav15", 0.35),
    "u_n_taunt02": ("n_chama", "n_chamav15", 0.65),
    "u_n_taunt03": ("n_chamav15", "n_chamav25", 0.50),
    "u_n_vitoria01": ("n_chama", "n_chamav15", 0.20),
    "u_n_vitoria02": ("n_chama", "n_chamav15", 0.80),
    "u_n_vitoria03": ("n_chamav15", "n_chamav25", 0.35),
    "u_n_max01": ("n_giro_baixo", "n_giro_baixov15", 0.50),
    "u_n_max02": ("n_giro_alto", "n_giro_altov15", 0.35),
    "u_n_max03": ("n_giro_alto", "n_giro_altov15", 0.65),
    "u_n_idle01": ("idle3", "idle2", 0.50),
    "u_n_idle02": ("idle2", "idle", 0.50),
    "u_n_dash01": ("dash", "dash2", 0.50),
    "u_n_pouso01": ("pular5", "n_pular5v15", 0.50),
    "u_n_virar01": ("bloquear3", "bloquear2", 0.50),
    "u_n_virar02": ("bloquear3", "bloquear", 0.50),
    "u_n_virarag01": ("agachar3", "n_agachar3v15", 0.65),
    "u_n_entrarag01": ("agachar3", "n_agachar3v15", 0.35),
    "u_n_entrar01": ("bloquear3", "bloquear2", 0.35),
    "u_n_correr01": ("correr6", "correr", 0.50),
    "u_n_correr02": ("correr3", "correr4", 0.50),
    "u_n_correr03": ("correr4", "correr5", 0.50),
    "u_n_esquiva01": ("levantar", "n_levantarv15", 0.50),
    "u_n_baixo01": ("agachar2", "agachar", 0.40),
    "u_n_baixo02": ("agachar2", "n_agachar2v15", 0.50),
    "u_n_rasteira01": ("agachar2", "agachar", 0.75),
    "u_n_rasteira02": ("agachar2", "n_agachar2v15", 0.35),
    "u_n_empurrao01": ("bloquear2", "n_bloquear2v15", 0.35),
    "u_n_empurrao02": ("bloquear2", "n_bloquear2v15", 0.65),
    "u_n_giratorio01": ("soco2", "n_soco2v15", 0.50),
    "u_n_giratorio02": ("soco2", "soco", 0.35),
    "u_n_aereo01": ("pular2", "n_pular2v15", 0.50),
    "u_n_aereo02": ("pular2", "pular6", 0.35),
    "u_n_aereo03": ("pular2", "n_pular2v15", 0.35),
    "u_n_aereo04": ("pular2", "pular6", 0.65),
    "u_n_rodado01": ("n_giro_baixo", "n_giro_baixov15", 0.65),
    "u_n_rodado02": ("idle3", "n_idle3v15", 0.35),
}


def _fatores_backup():
    src = open(BAK, encoding="utf-8").read()
    i = src.index("private fun fatorPose")
    trecho = src[i:src.index("else -> 1f", i)]
    return {m.group(1): float(m.group(2)) for m in
            re.finditer(r'"([^"]+)"\s*->\s*([\d.]+)f', trecho)}


_FB = _fatores_backup()
# fatorPose u_n_* = interpolacao linear das fontes
# (altura nao salta); andar-tras entre andar (1,0) e
# bloquear2 (1,036)
FATORES = {nome: round((1 - t) * _FB.get(a, 1.0) +
                       t * _FB.get(b, 1.0), 3)
           for nome, (a, b, t) in MORPHS.items()}
for _i in range(12):
    FATORES[f"u_n_andartras{_i + 1:02d}"] = 1.018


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
    for nome, (a, b, _t) in MORPHS.items():
        assert os.path.exists(caminho(a)), (nome, a)
        assert os.path.exists(caminho(b)), (nome, b)
    tarefas = [(nome, "morph", dados)
               for nome, dados in MORPHS.items()]
    tarefas += [(f"u_n_andartras{i + 1:02d}", "composite", pose)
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
IMPACTO = ["bloquear", "u_n_imp01", "n_bloquearv15",
           "m_bloquear_bloquear3", "bloquear3", "bloquearv15",
           "m_bloquear2_bloquear3", "bloquear2", "u_n_imp02",
           "n_bloquear2v15", "bloquear2v15", "n_bloquear2v25",
           "bloquear2v25"]
IMPACTO_AG = ["agachar3", "u_n_impag01", "n_agachar3v15",
              "agachar3v15", "n_agachar3v25",
              "m_agachar_agachar3", "agachar", "u_n_impag02",
              "n_agacharv15", "m_agachar2_agachar",
              "agachar2", "n_agachar2v15", "agachar2v15"]
# espelho do cair: so os indices listados mudam de pose
DERROTA_TROCAS = {7: "u_n_derrota01", 11: "u_n_derrota02",
                  15: "cairv15", 16: "cairv25",
                  17: "u_n_derrota03", 19: "u_n_derrota04",
                  20: "n_cairv25", 21: "u_n_derrota05",
                  23: "u_n_derrota06", 24: "u_n_derrota07"}

# trocas de pose por indice em clips existentes
# (so o nome muda; ticks/args/caixas identicos, ativo
# dos golpes intacto)
TROCAS = {
    "CLIP_AGACHAR_NUSCAS": {2: "agachar2v15",
                            12: "n_agachar2v25",
                            14: "u_n_agachar_emenda"},
    "CLIP_LEVANTAR_NUSCAS": {2: "u_n_levantar01",
                             4: "u_n_levantar02",
                             8: "cair6v15",
                             12: "levantarv25",
                             14: "u_n_levantar03"},
    "CLIP_CAIR_NUSCAS": {7: "u_n_cair01", 11: "u_n_cair02",
                         15: "cairv15", 19: "u_n_cair03",
                         23: "u_n_cair04"},
    "CLIP_TONTO_NUSCAS": {2: "u_n_tonto01", 6: "u_n_tonto02",
                          7: "u_n_tonto07", 10: "u_n_tonto03",
                          14: "hit5v15", 16: "u_n_tonto10",
                          22: "u_n_tonto04", 23: "u_n_tonto08",
                          26: "u_n_tonto05", 30: "u_n_tonto06",
                          31: "u_n_tonto09"},
    "CLIP_ENTRADA_NUSCAS": {2: "idlev15", 6: "u_n_entrada01",
                            12: "n_giro_altov25", 20: "idlev25",
                            21: "n_idlev25"},
    "CLIP_TAUNT_NUSCAS": {2: "idlev15", 6: "u_n_taunt01",
                          8: "n_chamav25", 10: "u_n_taunt02",
                          12: "u_n_taunt03", 16: "idle3v15",
                          20: "idlev25"},
    "CLIP_VITORIA_NUSCAS": {2: "u_n_vitoria01",
                            4: "n_chamav25", 9: "idle2v15",
                            13: "n_giro_baixov25",
                            20: "u_n_vitoria02",
                            22: "u_n_vitoria03"},
    "CLIP_MAX_NUSCAS": {2: "idle2v15", 6: "u_n_max01",
                        8: "n_giro_baixov25", 11: "u_n_max02",
                        13: "n_giro_altov25", 15: "u_n_max03",
                        20: "idlev15"},
    "CLIP_IDLE_NUSCAS": {5: "u_n_idle01", 6: "idle2v15",
                         7: "u_n_idle02"},
    "CLIP_DASH_FRENTE_NUSCAS": {4: "dash2v15",
                                6: "u_n_dash01"},
    "CLIP_DASH_TRAS_NUSCAS": {6: "n_dash3v25",
                              7: "n_dash3v15",
                              10: "agachar2v15",
                              11: "n_idle2v15"},
    "CLIP_PRE_PULO_NUSCAS": {1: "agachar2", 4: "pular3v15"},
    "CLIP_POUSO_NUSCAS": {3: "pular5v15", 5: "u_n_pouso01",
                          9: "idle2v15", 10: "n_idle2v25"},
    "CLIP_POUSO_ANDAR_NUSCAS": {3: "pular5v15",
                                5: "u_n_pouso01"},
    "CLIP_POUSO_AGACHADO_NUSCAS": {3: "pular5v15",
                                   9: "agacharv15",
                                   10: "n_agacharv25"},
    "CLIP_POUSO_CORRIDA_NUSCAS": {3: "pular5v15",
                                  4: "u_n_pouso01"},
    "CLIP_VIRAR_DEFESA_NUSCAS": {4: "u_n_virar01",
                                 5: "bloquear2v15",
                                 6: "u_n_virar02",
                                 7: "n_bloquearv15"},
    "CLIP_VIRAR_AGACHADO_NUSCAS": {4: "u_n_virarag01",
                                   5: "n_agachar3v15",
                                   7: "n_agacharv15"},
    "CLIP_ENTRAR_GUARDA_AGACHADO_NUSCAS":
        {5: "agachar3v15", 6: "n_agachar3v25",
         7: "u_n_entrarag01"},
    "CLIP_ENTRAR_GUARDA_NUSCAS": {6: "u_n_entrar01",
                                  7: "n_bloquearv15"},
    "CLIP_SAIR_GUARDA_AGACHADO_NUSCAS": {6: "agachar2v15",
                                         7: "n_agachar2v25"},
    "CLIP_VIRAR_NUSCAS": {4: "virar2v15", 7: "n_idle2v15"},
    "CLIP_CORRIDA_INICIO_NUSCAS": {6: "u_n_correr01",
                                   7: "n_correr2v15",
                                   8: "u_n_correr02",
                                   9: "u_n_correr03"},
    "CLIP_VIRAR_CORRIDA_NUSCAS": {6: "u_n_correr01",
                                  7: "n_correr2v15",
                                  8: "u_n_correr02",
                                  9: "u_n_correr03"},
    "CLIP_BLOQUEAR_NUSCAS": {5: "bloquearv15",
                             6: "n_bloquearv25",
                             11: "bloquear2v15"},
    "CLIP_BLOQUEAR_AGACHADO_NUSCAS": {2: "agachar3v15",
                                      4: "n_agachar3v25",
                                      11: "agachar2v15"},
    "CLIP_APANHAR_NUSCAS": {6: "hitv15", 13: "hit6v15",
                            14: "n_hit6v25"},
    "CLIP_REC_AEREA_NUSCAS": {6: "agachar2v15",
                              10: "pular4v15",
                              14: "pular6v15",
                              16: "n_pular6v25"},
    "CLIP_ESQUIVA_NUSCAS": {12: "levantarv15",
                            18: "agachar2v15",
                            20: "levantarv25",
                            22: "u_n_esquiva01",
                            24: "idle2v15", 26: "n_idle2v25"},
    "CLIP_ROLAMENTO_NUSCAS": {8: "agachar2v15",
                              12: "levantarv15",
                              15: "esquiva3v15",
                              18: "n_agachar2v25",
                              20: "levantarv25",
                              22: "u_n_esquiva01",
                              23: "n_levantarv25"},
    "CLIP_NUSCAS_SOCO_BAIXO": {4: "u_n_baixo01",
                               5: "agachar2v15",
                               12: "n_agachar3v15",
                               14: "u_n_baixo02"},
    "CLIP_NUSCAS_RASTEIRA": {4: "u_n_rasteira01",
                             5: "agachar2v15",
                             6: "n_agachar2v25",
                             13: "n_agachar3v15",
                             15: "u_n_rasteira02"},
    "CLIP_NUSCAS_EMPURRAO_CD": {2: "bloquear2v15",
                                4: "u_n_empurrao01",
                                5: "n_bloquear2v25",
                                12: "u_n_empurrao02",
                                14: "bloquear2v25"},
    "CLIP_NUSCAS_SOCO_GIRATORIO": {2: "soco2v15",
                                   4: "u_n_giratorio01",
                                   12: "n_soco2v25",
                                   13: "u_n_giratorio02"},
    "CLIP_NUSCAS_SOCO_AEREO": {3: "pular2v15",
                               5: "u_n_aereo01",
                               11: "n_pular2v25",
                               14: "u_n_aereo02"},
    "CLIP_NUSCAS_CHUTE_AEREO": {3: "pular2v15",
                                5: "u_n_aereo03",
                                6: "n_pular2v25",
                                16: "u_n_aereo04"},
    "CLIP_NUSCAS_CHUTE_RODADO": {5: "u_n_rodado01",
                                 14: "u_n_rodado02",
                                 15: "n_idle3v25"},
    # especial (ataque 3) ja tinha clip proprio, mas a
    # sequencia de poses era a mesma de 5 outros golpes:
    # startup/recuperacao proprios, ativo (9-13) intacto
    "CLIP_NUSCAS_GIRO_TROCA_LADO": {2: "u_n_especial01",
                                    6: "u_n_especial02",
                                    8: "n_giro_baixov25",
                                    16: "u_n_especial03",
                                    18: "idle3v25"},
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
        "CLIP_ANDAR_TRAS_NUSCAS", "andarTrasNuscas",
        espelho("CLIP_ANDAR_NUSCAS",
                [f"u_n_andartras{i + 1:02d}" for i in range(12)]),
        True,
        "// 0.174.0 ANDAR PRA TRAS dele: guarda de\n"
        "// bracos cruzados (tronco do bloquear2) com\n"
        "// pernas do passo -- composite derivado\n"
        "// declarado, nao desenho a mao. 12 slots/30\n"
        "// ticks do andar; caixa le o bloquear antigo\n"
        "// (caixaHurtMundo), fase do passo decrescente."))
    novos.append(clip_texto(
        "CLIP_IMPACTO_GUARDA_NUSCAS", "impactoGuardaNuscas",
        espelho("CLIP_BLOQUEAR_NUSCAS", IMPACTO), False,
        "// 0.174.0 IMPACTO NA GUARDA dele: recoil do\n"
        "// bloqueioT com sequencia propria, espelho do\n"
        "// bloquear por indice (ticks/hurt/dx iguais),\n"
        "// 13 poses distintas derivadas declaradas."))
    novos.append(clip_texto(
        "CLIP_IMPACTO_GUARDA_AGACHADO_NUSCAS",
        "impactoGuardaAgachadoNuscas",
        espelho("CLIP_BLOQUEAR_AGACHADO_NUSCAS", IMPACTO_AG),
        False,
        "// 0.174.0 IMPACTO NA GUARDA BAIXA dele:\n"
        "// idem em pe, espelho do bloquear agachado\n"
        "// por indice, 13 poses distintas."))
    novos.append(clip_texto(
        "CLIP_DERROTA_NUSCAS", "derrotaNuscas",
        espelho_trocas("CLIP_CAIR_NUSCAS", DERROTA_TROCAS), False,
        "// 0.174.0 DERROTA dele: caido sem vida assenta\n"
        "// respirando no chao (u_n_derrota* derivados)\n"
        "// e segura o cair final; espelho do cair por\n"
        "// indice (ticks/hurt/dx iguais)."))
    ancora = clips["CLIP_CORRIDA_INICIO_PARADO_NUSCAS"]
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
    src = trocar(src, "    CLIP_CORRIDA_INICIO_PARADO_NUSCAS,\n",
                 "    CLIP_CORRIDA_INICIO_PARADO_NUSCAS,\n"
                 "    CLIP_ANDAR_TRAS_NUSCAS,\n"
                 "    CLIP_IMPACTO_GUARDA_NUSCAS,\n"
                 "    CLIP_IMPACTO_GUARDA_AGACHADO_NUSCAS,\n"
                 "    CLIP_DERROTA_NUSCAS,\n")

    # --- selecao: derrota no caido sem vida
    src = trocar(src,
                 "                else if (soloBatuta) CLIP_CAIR_BATUTA else if (soloNuscas) CLIP_CAIR_NUSCAS",
                 "                else if (soloBatuta) CLIP_CAIR_BATUTA else if (soloNuscas &&\n"
                 "                    l.vida <= 0f)\n"
                 "                CLIP_DERROTA_NUSCAS\n"
                 "                else if (soloNuscas) CLIP_CAIR_NUSCAS")

    # --- selecao: impacto na guarda (bloqueioT e a 1a
    # ocorrencia; o loop de guarda parado vem depois)
    src = trocar(src,
                 "                l.agachado && soloNuscas ->\n"
                 "                    CLIP_BLOQUEAR_AGACHADO_NUSCAS",
                 "                l.agachado && soloNuscas ->\n"
                 "                    CLIP_IMPACTO_GUARDA_AGACHADO_NUSCAS")
    src = trocar(src,
                 "                soloNuscas -> CLIP_BLOQUEAR_NUSCAS\n",
                 "                soloNuscas ->\n"
                 "                    CLIP_IMPACTO_GUARDA_NUSCAS\n")

    # --- selecao: andar pra tras defendendo (depois do
    # Batuta, antes do loop de guarda parado)
    src = trocar(src,
                 "            return Triple(\n"
                 "                CLIP_ANDAR_TRAS_BATUTA, i, f)\n"
                 "        }\n"
                 "        if (l.defendendo) {\n",
                 "            return Triple(\n"
                 "                CLIP_ANDAR_TRAS_BATUTA, i, f)\n"
                 "        }\n"
                 "        if (soloNuscas && l.defendendo &&\n"
                 "                !l.agachado && l.andando != 0 &&\n"
                 "                l.andando != l.virado) {\n"
                 "            // 0.174.0 recuando em guarda: passo\n"
                 "            // pra tras dele (fase decrescente),\n"
                 "            // sem deslizar no loop de bloquear\n"
                 "            val (i, f) = indicePassoFrac(\n"
                 "                CLIP_ANDAR_TRAS_NUSCAS,\n"
                 "                l.fasePasso)\n"
                 "            return Triple(\n"
                 "                CLIP_ANDAR_TRAS_NUSCAS, i, f)\n"
                 "        }\n"
                 "        if (l.defendendo) {\n")

    # --- caixa do andar pra tras = bloquear antigo
    src = trocar(src,
                 "            // 0.85.0 dash tras so visual: hurtbox e a\n",
                 "            // 0.174.0 andar pra tras so visual:\n"
                 "            // hurtbox+dx do loop de bloquear\n"
                 "            // antigo, identicos por tick\n"
                 "            \"andarTrasNuscas\" -> {\n"
                 "                quadro = CLIP_BLOQUEAR_NUSCAS\n"
                 "                    .quadros[indiceLoopFrac(\n"
                 "                        CLIP_BLOQUEAR_NUSCAS,\n"
                 "                        ritmoAnim(l) * 0.7f).first]\n"
                 "                quadro.hurt\n"
                 "            }\n"
                 "            // 0.85.0 dash tras so visual: hurtbox e a\n")

    # --- ease: andarTras/impacto/derrota nos grupos-base
    src = trocar(src,
                 '                clip.nome == "andarTrasBatuta" ||',
                 '                clip.nome == "andarTrasBatuta" ||\n'
                 '                clip.nome == "andarTrasNuscas" ||')
    src = trocar(src,
                 '                clip.nome == "impactoGuardaBatuta" ||\n',
                 '                clip.nome == "impactoGuardaBatuta" ||\n'
                 '                clip.nome == "impactoGuardaNuscas" ||\n'
                 '                clip.nome ==\n'
                 '                    "impactoGuardaAgachadoNuscas" ||\n')
    src = trocar(src,
                 '                clip.nome == "derrotaBatuta" ||\n',
                 '                clip.nome == "derrotaBatuta" ||\n'
                 '                clip.nome == "derrotaNuscas" ||\n')

    # --- fatorPose u_n_*
    linhas_fator = ["        // 0.174.0 derivados u_n_* do Nuscas:"
                    " fator",
                    "        // interpolado das fontes (altura"
                    " nao salta)"]
    for nome in sorted(FATORES):
        linhas_fator.append(f'        "{nome}" -> '
                            f'{FATORES[nome]:.3f}f')
    src = trocar(src, '        "u_b_vitoria02" -> 1.000f\n'
                 '        else -> 1f\n',
                 '        "u_b_vitoria02" -> 1.000f\n' +
                 "\n".join(linhas_fator) + "\n        else -> 1f\n")

    # --- preload u_n_* (ordem de uso na luta)
    ordem = ([f"u_n_andartras{i + 1:02d}" for i in range(12)] +
             ["u_n_imp01", "u_n_imp02", "u_n_impag01",
              "u_n_impag02", "u_n_especial01", "u_n_especial02",
              "u_n_especial03", "u_n_agachar_emenda",
              "u_n_levantar01", "u_n_levantar02",
              "u_n_levantar03", "u_n_cair01", "u_n_cair02",
              "u_n_cair03", "u_n_cair04"] +
             [f"u_n_derrota{i + 1:02d}" for i in range(7)] +
             [f"u_n_tonto{i + 1:02d}" for i in range(10)] +
             ["u_n_idle01", "u_n_idle02", "u_n_dash01",
              "u_n_pouso01", "u_n_virar01",
              "u_n_virar02", "u_n_virarag01", "u_n_entrar01",
              "u_n_entrarag01", "u_n_correr01", "u_n_correr02",
              "u_n_correr03", "u_n_esquiva01", "u_n_baixo01",
              "u_n_baixo02", "u_n_rasteira01", "u_n_rasteira02",
              "u_n_empurrao01", "u_n_empurrao02",
              "u_n_giratorio01", "u_n_giratorio02",
              "u_n_aereo01", "u_n_aereo02", "u_n_aereo03",
              "u_n_aereo04", "u_n_rodado01", "u_n_rodado02",
              "u_n_entrada01", "u_n_taunt01", "u_n_taunt02",
              "u_n_taunt03", "u_n_vitoria01", "u_n_vitoria02",
              "u_n_vitoria03", "u_n_max01", "u_n_max02",
              "u_n_max03"])
    assert set(ordem) == set(FATORES), (
        set(FATORES) - set(ordem), set(ordem) - set(FATORES))
    linhas_pre = ["        // 0.174.0 derivados u_n_* (andar tras/"
                  "impacto",
                  "        // primeiro: uso constante na luta)"]
    for i in range(0, len(ordem), 4):
        linhas_pre.append("        " + ", ".join(
            f'"{n}"' for n in ordem[i:i + 4]) + ",")
    src = trocar(src,
                 '        "n_pularv25", "n_soco2v25", "n_socov25", '
                 '"n_virar2v25",\n        "n_virarv25")',
                 '        "n_pularv25", "n_soco2v25", "n_socov25", '
                 '"n_virar2v25",\n        "n_virarv25",\n' +
                 "\n".join(linhas_pre)[:-1] + ")")

    # --- versao
    src = trocar(src, 'VERSAO_JOGO = "0.173.0"',
                 'VERSAO_JOGO = "0.174.0"')
    open(KT, "w", encoding="utf-8").write(src)
    gradle = open(GRADLE, encoding="utf-8").read()
    gradle = gradle.replace("versionCode = 237", "versionCode = 238")
    gradle = gradle.replace('versionName = "0.173.0"',
                            'versionName = "0.174.0"')
    open(GRADLE, "w", encoding="utf-8").write(gradle)
    print("MainActivity + gradle 0.174.0 aplicados")


if __name__ == "__main__":
    gerar_sprites()
    aplicar()
