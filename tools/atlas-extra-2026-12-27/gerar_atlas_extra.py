#!/usr/bin/env python3
"""Atlas extra 2026-12-27: poses ja geradas sem slot entram.

3DS: atlas novos extra_darkness (5), extra_batuta (28),
extra_sombra (31) em rgba5551, faixa de frames 306-369,
carregados so no par solo/selecao (igual var/meio; turma/
menu/time nao carregam e caem no equivalente = token
original do clip, heap dos conjuntos grandes identico).
Cada pose substitui o TOKEN de um quadro sem hitbox do
clip semantico (ticks/transform/caixas intactos); quem
nao e o dono da pose le o equivalente original.
R36S: NPOSE 186->198, 12 poses r_* do Darkness sem slot
viram POSE_XR_* com PNG proprio em guigo/skin1, token
trocado em clip proprio do Darkness (ticks/transform
intactos), familia = pose-base do slot substituido.
Nada apagado, levas/historia intactas. 60%/40%.
Uso: gerar_atlas_extra.py [3ds|r36s|tudo]
"""
import hashlib
import importlib.util
import json
import re
import sys
import zipfile
from collections import Counter
from pathlib import Path

from PIL import Image

AQUI = Path(__file__).resolve().parent
RAIZ = Path.home() / "workspace"
MOB = RAIZ / "jogo-luta-3ds/mobile/app/src/main/assets/sprites"
spec = importlib.util.spec_from_file_location(
    "paridade", RAIZ / "jogo-luta-3ds/3ds/tools/gerar_paridade_video_2026_12_25.py")
par = importlib.util.module_from_spec(spec)
spec.loader.exec_module(par)

