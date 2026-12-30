"""Atlas extra sombra8 -- triplo14 Sombra 2026-12-28 (local, sem subir).
24 so14_* em extra_sombra8 rgba5551 frames 1826-1849 FR_XS8, dono 6;
so par solo/selecao, fallback equivalente. R36S NPOSE 1206->1230
POSE_XSO14_* PNG proprio sombra. Clips genericos/vizinhos declarados
(golpe copia estilo). Ticks/caixas intactos, nada apagado, copia sem
duplicar. 70%/30%, Jhonatan fora."""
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
 ("so14_garra_prep", "CLIP_GARRA1_TICK_Q", "CLIP_GARRA_DARK1"),
 ("so14_garra_volta", "CLIP_GARRA1_TICK_Q", "CLIP_GARRA_DARK1"),
 ("so14_garra_baixa_prep", "CLIP_APANHAR_AGACHADO_Q", "CLIP_SOCO_BAIXO_DARK"),
 ("so14_garra_baixa_volta", "CLIP_APANHAR_AGACHADO_Q", "CLIP_SOCO_BAIXO_DARK"),
 ("so14_chute_prep", "CLIP_CHUTE_Q", "CLIP_CHUTE_DARK"),
 ("so14_chute_volta", "CLIP_CHUTE_Q", "CLIP_CHUTE_DARK"),
 ("so14_rasteira_prep", "CLIP_GARRA2_TICK_Q", "CLIP_CHUTE_BAIXO_DARK"),
 ("so14_rasteira_volta", "CLIP_GARRA2_TICK_Q", "CLIP_CHUTE_BAIXO_DARK"),
 ("so14_agarrao_prep", "CLIP_PASSO_TICK_Q", "CLIP_CD_DARK"),
 ("so14_agarrao_volta", "CLIP_PASSO_TICK_Q", "CLIP_CD_DARK"),
 ("so14_teleporte_prep", "CLIP_TELEPORTE_TICK_Q", "CLIP_ROLAMENTO_DARK"),
 ("so14_teleporte_volta", "CLIP_TELEPORTE_TICK_Q", "CLIP_ROLAMENTO_DARK"),
 ("so14_especial_prep", "CLIP_ESPECIAL_Q", "CLIP_SUPER_DARK"),
 ("so14_especial_volta", "CLIP_ESPECIAL_Q", "CLIP_SUPER_DARK"),
 ("so14_super_prep", "CLIP_SUPER_TICK_Q", "CLIP_SUPER_DARK_SEQ"),
 ("so14_super_volta", "CLIP_SUPER_TICK_Q", "CLIP_SUPER_DARK_SEQ"),
 ("so14_max_prep", "CLIP_TREVA_TICK_Q", "CLIP_MAX_DARK"),
 ("so14_max_volta", "CLIP_TREVA_TICK_Q", "CLIP_MAX_DARK"),
 ("so14_empurrao_prep", "CLIP_GARRA3_TICK_Q", "CLIP_CD_DARK"),
 ("so14_empurrao_volta", "CLIP_GARRA3_TICK_Q", "CLIP_CD_DARK"),
 ("so14_aereo_prep", "CLIP_APANHAR_AEREO_Q", "CLIP_REC_AEREA_DARK"),
 ("so14_aereo_volta", "CLIP_APANHAR_AEREO_Q", "CLIP_REC_AEREA_DARK"),
 ("so14_recuo_prep", "CLIP_DASH_TRAS_Q", "CLIP_DASH_TRAS_DARK"),
 ("so14_recuo_volta", "CLIP_DASH_TRAS_Q", "CLIP_DASH_TRAS_DARK"),
]
FRAME0 = 1826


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
    if "TRIPLO14_SOMBRA_2026_12_28" in src and manifesto_p.exists():
        print("3ds: atlas extra sombra8 ja aplicado (idempotente)")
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
        tela, fator = encaixar(MOB / "sombra/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_sombra8_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_sombra8.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_sombra8_t3x.h").write_text(
        "/* stub atlas extra_sombra8 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_sombra8_t3x[]={0};\n"
        "static const unsigned int extra_sombra8_t3x_size=1;\n")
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
        novo = f"FR_XS8_{i:02d}"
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

    troca('#include "extra_mushi6_t3x.h" /* TRIPLO14_MUSHI_2026_12_28 */',
          '#include "extra_mushi6_t3x.h" /* TRIPLO14_MUSHI_2026_12_28 */\n'
          '#include "extra_sombra8_t3x.h" /* TRIPLO14_SOMBRA_2026_12_28 */')
    defs = [f"#define FR_XS8_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XM6_23 1825",
          "#define FR_XM6_23 1825\n"
          "/* TRIPLO14_SOMBRA_2026_12_28 frames extra 1826-1849 (so14_* Sombra) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.406.0"',
          '#define VERSAO_JOGO "0.407.0" /* TRIPLO14_SOMBRA_2026_12_28: '
          'atlas novo extra_sombra8 (24 poses so14_* do Sombra '
          'preparacao/volta dos golpes clips genericos/vizinhos declarados) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Sombra 312->336; '
          'Jhonatan fora; local sem subir, nao pronto */ /* 0.406.0')
    troca("if(frame<0)frame=0;if(frame>1825)frame=1825; /* TRIPLO14_MUSHI_2026_12_28 */",
          "if(frame<0)frame=0;if(frame>1849)frame=1849; /* TRIPLO14_SOMBRA_2026_12_28 */")
    m = re.search(r"static const short EXTRA_EQ\[1520\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 1544
    src = (src[:m.start()] + f"static const short EXTRA_EQ[1544]="
           f"{{{eq_total}}};" + src[m.end():])
    troca("frame<1418?11:frame<1442?0:frame<1466?1:frame<1490?2:frame<1514?5:frame<1538?3:frame<1562?4:frame<1586?6:frame<1610?9:frame<1634?10:frame<1658?7:frame<1682?11:frame<1706?0:frame<1730?1:frame<1754?2:frame<1778?5:frame<1802?3:4;",
          "frame<1418?11:frame<1442?0:frame<1466?1:frame<1490?2:frame<1514?5:frame<1538?3:frame<1562?4:frame<1586?6:frame<1610?9:frame<1634?10:frame<1658?7:frame<1682?11:frame<1706?0:frame<1730?1:frame<1754?2:frame<1778?5:frame<1802?3:frame<1826?4:6;")
    troca("frame<1418?extraPv4:frame<1442?extraDarkness7:frame<1466?extraBatuta7:frame<1490?extraNuscas5:frame<1514?extraAlex6:frame<1538?extraPiu6:frame<1562?extraMushi5:frame<1586?extraSombra7:frame<1610?extraRafael5:frame<1634?extraGil5:frame<1658?extraJao6:frame<1682?extraPv5:frame<1706?extraDarkness8:frame<1730?extraBatuta8:frame<1754?extraNuscas6:frame<1778?extraAlex7:frame<1802?extraPiu7:extraMushi6;",
          "frame<1418?extraPv4:frame<1442?extraDarkness7:frame<1466?extraBatuta7:frame<1490?extraNuscas5:frame<1514?extraAlex6:frame<1538?extraPiu6:frame<1562?extraMushi5:frame<1586?extraSombra7:frame<1610?extraRafael5:frame<1634?extraGil5:frame<1658?extraJao6:frame<1682?extraPv5:frame<1706?extraDarkness8:frame<1730?extraBatuta8:frame<1754?extraNuscas6:frame<1778?extraAlex7:frame<1802?extraPiu7:frame<1826?extraMushi6:extraSombra8;")
    troca("frame<1418?frame-1394:frame<1442?frame-1418:frame<1466?frame-1442:frame<1490?frame-1466:frame<1514?frame-1490:frame<1538?frame-1514:frame<1562?frame-1538:frame<1586?frame-1562:frame<1610?frame-1586:frame<1634?frame-1610:frame<1658?frame-1634:frame<1682?frame-1658:frame<1706?frame-1682:frame<1730?frame-1706:frame<1754?frame-1730:frame<1778?frame-1754:frame<1802?frame-1778:frame-1802;",
          "frame<1418?frame-1394:frame<1442?frame-1418:frame<1466?frame-1442:frame<1490?frame-1466:frame<1514?frame-1490:frame<1538?frame-1514:frame<1562?frame-1538:frame<1586?frame-1562:frame<1610?frame-1586:frame<1634?frame-1610:frame<1658?frame-1634:frame<1682?frame-1658:frame<1706?frame-1682:frame<1730?frame-1706:frame<1754?frame-1730:frame<1778?frame-1754:frame<1802?frame-1778:frame<1826?frame-1802:frame-1826;")
    troca("static C2D_SpriteSheet extraMushi6; /* TRIPLO14_MUSHI_2026_12_28 */",
          "static C2D_SpriteSheet extraMushi6; /* TRIPLO14_MUSHI_2026_12_28 */\n"
          "static C2D_SpriteSheet extraSombra8; /* TRIPLO14_SOMBRA_2026_12_28 */")
    troca(" /* TRIPLO14_MUSHI_2026_12_28: mu14_* do Mushi so residente */\n"
          " if(quer&&atlasResidente[4]&&!extraMushi6)\n"
          "  extraMushi6=carregarAtlas(extra_mushi6_t3x,\n"
          "   extra_mushi6_t3x_size);\n"
          " else if(!quer&&extraMushi6){\n"
          "  C2D_SpriteSheetFree(extraMushi6);extraMushi6=NULL;}",
          " /* TRIPLO14_MUSHI_2026_12_28: mu14_* do Mushi so residente */\n"
          " if(quer&&atlasResidente[4]&&!extraMushi6)\n"
          "  extraMushi6=carregarAtlas(extra_mushi6_t3x,\n"
          "   extra_mushi6_t3x_size);\n"
          " else if(!quer&&extraMushi6){\n"
          "  C2D_SpriteSheetFree(extraMushi6);extraMushi6=NULL;}\n"
          " /* TRIPLO14_SOMBRA_2026_12_28: so14_* do Sombra so residente */\n"
          " if(quer&&atlasResidente[6]&&!extraSombra8)\n"
          "  extraSombra8=carregarAtlas(extra_sombra8_t3x,\n"
          "   extra_sombra8_t3x_size);\n"
          " else if(!quer&&extraSombra8){\n"
          "  C2D_SpriteSheetFree(extraSombra8);extraSombra8=NULL;}")
    troca(" if(quem==4&&extraMushi6){C2D_SpriteSheetFree(extraMushi6);extraMushi6=NULL;} /* TRIPLO14_MUSHI_2026_12_28 */",
          " if(quem==4&&extraMushi6){C2D_SpriteSheetFree(extraMushi6);extraMushi6=NULL;} /* TRIPLO14_MUSHI_2026_12_28 */\n"
          " if(quem==6&&extraSombra8){C2D_SpriteSheetFree(extraSombra8);extraSombra8=NULL;} /* TRIPLO14_SOMBRA_2026_12_28 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>1825)return; /* TRIPLO14_MUSHI_2026_12_28 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>1849)return; /* TRIPLO14_SOMBRA_2026_12_28 */")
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
    print(f"3ds: 24 poses extra sombra8, gfx.zip {len(entradas)} "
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
    if "TRIPLO14_SOMBRA_2026_12_28" in src and manifesto_p.exists():
        print("r36s: POSE_XSO14 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/sombra/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 1206, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[1135\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 1135, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 1206 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 1206, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XSO14_" + pose[5:].upper()
        novos_tokens.append(token)
        m = re.search(r"(static const QuadroClip " + clip +
                      r"\[[^\]]+\]\s*=\s*\{)(.*?)(\};)", src, re.S)
        assert m, clip
        corpo = m.group(2)
        entradas = [(cm.group(1), True, cm.span()) for cm in
                    re.finditer(r"\{(POSE_[A-Z_0-9]+)\s*,", corpo)]
        # quadros com canvas-base alto p/ nao achatar a pose
        # (derrota/cair em quadro deitado 281x78, max estreito)
        override = {}  # quadros 4/6 dash: pino quadros Alex atualizado p/ XA14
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
                          "pose_idx": 1206 + i, "arquivo": arq,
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

    troca("#define NPOSE 1206 /* TRIPLO14_MUSHI_2026_12_28: +24 poses mu14_* do Mushi */",
          "#define NPOSE 1230 /* TRIPLO14_SOMBRA_2026_12_28: "
          "+24 poses so14_* do Sombra */")
    troca("POSE_XMU14_RECUO_VOLTA };",
          "POSE_XMU14_RECUO_VOLTA, /* TRIPLO14_SOMBRA_2026_12_28 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_mu14_recuo_volta"\n};',
          '"extra_mu14_recuo_volta",'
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
    troca("static const int BASE_B[1135]={",
          "static const int BASE_B[1159]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<1206?BASE_B[pose-71]:pose; } /* TRIPLO14_BATUTA_2026_12_28 */",
          "return pose>=71&&pose<1230?BASE_B[pose-71]:pose; }"
          " /* TRIPLO14_BATUTA_2026_12_28 */")
    troca("    case POSE_XMU14_RECUO_VOLTA: return !(ch==4||ch==9);",
          "    case POSE_XMU14_RECUO_VOLTA: return !(ch==4||ch==9);\n"
          "    /* TRIPLO14_SOMBRA_2026_12_28: POSE_XSO14_* so no Sombra */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==11);")
    src = src.replace("#define TEX_MAX 1481 /* TRIPLO14_MUSHI_2026_12_28: pior par 1206+275=1481 */",
                      "#define TEX_MAX 1505 /* TRIPLO14_SOMBRA_2026_12_28: pior par 1230+275=1505 */")
    src = src.replace("TEX_MAX!=1481", "TEX_MAX!=1505")
    src = src.replace("texTotal!=1481", "texTotal!=1505")
    src = src.replace("NPOSE+275!=1481", "NPOSE+275!=1505")
    src = src.replace("NCHAR*NPOSE!=13266", "NCHAR*NPOSE!=13530")
    src = src.replace("NPOSE!=1206", "NPOSE!=1230")
    src = src.replace("conta[0]!=1206", "conta[0]!=1230")
    src = src.replace("ultima!=1205", "ultima!=1229")
    src = src.replace("if(conta[0]!=1230||conta[1]!=275) ok=0; /* Mushi 179+24 mu11+24 mu12+24 mu13+24 mu14 TRIPLO14_MUSHI_2026_12_28 */", "if(conta[0]!=1230||conta[1]!=275) ok=0; /* Mushi 179+24 mu11+24 mu12+24 mu13+24 mu14 TRIPLO14_SOMBRA_2026_12_28 */")
    src = src.replace("if(conta[0]!=1230||conta[1]!=275||ultima!=1229) ok=0; /* Alex 179+24 a11+24 a12+24 a13+24 a14 TRIPLO14_ALEX_2026_12_28 */", "if(conta[0]!=1230||conta[1]!=275||ultima!=1229) ok=0; /* Alex 179+24 a11+24 a12+24 a13+24 a14 TRIPLO14_ALEX_2026_12_28 */")
    src = src.replace("if(conta[0]!=1230||conta[1]!=275) ok=0; /* Alex triplo14 TRIPLO14_ALEX_2026_12_28 */", "if(conta[0]!=1230||conta[1]!=275) ok=0; /* Alex triplo14 TRIPLO14_ALEX_2026_12_28 */")
    src = src.replace("1206+275>TEX_MAX", "1230+275>TEX_MAX")
    src = src.replace("proprias+golpes+1135!=NPOSE", "proprias+golpes+1159!=NPOSE")
    src = src.replace("for(p2=1110;p2<NPOSE;p2++) /* TRIPLO14_MUSHI_2026_12_28: cache enche teto 1481 */", "for(p2=1134;p2<NPOSE;p2++) /* TRIPLO14_SOMBRA_2026_12_28: cache enche teto 1505 */")
    src = src.replace('"2.294.0"', '"2.295.0"')
    src = src.replace("spriteTex(0,999,", "spriteTex(0,9999,") # NPOSE passou de 999
    src = src.replace("poseAnt=999;", "poseAnt=9999;")
    # teste distintos conta poses extra (vistas 186->2048)
    src = src.replace("int vistas[186]={0},d=0;","int vistas[2048]={0},d=0; /* TRIPLO14_DARKNESS_2026_12_28 conta poses extra */",1)
    src = src.replace("int vistas[186]={0},d=0,ant=-1","int vistas[2048]={0},d=0,ant=-1")
    src = src.replace("ps<186&&!vistas[ps]","ps<2048&&!vistas[ps]")
    src = src.replace("tHit!=18 /* TRIPLO13_PV_2026_12_28 j13 apanhar +1 pose */", "tHit!=18 /* TRIPLO13_PV_2026_12_28 j13 apanhar +1 pose */")
    troca('#define VERSAO "2.295.0"',
          '#define VERSAO "2.295.0" /* TRIPLO14_SOMBRA_2026_12_28: '
          '24 poses so14_* do Sombra viram POSE_XSO14_* '
          'com PNG proprio sombra, token trocado em clip generico/vizinho '
          '(declarados), Sombra 312->336, '
          'ticks/transform intactos; Jhonatan fora; local '
          'sem subir, nao pronto */')
    main_p.write_text(src)
    man = {"data": "2026-12-28", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses POSE_XSO14 do Sombra")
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
