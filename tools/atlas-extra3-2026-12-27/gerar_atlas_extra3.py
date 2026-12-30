#!/usr/bin/env python3
"""Atlas extra 3 -- 2026-12-27 manha (local, sem subir).

Aplica as 24 poses s_* do Darkness (triplo8, Mobile 0.325.0)
que ficaram sem slot no 3DS e no R36S.
3DS: atlas novo extra_darkness2 em rgba5551, frames 434-457,
tokens FR_XD2_00..23, carregado so no par solo/selecao (igual
var/meio/extra; turma/menu/time nao carregam e caem no
equivalente = token original do clip, heap dos conjuntos
grandes identico). Token trocado num quadro sem hitbox do
clip semantico; ticks/transform/caixas intactos.
R36S: NPOSE 198->222, poses viram POSE_XS_* com PNG proprio
em guigo/skin1 (extra_s_*.png), token trocado em clip proprio
do Darkness, canvas/altura/ancora = pose-base do slot,
poseSemArquivo so-Darkness, TEX_MAX 378->402 (pior par
222+179=401). Teleporte sem clip proprio no R36S: entra no
CLIP_ESQUIVA_DARK (declarado).
Nada apagado, levas/historia intactas, Sombra sem duplicar.
60%/40%, Jhonatan fora.
Uso: gerar_atlas_extra3.py [3ds|r36s|tudo]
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

# (pose, clip 3DS, clip R36S) na ordem das trocas do triplo8
POSES = [
 ("s_bloquear_antebracos_garras", "CLIP_DARK_BLOQUEAR_TICK_Q", "CLIP_BLOQUEAR_DARK"),
 ("s_bloquear_agachado_garras", "CLIP_DARK_BLOQUEAR_AGACH_TICK_Q", "CLIP_BLOQUEAR_BAIXO_DARK"),
 ("s_agachar_mao_joelho_garras", "CLIP_DARK_AGACHAR_TICK_Q", "CLIP_AGACHADO_DARK"),
 ("s_impacto_guarda_recua_garras", "CLIP_DARK_BLOQUEAR_TICK_Q", "CLIP_GUARDA_SEG_PE_DARK"),
 ("s_impacto_agachado_recua_garras", "CLIP_DARK_BLOQUEAR_AGACH_TICK_Q", "CLIP_GUARDA_SEG_BAIXA_DARK"),
 ("s_apanhar_tronco_garras", "CLIP_DARK_APANHAR_TICK_Q", "CLIP_APANHAR_DARK"),
 ("s_apanhar_aereo_caindo_garras", "CLIP_DARK_APANH_AR_TICK_Q", "CLIP_APANHAR_AEREO_DARK"),
 ("s_garra_baixa_prep", "CLIP_GARRA1_TICK_Q", "CLIP_SOCO_BAIXO_DARK"),
 ("s_rasteira_perna_garra_chao", "CLIP_DARK_CHUTE_TICK_Q", "CLIP_CHUTE_BAIXO_DARK"),
 ("s_dash_tras_passo_garras", "CLIP_DARK_DASH_TRAS_TICK_Q", "CLIP_DASH_TRAS_DARK"),
 ("s_virar_agachado_olhar_garras", "CLIP_DARK_VIRAR_AGACH_TICK_Q", "CLIP_VIRAR_AGACHADO_DARK"),
 ("s_pouso_joelhos_garras", "CLIP_DARK_POUSO_TICK_Q", "CLIP_POUSO_DARK"),
 ("s_pouso_agachado_mao_chao", "CLIP_DARK_POUSO_TICK_Q", "CLIP_POUSO_DARK"),
 ("s_entrar_guarda_passo_garras", "CLIP_DARK_BLOQ_TROCA_TICK_Q", "CLIP_GUARDA_ENTRADA_PE_DARK"),
 ("s_sair_guarda_relaxa_garras", "CLIP_DARK_BLOQ_TROCA_TICK_Q", "CLIP_GUARDA_SAIDA_DARK"),
 ("s_subir_guarda_garras", "CLIP_DARK_AGACHAR_TICK_Q", "CLIP_AGACHAR_SUBIR_DARK"),
 ("s_descer_agachando_garras", "CLIP_DARK_AGACHAR_TICK_Q", "CLIP_AGACHAR_DESCER_DARK"),
 ("s_pre_pulo_agachado_garras", "CLIP_DARK_PULAR_TICK_Q", "CLIP_PULO_DARK"),
 ("s_corrida_inicio_lanco_garras", "CLIP_DARK_CORRER_TICK_Q", "CLIP_CORRER_DARK"),
 ("s_andar_inicio_passo_garras", "CLIP_DARK_ANDAR_TICK_Q", "CLIP_ANDAR_DARK"),
 ("s_andar_fim_guarda_garras", "CLIP_DARK_ANDAR_TICK_Q", "CLIP_ANDAR_DARK"),
 ("s_teleporte_agachado_garras", "CLIP_TELEPORTE_TICK_Q", "CLIP_ESQUIVA_DARK"),
 ("s_rekka1_prep_garra", "CLIP_GARRA1_TICK_Q", "CLIP_GARRA_DARK1"),
 ("s_empurrao_cd_prep_garras", "CLIP_DARK_SOCO_TICK_Q", "CLIP_CD_DARK"),
]
FRAME0 = 434


def encaixar(fonte_path, molde, frac_ref):
    fonte = Image.open(fonte_path).convert("RGBA")
    fonte = par.limpar_fragmentos(fonte)
    fonte = fonte.crop(fonte.getchannel("A").getbbox())
    return par._encaixar_triplo(fonte, molde, frac_ref)


def valores_enum(src):
    vals = {}
    for bloco in re.findall(r"enum\s*\{(.*?)\};", src, re.S):
        atual = None
        for item in bloco.split(","):
            item = re.sub(r"/\*.*?\*/", "", item, flags=re.S).strip()
            m = re.match(r"(FR_[A-Z_0-9]+)(?:=(\d+))?$", item)
            if not m:
                continue
            atual = int(m.group(2)) if m.group(2) else (
                0 if atual is None else atual + 1)
            vals[m.group(1)] = atual
    for n, v in re.findall(r"\b(FR_[A-Z_0-9]+)=(\d+)", src):
        vals.setdefault(n, int(v))
    return vals


def escolher_quadro(entradas, usados, frac_alvo):
    cont = Counter(t for t, _, _ in entradas)
    n = len(entradas)
    cand = []
    for i, (tok, sem_hit, _s) in enumerate(entradas):
        if i in usados or not sem_hit or i == 0 or i == n - 1:
            continue
        if tok.startswith("FR_X") or tok.startswith("POSE_X"):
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
    if "ATLAS_EXTRA3_2026_12_27" in src and manifesto_p.exists():
        print("3ds: atlas extra3 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    enum = valores_enum(src)
    registros = []
    # 1) PNGs + .t3s + stub
    idle = Image.open(gfx / "darkness_var43.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    molde = Image.new("RGBA", (128, 104), (0, 0, 0, 0))
    molde.putpixel((0, 103), (0, 0, 0, 255))
    linhas = ["--atlas -f rgba5551 -z auto"]
    for i, (pose, _c3, _cr) in enumerate(POSES):
        tela, fator = encaixar(MOB / "guigo/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_darkness2_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_darkness2.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_darkness2_t3x.h").write_text(
        "/* stub atlas extra_darkness2 p/ syntax check "
        "(2026-12-27 atlas extra3) */\n"
        "static const unsigned char extra_darkness2_t3x[]={0};\n"
        "static const unsigned int extra_darkness2_t3x_size=1;\n")
    # 2) remapear tokens nos clips
    usados = {}
    eq = []
    for i, (pose, clip, _cr) in enumerate(POSES):
        m = re.search(r"(static const ClipQuadro " + clip +
                      r"\[(\d+)\]=\{)(.*?)(\};)", src, re.S)
        assert m, clip
        corpo = m.group(3)
        entradas = []
        for cm in re.finditer(r"CQ\(([A-Z_0-9]+),([^)]*)\)", corpo):
            args = cm.group(2).split(",")
            sem_hit = [a.strip() for a in args[-4:]] == ["0"] * 4
            entradas.append((cm.group(1), sem_hit, cm.span()))
        idx = escolher_quadro(entradas, usados.setdefault(clip, set()),
                              (i % 5 + 1) / 6.0)
        assert idx is not None, (pose, clip)
        usados[clip].add(idx)
        tok, _sh, (a, b) = entradas[idx]
        novo = f"FR_XD2_{i:02d}"
        trecho = corpo[a:b]
        corpo2 = corpo[:a] + trecho.replace(tok, novo, 1) + corpo[b:]
        src = src[:m.start(3)] + corpo2 + src[m.end(3):]
        eq.append(enum.get(tok, 0))
        registros[i].update({"clip": clip, "quadro": idx,
                             "token_antes": tok, "token": novo,
                             "equivalente": enum.get(tok, 0)})
    assert len(eq) == 24

    def troca(velho, novo, qtd=1):
        nonlocal src
        assert velho in src, velho[:90]
        src = src.replace(velho, novo, qtd)

    troca('#include "extra_pv_t3x.h" /* ATLAS_EXTRA2_2026_12_27 */',
          '#include "extra_pv_t3x.h" /* ATLAS_EXTRA2_2026_12_27 */\n'
          '#include "extra_darkness2_t3x.h" /* ATLAS_EXTRA3_2026_12_27 */')
    defs = [f"#define FR_XD2_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XV_05 433",
          "#define FR_XV_05 433\n"
          "/* ATLAS_EXTRA3_2026_12_27 frames extra 434-457 (s_* Darkness) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.303.0"',
          '#define VERSAO_JOGO "0.304.0" /* ATLAS_EXTRA3_2026_12_27: '
          'atlas novo extra_darkness2 (24 poses s_* do Darkness '
          'triplo8 sem slot) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos; Jhonatan fora; '
          'local sem subir, nao pronto */ /* 0.303.0')
    troca("if(frame<0)frame=0;if(frame>433)frame=433; /* ATLAS_EXTRA2_2026_12_27 */",
          "if(frame<0)frame=0;if(frame>457)frame=457; /* ATLAS_EXTRA3_2026_12_27 */")
    m = re.search(r"static const short EXTRA_EQ\[128\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 152
    src = (src[:m.start()] + f"static const short EXTRA_EQ[152]="
           f"{{{eq_total}}};" + src[m.end():])
    troca("  int dono=frame<311?0:frame<339?1:frame<394?6:frame<398?2:frame<401?3:frame<403?4:frame<410?5:frame<416?7:frame<422?9:frame<428?10:11; /* ATLAS_EXTRA2_2026_12_27 */",
          "  int dono=frame<311?0:frame<339?1:frame<394?6:frame<398?2:frame<401?3:frame<403?4:frame<410?5:frame<416?7:frame<422?9:frame<428?10:frame<434?11:0; /* ATLAS_EXTRA3_2026_12_27 */")
    troca("   frame<422?extraRafael:frame<428?extraGil:extraPv;",
          "   frame<422?extraRafael:frame<428?extraGil:\n"
          "   frame<434?extraPv:extraDarkness2;")
    # idx/nn: localizar linhas atuais
    m = re.search(r"  int idx=frame<311[^\n]*;", src)
    assert m, "idx"
    troca(m.group(0),
          "  int idx=frame<311?frame-306:frame<339?frame-311:"
          "frame<370?frame-339:frame<394?frame-370:"
          "frame<398?frame-394:frame<401?frame-398:"
          "frame<403?frame-401:frame<410?frame-403:"
          "frame<416?frame-410:frame<422?frame-416:"
          "frame<428?frame-422:frame<434?frame-428:frame-434;")
    m = re.search(r"  int nn=frame<311[^\n]*;", src)
    assert m, "nn"
    troca(m.group(0),
          "  int nn=frame<311?5:frame<339?28:frame<370?31:"
          "frame<394?24:frame<398?4:frame<401?3:frame<403?2:"
          "frame<410?7:frame<434?6:24;")
    troca("static C2D_SpriteSheet extraNuscas,extraPiu,extraMushi,extraAlex,extraJao,extraRafael,extraGil,extraPv; /* ATLAS_EXTRA2_2026_12_27 */",
          "static C2D_SpriteSheet extraNuscas,extraPiu,extraMushi,extraAlex,extraJao,extraRafael,extraGil,extraPv; /* ATLAS_EXTRA2_2026_12_27 */\n"
          "static C2D_SpriteSheet extraDarkness2; /* ATLAS_EXTRA3_2026_12_27 */")
    troca(" else if(!quer&&extraPv){\n"
          "  C2D_SpriteSheetFree(extraPv);extraPv=NULL;}}",
          " else if(!quer&&extraPv){\n"
          "  C2D_SpriteSheetFree(extraPv);extraPv=NULL;}\n"
          " /* ATLAS_EXTRA3_2026_12_27: s_* do Darkness so residente */\n"
          " if(quer&&atlasResidente[0]&&!extraDarkness2)\n"
          "  extraDarkness2=carregarAtlas(extra_darkness2_t3x,\n"
          "   extra_darkness2_t3x_size);\n"
          " else if(!quer&&extraDarkness2){\n"
          "  C2D_SpriteSheetFree(extraDarkness2);extraDarkness2=NULL;}}")
    troca(" if(quem==0&&extraDarkness){C2D_SpriteSheetFree(extraDarkness);extraDarkness=NULL;}",
          " if(quem==0&&extraDarkness){C2D_SpriteSheetFree(extraDarkness);extraDarkness=NULL;}\n"
          " if(quem==0&&extraDarkness2){C2D_SpriteSheetFree(extraDarkness2);extraDarkness2=NULL;} /* ATLAS_EXTRA3_2026_12_27 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>433)return; /* ATLAS_EXTRA2_2026_12_27 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>457)return; /* ATLAS_EXTRA3_2026_12_27 */")
    main_p.write_text(src)
    # gfx.zip + partes + pinos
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
    man = {"data": "2026-12-27", "plataforma": "3ds", "total": 24,
           "gfx_entradas": len(entradas), "gfx_bytes": len(dados),
           "gfx_sha256": sha, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"3ds: 24 poses extra3, gfx.zip {len(entradas)} "
          f"entradas/{len(dados)} bytes sha256 {sha[:12]}")
    for r in registros:
        print(r["pose"], "frame", r["frame"], r["clip"], "quadro",
              r["quadro"], r["token_antes"], "->", r["token"],
              "eq", r["equivalente"], "canvas", r["canvas"])
    return man


def aplicar_r36s():
    base = RAIZ / "r36s-ports/aquela-galera"
    main_p = base / "src/main.c"
    src = main_p.read_text()
    manifesto_p = AQUI / "manifesto-r36s.json"
    if "ATLAS_EXTRA3_2026_12_27" in src and manifesto_p.exists():
        print("r36s: atlas extra3 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/guigo/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 198, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[127\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 127, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 198 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 198, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XS_" + pose[2:].upper()
        novos_tokens.append(token)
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
        base_idx = pose_base(tok)
        bw, bh = tabelas["DARK_W"][base_idx], tabelas["DARK_H"][base_idx]
        molde = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
        molde.putpixel((0, bh - 1), (0, 0, 0, 255))
        tela, fator = encaixar(MOB / "guigo/skin1" / f"{pose}.png",
                               molde, frac_ref)
        if tela.size != (bw, bh):
            tela = tela.resize((bw, bh), Image.LANCZOS)
        arq = "extra_" + pose + ".png"
        tela.save(destino / arq, optimize=True)
        registros.append({"pose": pose, "token": token,
                          "pose_idx": 198 + i, "arquivo": arq,
                          "canvas": list(tela.size), "clip": clip,
                          "quadro": idx, "token_antes": tok,
                          "base_idx": base_idx,
                          "alt": tabelas["POSE_ALT"][base_idx],
                          "anc": tabelas["POSE_ANC"][base_idx],
                          "fator_largura": round(fator, 4)})
    n = 24

    def troca(velho, novo, qtd=1):
        nonlocal src
        assert velho in src, velho[:90]
        src = src.replace(velho, novo, qtd)

    troca("#define NPOSE 198",
          "#define NPOSE 222 /* ATLAS_EXTRA3_2026_12_27: "
          "+24 poses s_* do Darkness sem slot */")
    troca("POSE_XR_ESPECIAL_SAIDA_GARRA };",
          "POSE_XR_ESPECIAL_SAIDA_GARRA, /* ATLAS_EXTRA3_2026_12_27 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_r_especial_saida_garra"\n};',
          '"extra_r_especial_saida_garra",'
          + ",".join(f'"extra_{r["pose"]}"' for r in registros) + "\n};")
    for tabela, chave in (("POSE_ALT", "alt"), ("POSE_ANC", "anc")):
        m = re.search(r"(static const int " + tabela +
                      r"\[NPOSE\] = \{.*?)(\n\};)", src, re.S)
        assert m, tabela
        extra = "," + ",".join(str(r[chave]) for r in registros)
        src = src[:m.end(1)] + extra + src[m.start(2):]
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
    for tabela, dim in (("DARK_W", 0), ("DARK_H", 1)):
        m = re.search(r"(static const int " + tabela +
                      r"\[NPOSE\] = \{.*?)(\n\};)", src, re.S)
        assert m, tabela
        extra = "," + ",".join(str(r["canvas"][dim]) for r in registros)
        src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("static const int BASE_B[127]={",
          "static const int BASE_B[151]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<198?BASE_B[pose-71]:pose; }",
          "return pose>=71&&pose<222?BASE_B[pose-71]:pose; }"
          " /* ATLAS_EXTRA3_2026_12_27 */")
    troca("    case POSE_XR_ESPECIAL_SAIDA_GARRA: return 1;",
          "    case POSE_XR_ESPECIAL_SAIDA_GARRA: return 1;\n"
          "    /* ATLAS_EXTRA3_2026_12_27: POSE_XS_* so no Darkness */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return 1;")
    # pinos de contagem/teto acompanham NPOSE novo
    src = src.replace("#define TEX_MAX 378",
                      "#define TEX_MAX 402 /* ATLAS_EXTRA3_2026_12_27: "
                      "pior par 222+179=401 */")
    src = src.replace("TEX_MAX!=378", "TEX_MAX!=402")
    src = src.replace("NPOSE+180!=378", "NPOSE+180!=402")
    src = src.replace("texTotal!=378", "texTotal!=402")
    src = src.replace("texTotal!=377", "texTotal!=401")
    src = src.replace("NCHAR*NPOSE!=2178", "NCHAR*NPOSE!=2442")
    src = src.replace("NPOSE!=198", "NPOSE!=222")
    src = src.replace("conta[0]!=198", "conta[0]!=222")
    src = src.replace("198+179>TEX_MAX", "222+179>TEX_MAX")
    src = src.replace("proprias+golpes+127!=NPOSE",
                      "proprias+golpes+151!=NPOSE")
    src = src.replace('"2.203.0"', '"2.204.0"')
    troca('#define VERSAO "2.204.0"',
          '#define VERSAO "2.204.0" /* ATLAS_EXTRA3_2026_12_27: '
          '24 poses s_* do Darkness sem slot viram POSE_XS_* '
          'com PNG proprio, token trocado em clip proprio '
          '(teleporte no clip esquiva, declarado), '
          'ticks/transform intactos; Jhonatan fora; local '
          'sem subir, nao pronto */')
    main_p.write_text(src)
    man = {"data": "2026-12-27", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses extra3 do Darkness")
    for r in registros:
        print(r["pose"], r["token"], r["clip"], "quadro", r["quadro"],
              r["token_antes"], "base", r["base_idx"], r["canvas"])
    return man


if __name__ == "__main__":
    modo = sys.argv[1] if len(sys.argv) > 1 else "tudo"
    if modo in ("3ds", "tudo"):
        aplicar_3ds()
    if modo in ("r36s", "tudo"):
        aplicar_r36s()