# (pose, clip 3DS) na ordem da faixa extra
DARK = [
 ("r_garra_gancho_prep", "CLIP_GARRA2_TICK_Q"),
 ("r_garra_aerea_prep", "CLIP_GARRA3_TICK_Q"),
 ("r_garra_descendente_prep", "CLIP_GARRA1_TICK_Q"),
 ("r_garra_largo_prep", "CLIP_GARRA2_TICK_Q"),
 ("r_especial_saida_garra", "CLIP_ESPECIAL_Q"),
]
BAT = [
 ("bt6_soco_baixo_prep", "CLIP_BATUTA_SOCO_TICK_Q"),
 ("bt6_rasteira_prep_mao_chao", "CLIP_BATUTA_CHUTE_TICK_Q"),
 ("bt6_recuo_guarda_passo", "CLIP_BATUTA_GUARDA_TICK_Q"),
 ("bt6_especial_prep_punho", "CLIP_BATUTA_PUNHO_TICK_Q"),
 ("bt7_entrada_estalando_dedos", "CLIP_BATUTA_ENTRADA_TICK_Q"),
 ("bt7_taunt_chamando", "CLIP_BATUTA_TAUNT_TICK_Q"),
 ("bt7_vitoria_punhos_ceu", "CLIP_BATUTA_VITORIA_TICK_Q"),
 ("bt7_tonto_bambaleia", "CLIP_BATUTA_TONTO_TICK_Q"),
 ("bt7_derrota_ajoelha", "CLIP_BATUTA_CAIR_KO_TICK_Q"),
 ("bt7_andar_passo", "CLIP_BATUTA_ANDAR_TICK_Q"),
 ("bt7_andar_tras_passo", "CLIP_BATUTA_ANDAR_TICK_Q"),
 ("bt7_correr_passada", "CLIP_BATUTA_CORRER_TICK_Q"),
 ("bt7_pular_subindo", "CLIP_BATUTA_PULAR_TICK_Q"),
 ("bt7_rolamento_meio", "CLIP_BATUTA_ROLAMENTO_TICK_Q"),
 ("bt7_esquiva_recuo", "CLIP_BATUTA_ESQUIVA_TICK_Q"),
 ("bt7_cair_costas", "CLIP_BATUTA_CAIR_CHAO_TICK_Q"),
 ("bt7_levantar_mao_chao", "CLIP_BATUTA_LEVANTAR_TICK_Q"),
 ("bt7_rec_aerea_pouso", "CLIP_BATUTA_REC_AEREA_TICK_Q"),
 ("bt7_max_carga_aura", "CLIP_BATUTA_MAX_TICK_Q"),
 ("bt7_dash_frente_passo", "CLIP_BATUTA_DASH_FRENTE_TICK_Q"),
 ("bt7_virar_passo", "CLIP_BATUTA_VIRAR_TICK_Q"),
 ("bt7_freada_poeira", "CLIP_BATUTA_SKID_TICK_Q"),
 ("bt7_ombrada_prep", "CLIP_BATUTA_SOCO_TICK_Q"),
 ("bt7_onda_prep_palmas", "CLIP_BATUTA_PUNHO_TICK_Q"),
 ("bt7_sismico_prep_alto", "CLIP_BATUTA_PUNHO_TICK_Q"),
 ("bt7_chute_pesado_prep", "CLIP_BATUTA_CHUTE_TICK_Q"),
 ("bt7_soco_pesado_prep", "CLIP_BATUTA_SOCO_TICK_Q"),
 ("bt7_especial_saida", "CLIP_BATUTA_PUNHO_TICK_Q"),
]
SOM = [
 ("so4_descer_guarda_passo", "CLIP_AGACHAR_Q"),
 ("so4_pre_pulo_agachado_manto", "CLIP_PULAR_Q"),
 ("so4_idle_manto_ondulando", "CLIP_IDLE_Q"),
 ("so4_apanhar_giro_costas", "CLIP_APANHAR_TICK_Q"),
 ("so4_esquiva_giro_baixo", "CLIP_ESQUIVA_Q"),
 ("so4_correr_manto_voando", "CLIP_CORRER_Q"),
 ("so4_pular_descendo_garra", "CLIP_PULAR_Q"),
 ("so5_entrada_manto_surgindo", "CLIP_ENTRADA_Q"),
 ("so5_taunt_garra_chamando", "CLIP_TAUNT_Q"),
 ("so5_vitoria_manto_aberto", "CLIP_VITORIA_Q"),
 ("so5_tonto_capuz_baixo", "CLIP_TONTO_Q"),
 ("so5_derrota_manto_chao", "CLIP_CAIR_KO_Q"),
 ("so5_andar_passo_manto", "CLIP_ANDAR_Q"),
 ("so5_correr_inclinado_manto", "CLIP_CORRER_Q"),
 ("so5_pular_subindo_garra", "CLIP_PULAR_Q"),
 ("so5_rolamento_manto_bola", "CLIP_ROLAMENTO_Q"),
 ("so5_esquiva_manto_lateral", "CLIP_ESQUIVA_Q"),
 ("so5_cair_manto_espalhado", "CLIP_CAIR_Q"),
 ("so5_levantar_garra_chao", "CLIP_LEVANTAR_Q"),
 ("so5_rec_aerea_giro", "CLIP_REC_AEREA_Q"),
 ("so5_max_aura_roxa", "CLIP_MAX_Q"),
 ("so5_freada_garra_chao", "CLIP_SKID_Q"),
 ("so5_apanhar_recua_manto", "CLIP_APANHAR_TICK_Q"),
 ("so5_apanhar_aereo_giro", "CLIP_APANHAR_AEREO_TICK_Q"),
 ("so5_bloquear_manto_frente", "CLIP_BLOQUEAR_TICK_Q"),
 ("so5_agachar_manto_baixo", "CLIP_AGACHAR_Q"),
 ("so5_dash_tras_manto_voando", "CLIP_DASH_TRAS_Q"),
 ("so5_virar_manto_lado", "CLIP_VIRAR_Q"),
 ("so5_pouso_manto_aberto", "CLIP_POUSO_Q"),
 ("so5_idle_garras_prontas", "CLIP_IDLE_Q"),
 ("so5_impacto_guarda_manto", "CLIP_BLOQUEAR_TICK_Q"),
]
GRUPOS = [("darkness", "guigo", DARK, 306, "darkness_var43.png"),
          ("batuta", "rodolpho", BAT, 311, "batuta_var43.png"),
          ("sombra", "sombra", SOM, 339, "meio_sombra_10.png")]

