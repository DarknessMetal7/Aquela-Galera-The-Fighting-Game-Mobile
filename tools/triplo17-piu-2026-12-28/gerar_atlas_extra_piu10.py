"""Atlas extra piu10 -- triplo17 Piu 2026-12-28 (local, sem subir).
24 p17_* em extra_piu10 rgba5551 frames 2570-2593 FR_XP10, dono 3;
so par solo/selecao, fallback equivalente. R36S NPOSE 1950->1974
POSE_XP17_* PNG proprio piu. Clips proprios/genericos/vizinhos declarados. Ticks/caixas intactos, nada apagado, copia sem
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
 ("p17_rodado_prep", "CLIP_PIU_CHUTE_TICK_Q", "CLIP_CHUTE_PIU"),
 ("p17_rodado_volta", "CLIP_PIU_CHUTE_TICK_Q", "CLIP_CHUTE_PIU"),
 ("p17_agarrao_prep", "CLIP_PIU_AGACHAR_TICK_Q", "CLIP_CD_PIU"),
 ("p17_agarrao_volta", "CLIP_PIU_AGACHAR_TICK_Q", "CLIP_CD_PIU"),
 ("p17_especial_prep", "CLIP_PIU_NOTA_TICK_Q", "CLIP_SUPER_PIU"),
 ("p17_especial_volta", "CLIP_PIU_NOTA_TICK_Q", "CLIP_SUPER_PIU"),
 ("p17_super_prep", "CLIP_PIU_PANDEIRO_TICK_Q", "CLIP_BEAT_PIU"),
 ("p17_super_volta", "CLIP_PIU_PANDEIRO_TICK_Q", "CLIP_BEAT_PIU"),
 ("p17_max_prep", "CLIP_PIU_MAX_TICK_Q", "CLIP_MAX_PIU"),
 ("p17_max_volta", "CLIP_PIU_MAX_TICK_Q", "CLIP_MAX_PIU"),
 ("p17_empurrao_prep", "CLIP_PIU_DASH_FRENTE_TICK_Q", "CLIP_CD_PIU"),
 ("p17_empurrao_volta", "CLIP_PIU_DASH_FRENTE_TICK_Q", "CLIP_CD_PIU"),
 ("p17_recuo_prep", "CLIP_PIU_DASH_TRAS_TICK_Q", "CLIP_DASH_TRAS_PIU"),
 ("p17_recuo_volta", "CLIP_PIU_DASH_TRAS_TICK_Q", "CLIP_DASH_TRAS_PIU"),
 ("p17_aereo_prep", "CLIP_PIU_PULAR_TICK_Q", "CLIP_CAIR_AR_PIU"),
 ("p17_aereo_volta", "CLIP_PIU_PULAR_TICK_Q", "CLIP_CAIR_AR_PIU"),
 ("p17_vitoria_prep", "CLIP_PIU_VITORIA_TICK_Q", "CLIP_VITORIA_PIU"),
 ("p17_vitoria_volta", "CLIP_PIU_VITORIA_TICK_Q", "CLIP_VITORIA_PIU"),
 ("p17_andar_prep", "CLIP_PIU_ANDAR_TICK_Q", "CLIP_IDLE_PIU"),
 ("p17_andar_volta", "CLIP_PIU_ANDAR_TICK_Q", "CLIP_IDLE_PIU"),
 ("p17_tonto_prep", "CLIP_PIU_TONTO_TICK_Q", "CLIP_TONTO_PIU"),
 ("p17_tonto_volta", "CLIP_PIU_TONTO_TICK_Q", "CLIP_TONTO_PIU"),
 ("p17_esquiva_prep", "CLIP_PIU_ESQUIVA_TICK_Q", "CLIP_ESQUIVA_PIU"),
 ("p17_esquiva_volta", "CLIP_PIU_ESQUIVA_TICK_Q", "CLIP_ESQUIVA_PIU"),
]
FRAME0 = 2570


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
    if "TRIPLO17_PIU_2026_12_28" in src and manifesto_p.exists():
        print("3ds: atlas extra piu10 ja aplicado (idempotente)")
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
        tela, fator = encaixar(MOB / "piu/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_piu10_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_piu10.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_piu10_t3x.h").write_text(
        "/* stub atlas extra_piu10 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_piu10_t3x[]={0};\n"
        "static const unsigned int extra_piu10_t3x_size=1;\n")
    # 2) remapear tokens nos clips
    usados = {}
    eq = []
    FALLBACK_3DS = ["CLIP_PIU_AGACHAR_TICK_Q", "CLIP_PIU_VITORIA_TICK_Q",
                    "CLIP_PIU_ANDAR_TICK_Q", "CLIP_PIU_TONTO_TICK_Q",
                    "CLIP_PIU_ESQUIVA_TICK_Q", "CLIP_PIU_CAIR_CHAO_TICK_Q",
                    "CLIP_PIU_LEVANTAR_TICK_Q", "CLIP_PIU_ROLAMENTO_TICK_Q",
                    "CLIP_PIU_REC_AEREA_TICK_Q", "CLIP_PIU_ENTRADA_TICK_Q",
                    "CLIP_PIU_PULAR_TICK_Q", "CLIP_PIU_APANHAR_TICK_Q"]
    for i, (pose, clip0, _cr) in enumerate(POSES):
        clip = clip0; idx = None; m = None; corpo = None; entradas = []
        for cand_clip in [clip0] + [c for c in FALLBACK_3DS if c != clip0]:
            m = re.search(r"(static const ClipQuadro " + cand_clip +
                          r"\[(\d+)\]=\{)(.*?)(\};)", src, re.S)
            assert m, cand_clip
            corpo = m.group(3); entradas = []
            for cm in re.finditer(r"CQ\(([A-Z_0-9]+),([^)]*)\)", corpo):
                args = cm.group(2).split(",")
                sem_hit = [a.strip() for a in args[-4:]] == ["0"] * 4
                entradas.append((cm.group(1), sem_hit, cm.span()))
            idx = escolher_quadro(entradas, usados.setdefault(cand_clip, set()),
                                  (i % 5 + 1) / 6.0)
            if idx is not None:
                clip = cand_clip; break
        assert idx is not None, (pose, clip0)
        usados[clip].add(idx)
        tok, _sh, (a, b) = entradas[idx]
        novo = f"FR_XP10_{i:02d}"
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

    troca('#include "extra_alex10_t3x.h" /* TRIPLO17_ALEX_2026_12_28 */',
          '#include "extra_alex10_t3x.h" /* TRIPLO17_ALEX_2026_12_28 */\n'
          '#include "extra_piu10_t3x.h" /* TRIPLO17_PIU_2026_12_28 */')
    defs = [f"#define FR_XP10_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XA10_23 2569",
          "#define FR_XA10_23 2569\n"
          "/* TRIPLO17_PIU_2026_12_28 frames extra 2570-2593 (p17_* Piu) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.437.0"',
          '#define VERSAO_JOGO "0.438.0" /* TRIPLO17_PIU_2026_12_28: '
          'atlas novo extra_piu10 (24 poses p17_* do Piu '
          'preparacao/volta de rodado/agarrao/especial/super/max/empurrao/recuo/aereo/vitoria/andar/tonto/esquiva) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Piu 384->408; '
          'Jhonatan fora; local sem subir, nao pronto */ /* 0.437.0')
    troca("if(frame<0)frame=0;if(frame>2569)frame=2569; /* TRIPLO17_ALEX_2026_12_28 */",
          "if(frame<0)frame=0;if(frame>2593)frame=2593; /* TRIPLO17_PIU_2026_12_28 */")
    m = re.search(r"static const short EXTRA_EQ\[2264\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 2288
    src = (src[:m.start()] + f"static const short EXTRA_EQ[2288]="
           f"{{{eq_total}}};" + src[m.end():])
    troca("frame<2474?11:frame<2498?0:frame<2522?1:frame<2546?2:5;", "frame<2474?11:frame<2498?0:frame<2522?1:frame<2546?2:frame<2570?5:3;")
    troca("frame<2474?extraPv8:frame<2498?extraDarkness11:frame<2522?extraBatuta11:frame<2546?extraNuscas9:extraAlex10;",
          "frame<2474?extraPv8:frame<2498?extraDarkness11:frame<2522?extraBatuta11:frame<2546?extraNuscas9:frame<2570?extraAlex10:extraPiu10;")
    troca("frame<2474?frame-2450:frame<2498?frame-2474:frame<2522?frame-2498:frame<2546?frame-2522:frame-2546;",
          "frame<2474?frame-2450:frame<2498?frame-2474:frame<2522?frame-2498:frame<2546?frame-2522:frame<2570?frame-2546:frame-2570;")
    troca("static C2D_SpriteSheet extraAlex10; /* TRIPLO17_ALEX_2026_12_28 */",
          "static C2D_SpriteSheet extraAlex10; /* TRIPLO17_ALEX_2026_12_28 */\n"
          "static C2D_SpriteSheet extraPiu10; /* TRIPLO17_PIU_2026_12_28 */")
    troca(" /* TRIPLO17_ALEX_2026_12_28: a17_* do Alex so residente */\n"
          " if(quer&&atlasResidente[5]&&!extraAlex10)\n"
          "  extraAlex10=carregarAtlas(extra_alex10_t3x,\n"
          "   extra_alex10_t3x_size);\n"
          " else if(!quer&&extraAlex10){\n"
          "  C2D_SpriteSheetFree(extraAlex10);extraAlex10=NULL;}",
          " /* TRIPLO17_ALEX_2026_12_28: a17_* do Alex so residente */\n"
          " if(quer&&atlasResidente[5]&&!extraAlex10)\n"
          "  extraAlex10=carregarAtlas(extra_alex10_t3x,\n"
          "   extra_alex10_t3x_size);\n"
          " else if(!quer&&extraAlex10){\n"
          "  C2D_SpriteSheetFree(extraAlex10);extraAlex10=NULL;}\n"
          " /* TRIPLO17_PIU_2026_12_28: p17_* do Piu so residente */\n"
          " if(quer&&atlasResidente[3]&&!extraPiu10)\n"
          "  extraPiu10=carregarAtlas(extra_piu10_t3x,\n"
          "   extra_piu10_t3x_size);\n"
          " else if(!quer&&extraPiu10){\n"
          "  C2D_SpriteSheetFree(extraPiu10);extraPiu10=NULL;}")
    troca(" if(quem==5&&extraAlex10){C2D_SpriteSheetFree(extraAlex10);extraAlex10=NULL;} /* TRIPLO17_ALEX_2026_12_28 */",
          " if(quem==5&&extraAlex10){C2D_SpriteSheetFree(extraAlex10);extraAlex10=NULL;} /* TRIPLO17_ALEX_2026_12_28 */\n"
          " if(quem==3&&extraPiu10){C2D_SpriteSheetFree(extraPiu10);extraPiu10=NULL;} /* TRIPLO17_PIU_2026_12_28 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>2569)return; /* TRIPLO17_ALEX_2026_12_28 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>2593)return; /* TRIPLO17_PIU_2026_12_28 */")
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
    print(f"3ds: 24 poses extra piu10, gfx.zip {len(entradas)} "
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
    if "TRIPLO17_PIU_2026_12_28" in src and manifesto_p.exists():
        print("r36s: POSE_XP17 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/piu/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 1950, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[1879\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 1879, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 1950 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 1950, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XP17_" + pose[4:].upper()
        novos_tokens.append(token)
        FALLBACK_R36S = ["CLIP_AGACHAR_DESCER_PIU", "CLIP_VITORIA_PIU",
                         "CLIP_IDLE_PIU", "CLIP_TONTO_PIU", "CLIP_ESQUIVA_PIU",
                         "CLIP_CAIR_CHAO_PIU", "CLIP_LEVANTAR_PIU",
                         "CLIP_ROLAMENTO_PIU", "CLIP_REC_AEREA_PIU",
                         "CLIP_ENTRADA_PIU", "CLIP_PULO_PIU", "CLIP_APANHAR_PIU"]
        clip0 = clip; idx = None; m = None; corpo = None; entradas = []
        for cand_clip in [clip0] + [c for c in FALLBACK_R36S if c != clip0]:
            m = re.search(r"(static const QuadroClip " + cand_clip +
                          r"\[[^\]]+\]\s*=\s*\{)(.*?)(\};)", src, re.S)
            assert m, cand_clip
            corpo = m.group(2)
            entradas = [(cm.group(1), True, cm.span()) for cm in
                        re.finditer(r"\{(POSE_[A-Z_0-9]+)\s*,", corpo)]
            idx = escolher_quadro(entradas,
                                  usados.setdefault(cand_clip, set()),
                                  (i % 5 + 1) / 6.0)
            if idx is not None:
                clip = cand_clip; break
        assert idx is not None, (pose, clip0)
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
                          "pose_idx": 1950 + i, "arquivo": arq,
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

    troca("#define NPOSE 1950 /* TRIPLO17_ALEX_2026_12_28: +24 poses a17_* do Alex */",
          "#define NPOSE 1974 /* TRIPLO17_PIU_2026_12_28: "
          "+24 poses p17_* do Piu */")
    # ultimo token do enum (n17) + novos
    m_enum = re.search(r"(POSE_XA17_[A-Z_0-9]+) \};", src)
    assert m_enum
    src = src[:m_enum.start()] + m_enum.group(1) + ", /* TRIPLO17_PIU_2026_12_28 */ " + ",".join(novos_tokens) + " };" + src[m_enum.end():]
    m_nome = re.search(r'"extra_a17_[a-z_0-9]+"\n\};', src)
    assert m_nome
    src = src[:m_nome.start()] + m_nome.group(0)[:-3] + "," + ",".join(f'"extra_{r["pose"]}"' for r in registros) + "\n};" + src[m_nome.end():]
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
    troca("static const int BASE_B[1879]={",
          "static const int BASE_B[1903]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<1950?BASE_B[pose-71]:pose;",
          "return pose>=71&&pose<1974?BASE_B[pose-71]:pose;")
    m_case = re.search(r"(    case POSE_XA17_[A-Z_0-9]+: return !\(ch==5\|\|ch==9\);)", src)
    assert m_case
    src = src[:m_case.end()] + "\n    /* TRIPLO17_PIU_2026_12_28: POSE_XP17_* so no Piu */\n" + "\n".join(f"    case {t}:" for t in novos_tokens) + " return !(ch==3||ch==9);" + src[m_case.end():]
    src = src.replace("#define TEX_MAX 2297 /* TRIPLO17_ALEX_2026_12_28: pior par 1950+347=2297 */",
                      "#define TEX_MAX 2321 /* TRIPLO17_PIU_2026_12_28: pior par 1974+347=2321 */")
    src = src.replace("TEX_MAX!=2297", "TEX_MAX!=2321")
    src = src.replace("texTotal!=2297", "texTotal!=2321")
    src = src.replace("NPOSE+347!=2297", "NPOSE+347!=2321")
    src = src.replace("NCHAR*NPOSE!=21450", "NCHAR*NPOSE!=21714")
    src = src.replace("NPOSE!=1950", "NPOSE!=1974")
    src = src.replace("conta[0]!=1950", "conta[0]!=1974")
    src = src.replace("1950+347>TEX_MAX", "1974+347>TEX_MAX")
    src = src.replace("proprias+golpes+1879!=NPOSE", "proprias+golpes+1903!=NPOSE")
    src = src.replace("for(p2=1782;p2<NPOSE;p2++) /* TRIPLO17_ALEX_2026_12_28: cache enche teto 2297 */", "for(p2=1806;p2<NPOSE;p2++) /* TRIPLO17_PIU_2026_12_28: cache enche teto 2321 */")
    src = src.replace('"2.325.0"', '"2.326.0"')
    src = src.replace("ultima!=1949", "ultima!=1973")
    troca('#define VERSAO "2.326.0"',
          '#define VERSAO "2.326.0" /* TRIPLO17_PIU_2026_12_28: '
          '24 poses p17_* do Piu viram POSE_XP17_* '
          'com PNG proprio piu, token trocado em clip proprio/vizinho '
          '(declarados), Piu 384->408, '
          'ticks/caixas intactos; Jhonatan fora; local '
          'sem subir, nao pronto */')
    main_p.write_text(src)
    man = {"data": "2026-12-28", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses POSE_XP17 do Piu")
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
