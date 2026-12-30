"""Atlas extra nuscas13 -- triplo21 Nuscas 2026-12-29 (local, sem subir).
24 n21_* em extra_nuscas13 rgba5551 frames 3578-3601 FR_XN13, dono 2;
so par solo/selecao, fallback equivalente. R36S NPOSE 2958->2982
POSE_XN21_* PNG proprio nuscas. Clips proprios/genericos/vizinhos declarados. Ticks/caixas intactos, nada apagado, copia sem
duplicar. 77%/23%, Jhonatan fora."""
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

# (pose, clip 3DS, clip R36S); vizinhos declarados onde clip proprio esgotou/pinado
POSES = [
 ("n21_taunt_prep", "CLIP_NUSCAS_TAUNT_TICK_Q", "CLIP_TAUNT_NUSCAS"),
 ("n21_taunt_volta", "CLIP_NUSCAS_TAUNT_TICK_Q", "CLIP_TAUNT_NUSCAS"),
 ("n21_vitoria_prep", "CLIP_NUSCAS_VITORIA_TICK_Q", "CLIP_VITORIA_NUSCAS"),
 ("n21_vitoria_volta", "CLIP_NUSCAS_VITORIA_TICK_Q", "CLIP_VITORIA_NUSCAS"),
 ("n21_apanhar_aereo_prep", "CLIP_NUSCAS_APANH_AR_TICK_Q", "CLIP_APANHAR_AEREO_NUSCAS"),
 ("n21_apanhar_aereo_volta", "CLIP_NUSCAS_APANH_AR_TICK_Q", "CLIP_APANHAR_AEREO_NUSCAS"),
 ("n21_tonto_prep", "CLIP_NUSCAS_TONTO_TICK_Q", "CLIP_TONTO_NUSCAS"),
 ("n21_tonto_volta", "CLIP_NUSCAS_TONTO_TICK_Q", "CLIP_TONTO_NUSCAS"),
 ("n21_cair_prep", "CLIP_NUSCAS_QUEDA_PEND_TICK_Q", "CLIP_CAIR_AR_NUSCAS"),
 ("n21_cair_volta", "CLIP_NUSCAS_CAIR_CHAO_TICK_Q", "CLIP_CAIR_CHAO_NUSCAS"),
 ("n21_rolamento_prep", "CLIP_NUSCAS_ROLAMENTO_TICK_Q", "CLIP_ROLAMENTO_NUSCAS"),
 ("n21_rolamento_volta", "CLIP_NUSCAS_ROLAMENTO_TICK_Q", "CLIP_ROLAMENTO_NUSCAS"),
 ("n21_esquiva_prep", "CLIP_NUSCAS_ESQUIVA_TICK_Q", "CLIP_ESQUIVA_NUSCAS"),
 ("n21_esquiva_volta", "CLIP_NUSCAS_ESQUIVA_TICK_Q", "CLIP_ESQUIVA_NUSCAS"),
 ("n21_andar_tras_prep", "CLIP_NUSCAS_RECUO_TICK_Q", "CLIP_ANDAR_NUSCAS"),
 ("n21_andar_tras_volta", "CLIP_NUSCAS_RECUO_TICK_Q", "CLIP_ANDAR_NUSCAS"),
 ("n21_impacto_guarda_prep", "CLIP_NUSCAS_BLOQUEAR_TICK_Q", "CLIP_GUARDA_SEG_PE_NUSCAS"),
 ("n21_impacto_guarda_volta", "CLIP_NUSCAS_BLOQUEAR_TICK_Q", "CLIP_GUARDA_SEG_PE_NUSCAS"),
 ("n21_impacto_guarda_agachado_prep", "CLIP_NUSCAS_BLOQUEAR_AGACH_TICK_Q", "CLIP_GUARDA_SEG_BAIXA_NUSCAS"),
 ("n21_impacto_guarda_agachado_volta", "CLIP_NUSCAS_BLOQUEAR_AGACH_TICK_Q", "CLIP_GUARDA_SEG_BAIXA_NUSCAS"),
 ("n21_derrota_prep", "CLIP_NUSCAS_CAIR_KO_TICK_Q", "CLIP_DERROTA_NUSCAS"),
 ("n21_derrota_volta", "CLIP_NUSCAS_CAIR_KO_TICK_Q", "CLIP_DERROTA_NUSCAS"),
 ("n21_sair_guarda_prep", "CLIP_NUSCAS_IDLE_TICK_Q", "CLIP_GUARDA_SAIDA_NUSCAS"),
 ("n21_sair_guarda_volta", "CLIP_NUSCAS_IDLE_TICK_Q", "CLIP_GUARDA_SAIDA_NUSCAS"),
]
FRAME0 = 3578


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
    if "TRIPLO21_NUSCAS_2026_12_29" in src and manifesto_p.exists():
        print("3ds: atlas extra nuscas13 ja aplicado (idempotente)")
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
        arq = f"extra_nuscas13_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_nuscas13.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_nuscas13_t3x.h").write_text(
        "/* stub atlas extra_nuscas13 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_nuscas13_t3x[]={0};\n"
        "static const unsigned int extra_nuscas13_t3x_size=1;\n")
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
        novo = f"FR_XN13_{i:02d}"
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

    troca('#include "extra_batuta15_t3x.h" /* TRIPLO21_BATUTA_2026_12_29 */',
          '#include "extra_batuta15_t3x.h" /* TRIPLO21_BATUTA_2026_12_29 */\n'
          '#include "extra_nuscas13_t3x.h" /* TRIPLO21_NUSCAS_2026_12_29 */')
    defs = [f"#define FR_XN13_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XB15_23 3577",
          "#define FR_XB15_23 3577\n"
          "/* TRIPLO21_NUSCAS_2026_12_29 frames extra 3578-3601 (n21_* Nuscas) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.479.0"',
          '#define VERSAO_JOGO "0.480.0" /* TRIPLO21_NUSCAS_2026_12_29: '
          'atlas novo extra_nuscas13 (24 poses n21_* do Nuscas '
          'preparacao/volta de taunt/vitoria/apanhar_aereo/tonto/cair/rolamento/esquiva/andar_tras/impacto_guarda/impacto_guarda_agachado/derrota/sair_guarda, vizinhos declarados) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Nuscas 480->504; '
          'Jhonatan fora; local sem subir ainda, nao pronto */ /* 0.479.0')
    troca("if(frame<0)frame=0;if(frame>3577)frame=3577; /* TRIPLO21_BATUTA_2026_12_29 */",
          "if(frame<0)frame=0;if(frame>3601)frame=3601; /* TRIPLO21_NUSCAS_2026_12_29 */")
    m = re.search(r"static const short EXTRA_EQ\[3272\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 3296
    src = (src[:m.start()] + f"static const short EXTRA_EQ[3296]="
           f"{{{eq_total}}};" + src[m.end():])
    src, nch = re.subn(r"(frame<3554\?0:)1;", r"\g<1>frame<3578?1:2;", src, count=1); assert nch == 1, "cadeia dono"
    src, nch = re.subn(r"(frame<3554\?extraDarkness15:)extraBatuta15;", r"\g<1>frame<3578?extraBatuta15:extraNuscas13;", src, count=1); assert nch == 1, "cadeia atlas"
    src, nch = re.subn(r"(frame<3554\?frame-3530:)frame-3554;", r"\g<1>frame<3578?frame-3554:frame-3578;", src, count=1); assert nch == 1, "cadeia indice"
    troca("static C2D_SpriteSheet extraBatuta15; /* TRIPLO21_BATUTA_2026_12_29 */",
          "static C2D_SpriteSheet extraBatuta15; /* TRIPLO21_BATUTA_2026_12_29 */\n"
          "static C2D_SpriteSheet extraNuscas13; /* TRIPLO21_NUSCAS_2026_12_29 */")
    troca(" /* TRIPLO21_BATUTA_2026_12_29: bt21_* do Batuta so residente */\n"
          " if(quer&&atlasResidente[1]&&!extraBatuta15)\n"
          "  extraBatuta15=carregarAtlas(extra_batuta15_t3x,\n"
          "   extra_batuta15_t3x_size);\n"
          " else if(!quer&&extraBatuta15){\n"
          "  C2D_SpriteSheetFree(extraBatuta15);extraBatuta15=NULL;}",
          " /* TRIPLO21_BATUTA_2026_12_29: bt21_* do Batuta so residente */\n"
          " if(quer&&atlasResidente[1]&&!extraBatuta15)\n"
          "  extraBatuta15=carregarAtlas(extra_batuta15_t3x,\n"
          "   extra_batuta15_t3x_size);\n"
          " else if(!quer&&extraBatuta15){\n"
          "  C2D_SpriteSheetFree(extraBatuta15);extraBatuta15=NULL;}\n"
          " /* TRIPLO21_NUSCAS_2026_12_29: n21_* do Nuscas so residente */\n"
          " if(quer&&atlasResidente[2]&&!extraNuscas13)\n"
          "  extraNuscas13=carregarAtlas(extra_nuscas13_t3x,\n"
          "   extra_nuscas13_t3x_size);\n"
          " else if(!quer&&extraNuscas13){\n"
          "  C2D_SpriteSheetFree(extraNuscas13);extraNuscas13=NULL;}")
    troca(" if(quem==1&&extraBatuta15){C2D_SpriteSheetFree(extraBatuta15);extraBatuta15=NULL;} /* TRIPLO21_BATUTA_2026_12_29 */",
          " if(quem==1&&extraBatuta15){C2D_SpriteSheetFree(extraBatuta15);extraBatuta15=NULL;} /* TRIPLO21_BATUTA_2026_12_29 */\n"
          " if(quem==2&&extraNuscas13){C2D_SpriteSheetFree(extraNuscas13);extraNuscas13=NULL;} /* TRIPLO21_NUSCAS_2026_12_29 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>3577)return; /* TRIPLO21_BATUTA_2026_12_29 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>3601)return; /* TRIPLO21_NUSCAS_2026_12_29 */")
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
    man = {"data": "2026-12-29", "plataforma": "3ds", "total": 24,
           "gfx_entradas": len(entradas), "gfx_bytes": len(dados),
           "gfx_sha256": sha, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"3ds: 24 poses extra nuscas13, gfx.zip {len(entradas)} "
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
    if "TRIPLO21_NUSCAS_2026_12_29" in src and manifesto_p.exists():
        print("r36s: POSE_XN21 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/nuscas/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 2958, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[2887\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 2887, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 2958 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 2958, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XN21_" + pose[4:].upper()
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
                          "pose_idx": 2958 + i, "arquivo": arq,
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

    troca("#define NPOSE 2958 /* TRIPLO21_BATUTA_2026_12_29: +24 poses bt21_* do Batuta */",
          "#define NPOSE 2982 /* TRIPLO21_NUSCAS_2026_12_29: "
          "+24 poses n21_* do Nuscas */")
    troca("POSE_XB21_SAIR_GUARDA_VOLTA };",
          "POSE_XB21_SAIR_GUARDA_VOLTA, /* TRIPLO21_NUSCAS_2026_12_29 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_bt21_sair_guarda_volta"\n};',
          '"extra_bt21_sair_guarda_volta",'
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
    troca("static const int BASE_B[2887]={",
          "static const int BASE_B[2911]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<2958?BASE_B[pose-71]:pose; /* TRIPLO21_BATUTA_2026_12_29 */",
          "return pose>=71&&pose<2982?BASE_B[pose-71]:pose; /* TRIPLO21_NUSCAS_2026_12_29 */")
    troca("    case POSE_XB21_SAIR_GUARDA_VOLTA: return !(ch==1);",
          "    case POSE_XB21_SAIR_GUARDA_VOLTA: return !(ch==1);\n"
          "    /* TRIPLO21_NUSCAS_2026_12_29: POSE_XN21_* so no Nuscas */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==2||ch==9);")
    src = src.replace("#define TEX_MAX 3401 /* TRIPLO21_BATUTA_2026_12_29: pior par 2958+443=3401 */",
                      "#define TEX_MAX 3425 /* TRIPLO21_NUSCAS_2026_12_29: pior par 2982+443=3425 */")
    src = src.replace("TEX_MAX!=3401", "TEX_MAX!=3425")
    src = src.replace("texTotal!=3401", "texTotal!=3425")
    src = src.replace("NPOSE+443!=3401", "NPOSE+443!=3425")
    src = src.replace("NCHAR*NPOSE!=32538", "NCHAR*NPOSE!=32802")
    src = src.replace("NPOSE!=2958", "NPOSE!=2982")
    src = src.replace("conta[0]!=2958", "conta[0]!=2982")
    src = src.replace("2958+443>TEX_MAX", "2982+443>TEX_MAX")
    src = src.replace("proprias+golpes+2887!=NPOSE", "proprias+golpes+2911!=NPOSE")
    src = src.replace("for(p2=2694;p2<NPOSE;p2++) /* TRIPLO21_BATUTA_2026_12_29: cache enche teto 3401 */", "for(p2=2718;p2<NPOSE;p2++) /* TRIPLO21_NUSCAS_2026_12_29: cache enche teto 3425 */")
    src = src.replace('"2.367.0"', '"2.368.0"')
    src = src.replace("ultima!=2957", "ultima!=2981")
    pass # tHit pino mantido
    troca('#define VERSAO "2.368.0"',
          '#define VERSAO "2.368.0" /* TRIPLO21_NUSCAS_2026_12_29: '
          '24 poses n21_* do Nuscas viram POSE_XN21_* '
          'com PNG proprio nuscas, token trocado em clip proprio/vizinho '
          '(declarados), Nuscas 480->504, '
          'ticks/caixas intactos; Jhonatan fora; local '
          'sem subir ainda, nao pronto */')
    src = src.replace("if(conta[0]!=419) ok=0; /* espelho Nuscas: 419 (179+24 n11+24 n12+24 n13+24 n14+24 n15+24 n16+24 n17+24 n18+24 n19+24 n20) TRIPLO20_NUSCAS_2026_12_28 */","if(conta[0]!=443) ok=0; /* espelho Nuscas: 443 (179+24 n11+24 n12+24 n13+24 n14+24 n15+24 n16+24 n17+24 n18+24 n19+24 n20+24 n21) TRIPLO21_NUSCAS_2026_12_29 */")
    src = src.replace("p2<(c2?419:NPOSE) /* TRIPLO20_NUSCAS_2026_12_28 espelho Nuscas 419 */","p2<(c2?443:NPOSE) /* TRIPLO21_NUSCAS_2026_12_29 espelho Nuscas 443 */")
    main_p.write_text(src)
    man = {"data": "2026-12-29", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses POSE_XN21 do Nuscas")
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
