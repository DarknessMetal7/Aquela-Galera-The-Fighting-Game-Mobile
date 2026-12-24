#!/usr/bin/env python3
"""Aquela Galera - The Fighting Game / Mobile 0.178.0 (2026-12-23).

Sombra (so ele, so Mobile; chefao, ultimo da ordem
Darkness->Batuta->Nuscas->Alex->Piu->Mushi->Sombra),
mesmo metodo honesto das rodadas 0.172.0-0.177.0:
intermediarios DERIVADOS declarados (morph/composite/
warp das poses aprovadas dele -- folha D: capuz escuro,
rosto preto, olhos vermelhos -- + variantes s_*v15/v25
e v15/v25 ja existentes na pasta dele. NAO e desenho a
mao quadro a quadro, NAO e igual ao video, NAO declara
pronto, sem subir/sem CI/sem link):

Auditoria antes (44 clips proprios dele, 590 slots,
660 ticks, soma de distintas por clip 379, 0 repeticao
consecutiva; jogo 459 clips): ele nao tem clips de
golpe proprios -- na luta se transforma em qualquer
personagem copiado na versao das trevas (soloSombra =
false e sombraProprio = false desde 2026-12-22, ordem
do Guigo; sem texto do que copiou), entao os golpes
dele sao os clips ja completados dos copiados e os
44 clips proprios sao o corpo encapuzado (entrada/
taunt/vitoria/MAX/corpo/transicoes). Piores: tonto
6/36, virar defesa 4/8, idle 5/8, virar/virar
agachado/entrar-sair guarda 5/8, bloquear(-agachado)
7/13, corrida inicio/virar corrida 6/10, cair 13/26,
rolamento 12/24, esquiva 15/27, entrada/MAX 11/22,
vitoria 12/26, taunt 13/22. Andar/correr/pular ja
distintos (12/12, 12/12, 16/16). Faltavam andar pra
tras em guarda, impacto na guarda (pe/agachado) e
derrota, como nos outros. Sequencias identicas:
virar corrida = corrida inicio (dele), idle = generico/
Darkness, sair guarda passo = Darkness, virar
agachado = generico/Batuta, virar defesa = generico
(diferenciados). Fantasmas pre-existentes:
m_esquiva2_esquiva3 (braco fantasma) na esquiva/
rolamento, m_tonto_tonto2 e m_hit5_tonto (pe fantasma)
no tonto -- saem; tonto ganha warp de fonte unica.
Hash duplicado pre-existente na pasta (nao mexido):
d_garra=especial, d_guarda2=especial2, idle2=vitoria2.

- CLIP_ANDAR_TRAS_SOMBRA (12/30, espelho do andar):
  recuar defendendo, tronco/guarda do bloquear2 +
  pernas do passo, fase decrescente. Caixa le o
  bloquear antigo. Composite recalibrado pro corpo
  escuro dele (sem as heuristicas de cor do Mushi,
  que apagariam o manto).
- CLIP_IMPACTO_GUARDA_SOMBRA/_AGACHADO (13/13 cada,
  espelho dos bloquear, 13 poses distintas).
- CLIP_DERROTA_SOMBRA (26/36, espelho do cair,
  sequencia propria).
- Meios distintos nos piores clips (38 clips mexidos
  so no nome da pose por indice; tonto 6->17, entrada
  11->22, MAX 11->22, taunt 13->22, vitoria 12->24,
  cair 13->23, esquiva 15->26, rolamento 12->23,
  idle 5->8 etc.) e emendas de loop sem repeticao.
- Ligacoes novas seguem o padrao soloSombra dos
  outros ramos dele; a transformacao (soloSombra =
  false) NAO muda: na luta ele segue copiando qualquer
  personagem na versao das trevas, sem texto do que
  copiou. Os clips proprios completados valem pro
  corpo encapuzado dele.

Nenhum tick/hitbox/hurt/dx de slot existente muda: so
o NOME da pose muda por indice; nos novos, ticks/args
espelham o clip-base por indice. fatorPose u_s_* =
interpolacao das fontes; u_s_* entram no preload dele.

Defeito-irmao das rodadas anteriores (clip_texto com
")" extra, 22 fechamentos corrigidos na rodada do
Mushi): este gerador usa o clip_texto corrigido e o
teste faz parse estrito de TODOS os clips +
balanceamento 0/0/0.

Conferencia visual dos 59 PNGs novos (folhas com
todos): andar-tras refeitos 2x (mao fantasma + braco
pendurado do andar vazando no composite; corte das
pernas mais baixo + pele so nos pes) e u_s_trans05
refeito como warp (morph dash3/esquiva4 cortava a
cabeca e duplicava o corpo) -- refeitos e reconferidos.

Uso: python3 tools/gerar_sombra_0.178.0_2026_12_23.py
(idempotente: religa o MainActivity a partir do backup
0.177.0; PNG u_s_* ja gerados nao sao regerados)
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
BAK = os.path.join(AQUI, "MainActivity-antes-0.178.0-"
                   "sombra-2026-12-23.kt.bak")
GRADLE = os.path.join(RAIZ, "app/build.gradle.kts")
SKIN = os.path.join(RAIZ, "app/src/main/assets/sprites/sombra/skin1")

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
    "u_s_imp01": ("bloquear", "s_bloquearv15", 0.50),
    "u_s_imp02": ("bloquear2", "s_bloquear2v15", 0.50),
    "u_s_impag01": ("agachar3", "s_agachar3v15", 0.50),
    "u_s_impag02": ("agachar", "s_agacharv15", 0.35),
    "u_s_derrota01": ("cair2", "s_cair2v15", 0.35),
    "u_s_derrota02": ("cair4", "s_cair4v15", 0.50),
    "u_s_derrota03": ("cair", "s_cairv15", 0.35),
    "u_s_derrota04": ("cair", "cairv15", 0.50),
    "u_s_derrota05": ("s_cairv15", "cairv15", 0.50),
    "u_s_derrota06": ("cairv15", "cair", 0.80),
    "u_s_derrota07": ("cair", "cairv25", 0.50),
    "u_s_idle01": ("idle", "s_idlev15", 0.50),
    "u_s_idle02": ("idle", "s_idlev25", 0.50),
    "u_s_idle2_01": ("idle2", "s_idle2v15", 0.50),
    "u_s_idle3_01": ("idle3", "s_idle3v15", 0.50),
    "u_s_bloquear3_01": ("bloquear3", "bloquear2", 0.50),
    "u_s_bloquear3_02": ("bloquear3", "bloquear", 0.35),
    "u_s_virardef01": ("bloquear2", "bloquear3", 0.50),
    "u_s_agachar01": ("agachar2", "s_agachar2v15", 0.50),
    "u_s_levantar04": ("levantar", "s_levantarv15", 0.50),
    "u_s_levantar05": ("levantar", "levantarv15", 0.50),
    "u_s_dash04": ("dash2", "s_dash2v15", 0.50),
    "u_s_correr01": ("correr6", "correr", 0.50),
    "u_s_correr02": ("correr3", "correr4", 0.50),
    "u_s_correr03": ("correr4", "correr5", 0.35),
    "u_s_pular6_01": ("pular6", "s_pular6v15", 0.50),
    "u_s_garra01": ("d_garra", "s_d_garrav15", 0.50),
    "u_s_cruzado01": ("d_cruzado2", "s_d_cruzado2v15", 0.50),
    "u_s_cruzado02": ("d_cruzado2", "s_d_cruzado2v25", 0.50),
    "u_s_vitoria01": ("vitoria", "s_vitoriav15", 0.50),
    "u_s_vitoria02": ("vitoria", "s_vitoriav25", 0.50),
    "u_s_vitoria2_01": ("vitoria2", "s_vitoria2v15", 0.50),
    "u_s_trans01": ("agachar2", "levantar", 0.50),
    "u_s_trans02": ("agachar3", "agachar2", 0.35),
    "u_s_trans03": ("agachar2", "agachar", 0.35),
    "u_s_trans04": ("agachar", "agachar3", 0.35),
}

# nome -> (fonte, graus) warp de fonte unica declarado
WARPS = {
    "u_s_tonto01": ("tonto", 1.2),
    "u_s_tonto02": ("tonto2", -1.2),
    "u_s_tonto03": ("tonto", 2.0),
    "u_s_tonto04": ("tonto2", -2.0),
    "u_s_tonto05": ("tonto", 0.7),
    "u_s_tonto06": ("tonto2", -0.7),
    "u_s_tonto07": ("tonto", 1.6),
    "u_s_tonto08": ("tonto2", -1.6),
    "u_s_tonto09": ("hit5", 1.0),
    "u_s_tonto10": ("hit5", -1.0),
    # refeito: morph dash3/esquiva4 cortava a cabeca
    "u_s_trans05": ("dash3", 1.2),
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
    FATORES[f"u_s_andartras{_i + 1:02d}"] = round(
        _FB.get("bloquear2", 1.0), 3)


def _norm(nome, altura=440):
    im = Image.open(caminho(nome)).convert("RGBA")
    w = max(1, round(im.width * altura / im.height))
    return im.resize((w, altura), Image.LANCZOS)


def andar_tras(pose_passo):
    """Composite declarado: tronco/guarda do bloquear2
    + pernas do passo do andar, sem bracos soltos do
    andar e sem pernas paradas do bloquear. Recalibrado
    pro Sombra: corpo/manto escuros por design, entao
    nada de apagar pixel escuro/cinza (heuristica do
    Mushi apagaria ele) -- so mascara por altura, pele
    lateral (braco solto do andar) e componente solto."""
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
    mascara[yy < 285] = 0  # sem tronco/braco do andar (refacao 2)
    pele = (a[..., 0] > 105) & (a[..., 0] > a[..., 2] + 28)
    lateral = (yy >= 220) & (yy < 305) & \
        (np.abs(xx - largura / 2) > 80)
    mascara[lateral & ndimage.binary_dilation(pele, iterations=3)] = 0
    mascara *= np.clip((yy - 285) / 25, 0, 1)
    # refacao: braco pendurado/mao fantasma do andar
    # fora -- pele so fica nos pes (yy >= 375)
    mascara[ndimage.binary_dilation(pele, iterations=4) &
            (yy < 375)] = 0
    a[..., 3] *= mascara
    u[..., 3] *= np.clip((330 - yy) / 40, 0, 1)  # sem mancha no quadril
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
    tarefas += [(f"u_s_andartras{i + 1:02d}", "composite", pose)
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
        # fechamento CORRETO (metodo herdado punha ")" extra;
        # 22 fechamentos corrigidos na rodada do Mushi)
        fim = "), loop = false) }" if (i == len(quadros_texto) - 1
                                        and not loop) else \
            ")) }" if i == len(quadros_texto) - 1 else ","
        linhas.append("    " + q + fim)
    return "\n".join(linhas) + "\n"


IMPACTO = ["bloquear", "u_s_imp01", "s_bloquearv25",
           "m_bloquear_bloquear3", "bloquear3", "s_bloquearv15",
           "m_bloquear2_bloquear3", "bloquear2", "u_s_imp02",
           "s_bloquear2v25", "bloquear2v15", "u_s_virardef01",
           "bloquear2v25"]
IMPACTO_AG = ["agachar3", "u_s_impag01", "s_agachar3v25",
              "agachar3v15", "agachar3v25",
              "m_agachar_agachar3", "agachar", "u_s_impag02",
              "s_agacharv25", "m_agachar2_agachar",
              "agachar2", "u_s_agachar01", "s_agachar2v25"]
DERROTA_TROCAS = {1: "s_hit4v25", 3: "cair3v15",
                  6: "cair2v25", 7: "u_s_derrota01",
                  10: "cair4v25", 11: "u_s_derrota02",
                  14: "u_s_derrota03", 15: "cairv25",
                  16: "u_s_derrota04", 17: "s_cairv25",
                  18: "u_s_derrota05", 19: "cairv15",
                  20: "u_s_derrota06", 21: "s_cairv15",
                  22: "u_s_derrota07", 23: "cair",
                  24: "u_s_derrota03", 25: "cairv15"}

# 38 clips mexidos so no nome da pose por indice
# (ticks/args/hit intactos; ativo nunca trocado)
TROCAS = {
    "CLIP_AGACHAR_SOMBRA": {2: "agachar2v15", 8: "u_s_trans04", 9: "s_agacharv15", 10: "agacharv15", 11: "u_s_trans03", 12: "s_agachar2v25", 13: "agachar2v25", 14: "u_s_agachar01"},
    "CLIP_ANDAR_FIM_SOMBRA": {6: "idlev15", 7: "s_idlev25"},
    "CLIP_APANHAR_AEREO_SOMBRA": {2: "hit4v15"},
    "CLIP_APANHAR_SOMBRA": {6: "hitv15", 13: "hit6v15", 14: "s_hit6v25", 15: "hit6v25"},
    "CLIP_BLOQUEAR_AGACHADO_SOMBRA": {2: "agachar3v15", 3: "s_agachar3v25", 4: "agachar3v25", 5: "u_s_impag01", 11: "agachar2v15", 12: "s_agachar2v25"},
    "CLIP_BLOQUEAR_SOMBRA": {5: "bloquearv15", 6: "s_bloquearv25", 8: "u_s_bloquear3_01", 9: "s_bloquear2v15", 10: "bloquear2v15", 11: "s_bloquear2v25", 12: "bloquear2v25"},
    "CLIP_CAIR_SOMBRA": {7: "cair2v15", 11: "cair4v15", 15: "cairv15", 16: "s_cairv25", 17: "cairv25", 18: "u_s_derrota03", 19: "u_s_derrota04", 20: "u_s_derrota05", 21: "u_s_derrota06", 22: "u_s_derrota07"},
    "CLIP_CORRIDA_INICIO_PARADO_SOMBRA": {9: "u_s_correr01"},
    "CLIP_CORRIDA_INICIO_SOMBRA": {6: "correr6v15", 7: "u_s_correr02", 8: "correr6v25", 9: "u_s_correr03"},
    "CLIP_DASH_FRENTE_SOMBRA": {4: "dash2v15", 6: "u_s_dash04"},
    "CLIP_DASH_TRAS_SOMBRA": {6: "u_s_trans05", 7: "s_dash3v15", 10: "s_agachar2v15", 11: "s_idlev15"},
    "CLIP_DESCER_SOMBRA": {2: "idlev15"},
    "CLIP_ENTRADA_SOMBRA": {2: "idlev15", 3: "s_idlev25", 4: "idlev25", 5: "u_s_idle01", 6: "u_s_idle02", 12: "s_d_guarda2v15", 13: "s_idle3v15", 14: "s_idle2v15", 17: "s_d_cruzado2v25", 18: "u_s_cruzado01", 20: "idle2v15", 21: "s_idle2v25"},
    "CLIP_ENTRAR_GUARDA_AGACHADO_SOMBRA": {5: "agachar3v15", 6: "s_agachar3v25", 7: "agachar3v25"},
    "CLIP_ENTRAR_GUARDA_SOMBRA": {2: "idlev15", 6: "u_s_bloquear3_01", 7: "s_bloquearv15"},
    "CLIP_ESQUIVA_SOMBRA": {4: "s_esquiva2v15", 12: "levantarv15", 13: "s_levantarv25", 16: "agachar2v15", 17: "s_agachar2v25", 18: "agachar2v25", 19: "u_s_trans01", 20: "levantarv25", 21: "u_s_levantar04", 22: "u_s_levantar05", 24: "s_idlev15", 25: "idlev15", 26: "s_idlev25"},
    "CLIP_FREDA_SOMBRA": {9: "idlev15"},
    "CLIP_IDLE_SOMBRA": {5: "u_s_idle3_01", 6: "s_idle2v15", 7: "u_s_idle02"},
    "CLIP_LEVANTAR_SOMBRA": {2: "cair5v15", 3: "s_cair5v25", 4: "cair5v25", 8: "cair6v15", 12: "levantarv15", 13: "s_levantarv25", 14: "levantarv25", 18: "pular6v15"},
    "CLIP_MAX_SOMBRA": {2: "agachar2v15", 3: "s_agachar2v25", 4: "agachar2v25", 5: "u_s_agachar01", 8: "idlev15", 9: "s_idlev25", 10: "idlev25", 16: "s_d_guarda2v15", 17: "s_idle3v15", 20: "idle2v15", 21: "s_idle2v25"},
    "CLIP_POUSO_AGACHADO_SOMBRA": {3: "pular5v15", 9: "agacharv15", 10: "s_agacharv25"},
    "CLIP_POUSO_ANDAR_SOMBRA": {3: "pular5v15", 4: "s_pular5v25", 5: "pular5v25"},
    "CLIP_POUSO_CORRIDA_SOMBRA": {3: "pular5v15", 4: "s_pular5v25"},
    "CLIP_POUSO_SOMBRA": {3: "pular5v15", 4: "s_pular5v25", 5: "pular5v25", 9: "idlev15", 10: "s_idlev25"},
    "CLIP_PRE_PULO_SOMBRA": {3: "pular3v15", 4: "s_pular3v25"},
    "CLIP_REC_AEREA_SOMBRA": {6: "agachar2v15", 7: "s_agachar2v25", 10: "pular4v15", 14: "pular6v15", 15: "s_pular6v25", 16: "pular6v25", 17: "u_s_pular6_01"},
    "CLIP_ROLAMENTO_SOMBRA": {3: "esquiva2v15", 8: "agachar2v15", 12: "levantarv15", 13: "s_levantarv25", 15: "s_esquiva3v15", 16: "s_agachar2v25", 17: "agachar2v25", 18: "u_s_agachar01", 19: "u_s_trans01", 20: "levantarv25", 21: "u_s_levantar04", 22: "u_s_levantar05"},
    "CLIP_SAIR_GUARDA_AGACHADO_SOMBRA": {6: "agachar2v15", 7: "s_agachar2v25"},
    "CLIP_SAIR_GUARDA_PASSO_SOMBRA": {7: "andar6v15"},
    "CLIP_SAIR_GUARDA_SOMBRA": {5: "idlev15", 6: "s_idlev25", 7: "idlev25"},
    "CLIP_SUBIR_SOMBRA": {7: "idlev15"},
    "CLIP_TAUNT_SOMBRA": {9: "s_d_garrav25", 10: "u_s_garra01", 11: "s_d_guarda2v25", 12: "s_idle3v15", 13: "s_idle2v15", 16: "s_d_cruzado2v25", 17: "u_s_cruzado01", 18: "u_s_cruzado02", 20: "idle2v15", 21: "s_idle2v25"},
    "CLIP_TONTO_SOMBRA": {2: "u_s_tonto01", 3: "u_s_tonto09", 4: "u_s_tonto03", 5: "u_s_tonto02", 6: "u_s_tonto05", 7: "u_s_tonto10", 8: "u_s_tonto07", 9: "u_s_tonto04", 11: "u_s_tonto09", 14: "hit5v15", 15: "s_hit5v25", 16: "hit5v25", 17: "u_s_tonto10", 19: "u_s_tonto09", 21: "u_s_tonto06", 23: "u_s_tonto10", 25: "u_s_tonto08", 27: "u_s_tonto09", 31: "u_s_tonto10", 35: "u_s_tonto09"},
    "CLIP_VIRAR_AGACHADO_SOMBRA": {4: "u_s_trans02", 5: "s_agachar3v15", 7: "s_agacharv15"},
    "CLIP_VIRAR_CORRIDA_SOMBRA": {6: "u_s_correr01", 7: "s_correr6v15", 8: "u_s_correr02", 9: "u_s_correr03"},
    "CLIP_VIRAR_DEFESA_SOMBRA": {4: "u_s_bloquear3_01", 5: "s_bloquear2v15", 6: "u_s_bloquear3_02", 7: "s_bloquearv15"},
    "CLIP_VIRAR_SOMBRA": {4: "s_virar2v15", 5: "virar2v15", 6: "s_virar2v25", 7: "s_idlev15"},
    "CLIP_VITORIA_SOMBRA": {2: "idlev15", 8: "vitoria2v15", 9: "s_vitoria2v25", 13: "vitoriav15", 14: "s_vitoriav25", 15: "vitoriav25", 16: "u_s_vitoria01", 17: "vitoria2v25", 18: "u_s_vitoria2_01", 20: "u_s_vitoria02", 22: "u_s_idle2_01", 24: "s_idle3v15", 25: "idle3v15"},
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
        "CLIP_ANDAR_TRAS_SOMBRA", "andarTrasSombra",
        espelho("CLIP_ANDAR_SOMBRA",
                [f"u_s_andartras{i + 1:02d}" for i in range(12)]),
        True,
        "// 0.178.0 ANDAR PRA TRAS dele: guarda do\n"
        "// bloquear2 com pernas do passo -- composite\n"
        "// derivado declarado, nao desenho a mao. 12\n"
        "// slots/30 ticks do andar; caixa le o bloquear\n"
        "// antigo (caixaHurtMundo), fase decrescente."))
    novos.append(clip_texto(
        "CLIP_IMPACTO_GUARDA_SOMBRA", "impactoGuardaSombra",
        espelho("CLIP_BLOQUEAR_SOMBRA", IMPACTO), False,
        "// 0.178.0 IMPACTO NA GUARDA dele: recoil do\n"
        "// bloqueioT com sequencia propria, espelho do\n"
        "// bloquear por indice (ticks/hurt/dx iguais),\n"
        "// 13 poses distintas derivadas declaradas."))
    novos.append(clip_texto(
        "CLIP_IMPACTO_GUARDA_AGACHADO_SOMBRA",
        "impactoGuardaAgachadoSombra",
        espelho("CLIP_BLOQUEAR_AGACHADO_SOMBRA", IMPACTO_AG),
        False,
        "// 0.178.0 IMPACTO NA GUARDA BAIXA dele:\n"
        "// idem em pe, espelho do bloquear agachado\n"
        "// por indice, 13 poses distintas."))
    novos.append(clip_texto(
        "CLIP_DERROTA_SOMBRA", "derrotaSombra",
        espelho_trocas("CLIP_CAIR_SOMBRA", DERROTA_TROCAS), False,
        "// 0.178.0 DERROTA dele: caido sem vida assenta\n"
        "// respirando no chao (u_s_derrota* derivados)\n"
        "// e segura o cair final; espelho do cair por\n"
        "// indice (ticks/hurt/dx iguais)."))
    ancora = clips["CLIP_CORRIDA_INICIO_PARADO_SOMBRA"]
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

    src = trocar(src, "    CLIP_DERROTA_MUSHI,\n",
                 "    CLIP_DERROTA_MUSHI,\n"
                 "    CLIP_ANDAR_TRAS_SOMBRA,\n"
                 "    CLIP_IMPACTO_GUARDA_SOMBRA,\n"
                 "    CLIP_IMPACTO_GUARDA_AGACHADO_SOMBRA,\n"
                 "    CLIP_DERROTA_SOMBRA,\n")

    # derrota no caido sem vida (ramo soloSombra dele;
    # soloSombra segue false: transformacao intacta)
    src = trocar(src,
                 "                else if (soloSombra)\n"
                 "                CLIP_CAIR_SOMBRA else if (soloDark)",
                 "                else if (soloSombra &&\n"
                 "                    l.vida <= 0f)\n"
                 "                CLIP_DERROTA_SOMBRA\n"
                 "                else if (soloSombra)\n"
                 "                CLIP_CAIR_SOMBRA else if (soloDark)")

    # impacto na guarda (1a ocorrencia = bloqueioT;
    # a 2a e o loop de guarda parado, que fica)
    src = trocar(src,
                 "                l.agachado && soloSombra ->\n"
                 "CLIP_BLOQUEAR_AGACHADO_SOMBRA",
                 "                l.agachado && soloSombra ->\n"
                 "                    CLIP_IMPACTO_GUARDA_AGACHADO_SOMBRA")
    src = trocar(src,
                 "                soloSombra -> CLIP_BLOQUEAR_SOMBRA\n",
                 "                soloSombra ->\n"
                 "                    CLIP_IMPACTO_GUARDA_SOMBRA\n")

    # andar pra tras defendendo (depois do Mushi)
    src = trocar(src,
                 "            return Triple(\n"
                 "                CLIP_ANDAR_TRAS_MUSHI, i, f)\n"
                 "        }\n"
                 "        if (l.defendendo) {\n",
                 "            return Triple(\n"
                 "                CLIP_ANDAR_TRAS_MUSHI, i, f)\n"
                 "        }\n"
                 "        if (soloSombra && l.defendendo &&\n"
                 "                !l.agachado && l.andando != 0 &&\n"
                 "                l.andando != l.virado) {\n"
                 "            // 0.178.0 recuando em guarda: passo\n"
                 "            // pra tras dele (fase decrescente),\n"
                 "            // sem deslizar no loop de bloquear\n"
                 "            val (i, f) = indicePassoFrac(\n"
                 "                CLIP_ANDAR_TRAS_SOMBRA,\n"
                 "                l.fasePasso)\n"
                 "            return Triple(\n"
                 "                CLIP_ANDAR_TRAS_SOMBRA, i, f)\n"
                 "        }\n"
                 "        if (l.defendendo) {\n")

    # caixa do andar pra tras = bloquear antigo
    src = trocar(src,
                 "            // 0.85.0 dash tras so visual: hurtbox e a\n",
                 "            // 0.178.0 andar pra tras so visual:\n"
                 "            // hurtbox+dx do loop de bloquear\n"
                 "            // antigo, identicos por tick\n"
                 "            \"andarTrasSombra\" -> {\n"
                 "                quadro = CLIP_BLOQUEAR_SOMBRA\n"
                 "                    .quadros[indiceLoopFrac(\n"
                 "                        CLIP_BLOQUEAR_SOMBRA,\n"
                 "                        ritmoAnim(l) * 0.7f).first]\n"
                 "                quadro.hurt\n"
                 "            }\n"
                 "            // 0.85.0 dash tras so visual: hurtbox e a\n")

    # ease nos grupos-base
    src = trocar(src,
                 '                clip.nome == "andarTrasMushi" ||',
                 '                clip.nome == "andarTrasMushi" ||\n'
                 '                clip.nome == "andarTrasSombra" ||')
    src = trocar(src,
                 '                clip.nome == "impactoGuardaMushi" ||\n',
                 '                clip.nome == "impactoGuardaMushi" ||\n'
                 '                clip.nome == "impactoGuardaSombra" ||\n'
                 '                clip.nome ==\n'
                 '                    "impactoGuardaAgachadoSombra" ||\n')
    src = trocar(src,
                 '                clip.nome == "derrotaMushi" ||\n',
                 '                clip.nome == "derrotaMushi" ||\n'
                 '                clip.nome == "derrotaSombra" ||\n')

    # fatorPose u_s_* (depois do ultimo u_m_*)
    linhas_fator = ["        // 0.178.0 derivados u_s_* do Sombra:"
                    " fator",
                    "        // interpolado das fontes (altura"
                    " nao salta)"]
    for nome in sorted(FATORES):
        linhas_fator.append(f'        "{nome}" -> '
                            f'{FATORES[nome]:.3f}f')
    m = list(re.finditer(r'        "u_m_[^"]+" -> [\d.]+f\n', src))
    assert m, "fatorPose u_m_* nao achei"
    fim = m[-1].end()
    src = src[:fim] + "\n".join(linhas_fator) + "\n" + src[fim:]

    # preload u_s_* no POSES_PRELOAD_SOMBRA (ordem de uso)
    prioridade = ([f"u_s_andartras{i + 1:02d}" for i in range(12)] +
                  ["u_s_imp01", "u_s_imp02", "u_s_impag01",
                   "u_s_impag02"] +
                  [f"u_s_derrota{i + 1:02d}" for i in range(7)] +
                  [f"u_s_tonto{i + 1:02d}" for i in range(10)])
    ordem = prioridade + sorted(set(FATORES) - set(prioridade))
    assert set(ordem) == set(FATORES)
    linhas_pre = ["        // 0.178.0 derivados u_s_* (andar tras/"
                  "impacto",
                  "        // primeiro: uso constante na luta)"]
    for i in range(0, len(ordem), 4):
        linhas_pre.append("        " + ", ".join(
            f'"{n}"' for n in ordem[i:i + 4]) + ",")
    src = trocar(src,
                 ' "s_vitoriav25")',
                 ' "s_vitoriav25",\n' +
                 "\n".join(linhas_pre)[:-1] + ")")

    src = trocar(src, 'VERSAO_JOGO = "0.177.0"',
                 'VERSAO_JOGO = "0.178.0"')
    # parse estrito de TODOS os clips + balanceamento
    todos = parse_clips(src)
    assert len(todos) == 463, len(todos)
    # fechamento estrito: apos o listOf de cada clip so
    # pode vir ") }" ou ", loop = false) }" (o ")" extra
    # do defeito-irmao apareceria como ")) }" / "))" aqui)
    for var, (_nome, _i, fim_clip, _q) in todos.items():
        resto = src[fim_clip + 1:fim_clip + 20]
        assert resto.startswith(") }") or \
            resto.startswith(", loop = false) }"), (var, resto)
    assert "loop = false))" not in src
    open(KT, "w", encoding="utf-8").write(src)
    gradle = open(GRADLE, encoding="utf-8").read()
    assert "versionCode = 241" in gradle or \
        "versionCode = 242" in gradle
    gradle = gradle.replace("versionCode = 241", "versionCode = 242")
    gradle = gradle.replace('versionName = "0.177.0"',
                            'versionName = "0.178.0"')
    open(GRADLE, "w", encoding="utf-8").write(gradle)
    print("MainActivity + gradle 0.178.0 aplicados")


if __name__ == "__main__":
    gerar_sprites()
    aplicar()
