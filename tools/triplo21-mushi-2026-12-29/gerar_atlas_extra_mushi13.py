"""Atlas extra mushi13 -- triplo21 Mushi 2026-12-29 (local, sem subir).
24 mu21_* em extra_mushi13 rgba5551 frames 3650-3673 FR_XMU13, dono 4;
so par solo/selecao, fallback equivalente. R36S NPOSE 3030->3054
POSE_XMU21_* PNG proprio mushi. Clips proprios/genericos/vizinhos declarados. Ticks/caixas intactos, nada apagado, copia sem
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
 ('mu21_taunt_prep', 'CLIP_MUSHI_TAUNT_TICK_Q', 'CLIP_TAUNT_MUSHI'),
 ('mu21_taunt_volta', 'CLIP_MUSHI_TAUNT_TICK_Q', 'CLIP_TAUNT_MUSHI'),
 ('mu21_vitoria_prep', 'CLIP_MUSHI_VITORIA_TICK_Q', 'CLIP_VITORIA_MUSHI'),
 ('mu21_vitoria_volta', 'CLIP_MUSHI_VITORIA_TICK_Q', 'CLIP_VITORIA_MUSHI'),
 ('mu21_apanhar_aereo_prep', 'CLIP_MUSHI_APANH_AR_TICK_Q', 'CLIP_APANHAR_AEREO_MUSHI'),
 ('mu21_apanhar_aereo_volta', 'CLIP_MUSHI_APANH_AR_TICK_Q', 'CLIP_APANHAR_AEREO_MUSHI'),
 ('mu21_tonto_prep', 'CLIP_MUSHI_TONTO_TICK_Q', 'CLIP_TONTO_MUSHI'),
 ('mu21_tonto_volta', 'CLIP_MUSHI_TONTO_TICK_Q', 'CLIP_TONTO_MUSHI'),
 ('mu21_cair_prep', 'CLIP_MUSHI_CAIR_CHAO_TICK_Q', 'CLIP_CAIR_CHAO_MUSHI'),
 ('mu21_cair_volta', 'CLIP_MUSHI_CAIR_CHAO_TICK_Q', 'CLIP_CAIR_CHAO_MUSHI'),
 ('mu21_rolamento_prep', 'CLIP_MUSHI_ROLAMENTO_TICK_Q', 'CLIP_ROLAMENTO_MUSHI'),
 ('mu21_rolamento_volta', 'CLIP_MUSHI_ROLAMENTO_TICK_Q', 'CLIP_ROLAMENTO_MUSHI'),
 ('mu21_esquiva_prep', 'CLIP_MUSHI_ESQUIVA_TICK_Q', 'CLIP_ESQUIVA_MUSHI'),
 ('mu21_esquiva_volta', 'CLIP_MUSHI_ESQUIVA_TICK_Q', 'CLIP_ESQUIVA_MUSHI'),
 ('mu21_andar_tras_prep', 'CLIP_MUSHI_DASH_TRAS_TICK_Q', 'CLIP_ANDAR_MUSHI'),
 ('mu21_andar_tras_volta', 'CLIP_MUSHI_DASH_TRAS_TICK_Q', 'CLIP_ANDAR_MUSHI'),
 ('mu21_impacto_guarda_prep', 'CLIP_MUSHI_BLOQUEAR_TICK_Q', 'CLIP_GUARDA_SEG_PE_MUSHI'),
 ('mu21_impacto_guarda_volta', 'CLIP_MUSHI_BLOQ_TROCA_TICK_Q', 'CLIP_GUARDA_SEG_PE_MUSHI'),
 ('mu21_impacto_guarda_agachado_prep', 'CLIP_MUSHI_BLOQUEAR_AGACH_TICK_Q', 'CLIP_GUARDA_SEG_BAIXA_MUSHI'),
 ('mu21_impacto_guarda_agachado_volta', 'CLIP_MUSHI_AGACHAR_TICK_Q', 'CLIP_GUARDA_SEG_BAIXA_MUSHI'),
 ('mu21_derrota_prep', 'CLIP_MUSHI_CAIR_KO_TICK_Q', 'CLIP_DERROTA_MUSHI'),
 ('mu21_derrota_volta', 'CLIP_MUSHI_CAIR_KO_TICK_Q', 'CLIP_DERROTA_MUSHI'),
 ('mu21_sair_guarda_prep', 'CLIP_MUSHI_IDLE_TICK_Q', 'CLIP_GUARDA_SAIDA_MUSHI'),
 ('mu21_sair_guarda_volta', 'CLIP_MUSHI_IDLE_TICK_Q', 'CLIP_GUARDA_SAIDA_MUSHI'),
]
FRAME0 = 3650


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
    if "TRIPLO21_MUSHI_2026_12_29" in src and manifesto_p.exists():
        print("3ds: atlas extra mushi13 ja aplicado (idempotente)")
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
        tela, fator = encaixar(MOB / "mushi/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_mushi13_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_mushi13.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_mushi13_t3x.h").write_text(
        "/* stub atlas extra_mushi13 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_mushi13_t3x[]={0};\n"
        "static const unsigned int extra_mushi13_t3x_size=1;\n")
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
        novo = f"FR_XMU13_{i:02d}"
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

    troca('#include "extra_piu14_t3x.h" /* TRIPLO21_PIU_2026_12_29 */',
          '#include "extra_piu14_t3x.h" /* TRIPLO21_PIU_2026_12_29 */\n'
          '#include "extra_mushi13_t3x.h" /* TRIPLO21_MUSHI_2026_12_29 */')
    defs = [f"#define FR_XMU13_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XP14_23 3649",
          "#define FR_XP14_23 3649\n"
          "/* TRIPLO21_MUSHI_2026_12_29 frames extra 3650-3673 (mu21_* Mushi) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.482.0"',
          '#define VERSAO_JOGO "0.483.0" /* TRIPLO21_MUSHI_2026_12_29: '
          'atlas novo extra_mushi13 (24 poses mu21_* do Mushi '
          'preparacao/volta de taunt/vitoria/apanhar_aereo/tonto/cair/rolamento/esquiva/andar_tras/impacto_guarda/impacto_guarda_agachado/derrota/sair_guarda, vizinhos declarados) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Mushi 480->504; '
          'Jhonatan fora; local sem subir ainda, nao pronto */ /* 0.481.0')
    troca("if(frame<0)frame=0;if(frame>3649)frame=3649; /* TRIPLO21_PIU_2026_12_29 */",
          "if(frame<0)frame=0;if(frame>3673)frame=3673; /* TRIPLO21_MUSHI_2026_12_29 */")
    m = re.search(r"static const short EXTRA_EQ\[3344\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 3368
    src = (src[:m.start()] + f"static const short EXTRA_EQ[3368]="
           f"{{{eq_total}}};" + src[m.end():])
    src, nch = re.subn(r"(frame<3626\?5:)3;", r"\g<1>frame<3650?3:4;", src, count=1); assert nch == 1, "cadeia dono"
    src, nch = re.subn(r"(frame<3626\?extraAlex14:)extraPiu14;", r"\g<1>frame<3650?extraPiu14:extraMushi13;", src, count=1); assert nch == 1, "cadeia atlas"
    src, nch = re.subn(r"(frame<3626\?frame-3602:)frame-3626;", r"\g<1>frame<3650?frame-3626:frame-3650;", src, count=1); assert nch == 1, "cadeia indice"
    troca("static C2D_SpriteSheet extraPiu14; /* TRIPLO21_PIU_2026_12_29 */",
          "static C2D_SpriteSheet extraPiu14; /* TRIPLO21_PIU_2026_12_29 */\n"
          "static C2D_SpriteSheet extraMushi13; /* TRIPLO21_MUSHI_2026_12_29 */")
    troca(" /* TRIPLO21_PIU_2026_12_29: p21_* do Piu so residente */\n"
          " if(quer&&atlasResidente[3]&&!extraPiu14)\n"
          "  extraPiu14=carregarAtlas(extra_piu14_t3x,\n"
          "   extra_piu14_t3x_size);\n"
          " else if(!quer&&extraPiu14){\n"
          "  C2D_SpriteSheetFree(extraPiu14);extraPiu14=NULL;}",
          " /* TRIPLO21_PIU_2026_12_29: p21_* do Piu so residente */\n"
          " if(quer&&atlasResidente[3]&&!extraPiu14)\n"
          "  extraPiu14=carregarAtlas(extra_piu14_t3x,\n"
          "   extra_piu14_t3x_size);\n"
          " else if(!quer&&extraPiu14){\n"
          "  C2D_SpriteSheetFree(extraPiu14);extraPiu14=NULL;}\n"
          " /* TRIPLO21_MUSHI_2026_12_29: mu21_* do Mushi so residente */\n"
          " if(quer&&atlasResidente[4]&&!extraMushi13)\n"
          "  extraMushi13=carregarAtlas(extra_mushi13_t3x,\n"
          "   extra_mushi13_t3x_size);\n"
          " else if(!quer&&extraMushi13){\n"
          "  C2D_SpriteSheetFree(extraMushi13);extraMushi13=NULL;}")
    troca(" if(quem==3&&extraPiu14){C2D_SpriteSheetFree(extraPiu14);extraPiu14=NULL;} /* TRIPLO21_PIU_2026_12_29 */",
          " if(quem==3&&extraPiu14){C2D_SpriteSheetFree(extraPiu14);extraPiu14=NULL;} /* TRIPLO21_PIU_2026_12_29 */\n"
          " if(quem==4&&extraMushi13){C2D_SpriteSheetFree(extraMushi13);extraMushi13=NULL;} /* TRIPLO21_MUSHI_2026_12_29 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>3649)return; /* TRIPLO21_PIU_2026_12_29 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>3673)return; /* TRIPLO21_MUSHI_2026_12_29 */")
    # corrigido no caminho: residente do Alex carregava extraPiu14
    troca(" /* TRIPLO21_ALEX_2026_12_29: a21_* do Alex so residente */\n"
          " if(quer&&atlasResidente[2]&&!extraPiu14)\n"
          "  extraPiu14=carregarAtlas(extra_piu14_t3x,\n"
          "   extra_piu14_t3x_size);\n"
          " else if(!quer&&extraPiu14){\n"
          "  C2D_SpriteSheetFree(extraPiu14);extraPiu14=NULL;}",
          " /* TRIPLO21_ALEX_2026_12_29: a21_* do Alex so residente */\n"
          " if(quer&&atlasResidente[5]&&!extraAlex14)\n"
          "  extraAlex14=carregarAtlas(extra_alex14_t3x,\n"
          "   extra_alex14_t3x_size);\n"
          " else if(!quer&&extraAlex14){\n"
          "  C2D_SpriteSheetFree(extraAlex14);extraAlex14=NULL;}")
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
    man = {"data": "2026-12-29", "plataforma": "3ds", "total": 24,
           "gfx_entradas": len(entradas), "gfx_bytes": len(dados),
           "gfx_sha256": sha, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"3ds: 24 poses extra mushi13, gfx.zip {len(entradas)} "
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
    if "TRIPLO21_MUSHI_2026_12_29" in src and manifesto_p.exists():
        print("r36s: POSE_XMU21 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/mushi/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 3030, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[2959\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 2959, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 3030 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 3030, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XMU21_" + pose[5:].upper()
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
        tela, fator = encaixar(MOB / "mushi/skin1" / f"{pose}.png",
                               molde, frac_ref)
        if tela.size != (bw, bh):
            tela = tela.resize((bw, bh), Image.LANCZOS)
        arq = "extra_" + pose + ".png"
        tela.save(destino / arq, optimize=True)
        registros.append({"pose": pose, "token": token,
                          "pose_idx": 3030 + i, "arquivo": arq,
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

    troca("#define NPOSE 3030 /* TRIPLO21_PIU_2026_12_29: +24 poses p21_* do Piu */",
          "#define NPOSE 3054 /* TRIPLO21_MUSHI_2026_12_29: "
          "+24 poses mu21_* do Mushi */")
    troca("POSE_XP21_SAIR_GUARDA_VOLTA };",
          "POSE_XP21_SAIR_GUARDA_VOLTA, /* TRIPLO21_MUSHI_2026_12_29 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_p21_sair_guarda_volta"\n};',
          '"extra_p21_sair_guarda_volta",'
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
    troca("static const int BASE_B[2959]={",
          "static const int BASE_B[2983]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<3030?BASE_B[pose-71]:pose; /* TRIPLO21_PIU_2026_12_29 */",
          "return pose>=71&&pose<3054?BASE_B[pose-71]:pose; /* TRIPLO21_MUSHI_2026_12_29 */")
    troca("    case POSE_XP21_SAIR_GUARDA_VOLTA: return !(ch==3||ch==9);",
          "    case POSE_XP21_SAIR_GUARDA_VOLTA: return !(ch==3||ch==9);\n"
          "    /* TRIPLO21_MUSHI_2026_12_29: POSE_XMU21_* so no Mushi */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==4||ch==9);")
    src = src.replace("#define TEX_MAX 3473 /* TRIPLO21_PIU_2026_12_29: pior par 3030+443=3473 */",
                      "#define TEX_MAX 3497 /* TRIPLO21_MUSHI_2026_12_29: pior par 3054+443=3497 */")
    src = src.replace("TEX_MAX!=3473", "TEX_MAX!=3497")
    src = src.replace("texTotal!=3473", "texTotal!=3497")
    src = src.replace("NPOSE+443!=3473", "NPOSE+443!=3497")
    src = src.replace("NCHAR*NPOSE!=33330", "NCHAR*NPOSE!=33594")
    src = src.replace("NPOSE!=3030", "NPOSE!=3054")
    src = src.replace("conta[0]!=3030", "conta[0]!=3054")
    src = src.replace("3030+443>TEX_MAX", "3054+443>TEX_MAX")
    src = src.replace("proprias+golpes+2959!=NPOSE", "proprias+golpes+2983!=NPOSE")
    src = src.replace("for(p2=2766;p2<NPOSE;p2++) /* TRIPLO21_PIU_2026_12_29: cache enche teto 3473 */", "for(p2=2790;p2<NPOSE;p2++) /* TRIPLO21_MUSHI_2026_12_29: cache enche teto 3497 */")
    src = src.replace('"2.370.0"', '"2.371.0"')
    src = src.replace("ultima!=3029", "ultima!=3053")
    src = src.replace("tHit!=20 /* TRIPLO20_SOMBRA_2026_12_28", "tHit!=20 /* TRIPLO21_MUSHI_2026_12_29 mu21 impacto guarda base repetida, pino mantido */ /* TRIPLO20_SOMBRA_2026_12_28")
    troca('#define VERSAO "2.371.0"',
          '#define VERSAO "2.371.0" /* TRIPLO21_MUSHI_2026_12_29: '
          '24 poses mu21_* do Mushi viram POSE_XMU21_* '
          'com PNG proprio mushi, token trocado em clip proprio/vizinho '
          '(declarados), Mushi 480->504, '
          'ticks/caixas intactos; Jhonatan fora; local '
          'sem subir ainda, nao pronto */')
    src = src.replace("if(conta[0]!=3030||conta[1]!=419) ok=0; /* Mushi 179+24 mu11+24 mu12+24 mu13+24 mu14+24 mu15+24 mu16+24 mu17+24 mu18+24 mu19+24 mu20 TRIPLO20_MUSHI_2026_12_28 */", "if(conta[0]!=3054||conta[1]!=443) ok=0; /* Mushi 179+24 mu11+24 mu12+24 mu13+24 mu14+24 mu15+24 mu16+24 mu17+24 mu18+24 mu19+24 mu20+24 mu21 TRIPLO21_MUSHI_2026_12_29 */")
    pass # espelho Mushi 419->443 no make teste (conta[0]/ultima genericos atualizados)
    pass # loop c2 ja em 443
    main_p.write_text(src)
    man = {"data": "2026-12-29", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses POSE_XMU21 do Mushi")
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
