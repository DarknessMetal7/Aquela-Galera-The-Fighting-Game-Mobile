"""Atlas extra alex21 -- triplo28 Alex 2026-12-29 (local, sem subir).
24 a28_* em extra_alex21 rgba5551 frames 5258-5281 FR_XA21, dono 5;
so par solo/selecao, fallback equivalente. R36S NPOSE 4638->4662
POSE_XA28_* PNG proprio alex, so-Alex ch=5/9, espelho 587->611. Vizinhos
declarados no manifesto se clip proprio esgotar.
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
 ("a28_entrada_prep", "CLIP_ALEX_ENTRADA_TICK_Q", "CLIP_ENTRADA_ALEX"),
 ("a28_entrada_volta", "CLIP_ALEX_ENTRADA_TICK_Q", "CLIP_ENTRADA_ALEX"),
 ("a28_idle_prep", "CLIP_ALEX_IDLE_TICK_Q", "CLIP_IDLE_ALEX"),
 ("a28_idle_volta", "CLIP_ALEX_IDLE_TICK_Q", "CLIP_IDLE_ALEX"),
 ("a28_andar_prep", "CLIP_ALEX_ANDAR_TICK_Q", "CLIP_ANDAR_ALEX"),
 ("a28_andar_volta", "CLIP_ALEX_ANDAR_TICK_Q", "CLIP_ANDAR_ALEX"),
 ("a28_correr_prep", "CLIP_ALEX_CORRER_TICK_Q", "CLIP_CORRER_ALEX"),
 ("a28_correr_volta", "CLIP_ALEX_CORRER_TICK_Q", "CLIP_CORRER_ALEX"),
 ("a28_pular_prep", "CLIP_ALEX_CORRER_TICK_Q", "CLIP_PULO_ALEX"), # vizinho: PULAR esgotado
 ("a28_pular_volta", "CLIP_ALEX_CORRER_TICK_Q", "CLIP_PULO_ALEX"), # vizinho: PULAR esgotado
 ("a28_dash_frente_prep", "CLIP_ALEX_DASH_FRENTE_TICK_Q", "CLIP_CORRER_ALEX"), # vizinho R36S: DASH_FRENTE esgotado
 ("a28_dash_frente_volta", "CLIP_ALEX_DASH_TRAS_TICK_Q", "CLIP_CORRER_ALEX"), # vizinhos: 3DS DASH_FRENTE 1 livre, R36S esgotado
 ("a28_dash_tras_prep", "CLIP_ALEX_DASH_TRAS_TICK_Q", "CLIP_DASH_TRAS_ALEX"),
 ("a28_dash_tras_volta", "CLIP_ALEX_DASH_TRAS_TICK_Q", "CLIP_CORRER_ALEX"), # vizinho R36S: DASH_TRAS 1 livre
 ("a28_esquiva_prep", "CLIP_ALEX_ESQUIVA_TICK_Q", "CLIP_ESQUIVA_ALEX"),
 ("a28_esquiva_volta", "CLIP_ALEX_ESQUIVA_TICK_Q", "CLIP_ESQUIVA_ALEX"),
 ("a28_rolamento_prep", "CLIP_ALEX_ROLAMENTO_TICK_Q", "CLIP_ROLAMENTO_ALEX"),
 ("a28_rolamento_volta", "CLIP_ALEX_ROLAMENTO_TICK_Q", "CLIP_ROLAMENTO_ALEX"),
 ("a28_agachar_prep", "CLIP_ALEX_AGACHAR_TICK_Q", "CLIP_AGACHADO_ALEX"),
 ("a28_agachar_volta", "CLIP_ALEX_AGACHAR_TICK_Q", "CLIP_AGACHADO_ALEX"),
 ("a28_apanhar_prep", "CLIP_ALEX_APANHAR_TICK_Q", "CLIP_APANHAR_ALEX"),
 ("a28_apanhar_volta", "CLIP_ALEX_APANHAR_TICK_Q", "CLIP_APANHAR_ALEX"),
 ("a28_cair_prep", "CLIP_ALEX_CAIR_CHAO_TICK_Q", "CLIP_CAIR_CHAO_ALEX"),
 ("a28_cair_volta", "CLIP_ALEX_CAIR_CHAO_TICK_Q", "CLIP_CAIR_CHAO_ALEX"),]
FRAME0 = 5258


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
    if "TRIPLO28_ALEX_2026_12_29" in src and manifesto_p.exists():
        print("3ds: atlas extra alex21 ja aplicado (idempotente)")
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
        tela, fator = encaixar(MOB / "alex/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_alex21_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_alex21.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_alex21_t3x.h").write_text(
        "/* stub atlas extra_alex21 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_alex21_t3x[]={0};\n"
        "static const unsigned int extra_alex21_t3x_size=1;\n")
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
        novo = f"FR_XA21_{i:02d}"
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

    troca('#include "extra_nuscas20_t3x.h" /* TRIPLO28_NUSCAS_2026_12_29 */',
          '#include "extra_nuscas20_t3x.h" /* TRIPLO28_NUSCAS_2026_12_29 */\n'
          '#include "extra_alex21_t3x.h" /* TRIPLO28_ALEX_2026_12_29 */')
    defs = [f"#define FR_XA21_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XN20_23 5257",
          "#define FR_XN20_23 5257\n"
          "/* TRIPLO28_ALEX_2026_12_29 frames extra 5258-5281 (a28_* Alex) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.549.0"',
          '#define VERSAO_JOGO "0.550.0" /* TRIPLO28_ALEX_2026_12_29: '
          'atlas novo extra_alex21 (24 poses a28_* do Alex '
          'prep/volta de entrada/idle/andar/correr/pular/dash_frente/dash_tras/esquiva/rolamento/agachar/apanhar/cair, vizinhos declarados no manifesto) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Alex 648->672 derivados zerados; '
          'Jhonatan fora; local sem subir ainda, nao pronto */ /* 0.549.0')
    troca("if(frame<0)frame=0;if(frame>5257)frame=5257; /* TRIPLO28_NUSCAS_2026_12_29 */",
          "if(frame<0)frame=0;if(frame>5281)frame=5281; /* TRIPLO28_ALEX_2026_12_29 */")
    m = re.search(r"static const short EXTRA_EQ\[4952\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 4976
    src = (src[:m.start()] + f"static const short EXTRA_EQ[4976]="
           f"{{{eq_total}}};" + src[m.end():])
    src, nch = re.subn(r"frame<5066\?4:frame<5090\?6:frame<5114\?9:frame<5138\?10:frame<5162\?7:frame<5186\?11:frame<5210\?0:frame<5234\?1:2;", r"frame<5066?4:frame<5090?6:frame<5114?9:frame<5138?10:frame<5162?7:frame<5186?11:frame<5210?0:frame<5234?1:frame<5258?2:5;", src, count=1); assert nch == 1, "cadeia dono"
    src, nch = re.subn(r"frame<5066\?extraMushi18:frame<5090\?extraSombra20:frame<5114\?extraRafael19:frame<5138\?extraGil18:frame<5162\?extraJao19:frame<5186\?extraPv18:frame<5210\?extraDarkness21:frame<5234\?extraBatuta21:extraNuscas20;", r"frame<5066?extraMushi18:frame<5090?extraSombra20:frame<5114?extraRafael19:frame<5138?extraGil18:frame<5162?extraJao19:frame<5186?extraPv18:frame<5210?extraDarkness21:frame<5234?extraBatuta21:frame<5258?extraNuscas20:extraAlex21;", src, count=1); assert nch == 1, "cadeia atlas"
    src, nch = re.subn(r"frame<5066\?frame-5042:frame<5090\?frame-5066:frame<5114\?frame-5090:frame<5138\?frame-5114:frame<5162\?frame-5138:frame<5186\?frame-5162:frame<5210\?frame-5186:frame<5234\?frame-5210:frame-5234;", r"frame<5066?frame-5042:frame<5090?frame-5066:frame<5114?frame-5090:frame<5138?frame-5114:frame<5162?frame-5138:frame<5186?frame-5162:frame<5210?frame-5186:frame<5234?frame-5210:frame<5258?frame-5234:frame-5258;", src, count=1); assert nch == 1, "cadeia indice"
    troca("static C2D_SpriteSheet extraNuscas20; /* TRIPLO28_NUSCAS_2026_12_29 */",
          "static C2D_SpriteSheet extraNuscas20; /* TRIPLO28_NUSCAS_2026_12_29 */\n"
          "static C2D_SpriteSheet extraAlex21; /* TRIPLO28_ALEX_2026_12_29 */")
    troca(" /* TRIPLO28_NUSCAS_2026_12_29: n28_* do Nuscas so residente */\n"
          " if(quer&&atlasResidente[2]&&!extraNuscas20)\n"
          "  extraNuscas20=carregarAtlas(extra_nuscas20_t3x,\n"
          "   extra_nuscas20_t3x_size);\n"
          " else if(!quer&&extraNuscas20){\n"
          "  C2D_SpriteSheetFree(extraNuscas20);extraNuscas20=NULL;}",
          " /* TRIPLO28_NUSCAS_2026_12_29: n28_* do Nuscas so residente */\n"
          " if(quer&&atlasResidente[2]&&!extraNuscas20)\n"
          "  extraNuscas20=carregarAtlas(extra_nuscas20_t3x,\n"
          "   extra_nuscas20_t3x_size);\n"
          " else if(!quer&&extraNuscas20){\n"
          "  C2D_SpriteSheetFree(extraNuscas20);extraNuscas20=NULL;}\n"
          " /* TRIPLO28_ALEX_2026_12_29: a28_* do Alex so residente */\n"
          " if(quer&&atlasResidente[5]&&!extraAlex21)\n"
          "  extraAlex21=carregarAtlas(extra_alex21_t3x,\n"
          "   extra_alex21_t3x_size);\n"
          " else if(!quer&&extraAlex21){\n"
          "  C2D_SpriteSheetFree(extraAlex21);extraAlex21=NULL;}")
    troca(" if(quem==2&&extraNuscas20){C2D_SpriteSheetFree(extraNuscas20);extraNuscas20=NULL;} /* TRIPLO28_NUSCAS_2026_12_29 */",
          " if(quem==2&&extraNuscas20){C2D_SpriteSheetFree(extraNuscas20);extraNuscas20=NULL;} /* TRIPLO28_NUSCAS_2026_12_29 */\n"
          " if(quem==5&&extraAlex21){C2D_SpriteSheetFree(extraAlex21);extraAlex21=NULL;} /* TRIPLO28_ALEX_2026_12_29 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>5257)return; /* TRIPLO28_NUSCAS_2026_12_29 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>5281)return; /* TRIPLO28_ALEX_2026_12_29 */")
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
    print(f"3ds: 24 poses extra alex21, gfx.zip {len(entradas)} "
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
    if "TRIPLO28_ALEX_2026_12_29" in src and manifesto_p.exists():
        print("r36s: POSE_XA28 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/alex/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 4638, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[4567]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 4567, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 4638 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 4638, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XA28_" + pose[4:].upper()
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
        tela, fator = encaixar(MOB / "alex/skin1" / f"{pose}.png",
                               molde, frac_ref)
        if tela.size != (bw, bh):
            tela = tela.resize((bw, bh), Image.LANCZOS)
        arq = "extra_" + pose + ".png"
        tela.save(destino / arq, optimize=True)
        registros.append({"pose": pose, "token": token,
                          "pose_idx": 4638 + i, "arquivo": arq,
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

    troca("#define NPOSE 4638 /* TRIPLO28_NUSCAS_2026_12_29: +24 poses n28_* do Nuscas */",
          "#define NPOSE 4662 /* TRIPLO28_ALEX_2026_12_29: "
          "+24 poses a28_* do Alex */")
    troca("POSE_XN28_CAIR_VOLTA };",
          "POSE_XN28_CAIR_VOLTA, /* TRIPLO28_ALEX_2026_12_29 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_n28_cair_volta"\n};',
          '"extra_n28_cair_volta",'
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
    troca("static const int BASE_B[4567]={",
          "static const int BASE_B[4591]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<4638?BASE_B[pose-71]:pose; /* TRIPLO28_NUSCAS_2026_12_29 */",
          "return pose>=71&&pose<4662?BASE_B[pose-71]:pose; /* TRIPLO28_ALEX_2026_12_29 */")
    troca("    case POSE_XN28_CAIR_VOLTA: return !(ch==2||ch==9);",
          "    case POSE_XN28_CAIR_VOLTA: return !(ch==2||ch==9);\n"
          "    /* TRIPLO28_ALEX_2026_12_29: POSE_XA28_* so no Alex */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==5||ch==9);")
    src = src.replace("#define TEX_MAX 5249 /* TRIPLO28_NUSCAS_2026_12_29: pior par 4638+611=5249 */",
                      "#define TEX_MAX 5273 /* TRIPLO28_ALEX_2026_12_29: pior par 4662+611=5273 */ /* TRIPLO28_NUSCAS_2026_12_29: pior par 4638+611=5249 */",1)
    src = src.replace("TEX_MAX!=5249", "TEX_MAX!=5273")
    src = src.replace("texTotal!=5249", "texTotal!=5273")
    src = src.replace("NPOSE+611!=5249", "NPOSE+611!=5273")
    src = src.replace("NPOSE+611!=TEX_MAX", "NPOSE+611!=TEX_MAX")
    src = src.replace("NCHAR*NPOSE!=51018", "NCHAR*NPOSE!=51282")
    src = src.replace("NPOSE!=4638", "NPOSE!=4662")
    src = src.replace("ultima!=4637 /* TRIPLO28_NUSCAS_2026_12_29 */", "ultima!=4661 /* TRIPLO28_ALEX_2026_12_29 */")
    src = src.replace("conta[0]!=4638", "conta[0]!=4662")
    # espelho Alex 587->611 (maximo segue 611, Nuscas tambem 611)
    src = src.replace("conta[0]!=4662||conta[1]!=587||ultima!=4661 /* TRIPLO28_ALEX_2026_12_29 */) ok=0; /* Alex 179+24 a11+24 a12+24 a13+24 a14+24 a15+24 a16+24 a17+24 a18+24 a19+24 a20+24 a21+24 a22+24 a23+24 a24+24 a25+24 a26 TRIPLO26_ALEX_2026_12_29 */",
                      "conta[0]!=4662||conta[1]!=611||ultima!=4661 /* TRIPLO28_ALEX_2026_12_29 */) ok=0; /* Alex 179+24 a11+24 a12+24 a13+24 a14+24 a15+24 a16+24 a17+24 a18+24 a19+24 a20+24 a21+24 a22+24 a23+24 a24+24 a25+24 a26+24 a27+24 a28 TRIPLO28_ALEX_2026_12_29 */")
    src = src.replace("4566+611>TEX_MAX", "4590+611>TEX_MAX")
    src = src.replace("proprias+golpes+4567!=NPOSE", "proprias+golpes+4591!=NPOSE")
    src = src.replace("for(p2=4206;p2<NPOSE;p2++) /* TRIPLO28_NUSCAS_2026_12_29: cache enche teto 5249 */", "for(p2=4230;p2<NPOSE;p2++) /* TRIPLO28_ALEX_2026_12_29: cache enche teto 5273 (inicio 4206->4230, espelho maximo segue 611) */")
    src = src.replace('"2.437.0"', '"2.438.0"')
    troca('#define VERSAO "2.438.0"',
          '#define VERSAO "2.438.0" /* TRIPLO28_ALEX_2026_12_29: '
          '24 poses a28_* do Alex viram POSE_XA28_* '
          'com PNG proprio alex, token trocado nos clips proprios do Alex, espelho Alex 587->611, Alex 648->672 derivados zerados, '
          'ticks/caixas intactos; Jhonatan fora; local '
          'sem subir ainda, nao pronto */')
    main_p.write_text(src)
    man = {"data": "2026-12-29", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses POSE_XA28 do Alex")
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
