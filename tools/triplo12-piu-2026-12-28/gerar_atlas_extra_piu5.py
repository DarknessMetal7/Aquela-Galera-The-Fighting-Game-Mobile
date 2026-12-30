"""Atlas extra piu5 -- triplo12 Piu 2026-12-28 (local, sem subir).
24 p12_* em extra_piu5 rgba5551 frames 1250-1273 FR_XP5, dono 3;
so par solo/selecao, fallback equivalente. R36S NPOSE 630->654
POSE_XP12_* PNG proprio piu. Clips vizinhos declarados. Ticks/caixas
intactos, nada apagado, Sombra sem duplicar. 68%/32%, Jhonatan fora."""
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
 ("p12_soco_prep", "CLIP_PIU_SOCO_TICK_Q", "CLIP_SOCO_PIU"),
 ("p12_soco_volta", "CLIP_PIU_SOCO_TICK_Q", "CLIP_SOCO_PIU"),
 ("p12_soco_baixo_prep", "CLIP_PIU_AGACHAR_TICK_Q", "CLIP_SOCO_BAIXO_PIU"),
 ("p12_soco_baixo_volta", "CLIP_PIU_AGACHAR_TICK_Q", "CLIP_SOCO_BAIXO_PIU"),
 ("p12_rodado_prep", "CLIP_PIU_CHUTE_TICK_Q", "CLIP_CHUTE_PIU"),
 ("p12_rodado_volta", "CLIP_PIU_CHUTE_TICK_Q", "CLIP_CHUTE_PIU"),
 ("p12_rasteira_prep", "CLIP_PIU_CHUTE_TICK_Q", "CLIP_CHUTE_BAIXO_PIU"),
 ("p12_rasteira_volta", "CLIP_PIU_CHUTE_TICK_Q", "CLIP_CHUTE_BAIXO_PIU"),
 ("p12_agarrao_prep", "CLIP_PIU_NOTA_TICK_Q", "CLIP_CD_PIU"),
 ("p12_agarrao_volta", "CLIP_PIU_NOTA_TICK_Q", "CLIP_CD_PIU"),
 ("p12_esforco_prep", "CLIP_PIU_PANDEIRO_TICK_Q", "CLIP_SOCO_PIU"),
 ("p12_esforco_volta", "CLIP_PIU_PANDEIRO_TICK_Q", "CLIP_SOCO_PIU"),
 ("p12_rodado_curto_prep", "CLIP_PIU_RIMA_TICK_Q", "CLIP_CHUTE_PIU"),
 ("p12_rodado_curto_volta", "CLIP_PIU_RIMA_TICK_Q", "CLIP_CHUTE_PIU"),
 ("p12_rodado_forte_prep", "CLIP_PIU_TROMPETE_TICK_Q", "CLIP_CHUTE_PIU"),
 ("p12_rodado_forte_volta", "CLIP_PIU_TROMPETE_TICK_Q", "CLIP_CHUTE_PIU"),
 ("p12_max_prep", "CLIP_PIU_MAX_TICK_Q", "CLIP_MAX_PIU"),
 ("p12_max_volta", "CLIP_PIU_MAX_TICK_Q", "CLIP_MAX_PIU"),
 ("p12_empurrao_prep", "CLIP_PIU_NOTA_TICK_Q", "CLIP_CD_PIU"),
 ("p12_empurrao_volta", "CLIP_PIU_NOTA_TICK_Q", "CLIP_CD_PIU"),
 ("p12_aereo_prep", "CLIP_PIU_PULAR_TICK_Q", "CLIP_PULO_PIU"),
 ("p12_aereo_volta", "CLIP_PIU_PULAR_TICK_Q", "CLIP_PULO_PIU"),
 ("p12_recuo_prep", "CLIP_PIU_DASH_TRAS_TICK_Q", "CLIP_FREIO_PIU"),
 ("p12_recuo_volta", "CLIP_PIU_DASH_TRAS_TICK_Q", "CLIP_FREIO_PIU"),
]
FRAME0 = 1250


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
    if "TRIPLO12_PIU_2026_12_28" in src and manifesto_p.exists():
        print("3ds: atlas extra piu5 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    enum = valores_enum(src)
    registros = []
    # 1) PNGs + .t3s + stub
    idle = Image.open(gfx / "piu_var43.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    molde = Image.new("RGBA", (128, 104), (0, 0, 0, 0))
    molde.putpixel((0, 103), (0, 0, 0, 255))
    linhas = ["--atlas -f rgba5551 -z auto"]
    for i, (pose, _c3, _cr) in enumerate(POSES):
        tela, fator = encaixar(MOB / "piu/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_piu5_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_piu5.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_piu5_t3x.h").write_text(
        "/* stub atlas extra_piu5 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_piu5_t3x[]={0};\n"
        "static const unsigned int extra_piu5_t3x_size=1;\n")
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
        novo = f"FR_XP5_{i:02d}"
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

    troca('#include "extra_alex5_t3x.h" /* TRIPLO12_ALEX_2026_12_28 */',
          '#include "extra_alex5_t3x.h" /* TRIPLO12_ALEX_2026_12_28 */\n'
          '#include "extra_piu5_t3x.h" /* TRIPLO12_PIU_2026_12_28 */')
    defs = [f"#define FR_XP5_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XA5_23 1249",
          "#define FR_XA5_23 1249\n"
          "/* TRIPLO12_PIU_2026_12_28 frames extra 1250-1273 (p12_* Piu) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.382.0"',
          '#define VERSAO_JOGO "0.383.0" /* TRIPLO12_PIU_2026_12_28: '
          'atlas novo extra_piu5 (24 poses p12_* do Piu '
          'preparacao/volta dos golpes, clips vizinhos declarados) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Piu 264->288; '
          'Jhonatan fora; local sem subir, nao pronto */ /* 0.382.0')
    troca("if(frame<0)frame=0;if(frame>1249)frame=1249; /* TRIPLO12_ALEX_2026_12_28 */",
          "if(frame<0)frame=0;if(frame>1273)frame=1273; /* TRIPLO12_PIU_2026_12_28 */")
    m = re.search(r"static const short EXTRA_EQ\[944\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 968
    src = (src[:m.start()] + f"static const short EXTRA_EQ[968]="
           f"{{{eq_total}}};" + src[m.end():])
    troca("frame<962?2:frame<986?5:frame<1010?3:frame<1034?4:frame<1058?6:frame<1082?9:frame<1106?10:frame<1130?7:frame<1154?11:frame<1178?0:frame<1202?1:frame<1226?2:5;",
          "frame<962?2:frame<986?5:frame<1010?3:frame<1034?4:frame<1058?6:frame<1082?9:frame<1106?10:frame<1130?7:frame<1154?11:frame<1178?0:frame<1202?1:frame<1226?2:frame<1250?5:3;")
    troca("frame<962?extraNuscas3:frame<986?extraAlex4:frame<1010?extraPiu4:frame<1034?extraMushi3:frame<1058?extraSombra5:frame<1082?extraRafael3:frame<1106?extraGil3:frame<1130?extraJao4:frame<1154?extraPv3:frame<1178?extraDarkness6:frame<1202?extraBatuta6:frame<1226?extraNuscas4:extraAlex5;",
          "frame<962?extraNuscas3:frame<986?extraAlex4:frame<1010?extraPiu4:frame<1034?extraMushi3:frame<1058?extraSombra5:frame<1082?extraRafael3:frame<1106?extraGil3:frame<1130?extraJao4:frame<1154?extraPv3:frame<1178?extraDarkness6:frame<1202?extraBatuta6:frame<1226?extraNuscas4:frame<1250?extraAlex5:extraPiu5;")
    troca("frame<962?frame-938:frame<986?frame-962:frame<1010?frame-986:frame<1034?frame-1010:frame<1058?frame-1034:frame<1082?frame-1058:frame<1106?frame-1082:frame<1130?frame-1106:frame<1154?frame-1130:frame<1178?frame-1154:frame<1202?frame-1178:frame<1226?frame-1202:frame-1226;",
          "frame<962?frame-938:frame<986?frame-962:frame<1010?frame-986:frame<1034?frame-1010:frame<1058?frame-1034:frame<1082?frame-1058:frame<1106?frame-1082:frame<1130?frame-1106:frame<1154?frame-1130:frame<1178?frame-1154:frame<1202?frame-1178:frame<1226?frame-1202:frame<1250?frame-1226:frame-1250;")
    troca("static C2D_SpriteSheet extraAlex5; /* TRIPLO12_ALEX_2026_12_28 */",
          "static C2D_SpriteSheet extraAlex5; /* TRIPLO12_ALEX_2026_12_28 */\n"
          "static C2D_SpriteSheet extraPiu5; /* TRIPLO12_PIU_2026_12_28 */")
    troca(" /* TRIPLO12_DARKNESS_2026_12_27: dk12_* do Darkness so residente */\n"
          " if(quer&&atlasResidente[0]&&!extraDarkness6)\n"
          "  extraDarkness6=carregarAtlas(extra_darkness6_t3x,\n"
          "   extra_darkness6_t3x_size);\n"
          " else if(!quer&&extraDarkness6){\n"
          "  C2D_SpriteSheetFree(extraDarkness6);extraDarkness6=NULL;}",
          " /* TRIPLO12_DARKNESS_2026_12_27: dk12_* do Darkness so residente */\n"
          " if(quer&&atlasResidente[0]&&!extraDarkness6)\n"
          "  extraDarkness6=carregarAtlas(extra_darkness6_t3x,\n"
          "   extra_darkness6_t3x_size);\n"
          " else if(!quer&&extraDarkness6){\n"
          "  C2D_SpriteSheetFree(extraDarkness6);extraDarkness6=NULL;}\n"
          " /* TRIPLO12_PIU_2026_12_28: p12_* do Piu so residente */\n"
          " if(quer&&atlasResidente[3]&&!extraPiu5)\n"
          "  extraPiu5=carregarAtlas(extra_piu5_t3x,\n"
          "   extra_piu5_t3x_size);\n"
          " else if(!quer&&extraPiu5){\n"
          "  C2D_SpriteSheetFree(extraPiu5);extraPiu5=NULL;}")
    troca(" if(quem==5&&extraAlex5){C2D_SpriteSheetFree(extraAlex5);extraAlex5=NULL;} /* TRIPLO12_ALEX_2026_12_28 */",
          " if(quem==5&&extraAlex5){C2D_SpriteSheetFree(extraAlex5);extraAlex5=NULL;} /* TRIPLO12_ALEX_2026_12_28 */\n"
          " if(quem==3&&extraPiu5){C2D_SpriteSheetFree(extraPiu5);extraPiu5=NULL;} /* TRIPLO12_PIU_2026_12_28 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>1249)return; /* TRIPLO12_ALEX_2026_12_28 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>1273)return; /* TRIPLO12_PIU_2026_12_28 */")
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
    print(f"3ds: 24 poses extra piu5, gfx.zip {len(entradas)} "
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
    if "TRIPLO12_PIU_2026_12_28" in src and manifesto_p.exists():
        print("r36s: atlas extra piu5 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/piu/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 630, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[559\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 559, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 630 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 630, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XP12_" + pose[4:].upper()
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
        tela, fator = encaixar(MOB / "piu/skin1" / f"{pose}.png",
                               molde, frac_ref)
        if tela.size != (bw, bh):
            tela = tela.resize((bw, bh), Image.LANCZOS)
        arq = "extra_" + pose + ".png"
        tela.save(destino / arq, optimize=True)
        registros.append({"pose": pose, "token": token,
                          "pose_idx": 630 + i, "arquivo": arq,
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

    troca("#define NPOSE 630 /* TRIPLO12_ALEX_2026_12_28: +24 poses a12_* do Alex */",
          "#define NPOSE 654 /* TRIPLO12_PIU_2026_12_28: "
          "+24 poses p12_* do Piu */")
    troca("POSE_XA12_RECUO_VOLTA };",
          POSE_XA12_RECUO_VOLTA, /* TRIPLO12_PIU_2026_12_28 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_a12_recuo_volta"\n};',
          '"extra_a12_recuo_volta",'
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
    troca("static const int BASE_B[559]={",
          "static const int BASE_B[583]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<630?BASE_B[pose-71]:pose; } /* TRIPLO12_ALEX_2026_12_28 */",
          "return pose>=71&&pose<654?BASE_B[pose-71]:pose; }"
          " /* TRIPLO12_PIU_2026_12_28 */")
    troca("    case POSE_XA12_RECUO_VOLTA: return !(ch==5||ch==9);",
          "    case POSE_XA12_RECUO_VOLTA: return !(ch==5||ch==9);\n"
          "    /* TRIPLO12_PIU_2026_12_28: POSE_XP12_* so no Piu */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==3||ch==9);")
    # pinos de contagem/teto acompanham NPOSE novo
    src = src.replace("#define TEX_MAX 857 /* TRIPLO12_ALEX_2026_12_28: pior par 630+227=857 */",
                      "#define TEX_MAX 881 /* TRIPLO12_PIU_2026_12_28: pior par 654+227=881 */")
    src = src.replace("TEX_MAX!=857", "TEX_MAX!=881")
    src = src.replace("texTotal!=857", "texTotal!=881")
    src = src.replace("NPOSE+227!=857", "NPOSE+227!=881")
    src = src.replace("NPOSE+203!=TEX_MAX", "NPOSE+227!=TEX_MAX")
    src = src.replace("p2<(c2?203:NPOSE)", "p2<(c2?227:NPOSE)")
    src = src.replace("NCHAR*NPOSE!=6930", "NCHAR*NPOSE!=7194")
    src = src.replace("NPOSE!=630", "NPOSE!=654")
    src = src.replace("conta[0]!=630", "conta[0]!=654")
    src = src.replace("ultima!=629", "ultima!=653")
    src = src.replace("conta[1]!=227||ultima!=653", "conta[1]!=227||ultima!=653")
    src = src.replace("630+227>TEX_MAX", "654+227>TEX_MAX")
    src = src.replace("proprias+golpes+559!=NPOSE", "proprias+golpes+583!=NPOSE")
    src = src.replace("for(p2=582;p2<NPOSE;p2++)", "for(p2=606;p2<NPOSE;p2++)")
    src = src.replace('"2.270.0"', '"2.271.0"')  # 155 pinos de versao nos testes internos
    troca('#define VERSAO "2.271.0"',
          '#define VERSAO "2.271.0" /* TRIPLO12_PIU_2026_12_28: '
          '24 poses p12_* do Piu viram POSE_XP12_* '
          'com PNG proprio piu, token trocado em clip vizinho '
          '(declarados), Piu 264->288, '
          'ticks/transform intactos; Jhonatan fora; local '
          'sem subir, nao pronto */')
    main_p.write_text(src)
    man = {"data": "2026-12-28", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses extra piu5 do Piu")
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
