"""Atlas extra alex6 -- triplo13 Alex 2026-12-28 (local, sem subir).
24 a13_* em extra_alex6 rgba5551 frames 1490-1513 FR_XA6, dono 5;
so par solo/selecao, fallback equivalente. R36S NPOSE 870->894
POSE_XA13_* PNG proprio alex. Clips genericos/vizinhos declarados. Ticks/caixas
intactos, nada apagado, Sombra sem duplicar. 69%/31%, Jhonatan fora."""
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
 ("a13_andar_prep", "CLIP_ALEX_ANDAR_TICK_Q", "CLIP_ANDAR_ALEX"),
 ("a13_andar_volta", "CLIP_ALEX_ANDAR_TICK_Q", "CLIP_ANDAR_ALEX"),
 ("a13_correr_prep", "CLIP_ALEX_CORRER_TICK_Q", "CLIP_CORRER_ALEX"),
 ("a13_correr_volta", "CLIP_ALEX_SKID_TICK_Q", "CLIP_FREIO_ALEX"),
 ("a13_pular_prep", "CLIP_ALEX_PULAR_TICK_Q", "CLIP_PULO_ALEX"),
 ("a13_pouso_prep", "CLIP_ALEX_POUSO_TICK_Q", "CLIP_POUSO_ALEX"),
 ("a13_agachar_prep", "CLIP_ALEX_AGACHAR_TICK_Q", "CLIP_AGACHAR_DESCER_ALEX"),
 ("a13_agachar_volta", "CLIP_ALEX_AGACHAR_TICK_Q", "CLIP_AGACHAR_SUBIR_ALEX"),
 ("a13_defender_prep", "CLIP_ALEX_BLOQUEAR_TICK_Q", "CLIP_BLOQUEAR_ALEX"),
 ("a13_defender_volta", "CLIP_ALEX_BLOQUEAR_TICK_Q", "CLIP_GUARDA_SAIDA_ALEX"),
 ("a13_dash_frente_prep", "CLIP_ALEX_DASH_FRENTE_TICK_Q", "CLIP_DASH_FRENTE_ALEX"),
 ("a13_dash_tras_prep", "CLIP_ALEX_DASH_TRAS_TICK_Q", "CLIP_DASH_TRAS_ALEX"),
 ("a13_apanhar_prep", "CLIP_ALEX_APANHAR_TICK_Q", "CLIP_APANHAR_ALEX"),
 ("a13_apanhar_volta", "CLIP_ALEX_APANHAR_TICK_Q", "CLIP_APANHAR_ALEX"),
 ("a13_cair_prep", "CLIP_ALEX_CAIR_CHAO_TICK_Q", "CLIP_CAIR_CHAO_ALEX"),
 ("a13_levantar_prep", "CLIP_ALEX_LEVANTAR_TICK_Q", "CLIP_LEVANTAR_ALEX"),
 ("a13_esquiva_prep", "CLIP_ALEX_ESQUIVA_TICK_Q", "CLIP_ESQUIVA_ALEX"),
 ("a13_esquiva_volta", "CLIP_ALEX_ESQUIVA_TICK_Q", "CLIP_ESQUIVA_ALEX"),
 ("a13_taunt_prep", "CLIP_ALEX_TAUNT_TICK_Q", "CLIP_TAUNT_ALEX"),
 ("a13_taunt_volta", "CLIP_ALEX_TAUNT_TICK_Q", "CLIP_TAUNT_ALEX"),
 ("a13_vitoria_prep", "CLIP_ALEX_VITORIA_TICK_Q", "CLIP_VITORIA_ALEX"),
 ("a13_vitoria_volta", "CLIP_ALEX_VITORIA_TICK_Q", "CLIP_VITORIA_ALEX"),
 ("a13_entrada_prep", "CLIP_ALEX_ENTRADA_TICK_Q", "CLIP_ENTRADA_ALEX"),
 ("a13_guarda_prep", "CLIP_ALEX_IDLE_TICK_Q", "CLIP_IDLE_ALEX"),
]
FRAME0 = 1490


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
    if "TRIPLO13_ALEX_2026_12_28" in src and manifesto_p.exists():
        print("3ds: atlas extra alex6 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    enum = valores_enum(src)
    registros = []
    # 1) PNGs + .t3s + stub
    idle = Image.open(gfx / "alex_var43.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    molde = Image.new("RGBA", (128, 104), (0, 0, 0, 0))
    molde.putpixel((0, 103), (0, 0, 0, 255))
    linhas = ["--atlas -f rgba5551 -z auto"]
    for i, (pose, _c3, _cr) in enumerate(POSES):
        tela, fator = encaixar(MOB / "alex/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_alex6_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_alex6.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_alex6_t3x.h").write_text(
        "/* stub atlas extra_alex6 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_alex6_t3x[]={0};\n"
        "static const unsigned int extra_alex6_t3x_size=1;\n")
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
        novo = f"FR_XA6_{i:02d}"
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

    troca('#include "extra_nuscas5_t3x.h" /* TRIPLO13_NUSCAS_2026_12_28 */',
          '#include "extra_nuscas5_t3x.h" /* TRIPLO13_NUSCAS_2026_12_28 */\n'
          '#include "extra_alex6_t3x.h" /* TRIPLO13_ALEX_2026_12_28 */')
    defs = [f"#define FR_XA6_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XN5_23 1489",
          "#define FR_XN5_23 1489\n"
          "/* TRIPLO13_ALEX_2026_12_28 frames extra 1490-1513 (a13_* Alex) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.392.0"',
          '#define VERSAO_JOGO "0.393.0" /* TRIPLO13_ALEX_2026_12_28: '
          'atlas novo extra_alex6 (24 poses a13_* do Alex '
          'preparacao/volta da movimentacao clips proprios declarados) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Alex 288->312; '
          'Jhonatan fora; local sem subir, nao pronto */ /* 0.392.0')
    troca("if(frame<0)frame=0;if(frame>1489)frame=1489; /* TRIPLO13_NUSCAS_2026_12_28 */",
          "if(frame<0)frame=0;if(frame>1513)frame=1513; /* TRIPLO13_ALEX_2026_12_28 */")
    m = re.search(r"static const short EXTRA_EQ\[1184\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 1208
    src = (src[:m.start()] + f"static const short EXTRA_EQ[1208]="
           f"{{{eq_total}}};" + src[m.end():])
    troca("frame<1418?11:frame<1442?0:frame<1466?1:2;",
          "frame<1418?11:frame<1442?0:frame<1466?1:frame<1490?2:5;")
    troca("frame<1466?extraBatuta7:extraNuscas5;",
          "frame<1466?extraBatuta7:frame<1490?extraNuscas5:extraAlex6;")
    troca("frame<1466?frame-1442:frame-1466;",
          "frame<1466?frame-1442:frame<1490?frame-1466:frame-1490;")
    troca("static C2D_SpriteSheet extraNuscas5; /* TRIPLO13_NUSCAS_2026_12_28 */",
          "static C2D_SpriteSheet extraNuscas5; /* TRIPLO13_NUSCAS_2026_12_28 */\n"
          "static C2D_SpriteSheet extraAlex6; /* TRIPLO13_ALEX_2026_12_28 */")
    troca(" /* TRIPLO13_NUSCAS_2026_12_28: n13_* do Nuscas so residente */\n"
          " if(quer&&atlasResidente[2]&&!extraNuscas5)\n"
          "  extraNuscas5=carregarAtlas(extra_nuscas5_t3x,\n"
          "   extra_nuscas5_t3x_size);\n"
          " else if(!quer&&extraNuscas5){\n"
          "  C2D_SpriteSheetFree(extraNuscas5);extraNuscas5=NULL;}",
          " /* TRIPLO13_NUSCAS_2026_12_28: n13_* do Nuscas so residente */\n"
          " if(quer&&atlasResidente[2]&&!extraNuscas5)\n"
          "  extraNuscas5=carregarAtlas(extra_nuscas5_t3x,\n"
          "   extra_nuscas5_t3x_size);\n"
          " else if(!quer&&extraNuscas5){\n"
          "  C2D_SpriteSheetFree(extraNuscas5);extraNuscas5=NULL;}\n"
          " /* TRIPLO13_ALEX_2026_12_28: a13_* do Alex so residente */\n"
          " if(quer&&atlasResidente[5]&&!extraAlex6)\n"
          "  extraAlex6=carregarAtlas(extra_alex6_t3x,\n"
          "   extra_alex6_t3x_size);\n"
          " else if(!quer&&extraAlex6){\n"
          "  C2D_SpriteSheetFree(extraAlex6);extraAlex6=NULL;}")
    troca(" if(quem==2&&extraNuscas5){C2D_SpriteSheetFree(extraNuscas5);extraNuscas5=NULL;} /* TRIPLO13_NUSCAS_2026_12_28 */",
          " if(quem==2&&extraNuscas5){C2D_SpriteSheetFree(extraNuscas5);extraNuscas5=NULL;} /* TRIPLO13_NUSCAS_2026_12_28 */\n"
          " if(quem==5&&extraAlex6){C2D_SpriteSheetFree(extraAlex6);extraAlex6=NULL;} /* TRIPLO13_ALEX_2026_12_28 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>1489)return; /* TRIPLO13_NUSCAS_2026_12_28 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>1513)return; /* TRIPLO13_ALEX_2026_12_28 */")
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
    print(f"3ds: 24 poses extra alex6, gfx.zip {len(entradas)} "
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
    if "TRIPLO13_ALEX_2026_12_28" in src and manifesto_p.exists():
        print("r36s: atlas extra alex6 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/alex/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 870, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[799\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 799, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 870 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 870, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XA13_" + pose[4:].upper()
        novos_tokens.append(token)
        m = re.search(r"(static const QuadroClip " + clip +
                      r"\[[^\]]+\]\s*=\s*\{)(.*?)(\};)", src, re.S)
        assert m, clip
        corpo = m.group(2)
        entradas = [(cm.group(1), True, cm.span()) for cm in
                    re.finditer(r"\{(POSE_[A-Z_0-9]+)\s*,", corpo)]
        # quadros com canvas-base alto p/ nao achatar a pose
        # (derrota/cair em quadro deitado 281x78, max estreito)
        override = {"a13_dash_frente_prep": 5}  # quadro 4 pinado DASH2_C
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
                          "pose_idx": 870 + i, "arquivo": arq,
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

    troca("#define NPOSE 870 /* TRIPLO13_NUSCAS_2026_12_28: +24 poses n13_* do Nuscas */",
          "#define NPOSE 894 /* TRIPLO13_ALEX_2026_12_28: "
          "+24 poses a13_* do Alex */")
    troca("POSE_XN13_GUARDA_PREP };",
          "POSE_XN13_GUARDA_PREP, /* TRIPLO13_ALEX_2026_12_28 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_n13_guarda_prep"\n};',
          '"extra_n13_guarda_prep",'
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
    troca("static const int BASE_B[799]={",
          "static const int BASE_B[823]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<870?BASE_B[pose-71]:pose; } /* TRIPLO13_NUSCAS_2026_12_28 */",
          "return pose>=71&&pose<894?BASE_B[pose-71]:pose; }"
          " /* TRIPLO13_ALEX_2026_12_28 */")
    troca("    case POSE_XN13_GUARDA_PREP: return !(ch==2||ch==9);",
          "    case POSE_XN13_GUARDA_PREP: return !(ch==2||ch==9);\n"
          "    /* TRIPLO13_ALEX_2026_12_28: POSE_XA13_* so no Alex */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==5||ch==9);")
    # pinos de contagem/teto acompanham NPOSE novo
    src = src.replace("#define TEX_MAX 1121 /* TRIPLO13_NUSCAS_2026_12_28: pior par 870+251=1121 */",
                      "#define TEX_MAX 1145 /* TRIPLO13_ALEX_2026_12_28: pior par 894+251=1145 */")
    src = src.replace("TEX_MAX!=1121", "TEX_MAX!=1145")
    src = src.replace("texTotal!=1121", "texTotal!=1145")
    src = src.replace("NPOSE+251!=1121", "NPOSE+251!=1145")
    src = src.replace("NCHAR*NPOSE!=9570", "NCHAR*NPOSE!=9834")
    src = src.replace("NPOSE!=870", "NPOSE!=894")
    src = src.replace("conta[0]!=870", "conta[0]!=894")
    src = src.replace("ultima!=869", "ultima!=893")
    src = src.replace("if(conta[0]!=894||conta[1]!=227||ultima!=893) ok=0; /* Alex 179+24 a11+24 a12 */", "if(conta[0]!=894||conta[1]!=251||ultima!=893) ok=0; /* Alex 179+24 a11+24 a12+24 a13 TRIPLO13_ALEX_2026_12_28 */")
    src = src.replace("870+251>TEX_MAX", "894+251>TEX_MAX")
    src = src.replace("proprias+golpes+799!=NPOSE", "proprias+golpes+823!=NPOSE")
    src = src.replace("for(p2=798;p2<NPOSE;p2++) /* TRIPLO13_NUSCAS_2026_12_28: cache enche teto 1121 */", "for(p2=822;p2<NPOSE;p2++) /* TRIPLO13_ALEX_2026_12_28: cache enche teto 1145 */")
    src = src.replace('"2.280.0"', '"2.281.0"')
    troca('#define VERSAO "2.281.0"',
          '#define VERSAO "2.281.0" /* TRIPLO13_ALEX_2026_12_28: '
          '24 poses a13_* do Alex viram POSE_XA13_* '
          'com PNG proprio alex, token trocado em clip proprio '
          '(declarados), Alex 288->312, '
          'ticks/transform intactos; Jhonatan fora; local '
          'sem subir, nao pronto */')
    main_p.write_text(src)
    man = {"data": "2026-12-28", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses extra alex6 do Alex")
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