# R36S: (pose, clip proprio do Darkness, POSE_ALT, POSE_ANC)
R36 = [
 ("r_entrada_bracos_cruzados", "CLIP_ENTRADA_DARK", 216, 50),
 ("r_taunt_chamando_garra", "CLIP_TAUNT_DARK", 208, 45),
 ("r_vitoria_bracos_cruzados", "CLIP_VITORIA_DARK", 222, 46),
 ("r_levantar_joelho_garra_chao", "CLIP_LEVANTAR_DARK", 120, 50),
 ("r_dash_frente_passo_garras", "CLIP_DASH_FRENTE_DARK", 170, 59),
 ("r_virar_passo_garras", "CLIP_VIRAR_DARK", 216, 56),
 ("r_freada_poeira_garras", "CLIP_FREIO_DARK", 180, 66),
 ("r_garra_cruzada_prep", "CLIP_GARRA_DARK1", 214, 46),
 ("r_garra_gancho_prep", "CLIP_GARRA_DARK2", 214, 46),
 ("r_garra_aerea_prep", "CLIP_GARRA_DARK3", 214, 46),
 ("r_garra_descendente_prep", "CLIP_GARRA_DARK1", 214, 46),
 ("r_garra_largo_prep", "CLIP_GARRA_DARK2", 214, 46),
 ("r_especial_saida_garra", "CLIP_SUPER_DARK_SEQ", 208, 41),
]


def encaixar(fonte_path, molde, frac_ref):
    fonte = Image.open(fonte_path).convert("RGBA")
    fonte = par.limpar_fragmentos(fonte)
    fonte = fonte.crop(fonte.getchannel("A").getbbox())
    tela, fator = par._encaixar_triplo(fonte, molde, frac_ref)
    return tela, fator


def valores_enum(src, prefixo):
    vals = {}
    for nome, num in re.findall(r"\b(FR_[A-Z_0-9]+)=(\d+)", src):
        vals[nome] = int(num)
    return vals


def escolher_quadro(entradas, usados, frac_alvo):
    """entradas: [(token, sem_hit, span)]; devolve indice."""
    cont = Counter(t for t, _, _ in entradas)
    n = len(entradas)
    cand = []
    for i, (tok, sem_hit, _s) in enumerate(entradas):
        if i in usados or not sem_hit or i == 0 or i == n - 1:
            continue
        if tok.startswith("FR_X"):
            continue
        score = 0
        if cont[tok] > 1:
            score += 4
        if tok.startswith(("FR_VAR", "FR_MEIO")) or "_MEIO" in tok:
            score += 3
        if tok in ("FR_IDLE", "FR_GUARDA1", "FR_GUARDA2", "FR_GUARDA3"):
            score += 1
        score -= abs(i / max(1, n - 1) - frac_alvo) * 2
        cand.append((score, i))
    if not cand:
        return None
    cand.sort(reverse=True)
    return cand[0][1]


