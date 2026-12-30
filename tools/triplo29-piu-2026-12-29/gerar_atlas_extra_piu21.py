#!/usr/bin/env python3
"""Atlas extra piu21 -- triplo29 Piu 2026-12-29 (local, sem subir).
24 p29_* em extra_piu21 rgba5551 frames 5546-5569 FR_XP21, dono 3;
so par solo/selecao, fallback equivalente. Vizinhos declarados 3DS:
soco/chute/rodado/empurrao/bloquear no ENTRADA, especial no NOTA, derrota no CAIR_KO (clips proprios esgotados, vizinhos declarados);
R36S chute/rodado no CHUTE_BAIXO, especial no BEAT declarados.
R36S NPOSE 4926->4950 POSE_XP29_* PNG proprio piu, so-Piu ch=3/9,
espelho Piu 587->611 (maximo segue 635). Ticks/caixas intactos,
nada apagado, Sombra sem duplicar. 85%/15%."""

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
 ("p29_soco_prep", "CLIP_PIU_ENTRADA_TICK_Q", "CLIP_SOCO_PIU"),
 ("p29_soco_volta", "CLIP_PIU_ENTRADA_TICK_Q", "CLIP_SOCO_PIU"),
 ("p29_chute_prep", "CLIP_PIU_ENTRADA_TICK_Q", "CLIP_CHUTE_BAIXO_PIU"),
 ("p29_chute_volta", "CLIP_PIU_ENTRADA_TICK_Q", "CLIP_CHUTE_BAIXO_PIU"),
 ("p29_rodado_prep", "CLIP_PIU_ENTRADA_TICK_Q", "CLIP_CHUTE_BAIXO_PIU"),
 ("p29_rodado_volta", "CLIP_PIU_ENTRADA_TICK_Q", "CLIP_CHUTE_BAIXO_PIU"),
 ("p29_especial_prep", "CLIP_PIU_NOTA_TICK_Q", "CLIP_BEAT_PIU"),
 ("p29_especial_volta", "CLIP_PIU_NOTA_TICK_Q", "CLIP_BEAT_PIU"),
 ("p29_super_prep", "CLIP_PIU_SUPER_TICK_Q", "CLIP_SUPER_PIU"),
 ("p29_super_volta", "CLIP_PIU_SUPER_TICK_Q", "CLIP_SUPER_PIU"),
 ("p29_empurrao_prep", "CLIP_PIU_ENTRADA_TICK_Q", "CLIP_CD_PIU"),
 ("p29_empurrao_volta", "CLIP_PIU_ENTRADA_TICK_Q", "CLIP_CD_PIU"),
 ("p29_taunt_prep", "CLIP_PIU_TAUNT_TICK_Q", "CLIP_TAUNT_PIU"),
 ("p29_taunt_volta", "CLIP_PIU_TAUNT_TICK_Q", "CLIP_TAUNT_PIU"),
 ("p29_vitoria_prep", "CLIP_PIU_VITORIA_TICK_Q", "CLIP_VITORIA_PIU"),
 ("p29_vitoria_volta", "CLIP_PIU_VITORIA_TICK_Q", "CLIP_VITORIA_PIU"),
 ("p29_derrota_prep", "CLIP_PIU_CAIR_KO_TICK_Q", "CLIP_DERROTA_PIU"),
 ("p29_derrota_volta", "CLIP_PIU_CAIR_KO_TICK_Q", "CLIP_DERROTA_PIU"),
 ("p29_bloquear_prep", "CLIP_PIU_ENTRADA_TICK_Q", "CLIP_BLOQUEAR_PIU"),
 ("p29_bloquear_volta", "CLIP_PIU_ENTRADA_TICK_Q", "CLIP_BLOQUEAR_PIU"),
 ("p29_tonto_prep", "CLIP_PIU_TONTO_TICK_Q", "CLIP_TONTO_PIU"),
 ("p29_tonto_volta", "CLIP_PIU_TONTO_TICK_Q", "CLIP_TONTO_PIU"),
 ("p29_max_prep", "CLIP_PIU_MAX_TICK_Q", "CLIP_MAX_PIU"),
 ("p29_max_volta", "CLIP_PIU_MAX_TICK_Q", "CLIP_MAX_PIU"),
]
FRAME0 = 5546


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
    if "TRIPLO29_PIU_2026_12_29" in src and manifesto_p.exists():
        print("3ds: atlas extra piu21 ja aplicado (idempotente)")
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
        arq = f"extra_piu21_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_piu21.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_piu21_t3x.h").write_text(
        "/* stub atlas extra_piu21 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_piu21_t3x[]={0};\n"
        "static const unsigned int extra_piu21_t3x_size=1;\n")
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
        novo = f"FR_XP21_{i:02d}"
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

    troca('#include "extra_alex22_t3x.h" /* TRIPLO29_ALEX_2026_12_29 */',
          '#include "extra_alex22_t3x.h" /* TRIPLO29_ALEX_2026_12_29 */\n'
          '#include "extra_piu21_t3x.h" /* TRIPLO29_PIU_2026_12_29 */')
    defs = [f"#define FR_XP21_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XA22_23 5545",
          "#define FR_XA22_23 5545\n"
          "/* TRIPLO29_PIU_2026_12_29 frames extra 5546-5569 (p29_* Piu) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.561.0"',
          '#define VERSAO_JOGO "0.562.0" /* TRIPLO29_PIU_2026_12_29: '
          'atlas novo extra_piu21 (24 poses p29_* do Piu '
          'prep/volta de soco/chute/rodado/especial/super/empurrao/taunt/vitoria/derrota/bloquear/tonto/max, vizinhos declarados no manifesto) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Piu 672->696 derivados zerados; '
          'Jhonatan fora; local sem subir ainda, nao pronto */ /* 0.561.0')
    troca("if(frame<0)frame=0;if(frame>5545)frame=5545; /* TRIPLO29_ALEX_2026_12_29 */",
          "if(frame<0)frame=0;if(frame>5569)frame=5569; /* TRIPLO29_PIU_2026_12_29 */")
    m = re.search(r"static const short EXTRA_EQ\[5240\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 5264
    src = (src[:m.start()] + f"static const short EXTRA_EQ[5264]="
           f"{{{eq_total}}};" + src[m.end():])
    src, nch = re.subn(r"frame<5474\?0:frame<5498\?1:frame<5522\?2:5;", r"frame<5474?0:frame<5498?1:frame<5522?2:frame<5546?5:3;", src, count=1); assert nch == 1, "cadeia dono"
    src, nch = re.subn(r"frame<5474\?extraDarkness22:frame<5498\?extraBatuta22:frame<5522\?extraNuscas21:extraAlex22;", r"frame<5474?extraDarkness22:frame<5498?extraBatuta22:frame<5522?extraNuscas21:frame<5546?extraAlex22:extraPiu21;", src, count=1); assert nch == 1, "cadeia atlas"
    src, nch = re.subn(r"frame<5474\?frame-5450:frame<5498\?frame-5474:frame<5522\?frame-5498:frame-5522;", r"frame<5474?frame-5450:frame<5498?frame-5474:frame<5522?frame-5498:frame<5546?frame-5522:frame-5546;", src, count=1); assert nch == 1, "cadeia indice"
    troca("static C2D_SpriteSheet extraAlex22; /* TRIPLO29_ALEX_2026_12_29 */",
          "static C2D_SpriteSheet extraAlex22; /* TRIPLO29_ALEX_2026_12_29 */\n"
          "static C2D_SpriteSheet extraPiu21; /* TRIPLO29_PIU_2026_12_29 */")
    troca(" /* TRIPLO29_ALEX_2026_12_29: a29_* do Alex so residente */\n"
          " if(quer&&atlasResidente[5]&&!extraAlex22)\n"
          "  extraAlex22=carregarAtlas(extra_alex22_t3x,\n"
          "   extra_alex22_t3x_size);\n"
          " else if(!quer&&extraAlex22){\n"
          "  C2D_SpriteSheetFree(extraAlex22);extraAlex22=NULL;}",
          " /* TRIPLO29_ALEX_2026_12_29: a29_* do Alex so residente */\n"
          " if(quer&&atlasResidente[5]&&!extraAlex22)\n"
          "  extraAlex22=carregarAtlas(extra_alex22_t3x,\n"
          "   extra_alex22_t3x_size);\n"
          " else if(!quer&&extraAlex22){\n"
          "  C2D_SpriteSheetFree(extraAlex22);extraAlex22=NULL;}\n"
          " /* TRIPLO29_PIU_2026_12_29: p29_* do Piu so residente */\n"
          " if(quer&&atlasResidente[3]&&!extraPiu21)\n"
          "  extraPiu21=carregarAtlas(extra_piu21_t3x,\n"
          "   extra_piu21_t3x_size);\n"
          " else if(!quer&&extraPiu21){\n"
          "  C2D_SpriteSheetFree(extraPiu21);extraPiu21=NULL;}")
    troca(" if(quem==5&&extraAlex22){C2D_SpriteSheetFree(extraAlex22);extraAlex22=NULL;} /* TRIPLO29_ALEX_2026_12_29 */",
          " if(quem==5&&extraAlex22){C2D_SpriteSheetFree(extraAlex22);extraAlex22=NULL;} /* TRIPLO29_ALEX_2026_12_29 */\n"
          " if(quem==3&&extraPiu21){C2D_SpriteSheetFree(extraPiu21);extraPiu21=NULL;} /* TRIPLO29_PIU_2026_12_29 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>5545)return; /* TRIPLO29_ALEX_2026_12_29 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>5569)return; /* TRIPLO29_PIU_2026_12_29 */")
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
    print(f"3ds: 24 poses extra piu21, gfx.zip {len(entradas)} "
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
    if "TRIPLO29_PIU_2026_12_29" in src and manifesto_p.exists():
        print("r36s: POSE_XP29 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/piu/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 4926, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[4855]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 4855, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 4926 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 4926, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XP29_" + pose[4:].upper()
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
        tela, fator = encaixar(MOB / "piu/skin1" / f"{pose}.png",
                               molde, frac_ref)
        if tela.size != (bw, bh):
            tela = tela.resize((bw, bh), Image.LANCZOS)
        arq = "extra_" + pose + ".png"
        tela.save(destino / arq, optimize=True)
        registros.append({"pose": pose, "token": token,
                          "pose_idx": 4926 + i, "arquivo": arq,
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

    troca("#define NPOSE 4926 /* TRIPLO29_ALEX_2026_12_29: +24 poses a29_* do Alex */",
          "#define NPOSE 4950 /* TRIPLO29_PIU_2026_12_29: "
          "+24 poses p29_* do Piu */")
    troca("POSE_XA29_MAX_VOLTA };",
          "POSE_XA29_MAX_VOLTA, /* TRIPLO29_PIU_2026_12_29 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_a29_max_volta"\n};',
          '"extra_a29_max_volta",'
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
    troca("static const int BASE_B[4855]={",
          "static const int BASE_B[4879]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<4926?BASE_B[pose-71]:pose; /* TRIPLO29_ALEX_2026_12_29 */",
          "return pose>=71&&pose<4950?BASE_B[pose-71]:pose; /* TRIPLO29_PIU_2026_12_29 */")
    troca("    case POSE_XA29_MAX_VOLTA: return !(ch==5||ch==9);",
          "    case POSE_XA29_MAX_VOLTA: return !(ch==5||ch==9);\n"
          "    /* TRIPLO29_PIU_2026_12_29: POSE_XP29_* so no Piu */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==3||ch==9);")
    src = src.replace("#define TEX_MAX 5561 /* TRIPLO29_ALEX_2026_12_29: pior par 4926+635=5561 */",
                      "#define TEX_MAX 5585 /* TRIPLO29_PIU_2026_12_29: pior par 4950+635=5585 */ /* TRIPLO29_ALEX_2026_12_29: pior par 4926+635=5561 */",1)
    src = src.replace("TEX_MAX!=5561", "TEX_MAX!=5585")
    src = src.replace("texTotal!=5561", "texTotal!=5585")
    src = src.replace("NPOSE+635!=5561", "NPOSE+635!=5585")
    src = src.replace("NPOSE+635!=TEX_MAX", "NPOSE+635!=TEX_MAX")
    src = src.replace("NCHAR*NPOSE!=54186", "NCHAR*NPOSE!=54450")
    src = src.replace("NPOSE!=4926", "NPOSE!=4950")
    src = src.replace("ultima!=4925 /* TRIPLO29_ALEX_2026_12_29 */", "ultima!=4949 /* TRIPLO29_PIU_2026_12_29 */")
    src = src.replace("conta[0]!=4926", "conta[0]!=4950")
    pass # conta[1] espelho maximo segue 635
    pass # espelho Piu 587->611 sem pino proprio (maximo segue 635)
    pass # espelho maximo segue 635 (Nuscas/Alex)
    src = src.replace("4854+635>TEX_MAX", "4878+635>TEX_MAX")
    src = src.replace("proprias+golpes+4855!=NPOSE", "proprias+golpes+4879!=NPOSE")
    src = src.replace("for(p2=4470;p2<NPOSE;p2++) /* TRIPLO29_ALEX_2026_12_29: cache enche teto 5561 (inicio 4446->4470, espelho maximo segue 635) */", "for(p2=4494;p2<NPOSE;p2++) /* TRIPLO29_PIU_2026_12_29: cache enche teto 5585 (inicio 4470->4494, espelho maximo segue 635) */")
    src = src.replace('"2.449.0"', '"2.450.0"')
    troca('#define VERSAO "2.450.0"',
          '#define VERSAO "2.450.0" /* TRIPLO29_PIU_2026_12_29: '
          '24 poses p29_* do Piu viram POSE_XP29_* '
          'com PNG proprio piu, token trocado nos clips proprios/vizinhos declarados, Piu 672->696 derivados zerados, so-Piu ch=3/9, espelho Piu 587->611, '
          'ticks/caixas intactos; Jhonatan fora; local '
          'sem subir ainda, nao pronto */')
    main_p.write_text(src)
    man = {"data": "2026-12-29", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses POSE_XP29 do Piu")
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
