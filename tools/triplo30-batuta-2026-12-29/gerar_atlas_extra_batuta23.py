#!/usr/bin/env python3
"""Atlas extra batuta23 -- triplo30 Batuta 2026-12-29 (local, sem subir).
24 bt30_* em extra_batuta23 rgba5551 frames 5738-5761 FR_XB23, dono 1;
so par solo/selecao, fallback equivalente. Vizinhos declarados 3DS:
andar/correr no ENTRADA e rolamento no ESQUIVA (clips proprios esgotados);
R36S clips proprios. R36S NPOSE 5118->5142 POSE_XB30_* PNG proprio
rodolpho, so-Batuta ch=1, espelho 611->635.
Ticks/caixas intactos, nada apagado, Sombra sem duplicar. 86%/14%."""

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

# (pose, clip 3DS, clip R36S) vizinhos declarados
POSES = [
 ("bt30_entrada_prep", "CLIP_BATUTA_ENTRADA_TICK_Q", "CLIP_ENTRADA_BATUTA"),
 ("bt30_entrada_volta", "CLIP_BATUTA_ENTRADA_TICK_Q", "CLIP_ENTRADA_BATUTA"),
 ("bt30_idle_prep", "CLIP_BATUTA_IDLE_TICK_Q", "CLIP_IDLE_BATUTA"),
 ("bt30_idle_volta", "CLIP_BATUTA_IDLE_TICK_Q", "CLIP_IDLE_BATUTA"),
 ("bt30_andar_prep", "CLIP_BATUTA_ENTRADA_TICK_Q", "CLIP_ANDAR_BATUTA"),
 ("bt30_andar_volta", "CLIP_BATUTA_ENTRADA_TICK_Q", "CLIP_ANDAR_BATUTA"),
 ("bt30_correr_prep", "CLIP_BATUTA_ENTRADA_TICK_Q", "CLIP_CORRER_BATUTA"),
 ("bt30_correr_volta", "CLIP_BATUTA_ENTRADA_TICK_Q", "CLIP_CORRER_BATUTA"),
 ("bt30_pular_prep", "CLIP_BATUTA_PULAR_TICK_Q", "CLIP_PULO_BATUTA"),
 ("bt30_pular_volta", "CLIP_BATUTA_PULAR_TICK_Q", "CLIP_PULO_BATUTA"),
 ("bt30_dash_frente_prep", "CLIP_BATUTA_DASH_FRENTE_TICK_Q", "CLIP_DASH_FRENTE_BATUTA"),
 ("bt30_dash_frente_volta", "CLIP_BATUTA_DASH_FRENTE_TICK_Q", "CLIP_DASH_FRENTE_BATUTA"),
 ("bt30_dash_tras_prep", "CLIP_BATUTA_DASH_TRAS_TICK_Q", "CLIP_DASH_TRAS_BATUTA"),
 ("bt30_dash_tras_volta", "CLIP_BATUTA_DASH_TRAS_TICK_Q", "CLIP_DASH_TRAS_BATUTA"),
 ("bt30_esquiva_prep", "CLIP_BATUTA_ESQUIVA_TICK_Q", "CLIP_ESQUIVA_BATUTA"),
 ("bt30_esquiva_volta", "CLIP_BATUTA_ESQUIVA_TICK_Q", "CLIP_ESQUIVA_BATUTA"),
 ("bt30_rolamento_prep", "CLIP_BATUTA_ESQUIVA_TICK_Q", "CLIP_ROLAMENTO_BATUTA"),
 ("bt30_rolamento_volta", "CLIP_BATUTA_ESQUIVA_TICK_Q", "CLIP_ROLAMENTO_BATUTA"),
 ("bt30_agachar_prep", "CLIP_BATUTA_AGACHAR_TICK_Q", "CLIP_AGACHADO_BATUTA"),
 ("bt30_agachar_volta", "CLIP_BATUTA_AGACHAR_TICK_Q", "CLIP_AGACHADO_BATUTA"),
 ("bt30_apanhar_prep", "CLIP_BATUTA_APANHAR_TICK_Q", "CLIP_APANHAR_BATUTA"),
 ("bt30_apanhar_volta", "CLIP_BATUTA_APANHAR_TICK_Q", "CLIP_APANHAR_BATUTA"),
 ("bt30_cair_prep", "CLIP_BATUTA_CAIR_CHAO_TICK_Q", "CLIP_CAIR_CHAO_BATUTA"),
 ("bt30_cair_volta", "CLIP_BATUTA_CAIR_CHAO_TICK_Q", "CLIP_CAIR_CHAO_BATUTA"),
]
FRAME0 = 5738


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
    if "TRIPLO30_BATUTA_2026_12_29" in src and manifesto_p.exists():
        print("3ds: atlas extra batuta23 ja aplicado (idempotente)")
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
        arq = f"extra_batuta23_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_batuta23.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_batuta23_t3x.h").write_text(
        "/* stub atlas extra_batuta23 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_batuta23_t3x[]={0};\n"
        "static const unsigned int extra_batuta23_t3x_size=1;\n")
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
        novo = f"FR_XB23_{i:02d}"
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

    troca('#include "extra_darkness23_t3x.h" /* TRIPLO30_DARKNESS_2026_12_29 */',
          '#include "extra_darkness23_t3x.h" /* TRIPLO30_DARKNESS_2026_12_29 */\n'
          '#include "extra_batuta23_t3x.h" /* TRIPLO30_BATUTA_2026_12_29 */')
    defs = [f"#define FR_XB23_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XD23_23 5737",
          "#define FR_XD23_23 5737\n"
          "/* TRIPLO30_BATUTA_2026_12_29 frames extra 5738-5761 (bt30_* Batuta) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.569.0"',
          '#define VERSAO_JOGO "0.570.0" /* TRIPLO30_BATUTA_2026_12_29: '
          'atlas novo extra_batuta23 (24 poses bt30_* do Batuta '
          'prep/volta de entrada/idle/andar/correr/pular/dash_frente/dash_tras/esquiva/rolamento/agachar/apanhar/cair, vizinhos andar/correr no entrada e rolamento no esquiva declarados) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Batuta 720->744 derivados zerados; '
          'Jhonatan fora; local sem subir ainda, nao pronto */ /* 0.569.0')
    troca("if(frame<0)frame=0;if(frame>5737)frame=5737; /* TRIPLO30_DARKNESS_2026_12_29 */",
          "if(frame<0)frame=0;if(frame>5761)frame=5761; /* TRIPLO30_BATUTA_2026_12_29 */")
    m = re.search(r"static const short EXTRA_EQ\[5432\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 5456
    src = (src[:m.start()] + f"static const short EXTRA_EQ[5456]="
           f"{{{eq_total}}};" + src[m.end():])
    src, nch = re.subn(r"frame<5474\?0:frame<5498\?1:frame<5522\?2:frame<5546\?5:frame<5570\?3:frame<5594\?4:frame<5618\?6:frame<5642\?9:frame<5666\?10:frame<5690\?7:frame<5714\?11:0;", r"frame<5474?0:frame<5498?1:frame<5522?2:frame<5546?5:frame<5570?3:frame<5594?4:frame<5618?6:frame<5642?9:frame<5666?10:frame<5690?7:frame<5714?11:frame<5738?0:1;", src, count=1); assert nch == 1, "cadeia dono"
    src, nch = re.subn(r"frame<5474\?extraDarkness22:frame<5498\?extraBatuta22:frame<5522\?extraNuscas21:frame<5546\?extraAlex22:frame<5570\?extraPiu21:frame<5594\?extraMushi20:frame<5618\?extraSombra22:frame<5642\?extraRafael21:frame<5666\?extraGil20:frame<5690\?extraJao21:frame<5714\?extraPv20:extraDarkness23;", r"frame<5474?extraDarkness22:frame<5498?extraBatuta22:frame<5522?extraNuscas21:frame<5546?extraAlex22:frame<5570?extraPiu21:frame<5594?extraMushi20:frame<5618?extraSombra22:frame<5642?extraRafael21:frame<5666?extraGil20:frame<5690?extraJao21:frame<5714?extraPv20:frame<5738?extraDarkness23:extraBatuta23;", src, count=1); assert nch == 1, "cadeia atlas"
    src, nch = re.subn(r"frame<5474\?frame-5450:frame<5498\?frame-5474:frame<5522\?frame-5498:frame<5546\?frame-5522:frame<5570\?frame-5546:frame<5594\?frame-5570:frame<5618\?frame-5594:frame<5642\?frame-5618:frame<5666\?frame-5642:frame<5690\?frame-5666:frame<5714\?frame-5690:frame-5714;", r"frame<5474?frame-5450:frame<5498?frame-5474:frame<5522?frame-5498:frame<5546?frame-5522:frame<5570?frame-5546:frame<5594?frame-5570:frame<5618?frame-5594:frame<5642?frame-5618:frame<5666?frame-5642:frame<5690?frame-5666:frame<5714?frame-5690:frame<5738?frame-5714:frame-5738;", src, count=1); assert nch == 1, "cadeia indice"
    troca("static C2D_SpriteSheet extraDarkness23; /* TRIPLO30_DARKNESS_2026_12_29 */",
          "static C2D_SpriteSheet extraDarkness23; /* TRIPLO30_DARKNESS_2026_12_29 */\n"
          "static C2D_SpriteSheet extraBatuta23; /* TRIPLO30_BATUTA_2026_12_29 */")
    troca(" /* TRIPLO30_DARKNESS_2026_12_29: dk30_* do Darkness so residente */\n"
          " if(quer&&atlasResidente[0]&&!extraDarkness23)\n"
          "  extraDarkness23=carregarAtlas(extra_darkness23_t3x,\n"
          "   extra_darkness23_t3x_size);\n"
          " else if(!quer&&extraDarkness23){\n"
          "  C2D_SpriteSheetFree(extraDarkness23);extraDarkness23=NULL;}",
          " /* TRIPLO30_DARKNESS_2026_12_29: dk30_* do Darkness so residente */\n"
          " if(quer&&atlasResidente[0]&&!extraDarkness23)\n"
          "  extraDarkness23=carregarAtlas(extra_darkness23_t3x,\n"
          "   extra_darkness23_t3x_size);\n"
          " else if(!quer&&extraDarkness23){\n"
          "  C2D_SpriteSheetFree(extraDarkness23);extraDarkness23=NULL;}\n"
          " /* TRIPLO30_BATUTA_2026_12_29: bt30_* do Batuta so residente */\n"
          " if(quer&&atlasResidente[1]&&!extraBatuta23)\n"
          "  extraBatuta23=carregarAtlas(extra_batuta23_t3x,\n"
          "   extra_batuta23_t3x_size);\n"
          " else if(!quer&&extraBatuta23){\n"
          "  C2D_SpriteSheetFree(extraBatuta23);extraBatuta23=NULL;}")
    troca(" if(quem==0&&extraDarkness23){C2D_SpriteSheetFree(extraDarkness23);extraDarkness23=NULL;} /* TRIPLO30_DARKNESS_2026_12_29 */",
          " if(quem==0&&extraDarkness23){C2D_SpriteSheetFree(extraDarkness23);extraDarkness23=NULL;} /* TRIPLO30_DARKNESS_2026_12_29 */\n"
          " if(quem==1&&extraBatuta23){C2D_SpriteSheetFree(extraBatuta23);extraBatuta23=NULL;} /* TRIPLO30_BATUTA_2026_12_29 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>5737)return; /* TRIPLO30_DARKNESS_2026_12_29 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>5761)return; /* TRIPLO30_BATUTA_2026_12_29 */")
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
    print(f"3ds: 24 poses extra batuta23, gfx.zip {len(entradas)} "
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
    if "TRIPLO30_BATUTA_2026_12_29" in src and manifesto_p.exists():
        print("r36s: POSE_XB30 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/rodolpho/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 5118, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[5047]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 5047, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 5118 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 5118, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XB30_" + pose[5:].upper()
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
                          "pose_idx": 5118 + i, "arquivo": arq,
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

    troca("#define NPOSE 5118 /* TRIPLO30_DARKNESS_2026_12_29: +24 poses dk30_* do Darkness */",
          "#define NPOSE 5142 /* TRIPLO30_BATUTA_2026_12_29: "
          "+24 poses bt30_* do Batuta */")
    troca("POSE_XD30_CAIR_VOLTA_GARRAS };",
          "POSE_XD30_CAIR_VOLTA_GARRAS, /* TRIPLO30_BATUTA_2026_12_29 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_dk30_cair_volta_garras"\n};',
          '"extra_dk30_cair_volta_garras",'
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
    troca("static const int BASE_B[5047]={",
          "static const int BASE_B[5071]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<5118?BASE_B[pose-71]:pose; /* TRIPLO30_DARKNESS_2026_12_29 */",
          "return pose>=71&&pose<5142?BASE_B[pose-71]:pose; /* TRIPLO30_BATUTA_2026_12_29 */")
    troca("    case POSE_XD30_CAIR_VOLTA_GARRAS: return !(ch==0);",
          "    case POSE_XD30_CAIR_VOLTA_GARRAS: return !(ch==0);\n"
          "    /* TRIPLO30_BATUTA_2026_12_29: POSE_XB30_* so no Batuta */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==1);")
    src = src.replace("#define TEX_MAX 5753 /* TRIPLO30_DARKNESS_2026_12_29: pior par 5118+635=5753 */",
                      "#define TEX_MAX 5777 /* TRIPLO30_BATUTA_2026_12_29: pior par 5142+635=5777 */ /* TRIPLO30_DARKNESS_2026_12_29: pior par 5118+635=5753 */",1)
    src = src.replace("TEX_MAX!=5753", "TEX_MAX!=5777")
    src = src.replace("texTotal!=5753", "texTotal!=5777")
    src = src.replace("NPOSE+635!=5753", "NPOSE+635!=5777")
    src = src.replace("NPOSE+635!=TEX_MAX", "NPOSE+635!=TEX_MAX")
    src = src.replace("NCHAR*NPOSE!=56298", "NCHAR*NPOSE!=56562")
    src = src.replace("NPOSE!=5118", "NPOSE!=5142")
    src = src.replace("ultima!=5117 /* TRIPLO30_DARKNESS_2026_12_29 */", "ultima!=5141 /* TRIPLO30_BATUTA_2026_12_29 */")
    src = src.replace("conta[0]!=5118", "conta[0]!=5142")
    src = src.replace("espelho Batuta: 611 com arquivo", "espelho Batuta: 635 com arquivo")
    src = src.replace("conta[0]!=611) ok=0; /* espelho Batuta: 635", "conta[0]!=635) ok=0; /* espelho Batuta: 635")
    pass # espelho maximo segue 635 (Nuscas/Alex/Batuta)
    src = src.replace("5046+635>TEX_MAX", "5070+635>TEX_MAX")
    src = src.replace("proprias+golpes+5047!=NPOSE", "proprias+golpes+5071!=NPOSE")
    src = src.replace("for(p2=4662;p2<NPOSE;p2++) /* TRIPLO30_DARKNESS_2026_12_29: cache enche teto 5753 (inicio 4638->4662, espelho maximo segue 635) */", "for(p2=4686;p2<NPOSE;p2++) /* TRIPLO30_BATUTA_2026_12_29: cache enche teto 5777 (inicio 4662->4686, espelho maximo segue 635) */")
    src = src.replace('"2.457.0"', '"2.458.0"')
    troca('#define VERSAO "2.458.0"',
          '#define VERSAO "2.458.0" /* TRIPLO30_BATUTA_2026_12_29: '
          '24 poses bt30_* do Batuta viram POSE_XB30_* '
          'com PNG proprio rodolpho, token trocado nos clips proprios declarados, Batuta 720->744 derivados zerados, so-Batuta ch=1, espelho 611->635, '
          'ticks/caixas intactos; Jhonatan fora; local '
          'sem subir ainda, nao pronto */')
    main_p.write_text(src)
    man = {"data": "2026-12-29", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses POSE_XB30 do Batuta")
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
