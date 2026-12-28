"""Atlas extra nuscas3 -- triplo11 Nuscas 2026-12-27 (local, sem subir). 24 n11_* em extra_nuscas3 rgba5551 frames 938-961 FR_XN3, dono 2, so par solo/selecao, fallback equivalente. R36S NPOSE 318->342 POSE_XN11_* PNG proprio nuscas. Clips vizinhos declarados. Ticks/caixas intactos, nada apagado, Sombra sem duplicar. 67%/33%, Jhonatan fora."""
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

# (pose, clip 3DS, clip R36S) na ordem das trocas do triplo11
POSES = [
 ("n11_chute_rodado_meio", "CLIP_NUSCAS_CHUTE_GIR_TICK_Q", "CLIP_CHUTE_NUSCAS"),
 ("n11_chute_rodado_saida", "CLIP_NUSCAS_CHUTE_GIR_TICK_Q", "CLIP_CHUTE_NUSCAS"),
 ("n11_chute_rodado_forte_meio", "CLIP_NUSCAS_CHUTE_GIR_TICK_Q", "CLIP_CHUTE_NUSCAS"),
 ("n11_chute_rodado_forte_saida", "CLIP_NUSCAS_CHUTE_GIR_TICK_Q", "CLIP_CHUTE_NUSCAS"),
 ("n11_giro_avancando_meio", "CLIP_NUSCAS_GIRO_TICK_Q", "CLIP_GIRO_NUSCAS"),
 ("n11_giro_avancando_saida", "CLIP_NUSCAS_GIRO_TICK_Q", "CLIP_GIRO_NUSCAS"),
 ("n11_giro_muda_lado_meio", "CLIP_NUSCAS_GIRO_TICK_Q", "CLIP_GIRO_NUSCAS"),
 ("n11_giro_muda_lado_saida", "CLIP_NUSCAS_GIRO_TICK_Q", "CLIP_GIRO_NUSCAS"),
 ("n11_giro_recuo_meio", "CLIP_NUSCAS_GIRO_TICK_Q", "CLIP_GIRO_NUSCAS"),
 ("n11_giro_recuo_saida", "CLIP_NUSCAS_GIRO_TICK_Q", "CLIP_GIRO_NUSCAS"),
 ("n11_giro_troca_lado_meio", "CLIP_NUSCAS_GIRO_TICK_Q", "CLIP_GIRO_NUSCAS"),
 ("n11_giro_troca_lado_saida", "CLIP_NUSCAS_GIRO_TICK_Q", "CLIP_GIRO_NUSCAS"),
 ("n11_giro_samambaia_total_meio", "CLIP_NUSCAS_SUPER_TICK_Q", "CLIP_SUPER_NUSCAS_SEQ"),
 ("n11_giro_samambaia_total_saida", "CLIP_NUSCAS_SUPER_TICK_Q", "CLIP_SUPER_NUSCAS_SEQ"),
 ("n11_soco_baixo_meio", "CLIP_NUSCAS_AGACHAR_TICK_Q", "CLIP_SOCO_BAIXO_NUSCAS"),
 ("n11_soco_baixo_saida", "CLIP_NUSCAS_AGACHAR_TICK_Q", "CLIP_SOCO_BAIXO_NUSCAS"),
 ("n11_soco_giratorio_meio", "CLIP_NUSCAS_SOCO_TICK_Q", "CLIP_SOCO_NUSCAS"),
 ("n11_soco_giratorio_saida", "CLIP_NUSCAS_SOCO_TICK_Q", "CLIP_SOCO_NUSCAS"),
 ("n11_soco_aereo_meio", "CLIP_NUSCAS_PULAR_TICK_Q", "CLIP_PULO_NUSCAS"),
 ("n11_soco_aereo_saida", "CLIP_NUSCAS_PULAR_TICK_Q", "CLIP_PULO_NUSCAS"),
 ("n11_rasteira_meio", "CLIP_NUSCAS_CHUTE_TICK_Q", "CLIP_CHUTE_BAIXO_NUSCAS"),
 ("n11_rasteira_saida", "CLIP_NUSCAS_CHUTE_TICK_Q", "CLIP_CHUTE_BAIXO_NUSCAS"),
 ("n11_chute_aereo_meio", "CLIP_NUSCAS_PULAR_TICK_Q", "CLIP_PULO_NUSCAS"),
 ("n11_chute_aereo_saida", "CLIP_NUSCAS_PULAR_TICK_Q", "CLIP_PULO_NUSCAS"),
]
FRAME0 = 938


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
    if "TRIPLO11_NUSCAS_2026_12_27" in src and manifesto_p.exists():
        print("3ds: atlas extra nuscas3 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    enum = valores_enum(src)
    registros = []
    # 1) PNGs + .t3s + stub
    idle = Image.open(gfx / "nuscas_var43.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    molde = Image.new("RGBA", (128, 104), (0, 0, 0, 0))
    molde.putpixel((0, 103), (0, 0, 0, 255))
    linhas = ["--atlas -f rgba5551 -z auto"]
    for i, (pose, _c3, _cr) in enumerate(POSES):
        tela, fator = encaixar(MOB / "nuscas/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_nuscas3_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_nuscas3.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_nuscas3_t3x.h").write_text(
        "/* stub atlas extra_nuscas3 p/ syntax check "
        "(2026-12-27 atlas extra nuscas3) */\n"
        "static const unsigned char extra_nuscas3_t3x[]={0};\n"
        "static const unsigned int extra_nuscas3_t3x_size=1;\n")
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
        novo = f"FR_XN3_{i:02d}"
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

    troca('#include "extra_batuta5_t3x.h" /* TRIPLO11_BATUTA_2026_12_27 */',
          '#include "extra_batuta5_t3x.h" /* TRIPLO11_BATUTA_2026_12_27 */\n'
          '#include "extra_nuscas3_t3x.h" /* TRIPLO11_NUSCAS_2026_12_27 */')
    defs = [f"#define FR_XN3_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XB5_23 937",
          "#define FR_XB5_23 937\n"
          "/* TRIPLO11_NUSCAS_2026_12_27 frames extra 938-961 (n11_* Nuscas) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.369.0"',
          '#define VERSAO_JOGO "0.370.0" /* TRIPLO11_NUSCAS_2026_12_27: '
          'atlas novo extra_nuscas3 (24 poses n11_* do Nuscas '
          'triplo11 nos golpes registrados) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Nuscas 240->264; Jhonatan fora; '
          'local sem subir, nao pronto */ /* 0.369.0')
    troca("if(frame<0)frame=0;if(frame>937)frame=937; /* TRIPLO11_BATUTA_2026_12_27 */",
          "if(frame<0)frame=0;if(frame>961)frame=961; /* TRIPLO11_NUSCAS_2026_12_27 */")
    m = re.search(r"static const short EXTRA_EQ\[632\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 656
    src = (src[:m.start()] + f"static const short EXTRA_EQ[656]="
           f"{{{eq_total}}};" + src[m.end():])
    troca("frame<866?0:frame<890?1:frame<914?0:1;",
          "frame<866?0:frame<890?1:frame<914?0:frame<938?1:2;")
    troca("frame<890?extraBatuta4:frame<914?extraDarkness5:extraBatuta5;",
          "frame<890?extraBatuta4:frame<914?extraDarkness5:frame<938?extraBatuta5:extraNuscas3;")
    troca("frame<890?frame-866:frame<914?frame-890:frame-914;",
          "frame<890?frame-866:frame<914?frame-890:frame<938?frame-914:frame-938;")
    # nn: else ja e 24, sem mudanca
    troca("static C2D_SpriteSheet extraBatuta5; /* TRIPLO11_BATUTA_2026_12_27 */",
          "static C2D_SpriteSheet extraBatuta5; /* TRIPLO11_BATUTA_2026_12_27 */\n"
          "static C2D_SpriteSheet extraNuscas3; /* TRIPLO11_NUSCAS_2026_12_27 */")
    troca(" else if(!quer&&extraBatuta5){\n"
          "  C2D_SpriteSheetFree(extraBatuta5);extraBatuta5=NULL;}",
          " else if(!quer&&extraBatuta5){\n"
          "  C2D_SpriteSheetFree(extraBatuta5);extraBatuta5=NULL;}\n"
          " /* TRIPLO11_NUSCAS_2026_12_27: n11_* do Nuscas so residente */\n"
          " if(quer&&atlasResidente[2]&&!extraNuscas3)\n"
          "  extraNuscas3=carregarAtlas(extra_nuscas3_t3x,\n"
          "   extra_nuscas3_t3x_size);\n"
          " else if(!quer&&extraNuscas3){\n"
          "  C2D_SpriteSheetFree(extraNuscas3);extraNuscas3=NULL;}")
    troca(" if(quem==1&&extraBatuta5){C2D_SpriteSheetFree(extraBatuta5);extraBatuta5=NULL;} /* TRIPLO11_BATUTA_2026_12_27 */",
          " if(quem==1&&extraBatuta5){C2D_SpriteSheetFree(extraBatuta5);extraBatuta5=NULL;} /* TRIPLO11_BATUTA_2026_12_27 */\n"
          " if(quem==2&&extraNuscas3){C2D_SpriteSheetFree(extraNuscas3);extraNuscas3=NULL;} /* TRIPLO11_NUSCAS_2026_12_27 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>937)return; /* TRIPLO11_BATUTA_2026_12_27 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>961)return; /* TRIPLO11_NUSCAS_2026_12_27 */")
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
    print(f"3ds: 24 poses extra nuscas3, gfx.zip {len(entradas)} "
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
    if "TRIPLO11_NUSCAS_2026_12_27" in src and manifesto_p.exists():
        print("r36s: atlas extra nuscas3 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/nuscas/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 318, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[247\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 247, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 318 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 318, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XN11_" + pose[4:].upper()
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
                          "pose_idx": 318 + i, "arquivo": arq,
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

    troca("#define NPOSE 318",
          "#define NPOSE 342 /* TRIPLO11_NUSCAS_2026_12_27: "
          "+24 poses n11_* do Nuscas */")
    troca("POSE_XB11_MAX_SAIDA };",
          "POSE_XB11_MAX_SAIDA /* TRIPLO11_NUSCAS_2026_12_27 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_bt11_max_saida"\n};',
          '"extra_bt11_max_saida",'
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
    troca("static const int BASE_B[247]={",
          "static const int BASE_B[271]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<318?BASE_B[pose-71]:pose; }",
          "return pose>=71&&pose<342?BASE_B[pose-71]:pose; }"
          " /* TRIPLO11_NUSCAS_2026_12_27 */")
    troca("    case POSE_XB11_MAX_SAIDA: return !(ch==1||ch==9);",
          "    case POSE_XB11_MAX_SAIDA: return !(ch==1||ch==9);\n"
          "    /* TRIPLO11_NUSCAS_2026_12_27: POSE_XN11_* so no Nuscas */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==2||ch==9);")
    # pinos de contagem/teto acompanham NPOSE novo
    src = src.replace("#define TEX_MAX 498",
                      "#define TEX_MAX 522 /* TRIPLO11_NUSCAS_2026_12_27: "
                      "pior par 318+203=521 */")
    src = src.replace("TEX_MAX!=498", "TEX_MAX!=522")
    src = src.replace("NPOSE+180!=498", "NPOSE+180!=522")
    src = src.replace("texTotal!=498", "texTotal!=522")
    src = src.replace("texTotal!=497", "texTotal!=521")
    src = src.replace("NCHAR*NPOSE!=3498", "NCHAR*NPOSE!=3762")
    src = src.replace("NPOSE!=318", "NPOSE!=342")
    src = src.replace("conta[0]!=318", "conta[0]!=342")
    src = src.replace("ultima!=317", "ultima!=341")
    src = src.replace("if(conta[0]!=179) ok=0; /* espelho nao duplica */", "if(conta[0]!=203) ok=0; /* espelho Nuscas: 203 (179+24 n11) */")
    src = src.replace("294+203>TEX_MAX", "318+203>TEX_MAX")
    src = src.replace("proprias+golpes+247!=NPOSE",
                      "proprias+golpes+271!=NPOSE")
    src = src.replace('"2.257.0"', '"2.258.0"')
    troca('#define VERSAO "2.258.0"',
          '#define VERSAO "2.258.0" /* TRIPLO11_NUSCAS_2026_12_27: '
          '24 poses n11_* do Nuscas viram POSE_XN11_* '
          'com PNG proprio nuscas, token trocado em clip proprio '
          '(vizinhos declarados), Nuscas 240->264, '
          'ticks/transform intactos; Jhonatan fora; local '
          'sem subir, nao pronto */')
    main_p.write_text(src)
    man = {"data": "2026-12-27", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses extra nuscas3 do Nuscas")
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
