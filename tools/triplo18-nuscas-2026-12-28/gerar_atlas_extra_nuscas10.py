"""Atlas extra nuscas10 -- triplo18 Nuscas 2026-12-28 (local, sem subir).
24 n18_* em extra_nuscas10 rgba5551 frames 2786-2809 FR_XN10, dono 2;
so par solo/selecao, fallback equivalente. R36S NPOSE 2166->2190
POSE_XN18_* PNG proprio nuscas. Clips proprios/genericos/vizinhos declarados. Ticks/caixas intactos, nada apagado, copia sem
duplicar. 74%/26%, Jhonatan fora."""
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

# (pose, clip 3DS, clip R36S) reacao/movimentacao; vizinhos declarados se clip proprio esgotar
POSES = [
 ("n18_entrada_prep", "CLIP_NUSCAS_ENTRADA_TICK_Q", "CLIP_ENTRADA_NUSCAS"),
 ("n18_entrada_volta", "CLIP_NUSCAS_ENTRADA_TICK_Q", "CLIP_ENTRADA_NUSCAS"),
 ("n18_taunt_prep", "CLIP_NUSCAS_TAUNT_TICK_Q", "CLIP_TAUNT_NUSCAS"),
 ("n18_taunt_volta", "CLIP_NUSCAS_TAUNT_TICK_Q", "CLIP_TAUNT_NUSCAS"),
 ("n18_pular_prep", "CLIP_NUSCAS_REC_AEREA_TICK_Q", "CLIP_APANHAR_AEREO_NUSCAS"),
 ("n18_pular_volta", "CLIP_NUSCAS_REC_AEREA_TICK_Q", "CLIP_APANHAR_AEREO_NUSCAS"),
 ("n18_apanhar_prep", "CLIP_NUSCAS_APANHAR_TICK_Q", "CLIP_APANHAR_NUSCAS"),
 ("n18_apanhar_volta", "CLIP_NUSCAS_APANHAR_TICK_Q", "CLIP_APANHAR_NUSCAS"),
 ("n18_bloquear_prep", "CLIP_NUSCAS_BLOQUEAR_TICK_Q", "CLIP_BLOQUEAR_NUSCAS"),
 ("n18_bloquear_volta", "CLIP_NUSCAS_BLOQUEAR_AGACH_TICK_Q", "CLIP_BLOQUEAR_BAIXO_NUSCAS"),
 ("n18_agachar_prep", "CLIP_NUSCAS_AGACHAR_TICK_Q", "CLIP_GUARDA_SEG_BAIXA_NUSCAS"),
 ("n18_agachar_volta", "CLIP_NUSCAS_AGACHAR_TICK_Q", "CLIP_GUARDA_SEG_BAIXA_NUSCAS"),
 ("n18_cair_prep", "CLIP_NUSCAS_QUEDA_PEND_TICK_Q", "CLIP_CAIR_CHAO_NUSCAS"),
 ("n18_cair_volta", "CLIP_NUSCAS_CAIR_CHAO_TICK_Q", "CLIP_CAIR_CHAO_NUSCAS"),
 ("n18_levantar_prep", "CLIP_NUSCAS_LEVANTAR_TICK_Q", "CLIP_ASSENTA_GETUP_NUSCAS"),
 ("n18_levantar_volta", "CLIP_NUSCAS_LEVANTAR_TICK_Q", "CLIP_ASSENTA_GETUP_NUSCAS"),
 ("n18_rolamento_prep", "CLIP_NUSCAS_ROLAMENTO_TICK_Q", "CLIP_CAIR_CHAO_NUSCAS"),
 ("n18_rolamento_volta", "CLIP_NUSCAS_ROLAMENTO_TICK_Q", "CLIP_CAIR_CHAO_NUSCAS"),
 ("n18_esquiva_prep", "CLIP_NUSCAS_ESQUIVA_TICK_Q", "CLIP_VIRAR_GUARDA_NUSCAS"),
 ("n18_esquiva_volta", "CLIP_NUSCAS_ESQUIVA_TICK_Q", "CLIP_VIRAR_GUARDA_NUSCAS"),
 ("n18_rec_aerea_prep", "CLIP_NUSCAS_REC_AEREA_TICK_Q", "CLIP_APANHAR_AEREO_NUSCAS"),
 ("n18_rec_aerea_volta", "CLIP_NUSCAS_REC_AEREA_TICK_Q", "CLIP_APANHAR_AEREO_NUSCAS"),
 ("n18_andar_tras_prep", "CLIP_NUSCAS_ANDAR_TICK_Q", "CLIP_IDLE_NUSCAS"),
 ("n18_andar_tras_volta", "CLIP_NUSCAS_ANDAR_TICK_Q", "CLIP_IDLE_NUSCAS"),
]
FRAME0 = 2786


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
        if i in usados or not sem_hit:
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
        if i == 0 or i == n - 1:
            score -= 1.5  # ponta do clip so se nao houver meio livre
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
    if "TRIPLO18_NUSCAS_2026_12_28" in src and manifesto_p.exists():
        print("3ds: atlas extra nuscas10 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    enum = valores_enum(src)
    registros = []
    # 1) PNGs + .t3s + stub
    idle = Image.open(gfx / "batuta_var43.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    molde = Image.new("RGBA", (128, 104), (0, 0, 0, 0))
    molde.putpixel((0, 103), (0, 0, 0, 255))
    linhas = ["--atlas -f rgba5551 -z auto"]
    for i, (pose, _c3, _cr) in enumerate(POSES):
        tela, fator = encaixar(MOB / "nuscas/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_nuscas10_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_nuscas10.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_nuscas10_t3x.h").write_text(
        "/* stub atlas extra_nuscas10 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_nuscas10_t3x[]={0};\n"
        "static const unsigned int extra_nuscas10_t3x_size=1;\n")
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
        novo = f"FR_XN10_{i:02d}"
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

    troca('#include "extra_batuta12_t3x.h" /* TRIPLO18_BATUTA_2026_12_28 */',
          '#include "extra_batuta12_t3x.h" /* TRIPLO18_BATUTA_2026_12_28 */\n'
          '#include "extra_nuscas10_t3x.h" /* TRIPLO18_NUSCAS_2026_12_28 */')
    defs = [f"#define FR_XN10_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XB12_23 2785",
          "#define FR_XB12_23 2785\n"
          "/* TRIPLO18_NUSCAS_2026_12_28 frames extra 2786-2809 (n18_* Nuscas) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.446.0"',
          '#define VERSAO_JOGO "0.447.0" /* TRIPLO18_NUSCAS_2026_12_28: '
          'atlas novo extra_nuscas10 (24 poses n18_* do Nuscas '
          'preparacao/volta de entrada/taunt/pular/apanhar/bloquear/agachar/cair/levantar/rolamento/esquiva/rec_aerea/andar_tras) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Nuscas 408->432; '
          'Jhonatan fora; local sem subir, nao pronto */ /* 0.446.0')
    troca("if(frame<0)frame=0;if(frame>2785)frame=2785; /* TRIPLO18_BATUTA_2026_12_28 */",
          "if(frame<0)frame=0;if(frame>2809)frame=2809; /* TRIPLO18_NUSCAS_2026_12_28 */")
    m = re.search(r"static const short EXTRA_EQ\[2480\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 2504
    src = (src[:m.start()] + f"static const short EXTRA_EQ[2504]="
           f"{{{eq_total}}};" + src[m.end():])
    src, nch = re.subn(r"(frame<2762\?0:)1;", r"\g<1>frame<2786?1:2;", src, count=1); assert nch == 1, "cadeia dono"
    src, nch = re.subn(r"(frame<2762\?extraDarkness12:)extraBatuta12;", r"\g<1>frame<2786?extraBatuta12:extraNuscas10;", src, count=1); assert nch == 1, "cadeia atlas"
    src, nch = re.subn(r"(frame<2762\?frame-2738:)frame-2762;", r"\g<1>frame<2786?frame-2762:frame-2786;", src, count=1); assert nch == 1, "cadeia indice"
    troca("static C2D_SpriteSheet extraBatuta12; /* TRIPLO18_BATUTA_2026_12_28 */",
          "static C2D_SpriteSheet extraBatuta12; /* TRIPLO18_BATUTA_2026_12_28 */\n"
          "static C2D_SpriteSheet extraNuscas10; /* TRIPLO18_NUSCAS_2026_12_28 */")
    troca(" /* TRIPLO18_BATUTA_2026_12_28: bt18_* do Batuta so residente */\n"
          " if(quer&&atlasResidente[1]&&!extraBatuta12)\n"
          "  extraBatuta12=carregarAtlas(extra_batuta12_t3x,\n"
          "   extra_batuta12_t3x_size);\n"
          " else if(!quer&&extraBatuta12){\n"
          "  C2D_SpriteSheetFree(extraBatuta12);extraBatuta12=NULL;}",
          " /* TRIPLO18_BATUTA_2026_12_28: bt18_* do Batuta so residente */\n"
          " if(quer&&atlasResidente[1]&&!extraBatuta12)\n"
          "  extraBatuta12=carregarAtlas(extra_batuta12_t3x,\n"
          "   extra_batuta12_t3x_size);\n"
          " else if(!quer&&extraBatuta12){\n"
          "  C2D_SpriteSheetFree(extraBatuta12);extraBatuta12=NULL;}\n"
          " /* TRIPLO18_NUSCAS_2026_12_28: n18_* do Nuscas so residente */\n"
          " if(quer&&atlasResidente[2]&&!extraNuscas10)\n"
          "  extraNuscas10=carregarAtlas(extra_nuscas10_t3x,\n"
          "   extra_nuscas10_t3x_size);\n"
          " else if(!quer&&extraNuscas10){\n"
          "  C2D_SpriteSheetFree(extraNuscas10);extraNuscas10=NULL;}")
    troca(" if(quem==1&&extraBatuta12){C2D_SpriteSheetFree(extraBatuta12);extraBatuta12=NULL;} /* TRIPLO18_BATUTA_2026_12_28 */",
          " if(quem==1&&extraBatuta12){C2D_SpriteSheetFree(extraBatuta12);extraBatuta12=NULL;} /* TRIPLO18_BATUTA_2026_12_28 */\n"
          " if(quem==2&&extraNuscas10){C2D_SpriteSheetFree(extraNuscas10);extraNuscas10=NULL;} /* TRIPLO18_NUSCAS_2026_12_28 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>2785)return; /* TRIPLO18_BATUTA_2026_12_28 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>2809)return; /* TRIPLO18_NUSCAS_2026_12_28 */")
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
    man = {"data": "2026-12-28", "plataforma": "3ds", "total": 24,
           "gfx_entradas": len(entradas), "gfx_bytes": len(dados),
           "gfx_sha256": sha, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"3ds: 24 poses extra nuscas10, gfx.zip {len(entradas)} "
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
    if "TRIPLO18_NUSCAS_2026_12_28" in src and manifesto_p.exists():
        print("r36s: POSE_XN18 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/nuscas/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 2166, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[2095\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 2095, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 2166 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 2166, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XN18_" + pose[4:].upper()
        novos_tokens.append(token)
        m = re.search(r"(static const QuadroClip " + clip +
                      r"\[[^\]]+\]\s*=\s*\{)(.*?)(\};)", src, re.S)
        assert m, clip
        corpo = m.group(2)
        entradas = [(cm.group(1), True, cm.span()) for cm in
                    re.finditer(r"\{(POSE_[A-Z_0-9]+)\s*,", corpo)]
        # quadros com canvas-base alto p/ nao achatar a pose
        # (derrota/cair em quadro deitado 281x78, max estreito)
        override = {}
        if pose in override:
            idx = override[pose]
            assert idx not in usados.setdefault(clip, set())
        else:
            idx = escolher_quadro(entradas,
                                  usados.setdefault(clip, set()),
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
        tela, fator = encaixar(MOB / "nuscas/skin1" / f"{pose}.png",
                               molde, frac_ref)
        if tela.size != (bw, bh):
            tela = tela.resize((bw, bh), Image.LANCZOS)
        arq = "extra_" + pose + ".png"
        tela.save(destino / arq, optimize=True)
        registros.append({"pose": pose, "token": token,
                          "pose_idx": 2166 + i, "arquivo": arq,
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

    troca("#define NPOSE 2166 /* TRIPLO18_BATUTA_2026_12_28: +24 poses bt18_* do Batuta */",
          "#define NPOSE 2190 /* TRIPLO18_NUSCAS_2026_12_28: "
          "+24 poses n18_* do Nuscas */")
    troca("POSE_XB18_ANDAR_TRAS_VOLTA };",
          "POSE_XB18_ANDAR_TRAS_VOLTA, /* TRIPLO18_NUSCAS_2026_12_28 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_bt18_andar_tras_volta"\n};',
          '"extra_bt18_andar_tras_volta",'
          + ",".join(f'"extra_{r["pose"]}"' for r in registros) + "\n};")
    for tabela, chave in (("POSE_ALT", "alt"), ("POSE_ANC", "anc")):
        m = re.search(r"(static const int " + tabela +
                      r"\[NPOSE\] = \{.*?)(\n\};)", src, re.S)
        assert m, tabela
        extra = "," + ",".join(str(r[chave]) for r in registros)
        src = src[:m.end(1)] + extra + src[m.start(2):]
    for tabela in ("BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        m = re.search(r"(static const int " + tabela +
                      r"\[NPOSE\] = \{.*?)(\n\};)", src, re.S)
        assert m, tabela
        extra = "," + ",".join(str(tabelas[tabela][r["base_idx"]])
                               for r in registros)
        src = src[:m.end(1)] + extra + src[m.start(2):]
    for tabela, dim in (("DARK_W", 0), ("DARK_H", 1)):
        m = re.search(r"(static const int " + tabela +
                      r"\[NPOSE\] = \{.*?)(\n\};)", src, re.S)
        assert m, tabela
        extra = "," + ",".join(str(r["canvas"][dim]) for r in registros)
        src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("static const int BASE_B[2095]={",
          "static const int BASE_B[2119]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<2166?BASE_B[pose-71]:pose;",
          "return pose>=71&&pose<2190?BASE_B[pose-71]:pose;")
    troca("    case POSE_XB18_ANDAR_TRAS_VOLTA: return !(ch==1||ch==9);",
          "    case POSE_XB18_ANDAR_TRAS_VOLTA: return !(ch==1||ch==9);\n"
          "    /* TRIPLO18_NUSCAS_2026_12_28: POSE_XN18_* so no Nuscas */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==2||ch==9);")
    src = src.replace("#define TEX_MAX 2537 /* TRIPLO18_BATUTA_2026_12_28: pior par 2166+371=2537 */",
                      "#define TEX_MAX 2561 /* TRIPLO18_NUSCAS_2026_12_28: pior par 2190+371=2561 */")
    src = src.replace("TEX_MAX!=2537", "TEX_MAX!=2561")
    src = src.replace("texTotal!=2537", "texTotal!=2561")
    src = src.replace("NPOSE+371!=2537", "NPOSE+371!=2561")
    src = src.replace("NCHAR*NPOSE!=23826", "NCHAR*NPOSE!=24090")
    src = src.replace("NPOSE!=2166", "NPOSE!=2190")
    src = src.replace("conta[0]!=2166", "conta[0]!=2190")
    src = src.replace("2166+371>TEX_MAX", "2190+371>TEX_MAX")
    src = src.replace("proprias+golpes+2095!=NPOSE", "proprias+golpes+2119!=NPOSE")
    src = src.replace("for(p2=1974;p2<NPOSE;p2++) /* TRIPLO18_BATUTA_2026_12_28: cache enche teto 2537 */", "for(p2=1998;p2<NPOSE;p2++) /* TRIPLO18_NUSCAS_2026_12_28: cache enche teto 2561 */")
    src = src.replace('"2.334.0"', '"2.335.0"')
    src = src.replace("ultima!=2165", "ultima!=2189")
    src = src.replace("if(conta[0]!=347) ok=0; /* espelho Nuscas: 347 (179+24 n11+24 n12+24 n13+24 n14+24 n15+24 n16+24 n17) TRIPLO17_NUSCAS_2026_12_28 */","if(conta[0]!=371) ok=0; /* espelho Nuscas: 371 (179+24 n11+24 n12+24 n13+24 n14+24 n15+24 n16+24 n17+24 n18) TRIPLO18_NUSCAS_2026_12_28 */")
    src = src.replace("p2<(c2?347:NPOSE) /* TRIPLO17_NUSCAS_2026_12_28 espelho Nuscas 347 */","p2<(c2?371:NPOSE) /* TRIPLO18_NUSCAS_2026_12_28 espelho Nuscas 371 */")
    troca('#define VERSAO "2.335.0"',
          '#define VERSAO "2.335.0" /* TRIPLO18_NUSCAS_2026_12_28: '
          '24 poses n18_* do Nuscas viram POSE_XN18_* '
          'com PNG proprio nuscas, token trocado em clip proprio/vizinho '
          '(declarados), Nuscas 408->432, '
          'ticks/caixas intactos; Jhonatan fora; local '
          'sem subir, nao pronto */')
    main_p.write_text(src)
    man = {"data": "2026-12-28", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses POSE_XN18 do Nuscas")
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
