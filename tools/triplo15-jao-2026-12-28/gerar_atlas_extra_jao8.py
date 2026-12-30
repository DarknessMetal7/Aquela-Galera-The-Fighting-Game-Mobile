"""Atlas extra jao8 -- triplo15 Jao 2026-12-28 (local, sem subir).
24 j15_* em extra_jao8 rgba5551 frames 2162-2185 FR_XJ8, dono 7;
so par solo/selecao, fallback equivalente. R36S NPOSE 1542->1566
POSE_XJ15_* PNG proprio joao-sequela. Clips proprios/genericos/vizinhos declarados. Ticks/caixas intactos, nada apagado, copia sem
duplicar. 71%/29%, Jhonatan fora."""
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
 ("j15_tonto_prep", "CLIP_JAO_APANHAR_TICK_Q", "CLIP_TONTO_JAO"),
 ("j15_tonto_volta", "CLIP_JAO_APANHAR_TICK_Q", "CLIP_TONTO_JAO"),
 ("j15_esquiva_prep", "CLIP_JAO_ESQUIVA_TICK_Q", "CLIP_ROLAMENTO"), # ROLAMENTO_DARK esgotado, generico declarado
 ("j15_esquiva_volta", "CLIP_JAO_ESQUIVA_TICK_Q", "CLIP_ROLAMENTO"),
 ("j15_cair_prep", "CLIP_JAO_CAIR_TICK_Q", "CLIP_CAIR_AR_DARK"),
 ("j15_cair_volta", "CLIP_JAO_CAIR_CHAO_TICK_Q", "CLIP_CAIR_CHAO"),
 ("j15_vitoria_prep", "CLIP_CENA_HISTORIA_JAO", "CLIP_VITORIA_JAO"),
 ("j15_vitoria_volta", "CLIP_CENA_HISTORIA_JAO", "CLIP_VITORIA_JAO"),
 ("j15_rolamento_prep", "CLIP_JAO_ROLAMENTO_TICK_Q", "CLIP_CAIR_CHAO"), # ROLAMENTO_DARK/ROLAMENTO esgotados, vizinho declarado
 ("j15_rolamento_volta", "CLIP_JAO_ROLAMENTO_TICK_Q", "CLIP_CAIR_CHAO"),
 ("j15_levantar_prep", "CLIP_JAO_LEVANTAR_TICK_Q", "CLIP_LEVANTAR_DARK"),
 ("j15_levantar_volta", "CLIP_JAO_LEVANTAR_TICK_Q", "CLIP_LEVANTAR_DARK"),
 ("j15_max_prep", "CLIP_CENA_HISTORIA_JAO", "CLIP_DERROTA_DARK"), # MAX_DARK esgotado, vizinho declarado
 ("j15_max_volta", "CLIP_CENA_HISTORIA_JAO", "CLIP_DERROTA_DARK"), # MAX_DARK esgotado, vizinho declarado (ANDAR_DARK quebrava ciclo andar)
 ("j15_andar_prep", "CLIP_JAO_ANDAR_TICK_Q", "CLIP_DERROTA_DARK"), # ANDAR_DARK quebrava ciclo/clips darkness, vizinho declarado
 ("j15_andar_volta", "CLIP_JAO_ANDAR_TICK_Q", "CLIP_DERROTA_DARK"), # ANDAR_DARK POSE_ANDAR2 quebrava ciclo de andar, vizinho declarado
 ("j15_apanhar_aereo_prep", "CLIP_JAO_APANH_AR_TICK_Q", "CLIP_APANHAR_AEREO_DARK"),
 ("j15_apanhar_aereo_volta", "CLIP_JAO_APANH_AR_TICK_Q", "CLIP_APANHAR_AEREO_DARK"),
 ("j15_rec_aerea_prep", "CLIP_JAO_APANH_AR_TICK_Q", "CLIP_APANHAR_AEREO_DARK"),
 ("j15_rec_aerea_volta", "CLIP_JAO_APANH_AR_TICK_Q", "CLIP_APANHAR_AEREO_DARK"),
 ("j15_derrota_prep", "CLIP_JAO_CAIR_KO_TICK_Q", "CLIP_DERROTA_DARK"),
 ("j15_derrota_volta", "CLIP_JAO_CAIR_KO_TICK_Q", "CLIP_DERROTA_DARK"),
 ("j15_bloquear_prep", "CLIP_JAO_BLOQUEAR_TICK_Q", "CLIP_BLOQUEAR_DARK"),
 ("j15_bloquear_volta", "CLIP_JAO_BLOQUEAR_TICK_Q", "CLIP_BLOQUEAR_DARK"),
]
FRAME0 = 2162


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
    if "TRIPLO15_JAO_2026_12_28" in src and manifesto_p.exists():
        print("3ds: atlas extra jao8 ja aplicado (idempotente)")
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
        tela, fator = encaixar(MOB / "joao/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_jao8_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_jao8.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_jao8_t3x.h").write_text(
        "/* stub atlas extra_jao8 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_jao8_t3x[]={0};\n"
        "static const unsigned int extra_jao8_t3x_size=1;\n")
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
        novo = f"FR_XJ8_{i:02d}"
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

    troca('#include "extra_gil7_t3x.h" /* TRIPLO15_GIL_2026_12_28 */',
          '#include "extra_gil7_t3x.h" /* TRIPLO15_GIL_2026_12_28 */\n'
          '#include "extra_jao8_t3x.h" /* TRIPLO15_JAO_2026_12_28 */')
    defs = [f"#define FR_XJ8_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XG7_23 2161",
          "#define FR_XG7_23 2161\n"
          "/* TRIPLO15_JAO_2026_12_28 frames extra 2162-2185 (j15_* Jao) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.420.0"',
          '#define VERSAO_JOGO "0.421.0" /* TRIPLO15_JAO_2026_12_28: '
          'atlas novo extra_jao8 (24 poses j15_* do Jao '
          'preparacao/volta de reacao/movimentacao clips proprios/genericos/vizinhos declarados) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Jao 336->360; '
          'Jhonatan fora; local sem subir, nao pronto */ /* 0.420.0')
    troca("if(frame<0)frame=0;if(frame>2161)frame=2161; /* TRIPLO15_GIL_2026_12_28 */",
          "if(frame<0)frame=0;if(frame>2185)frame=2185; /* TRIPLO15_JAO_2026_12_28 */")
    m = re.search(r"static const short EXTRA_EQ\[1856\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 1880
    src = (src[:m.start()] + f"static const short EXTRA_EQ[1880]="
           f"{{{eq_total}}};" + src[m.end():])
    troca("frame<1418?11:frame<1442?0:frame<1466?1:frame<1490?2:frame<1514?5:frame<1538?3:frame<1562?4:frame<1586?6:frame<1610?9:frame<1634?10:frame<1658?7:frame<1682?11:frame<1706?0:frame<1730?1:frame<1754?2:frame<1778?5:frame<1802?3:frame<1826?4:frame<1850?6:frame<1874?9:frame<1898?10:frame<1922?7:frame<1946?11:frame<1970?0:frame<1994?1:frame<2018?2:frame<2042?5:frame<2066?3:frame<2090?4:frame<2114?6:frame<2138?9:10;",
          "frame<1418?11:frame<1442?0:frame<1466?1:frame<1490?2:frame<1514?5:frame<1538?3:frame<1562?4:frame<1586?6:frame<1610?9:frame<1634?10:frame<1658?7:frame<1682?11:frame<1706?0:frame<1730?1:frame<1754?2:frame<1778?5:frame<1802?3:frame<1826?4:frame<1850?6:frame<1874?9:frame<1898?10:frame<1922?7:frame<1946?11:frame<1970?0:frame<1994?1:frame<2018?2:frame<2042?5:frame<2066?3:frame<2090?4:frame<2114?6:frame<2138?9:frame<2162?10:7;")
    troca("frame<1418?extraPv4:frame<1442?extraDarkness7:frame<1466?extraBatuta7:frame<1490?extraNuscas5:frame<1514?extraAlex6:frame<1538?extraPiu6:frame<1562?extraMushi5:frame<1586?extraSombra7:frame<1610?extraRafael5:frame<1634?extraGil5:frame<1658?extraJao6:frame<1682?extraPv5:frame<1706?extraDarkness8:frame<1730?extraBatuta8:frame<1754?extraNuscas6:frame<1778?extraAlex7:frame<1802?extraPiu7:frame<1826?extraMushi6:frame<1850?extraSombra8:frame<1874?extraRafael6:frame<1898?extraGil6:frame<1922?extraJao7:frame<1946?extraPv6:frame<1970?extraDarkness9:frame<1994?extraBatuta9:frame<2018?extraNuscas7:frame<2042?extraAlex8:frame<2066?extraPiu8:frame<2090?extraMushi7:frame<2114?extraSombra9:frame<2138?extraRafael7:extraGil7;",
          "frame<1418?extraPv4:frame<1442?extraDarkness7:frame<1466?extraBatuta7:frame<1490?extraNuscas5:frame<1514?extraAlex6:frame<1538?extraPiu6:frame<1562?extraMushi5:frame<1586?extraSombra7:frame<1610?extraRafael5:frame<1634?extraGil5:frame<1658?extraJao6:frame<1682?extraPv5:frame<1706?extraDarkness8:frame<1730?extraBatuta8:frame<1754?extraNuscas6:frame<1778?extraAlex7:frame<1802?extraPiu7:frame<1826?extraMushi6:frame<1850?extraSombra8:frame<1874?extraRafael6:frame<1898?extraGil6:frame<1922?extraJao7:frame<1946?extraPv6:frame<1970?extraDarkness9:frame<1994?extraBatuta9:frame<2018?extraNuscas7:frame<2042?extraAlex8:frame<2066?extraPiu8:frame<2090?extraMushi7:frame<2114?extraSombra9:frame<2162?extraGil7:extraJao8;")
    troca("frame<1418?frame-1394:frame<1442?frame-1418:frame<1466?frame-1442:frame<1490?frame-1466:frame<1514?frame-1490:frame<1538?frame-1514:frame<1562?frame-1538:frame<1586?frame-1562:frame<1610?frame-1586:frame<1634?frame-1610:frame<1658?frame-1634:frame<1682?frame-1658:frame<1706?frame-1682:frame<1730?frame-1706:frame<1754?frame-1730:frame<1778?frame-1754:frame<1802?frame-1778:frame<1826?frame-1802:frame<1850?frame-1826:frame<1874?frame-1850:frame<1898?frame-1874:frame<1922?frame-1898:frame<1946?frame-1922:frame<1970?frame-1946:frame<1994?frame-1970:frame<2018?frame-1994:frame<2042?frame-2018:frame<2066?frame-2042:frame<2090?frame-2066:frame<2114?frame-2090:frame<2138?frame-2114:frame-2138;",
          "frame<1418?frame-1394:frame<1442?frame-1418:frame<1466?frame-1442:frame<1490?frame-1466:frame<1514?frame-1490:frame<1538?frame-1514:frame<1562?frame-1538:frame<1586?frame-1562:frame<1610?frame-1586:frame<1634?frame-1610:frame<1658?frame-1634:frame<1682?frame-1658:frame<1706?frame-1682:frame<1730?frame-1706:frame<1754?frame-1730:frame<1778?frame-1754:frame<1802?frame-1778:frame<1826?frame-1802:frame<1850?frame-1826:frame<1874?frame-1850:frame<1898?frame-1874:frame<1922?frame-1898:frame<1946?frame-1922:frame<1970?frame-1946:frame<1994?frame-1970:frame<2018?frame-1994:frame<2042?frame-2018:frame<2066?frame-2042:frame<2090?frame-2066:frame<2114?frame-2090:frame<2138?frame-2114:frame<2162?frame-2138:frame-2162;") # corrige defeito irmao triplo15 Rafael: trecho Sombra frame<2114?frame-2090 derrubado
    troca("static C2D_SpriteSheet extraGil7; /* TRIPLO15_GIL_2026_12_28 */",
          "static C2D_SpriteSheet extraGil7; /* TRIPLO15_GIL_2026_12_28 */\n"
          "static C2D_SpriteSheet extraJao8; /* TRIPLO15_JAO_2026_12_28 */")
    troca(" /* TRIPLO15_GIL_2026_12_28: gl15_* do Gil so residente */\n"
          " if(quer&&atlasResidente[10]&&!extraGil7)\n"
          "  extraGil7=carregarAtlas(extra_gil7_t3x,\n"
          "   extra_gil7_t3x_size);\n"
          " else if(!quer&&extraGil7){\n"
          "  C2D_SpriteSheetFree(extraGil7);extraGil7=NULL;}",
          " /* TRIPLO15_GIL_2026_12_28: gl15_* do Gil so residente */\n"
          " if(quer&&atlasResidente[10]&&!extraGil7)\n"
          "  extraGil7=carregarAtlas(extra_gil7_t3x,\n"
          "   extra_gil7_t3x_size);\n"
          " else if(!quer&&extraGil7){\n"
          "  C2D_SpriteSheetFree(extraGil7);extraGil7=NULL;}\n"
          " /* TRIPLO15_JAO_2026_12_28: j15_* do Jao so residente */\n"
          " if(quer&&atlasResidente[7]&&!extraJao8)\n"
          "  extraJao8=carregarAtlas(extra_jao8_t3x,\n"
          "   extra_jao8_t3x_size);\n"
          " else if(!quer&&extraJao8){\n"
          "  C2D_SpriteSheetFree(extraJao8);extraJao8=NULL;}")
    troca(" if(quem==10&&extraGil7){C2D_SpriteSheetFree(extraGil7);extraGil7=NULL;} /* TRIPLO15_GIL_2026_12_28 */",
          " if(quem==10&&extraGil7){C2D_SpriteSheetFree(extraGil7);extraGil7=NULL;} /* TRIPLO15_GIL_2026_12_28 */\n"
          " if(quem==7&&extraJao8){C2D_SpriteSheetFree(extraJao8);extraJao8=NULL;} /* TRIPLO15_JAO_2026_12_28 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>2161)return; /* TRIPLO15_GIL_2026_12_28 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>2185)return; /* TRIPLO15_JAO_2026_12_28 */")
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
    print(f"3ds: 24 poses extra jao8, gfx.zip {len(entradas)} "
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
    if "TRIPLO15_JAO_2026_12_28" in src and manifesto_p.exists():
        print("r36s: POSE_XJ15 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/joao-sequela/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 1542, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[1471\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 1471, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 1542 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 1542, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XJ15_" + pose[4:].upper()
        novos_tokens.append(token)
        m = re.search(r"(static const QuadroClip " + clip +
                      r"\[[^\]]+\]\s*=\s*\{)(.*?)(\};)", src, re.S)
        assert m, clip
        corpo = m.group(2)
        entradas = [(cm.group(1), True, cm.span()) for cm in
                    re.finditer(r"\{(POSE_[A-Z_0-9]+)\s*,", corpo)]
        # quadros com canvas-base alto p/ nao achatar a pose
        # (derrota/cair em quadro deitado 281x78, max estreito)
        override = {}  # super_volta no vizinho REC_AEREA: SUPER_SEQ quadro0 pino POSE_ESP e quadros 3-5 base ESP15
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
        tela, fator = encaixar(MOB / "joao/skin1" / f"{pose}.png",
                               molde, frac_ref)
        if tela.size != (bw, bh):
            tela = tela.resize((bw, bh), Image.LANCZOS)
        arq = "extra_" + pose + ".png"
        tela.save(destino / arq, optimize=True)
        registros.append({"pose": pose, "token": token,
                          "pose_idx": 1542 + i, "arquivo": arq,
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

    troca("#define NPOSE 1542 /* TRIPLO15_GIL_2026_12_28: +24 poses gl15_* do Gil */",
          "#define NPOSE 1566 /* TRIPLO15_JAO_2026_12_28: "
          "+24 poses j15_* do Jao */")
    troca("POSE_XGL15_BLOQUEAR_VOLTA };",
          "POSE_XGL15_BLOQUEAR_VOLTA, /* TRIPLO15_JAO_2026_12_28 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_gl15_bloquear_volta"\n};',
          '"extra_gl15_bloquear_volta",'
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
    troca("static const int BASE_B[1471]={",
          "static const int BASE_B[1495]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<1542?BASE_B[pose-71]:pose; } /* TRIPLO14_BATUTA_2026_12_28 */",
          "return pose>=71&&pose<1566?BASE_B[pose-71]:pose; }"
          " /* TRIPLO14_BATUTA_2026_12_28 */")
    troca("    case POSE_XGL15_BLOQUEAR_VOLTA: return !(ch==9);",
          "    case POSE_XGL15_BLOQUEAR_VOLTA: return !(ch==9);\n"
          "    /* TRIPLO15_JAO_2026_12_28: POSE_XJ15_* so no Jao */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==6);")
    src = src.replace("#define TEX_MAX 1841 /* TRIPLO15_GIL_2026_12_28: pior par 1542+299=1841 */",
                      "#define TEX_MAX 1865 /* TRIPLO15_JAO_2026_12_28: pior par 1566+299=1865 */")
    src = src.replace("TEX_MAX!=1841", "TEX_MAX!=1865")
    src = src.replace("texTotal!=1841", "texTotal!=1865")
    src = src.replace("NPOSE+299!=1841", "NPOSE+299!=1865")
    src = src.replace("NCHAR*NPOSE!=16962", "NCHAR*NPOSE!=17226")
    src = src.replace("NPOSE!=1542", "NPOSE!=1566")
    src = src.replace("conta[0]!=1542", "conta[0]!=1566")
    src = src.replace("ultima!=1517", "ultima!=1517")
    src = src.replace("mu14 TRIPLO15_DARKNESS_2026_12_28 */", "mu14+24 mu15 TRIPLO15_GIL_2026_12_28 */")
    src = src.replace("a14+24 a15 TRIPLO15_PIU_2026_12_28 */", "a14+24 a15 TRIPLO15_GIL_2026_12_28 */") # espelho Alex 299 intacto
    src = src.replace("conta[1]!=275) ok=0; /* Sombra 179+24 mu11+24 mu12+24 mu13+24 mu14+24 mu15 TRIPLO15_GIL_2026_12_28 */", "conta[1]!=299) ok=0; /* Sombra 179+24 mu11+24 mu12+24 mu13+24 mu14+24 mu15 TRIPLO15_GIL_2026_12_28 */")
    src = src.replace("if(conta[0]!=1278||conta[1]!=275) ok=0; /* Alex triplo14 TRIPLO14_ALEX_2026_12_28 */", "if(conta[0]!=1278||conta[1]!=275) ok=0; /* Alex triplo14 TRIPLO14_ALEX_2026_12_28 */")
    src = src.replace("1542+299>TEX_MAX", "1566+299>TEX_MAX")
    src = src.replace("proprias+golpes+1471!=NPOSE", "proprias+golpes+1495!=NPOSE")
    src = src.replace("for(p2=1422;p2<NPOSE;p2++) /* TRIPLO15_GIL_2026_12_28: cache enche teto 1841 */", "for(p2=1446;p2<NPOSE;p2++) /* TRIPLO15_JAO_2026_12_28: cache enche teto 1865 */")
    src = src.replace('"2.308.0"', '"2.309.0"')
    src = src.replace("spriteTex(0,999,", "spriteTex(0,9999,") # NPOSE passou de 999
    src = src.replace("poseAnt=999;", "poseAnt=9999;")
    # teste distintos conta poses extra (vistas 186->2048)
    src = src.replace("int vistas[186]={0},d=0;","int vistas[2048]={0},d=0; /* TRIPLO14_DARKNESS_2026_12_28 conta poses extra */",1)
    src = src.replace("int vistas[186]={0},d=0,ant=-1","int vistas[2048]={0},d=0,ant=-1")
    src = src.replace("ps<186&&!vistas[ps]","ps<2048&&!vistas[ps]")
    src = src.replace("tHit!=18 /* TRIPLO13_PV_2026_12_28 j13 apanhar +1 pose */", "tHit!=18 /* TRIPLO13_PV_2026_12_28 j13 apanhar +1 pose */")
    src = src.replace("NPOSE+275!=TEX_MAX","NPOSE+299!=TEX_MAX")
    src = src.replace("tBloq!=16 /* TRIPLO15_GIL_2026_12_28 gl15 bloquear base repetida, pino mantido */","tBloq!=16 /* TRIPLO15_JAO_2026_12_28 j15 bloquear base repetida, pino mantido */")
    src = src.replace("ultima!=1541","ultima!=1565")
    src = src.replace("tBloq!=16||tBloqB!=14 /* TRIPLO15_GIL_2026_12_28 gl15 bloquear base repetida, pino mantido */","tBloq!=16||tBloqB!=14 /* TRIPLO15_JAO_2026_12_28 j15 bloquear base repetida, pino mantido */")
    src = src.replace("tBloq!=14 /* TRIPLO10_DARKNESS_2026_12_27 dk10 bloquear firme +1 pose */","tBloq!=15 /* TRIPLO15_GIL_2026_12_28 so15 bloquear +1 pose */ /* TRIPLO10_DARKNESS_2026_12_27 dk10 bloquear firme +1 pose */")
    src = src.replace("tBloq!=14||tBloqB!=14 /* TRIPLO10_DARKNESS_2026_12_27 */","tBloq!=15||tBloqB!=14 /* TRIPLO15_GIL_2026_12_28 so15 bloquear +1 */ /* TRIPLO10_DARKNESS_2026_12_27 */")
    troca('#define VERSAO "2.309.0"',
          '#define VERSAO "2.309.0" /* TRIPLO15_JAO_2026_12_28: '
          '24 poses j15_* do Jao viram POSE_XJ15_* '
          'com PNG proprio joao-sequela, token trocado em clip proprio/generico/vizinho '
          '(declarados), Jao 336->360, '
          'ticks/caixas intactos; Jhonatan fora; local '
          'sem subir, nao pronto */')
    main_p.write_text(src)
    man = {"data": "2026-12-28", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses POSE_XJ15 do Jao")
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
