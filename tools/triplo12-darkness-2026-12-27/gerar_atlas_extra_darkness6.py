"""Atlas extra darkness6 -- triplo12 Darkness 2026-12-27 (local, sem subir).
24 dk12_* em extra_darkness6 rgba5551 frames 1154-1177 FR_XD6, dono 0;
so par solo/selecao, fallback equivalente. R36S NPOSE 534->558
POSE_XD12_* PNG proprio guigo. Clips vizinhos declarados. Ticks/caixas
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
 ("dk12_cruzada_prep_garras", "CLIP_GARRA1_TICK_Q", "CLIP_GARRA_DARK1"),
 ("dk12_cruzada_volta_garras", "CLIP_GARRA1_TICK_Q", "CLIP_GARRA_DARK1"),
 ("dk12_baixa_prep_garras", "CLIP_DARK_AGACHAR_TICK_Q", "CLIP_SOCO_BAIXO_DARK"),
 ("dk12_baixa_volta_garras", "CLIP_DARK_AGACHAR_TICK_Q", "CLIP_SOCO_BAIXO_DARK"),
 ("dk12_gancho_prep_garras", "CLIP_DARK_SOCO_TICK_Q", "CLIP_SOCO_DARK"),
 ("dk12_gancho_volta_garras", "CLIP_DARK_SOCO_TICK_Q", "CLIP_SOCO_DARK"),
 ("dk12_rasteira_prep_garras", "CLIP_DARK_CHUTE_TICK_Q", "CLIP_CHUTE_BAIXO_DARK"),
 ("dk12_rekka1_prep_garras", "CLIP_GARRA1_TICK_Q", "CLIP_GARRA_DARK1"),
 ("dk12_rekka1_volta_garras", "CLIP_GARRA1_TICK_Q", "CLIP_GARRA_DARK1"),
 ("dk12_rekka2_prep_garras", "CLIP_GARRA2_TICK_Q", "CLIP_GARRA_DARK2"),
 ("dk12_rekka2_volta_garras", "CLIP_GARRA2_TICK_Q", "CLIP_GARRA_DARK2"),
 ("dk12_rekka3_prep_garras", "CLIP_GARRA3_TICK_Q", "CLIP_GARRA_DARK3"),
 ("dk12_teleporte_prep_garras", "CLIP_DARK_ESQUIVA_TICK_Q", "CLIP_ESQUIVA_DARK"),
 ("dk12_teleporte_volta_garras", "CLIP_DARK_ESQUIVA_TICK_Q", "CLIP_ESQUIVA_DARK"),
 ("dk12_aerea_prep_garras", "CLIP_DARK_PULAR_TICK_Q", "CLIP_PULO_DARK"),
 ("dk12_aerea_cruzada_prep_garras", "CLIP_DARK_PULAR_TICK_Q", "CLIP_PULO_DARK"),
 ("dk12_aerea_cruzada_volta_garras", "CLIP_DARK_PULAR_TICK_Q", "CLIP_PULO_DARK"),
 ("dk12_descendente_prep_garras", "CLIP_DARK_PULAR_TICK_Q", "CLIP_PULO_DARK"),
 ("dk12_empurrao_prep_garras", "CLIP_DARK_DASH_FRENTE_TICK_Q", "CLIP_CD_DARK"),
 ("dk12_largo_prep_garras", "CLIP_DARK_SOCO_TICK_Q", "CLIP_SOCO_DARK"),
 ("dk12_largo_volta_garras", "CLIP_DARK_SOCO_TICK_Q", "CLIP_SOCO_DARK"),
 ("dk12_especial_prep_garras", "CLIP_DARK_MAX_TICK_Q", "CLIP_SUPER_DARK"),
 ("dk12_especial_volta_garras", "CLIP_DARK_MAX_TICK_Q", "CLIP_SUPER_DARK"),
 ("dk12_recuo_prep_garras", "CLIP_DARK_DASH_TRAS_TICK_Q", "CLIP_DASH_TRAS_DARK"),
]
FRAME0 = 1154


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
    if "TRIPLO12_DARKNESS_2026_12_27" in src and manifesto_p.exists():
        print("3ds: atlas extra darkness6 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    enum = valores_enum(src)
    registros = []
    # 1) PNGs + .t3s + stub
    idle = Image.open(gfx / "darkness_var43.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    molde = Image.new("RGBA", (128, 104), (0, 0, 0, 0))
    molde.putpixel((0, 103), (0, 0, 0, 255))
    linhas = ["--atlas -f rgba5551 -z auto"]
    for i, (pose, _c3, _cr) in enumerate(POSES):
        tela, fator = encaixar(MOB / "guigo/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_darkness6_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_darkness6.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_darkness6_t3x.h").write_text(
        "/* stub atlas extra_darkness6 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_darkness6_t3x[]={0};\n"
        "static const unsigned int extra_darkness6_t3x_size=1;\n")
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
        novo = f"FR_XD6_{i:02d}"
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

    troca('#include "extra_pv3_t3x.h" /* TRIPLO11_PV_2026_12_27 */',
          '#include "extra_pv3_t3x.h" /* TRIPLO11_PV_2026_12_27 */\n'
          '#include "extra_darkness6_t3x.h" /* TRIPLO12_DARKNESS_2026_12_27 */')
    defs = [f"#define FR_XD6_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XPV3_23 1153",
          "#define FR_XPV3_23 1153\n"
          "/* TRIPLO12_DARKNESS_2026_12_27 frames extra 1154-1177 (dk12_* Darkness) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.378.0"',
          '#define VERSAO_JOGO "0.379.0" /* TRIPLO12_DARKNESS_2026_12_27: '
          'atlas novo extra_darkness6 (24 poses dk12_* do Darkness '
          'preparacao/volta dos golpes, clips vizinhos declarados) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Darkness 312->336; '
          'Jhonatan fora; local sem subir, nao pronto */ /* 0.378.0')
    troca("if(frame<0)frame=0;if(frame>1153)frame=1153; /* TRIPLO11_PV_2026_12_27 */",
          "if(frame<0)frame=0;if(frame>1177)frame=1177; /* TRIPLO12_DARKNESS_2026_12_27 */")
    m = re.search(r"static const short EXTRA_EQ\[848\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 872
    src = (src[:m.start()] + f"static const short EXTRA_EQ[872]="
           f"{{{eq_total}}};" + src[m.end():])
    troca("frame<962?2:frame<986?5:frame<1010?3:frame<1034?4:frame<1058?6:frame<1082?9:frame<1106?10:frame<1130?7:11;",
          "frame<962?2:frame<986?5:frame<1010?3:frame<1034?4:frame<1058?6:frame<1082?9:frame<1106?10:frame<1130?7:frame<1154?11:0;")
    troca("frame<962?extraNuscas3:frame<986?extraAlex4:frame<1010?extraPiu4:frame<1034?extraMushi3:frame<1058?extraSombra5:frame<1082?extraRafael3:frame<1106?extraGil3:frame<1130?extraJao4:extraPv3;",
          "frame<962?extraNuscas3:frame<986?extraAlex4:frame<1010?extraPiu4:frame<1034?extraMushi3:frame<1058?extraSombra5:frame<1082?extraRafael3:frame<1106?extraGil3:frame<1130?extraJao4:frame<1154?extraPv3:extraDarkness6;")
    troca("frame<962?frame-938:frame<986?frame-962:frame<1010?frame-986:frame<1034?frame-1010:frame<1058?frame-1034:frame<1082?frame-1058:frame<1106?frame-1082:frame<1130?frame-1106:frame-1130;",
          "frame<962?frame-938:frame<986?frame-962:frame<1010?frame-986:frame<1034?frame-1010:frame<1058?frame-1034:frame<1082?frame-1058:frame<1106?frame-1082:frame<1130?frame-1106:frame<1154?frame-1130:frame-1154;")
    troca("static C2D_SpriteSheet extraPv3; /* TRIPLO11_PV_2026_12_27 */",
          "static C2D_SpriteSheet extraPv3; /* TRIPLO11_PV_2026_12_27 */\n"
          "static C2D_SpriteSheet extraDarkness6; /* TRIPLO12_DARKNESS_2026_12_27 */")
    troca(" /* TRIPLO11_PV_2026_12_27: pv11_* do PV so residente */\n"
          " if(quer&&atlasResidente[11]&&!extraPv3)\n"
          "  extraPv3=carregarAtlas(extra_pv3_t3x,\n"
          "   extra_pv3_t3x_size);\n"
          " else if(!quer&&extraPv3){\n"
          "  C2D_SpriteSheetFree(extraPv3);extraPv3=NULL;}",
          " /* TRIPLO11_PV_2026_12_27: pv11_* do PV so residente */\n"
          " if(quer&&atlasResidente[11]&&!extraPv3)\n"
          "  extraPv3=carregarAtlas(extra_pv3_t3x,\n"
          "   extra_pv3_t3x_size);\n"
          " else if(!quer&&extraPv3){\n"
          "  C2D_SpriteSheetFree(extraPv3);extraPv3=NULL;}\n"
          " /* TRIPLO12_DARKNESS_2026_12_27: dk12_* do Darkness so residente */\n"
          " if(quer&&atlasResidente[0]&&!extraDarkness6)\n"
          "  extraDarkness6=carregarAtlas(extra_darkness6_t3x,\n"
          "   extra_darkness6_t3x_size);\n"
          " else if(!quer&&extraDarkness6){\n"
          "  C2D_SpriteSheetFree(extraDarkness6);extraDarkness6=NULL;}")
    troca(" if(quem==11&&extraPv3){C2D_SpriteSheetFree(extraPv3);extraPv3=NULL;} /* TRIPLO11_PV_2026_12_27 */",
          " if(quem==11&&extraPv3){C2D_SpriteSheetFree(extraPv3);extraPv3=NULL;} /* TRIPLO11_PV_2026_12_27 */\n"
          " if(quem==0&&extraDarkness6){C2D_SpriteSheetFree(extraDarkness6);extraDarkness6=NULL;} /* TRIPLO12_DARKNESS_2026_12_27 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>1153)return; /* TRIPLO11_PV_2026_12_27 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>1177)return; /* TRIPLO12_DARKNESS_2026_12_27 */")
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
    man = {"data": "2026-12-27", "plataforma": "3ds", "total": 24,
           "gfx_entradas": len(entradas), "gfx_bytes": len(dados),
           "gfx_sha256": sha, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"3ds: 24 poses extra darkness6, gfx.zip {len(entradas)} "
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
    if "TRIPLO12_DARKNESS_2026_12_27" in src and manifesto_p.exists():
        print("r36s: atlas extra darkness6 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/guigo/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 534, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[463\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 463, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 534 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 534, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XD12_" + pose[5:].upper()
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
        tela, fator = encaixar(MOB / "guigo/skin1" / f"{pose}.png",
                               molde, frac_ref)
        if tela.size != (bw, bh):
            tela = tela.resize((bw, bh), Image.LANCZOS)
        arq = "extra_" + pose + ".png"
        tela.save(destino / arq, optimize=True)
        registros.append({"pose": pose, "token": token,
                          "pose_idx": 534 + i, "arquivo": arq,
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

    troca("#define NPOSE 534 /* TRIPLO11_PV_2026_12_27: +24 poses pv11_* do PV */",
          "#define NPOSE 558 /* TRIPLO12_DARKNESS_2026_12_27: "
          "+24 poses dk12_* do Darkness */")
    troca("POSE_XPV11_SUPER_SAIDA };",
          "POSE_XPV11_SUPER_SAIDA, /* TRIPLO12_DARKNESS_2026_12_27 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_pv11_super_saida"\n};',
          '"extra_pv11_super_saida",'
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
    troca("static const int BASE_B[463]={",
          "static const int BASE_B[487]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<534?BASE_B[pose-71]:pose; } /* TRIPLO11_PV_2026_12_27 */",
          "return pose>=71&&pose<558?BASE_B[pose-71]:pose; }"
          " /* TRIPLO12_DARKNESS_2026_12_27 */")
    troca("    case POSE_XPV11_SUPER_SAIDA: return !(ch==10);",
          "    case POSE_XPV11_SUPER_SAIDA: return !(ch==10);\n"
          "    /* TRIPLO12_DARKNESS_2026_12_27: POSE_XD12_* so no Darkness */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return 1;")
    # pinos de contagem/teto acompanham NPOSE novo
    src = src.replace("#define TEX_MAX 737",
                      "#define TEX_MAX 761 /* TRIPLO12_DARKNESS_2026_12_27: "
                      "pior par Darkness558+203=761 */")
    src = src.replace("TEX_MAX!=737", "TEX_MAX!=761")
    src = src.replace("NPOSE+180!=714", "NPOSE+180!=738")
    src = src.replace("texTotal!=737", "texTotal!=761")
    src = src.replace("NPOSE+203!=737", "NPOSE+203!=761")
    src = src.replace("for(p2=510;p2<NPOSE;p2++)", "for(p2=534;p2<NPOSE;p2++)")
    src = src.replace("texTotal!=736", "texTotal!=760")
    src = src.replace("NCHAR*NPOSE!=5874", "NCHAR*NPOSE!=6138")
    src = src.replace("NPOSE!=534", "NPOSE!=558")
    src = src.replace("conta[0]!=534", "conta[0]!=558")
    src = src.replace("ultima!=533", "ultima!=557")
    src = src.replace("if(conta[0]!=179) ok=0; /* espelho nao duplica */", "if(conta[0]!=203) ok=0; /* espelho Nuscas: 203 (179+24 n11) */")
    src = src.replace("534+203>TEX_MAX", "558+203>TEX_MAX")
    src = src.replace("proprias+golpes+463!=NPOSE",
                      "proprias+golpes+487!=NPOSE")
    src = src.replace('"2.266.0"', '"2.267.0"')  # 155 pinos de versao nos testes internos
    troca('#define VERSAO "2.267.0"',
          '#define VERSAO "2.267.0" /* TRIPLO12_DARKNESS_2026_12_27: '
          '24 poses dk12_* do Darkness viram POSE_XD12_* '
          'com PNG proprio guigo, token trocado em clip vizinho '
          '(declarados), Darkness 312->336, '
          'ticks/transform intactos; Jhonatan fora; local '
          'sem subir, nao pronto */')
    main_p.write_text(src)
    man = {"data": "2026-12-27", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses extra darkness6 do Darkness")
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
