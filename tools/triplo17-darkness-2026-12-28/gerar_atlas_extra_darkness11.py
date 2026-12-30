"""Atlas extra darkness11 -- triplo17 Darkness 2026-12-28 (local, sem subir).
24 dk17_* em extra_darkness11 rgba5551 frames 2474-2497 FR_XD11, dono 0;
so par solo/selecao, fallback equivalente. R36S NPOSE 1854->1878
POSE_XD17_* PNG proprio guigo. Clips proprios/genericos/vizinhos declarados. Ticks/caixas intactos, nada apagado, copia sem
duplicar. 73%/27%, Jhonatan fora."""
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
 ("dk17_rekka2_prep_garras", "CLIP_DARK_SOCO_TICK_Q", "CLIP_GARRA_DARK2"),
 ("dk17_rekka2_volta_garras", "CLIP_DARK_SOCO_TICK_Q", "CLIP_GARRA_DARK2"),
 ("dk17_rekka3_prep_garras", "CLIP_DARK_CHUTE_TICK_Q", "CLIP_GARRA_DARK3"),
 ("dk17_rekka3_volta_garras", "CLIP_DARK_CHUTE_TICK_Q", "CLIP_GARRA_DARK3"),
 ("dk17_recuo_prep_garras", "CLIP_DARK_DASH_TRAS_TICK_Q", "CLIP_IDLE_DARK"),
 ("dk17_recuo_volta_garras", "CLIP_DARK_CORRER_TICK_Q", "CLIP_IDLE_DARK"),
 ("dk17_teleporte_prep_garras", "CLIP_DARK_ESQUIVA_TICK_Q", "CLIP_IDLE_DARK"),
 ("dk17_teleporte_volta_garras", "CLIP_DARK_ESQUIVA_TICK_Q", "CLIP_ENTRADA_DARK"),
 ("dk17_aerea_prep_garras", "CLIP_DARK_PULAR_TICK_Q", "CLIP_CAIR_AR_DARK"),
 ("dk17_aerea_volta_garras", "CLIP_DARK_PULAR_TICK_Q", "CLIP_CAIR_AR_DARK"),
 ("dk17_aerea_cruzada_prep_garras", "CLIP_DARK_PULAR_TICK_Q", "CLIP_CAIR_AR_DARK"),
 ("dk17_aerea_cruzada_volta_garras", "CLIP_DARK_PULAR_TICK_Q", "CLIP_CAIR_AR_DARK"),
 ("dk17_empurrao_prep_garras", "CLIP_DARK_DASH_FRENTE_TICK_Q", "CLIP_CD_DARK"),
 ("dk17_empurrao_volta_garras", "CLIP_DARK_DASH_FRENTE_TICK_Q", "CLIP_CD_DARK"),
 ("dk17_descendente_prep_garras", "CLIP_DARK_PULAR_TICK_Q", "CLIP_CAIR_AR_DARK"),
 ("dk17_descendente_volta_garras", "CLIP_DARK_PULAR_TICK_Q", "CLIP_CAIR_AR_DARK"),
 ("dk17_vitoria_prep_garras", "CLIP_DARK_VITORIA_TICK_Q", "CLIP_VITORIA_DARK"),
 ("dk17_vitoria_volta_garras", "CLIP_DARK_VITORIA_TICK_Q", "CLIP_VITORIA_DARK"),
 ("dk17_max_prep_garras", "CLIP_DARK_MAX_TICK_Q", "CLIP_SUPER_DARK"),
 ("dk17_max_volta_garras", "CLIP_DARK_MAX_TICK_Q", "CLIP_SUPER_DARK"),
 ("dk17_andar_prep_garras", "CLIP_DARK_ANDAR_TICK_Q", "CLIP_IDLE_DARK"),
 ("dk17_andar_volta_garras", "CLIP_DARK_ANDAR_TICK_Q", "CLIP_IDLE_DARK"),
 ("dk17_tonto_prep_garras", "CLIP_DARK_TONTO_TICK_Q", "CLIP_TONTO_DARK"),
 ("dk17_tonto_volta_garras", "CLIP_DARK_TONTO_TICK_Q", "CLIP_TONTO_DARK"),
]
FRAME0 = 2474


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
    if "TRIPLO17_DARKNESS_2026_12_28" in src and manifesto_p.exists():
        print("3ds: atlas extra darkness11 ja aplicado (idempotente)")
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
        arq = f"extra_darkness11_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_darkness11.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_darkness11_t3x.h").write_text(
        "/* stub atlas extra_darkness11 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_darkness11_t3x[]={0};\n"
        "static const unsigned int extra_darkness11_t3x_size=1;\n")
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
        novo = f"FR_XD11_{i:02d}"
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

    troca('#include "extra_pv8_t3x.h" /* TRIPLO16_PV_2026_12_28 */',
          '#include "extra_pv8_t3x.h" /* TRIPLO16_PV_2026_12_28 */\n'
          '#include "extra_darkness11_t3x.h" /* TRIPLO17_DARKNESS_2026_12_28 */')
    defs = [f"#define FR_XD11_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XPV8_23 2473",
          "#define FR_XPV8_23 2473\n"
          "/* TRIPLO17_DARKNESS_2026_12_28 frames extra 2474-2497 (dk17_* Darkness) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.433.0"',
          '#define VERSAO_JOGO "0.434.0" /* TRIPLO17_DARKNESS_2026_12_28: '
          'atlas novo extra_darkness11 (24 poses dk17_* do Darkness '
          'preparacao/volta de rekka2/rekka3/recuo/teleporte/aereas/empurrao/descendente/vitoria/max/andar/tonto) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Darkness 432->456; '
          'Jhonatan fora; local sem subir, nao pronto */ /* 0.433.0')
    troca("if(frame<0)frame=0;if(frame>2473)frame=2473; /* TRIPLO16_PV_2026_12_28 */",
          "if(frame<0)frame=0;if(frame>2497)frame=2497; /* TRIPLO17_DARKNESS_2026_12_28 */")
    m = re.search(r"static const short EXTRA_EQ\[2168\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 2192
    src = (src[:m.start()] + f"static const short EXTRA_EQ[2192]="
           f"{{{eq_total}}};" + src[m.end():])
    troca("frame<2450?7:11;", "frame<2450?7:frame<2474?11:0;")
    troca("frame<2450?extraJao9:extraPv8;",
          "frame<2450?extraJao9:frame<2474?extraPv8:extraDarkness11;")
    troca("frame<2450?frame-2426:frame-2450;",
          "frame<2450?frame-2426:frame<2474?frame-2450:frame-2474;")
    troca("static C2D_SpriteSheet extraPv8; /* TRIPLO16_PV_2026_12_28 */",
          "static C2D_SpriteSheet extraPv8; /* TRIPLO16_PV_2026_12_28 */\n"
          "static C2D_SpriteSheet extraDarkness11; /* TRIPLO17_DARKNESS_2026_12_28 */")
    troca(" /* TRIPLO16_PV_2026_12_28: pv16_* do PV so residente */\n"
          " if(quer&&atlasResidente[11]&&!extraPv8)\n"
          "  extraPv8=carregarAtlas(extra_pv8_t3x,\n"
          "   extra_pv8_t3x_size);\n"
          " else if(!quer&&extraPv8){\n"
          "  C2D_SpriteSheetFree(extraPv8);extraPv8=NULL;}",
          " /* TRIPLO16_PV_2026_12_28: pv16_* do PV so residente */\n"
          " if(quer&&atlasResidente[11]&&!extraPv8)\n"
          "  extraPv8=carregarAtlas(extra_pv8_t3x,\n"
          "   extra_pv8_t3x_size);\n"
          " else if(!quer&&extraPv8){\n"
          "  C2D_SpriteSheetFree(extraPv8);extraPv8=NULL;}\n"
          " /* TRIPLO17_DARKNESS_2026_12_28: dk17_* do Darkness so residente */\n"
          " if(quer&&atlasResidente[0]&&!extraDarkness11)\n"
          "  extraDarkness11=carregarAtlas(extra_darkness11_t3x,\n"
          "   extra_darkness11_t3x_size);\n"
          " else if(!quer&&extraDarkness11){\n"
          "  C2D_SpriteSheetFree(extraDarkness11);extraDarkness11=NULL;}")
    troca(" if(quem==11&&extraPv8){C2D_SpriteSheetFree(extraPv8);extraPv8=NULL;} /* TRIPLO16_PV_2026_12_28 */",
          " if(quem==11&&extraPv8){C2D_SpriteSheetFree(extraPv8);extraPv8=NULL;} /* TRIPLO16_PV_2026_12_28 */\n"
          " if(quem==0&&extraDarkness11){C2D_SpriteSheetFree(extraDarkness11);extraDarkness11=NULL;} /* TRIPLO17_DARKNESS_2026_12_28 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>2473)return; /* TRIPLO16_PV_2026_12_28 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>2497)return; /* TRIPLO17_DARKNESS_2026_12_28 */")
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
    print(f"3ds: 24 poses extra darkness11, gfx.zip {len(entradas)} "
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
    if "TRIPLO17_DARKNESS_2026_12_28" in src and manifesto_p.exists():
        print("r36s: POSE_XD17 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/guigo/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 1854, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[1783\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 1783, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 1854 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 1854, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XD17_" + pose[5:].upper()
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
                          "pose_idx": 1854 + i, "arquivo": arq,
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

    troca("#define NPOSE 1854 /* TRIPLO16_PV_2026_12_28: +24 poses pv16_* do PV */",
          "#define NPOSE 1878 /* TRIPLO17_DARKNESS_2026_12_28: "
          "+24 poses dk17_* do Darkness */")
    troca("POSE_XPV16_BLOQUEAR_AGACHADO_VOLTA };",
          "POSE_XPV16_BLOQUEAR_AGACHADO_VOLTA, /* TRIPLO17_DARKNESS_2026_12_28 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_pv16_bloquear_agachado_volta"\n};',
          '"extra_pv16_bloquear_agachado_volta",'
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
    troca("static const int BASE_B[1783]={",
          "static const int BASE_B[1807]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<1854?BASE_B[pose-71]:pose;",
          "return pose>=71&&pose<1878?BASE_B[pose-71]:pose;")
    troca("    case POSE_XPV16_BLOQUEAR_AGACHADO_VOLTA: return !(ch==10);",
          "    case POSE_XPV16_BLOQUEAR_AGACHADO_VOLTA: return !(ch==10);\n"
          "    /* TRIPLO17_DARKNESS_2026_12_28: POSE_XD17_* so no Darkness */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==0);")
    src = src.replace("#define TEX_MAX 2177 /* TRIPLO16_PV_2026_12_28: pior par 1854+323=2177 */",
                      "#define TEX_MAX 2201 /* TRIPLO17_DARKNESS_2026_12_28: pior par 1878+323=2201 */")
    src = src.replace("TEX_MAX!=2177", "TEX_MAX!=2201")
    src = src.replace("texTotal!=2177", "texTotal!=2201")
    src = src.replace("NPOSE+323!=2177", "NPOSE+323!=2201")
    src = src.replace("NCHAR*NPOSE!=20394", "NCHAR*NPOSE!=20658")
    src = src.replace("NPOSE!=1854", "NPOSE!=1878")
    src = src.replace("conta[0]!=1854", "conta[0]!=1878")
    src = src.replace("1854+323>TEX_MAX", "1878+323>TEX_MAX")
    src = src.replace("proprias+golpes+1783!=NPOSE", "proprias+golpes+1807!=NPOSE")
    src = src.replace("for(p2=1710;p2<NPOSE;p2++) /* TRIPLO16_PV_2026_12_28: cache enche teto 2177 */", "for(p2=1734;p2<NPOSE;p2++) /* TRIPLO17_DARKNESS_2026_12_28: cache enche teto 2201 */")
    src = src.replace('"2.321.0"', '"2.322.0"')
    src = src.replace("ultima!=1853", "ultima!=1877")
    troca('#define VERSAO "2.322.0"',
          '#define VERSAO "2.322.0" /* TRIPLO17_DARKNESS_2026_12_28: '
          '24 poses dk17_* do Darkness viram POSE_XD17_* '
          'com PNG proprio guigo, token trocado em clip proprio/vizinho '
          '(declarados), Darkness 432->456, '
          'ticks/caixas intactos; Jhonatan fora; local '
          'sem subir, nao pronto */')
    main_p.write_text(src)
    man = {"data": "2026-12-28", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses POSE_XD17 do Darkness")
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
