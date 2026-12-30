"""Atlas extra batuta21 -- triplo28 Batuta 2026-12-29 (local, sem subir).
24 bt28_* em extra_batuta21 rgba5551 frames 5210-5233 FR_XB21, dono 1;
so par solo/selecao, fallback equivalente. R36S NPOSE 4590->4614
POSE_XB28_* PNG proprio guigo, so-Batuta ch=1. Vizinhos
declarados (3DS andar no vizinho entrada e rolamento_volta no vizinho esquiva declarados, clips proprios esgotados; R36S clips proprios).
Ticks/caixas intactos, nada apagado, copia sem duplicar. 84%/16%,
Jhonatan fora."""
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

# (pose, clip 3DS, clip R36S) vizinhos declarados
POSES = [
 ("bt28_entrada_prep", "CLIP_BATUTA_ENTRADA_TICK_Q", "CLIP_ENTRADA_BATUTA"),
 ("bt28_entrada_volta", "CLIP_BATUTA_ENTRADA_TICK_Q", "CLIP_ENTRADA_BATUTA"),
 ("bt28_idle_prep", "CLIP_BATUTA_IDLE_TICK_Q", "CLIP_IDLE_BATUTA"),
 ("bt28_idle_volta", "CLIP_BATUTA_IDLE_TICK_Q", "CLIP_IDLE_BATUTA"),
 ("bt28_andar_prep", "CLIP_BATUTA_ENTRADA_TICK_Q", "CLIP_ANDAR_BATUTA"),
 ("bt28_andar_volta", "CLIP_BATUTA_ENTRADA_TICK_Q", "CLIP_ANDAR_BATUTA"),
 ("bt28_correr_prep", "CLIP_BATUTA_CORRER_TICK_Q", "CLIP_CORRER_BATUTA"),
 ("bt28_correr_volta", "CLIP_BATUTA_CORRER_TICK_Q", "CLIP_CORRER_BATUTA"),
 ("bt28_pular_prep", "CLIP_BATUTA_PULAR_TICK_Q", "CLIP_PULO_BATUTA"),
 ("bt28_pular_volta", "CLIP_BATUTA_PULAR_TICK_Q", "CLIP_PULO_BATUTA"),
 ("bt28_dash_frente_prep", "CLIP_BATUTA_DASH_FRENTE_TICK_Q", "CLIP_DASH_FRENTE_BATUTA"),
 ("bt28_dash_frente_volta", "CLIP_BATUTA_DASH_FRENTE_TICK_Q", "CLIP_DASH_FRENTE_BATUTA"),
 ("bt28_dash_tras_prep", "CLIP_BATUTA_DASH_TRAS_TICK_Q", "CLIP_DASH_TRAS_BATUTA"),
 ("bt28_dash_tras_volta", "CLIP_BATUTA_DASH_TRAS_TICK_Q", "CLIP_DASH_TRAS_BATUTA"),
 ("bt28_esquiva_prep", "CLIP_BATUTA_ESQUIVA_TICK_Q", "CLIP_ESQUIVA_BATUTA"),
 ("bt28_esquiva_volta", "CLIP_BATUTA_ESQUIVA_TICK_Q", "CLIP_ESQUIVA_BATUTA"),
 ("bt28_rolamento_prep", "CLIP_BATUTA_ROLAMENTO_TICK_Q", "CLIP_ROLAMENTO_BATUTA"),
 ("bt28_rolamento_volta", "CLIP_BATUTA_ESQUIVA_TICK_Q", "CLIP_ROLAMENTO_BATUTA"),
 ("bt28_agachar_prep", "CLIP_BATUTA_AGACHAR_TICK_Q", "CLIP_AGACHADO_BATUTA"),
 ("bt28_agachar_volta", "CLIP_BATUTA_AGACHAR_TICK_Q", "CLIP_AGACHADO_BATUTA"),
 ("bt28_apanhar_prep", "CLIP_BATUTA_APANHAR_TICK_Q", "CLIP_APANHAR_BATUTA"),
 ("bt28_apanhar_volta", "CLIP_BATUTA_APANHAR_TICK_Q", "CLIP_APANHAR_BATUTA"),
 ("bt28_cair_prep", "CLIP_BATUTA_CAIR_CHAO_TICK_Q", "CLIP_CAIR_CHAO_BATUTA"),
 ("bt28_cair_volta", "CLIP_BATUTA_CAIR_CHAO_TICK_Q", "CLIP_CAIR_CHAO_BATUTA"),]
