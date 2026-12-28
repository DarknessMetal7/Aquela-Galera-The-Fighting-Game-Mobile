"""Atlas extra mushi3 -- triplo11 Mushi 2026-12-27 (local, sem subir). 24 mu11_* em extra_mushi3 rgba5551 frames 1010-1033 FR_XM3, dono 4; corrige extraAlex4 (carregava extra_nuscas3 com tamanho alex4), so par solo/selecao, fallback equivalente. R36S NPOSE 390->414 POSE_XMU11_* PNG proprio mushi. Clips vizinhos declarados. Ticks/caixas intactos, nada apagado, Sombra sem duplicar. 67%/33%, Jhonatan fora."""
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
 ("mu11_avanco_agarrao_meio", "CLIP_MUSHI_AGARRAO_TICK_Q", "CLIP_AGARRAO_MUSHI"),
 ("mu11_avanco_agarrao_esticada", "CLIP_MUSHI_AGARRAO_TICK_Q", "CLIP_AGARRAO_MUSHI"),
 ("mu11_avanco_agarrao_saida", "CLIP_MUSHI_AGARRAO_TICK_Q", "CLIP_AGARRAO_MUSHI"),
 ("mu11_judo_longe_meio", "CLIP_MUSHI_AGARRAO_TICK_Q", "CLIP_AGARRAO_MUSHI"),
 ("mu11_judo_longe_esticada", "CLIP_MUSHI_AGARRAO_TICK_Q", "CLIP_AGARRAO_MUSHI"),
 ("mu11_judo_longe_saida", "CLIP_MUSHI_AGARRAO_TICK_Q", "CLIP_AGARRAO_MUSHI"),
 ("mu11_judo_longe_recuperacao", "CLIP_MUSHI_AGARRAO_TICK_Q", "CLIP_AGARRAO_MUSHI"),
 ("mu11_postura_recuo_meio", "CLIP_MUSHI_POSTURA_TICK_Q", "CLIP_FREIO_MUSHI"),
 ("mu11_postura_recuo_esticada", "CLIP_MUSHI_POSTURA_TICK_Q", "CLIP_FREIO_MUSHI"),
 ("mu11_postura_recuo_saida", "CLIP_MUSHI_POSTURA_TICK_Q", "CLIP_FREIO_MUSHI"),
 ("mu11_postura_recuo_recuperacao", "CLIP_MUSHI_POSTURA_TICK_Q", "CLIP_FREIO_MUSHI"),
 ("mu11_palma_judo_meio", "CLIP_MUSHI_SOCO_TICK_Q", "CLIP_SOCO_MUSHI"),
 ("mu11_palma_judo_esticada", "CLIP_MUSHI_SOCO_TICK_Q", "CLIP_SOCO_MUSHI"),
 ("mu11_palma_judo_saida", "CLIP_MUSHI_SOCO_TICK_Q", "CLIP_SOCO_MUSHI"),
 ("mu11_chute_judo_meio", "CLIP_MUSHI_CHUTE_TICK_Q", "CLIP_CHUTE_MUSHI"),
 ("mu11_chute_judo_saida", "CLIP_MUSHI_CHUTE_TICK_Q", "CLIP_CHUTE_MUSHI"),
 ("mu11_palma_aerea_meio", "CLIP_MUSHI_PULAR_TICK_Q", "CLIP_PULO_MUSHI"),
 ("mu11_palma_aerea_saida", "CLIP_MUSHI_PULAR_TICK_Q", "CLIP_PULO_MUSHI"),
 ("mu11_palma_baixa_meio", "CLIP_MUSHI_SOCO_TICK_Q", "CLIP_SOCO_BAIXO_MUSHI"),
 ("mu11_palma_baixa_saida", "CLIP_MUSHI_SOCO_TICK_Q", "CLIP_SOCO_BAIXO_MUSHI"),
 ("mu11_contra_ataque_saida", "CLIP_MUSHI_AGARRAO_TICK_Q", "CLIP_AGARRAO_MUSHI"),
 ("mu11_projecao_saida", "CLIP_MUSHI_ARREMESSO_TICK_Q", "CLIP_AGARRAO_MUSHI"),
 ("mu11_queda_pesada_saida", "CLIP_MUSHI_QUEDA_PEND_TICK_Q", "CLIP_CAIR_CHAO_MUSHI"),
 ("mu11_rasteira_judo_saida", "CLIP_MUSHI_CHUTE_TICK_Q", "CLIP_CHUTE_BAIXO_MUSHI"),
]
FRAME0 = 1010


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
    if "TRIPLO11_MUSHI_2026_12_27" in src and manifesto_p.exists():
        print("3ds: atlas extra mushi3 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    enum = valores_enum(src)
    registros = []
    # 1) PNGs + .t3s + stub
    idle = Image.open(gfx / "mushi_var43.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    molde = Image.new("RGBA", (128, 104), (0, 0, 0, 0))
    molde.putpixel((0, 103), (0, 0, 0, 255))
    linhas = ["--atlas -f rgba5551 -z auto"]
    for i, (pose, _c3, _cr) in enumerate(POSES):
        tela, fator = encaixar(MOB / "mushi/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_mushi3_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_mushi3.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_mushi3_t3x.h").write_text(
        "/* stub atlas extra_mushi3 p/ syntax check "
        "(2026-12-27 atlas extra piu4) */\n"
        "static const unsigned char extra_mushi3_t3x[]={0};\n"
        "static const unsigned int extra_mushi3_t3x_size=1;\n")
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
        novo = f"FR_XM3_{i:02d}"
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

    troca('#include "extra_piu4_t3x.h" /* TRIPLO11_PIU_2026_12_27 */',
          '#include "extra_piu4_t3x.h" /* TRIPLO11_PIU_2026_12_27 */\n'
          '#include "extra_mushi3_t3x.h" /* TRIPLO11_MUSHI_2026_12_27 */')
    defs = [f"#define FR_XM3_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XP4_23 1009",
          "#define FR_XP4_23 1009\n"
          "/* TRIPLO11_MUSHI_2026_12_27 frames extra 1010-1033 (mu11_* Mushi) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.372.0"',
          '#define VERSAO_JOGO "0.373.0" /* TRIPLO11_MUSHI_2026_12_27: '
          'atlas novo extra_mushi3 (24 poses mu11_* do Mushi '
          'triplo11 nos golpes registrados) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Mushi 240->264; corrige '
          'extraAlex4 que carregava extra_nuscas3 com tamanho do alex4; '
          'Jhonatan fora; local sem subir, nao pronto */ /* 0.372.0')
    troca("if(frame<0)frame=0;if(frame>1009)frame=1009; /* TRIPLO11_PIU_2026_12_27 */",
          "if(frame<0)frame=0;if(frame>1033)frame=1033; /* TRIPLO11_MUSHI_2026_12_27 */")
    m = re.search(r"static const short EXTRA_EQ\[704\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 728
    src = (src[:m.start()] + f"static const short EXTRA_EQ[728]="
           f"{{{eq_total}}};" + src[m.end():])
    troca("frame<962?2:frame<986?5:3;",
          "frame<962?2:frame<986?5:frame<1010?3:4;")
    troca("frame<962?extraNuscas3:frame<986?extraAlex4:extraPiu4;",
          "frame<962?extraNuscas3:frame<986?extraAlex4:frame<1010?extraPiu4:extraMushi3;")
    troca("frame<962?frame-938:frame<986?frame-962:frame-986;",
          "frame<962?frame-938:frame<986?frame-962:frame<1010?frame-986:frame-1010;")
    troca("static C2D_SpriteSheet extraPiu4; /* TRIPLO11_PIU_2026_12_27 */",
          "static C2D_SpriteSheet extraPiu4; /* TRIPLO11_PIU_2026_12_27 */\n"
          "static C2D_SpriteSheet extraMushi3; /* TRIPLO11_MUSHI_2026_12_27 */")
    # CORRECAO defeito triplo11 Alex: extraAlex4 carregava
    # extra_nuscas3 com tamanho do alex4 (atlas Alex nunca
    # residente, fallback). Conferidos os 90 carregarAtlas:
    # so esse divergia. Corrige e acrescenta extraMushi3.
    troca(" /* TRIPLO11_ALEX_2026_12_27: a11_* do Alex so residente */\n"
          " if(quer&&atlasResidente[5]&&!extraNuscas3)\n"
          "  extraNuscas3=carregarAtlas(extra_nuscas3_t3x,\n"
          "   extra_alex4_t3x_size);\n"
          " else if(!quer&&extraNuscas3){\n"
          "  C2D_SpriteSheetFree(extraNuscas3);extraNuscas3=NULL;}\n"
          " /* TRIPLO11_PIU_2026_12_27: p11_* do Piu so residente */\n"
          " if(quer&&atlasResidente[3]&&!extraPiu4)\n"
          "  extraPiu4=carregarAtlas(extra_piu4_t3x,\n"
          "   extra_piu4_t3x_size);\n"
          " else if(!quer&&extraPiu4){\n"
          "  C2D_SpriteSheetFree(extraPiu4);extraPiu4=NULL;}",
          " /* TRIPLO11_ALEX_2026_12_27: a11_* do Alex so residente "
          "(corrigido no triplo11 Mushi: era extra_nuscas3) */\n"
          " if(quer&&atlasResidente[5]&&!extraAlex4)\n"
          "  extraAlex4=carregarAtlas(extra_alex4_t3x,\n"
          "   extra_alex4_t3x_size);\n"
          " else if(!quer&&extraAlex4){\n"
          "  C2D_SpriteSheetFree(extraAlex4);extraAlex4=NULL;}\n"
          " /* TRIPLO11_PIU_2026_12_27: p11_* do Piu so residente */\n"
          " if(quer&&atlasResidente[3]&&!extraPiu4)\n"
          "  extraPiu4=carregarAtlas(extra_piu4_t3x,\n"
          "   extra_piu4_t3x_size);\n"
          " else if(!quer&&extraPiu4){\n"
          "  C2D_SpriteSheetFree(extraPiu4);extraPiu4=NULL;}\n"
          " /* TRIPLO11_MUSHI_2026_12_27: mu11_* do Mushi so residente */\n"
          " if(quer&&atlasResidente[4]&&!extraMushi3)\n"
          "  extraMushi3=carregarAtlas(extra_mushi3_t3x,\n"
          "   extra_mushi3_t3x_size);\n"
          " else if(!quer&&extraMushi3){\n"
          "  C2D_SpriteSheetFree(extraMushi3);extraMushi3=NULL;}")
    troca(" if(quem==3&&extraPiu4){C2D_SpriteSheetFree(extraPiu4);extraPiu4=NULL;} /* TRIPLO11_PIU_2026_12_27 */",
          " if(quem==3&&extraPiu4){C2D_SpriteSheetFree(extraPiu4);extraPiu4=NULL;} /* TRIPLO11_PIU_2026_12_27 */\n"
          " if(quem==4&&extraMushi3){C2D_SpriteSheetFree(extraMushi3);extraMushi3=NULL;} /* TRIPLO11_MUSHI_2026_12_27 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>1009)return; /* TRIPLO11_PIU_2026_12_27 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>1033)return; /* TRIPLO11_MUSHI_2026_12_27 */")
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
    print(f"3ds: 24 poses extra mushi3, gfx.zip {len(entradas)} "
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
    if "TRIPLO11_MUSHI_2026_12_27" in src and manifesto_p.exists():
        print("r36s: atlas extra mushi3 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/mushi/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 390, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[319\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 319, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 390 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 390, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XMU11_" + pose[5:].upper()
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
        tela, fator = encaixar(MOB / "mushi/skin1" / f"{pose}.png",
                               molde, frac_ref)
        if tela.size != (bw, bh):
            tela = tela.resize((bw, bh), Image.LANCZOS)
        arq = "extra_" + pose + ".png"
        tela.save(destino / arq, optimize=True)
        registros.append({"pose": pose, "token": token,
                          "pose_idx": 390 + i, "arquivo": arq,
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

    troca("#define NPOSE 390",
          "#define NPOSE 414 /* TRIPLO11_MUSHI_2026_12_27: "
          "+24 poses mu11_* do Mushi */")
    troca("POSE_XP11_SOCO_ESFORCADO_SAIDA };",
          "POSE_XP11_SOCO_ESFORCADO_SAIDA, /* TRIPLO11_MUSHI_2026_12_27 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_p11_soco_esforcado_saida"\n};',
          '"extra_p11_soco_esforcado_saida",'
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
    troca("static const int BASE_B[319]={",
          "static const int BASE_B[343]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<390?BASE_B[pose-71]:pose; }",
          "return pose>=71&&pose<414?BASE_B[pose-71]:pose; }"
          " /* TRIPLO11_MUSHI_2026_12_27 */")
    troca("    case POSE_XP11_SOCO_ESFORCADO_SAIDA: return !(ch==3||ch==9);",
          "    case POSE_XP11_SOCO_ESFORCADO_SAIDA: return !(ch==3||ch==9);\n"
          "    /* TRIPLO11_MUSHI_2026_12_27: POSE_XMU11_* so no Mushi */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==4||ch==9);")
    # pinos de contagem/teto acompanham NPOSE novo
    src = src.replace("#define TEX_MAX 593",
                      #define TEX_MAX 617 /* TRIPLO11_MUSHI_2026_12_27: "
                      "pior par Darkness414+203=617 */")
    src = src.replace("TEX_MAX!=593", "TEX_MAX!=617")
    src = src.replace("NPOSE+180!=570", "NPOSE+180!=594")
    src = src.replace("texTotal!=593", "texTotal!=617")
    src = src.replace("NPOSE+203!=593", "NPOSE+203!=617")
    src = src.replace("for(p2=366;p2<NPOSE;p2++)", "for(p2=390;p2<NPOSE;p2++)")
    src = src.replace("texTotal!=592", "texTotal!=616")
    src = src.replace("NCHAR*NPOSE!=4290", "NCHAR*NPOSE!=4554")
    src = src.replace("NPOSE!=390", "NPOSE!=414")
    src = src.replace("conta[0]!=390", "conta[0]!=414")
    src = src.replace("ultima!=389", "ultima!=413")
    src = src.replace("if(conta[0]!=179) ok=0; /* espelho nao duplica */", "if(conta[0]!=203) ok=0; /* espelho Nuscas: 203 (179+24 n11) */")
    src = src.replace("390+203>TEX_MAX", "414+203>TEX_MAX")
    src = src.replace("proprias+golpes+319!=NPOSE",
                      "proprias+golpes+343!=NPOSE")
    src = src.replace('"2.260.0"', '"2.261.0"', 1)
    troca('#define VERSAO "2.261.0"',
          '#define VERSAO "2.261.0" /* TRIPLO11_MUSHI_2026_12_27: '
          '24 poses mu11_* do Mushi viram POSE_XMU11_* '
          'com PNG proprio mushi, token trocado em clip proprio '
          '(vizinhos declarados), Mushi 240->264, '
          'ticks/transform intactos; Jhonatan fora; local '
          'sem subir, nao pronto */')
    main_p.write_text(src)
    man = {"data": "2026-12-27", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses extra mushi3 do Mushi")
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
