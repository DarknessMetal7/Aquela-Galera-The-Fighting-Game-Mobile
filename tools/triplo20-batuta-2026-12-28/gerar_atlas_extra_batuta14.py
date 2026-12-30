"""Atlas extra batuta14 -- triplo20 Batuta 2026-12-28 (local, sem subir).
24 bt20_* em extra_batuta14 rgba5551 frames 3290-3313 FR_XB14, dono 1;
so par solo/selecao, fallback equivalente. R36S NPOSE 2670->2694
POSE_XB20_* PNG proprio rodolpho. Clips proprios/genericos/vizinhos declarados. Ticks/caixas intactos, nada apagado, copia sem
duplicar. 76%/24%, Jhonatan fora."""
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
 ("bt20_max_prep", "CLIP_BATUTA_IDLE_TICK_Q", "CLIP_SUPER_BATUTA"),
 ("bt20_max_volta", "CLIP_BATUTA_IDLE_TICK_Q", "CLIP_SUPER_BATUTA"),
 ("bt20_andar_prep", "CLIP_BATUTA_CORRER_TICK_Q", "CLIP_TAUNT_BATUTA"),
 ("bt20_andar_volta", "CLIP_BATUTA_CORRER_TICK_Q", "CLIP_TAUNT_BATUTA"),
 ("bt20_bloquear_prep", "CLIP_BATUTA_BLOQUEAR_AGACH_TICK_Q", "CLIP_GUARDA_SEG_PE_BATUTA"),
 ("bt20_bloquear_volta", "CLIP_BATUTA_BLOQUEAR_AGACH_TICK_Q", "CLIP_GUARDA_SEG_PE_BATUTA"),
 ("bt20_bloquear_agachado_prep", "CLIP_BATUTA_BLOQUEAR_AGACH_TICK_Q", "CLIP_GUARDA_SEG_BAIXA_BATUTA"),
 ("bt20_bloquear_agachado_volta", "CLIP_BATUTA_BLOQUEAR_AGACH_TICK_Q", "CLIP_GUARDA_SEG_BAIXA_BATUTA"),
 ("bt20_agachar_prep", "CLIP_BATUTA_AGACHAR_TICK_Q", "CLIP_AGACHADO_BATUTA"),
 ("bt20_agachar_volta", "CLIP_BATUTA_BLOQUEAR_AGACH_TICK_Q", "CLIP_AGACHADO_BATUTA"),
 ("bt20_levantar_prep", "CLIP_BATUTA_LEVANTAR_TICK_Q", "CLIP_AGACHADO_BATUTA"),
 ("bt20_levantar_volta", "CLIP_BATUTA_LEVANTAR_TICK_Q", "CLIP_AGACHADO_BATUTA"),
 ("bt20_rec_aerea_prep", "CLIP_BATUTA_QUEDA_PEND_TICK_Q", "CLIP_APANHAR_BAIXO_BATUTA"),
 ("bt20_rec_aerea_volta", "CLIP_BATUTA_QUEDA_PEND_TICK_Q", "CLIP_APANHAR_BAIXO_BATUTA"),
 ("bt20_virar_corrida_prep", "CLIP_BATUTA_CORRER_TICK_Q", "CLIP_TAUNT_BATUTA"),
 ("bt20_virar_corrida_volta", "CLIP_BATUTA_CORRER_TICK_Q", "CLIP_TAUNT_BATUTA"),
 ("bt20_descer_defesa_prep", "CLIP_BATUTA_BLOQUEAR_AGACH_TICK_Q", "CLIP_GUARDA_SEG_BAIXA_BATUTA"),
 ("bt20_descer_defesa_volta", "CLIP_BATUTA_BLOQUEAR_AGACH_TICK_Q", "CLIP_GUARDA_SEG_BAIXA_BATUTA"),
 ("bt20_subir_defesa_prep", "CLIP_BATUTA_IDLE_TICK_Q", "CLIP_TAUNT_BATUTA"),
 ("bt20_subir_defesa_volta", "CLIP_BATUTA_IDLE_TICK_Q", "CLIP_TAUNT_BATUTA"),
 ("bt20_pouso_corrida_prep", "CLIP_BATUTA_CORRER_TICK_Q", "CLIP_TAUNT_BATUTA"),
 ("bt20_pouso_corrida_volta", "CLIP_BATUTA_CORRER_TICK_Q", "CLIP_TAUNT_BATUTA"),
 ("bt20_sair_guarda_agachado_prep", "CLIP_BATUTA_IDLE_TICK_Q", "CLIP_GUARDA_SEG_BAIXA_BATUTA"),
 ("bt20_sair_guarda_agachado_volta", "CLIP_BATUTA_IDLE_TICK_Q", "CLIP_GUARDA_SEG_BAIXA_BATUTA"),
]
FRAME0 = 3290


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
    if "TRIPLO20_BATUTA_2026_12_28" in src and manifesto_p.exists():
        print("3ds: atlas extra batuta14 ja aplicado (idempotente)")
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
        arq = f"extra_batuta14_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_batuta14.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_batuta14_t3x.h").write_text(
        "/* stub atlas extra_batuta14 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_batuta14_t3x[]={0};\n"
        "static const unsigned int extra_batuta14_t3x_size=1;\n")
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
        novo = f"FR_XB14_{i:02d}"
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

    troca('#include "extra_darkness14_t3x.h" /* TRIPLO20_DARKNESS_2026_12_28 */',
          '#include "extra_darkness14_t3x.h" /* TRIPLO20_DARKNESS_2026_12_28 */\n'
          '#include "extra_batuta14_t3x.h" /* TRIPLO20_BATUTA_2026_12_28 */')
    defs = [f"#define FR_XB14_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XD14_23 3289",
          "#define FR_XD14_23 3289\n"
          "/* TRIPLO20_BATUTA_2026_12_28 frames extra 3290-3313 (bt20_* Batuta) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.467.0"',
          '#define VERSAO_JOGO "0.468.0" /* TRIPLO20_BATUTA_2026_12_28: '
          'atlas novo extra_batuta14 (24 poses bt20_* do Batuta '
          'preparacao/volta de max/andar/bloquear/bloquear_agachado/agachar/levantar/rec_aerea/virar_corrida/descer_defesa/subir_defesa/pouso_corrida/sair_guarda_agachado, vizinhos declarados) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Batuta 504->528; '
          'Jhonatan fora; local sem subir ainda, nao pronto */ /* 0.467.0')
    troca("if(frame<0)frame=0;if(frame>3289)frame=3289; /* TRIPLO20_DARKNESS_2026_12_28 */",
          "if(frame<0)frame=0;if(frame>3313)frame=3313; /* TRIPLO20_BATUTA_2026_12_28 */")
    m = re.search(r"static const short EXTRA_EQ\[2984\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 3008
    src = (src[:m.start()] + f"static const short EXTRA_EQ[3008]="
           f"{{{eq_total}}};" + src[m.end():])
    src, nch = re.subn(r"(frame<3266\?11:)0;", r"\g<1>frame<3290?0:1;", src, count=1); assert nch == 1, "cadeia dono"
    src, nch = re.subn(r"(frame<3266\?extraPv11:)extraDarkness14;", r"\g<1>frame<3290?extraDarkness14:extraBatuta14;", src, count=1); assert nch == 1, "cadeia atlas"
    src, nch = re.subn(r"(frame<3266\?frame-3242:)frame-3266;", r"\g<1>frame<3290?frame-3266:frame-3290;", src, count=1); assert nch == 1, "cadeia indice"
    troca("static C2D_SpriteSheet extraPv11; /* TRIPLO19_PV_2026_12_28 */",
          "static C2D_SpriteSheet extraPv11; /* TRIPLO19_PV_2026_12_28 */\n"
          "static C2D_SpriteSheet extraDarkness14; /* TRIPLO20_DARKNESS_2026_12_28 */")
    troca(" /* TRIPLO20_DARKNESS_2026_12_28: dk20_* do Darkness so residente */\n"
          " if(quer&&atlasResidente[0]&&!extraDarkness14)\n"
          "  extraDarkness14=carregarAtlas(extra_darkness14_t3x,\n"
          "   extra_darkness14_t3x_size);\n"
          " else if(!quer&&extraDarkness14){\n"
          "  C2D_SpriteSheetFree(extraDarkness14);extraDarkness14=NULL;}",
          " /* TRIPLO20_DARKNESS_2026_12_28: dk20_* do Darkness so residente */\n"
          " if(quer&&atlasResidente[0]&&!extraDarkness14)\n"
          "  extraDarkness14=carregarAtlas(extra_darkness14_t3x,\n"
          "   extra_darkness14_t3x_size);\n"
          " else if(!quer&&extraDarkness14){\n"
          "  C2D_SpriteSheetFree(extraDarkness14);extraDarkness14=NULL;}\n"
          " /* TRIPLO20_BATUTA_2026_12_28: bt20_* do Batuta so residente */\n"
          " if(quer&&atlasResidente[1]&&!extraBatuta14)\n"
          "  extraBatuta14=carregarAtlas(extra_batuta14_t3x,\n"
          "   extra_batuta14_t3x_size);\n"
          " else if(!quer&&extraBatuta14){\n"
          "  C2D_SpriteSheetFree(extraBatuta14);extraBatuta14=NULL;}")
    troca(" if(quem==11&&extraPv11){C2D_SpriteSheetFree(extraPv11);extraPv11=NULL;} /* TRIPLO19_PV_2026_12_28 */",
          " if(quem==11&&extraPv11){C2D_SpriteSheetFree(extraPv11);extraPv11=NULL;} /* TRIPLO19_PV_2026_12_28 */\n"
          " if(quem==0&&extraDarkness14){C2D_SpriteSheetFree(extraDarkness14);extraDarkness14=NULL;} /* TRIPLO20_DARKNESS_2026_12_28 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>3289)return; /* TRIPLO20_DARKNESS_2026_12_28 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>3313)return; /* TRIPLO20_BATUTA_2026_12_28 */")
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
    print(f"3ds: 24 poses extra batuta14, gfx.zip {len(entradas)} "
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
    if "TRIPLO20_BATUTA_2026_12_28" in src and manifesto_p.exists():
        print("r36s: POSE_XB20 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/rodolpho/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 2670, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[2599\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 2599, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 2670 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 2670, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XB20_" + pose[5:].upper()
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
                          "pose_idx": 2670 + i, "arquivo": arq,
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

    troca("#define NPOSE 2670 /* TRIPLO20_DARKNESS_2026_12_28: +24 poses dk20_* do Darkness */",
          "#define NPOSE 2694 /* TRIPLO20_BATUTA_2026_12_28: "
          "+24 poses bt20_* do Batuta */")
    troca("POSE_XD20_SAIR_GUARDA_AGACHADO_VOLTA_GARRAS };",
          "POSE_XD20_SAIR_GUARDA_AGACHADO_VOLTA_GARRAS, /* TRIPLO20_BATUTA_2026_12_28 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_dk20_sair_guarda_agachado_volta_garras"\n};',
          '"extra_dk20_sair_guarda_agachado_volta_garras",'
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
    troca("static const int BASE_B[2599]={",
          "static const int BASE_B[2623]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<2670?BASE_B[pose-71]:pose;",
          "return pose>=71&&pose<2694?BASE_B[pose-71]:pose; /* TRIPLO20_BATUTA_2026_12_28 */")
    troca("    case POSE_XD20_SAIR_GUARDA_AGACHADO_VOLTA_GARRAS: return !(ch==0);",
          "    case POSE_XD20_SAIR_GUARDA_AGACHADO_VOLTA_GARRAS: return !(ch==0);\n"
          "    /* TRIPLO20_BATUTA_2026_12_28: POSE_XB20_* so no Batuta */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==1);")
    src = src.replace("#define TEX_MAX 3065 /* TRIPLO20_DARKNESS_2026_12_28: pior par 2670+395=3065 */",
                      "#define TEX_MAX 3113 /* TRIPLO20_BATUTA_2026_12_28: pior par 2694+419=3113 */")
    src = src.replace("TEX_MAX!=3065", "TEX_MAX!=3113")
    src = src.replace("texTotal!=3065", "texTotal!=3113")
    src = src.replace("NPOSE+395!=3065", "NPOSE+419!=3113")
    src = src.replace("NCHAR*NPOSE!=29370", "NCHAR*NPOSE!=29634")
    src = src.replace("NPOSE!=2670", "NPOSE!=2694")
    src = src.replace("conta[0]!=2670", "conta[0]!=2694")
    src = src.replace("2670+395>TEX_MAX", "2694+419>TEX_MAX")
    src = src.replace("proprias+golpes+2599!=NPOSE", "proprias+golpes+2623!=NPOSE")
    src = src.replace("for(p2=2454;p2<NPOSE;p2++) /* TRIPLO20_DARKNESS_2026_12_28: cache enche teto 3065 */", "for(p2=2454;p2<NPOSE;p2++) /* TRIPLO20_BATUTA_2026_12_28: cache enche teto 3113 */")
    src = src.replace('"2.355.0"', '"2.356.0"')
    src = src.replace("ultima!=2669", "ultima!=2693")
    src = src.replace("tHit!=20 /* TRIPLO20_DARKNESS_2026_12_28 dk20 bloquear base repetida, pino mantido */", "tHit!=20 /* TRIPLO20_BATUTA_2026_12_28 bt20 bloquear base repetida, pino mantido */ /* TRIPLO20_DARKNESS_2026_12_28 dk20 bloquear base repetida, pino mantido */")
    troca('#define VERSAO "2.356.0"',
          '#define VERSAO "2.356.0" /* TRIPLO20_BATUTA_2026_12_28: '
          '24 poses bt20_* do Batuta viram POSE_XB20_* '
          'com PNG proprio rodolpho, token trocado em clip proprio/vizinho '
          '(declarados), Batuta 504->528, '
          'ticks/caixas intactos; Jhonatan fora; local '
          'sem subir ainda, nao pronto */')
    src = src.replace("if(conta[0]!=395) ok=0; /* espelho Batuta: 395 com arquivo (179+24 bt11+24 bt12+24 bt13+24 bt14+24 bt15+24 bt16+24 bt17+24 bt18+24 bt19) TRIPLO19_BATUTA_2026_12_28 */","if(conta[0]!=419) ok=0; /* espelho Batuta: 419 com arquivo (179+24 bt11+24 bt12+24 bt13+24 bt14+24 bt15+24 bt16+24 bt17+24 bt18+24 bt19+24 bt20) TRIPLO20_BATUTA_2026_12_28 */")
    src = src.replace("p2<(c2?395:NPOSE) /* TRIPLO19_BATUTA_2026_12_28 espelho Batuta 395 */","p2<(c2?419:NPOSE) /* TRIPLO20_BATUTA_2026_12_28 espelho Batuta 419 */")
    src = src.replace("NPOSE+395","NPOSE+419")
    main_p.write_text(src)
    man = {"data": "2026-12-28", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses POSE_XB20 do Batuta")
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