def aplicar_3ds():
    base = RAIZ / "jogo-luta-3ds/3ds"
    gfx = base / "gfx"
    main_p = base / "source/main.c"
    src = main_p.read_text()
    manifesto_p = AQUI / "manifesto-3ds.json"
    if "ATLAS_EXTRA_2026_12_27" in src and manifesto_p.exists():
        print("3ds: atlas extra ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    enum = valores_enum(src, "FR_")
    registros = []
    eq = []
    # 1) PNGs + .t3s
    for nome, mob, poses, frame0, idle_nome in GRUPOS:
        idle = Image.open(gfx / idle_nome).convert("RGBA")
        bb = idle.getchannel("A").getbbox()
        frac_ref = (bb[3] - bb[1]) / idle.height
        molde = Image.new("RGBA", (128, 104), (0, 0, 0, 0))
        # base cheia pro _encaixar (pes na base do canvas)
        molde.putpixel((0, 103), (0, 0, 0, 255))
        linhas = ["--atlas -f rgba5551 -z auto"]
        for i, (pose, _clip) in enumerate(poses):
            tela, fator = encaixar(MOB / mob / "skin1" / f"{pose}.png",
                                   molde, frac_ref)
            arq = f"extra_{nome}_{i:02d}.png"
            tela.save(gfx / arq, optimize=True)
            linhas.append(arq)
            registros.append({"pose": pose, "grupo": nome,
                              "frame": frame0 + i, "arquivo": arq,
                              "canvas": list(tela.size),
                              "fator_largura": round(fator, 4)})
        (gfx / f"extra_{nome}.t3s").write_text("\n".join(linhas) + "\n")
    # 2) remapear tokens nos clips
    usados = {}
    for nome, mob, poses, frame0, _i in GRUPOS:
        for i, (pose, clip) in enumerate(poses):
            m = re.search(r"(static const ClipQuadro " + clip +
                          r"\[(\d+)\]=\{)(.*?)(\};)", src, re.S)
            assert m, clip
            corpo = m.group(3)
            entradas = []
            for cm in re.finditer(
                    r"CQ\(([A-Z_0-9]+),([^)]*)\)", corpo):
                args = cm.group(2).split(",")
                sem_hit = [a.strip() for a in args[-4:]] == ["0"] * 4
                entradas.append((cm.group(1), sem_hit, cm.span()))
            frac = (i % 5 + 1) / 6.0
            idx = escolher_quadro(entradas, usados.setdefault(clip, set()),
                                  frac)
            assert idx is not None, (pose, clip)
            usados[clip].add(idx)
            tok, _sh, (a, b) = entradas[idx]
            novo = f"FR_X{nome[0].upper()}_{i:02d}"
            trecho = corpo[a:b]
            corpo2 = corpo[:a] + trecho.replace(tok, novo, 1) + corpo[b:]
            src = src[:m.start(3)] + corpo2 + src[m.end(3):]
            eq.append(enum.get(tok, 0))
            for r in registros:
                if r["pose"] == pose:
                    r.update({"clip": clip, "quadro": idx,
                              "token_antes": tok, "token": novo,
                              "equivalente": enum.get(tok, 0)})
    assert len(eq) == 64, len(eq)
    # 3) patches no main.c
    def troca(velho, novo, qtd=1):
        nonlocal src
        assert velho in src, velho[:80]
        src = src.replace(velho, novo, qtd)
    troca('#include "card_pv_t3x.h"',
          '#include "card_pv_t3x.h"\n'
          '#include "extra_darkness_t3x.h" /* ATLAS_EXTRA_2026_12_27 */\n'
          '#include "extra_batuta_t3x.h"\n'
          '#include "extra_sombra_t3x.h"')
    # defines dos frames extra (depois do enum FR_ principal: ancora no VERSAO)
    defs = []
    for nome, _m, poses, frame0, _i in GRUPOS:
        for i in range(len(poses)):
            defs.append(f"#define FR_X{nome[0].upper()}_{i:02d} {frame0 + i}")
    troca('#define VERSAO_JOGO "0.291.0"',
          "/* ATLAS_EXTRA_2026_12_27 frames extra 306-369 */\n"
          + "\n".join(defs)
          + '\n#define VERSAO_JOGO "0.292.0" /* ATLAS_EXTRA_2026_12_27: '
            'atlas novos extra_darkness/batuta/sombra (5+28+31 poses '
            'so4/so5/bt6/bt7/r_* sem slot) so no par solo/selecao, '
            'fallback equivalente, ticks/caixas intactos; '
            'Jhonatan fora; local sem subir, nao pronto */ /* 0.291.0')
    # imgLut: clamp + ramo extra
    troca("if(frame<0)frame=0;if(frame>305)frame=305; /* SOMBRA_TRIPLO_2026_12_24 meios andar Sombra */",
          "if(frame<0)frame=0;if(frame>369)frame=369; /* ATLAS_EXTRA_2026_12_27 */\n"
          " if(frame>=306){ /* atlas extra: so o dono le a pose nova;\n"
          "  * sem atlas/outro lutador = equivalente original */\n"
          "  static const short EXTRA_EQ[64]={"
          + ",".join(str(v) for v in eq) + "};\n"
          "  int dono=frame<311?0:frame<339?1:6;\n"
          "  C2D_SpriteSheet sh=frame<311?extraDarkness:\n"
          "   frame<339?extraBatuta:extraSombra;\n"
          "  int idx=frame<311?frame-306:frame<339?frame-311:frame-339;\n"
          "  int nn=frame<311?5:frame<339?28:31;\n"
          "  if(quem==dono&&imgAtlasOk(sh,idx,nn))\n"
          "   return C2D_SpriteSheetGetImage(sh,idx);\n"
          "  return imgLut(quem,EXTRA_EQ[frame-306]);}")
    # declaracoes dos sheets extra
    troca("static C2D_SpriteSheet varSheets[N_SELECAO];",
          "static C2D_SpriteSheet extraDarkness,extraBatuta,extraSombra;"
          " /* ATLAS_EXTRA_2026_12_27 */\n"
          "static C2D_SpriteSheet varSheets[N_SELECAO];")
    # garantirExtra + chamadas junto do garantirVar
    troca("/* 0.163.0 meios: so par solo/selecao/cards (igual var);",
          "/* ATLAS_EXTRA_2026_12_27: atlas extra so no par solo/\n"
          " * selecao (igual var/meio); turma/menu/time nao carregam\n"
          " * e caem no equivalente -- heap dos conjuntos grandes\n"
          " * identico. Sombra: junto do atlas sombra. */\n"
          "static void garantirExtra(int quer){\n"
          " if(quer&&atlasResidente[0]&&!extraDarkness)\n"
          "  extraDarkness=carregarAtlas(extra_darkness_t3x,\n"
          "   extra_darkness_t3x_size);\n"
          " else if(!quer&&extraDarkness){\n"
          "  C2D_SpriteSheetFree(extraDarkness);extraDarkness=NULL;}\n"
          " if(quer&&atlasResidente[1]&&!extraBatuta)\n"
          "  extraBatuta=carregarAtlas(extra_batuta_t3x,\n"
          "   extra_batuta_t3x_size);\n"
          " else if(!quer&&extraBatuta){\n"
          "  C2D_SpriteSheetFree(extraBatuta);extraBatuta=NULL;}\n"
          " if(quer&&sombra&&!extraSombra)\n"
          "  extraSombra=carregarAtlas(extra_sombra_t3x,\n"
          "   extra_sombra_t3x_size);\n"
          " else if(!quer&&extraSombra){\n"
          "  C2D_SpriteSheetFree(extraSombra);extraSombra=NULL;}}\n"
          "/* 0.163.0 meios: so par solo/selecao/cards (igual var);")
    src = src.replace("garantirVar(0);", "garantirVar(0);garantirExtra(0);")
    src = src.replace("garantirVar(1);", "garantirVar(1);garantirExtra(1);")
    # liberarLutador: solta extra do lutador que sai
    troca(" if(varSheets[quem]){C2D_SpriteSheetFree(varSheets[quem]);varSheets[quem]=NULL;}",
          " if(quem==0&&extraDarkness){C2D_SpriteSheetFree(extraDarkness);extraDarkness=NULL;}\n"
          " if(quem==1&&extraBatuta){C2D_SpriteSheetFree(extraBatuta);extraBatuta=NULL;}\n"
          " if(varSheets[quem]){C2D_SpriteSheetFree(varSheets[quem]);varSheets[quem]=NULL;}")
    # spriteT clamp
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>305)return; /* SOMBRA_TRIPLO_2026_12_24 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>369)return; /* ATLAS_EXTRA_2026_12_27 */")
    # Sombra padrao: frame extra passa direto + desenho no atlas extra
    troca("static int sombraFrameDoEstado(int clipId,int pose){\n"
          " if(clipId==CLIP_SOMBRA_CAIR_KO_TICK)return pose;",
          "static int sombraFrameDoEstado(int clipId,int pose){\n"
          " if(pose>=339)return pose; /* ATLAS_EXTRA_2026_12_27 */\n"
          " if(clipId==CLIP_SOMBRA_CAIR_KO_TICK)return pose;")
    troca(" C2D_SpriteSheet sheetS=sombra;\n int idxS=frame-132,nS=ATLAS_SOMBRA_N;",
          " C2D_SpriteSheet sheetS=sombra;\n int idxS=frame-132,nS=ATLAS_SOMBRA_N;\n"
          " if(frame>=339){ /* ATLAS_EXTRA_2026_12_27 */\n"
          "  sheetS=extraSombra;idxS=frame-339;nS=31;\n"
          "  if(!imgAtlasOk(sheetS,idxS,nS))\n"
          "   return desenharSombraSpriteInt(FR_SD_GUARDA,cx,pes,\n"
          "    altura,virado,escX,escY,inclinacao,flash,alfa,contorno);}")
    # refH do extra (canvas 104)
    troca("float refH=frame>=256?148.0f:168.0f;",
          "float refH=frame>=339?104.0f:frame>=256?148.0f:168.0f;"
          " /* ATLAS_EXTRA_2026_12_27 */")
    main_p.write_text(src)
    # 4) gfx.zip + partes + pinos remontar_gfx
    entradas = sorted(p for p in gfx.iterdir() if p.is_file())
    with zipfile.ZipFile(base / "gfx.zip", "w",
                         zipfile.ZIP_DEFLATED) as z:
        for p in entradas:
            z.write(p, f"gfx/{p.name}")
    dados = (base / "gfx.zip").read_bytes()
    metade = len(dados) // 2
    (base / "tools/gfx.zip.parte1").write_bytes(dados[:metade])
    (base / "tools/gfx.zip.parte2").write_bytes(dados[metade:])
    sha = hashlib.sha256(dados).hexdigest()
    rem = base / "tools/remontar_gfx.py"
    r = rem.read_text()
    r = re.sub(r"TAMANHO_ESPERADO = \d+", f"TAMANHO_ESPERADO = {len(dados)}", r)
    r = re.sub(r'SHA256_ESPERADO = "[0-9a-f]+"',
               f'SHA256_ESPERADO = "{sha}"', r)
    r = re.sub(r"ENTRADAS_ESPERADAS = \d+",
               f"ENTRADAS_ESPERADAS = {len(entradas)}", r)
    rem.write_text(r)
    man = {"data": "2026-12-27", "plataforma": "3ds",
           "total": len(registros), "gfx_entradas": len(entradas),
           "gfx_bytes": len(dados), "gfx_sha256": sha,
           "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"3ds: {len(registros)} poses extra, gfx.zip "
          f"{len(entradas)} entradas/{len(dados)} bytes sha256 {sha[:12]}")
    return man


