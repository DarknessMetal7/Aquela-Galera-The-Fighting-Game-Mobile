"""Atlas extra batuta5 -- triplo11 Batuta 2026-12-27 (local, sem subir). 24 bt11_* em extra_batuta5 rgba5551 frames 914-937 FR_XB5, dono 1, so par solo/selecao, fallback equivalente. R36S NPOSE 294->318 POSE_XB11_* PNG proprio rodolpho. Clips vizinhos declarados. Ticks/caixas intactos, nada apagado, Sombra sem duplicar. 67%/33%, Jhonatan fora."""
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
 ("bt11_soco_baixo_meio", "CLIP_BATUTA_AGACHAR_TICK_Q", "CLIP_SOCO_BAIXO_BATUTA"),
 ("bt11_soco_baixo_saida", "CLIP_BATUTA_AGACHAR_TICK_Q", "CLIP_SOCO_BAIXO_BATUTA"),
 ("bt11_empurrao_meio", "CLIP_BATUTA_PRENSA_TICK_Q", "CLIP_CD_BATUTA"),
 ("bt11_empurrao_saida", "CLIP_BATUTA_PRENSA_TICK_Q", "CLIP_CD_BATUTA"),
 ("bt11_agarrao_meio", "CLIP_BATUTA_AGARRAO_TICK_Q", "CLIP_PUNHO_BATUTA"),
 ("bt11_agarrao_saida", "CLIP_BATUTA_AGARRAO_TICK_Q", "CLIP_PUNHO_BATUTA"),
 ("bt11_ombrada_meio", "CLIP_BATUTA_PRENSA_TICK_Q", "CLIP_CD_BATUTA"),
 ("bt11_ombrada_saida", "CLIP_BATUTA_PRENSA_TICK_Q", "CLIP_CD_BATUTA"),
 ("bt11_recuo_meio", "CLIP_BATUTA_BLOQUEAR_TICK_Q", "CLIP_DASH_TRAS_BATUTA"),
 ("bt11_recuo_saida", "CLIP_BATUTA_BLOQUEAR_TICK_Q", "CLIP_DASH_TRAS_BATUTA"),
 ("bt11_chute_pesado_meio", "CLIP_BATUTA_CHUTE_TICK_Q", "CLIP_CHUTE_BATUTA"),
 ("bt11_chute_pesado_saida", "CLIP_BATUTA_CHUTE_TICK_Q", "CLIP_CHUTE_BATUTA"),
 ("bt11_rasteira_meio", "CLIP_BATUTA_CHUTE_TICK_Q", "CLIP_CHUTE_BAIXO_BATUTA"),
 ("bt11_rasteira_saida", "CLIP_BATUTA_CHUTE_TICK_Q", "CLIP_CHUTE_BAIXO_BATUTA"),
 ("bt11_chute_aereo_meio", "CLIP_BATUTA_PULAR_TICK_Q", "CLIP_PULO_BATUTA"),
 ("bt11_chute_aereo_saida", "CLIP_BATUTA_PULAR_TICK_Q", "CLIP_PULO_BATUTA"),
 ("bt11_soco_aereo_meio", "CLIP_BATUTA_PULAR_TICK_Q", "CLIP_PULO_BATUTA"),
 ("bt11_soco_aereo_saida", "CLIP_BATUTA_PULAR_TICK_Q", "CLIP_PULO_BATUTA"),
 ("bt11_sismico_forte_meio", "CLIP_BATUTA_PUNHO_TICK_Q", "CLIP_PUNHO_BATUTA"),
 ("bt11_sismico_forte_saida", "CLIP_BATUTA_PUNHO_TICK_Q", "CLIP_PUNHO_BATUTA"),
 ("bt11_punho_especial_meio", "CLIP_BATUTA_PUNHO_TICK_Q", "CLIP_SUPER_BATUTA"),
 ("bt11_punho_especial_saida", "CLIP_BATUTA_PUNHO_TICK_Q", "CLIP_SUPER_BATUTA"),
 ("bt11_max_meio", "CLIP_BATUTA_MAX_TICK_Q", "CLIP_MAX_BATUTA"),
 ("bt11_max_saida", "CLIP_BATUTA_MAX_TICK_Q", "CLIP_MAX_BATUTA"),
]
FRAME0 = 914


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
    if "TRIPLO11_BATUTA_2026_12_27" in src and manifesto_p.exists():
        print("3ds: atlas extra batuta5 ja aplicado (idempotente)")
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
        tela, fator = encaixar(MOB / "rodolpho/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_batuta5_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_batuta5.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_batuta5_t3x.h").write_text(
        "/* stub atlas extra_batuta5 p/ syntax check "
        "(2026-12-27 atlas extra batuta5) */\n"
        "static const unsigned char extra_batuta5_t3x[]={0};\n"
        "static const unsigned int extra_batuta5_t3x_size=1;\n")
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
        novo = f"FR_XB5_{i:02d}"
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

    troca('#include "extra_darkness5_t3x.h" /* TRIPLO11_DARKNESS_2026_12_27 */',
          '#include "extra_darkness5_t3x.h" /* TRIPLO11_DARKNESS_2026_12_27 */\n'
          '#include "extra_batuta5_t3x.h" /* TRIPLO11_BATUTA_2026_12_27 */')
    defs = [f"#define FR_XB5_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XD5_23 913",
          "#define FR_XD5_23 913\n"
          "/* TRIPLO11_BATUTA_2026_12_27 frames extra 914-937 (bt11_* Batuta) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.368.0"',
          '#define VERSAO_JOGO "0.369.0" /* TRIPLO11_BATUTA_2026_12_27: '
          'atlas novo extra_batuta5 (24 poses bt11_* do Batuta '
          'triplo11 nos golpes registrados) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Batuta 288->312; Jhonatan fora; '
          'local sem subir, nao pronto */ /* 0.368.0')
    troca("if(frame<0)frame=0;if(frame>913)frame=913; /* TRIPLO11_DARKNESS_2026_12_27 */",
          "if(frame<0)frame=0;if(frame>937)frame=937; /* TRIPLO11_BATUTA_2026_12_27 */")
    m = re.search(r"static const short EXTRA_EQ\[608\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 632
    src = (src[:m.start()] + f"static const short EXTRA_EQ[632]="
           f"{{{eq_total}}};" + src[m.end():])
    troca("frame<866?0:frame<890?1:0;",
          "frame<866?0:frame<890?1:frame<914?0:1;")
    troca("frame<890?extraBatuta4:extraDarkness5;",
          "frame<890?extraBatuta4:frame<914?extraDarkness5:extraBatuta5;")
    troca("frame<890?frame-866:frame-890;",
          "frame<890?frame-866:frame<914?frame-890:frame-914;")
    # nn: else ja e 24, sem mudanca
    troca("static C2D_SpriteSheet extraDarkness5; /* TRIPLO11_DARKNESS_2026_12_27 */",
          "static C2D_SpriteSheet extraDarkness5; /* TRIPLO11_DARKNESS_2026_12_27 */\n"
          "static C2D_SpriteSheet extraBatuta5; /* TRIPLO11_BATUTA_2026_12_27 */")
    troca(" else if(!quer&&extraDarkness5){\n"
          "  C2D_SpriteSheetFree(extraDarkness5);extraDarkness5=NULL;}",
          " else if(!quer&&extraDarkness5){\n"
          "  C2D_SpriteSheetFree(extraDarkness5);extraDarkness5=NULL;}\n"
          " /* TRIPLO11_BATUTA_2026_12_27: bt11_* do Batuta so residente */\n"
          " if(quer&&atlasResidente[1]&&!extraBatuta5)\n"
          "  extraBatuta5=carregarAtlas(extra_batuta5_t3x,\n"
          "   extra_batuta5_t3x_size);\n"
          " else if(!quer&&extraBatuta5){\n"
          "  C2D_SpriteSheetFree(extraBatuta5);extraBatuta5=NULL;}")
    troca(" if(quem==0&&extraDarkness5){C2D_SpriteSheetFree(extraDarkness5);extraDarkness5=NULL;} /* TRIPLO11_DARKNESS_2026_12_27 */",
          " if(quem==0&&extraDarkness5){C2D_SpriteSheetFree(extraDarkness5);extraDarkness5=NULL;} /* TRIPLO11_DARKNESS_2026_12_27 */\n"
          " if(quem==1&&extraBatuta5){C2D_SpriteSheetFree(extraBatuta5);extraBatuta5=NULL;} /* TRIPLO11_BATUTA_2026_12_27 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>913)return; /* TRIPLO11_DARKNESS_2026_12_27 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>937)return; /* TRIPLO11_BATUTA_2026_12_27 */")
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
    print(f"3ds: 24 poses extra batuta5, gfx.zip {len(entradas)} "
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
    if "TRIPLO11_BATUTA_2026_12_27" in src and manifesto_p.exists():
        print("r36s: atlas extra batuta5 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/rodolpho/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 294, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[223\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 223, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 294 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == (186 if t.startswith("BATD") else 294), (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XB11_" + pose[5:].upper()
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
        tela, fator = encaixar(MOB / "rodolpho/skin1" / f"{pose}.png",
                               molde, frac_ref)
        if tela.size != (bw, bh):
            tela = tela.resize((bw, bh), Image.LANCZOS)
        arq = "extra_" + pose + ".png"
        tela.save(destino / arq, optimize=True)
        registros.append({"pose": pose, "token": token,
                          "pose_idx": 294 + i, "arquivo": arq,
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

    troca("#define NPOSE 294",
          "#define NPOSE 318 /* TRIPLO11_BATUTA_2026_12_27: "
          "+24 poses bt11_* do Batuta */")
    troca("POSE_XD11_REKKA2_SAIDA_GARRAS };",
          "POSE_XD11_REKKA2_SAIDA_GARRAS, /* TRIPLO11_BATUTA_2026_12_27 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_dk11_rekka2_saida_garras"\n};',
          '"extra_dk11_rekka2_saida_garras",'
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
        chave = "DARK_W" if tabela.endswith("_W") else "POSE_ANC"
        vals = [str(tabelas[tabela][r["base_idx"]]
                    if r["base_idx"] < len(tabelas[tabela])
                    and tabelas[tabela][r["base_idx"]]
                    else tabelas[chave][r["base_idx"]])
                for r in registros]
        extra = "," + ",".join(["0"] * (294 - 186) + vals)
        src = src[:m.end(1)] + extra + src[m.start(2):]
    # DARKD das poses XB11 = DARKD/ancora da pose-base (D2/D3)
    for tabela, chave in (("DARKD_W", "DARK_W"), ("DARKD_ANC", "POSE_ANC")):
        m = re.search(r"(static const int " + tabela +
                      r"\[NPOSE\] = \{.*?)(\n\};)", src, re.S)
        assert m, tabela
        atuais = tabelas[tabela]
        extra = "," + ",".join(
            str(atuais[r["base_idx"]] or tabelas[chave][r["base_idx"]])
            for r in registros)
        src = src[:m.end(1)] + extra + src[m.start(2):]
    for tabela, dim in (("DARK_W", 0), ("DARK_H", 1)):
        m = re.search(r"(static const int " + tabela +
                      r"\[NPOSE\] = \{.*?)(\n\};)", src, re.S)
        assert m, tabela
        extra = "," + ",".join(str(r["canvas"][dim]) for r in registros)
        src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("static const int BASE_B[223]={",
          "static const int BASE_B[247]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<294?BASE_B[pose-71]:pose; }",
          "return pose>=71&&pose<318?BASE_B[pose-71]:pose; }"
          " /* TRIPLO11_BATUTA_2026_12_27 */")
    troca("    case POSE_XD11_REKKA2_SAIDA_GARRAS: return 1;",
          "    case POSE_XD11_REKKA2_SAIDA_GARRAS: return 1;\n"
          "    /* TRIPLO11_BATUTA_2026_12_27: POSE_XB11_* so no Batuta */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==1||ch==9);")
    # pinos de contagem/teto acompanham NPOSE novo
    src = src.replace("#define TEX_MAX 474",
                      "#define TEX_MAX 498 /* TRIPLO11_BATUTA_2026_12_27: "
                      "pior par 294+203=497 */")
    src = src.replace("TEX_MAX!=474", "TEX_MAX!=498")
    src = src.replace("NPOSE+180!=474", "NPOSE+180!=498")
    src = src.replace("texTotal!=474", "texTotal!=498")
    src = src.replace("texTotal!=473", "texTotal!=497")
    src = src.replace("NCHAR*NPOSE!=3234", "NCHAR*NPOSE!=3498")
    src = src.replace("NPOSE!=294", "NPOSE!=318")
    src = src.replace("conta[0]!=294", "conta[0]!=318")
    src = src.replace("294+179>TEX_MAX", "294+203>TEX_MAX")
    src = src.replace("proprias+golpes+223!=NPOSE",
                      "proprias+golpes+247!=NPOSE")
    src = src.replace('"2.256.0"', '"2.257.0"')
    src = src.replace("if(conta[0]!=179) ok=0; /* espelho Batuta: 179 com arquivo */",
                      "if(conta[0]!=203) ok=0; /* espelho Batuta: 203 com arquivo (179+24 bt11) */")
    troca('#define VERSAO "2.257.0"',
          '#define VERSAO "2.257.0" /* TRIPLO11_BATUTA_2026_12_27: '
          '24 poses bt11_* do Batuta viram POSE_XB11_* '
          'com PNG proprio rodolpho, token trocado em clip proprio '
          '(vizinhos declarados), Batuta 288->312, '
          'ticks/transform intactos; Jhonatan fora; local '
          'sem subir, nao pronto */')
    main_p.write_text(src)
    man = {"data": "2026-12-27", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses extra batuta5 do Batuta")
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