FRAME0 = 5210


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
    if "TRIPLO28_BATUTA_2026_12_29" in src and manifesto_p.exists():
        print("3ds: atlas extra batuta21 ja aplicado (idempotente)")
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
        arq = f"extra_batuta21_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_batuta21.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_batuta21_t3x.h").write_text(
        "/* stub atlas extra_batuta21 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_batuta21_t3x[]={0};\n"
        "static const unsigned int extra_batuta21_t3x_size=1;\n")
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
        novo = f"FR_XB21_{i:02d}"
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

    troca('#include "extra_darkness21_t3x.h" /* TRIPLO28_DARKNESS_2026_12_29 */',
          '#include "extra_darkness21_t3x.h" /* TRIPLO28_DARKNESS_2026_12_29 */\n'
          '#include "extra_batuta21_t3x.h" /* TRIPLO28_BATUTA_2026_12_29 */')
    defs = [f"#define FR_XB21_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XD21_23 5209",
          "#define FR_XD21_23 5209\n"
          "/* TRIPLO28_BATUTA_2026_12_29 frames extra 5210-5233 (bt28_* Batuta) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.547.0"',
          '#define VERSAO_JOGO "0.548.0" /* TRIPLO28_BATUTA_2026_12_29: '
          'atlas novo extra_batuta21 (24 poses bt28_* do Batuta '
          'prep/volta de entrada/idle/andar/correr/pular/dash_frente/dash_tras/esquiva/rolamento/agachar/apanhar/cair, vizinhos declarados no manifesto) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Batuta 672->696 derivados zerados; '
          'Jhonatan fora; local sem subir ainda, nao pronto */ /* 0.547.0')
    troca("if(frame<0)frame=0;if(frame>5209)frame=5209; /* TRIPLO28_DARKNESS_2026_12_29 */",
          "if(frame<0)frame=0;if(frame>5233)frame=5233; /* TRIPLO28_BATUTA_2026_12_29 */")
    m = re.search(r"static const short EXTRA_EQ\[4904\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 4928
    src = (src[:m.start()] + f"static const short EXTRA_EQ[4928]="
           f"{{{eq_total}}};" + src[m.end():])
    src, nch = re.subn(r"frame<5066\?4:frame<5090\?6:frame<5114\?9:frame<5138\?10:frame<5162\?7:frame<5186\?11:0;", r"frame<5066?4:frame<5090?6:frame<5114?9:frame<5138?10:frame<5162?7:frame<5186?11:frame<5210?0:1;", src, count=1); assert nch == 1, "cadeia dono"
    src, nch = re.subn(r"frame<5066\?extraMushi18:frame<5090\?extraSombra20:frame<5114\?extraRafael19:frame<5138\?extraGil18:frame<5162\?extraJao19:frame<5186\?extraPv18:extraDarkness21;", r"frame<5066?extraMushi18:frame<5090?extraSombra20:frame<5114?extraRafael19:frame<5138?extraGil18:frame<5162?extraJao19:frame<5186?extraPv18:frame<5210?extraDarkness21:extraBatuta21;", src, count=1); assert nch == 1, "cadeia atlas"
    src, nch = re.subn(r"frame<5066\?frame-5042:frame<5090\?frame-5066:frame<5114\?frame-5090:frame<5138\?frame-5114:frame<5162\?frame-5138:frame<5186\?frame-5162:frame-5186;", r"frame<5066?frame-5042:frame<5090?frame-5066:frame<5114?frame-5090:frame<5138?frame-5114:frame<5162?frame-5138:frame<5186?frame-5162:frame<5210?frame-5186:frame-5210;", src, count=1); assert nch == 1, "cadeia indice"
    troca("static C2D_SpriteSheet extraDarkness21; /* TRIPLO28_DARKNESS_2026_12_29 */",
          "static C2D_SpriteSheet extraDarkness21; /* TRIPLO28_DARKNESS_2026_12_29 */\n"
          "static C2D_SpriteSheet extraBatuta21; /* TRIPLO28_BATUTA_2026_12_29 */")
    troca(" /* TRIPLO28_DARKNESS_2026_12_29: dk28_* do Darkness so residente */\n"
          " if(quer&&atlasResidente[0]&&!extraDarkness21)\n"
          "  extraDarkness21=carregarAtlas(extra_darkness21_t3x,\n"
          "   extra_darkness21_t3x_size);\n"
          " else if(!quer&&extraDarkness21){\n"
          "  C2D_SpriteSheetFree(extraDarkness21);extraDarkness21=NULL;}",
          " /* TRIPLO28_DARKNESS_2026_12_29: dk28_* do Darkness so residente */\n"
          " if(quer&&atlasResidente[0]&&!extraDarkness21)\n"
          "  extraDarkness21=carregarAtlas(extra_darkness21_t3x,\n"
          "   extra_darkness21_t3x_size);\n"
          " else if(!quer&&extraDarkness21){\n"
          "  C2D_SpriteSheetFree(extraDarkness21);extraDarkness21=NULL;}\n"
          " /* TRIPLO28_BATUTA_2026_12_29: bt28_* do Batuta so residente */\n"
          " if(quer&&atlasResidente[1]&&!extraBatuta21)\n"
          "  extraBatuta21=carregarAtlas(extra_batuta21_t3x,\n"
          "   extra_batuta21_t3x_size);\n"
          " else if(!quer&&extraBatuta21){\n"
          "  C2D_SpriteSheetFree(extraBatuta21);extraBatuta21=NULL;}")
    troca(" if(quem==0&&extraDarkness21){C2D_SpriteSheetFree(extraDarkness21);extraDarkness21=NULL;} /* TRIPLO28_DARKNESS_2026_12_29 */",
          " if(quem==0&&extraDarkness21){C2D_SpriteSheetFree(extraDarkness21);extraDarkness21=NULL;} /* TRIPLO28_DARKNESS_2026_12_29 */\n"
          " if(quem==1&&extraBatuta21){C2D_SpriteSheetFree(extraBatuta21);extraBatuta21=NULL;} /* TRIPLO28_BATUTA_2026_12_29 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>5209)return; /* TRIPLO28_DARKNESS_2026_12_29 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>5233)return; /* TRIPLO28_BATUTA_2026_12_29 */")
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
    print(f"3ds: 24 poses extra batuta21, gfx.zip {len(entradas)} "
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
    if "TRIPLO28_BATUTA_2026_12_29" in src and manifesto_p.exists():
        print("r36s: POSE_XB28 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/rodolpho/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 4590, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[4519]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 4519, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 4590 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 4590, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XB28_" + pose[5:].upper()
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
                          "pose_idx": 4590 + i, "arquivo": arq,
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

    troca("#define NPOSE 4590 /* TRIPLO28_DARKNESS_2026_12_29: +24 poses dk28_* do Darkness */",
          "#define NPOSE 4614 /* TRIPLO28_BATUTA_2026_12_29: "
          "+24 poses bt28_* do Batuta */")
    troca("POSE_XD28_CAIR_VOLTA_GARRAS };",
          "POSE_XD28_CAIR_VOLTA_GARRAS, /* TRIPLO28_BATUTA_2026_12_29 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_dk28_cair_volta_garras"\n};',
          '"extra_dk28_cair_volta_garras",'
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
    troca("static const int BASE_B[4519]={",
          "static const int BASE_B[4543]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<4590?BASE_B[pose-71]:pose; /* TRIPLO28_DARKNESS_2026_12_29 */",
          "return pose>=71&&pose<4614?BASE_B[pose-71]:pose; /* TRIPLO28_BATUTA_2026_12_29 */")
    troca("    case POSE_XD28_CAIR_VOLTA_GARRAS: return !(ch==0);",
          "    case POSE_XD28_CAIR_VOLTA_GARRAS: return !(ch==0);\n"
          "    /* TRIPLO28_BATUTA_2026_12_29: POSE_XB28_* so no Batuta */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==1);")
    src = src.replace("#define TEX_MAX 5177 /* TRIPLO28_DARKNESS_2026_12_29: pior par 4590+587=5177 */",
                      "#define TEX_MAX 5201 /* TRIPLO28_BATUTA_2026_12_29: pior par 4614+587=5201 */ /* TRIPLO28_DARKNESS_2026_12_29: pior par 4590+587=5177 */",1)
    src = src.replace("TEX_MAX!=5177", "TEX_MAX!=5201")
    src = src.replace("texTotal!=5177", "texTotal!=5201")
    src = src.replace("NPOSE+587!=5177", "NPOSE+587!=5201")
    src = src.replace("NPOSE+587!=TEX_MAX", "NPOSE+587!=TEX_MAX")
    src = src.replace("NCHAR*NPOSE!=50490", "NCHAR*NPOSE!=50754")
    src = src.replace("NPOSE!=4590", "NPOSE!=4614")
    src = src.replace("ultima!=4589 /* TRIPLO28_DARKNESS_2026_12_29 */", "ultima!=4613 /* TRIPLO28_BATUTA_2026_12_29 */")
    src = src.replace("conta[0]!=4590", "conta[0]!=4614")
    # espelho Batuta 563->587, max segue 587
    src = src.replace('if(conta[0]!=563) ok=0; /* espelho Batuta: 563 com arquivo (179+24 bt11+24 bt12+24 bt13+24 bt14+24 bt15+24 bt16+24 bt17+24 bt18+24 bt19+24 bt20+24 bt21+24 bt22+24 bt23+24 bt24+24 bt25+24 bt27) TRIPLO27_BATUTA_2026_12_29 */', 'if(conta[0]!=587) ok=0; /* espelho Batuta: 587 com arquivo (179+24 bt11+24 bt12+24 bt13+24 bt14+24 bt15+24 bt16+24 bt17+24 bt18+24 bt19+24 bt20+24 bt21+24 bt22+24 bt23+24 bt24+24 bt25+24 bt27+24 bt28) TRIPLO28_BATUTA_2026_12_29 */')
    src = src.replace("4518+587>TEX_MAX", "4542+587>TEX_MAX")
    src = src.replace("proprias+golpes+4519!=NPOSE", "proprias+golpes+4543!=NPOSE")
    src = src.replace("for(p2=4182;p2<NPOSE;p2++) /* TRIPLO28_DARKNESS_2026_12_29: cache enche teto 5177 */", "for(p2=4206;p2<NPOSE;p2++) /* TRIPLO28_BATUTA_2026_12_29: cache enche teto 5201 */")
    src = src.replace('"2.435.0"', '"2.436.0"')
    troca('#define VERSAO "2.436.0"',
          '#define VERSAO "2.436.0" /* TRIPLO28_BATUTA_2026_12_29: '
          '24 poses bt28_* do Batuta viram POSE_XB28_* '
          'com PNG proprio rodolpho, token trocado nos clips proprios do Batuta, espelho 563->587, Batuta 672->696 derivados zerados, '
          'ticks/caixas intactos; Jhonatan fora; local '
          'sem subir ainda, nao pronto */')
    main_p.write_text(src)
    man = {"data": "2026-12-29", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses POSE_XB28 do Batuta")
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
