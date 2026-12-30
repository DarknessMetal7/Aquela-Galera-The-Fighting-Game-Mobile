"""Atlas extra gil4 -- triplo12 Gil 2026-12-28 (local, sem subir).
24 gl12_* em extra_gil4 rgba5551 frames 1346-1369 FR_XG4, dono 10;
so par solo/selecao, fallback equivalente. R36S NPOSE 726->750
POSE_XGL12_* PNG proprio gil-marvila. Clips genericos/vizinhos declarados. Ticks/caixas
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
 ("gl12_soco_prep", "CLIP_GIL_BLOQUEAR_TICK_Q", "CLIP_VIRAR_GUARDA"),
 ("gl12_soco_volta", "CLIP_GIL_BLOQUEAR_TICK_Q", "CLIP_VIRAR_GUARDA"),
 ("gl12_soco_baixo_prep", "CLIP_GIL_BLOQUEAR_AGACH_TICK_Q", "CLIP_GUARDA_ENTRADA_BAIXA"),
 ("gl12_soco_baixo_volta", "CLIP_GIL_BLOQUEAR_AGACH_TICK_Q", "CLIP_AGACHAR_SUBIR"),
 ("gl12_soco_aereo_prep", "CLIP_PULAR_Q", "CLIP_APANHAR_AEREO"),
 ("gl12_soco_aereo_volta", "CLIP_GIL_APANH_AR_TICK_Q", "CLIP_APANHAR_AEREO"),
 ("gl12_chute_prep", "CLIP_GIL_ANDAR_TICK_Q", "CLIP_VIRAR_CORRER"),
 ("gl12_chute_volta", "CLIP_GIL_ANDAR_TICK_Q", "CLIP_VIRAR"),
 ("gl12_chute_aereo_prep", "CLIP_GIL_APANH_AR_TICK_Q", "CLIP_CAIR_AR"),
 ("gl12_chute_aereo_volta", "CLIP_GIL_APANH_AR_TICK_Q", "CLIP_CAIR_AR"),
 ("gl12_rasteira_prep", "CLIP_GIL_ESQUIVA_TICK_Q", "CLIP_VIRAR_AGACHADO"),
 ("gl12_rasteira_volta", "CLIP_GIL_ESQUIVA_TICK_Q", "CLIP_AGACHAR_SUBIR"),
 ("gl12_empurrao_prep", "CLIP_GIL_BLOQUEAR_TICK_Q", "CLIP_GUARDA_SAIDA"),
 ("gl12_empurrao_volta", "CLIP_GIL_BLOQUEAR_TICK_Q", "CLIP_GUARDA_SAIDA"),
 ("gl12_especial_prep", "CLIP_SUPER_TICK_Q", "CLIP_TONTO_GIL"),
 ("gl12_especial_volta", "CLIP_SUPER_TICK_Q", "CLIP_TONTO_GIL"),
 ("gl12_forte_prep", "CLIP_GIL_ANDAR_TICK_Q", "CLIP_TAUNT_GIL"),
 ("gl12_forte_volta", "CLIP_GIL_ANDAR_TICK_Q", "CLIP_TAUNT_GIL"),
 ("gl12_frente_prep", "CLIP_GIL_CORRER_TICK_Q", "CLIP_ROLAMENTO"),
 ("gl12_frente_volta", "CLIP_GIL_CORRER_TICK_Q", "CLIP_ROLAMENTO"),
 ("gl12_recuo_prep", "CLIP_GIL_DASH_TRAS_TICK_Q", "CLIP_DASH_TRAS"),
 ("gl12_recuo_volta", "CLIP_GIL_DASH_TRAS_TICK_Q", "CLIP_DASH_TRAS"),
 ("gl12_super_prep", "CLIP_SUPER_TICK_Q", "CLIP_VITORIA_GIL"),
 ("gl12_super_volta", "CLIP_SUPER_TICK_Q", "CLIP_VITORIA_GIL"),
]
FRAME0 = 1346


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
    if "TRIPLO12_GIL_2026_12_28" in src and manifesto_p.exists():
        print("3ds: atlas extra gil4 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    enum = valores_enum(src)
    registros = []
    # 1) PNGs + .t3s + stub
    idle = Image.open(gfx / "meio_gil_10.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    molde = Image.new("RGBA", (128, 104), (0, 0, 0, 0))
    molde.putpixel((0, 103), (0, 0, 0, 255))
    linhas = ["--atlas -f rgba5551 -z auto"]
    for i, (pose, _c3, _cr) in enumerate(POSES):
        tela, fator = encaixar(MOB / "gil/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_gil4_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_gil4.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_gil4_t3x.h").write_text(
        "/* stub atlas extra_gil4 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_gil4_t3x[]={0};\n"
        "static const unsigned int extra_gil4_t3x_size=1;\n")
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
        novo = f"FR_XG4_{i:02d}"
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

    troca('#include "extra_rafael4_t3x.h" /* TRIPLO12_RAFAEL_2026_12_28 */',
          '#include "extra_rafael4_t3x.h" /* TRIPLO12_RAFAEL_2026_12_28 */\n'
          '#include "extra_gil4_t3x.h" /* TRIPLO12_GIL_2026_12_28 */')
    defs = [f"#define FR_XG4_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XR4_23 1345",
          "#define FR_XR4_23 1345\n"
          "/* TRIPLO12_GIL_2026_12_28 frames extra 1346-1369 (gl12_* Gil) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.386.0"',
          '#define VERSAO_JOGO "0.387.0" /* TRIPLO12_GIL_2026_12_28: '
          'atlas novo extra_gil4 (24 poses gl12_* do Gil '
          'preparacao/volta dos golpes clips genericos/vizinhos declarados) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Gil 264->288; '
          'Jhonatan fora; local sem subir, nao pronto */ /* 0.386.0')
    troca("if(frame<0)frame=0;if(frame>1345)frame=1345; /* TRIPLO12_RAFAEL_2026_12_28 */",
          "if(frame<0)frame=0;if(frame>1369)frame=1369; /* TRIPLO12_GIL_2026_12_28 */")
    m = re.search(r"static const short EXTRA_EQ\[1040\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 1064
    src = (src[:m.start()] + f"static const short EXTRA_EQ[1064]="
           f"{{{eq_total}}};" + src[m.end():])
    troca("frame<962?2:frame<986?5:frame<1010?3:frame<1034?4:frame<1058?6:frame<1082?9:frame<1106?10:frame<1130?7:frame<1154?11:frame<1178?0:frame<1202?1:frame<1226?2:frame<1250?5:frame<1274?3:frame<1298?4:frame<1322?6:9;",
          "frame<962?2:frame<986?5:frame<1010?3:frame<1034?4:frame<1058?6:frame<1082?9:frame<1106?10:frame<1130?7:frame<1154?11:frame<1178?0:frame<1202?1:frame<1226?2:frame<1250?5:frame<1274?3:frame<1298?4:frame<1322?6:frame<1346?9:10;")
    troca("frame<962?extraNuscas3:frame<986?extraAlex4:frame<1010?extraPiu4:frame<1034?extraMushi3:frame<1058?extraSombra5:frame<1082?extraRafael3:frame<1106?extraGil3:frame<1130?extraJao4:frame<1154?extraPv3:frame<1178?extraDarkness6:frame<1202?extraBatuta6:frame<1226?extraNuscas4:frame<1250?extraAlex5:frame<1274?extraPiu5:frame<1298?extraMushi4:frame<1322?extraSombra6:extraRafael4;",
          "frame<962?extraNuscas3:frame<986?extraAlex4:frame<1010?extraPiu4:frame<1034?extraMushi3:frame<1058?extraSombra5:frame<1082?extraRafael3:frame<1106?extraGil3:frame<1130?extraJao4:frame<1154?extraPv3:frame<1178?extraDarkness6:frame<1202?extraBatuta6:frame<1226?extraNuscas4:frame<1250?extraAlex5:frame<1274?extraPiu5:frame<1298?extraMushi4:frame<1322?extraSombra6:frame<1346?extraRafael4:extraGil4;")
    troca("frame<962?frame-938:frame<986?frame-962:frame<1010?frame-986:frame<1034?frame-1010:frame<1058?frame-1034:frame<1082?frame-1058:frame<1106?frame-1082:frame<1130?frame-1106:frame<1154?frame-1130:frame<1178?frame-1154:frame<1202?frame-1178:frame<1226?frame-1202:frame<1250?frame-1226:frame<1274?frame-1250:frame<1298?frame-1274:frame<1322?frame-1298:frame-1322;",
          "frame<962?frame-938:frame<986?frame-962:frame<1010?frame-986:frame<1034?frame-1010:frame<1058?frame-1034:frame<1082?frame-1058:frame<1106?frame-1082:frame<1130?frame-1106:frame<1154?frame-1130:frame<1178?frame-1154:frame<1202?frame-1178:frame<1226?frame-1202:frame<1250?frame-1226:frame<1274?frame-1250:frame<1298?frame-1274:frame<1322?frame-1298:frame<1346?frame-1322:frame-1346;")
    troca("static C2D_SpriteSheet extraRafael4; /* TRIPLO12_RAFAEL_2026_12_28 */",
          "static C2D_SpriteSheet extraRafael4; /* TRIPLO12_RAFAEL_2026_12_28 */\n"
          "static C2D_SpriteSheet extraGil4; /* TRIPLO12_GIL_2026_12_28 */")
    troca(" /* TRIPLO12_RAFAEL_2026_12_28: rf12_* do Rafael so residente */\n"
          " if(quer&&atlasResidente[9]&&!extraRafael4)\n"
          "  extraRafael4=carregarAtlas(extra_rafael4_t3x,\n"
          "   extra_rafael4_t3x_size);\n"
          " else if(!quer&&extraRafael4){\n"
          "  C2D_SpriteSheetFree(extraRafael4);extraRafael4=NULL;}",
          " /* TRIPLO12_RAFAEL_2026_12_28: rf12_* do Rafael so residente */\n"
          " if(quer&&atlasResidente[9]&&!extraRafael4)\n"
          "  extraRafael4=carregarAtlas(extra_rafael4_t3x,\n"
          "   extra_rafael4_t3x_size);\n"
          " else if(!quer&&extraRafael4){\n"
          "  C2D_SpriteSheetFree(extraRafael4);extraRafael4=NULL;}\n"
          " /* TRIPLO12_GIL_2026_12_28: gl12_* do Gil so residente */\n"
          " if(quer&&atlasResidente[10]&&!extraGil4)\n"
          "  extraGil4=carregarAtlas(extra_gil4_t3x,\n"
          "   extra_gil4_t3x_size);\n"
          " else if(!quer&&extraGil4){\n"
          "  C2D_SpriteSheetFree(extraGil4);extraGil4=NULL;}")
    troca(" if(quem==9&&extraRafael4){C2D_SpriteSheetFree(extraRafael4);extraRafael4=NULL;} /* TRIPLO12_RAFAEL_2026_12_28 */",
          " if(quem==9&&extraRafael4){C2D_SpriteSheetFree(extraRafael4);extraRafael4=NULL;} /* TRIPLO12_RAFAEL_2026_12_28 */\n"
          " if(quem==10&&extraGil4){C2D_SpriteSheetFree(extraGil4);extraGil4=NULL;} /* TRIPLO12_GIL_2026_12_28 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>1345)return; /* TRIPLO12_RAFAEL_2026_12_28 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>1369)return; /* TRIPLO12_GIL_2026_12_28 */")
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
    print(f"3ds: 24 poses extra gil4, gfx.zip {len(entradas)} "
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
    if "TRIPLO12_GIL_2026_12_28" in src and manifesto_p.exists():
        print("r36s: atlas extra gil4 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/gil-marvila/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 726, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[655\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 655, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 726 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 726, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XGL12_" + pose[5:].upper()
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
        tela, fator = encaixar(MOB / "gil/skin1" / f"{pose}.png",
                               molde, frac_ref)
        if tela.size != (bw, bh):
            tela = tela.resize((bw, bh), Image.LANCZOS)
        arq = "extra_" + pose + ".png"
        tela.save(destino / arq, optimize=True)
        registros.append({"pose": pose, "token": token,
                          "pose_idx": 726 + i, "arquivo": arq,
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

    troca("#define NPOSE 726 /* TRIPLO12_RAFAEL_2026_12_28: +24 poses rf12_* do Rafael */",
          "#define NPOSE 750 /* TRIPLO12_GIL_2026_12_28: "
          "+24 poses gl12_* do Gil */")
    troca("POSE_XRF12_SUPER_VOLTA };",
          "POSE_XRF12_SUPER_VOLTA, /* TRIPLO12_GIL_2026_12_28 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_rf12_super_volta"\n};',
          '"extra_rf12_super_volta",'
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
    troca("static const int BASE_B[655]={",
          "static const int BASE_B[679]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<726?BASE_B[pose-71]:pose; } /* TRIPLO12_RAFAEL_2026_12_28 */",
          "return pose>=71&&pose<750?BASE_B[pose-71]:pose; }"
          " /* TRIPLO12_GIL_2026_12_28 */")
    troca("    case POSE_XRF12_SUPER_VOLTA: return !(ch==8||ch==9);",
          "    case POSE_XRF12_SUPER_VOLTA: return !(ch==8||ch==9);\n"
          "    /* TRIPLO12_GIL_2026_12_28: POSE_XGL12_* so no Gil */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==9);")
    # pinos de contagem/teto acompanham NPOSE novo
    src = src.replace("#define TEX_MAX 953 /* TRIPLO12_RAFAEL_2026_12_28: pior par 726+227=953 */",
                      "#define TEX_MAX 977 /* TRIPLO12_GIL_2026_12_28: pior par 750+227=977 */")
    src = src.replace("TEX_MAX!=953", "TEX_MAX!=977")
    src = src.replace("texTotal!=953", "texTotal!=977")
    src = src.replace("NPOSE+227!=953", "NPOSE+227!=977")
    src = src.replace("NPOSE+203!=TEX_MAX", "NPOSE+227!=TEX_MAX")
    src = src.replace("p2<(c2?203:NPOSE)", "p2<(c2?227:NPOSE)")
    src = src.replace("NCHAR*NPOSE!=7986", "NCHAR*NPOSE!=8250")
    src = src.replace("NPOSE!=726", "NPOSE!=750")
    src = src.replace("conta[0]!=726", "conta[0]!=750")
    src = src.replace("ultima!=725", "ultima!=749")
    src = src.replace("conta[1]!=227||ultima!=725", "conta[1]!=227||ultima!=749")
    src = src.replace("726+227>TEX_MAX", "750+227>TEX_MAX")
    src = src.replace("proprias+golpes+655!=NPOSE", "proprias+golpes+679!=NPOSE")
    src = src.replace("for(p2=678;p2<NPOSE;p2++) /* TRIPLO12_RAFAEL_2026_12_28 */", "for(p2=702;p2<NPOSE;p2++) /* TRIPLO12_GIL_2026_12_28 */")
    src = src.replace('"2.274.0"', '"2.275.0"')  # 155 pinos de versao nos testes internos
    troca('#define VERSAO "2.275.0"',
          '#define VERSAO "2.275.0" /* TRIPLO12_GIL_2026_12_28: '
          '24 poses gl12_* do Gil viram POSE_XGL12_* '
          'com PNG proprio gil-marvila, token trocado em clip generico/vizinho '
          '(declarados), Gil 264->288, '
          'ticks/transform intactos; Jhonatan fora; local '
          'sem subir, nao pronto */')
    main_p.write_text(src)
    man = {"data": "2026-12-28", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses extra gil4 do Gil")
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