def aplicar_r36s():
    base = RAIZ / "r36s-ports/aquela-galera"
    main_p = base / "src/main.c"
    src = main_p.read_text()
    manifesto_p = AQUI / "manifesto-r36s.json"
    if "ATLAS_EXTRA_2026_12_27" in src and manifesto_p.exists():
        print("r36s: atlas extra ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    # poses que faltam de verdade (todas menos aplicadas triplo7)
    aplicadas = set()
    man7 = base / "tools/triplo7-darkness-paridade-2026-12-27.json"
    if man7.exists():
        aplicadas = {v["pose"] for v in
                     json.loads(man7.read_text())["slots"].values()}
    faltam = [r for r in R36 if r[0] not in aplicadas]
    print("r36s faltam:", [r[0] for r in faltam])
    destino = base / "gamedata/sprites/guigo/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    registros = []
    # enum POSE_ atual (ordem) + BASE_B pra familia/base exata
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 186, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[115\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 115, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 186 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 186, (t, len(tabelas[t]))
    usados = {}
    novos_tokens = []
    for i, (pose, clip, alt, anc) in enumerate(faltam):
        token = "POSE_XR_" + pose[2:].upper()
        novos_tokens.append(token)
        # remapear quadro do clip proprio
        m = re.search(r"(static const QuadroClip " + clip +
                      r"\[[^\]]+\]\s*=\s*\{)(.*?)(\};)", src, re.S)
        assert m, clip
        corpo = m.group(2)
        entradas = [(cm.group(1), True, cm.span()) for cm in
                    re.finditer(r"\{(POSE_[A-Z_0-9]+)\s*,", corpo)]
        idx = escolher_quadro(entradas, usados.setdefault(clip, set()),
                              (i % 5 + 1) / 6.0)
        assert idx is not None, (pose, clip)
        usados[clip].add(idx)
        tok, _s, (a, b) = entradas[idx]
        corpo2 = corpo[:a] + "{" + token + "," + corpo[b:]
        src = src[:m.start(2)] + corpo2 + src[m.end(2):]
        # canvas/altura/ancora = pose-base (exibicao identica,
        # testes D2/D3); conteudo encaixado e reajustado ao
        # canvas da base sem mudar a fracao de altura
        base = pose_base(tok)
        bw, bh = tabelas["DARK_W"][base], tabelas["DARK_H"][base]
        molde = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
        molde.putpixel((0, bh - 1), (0, 0, 0, 255))
        tela, fator = encaixar(MOB / "guigo/skin1" / f"{pose}.png",
                               molde, frac_ref)
        if tela.size != (bw, bh):
            tela = tela.resize((bw, bh), Image.LANCZOS)
        arq = "extra_" + pose + ".png"
        tela.save(destino / arq, optimize=True)
        registros.append({"pose": pose, "token": token,
                          "pose_idx": 186 + i, "arquivo": arq,
                          "canvas": list(tela.size), "clip": clip,
                          "quadro": idx, "token_antes": tok,
                          "base_idx": base,
                          "alt": tabelas["POSE_ALT"][base],
                          "anc": tabelas["POSE_ANC"][base],
                          "fator_largura": round(fator, 4)})
    n = len(faltam)
    def troca(velho, novo, qtd=1):
        nonlocal src
        assert velho in src, velho[:80]
        src = src.replace(velho, novo, qtd)
    troca("#define NPOSE 186",
          f"#define NPOSE {186 + n} /* ATLAS_EXTRA_2026_12_27: "
          f"+{n} poses r_* do Darkness sem slot */")
    # enum: acrescenta tokens antes do fechamento (ancora ultimo token)
    troca("POSE_BLOQ15_C };",
          "POSE_BLOQ15_C, /* ATLAS_EXTRA_2026_12_27 */ "
          + ",".join(novos_tokens) + " };")
    # POSE_NAME
    troca('"bloquear15_c"\n};',
          '"bloquear15_c",'
          + ",".join(f'"extra_{r["pose"]}"' for r in registros) + "\n};")
    # POSE_ALT / POSE_ANC: acrescenta antes do }; de cada tabela
    for tabela, chave in (("POSE_ALT", "alt"), ("POSE_ANC", "anc")):
        m = re.search(r"(static const int " + tabela +
                      r"\[NPOSE\] = \{.*?)(\n\};)", src, re.S)
        assert m, tabela
        extra = "," + ",".join(str(r[chave]) for r in registros)
        src = src[:m.end(1)] + extra + src[m.start(2):]
    # DARKD_W: largura exibida igual a da pose-base
    m = re.search(r"(static const int DARKD_W\[NPOSE\] = \{.*?)(\n\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(
        str(tabelas["DARKD_W"][r["base_idx"]] or
            tabelas["DARK_W"][r["base_idx"]]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    m = re.search(r"(static const int DARKD_ANC\[NPOSE\] = \{.*?)(\n\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(
        str(tabelas["DARKD_ANC"][r["base_idx"]] or
            tabelas["POSE_ANC"][r["base_idx"]]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    # DARK_W / DARK_H
    for tabela, dim in (("DARK_W", 0), ("DARK_H", 1)):
        m = re.search(r"(static const int " + tabela +
                      r"\[NPOSE\] = \{.*?)(\n\};)", src, re.S)
        assert m, tabela
        extra = "," + ",".join(str(r["canvas"][dim]) for r in registros)
        src = src[:m.end(1)] + extra + src[m.start(2):]
    # poseBaseB: BASE_B cresce com a base de cada pose nova
    troca("static const int BASE_B[115]={",
          f"static const int BASE_B[{115 + n}]={{")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<186?BASE_B[pose-71]:pose; }",
          f"return pose>=71&&pose<{186 + n}?BASE_B[pose-71]:pose; }}"
          " /* ATLAS_EXTRA_2026_12_27 */")
    # poseSemArquivo: POSE_XR_* so tem arquivo no Darkness
    troca("""    case POSE_CAIR_C: return 1;
    default: return 0; } }""",
          """    case POSE_CAIR_C: return 1;
    /* ATLAS_EXTRA_2026_12_27: POSE_XR_* so no Darkness */
    """ + "\n    ".join(f"case {t}:" for t in novos_tokens)
          + """ return 1;
    default: return 0; } }""")
    # pinos de contagem/teto acompanham NPOSE novo
    src = src.replace("#define TEX_MAX 366",
                      "#define TEX_MAX 378 /* ATLAS_EXTRA_2026_12_27: "
                      "pior par 198+179=377 */")
    src = src.replace("TEX_MAX!=366", "TEX_MAX!=378")
    src = src.replace("NPOSE!=186", "NPOSE!=198")
    src = src.replace("NPOSE+180!=366", "NPOSE+180!=378")
    src = src.replace("texTotal!=366", "texTotal!=378")
    src = src.replace("NCHAR*NPOSE!=2046",
                      "NCHAR*NPOSE!=2178 /* ATLAS_EXTRA_2026_12_27 11x198 */")
    src = src.replace("conta[0]!=186||conta[1]!=179",
                      "conta[0]!=198||conta[1]!=179")
    src = src.replace("186+179>TEX_MAX", "198+179>TEX_MAX")
    src = src.replace("texTotal!=365", "texTotal!=377")
    src = src.replace("proprias+golpes+115!=NPOSE",
                      "proprias+golpes+127!=NPOSE")
    # versao + pinos
    src = src.replace('"2.192.0"', '"2.193.0"')
    troca('#define VERSAO "2.193.0"',
          '#define VERSAO "2.193.0" /* ATLAS_EXTRA_2026_12_27: '
          f'{n} poses r_* do Darkness sem slot viram POSE_XR_* '
          'com PNG proprio, token trocado em clip proprio, '
          'ticks/transform intactos; Jhonatan fora; local '
          'sem subir, nao pronto */')
    main_p.write_text(src)
    man = {"data": "2026-12-27", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses extra do Darkness")
    return man


if __name__ == "__main__":
    modo = sys.argv[1] if len(sys.argv) > 1 else "tudo"
    if modo in ("3ds", "tudo"):
        aplicar_3ds()
    if modo in ("r36s", "tudo"):
        aplicar_r36s()
