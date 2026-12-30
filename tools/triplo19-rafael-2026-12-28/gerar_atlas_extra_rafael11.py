"""Atlas extra rafael11 -- triplo19 Rafael Magrao 2026-12-28 (local, sem subir).
24 rf19_* em extra_rafael11 rgba5551 frames 3170-3193 FR_XR11, dono 9;
so par solo/selecao, fallback equivalente. R36S NPOSE 2550->2574
POSE_XRF19_* PNG proprio rafael-nazario. Clips proprios/genericos/vizinhos declarados. Ticks/caixas intactos, nada apagado, copia sem
duplicar. 75%/25%, Jhonatan fora."""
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
 ("rf19_tonto_prep", "CLIP_DARK_TONTO_TICK_Q", "CLIP_TONTO_RAFAEL"),
 ("rf19_tonto_volta", "CLIP_DARK_TONTO_TICK_Q", "CLIP_TONTO_RAFAEL"),
 ("rf19_impacto_guarda_prep", "CLIP_DARK_BLOQ_TROCA_TICK_Q", "CLIP_GUARDA_SEG_PE_DARK"), # 3DS bloquear proprio esgotou, vizinho bloq_troca declarado
 ("rf19_impacto_guarda_volta", "CLIP_DARK_BLOQ_TROCA_TICK_Q", "CLIP_GUARDA_SEG_PE_DARK"),
 ("rf19_impacto_guarda_agachado_prep", "CLIP_RAFAEL_BLOQUEAR_AGACH_TICK_Q", "CLIP_GUARDA_SEG_BAIXA_DARK"),
 ("rf19_impacto_guarda_agachado_volta", "CLIP_RAFAEL_BLOQUEAR_AGACH_TICK_Q", "CLIP_GUARDA_SEG_BAIXA_DARK"),
 ("rf19_cair_prep", "CLIP_RAFAEL_CAIR_TICK_Q", "CLIP_TONTO_RAFAEL"), # R36S derrota/cair_chao/agachado quadros pinados, vizinho proprio tonto declarado
 ("rf19_cair_volta", "CLIP_RAFAEL_CAIR_CHAO_TICK_Q", "CLIP_TONTO_RAFAEL"), # idem pinados
 ("rf19_sumico_prep", "CLIP_DARK_VIRAR_AGACH_TICK_Q", "CLIP_AGACHADO_DARK"), # virar esgotou 3DS/R36S, vizinhos declarados
 ("rf19_sumico_volta", "CLIP_DARK_VIRAR_AGACH_TICK_Q", "CLIP_AGACHADO_DARK"),
 ("rf19_vitoria_prep", "CLIP_DARK_VITORIA_TICK_Q", "CLIP_VITORIA_RAFAEL"),
 ("rf19_vitoria_volta", "CLIP_DARK_VITORIA_TICK_Q", "CLIP_VITORIA_RAFAEL"),
 ("rf19_recuo_prep", "CLIP_RAFAEL_DASH_TRAS_TICK_Q", "CLIP_TAUNT_RAFAEL"), # R36S dash_tras esgotou, vizinho proprio declarado
 ("rf19_recuo_volta", "CLIP_RAFAEL_DASH_TRAS_TICK_Q", "CLIP_TAUNT_RAFAEL"),
 ("rf19_apanhar_aereo_prep", "CLIP_RAFAEL_APANH_AR_TICK_Q", "CLIP_APANHAR_DARK"),
 ("rf19_apanhar_aereo_volta", "CLIP_RAFAEL_APANH_AR_TICK_Q", "CLIP_APANHAR_DARK"),
 ("rf19_andar_tras_prep", "CLIP_DARK_ANDAR_TICK_Q", "CLIP_ENTRADA_DARK"), # andar proprio/generico esgotando, vizinhos declarados
 ("rf19_andar_tras_volta", "CLIP_DARK_VIRAR_ANDAR_TICK_Q", "CLIP_ENTRADA_DARK"),
 ("rf19_pouso_andar_prep", "CLIP_DARK_VIRAR_ANDAR_TICK_Q", "CLIP_GUARDA_SEG_PE_DARK"), # 3DS pouso esgotou, vizinho virar_andar declarado
 ("rf19_pouso_andar_volta", "CLIP_DARK_VIRAR_ANDAR_TICK_Q", "CLIP_GUARDA_SEG_PE_DARK"),
 ("rf19_rolamento_prep", "CLIP_RAFAEL_ROLAMENTO_TICK_Q", "CLIP_AGACHADO_DARK"), # R36S rolamento esgotou, vizinho declarado
 ("rf19_rolamento_volta", "CLIP_RAFAEL_ROLAMENTO_TICK_Q", "CLIP_AGACHADO_DARK"),
 ("rf19_esquiva_prep", "CLIP_RAFAEL_ESQUIVA_TICK_Q", "CLIP_ENTRADA_DARK"), # R36S virar_guarda esgotou, vizinho entrada declarado
 ("rf19_esquiva_volta", "CLIP_RAFAEL_ESQUIVA_TICK_Q", "CLIP_ENTRADA_DARK"),
]
FRAME0 = 3170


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
    if "TRIPLO19_RAFAEL_2026_12_28" in src and manifesto_p.exists():
        print("3ds: atlas extra rafael11 ja aplicado (idempotente)")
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
        tela, fator = encaixar(MOB / "rafael/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_rafael11_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_rafael11.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_rafael11_t3x.h").write_text(
        "/* stub atlas extra_rafael11 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_rafael11_t3x[]={0};\n"
        "static const unsigned int extra_rafael11_t3x_size=1;\n")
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
        novo = f"FR_XR11_{i:02d}"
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

    troca('#include "extra_sombra13_t3x.h" /* TRIPLO19_SOMBRA_2026_12_28 */',
          '#include "extra_sombra13_t3x.h" /* TRIPLO19_SOMBRA_2026_12_28 */\n'
          '#include "extra_rafael11_t3x.h" /* TRIPLO19_RAFAEL_2026_12_28 */')
    defs = [f"#define FR_XR11_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XS13_23 3169",
          "#define FR_XS13_23 3169\n"
          "/* TRIPLO19_RAFAEL_2026_12_28 frames extra 3170-3193 (rf19_* Rafael) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.462.0"',
          '#define VERSAO_JOGO "0.463.0" /* TRIPLO19_RAFAEL_2026_12_28: '
          'atlas novo extra_rafael11 (24 poses rf19_* do Rafael Magrao '
          'preparacao/volta de tonto/impacto_guarda/impacto_guarda_agachado/cair/sumico/vitoria/recuo/apanhar_aereo/andar_tras/pouso_andar/rolamento/esquiva, vizinhos declarados) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Rafael 432->456; '
          'Jhonatan fora; local sem subir ainda, nao pronto */ /* 0.462.0')
    troca("if(frame<0)frame=0;if(frame>3169)frame=3169; /* TRIPLO19_SOMBRA_2026_12_28 */",
          "if(frame<0)frame=0;if(frame>3193)frame=3193; /* TRIPLO19_RAFAEL_2026_12_28 */")
    m = re.search(r"static const short EXTRA_EQ\[2864\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 2888
    src = (src[:m.start()] + f"static const short EXTRA_EQ[2888]="
           f"{{{eq_total}}};" + src[m.end():])
    src, nch = re.subn(r"(frame<3146\?4:)6;", r"\g<1>frame<3170?6:9;", src, count=1); assert nch == 1, "cadeia dono"
    src, nch = re.subn(r"(frame<3146\?extraMushi11:)extraSombra13;", r"\g<1>frame<3170?extraSombra13:extraRafael11;", src, count=1); assert nch == 1, "cadeia atlas"
    src, nch = re.subn(r"(frame<3146\?frame-3122:)frame-3146;", r"\g<1>frame<3170?frame-3146:frame-3170;", src, count=1); assert nch == 1, "cadeia indice"
    troca("static C2D_SpriteSheet extraSombra13; /* TRIPLO19_SOMBRA_2026_12_28 */",
          "static C2D_SpriteSheet extraSombra13; /* TRIPLO19_SOMBRA_2026_12_28 */\n"
          "static C2D_SpriteSheet extraRafael11; /* TRIPLO19_RAFAEL_2026_12_28 */")
    troca(" /* TRIPLO19_SOMBRA_2026_12_28: so19_* do Sombra so residente */\n"
          " if(quer&&atlasResidente[6]&&!extraSombra13)\n"
          "  extraSombra13=carregarAtlas(extra_sombra13_t3x,\n"
          "   extra_sombra13_t3x_size);\n"
          " else if(!quer&&extraSombra13){\n"
          "  C2D_SpriteSheetFree(extraSombra13);extraSombra13=NULL;}",
          " /* TRIPLO19_SOMBRA_2026_12_28: so19_* do Sombra so residente */\n"
          " if(quer&&atlasResidente[6]&&!extraSombra13)\n"
          "  extraSombra13=carregarAtlas(extra_sombra13_t3x,\n"
          "   extra_sombra13_t3x_size);\n"
          " else if(!quer&&extraSombra13){\n"
          "  C2D_SpriteSheetFree(extraSombra13);extraSombra13=NULL;}\n"
          " /* TRIPLO19_RAFAEL_2026_12_28: rf19_* do Rafael so residente */\n"
          " if(quer&&atlasResidente[9]&&!extraRafael11)\n"
          "  extraRafael11=carregarAtlas(extra_rafael11_t3x,\n"
          "   extra_rafael11_t3x_size);\n"
          " else if(!quer&&extraRafael11){\n"
          "  C2D_SpriteSheetFree(extraRafael11);extraRafael11=NULL;}")
    troca(" if(quem==6&&extraSombra13){C2D_SpriteSheetFree(extraSombra13);extraSombra13=NULL;} /* TRIPLO19_SOMBRA_2026_12_28 */",
          " if(quem==6&&extraSombra13){C2D_SpriteSheetFree(extraSombra13);extraSombra13=NULL;} /* TRIPLO19_SOMBRA_2026_12_28 */\n"
          " if(quem==9&&extraRafael11){C2D_SpriteSheetFree(extraRafael11);extraRafael11=NULL;} /* TRIPLO19_RAFAEL_2026_12_28 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>3169)return; /* TRIPLO19_SOMBRA_2026_12_28 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>3193)return; /* TRIPLO19_RAFAEL_2026_12_28 */")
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
    print(f"3ds: 24 poses extra rafael11, gfx.zip {len(entradas)} "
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
    if "TRIPLO19_RAFAEL_2026_12_28" in src and manifesto_p.exists():
        print("r36s: POSE_XRF19 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/rafael-nazario/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 2550, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[2479\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 2479, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 2550 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 2550, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XRF19_" + pose[5:].upper()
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
        tela, fator = encaixar(MOB / "rafael/skin1" / f"{pose}.png",
                               molde, frac_ref)
        if tela.size != (bw, bh):
            tela = tela.resize((bw, bh), Image.LANCZOS)
        arq = "extra_" + pose + ".png"
        tela.save(destino / arq, optimize=True)
        registros.append({"pose": pose, "token": token,
                          "pose_idx": 2550 + i, "arquivo": arq,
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

    troca("#define NPOSE 2550 /* TRIPLO19_SOMBRA_2026_12_28: +24 poses so19_* do Sombra */",
          "#define NPOSE 2574 /* TRIPLO19_RAFAEL_2026_12_28: "
          "+24 poses rf19_* do Rafael */")
    troca("POSE_XSO19_ESQUIVA_VOLTA };",
          "POSE_XSO19_ESQUIVA_VOLTA, /* TRIPLO19_RAFAEL_2026_12_28 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_so19_esquiva_volta"\n};',
          '"extra_so19_esquiva_volta",'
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
    troca("static const int BASE_B[2479]={",
          "static const int BASE_B[2503]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<2550?BASE_B[pose-71]:pose; /* TRIPLO19_SOMBRA_2026_12_28 */",
          "return pose>=71&&pose<2574?BASE_B[pose-71]:pose; /* TRIPLO19_RAFAEL_2026_12_28 */")
    troca("    case POSE_XSO19_ESQUIVA_VOLTA: return !(ch==11);",
          "    case POSE_XSO19_ESQUIVA_VOLTA: return !(ch==11);\n"
          "    /* TRIPLO19_RAFAEL_2026_12_28: POSE_XRF19_* so no Rafael */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==8||ch==9);")
    src = src.replace("#define TEX_MAX 2945 /* TRIPLO19_SOMBRA_2026_12_28: pior par 2550+395=2945 */",
                      "#define TEX_MAX 2969 /* TRIPLO19_RAFAEL_2026_12_28: pior par 2574+395=2969 */")
    src = src.replace("TEX_MAX!=2945", "TEX_MAX!=2969")
    src = src.replace("texTotal!=2945", "texTotal!=2969")
    src = src.replace("NPOSE+395!=2945", "NPOSE+395!=2969")
    src = src.replace("NCHAR*NPOSE!=28050", "NCHAR*NPOSE!=28314")
    src = src.replace("NPOSE!=2550", "NPOSE!=2574")
    src = src.replace("conta[0]!=2550", "conta[0]!=2574")
    src = src.replace("2550+395>TEX_MAX", "2574+395>TEX_MAX")
    src = src.replace("proprias+golpes+2479!=NPOSE", "proprias+golpes+2503!=NPOSE")
    src = src.replace("for(p2=2334;p2<NPOSE;p2++) /* TRIPLO19_SOMBRA_2026_12_28: cache enche teto 2945 */", "for(p2=2358;p2<NPOSE;p2++) /* TRIPLO19_RAFAEL_2026_12_28: cache enche teto 2969 */")
    src = src.replace('"2.350.0"', '"2.351.0"')
    src = src.replace("ultima!=2549", "ultima!=2573")
    src = src.replace("tHit!=20 /* TRIPLO19_SOMBRA_2026_12_28 so19 apanhar_aereo base repetida, pino mantido */", "tHit!=20 /* TRIPLO19_RAFAEL_2026_12_28 rf19 apanhar_aereo base repetida, pino mantido */ /* TRIPLO19_SOMBRA_2026_12_28 so19 apanhar_aereo base repetida, pino mantido */")
    troca('#define VERSAO "2.351.0"',
          '#define VERSAO "2.351.0" /* TRIPLO19_RAFAEL_2026_12_28: '
          '24 poses rf19_* do Rafael viram POSE_XRF19_* '
          'com PNG proprio rafael-nazario, token trocado em clip proprio/vizinho '
          '(declarados), Rafael 432->456, '
          'ticks/caixas intactos; Jhonatan fora; local '
          'sem subir ainda, nao pronto */')
    # pinos conta[0]/ultima genericos acima cobrem o total; espelho Rafael conferido no make teste
    main_p.write_text(src)
    man = {"data": "2026-12-28", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses POSE_XRF19 do Rafael")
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
