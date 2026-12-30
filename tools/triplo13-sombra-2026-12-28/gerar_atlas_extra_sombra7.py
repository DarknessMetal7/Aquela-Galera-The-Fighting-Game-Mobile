"""Atlas extra sombra7 -- triplo13 Sombra 2026-12-28 (local, sem subir).
24 so13_* em extra_sombra7 rgba5551 frames 1562-1585 FR_XS7, dono 6;
so par solo/selecao, fallback equivalente. R36S NPOSE 942->966
POSE_XSO13_* PNG proprio sombra. Clips genericos/vizinhos declarados. Ticks/caixas
intactos, nada apagado, copia de estilos sem duplicar. 69%/31%, Jhonatan fora."""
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
 ("so13_andar_prep", "CLIP_ENTRADA_Q", "CLIP_ANDAR_DARK"),
 ("so13_andar_volta", "CLIP_ENTRADA_Q", "CLIP_ANDAR_DARK"),
 ("so13_correr_prep", "CLIP_CORRER_Q", "CLIP_CORRER_DARK"),
 ("so13_correr_volta", "CLIP_ENTRADA_Q", "CLIP_CORRER_DARK"),
 ("so13_pular_prep", "CLIP_ENTRADA_Q", "CLIP_PULO_DARK"),
 ("so13_pouso_prep", "CLIP_ENTRADA_Q", "CLIP_POUSO"),
 ("so13_agachar_prep", "CLIP_ESQUIVA_Q", "CLIP_ESQUIVA_DARK"),
 ("so13_agachar_volta", "CLIP_ESQUIVA_Q", "CLIP_LEVANTAR"),
 ("so13_defender_prep", "CLIP_IDLE_Q", "CLIP_BLOQUEAR_DARK"),
 ("so13_defender_volta", "CLIP_IDLE_Q", "CLIP_IDLE_DARK"),
 ("so13_dash_frente_prep", "CLIP_DASH_TRAS_Q", "CLIP_CORRER_DARK"),
 ("so13_dash_tras_prep", "CLIP_DASH_TRAS_Q", "CLIP_ESQUIVA_DARK"),
 ("so13_apanhar_prep", "CLIP_APANHAR_Q", "CLIP_APANHAR_DARK"),
 ("so13_apanhar_volta", "CLIP_APANHAR_Q", "CLIP_APANHAR_DARK"),
 ("so13_cair_prep", "CLIP_CAIR_CHAO_Q", "CLIP_CAIR_CHAO"),
 ("so13_levantar_prep", "CLIP_CAIR_CHAO_Q", "CLIP_LEVANTAR"),
 ("so13_esquiva_prep", "CLIP_ESQUIVA_Q", "CLIP_ESQUIVA_DARK"),
 ("so13_esquiva_volta", "CLIP_ESQUIVA_Q", "CLIP_ESQUIVA_DARK"),
 ("so13_taunt_prep", "CLIP_TAUNT_Q", "CLIP_TAUNT_DARK"),
 ("so13_taunt_volta", "CLIP_TAUNT_Q", "CLIP_TAUNT_DARK"),
 ("so13_vitoria_prep", "CLIP_VITORIA_Q", "CLIP_VITORIA_DARK"),
 ("so13_vitoria_volta", "CLIP_VITORIA_Q", "CLIP_VITORIA_DARK"),
 ("so13_entrada_prep", "CLIP_ENTRADA_Q", "CLIP_ENTRADA_DARK"),
 ("so13_guarda_prep", "CLIP_TAUNT_Q", "CLIP_IDLE_DARK"),
]
FRAME0 = 1562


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
    if "TRIPLO13_SOMBRA_2026_12_28" in src and manifesto_p.exists():
        print("3ds: atlas extra sombra7 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    enum = valores_enum(src)
    registros = []
    # 1) PNGs + .t3s + stub
    idle = Image.open(gfx / "meio_sombra_10.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    molde = Image.new("RGBA", (128, 104), (0, 0, 0, 0))
    molde.putpixel((0, 103), (0, 0, 0, 255))
    linhas = ["--atlas -f rgba5551 -z auto"]
    for i, (pose, _c3, _cr) in enumerate(POSES):
        tela, fator = encaixar(MOB / "sombra/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_sombra7_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_sombra7.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_sombra7_t3x.h").write_text(
        "/* stub atlas extra_sombra7 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_sombra7_t3x[]={0};\n"
        "static const unsigned int extra_sombra7_t3x_size=1;\n")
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
        novo = f"FR_XS7_{i:02d}"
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

    troca('#include "extra_mushi5_t3x.h" /* TRIPLO13_MUSHI_2026_12_28 */',
          '#include "extra_mushi5_t3x.h" /* TRIPLO13_MUSHI_2026_12_28 */\n'
          '#include "extra_sombra7_t3x.h" /* TRIPLO13_SOMBRA_2026_12_28 */')
    defs = [f"#define FR_XS7_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XM5_23 1561",
          "#define FR_XM5_23 1561\n"
          "/* TRIPLO13_SOMBRA_2026_12_28 frames extra 1562-1585 (so13_* Sombra) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.395.0"',
          '#define VERSAO_JOGO "0.396.0" /* TRIPLO13_SOMBRA_2026_12_28: '
          'atlas novo extra_sombra7 (24 poses so13_* do Sombra '
          'preparacao/volta da movimentacao clips genericos/vizinhos declarados) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Sombra 288->312; '
          'Jhonatan fora; local sem subir, nao pronto */ /* 0.395.0')
    troca("if(frame<0)frame=0;if(frame>1561)frame=1561; /* TRIPLO13_MUSHI_2026_12_28 */",
          "if(frame<0)frame=0;if(frame>1585)frame=1585; /* TRIPLO13_SOMBRA_2026_12_28 */")
    m = re.search(r"static const short EXTRA_EQ\[1256\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 1280
    src = (src[:m.start()] + f"static const short EXTRA_EQ[1280]="
           f"{{{eq_total}}};" + src[m.end():])
    troca("frame<1418?11:frame<1442?0:frame<1466?1:frame<1490?2:frame<1514?5:frame<1538?3:4;",
          "frame<1418?11:frame<1442?0:frame<1466?1:frame<1490?2:frame<1514?5:frame<1538?3:frame<1562?4:6;")
    troca("frame<1466?extraBatuta7:frame<1490?extraNuscas5:frame<1514?extraAlex6:frame<1538?extraPiu6:extraMushi5;",
          "frame<1466?extraBatuta7:frame<1490?extraNuscas5:frame<1514?extraAlex6:frame<1538?extraPiu6:frame<1562?extraMushi5:extraSombra7;")
    troca("frame<1466?frame-1442:frame<1490?frame-1466:frame<1514?frame-1490:frame<1538?frame-1514:frame-1538;",
          "frame<1466?frame-1442:frame<1490?frame-1466:frame<1514?frame-1490:frame<1538?frame-1514:frame<1562?frame-1538:frame-1562;")
    troca("static C2D_SpriteSheet extraMushi5; /* TRIPLO13_MUSHI_2026_12_28 */",
          "static C2D_SpriteSheet extraMushi5; /* TRIPLO13_MUSHI_2026_12_28 */\n"
          "static C2D_SpriteSheet extraSombra7; /* TRIPLO13_SOMBRA_2026_12_28 */")
    troca(" /* TRIPLO13_MUSHI_2026_12_28: mu13_* do Mushi so residente */\n"
          " if(quer&&atlasResidente[4]&&!extraMushi5)\n"
          "  extraMushi5=carregarAtlas(extra_mushi5_t3x,\n"
          "   extra_mushi5_t3x_size);\n"
          " else if(!quer&&extraMushi5){\n"
          "  C2D_SpriteSheetFree(extraMushi5);extraMushi5=NULL;}",
          " /* TRIPLO13_MUSHI_2026_12_28: mu13_* do Mushi so residente */\n"
          " if(quer&&atlasResidente[4]&&!extraMushi5)\n"
          "  extraMushi5=carregarAtlas(extra_mushi5_t3x,\n"
          "   extra_mushi5_t3x_size);\n"
          " else if(!quer&&extraMushi5){\n"
          "  C2D_SpriteSheetFree(extraMushi5);extraMushi5=NULL;}\n"
          " /* TRIPLO13_SOMBRA_2026_12_28: so13_* do Sombra so residente */\n"
          " if(quer&&atlasResidente[6]&&!extraSombra7)\n"
          "  extraSombra7=carregarAtlas(extra_sombra7_t3x,\n"
          "   extra_sombra7_t3x_size);\n"
          " else if(!quer&&extraSombra7){\n"
          "  C2D_SpriteSheetFree(extraSombra7);extraSombra7=NULL;}")
    troca(" if(quem==4&&extraMushi5){C2D_SpriteSheetFree(extraMushi5);extraMushi5=NULL;} /* TRIPLO13_MUSHI_2026_12_28 */",
          " if(quem==4&&extraMushi5){C2D_SpriteSheetFree(extraMushi5);extraMushi5=NULL;} /* TRIPLO13_MUSHI_2026_12_28 */\n"
          " if(quem==6&&extraSombra7){C2D_SpriteSheetFree(extraSombra7);extraSombra7=NULL;} /* TRIPLO13_SOMBRA_2026_12_28 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>1561)return; /* TRIPLO13_MUSHI_2026_12_28 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>1585)return; /* TRIPLO13_SOMBRA_2026_12_28 */")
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
    print(f"3ds: 24 poses extra sombra7, gfx.zip {len(entradas)} "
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
    if "TRIPLO13_SOMBRA_2026_12_28" in src and manifesto_p.exists():
        print("r36s: atlas extra sombra7 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/sombra/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 942, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[871\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 871, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 942 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 942, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XSO13_" + pose[5:].upper()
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
        tela, fator = encaixar(MOB / "sombra/skin1" / f"{pose}.png",
                               molde, frac_ref)
        if tela.size != (bw, bh):
            tela = tela.resize((bw, bh), Image.LANCZOS)
        arq = "extra_" + pose + ".png"
        tela.save(destino / arq, optimize=True)
        registros.append({"pose": pose, "token": token,
                          "pose_idx": 942 + i, "arquivo": arq,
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

    troca("#define NPOSE 942 /* TRIPLO13_MUSHI_2026_12_28: +24 poses mu13_* do Mushi */",
          "#define NPOSE 966 /* TRIPLO13_SOMBRA_2026_12_28: "
          "+24 poses so13_* do Sombra */")
    troca("POSE_XMU13_GUARDA_PREP };",
          POSE_XMU13_GUARDA_PREP, /* TRIPLO13_SOMBRA_2026_12_28 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_mu13_guarda_prep"\n};',
          '"extra_mu13_guarda_prep",'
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
    troca("static const int BASE_B[871]={",
          "static const int BASE_B[895]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<942?BASE_B[pose-71]:pose; } /* TRIPLO13_MUSHI_2026_12_28 */",
          "return pose>=71&&pose<966?BASE_B[pose-71]:pose; }"
          " /* TRIPLO13_SOMBRA_2026_12_28 */")
    troca("    case POSE_XMU13_GUARDA_PREP: return !(ch==4||ch==9);",
          "    case POSE_XMU13_GUARDA_PREP: return !(ch==4||ch==9);\n"
          "    /* TRIPLO13_SOMBRA_2026_12_28: POSE_XSO13_* so no Sombra */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==11);")
    # pinos de contagem/teto acompanham NPOSE novo
    src = src.replace("#define TEX_MAX 1193 /* TRIPLO13_MUSHI_2026_12_28: pior par 942+251=1193 */",
                      "#define TEX_MAX 1217 /* TRIPLO13_SOMBRA_2026_12_28: pior par 966+251=1217 */")
    src = src.replace("TEX_MAX!=1193", "TEX_MAX!=1217")
    src = src.replace("texTotal!=1193", "texTotal!=1217")
    src = src.replace("NPOSE+251!=1193", "NPOSE+251!=1217")
    src = src.replace("NCHAR*NPOSE!=10362", "NCHAR*NPOSE!=10626")
    src = src.replace("NPOSE!=942", "NPOSE!=966")
    src = src.replace("conta[0]!=942", "conta[0]!=966")
    src = src.replace("ultima!=941", "ultima!=965")
    src = src.replace("if(conta[0]!=942||conta[1]!=251) ok=0; /* Mushi 179+24 mu11+24 mu12+24 mu13 TRIPLO13_MUSHI_2026_12_28 */", "if(conta[0]!=966||conta[1]!=251) ok=0; /* Sombra triplo13 TRIPLO13_SOMBRA_2026_12_28 */")
    src = src.replace("942+251>TEX_MAX", "966+251>TEX_MAX")
    src = src.replace("proprias+golpes+871!=NPOSE", "proprias+golpes+895!=NPOSE")
    src = src.replace("for(p2=870;p2<NPOSE;p2++) /* TRIPLO13_MUSHI_2026_12_28: cache enche teto 1193 */", "for(p2=894;p2<NPOSE;p2++) /* TRIPLO13_SOMBRA_2026_12_28: cache enche teto 1217 */")
    src = src.replace('"2.283.0"', '"2.284.0"')
    src = src.replace("tHit!=15", "tHit!=16 /* TRIPLO13_SOMBRA_2026_12_28 so13 apanhar +1 pose */")
    troca('#define VERSAO "2.284.0"',
          '#define VERSAO "2.284.0" /* TRIPLO13_SOMBRA_2026_12_28: '
          '24 poses so13_* do Sombra viram POSE_XSO13_* '
          'com PNG proprio sombra, token trocado em clip generico/vizinho '
          '(declarados), Sombra 288->312, '
          'ticks/transform intactos; Jhonatan fora; local '
          'sem subir, nao pronto */')
    main_p.write_text(src)
    man = {"data": "2026-12-28", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses extra sombra7 do Sombra")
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
