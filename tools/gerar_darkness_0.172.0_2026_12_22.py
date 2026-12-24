#!/usr/bin/env python3
"""Aquela Galera - The Fighting Game / Mobile 0.172.0 (2026-12-22).

Darkness (so ele, so Mobile) rumo a 100%: fecha lacunas
estruturais da auditoria
docs/darkness-mobile-auditoria-completa-2026-12-22.md com
intermediarios DERIVADOS declarados (morph/composite das
poses aprovadas opcao D -- NAO e desenho a mao quadro a
quadro, NAO e igual ao video, NAO declara pronto):

- CLIP_ANDAR_TRAS_DARKNESS (18 slots/30 ticks, espelho do
  andar triplo): recuar defendendo nao desliza mais no
  loop de bloquear nem anda pra frente ao contrario --
  guarda de garras cruzadas (tronco do bloquear2) com
  pernas do passo triplo, fase do passo decrescente.
  Caixa: caixaHurtMundo le o quadro antigo do bloquear
  (hurt+dx identicos por tick).
- CLIP_IMPACTO_GUARDA_DARKNESS e _AGACHADO (13/13 cada,
  espelho dos bloquear): impacto na guarda com recoil
  proprio no bloqueioT; loop de guarda parado segue o
  de antes. Ticks/hurt/dx por indice identicos.
- CLIP_DERROTA_DARKNESS (26 slots/36 ticks, espelho do
  cair): caido com vida 0 assenta na derrota dele, sem
  reusar o cair de quem vai levantar. Idem caixas.
- CLIP_GARRA_ESPECIAL_DARKNESS (21/23, espelho da rekka1,
  ativo/hitbox identicos): especial/avanco etapa 1 com
  startup descruzando (idle -> cruzado D -> guarda ->
  garra), sem sequenciar a rekka do super.
- Emenda do loop de agachar corrigida (unica repeticao
  consecutiva da auditoria) + meios distintos nos piores
  saltos seguros (levantar, cair, apanhar aereo via pose
  existente, dash/pre-pulo via agachar2 de partida) e
  repetições de entrada/taunt/vitoria/MAX viram
  intermediarios distintos. Morphs conferidos em folha:
  os que geraram cabeca/braco duplo (recuperacao da
  garra, apanhar aereo morph, descruzar idle) foram
  REJEITADOS e nao entraram.
- fatorPose u_* = media/interpolacao das fontes (altura
  nao salta); u_* entram no preload do Darkness (ordem
  de uso; orcamento do cache segue protegendo o nucleo).

Nenhum tick/hitbox/hurt/dx de slot existente muda: nos
clips mexidos so o NOME da pose muda por indice; nos
novos, ticks/hurt/dx espelham o clip-base por indice.

Uso: python3 tools/gerar_darkness_0.172.0_2026_12_22.py
(idempotente: religa o MainActivity a partir do backup
0.171.0; PNG u_* ja gerados nao sao regerados)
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
BAK = os.path.join(AQUI, "MainActivity-antes-0.172.0-"
                   "darkness-2026-12-22.kt.bak")
GRADLE = os.path.join(RAIZ, "app/build.gradle.kts")
SKIN = os.path.join(RAIZ, "app/src/main/assets/sprites/guigo/skin1")

spec = importlib.util.spec_from_file_location(
    "morphs", os.path.join(AQUI, "gerar_morphs_fluidez_2026_12_22.py"))
morphs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(morphs)


def caminho(nome):
    return os.path.join(SKIN, nome + ".png")


# ---------- sprites derivados u_* ----------
ANDAR_SEQ = []
for _i, _chave in enumerate(["andar", "andar2", "andar3",
                             "andar4", "andar5", "andar6"]):
    _prox = ["andar", "andar2", "andar3", "andar4",
             "andar5", "andar6"][(_i + 1) % 6]
    ANDAR_SEQ += [_chave, f"t_{_chave}_{_prox}_33",
                  f"t_{_chave}_{_prox}_67"]

# nome -> (fonteA, fonteB, t) morph; t>0.5 gera invertido
# (cabeca da fonte B), igual ao triplo
MORPHS = {
    "u_agachar_emenda": ("m_agachar2_agachar", "agachar2", 0.55),
    "u_levantar01": ("cair5", "cair6", 0.25),
    "u_levantar02": ("cair5", "cair6", 0.40),
    "u_levantar03": ("cair5", "cair6", 0.55),
    "u_levantar04": ("cair5", "cair6", 0.70),
    "u_cair_meio": ("cair2", "cair4", 0.50),
    "u_cair_meio2": ("cair4", "cair", 0.65),
    "u_imp01": ("bloquear", "d_bloquear45", 0.50),
    "u_imp02": ("d_bloquear15", "bloquear3", 0.50),
    "u_imp03": ("bloquear3", "bloquear2", 0.50),
    "u_impag01": ("agachar3", "agachar", 0.50),
    # derrota: assentamento distinto (respiracao no chao)
    "u_derrota01": ("cair3", "cair2", 0.35),
    "u_derrota02": ("cair2", "cair4", 0.35),
    "u_derrota03": ("cair4", "cair", 0.35),
    "u_derrota04": ("cair", "d_cair55", 0.40),
    "u_derrota05": ("d_cair15", "d_cair05", 0.40),
    "u_derrota06": ("d_cair55", "d_cair15", 0.40),
    "u_derrota07": ("d_cair15", "cair", 0.40),
    "u_derrota08": ("cair", "d_cair05", 0.40),
    "u_derrota09": ("d_cair05", "cair", 0.35),
    "u_derrota10": ("cair", "d_cair15", 0.35),
    "u_derrota11": ("d_cair05", "cair", 0.65),
    # entrada/taunt/vitoria/MAX: repeticao vira meio distinto
    "u_entrada01": ("d_idle15", "d_idle85", 0.50),
    "u_entrada02": ("idle", "d_idle85", 0.50),
    "u_entrada03": ("d_cruzado35", "d_cruzado2", 0.50),
    "u_taunt01": ("d_garra15", "d_garra45", 0.50),
    "u_taunt02": ("d_cruzado25", "d_cruzado35", 0.50),
    "u_taunt03": ("d_cruzado35", "d_cruzado2", 0.35),
    "u_vitoria01": ("d_idle15", "m_idle_idle2", 0.50),
    "u_vitoria02": ("m_vitoria2_vitoria", "d_vitoria35", 0.50),
    "u_vitoria03": ("d_vitoria15", "vitoria", 0.50),
    "u_vitoria04": ("vitoria", "d_vitoria55", 0.50),
    "u_vitoria05": ("d_vitoria25", "vitoria2", 0.50),
    "u_vitoria06": ("vitoria2", "idle3", 0.50),
    "u_max01": ("m_agachar2_agachar", "d_agachar45", 0.50),
    "u_max02": ("d_idle95", "m_idle_idle3", 0.50),
    "u_max03": ("d_guarda2", "idle2", 0.50),
    "u_max04": ("m_idle_idle2", "d_idle75", 0.50),
}


def _norm(nome, altura=440):
    im = Image.open(caminho(nome)).convert("RGBA")
    w = max(1, round(im.width * altura / im.height))
    return im.resize((w, altura), Image.LANCZOS)


def andar_tras(pose_passo):
    """Composite declarado: tronco/guarda do bloquear2
    (garras cruzadas na frente do rosto) + pernas/casaco
    do passo do andar triplo, sem as maos soltas do andar
    (mascara lateral) e sem as pernas paradas do bloquear.
    Fragmentos soltos pequenos removidos."""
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
    # maos/antebracos soltos do andar: pele nas laterais
    # (o casaco preto/roxo fica, sem corte retangular)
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
    # limpa fragmentos destacados (ponta de casaco solta)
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


def gerar_sprites():
    tarefas = [(nome, "morph", dados)
               for nome, dados in MORPHS.items()]
    tarefas += [(f"u_andartras{i + 1:02d}", "composite", pose)
                for i, pose in enumerate(ANDAR_SEQ)]
    with Pool(4) as pool:
        for nome in pool.imap_unordered(_gerar, tarefas):
            print("sprite", nome)
    for nome, _, _ in tarefas:
        otimizar(nome)
    return [t[0] for t in tarefas]


# ---------- leitura de clips do backup ----------
def parse_clips(src):
    """{VAR: (nome, ini, fim, [(pose, ticks, args, ini, fim)])}
    ini/fim do corpo listOf(...) e de cada QuadroAnim."""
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


# ---------- sequencias de poses dos clips novos ----------
IMPACTO = ["bloquear", "u_imp01", "d_bloquear45", "d_bloquear15",
           "u_imp02", "bloquear3", "m_bloquear_bloquear3",
           "d_bloquear35", "u_imp03", "bloquear2",
           "m_bloquear2_bloquear", "d_bloquear25", "d_bloquear55"]
IMPACTO_AG = ["agachar3", "u_impag01", "agachar", "d_agachar15",
              "m_agachar2_agachar", "agachar2", "d_agachar45",
              "d_agachar25", "m_agachar_agachar3", "d_agachar35",
              "d_agachar55", "d_agachar65", "d_agachar05"]
DERROTA = ["hit4", "d_hit45", "cair3", "m_cair_cair3",
           "u_derrota01", "cair2", "m_cair_cair2", "u_derrota02",
           "m_cair4_cair", "cair4", "u_derrota03", "d_cair45",
           "cair", "d_cair15", "u_derrota04", "d_cair55",
           "u_derrota05", "d_cair05", "u_derrota06", "d_cair15",
           "u_derrota07", "u_derrota08", "u_derrota09",
           "u_derrota10", "u_derrota11", "cair"]
ESPECIAL = ["idle", "m_idle_d_cruzado2", "d_cruzado2",
            "d_cruzado25", "d_guarda15", "d_guarda2",
            "d_guarda25", "d_guarda35", "d_guarda35",
            None, None, None, None, None,  # ativo = rekka1
            "d_guarda2", "d_guarda25", "idle3", "m_idle_idle2",
            "idle2", "m_idle_idle2", "idle2"]

# trocas de pose por indice em clips existentes
# (so o nome muda; ticks/args/caixas identicos)
TROCAS = {
    "CLIP_AGACHAR_DARKNESS": {14: "u_agachar_emenda"},
    "CLIP_LEVANTAR_DARKNESS": {1: "u_levantar01", 2: "u_levantar02",
                               3: "u_levantar03", 4: "u_levantar04"},
    "CLIP_CAIR_DARKNESS": {8: "u_cair_meio", 10: "u_cair_meio2"},
    "CLIP_APANHAR_AEREO_DARKNESS": {9: "d_cair95"},
    "CLIP_DASH_FRENTE_DARKNESS": {1: "agachar2"},
    "CLIP_PRE_PULO_DARKNESS": {1: "agachar2"},
    "CLIP_ENTRADA_DARKNESS": {4: "u_entrada01", 6: "u_entrada02",
                               19: "u_entrada03"},
    "CLIP_TAUNT_DARKNESS": {9: "u_taunt01", 17: "u_taunt02",
                             19: "u_taunt03"},
    "CLIP_VITORIA_DARKNESS": {2: "u_vitoria01", 9: "u_vitoria02",
                               14: "u_vitoria03", 17: "u_vitoria04",
                               20: "u_vitoria05", 23: "u_vitoria06"},
    "CLIP_MAX_DARKNESS": {4: "u_max01", 10: "u_max02",
                           16: "u_max03", 20: "u_max04"},
}

FATORES = {
    "u_agachar_emenda": 0.902, "u_levantar01": 0.614,
    "u_levantar02": 0.652, "u_levantar03": 0.691,
    "u_levantar04": 0.729, "u_cair_meio": 0.679,
    "u_cair_meio2": 0.554, "u_imp01": 1.026, "u_imp02": 1.012,
    "u_imp03": 1.022, "u_impag01": 0.874,
    "u_derrota01": 0.844, "u_derrota02": 0.705,
    "u_derrota03": 0.554, "u_derrota04": 0.484,
    "u_derrota05": 0.484, "u_derrota06": 0.484,
    "u_derrota07": 0.484, "u_derrota08": 0.484,
    "u_derrota09": 0.484, "u_derrota10": 0.484,
    "u_derrota11": 0.484,
    "u_entrada01": 1.0, "u_entrada02": 1.0, "u_entrada03": 1.0,
    "u_taunt01": 0.97, "u_taunt02": 1.0, "u_taunt03": 1.0,
    "u_vitoria01": 1.0, "u_vitoria02": 1.0, "u_vitoria03": 1.0,
    "u_vitoria04": 1.0, "u_vitoria05": 1.0, "u_vitoria06": 1.0,
    "u_max01": 0.902, "u_max02": 1.0, "u_max03": 0.985,
    "u_max04": 1.0,
}
for _i in range(18):
    FATORES[f"u_andartras{_i + 1:02d}"] = 1.018


def otimizar(nome):
    """Memoria do cache: pose baixa (fator<0,9, ex. derrota
    deitado) nao precisa de bitmap 440 de altura -- o
    desenho escala por fatorPose, entao reduzir o PNG na
    mesma proporcao nao muda tamanho/posicao na tela, so
    a resolucao da fonte (ainda >=1,25x a altura desenhada
    na escala 440). Corte lateral simetrico em torno do
    centro tambem nao desloca o desenho."""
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


def trocar(src, velho, novo, quantos=1):
    assert src.count(velho) >= quantos, f"nao achei: {velho[:70]}"
    return src.replace(velho, novo, quantos)


def aplicar():
    src = open(BAK, encoding="utf-8").read()
    clips = parse_clips(src)

    # --- clips novos espelhando o clip-base por indice
    def espelho(base_var, poses):
        quadros = clips[base_var][3]
        assert len(quadros) == len(poses), (base_var, len(quadros),
                                            len(poses))
        return [texto_quadro(q, p) for q, p in zip(quadros, poses)]

    novos = []
    novos.append(clip_texto(
        "CLIP_ANDAR_TRAS_DARKNESS", "andarTrasDarkness",
        espelho("CLIP_ANDAR_DARKNESS",
                [f"u_andartras{i + 1:02d}" for i in range(18)]),
        True,
        "// 0.172.0 ANDAR PRA TRAS dele (lacuna da\n"
        "// auditoria): guarda de garras cruzadas\n"
        "// (tronco do bloquear2) com pernas do passo\n"
        "// triplo -- composite derivado declarado,\n"
        "// nao desenho a mao. 18 slots/30 ticks do\n"
        "// andar; caixa le o bloquear antigo\n"
        "// (caixaHurtMundo), fase do passo decrescente."))
    novos.append(clip_texto(
        "CLIP_IMPACTO_GUARDA_DARKNESS", "impactoGuardaDarkness",
        espelho("CLIP_BLOQUEAR_DARKNESS", IMPACTO), False,
        "// 0.172.0 IMPACTO NA GUARDA dele: recoil do\n"
        "// bloqueioT com sequencia propria (cabeca\n"
        "// pra tras -> guarda assentada), espelho do\n"
        "// bloquear por indice (ticks/hurt/dx iguais);\n"
        "// poses derivadas u_imp* declaradas."))
    novos.append(clip_texto(
        "CLIP_IMPACTO_GUARDA_AGACHADO_DARKNESS",
        "impactoGuardaAgachadoDarkness",
        espelho("CLIP_BLOQUEAR_AGACHADO_DARKNESS", IMPACTO_AG),
        False,
        "// 0.172.0 IMPACTO NA GUARDA BAIXA dele:\n"
        "// idem em pe, espelho do bloquear agachado\n"
        "// por indice, 13 poses distintas."))
    novos.append(clip_texto(
        "CLIP_DERROTA_DARKNESS", "derrotaDarkness",
        espelho("CLIP_CAIR_DARKNESS", DERROTA), False,
        "// 0.172.0 DERROTA dele: caido sem vida\n"
        "// assenta respirando no chao (u_derrota*\n"
        "// derivados) e segura o cair final; espelho\n"
        "// do cair por indice (ticks/hurt/dx iguais)."))
    quadros_esp = clips["CLIP_GARRA_REKKA1"][3]
    novos.append(clip_texto(
        "CLIP_GARRA_ESPECIAL_DARKNESS", "garraEspecialDarkness",
        [texto_quadro(q, p) for q, p in zip(quadros_esp, ESPECIAL)],
        False,
        "// 0.172.0 ESPECIAL dedicado dele: descruza\n"
        "// os bracos (idle -> cruzado D -> guarda) e\n"
        "// rasga; espelho da rekka1 por indice --\n"
        "// ativo/hitbox/ticks identicos, super segue\n"
        "// sequenciando rekka. Derivado declarado."))
    # insere depois do ultimo clip de transicao dele
    ancora = clips["CLIP_CORRIDA_INICIO_PARADO_DARKNESS"]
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
    src = trocar(src, "    CLIP_CORRIDA_INICIO_PARADO_DARKNESS,\n",
                 "    CLIP_CORRIDA_INICIO_PARADO_DARKNESS,\n"
                 "    CLIP_ANDAR_TRAS_DARKNESS,\n"
                 "    CLIP_IMPACTO_GUARDA_DARKNESS,\n"
                 "    CLIP_IMPACTO_GUARDA_AGACHADO_DARKNESS,\n"
                 "    CLIP_DERROTA_DARKNESS,\n"
                 "    CLIP_GARRA_ESPECIAL_DARKNESS,\n")

    # --- selecao: derrota no caido sem vida
    src = trocar(src,
                 "            val clipCair = if (soloSombra)\n"
                 "                CLIP_CAIR_SOMBRA else if (soloDark)\n"
                 "                CLIP_CAIR_DARKNESS",
                 "            // 0.172.0 derrota dele no K.O.\n"
                 "            val clipCair = if (soloDark &&\n"
                 "                    l.vida <= 0f)\n"
                 "                CLIP_DERROTA_DARKNESS\n"
                 "                else if (soloSombra)\n"
                 "                CLIP_CAIR_SOMBRA else if (soloDark)\n"
                 "                CLIP_CAIR_DARKNESS")

    # --- selecao: especial etapa 1 (ataque 3/5/7)
    src = trocar(src,
                 "                garraSolo && l.ataque in\n"
                 "                    listOf(3, 5, 7) &&\n"
                 "                    l.garraEtapa == 1 -> CLIP_GARRA_REKKA1",
                 "                // 0.172.0 especial dedicado\n"
                 "                garraSolo && l.ataque in\n"
                 "                    listOf(3, 5, 7) &&\n"
                 "                    l.garraEtapa == 1 ->\n"
                 "                    CLIP_GARRA_ESPECIAL_DARKNESS")

    # --- selecao: impacto na guarda (bloqueioT, 1a ocorrencia)
    src = trocar(src,
                 "                l.agachado && soloDark ->\n"
                 "CLIP_BLOQUEAR_AGACHADO_DARKNESS",
                 "                l.agachado && soloDark ->\n"
                 "CLIP_IMPACTO_GUARDA_AGACHADO_DARKNESS")
    src = trocar(src,
                 "                soloDark -> CLIP_BLOQUEAR_DARKNESS\n"
                 "                soloBatuta -> CLIP_BLOQUEAR_BATUTA",
                 "                soloDark ->\n"
                 "                    CLIP_IMPACTO_GUARDA_DARKNESS\n"
                 "                soloBatuta -> CLIP_BLOQUEAR_BATUTA")

    # --- selecao: andar pra tras defendendo (antes do
    # loop de guarda parado; passo/guarda/impacto acima
    # seguem tendo prioridade)
    src = trocar(src,
                 "        if (l.defendendo) {\n"
                 "            val clipDef = when {",
                 "        if (soloDark && l.defendendo &&\n"
                 "                !l.agachado && l.andando != 0 &&\n"
                 "                l.andando != l.virado) {\n"
                 "            // 0.172.0 recuando em guarda: passo\n"
                 "            // pra tras dele (fase decrescente),\n"
                 "            // sem deslizar no loop de bloquear\n"
                 "            val (i, f) = indicePassoFrac(\n"
                 "                CLIP_ANDAR_TRAS_DARKNESS,\n"
                 "                l.fasePasso)\n"
                 "            return Triple(\n"
                 "                CLIP_ANDAR_TRAS_DARKNESS, i, f)\n"
                 "        }\n"
                 "        if (l.defendendo) {\n"
                 "            val clipDef = when {")

    # --- caixa do andar pra tras = bloquear antigo
    src = trocar(src,
                 "        val h = when (clip.nome) {\n",
                 "        val h = when (clip.nome) {\n"
                 "            // 0.172.0 andar pra tras so visual:\n"
                 "            // hurtbox+dx do loop de bloquear\n"
                 "            // antigo, identicos por tick\n"
                 "            \"andarTrasDarkness\" -> {\n"
                 "                quadro = CLIP_BLOQUEAR_DARKNESS\n"
                 "                    .quadros[indiceLoopFrac(\n"
                 "                        CLIP_BLOQUEAR_DARKNESS,\n"
                 "                        ritmoAnim(l) * 0.7f).first]\n"
                 "                quadro.hurt\n"
                 "            }\n")

    # --- ease: andarTras/impacto/derrota nos grupos-base
    src = trocar(src,
                 'clip.nome == "andar" || (clip.nome == "andarDarkness"',
                 'clip.nome == "andar" || clip.nome == '
                 '"andarTrasDarkness" || (clip.nome == "andarDarkness"')
    src = trocar(src,
                 '                clip.nome == "bloquear" ||\n'
                 '                (clip.nome == "bloquearDarkness"',
                 '                clip.nome == "bloquear" ||\n'
                 '                clip.nome == "impactoGuardaDarkness" ||\n'
                 '                clip.nome ==\n'
                 '                    "impactoGuardaAgachadoDarkness" ||\n'
                 '                (clip.nome == "bloquearDarkness"')
    src = trocar(src,
                 '            clip.nome == "cair" ||\n'
                 '                (clip.nome == "cairDarkness"',
                 '            clip.nome == "cair" ||\n'
                 '                clip.nome == "derrotaDarkness" ||\n'
                 '                (clip.nome == "cairDarkness"')

    # --- fatorPose u_*
    linhas_fator = ["        // 0.172.0 derivados u_* do Darkness:"
                    " fator",
                    "        // interpolado das fontes (altura"
                    " nao salta)"]
    for nome in sorted(FATORES):
        linhas_fator.append(f'        "{nome}" -> '
                            f'{FATORES[nome]:.3f}f')
    src = trocar(src, '"m_virar_idle" -> 1.000f\nelse -> 1f\n    }\n',
                 '"m_virar_idle" -> 1.000f\n' +
                 "\n".join(linhas_fator) + "\n        else -> 1f\n    }\n")

    # --- preload u_* (ordem de uso na luta)
    ordem = ([f"u_andartras{i + 1:02d}" for i in range(18)] +
             ["u_imp01", "u_imp02", "u_imp03", "u_impag01",
              "u_agachar_emenda", "u_levantar01", "u_levantar02",
              "u_levantar03", "u_levantar04", "u_cair_meio",
              "u_cair_meio2"] +
             [f"u_derrota{i + 1:02d}" for i in range(11)] +
             ["u_entrada01", "u_entrada02", "u_entrada03",
              "u_taunt01", "u_taunt02", "u_taunt03",
              "u_vitoria01", "u_vitoria02", "u_vitoria03",
              "u_vitoria04", "u_vitoria05", "u_vitoria06",
              "u_max01", "u_max02", "u_max03", "u_max04"])
    linhas_pre = ["        // 0.172.0 derivados u_* (andar tras/"
                  "impacto",
                  "        // primeiro: uso constante na luta)"]
    for i in range(0, len(ordem), 4):
        linhas_pre.append("        " + ", ".join(
            f'"{n}"' for n in ordem[i:i + 4]) +
            ("," if i + 4 < len(ordem) else ","))
    src = trocar(src,
                 '        "d_agachar2v25", "d_bloquear2v25", '
                 '"d_idlev25")',
                 '        "d_agachar2v25", "d_bloquear2v25", '
                 '"d_idlev25",\n' + "\n".join(linhas_pre)[:-1] + ")")

    # --- versao
    src = trocar(src, 'VERSAO_JOGO = "0.171.0"',
                 'VERSAO_JOGO = "0.172.0"')
    open(KT, "w", encoding="utf-8").write(src)
    gradle = open(GRADLE, encoding="utf-8").read()
    gradle = gradle.replace("versionCode = 235", "versionCode = 236")
    gradle = gradle.replace('versionName = "0.171.0"',
                            'versionName = "0.172.0"')
    open(GRADLE, "w", encoding="utf-8").write(gradle)
    print("MainActivity + gradle 0.172.0 aplicados")


if __name__ == "__main__":
    gerar_sprites()
    aplicar()
