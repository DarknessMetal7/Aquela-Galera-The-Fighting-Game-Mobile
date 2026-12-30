"""Atlas extra pv11 -- triplo19 PV Pvoi 2026-12-28 (local, sem subir).
24 pv19_* em extra_pv11 rgba5551 frames 3242-3265 FR_XPV11, dono 11;
so par solo/selecao, fallback equivalente. R36S NPOSE 2622->2646
POSE_XPV19_* PNG proprio paulo-vitor-pv. Clips proprios/genericos/vizinhos declarados. Ticks/caixas intactos, nada apagado, copia sem
duplicar. 75%/25%, Jhonatan fora."""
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
 ("pv19_tonto_prep", "CLIP_DARK_TONTO_TICK_Q", "CLIP_TONTO_PV"),
 ("pv19_tonto_volta", "CLIP_DARK_TONTO_TICK_Q", "CLIP_TONTO_PV"),
 ("pv19_impacto_guarda_prep", "CLIP_BLOQUEAR_TICK_Q", "CLIP_GUARDA_SEG_PE_DARK"),
 ("pv19_impacto_guarda_volta", "CLIP_PV_APANHAR_TICK_Q", "CLIP_GUARDA_SEG_PE_DARK"), # 3DS bloquear generico/proprio esgotaram, vizinho proprio declarado
 ("pv19_impacto_guarda_agachado_prep", "CLIP_PV_BLOQUEAR_AGACH_TICK_Q", "CLIP_GUARDA_SEG_BAIXA_DARK"),
 ("pv19_impacto_guarda_agachado_volta", "CLIP_PV_BLOQUEAR_AGACH_TICK_Q", "CLIP_GUARDA_SEG_BAIXA_DARK"),
 ("pv19_cair_prep", "CLIP_PV_CAIR_TICK_Q", "CLIP_TONTO_PV"), # R36S derrota pinada, vizinho proprio declarado
 ("pv19_cair_volta", "CLIP_PV_CAIR_CHAO_TICK_Q", "CLIP_TONTO_PV"),
 ("pv19_sumico_prep", "CLIP_DARK_VIRAR_CORRER_TICK_Q", "CLIP_AGACHADO_DARK"), # virar esgotou, vizinhos declarados
 ("pv19_sumico_volta", "CLIP_DARK_VIRAR_CORRER_TICK_Q", "CLIP_AGACHADO_DARK"),
 ("pv19_vitoria_prep", "CLIP_DARK_VITORIA_TICK_Q", "CLIP_VITORIA_PV"),
 ("pv19_vitoria_volta", "CLIP_DARK_VITORIA_TICK_Q", "CLIP_VITORIA_PV"),
 ("pv19_recuo_prep", "CLIP_PV_CORRER_TICK_Q", "CLIP_TAUNT_PV"), # R36S dash_tras esgotou, vizinho proprio declarado
 ("pv19_recuo_volta", "CLIP_PV_CORRER_TICK_Q", "CLIP_TAUNT_PV"),
 ("pv19_apanhar_aereo_prep", "CLIP_PV_APANH_AR_TICK_Q", "CLIP_TONTO_PV"),
 ("pv19_apanhar_aereo_volta", "CLIP_PV_APANH_AR_TICK_Q", "CLIP_TONTO_PV"),
 ("pv19_andar_tras_prep", "CLIP_PV_ANDAR_TICK_Q", "CLIP_ENTRADA_DARK"), # 3DS virar_andar generico esgotou, proprio declarado
 ("pv19_andar_tras_volta", "CLIP_PV_CORRER_TICK_Q", "CLIP_TAUNT_PV"), # 3DS andar proprio esgotou (1 slot) e R36S entrada esgotou, vizinhos proprios declarados
 ("pv19_pouso_andar_prep", "CLIP_PV_CORRER_TICK_Q", "CLIP_GUARDA_SEG_PE_DARK"), # 3DS virar_correr generico esgotou, vizinho proprio declarado
 ("pv19_pouso_andar_volta", "CLIP_PV_APANHAR_TICK_Q", "CLIP_GUARDA_SEG_PE_DARK"), # idem vizinho proprio declarado
 ("pv19_rolamento_prep", "CLIP_PV_ROLAMENTO_TICK_Q", "CLIP_AGACHADO_DARK"),
 ("pv19_rolamento_volta", "CLIP_PV_ROLAMENTO_TICK_Q", "CLIP_AGACHADO_DARK"),
 ("pv19_esquiva_prep", "CLIP_PV_ESQUIVA_TICK_Q", "CLIP_AGACHADO_DARK"),
 ("pv19_esquiva_volta", "CLIP_PV_ESQUIVA_TICK_Q", "CLIP_AGACHADO_DARK"),
]
FRAME0 = 3242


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
    if "TRIPLO19_PV_2026_12_28" in src and manifesto_p.exists():
        print("3ds: atlas extra pv11 ja aplicado (idempotente)")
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
        tela, fator = encaixar(MOB / "pv/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_pv11_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_pv11.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_pv11_t3x.h").write_text(
        "/* stub atlas extra_pv11 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_pv11_t3x[]={0};\n"
        "static const unsigned int extra_pv11_t3x_size=1;\n")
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
        novo = f"FR_XPV11_{i:02d}"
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

    troca('#include "extra_jao12_t3x.h" /* TRIPLO19_JAO_2026_12_28 */',
          '#include "extra_jao12_t3x.h" /* TRIPLO19_JAO_2026_12_28 */\n'
          '#include "extra_pv11_t3x.h" /* TRIPLO19_PV_2026_12_28 */')
    defs = [f"#define FR_XPV11_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XJ12_23 3241",
          "#define FR_XJ12_23 3241\n"
          "/* TRIPLO19_PV_2026_12_28 frames extra 3242-3265 (pv19_* PV) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.465.0"',
          '#define VERSAO_JOGO "0.466.0" /* TRIPLO19_PV_2026_12_28: '
          'atlas novo extra_pv11 (24 poses pv19_* do PV Pvoi '
          'preparacao/volta de tonto/impacto_guarda/impacto_guarda_agachado/cair/sumico/vitoria/recuo/apanhar_aereo/andar_tras/pouso_andar/rolamento/esquiva, vizinhos declarados) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, PV 432->456; '
          'Jhonatan fora; local sem subir ainda, nao pronto */ /* 0.465.0')
    troca("if(frame<0)frame=0;if(frame>3241)frame=3241; /* TRIPLO19_JAO_2026_12_28 */",
          "if(frame<0)frame=0;if(frame>3265)frame=3265; /* TRIPLO19_PV_2026_12_28 */")
    m = re.search(r"static const short EXTRA_EQ\[2936\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 2960
    src = (src[:m.start()] + f"static const short EXTRA_EQ[2960]="
           f"{{{eq_total}}};" + src[m.end():])
    src, nch = re.subn(r"(frame<3218\?10:)7;", r"\g<1>frame<3242?7:11;", src, count=1); assert nch == 1, "cadeia dono"
    src, nch = re.subn(r"(frame<3218\?extraGil11:)extraJao12;", r"\g<1>frame<3242?extraJao12:extraPv11;", src, count=1); assert nch == 1, "cadeia atlas"
    src, nch = re.subn(r"(frame<3218\?frame-3194:)frame-3218;", r"\g<1>frame<3242?frame-3218:frame-3242;", src, count=1); assert nch == 1, "cadeia indice"
    troca("static C2D_SpriteSheet extraJao12; /* TRIPLO19_JAO_2026_12_28 */",
          "static C2D_SpriteSheet extraJao12; /* TRIPLO19_JAO_2026_12_28 */\n"
          "static C2D_SpriteSheet extraPv11; /* TRIPLO19_PV_2026_12_28 */")
    troca(" /* TRIPLO19_JAO_2026_12_28: j19_* do Jao so residente */\n"
          " if(quer&&atlasResidente[7]&&!extraJao12)\n"
          "  extraJao12=carregarAtlas(extra_jao12_t3x,\n"
          "   extra_jao12_t3x_size);\n"
          " else if(!quer&&extraJao12){\n"
          "  C2D_SpriteSheetFree(extraJao12);extraJao12=NULL;}",
          " /* TRIPLO19_JAO_2026_12_28: j19_* do Jao so residente */\n"
          " if(quer&&atlasResidente[7]&&!extraJao12)\n"
          "  extraJao12=carregarAtlas(extra_jao12_t3x,\n"
          "   extra_jao12_t3x_size);\n"
          " else if(!quer&&extraJao12){\n"
          "  C2D_SpriteSheetFree(extraJao12);extraJao12=NULL;}\n"
          " /* TRIPLO19_PV_2026_12_28: pv19_* do PV so residente */\n"
          " if(quer&&atlasResidente[11]&&!extraPv11)\n"
          "  extraPv11=carregarAtlas(extra_pv11_t3x,\n"
          "   extra_pv11_t3x_size);\n"
          " else if(!quer&&extraPv11){\n"
          "  C2D_SpriteSheetFree(extraPv11);extraPv11=NULL;}")
    troca(" if(quem==7&&extraJao12){C2D_SpriteSheetFree(extraJao12);extraJao12=NULL;} /* TRIPLO19_JAO_2026_12_28 */",
          " if(quem==7&&extraJao12){C2D_SpriteSheetFree(extraJao12);extraJao12=NULL;} /* TRIPLO19_JAO_2026_12_28 */\n"
          " if(quem==11&&extraPv11){C2D_SpriteSheetFree(extraPv11);extraPv11=NULL;} /* TRIPLO19_PV_2026_12_28 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>3241)return; /* TRIPLO19_JAO_2026_12_28 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>3265)return; /* TRIPLO19_PV_2026_12_28 */")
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
    print(f"3ds: 24 poses extra pv11, gfx.zip {len(entradas)} "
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
    if "TRIPLO19_PV_2026_12_28" in src and manifesto_p.exists():
        print("r36s: POSE_XPV19 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/paulo-vitor-pv/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 2622, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[2551\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 2551, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 2622 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 2622, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XPV19_" + pose[5:].upper()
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
        tela, fator = encaixar(MOB / "pv/skin1" / f"{pose}.png",
                               molde, frac_ref)
        if tela.size != (bw, bh):
            tela = tela.resize((bw, bh), Image.LANCZOS)
        arq = "extra_" + pose + ".png"
        tela.save(destino / arq, optimize=True)
        registros.append({"pose": pose, "token": token,
                          "pose_idx": 2622 + i, "arquivo": arq,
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

    troca("#define NPOSE 2622 /* TRIPLO19_JAO_2026_12_28: +24 poses j19_* do Jao */",
          "#define NPOSE 2646 /* TRIPLO19_PV_2026_12_28: "
          "+24 poses pv19_* do PV */")
    troca("POSE_XJ19_ESQUIVA_VOLTA };",
          "POSE_XJ19_ESQUIVA_VOLTA, /* TRIPLO19_PV_2026_12_28 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_j19_esquiva_volta"\n};',
          '"extra_j19_esquiva_volta",'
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
    troca("static const int BASE_B[2551]={",
          "static const int BASE_B[2575]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<2622?BASE_B[pose-71]:pose; /* TRIPLO19_JAO_2026_12_28 */",
          "return pose>=71&&pose<2646?BASE_B[pose-71]:pose; /* TRIPLO19_PV_2026_12_28 */")
    troca("    case POSE_XJ19_ESQUIVA_VOLTA: return !(ch==6);",
          "    case POSE_XJ19_ESQUIVA_VOLTA: return !(ch==6);\n"
          "    /* TRIPLO19_PV_2026_12_28: POSE_XPV19_* so no PV */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==10);")
    src = src.replace("#define TEX_MAX 3017 /* TRIPLO19_JAO_2026_12_28: pior par 2622+395=3017 */",
                      "#define TEX_MAX 3041 /* TRIPLO19_PV_2026_12_28: pior par 2646+395=3041 */")
    src = src.replace("TEX_MAX!=3017", "TEX_MAX!=3041")
    src = src.replace("texTotal!=3017", "texTotal!=3041")
    src = src.replace("NPOSE+395!=3017", "NPOSE+395!=3041")
    src = src.replace("NCHAR*NPOSE!=28842", "NCHAR*NPOSE!=29106")
    src = src.replace("NPOSE!=2622", "NPOSE!=2646")
    src = src.replace("conta[0]!=2622", "conta[0]!=2646")
    src = src.replace("2622+395>TEX_MAX", "2646+395>TEX_MAX")
    src = src.replace("proprias+golpes+2551!=NPOSE", "proprias+golpes+2575!=NPOSE")
    src = src.replace("for(p2=2406;p2<NPOSE;p2++) /* TRIPLO19_JAO_2026_12_28: cache enche teto 3017 */", "for(p2=2430;p2<NPOSE;p2++) /* TRIPLO19_PV_2026_12_28: cache enche teto 3041 */")
    src = src.replace('"2.353.0"', '"2.354.0"')
    src = src.replace("ultima!=2621", "ultima!=2645")
    src = src.replace("tHit!=20 /* TRIPLO19_JAO_2026_12_28 j19 apanhar_aereo base repetida, pino mantido */", "tHit!=20 /* TRIPLO19_PV_2026_12_28 pv19 apanhar_aereo base repetida, pino mantido */ /* TRIPLO19_JAO_2026_12_28 j19 apanhar_aereo base repetida, pino mantido */")
    troca('#define VERSAO "2.354.0"',
          '#define VERSAO "2.354.0" /* TRIPLO19_PV_2026_12_28: '
          '24 poses pv19_* do PV viram POSE_XPV19_* '
          'com PNG proprio paulo-vitor-pv, token trocado em clip proprio/vizinho '
          '(declarados), PV 432->456, '
          'ticks/caixas intactos; Jhonatan fora; local '
          'sem subir ainda, nao pronto */')
    # pinos conta[0]/ultima genericos acima cobrem o total; espelho PV conferido no make teste
    main_p.write_text(src)
    man = {"data": "2026-12-28", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses POSE_XPV19 do PV")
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
