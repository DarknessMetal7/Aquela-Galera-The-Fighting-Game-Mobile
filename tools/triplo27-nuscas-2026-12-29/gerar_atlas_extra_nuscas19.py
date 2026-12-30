"""Atlas extra nuscas19 triplo27 Nuscas 2026-12-29 local sem subir. 24 n27_* extra_nuscas19 frames 4970-4993 FR_XN19 dono 2; R36S NPOSE 4350->4374 POSE_XN27_* nuscas ch=2/9 espelho 563->587. Clips proprios/vizinhos declarados no manifesto. Ticks intactos, Sombra sem duplicar, 83%/17%."""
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

# (pose, clip 3DS, clip R36S); 3DS 15 no cair_chao proprio + 9 no apanhar proprio (cair_ko esgotado), R36S 14 vitoria + 10 taunt vizinhos declarados (vitoria esgotou livres)
POSES = [
 ("n27_samambaia_prep", "CLIP_NUSCAS_SUPER_TICK_Q", "CLIP_SUPER_NUSCAS"),
 ("n27_samambaia_volta", "CLIP_NUSCAS_SUPER_TICK_Q", "CLIP_SUPER_NUSCAS"),
 ("n27_chute_rodado_forte_prep", "CLIP_NUSCAS_CHUTE_GIR_TICK_Q", "CLIP_GIRO_NUSCAS"),
 ("n27_chute_rodado_forte_volta", "CLIP_NUSCAS_CHUTE_GIR_TICK_Q", "CLIP_GIRO_NUSCAS"),
 ("n27_vitoria_prep", "CLIP_NUSCAS_VITORIA_TICK_Q", "CLIP_VITORIA_NUSCAS"),
 ("n27_vitoria_volta", "CLIP_NUSCAS_VITORIA_TICK_Q", "CLIP_VITORIA_NUSCAS"),
 ("n27_derrota_prep", "CLIP_NUSCAS_CAIR_KO_TICK_Q", "CLIP_DERROTA_NUSCAS"),
 ("n27_derrota_volta", "CLIP_NUSCAS_CAIR_KO_TICK_Q", "CLIP_DERROTA_NUSCAS"),
 ("n27_bloquear_prep", "CLIP_NUSCAS_APANHAR_TICK_Q", "CLIP_BLOQUEAR_NUSCAS"),
 ("n27_bloquear_volta", "CLIP_NUSCAS_APANHAR_TICK_Q", "CLIP_BLOQUEAR_NUSCAS"),
 ("n27_agachar_prep", "CLIP_NUSCAS_AGACHAR_TICK_Q", "CLIP_AGACHADO_NUSCAS"),
 ("n27_agachar_volta", "CLIP_NUSCAS_AGACHAR_TICK_Q", "CLIP_AGACHADO_NUSCAS"),
 ("n27_apanhar_prep", "CLIP_NUSCAS_APANHAR_TICK_Q", "CLIP_APANHAR_NUSCAS"),
 ("n27_apanhar_volta", "CLIP_NUSCAS_APANHAR_TICK_Q", "CLIP_APANHAR_NUSCAS"),
 ("n27_esquiva_prep", "CLIP_NUSCAS_ESQUIVA_TICK_Q", "CLIP_ESQUIVA_NUSCAS"),
 ("n27_esquiva_volta", "CLIP_NUSCAS_ESQUIVA_TICK_Q", "CLIP_ESQUIVA_NUSCAS"),
 ("n27_soco_baixo_prep", "CLIP_NUSCAS_SOCO_TICK_Q", "CLIP_SOCO_BAIXO_NUSCAS"),
 ("n27_soco_baixo_volta", "CLIP_NUSCAS_SOCO_TICK_Q", "CLIP_SOCO_BAIXO_NUSCAS"),
 ("n27_tonto_prep", "CLIP_NUSCAS_TONTO_TICK_Q", "CLIP_TONTO_NUSCAS"),
 ("n27_tonto_volta", "CLIP_NUSCAS_TONTO_TICK_Q", "CLIP_TONTO_NUSCAS"),
 ("n27_rolamento_prep", "CLIP_NUSCAS_ROLAMENTO_TICK_Q", "CLIP_ROLAMENTO_NUSCAS"),
 ("n27_rolamento_volta", "CLIP_NUSCAS_ROLAMENTO_TICK_Q", "CLIP_ROLAMENTO_NUSCAS"),
 ("n27_cair_prep", "CLIP_NUSCAS_CAIR_CHAO_TICK_Q", "CLIP_CAIR_CHAO_NUSCAS"),
 ("n27_cair_volta", "CLIP_NUSCAS_CAIR_CHAO_TICK_Q", "CLIP_CAIR_CHAO_NUSCAS"),
]
FRAME0 = 4970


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
    if "TRIPLO27_NUSCAS_2026_12_29" in src and manifesto_p.exists():
        print("3ds: atlas extra nuscas19 ja aplicado (idempotente)")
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
        tela, fator = encaixar(MOB / "nuscas/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_nuscas19_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_nuscas19.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_nuscas19_t3x.h").write_text(
        "/* stub atlas extra_nuscas19 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_nuscas19_t3x[]={0};\n"
        "static const unsigned int extra_nuscas19_t3x_size=1;\n")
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
        novo = f"FR_XN19_{i:02d}"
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

    troca('#include "extra_batuta20_t3x.h" /* TRIPLO27_BATUTA_2026_12_29 */',
          '#include "extra_batuta20_t3x.h" /* TRIPLO27_BATUTA_2026_12_29 */\n'
          '#include "extra_nuscas19_t3x.h" /* TRIPLO27_NUSCAS_2026_12_29 */')
    defs = [f"#define FR_XN19_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XB20_23 4969",
          "#define FR_XB20_23 4969\n"
          "/* TRIPLO27_NUSCAS_2026_12_29 frames extra 4970-4993 (n27_* Nuscas) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.537.0"',
          '#define VERSAO_JOGO "0.538.0" /* TRIPLO27_NUSCAS_2026_12_29: '
          'atlas novo extra_nuscas19 (24 poses n27_* do Nuscas '
          'prep/volta de samambaia/chute_rodado_forte/vitoria/derrota/bloquear/agachar/apanhar/esquiva/soco_baixo/tonto/rolamento/cair, clips proprios/vizinhos declarados) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Nuscas 624->648 derivados zerados; '
          'Jhonatan fora; local sem subir ainda, nao pronto */ /* 0.537.0')
    troca("if(frame<0)frame=0;if(frame>4969)frame=4969; /* TRIPLO27_BATUTA_2026_12_29 */",
          "if(frame<0)frame=0;if(frame>4993)frame=4993; /* TRIPLO27_NUSCAS_2026_12_29 */")
    m = re.search(r"static const short EXTRA_EQ\[4664\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 4688
    src = (src[:m.start()] + f"static const short EXTRA_EQ[4688]="
           f"{{{eq_total}}};" + src[m.end():])
    src, nch = re.subn(r"frame<4898\?5:frame<4922\?9:frame<4946\?0:1;", r"frame<4898?5:frame<4922?9:frame<4946?0:frame<4970?1:2;", src, count=1); assert nch == 1, "cadeia dono"
    src, nch = re.subn(r"frame<4898\?extraAlex19:frame<4922\?extraRafael18:frame<4946\?extraDarkness20:extraBatuta20;", r"frame<4898?extraAlex19:frame<4922?extraRafael18:frame<4946?extraDarkness20:frame<4970?extraBatuta20:extraNuscas19;", src, count=1); assert nch == 1, "cadeia atlas"
    src, nch = re.subn(r"frame<4898\?frame-4874:frame<4922\?frame-4898:frame<4946\?frame-4922:frame-4946;", r"frame<4898?frame-4874:frame<4922?frame-4898:frame<4946?frame-4922:frame<4970?frame-4946:frame-4970;", src, count=1); assert nch == 1, "cadeia indice"
    troca("static C2D_SpriteSheet extraBatuta20; /* TRIPLO27_BATUTA_2026_12_29 */",
          "static C2D_SpriteSheet extraBatuta20; /* TRIPLO27_BATUTA_2026_12_29 */\n"
          "static C2D_SpriteSheet extraNuscas19; /* TRIPLO27_NUSCAS_2026_12_29 */")
    troca(" /* TRIPLO27_BATUTA_2026_12_29: bt27_* do Batuta so residente */\n"
          " if(quer&&atlasResidente[1]&&!extraBatuta20)\n"
          "  extraBatuta20=carregarAtlas(extra_batuta20_t3x,\n"
          "   extra_batuta20_t3x_size);\n"
          " else if(!quer&&extraBatuta20){\n"
          "  C2D_SpriteSheetFree(extraBatuta20);extraBatuta20=NULL;}",
          " /* TRIPLO27_BATUTA_2026_12_29: bt27_* do Batuta so residente */\n"
          " if(quer&&atlasResidente[1]&&!extraBatuta20)\n"
          "  extraBatuta20=carregarAtlas(extra_batuta20_t3x,\n"
          "   extra_batuta20_t3x_size);\n"
          " else if(!quer&&extraBatuta20){\n"
          "  C2D_SpriteSheetFree(extraBatuta20);extraBatuta20=NULL;}\n"
          " /* TRIPLO27_NUSCAS_2026_12_29: n27_* do Nuscas so residente */\n"
          " if(quer&&atlasResidente[2]&&!extraNuscas19)\n"
          "  extraNuscas19=carregarAtlas(extra_nuscas19_t3x,\n"
          "   extra_nuscas19_t3x_size);\n"
          " else if(!quer&&extraNuscas19){\n"
          "  C2D_SpriteSheetFree(extraNuscas19);extraNuscas19=NULL;}")
    troca(" if(quem==1&&extraBatuta20){C2D_SpriteSheetFree(extraBatuta20);extraBatuta20=NULL;} /* TRIPLO27_BATUTA_2026_12_29 */",
          " if(quem==1&&extraBatuta20){C2D_SpriteSheetFree(extraBatuta20);extraBatuta20=NULL;} /* TRIPLO27_BATUTA_2026_12_29 */\n"
          " if(quem==2&&extraNuscas19){C2D_SpriteSheetFree(extraNuscas19);extraNuscas19=NULL;} /* TRIPLO27_NUSCAS_2026_12_29 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>4969)return; /* TRIPLO27_BATUTA_2026_12_29 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>4993)return; /* TRIPLO27_NUSCAS_2026_12_29 */")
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
    print(f"3ds: 24 poses extra nuscas19, gfx.zip {len(entradas)} "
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
    if "TRIPLO27_NUSCAS_2026_12_29" in src and manifesto_p.exists():
        print("r36s: POSE_XN27 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/nuscas/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 4350, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[4279\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 4279, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 4350 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 4350, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XN27_" + pose[4:].upper()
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
        tela, fator = encaixar(MOB / "nuscas/skin1" / f"{pose}.png",
                               molde, frac_ref)
        if tela.size != (bw, bh):
            tela = tela.resize((bw, bh), Image.LANCZOS)
        arq = "extra_" + pose + ".png"
        tela.save(destino / arq, optimize=True)
        registros.append({"pose": pose, "token": token,
                          "pose_idx": 4350 + i, "arquivo": arq,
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

    troca("#define NPOSE 4350 /* TRIPLO27_BATUTA_2026_12_29: +24 poses bt27_* do Batuta */",
          "#define NPOSE 4374 /* TRIPLO27_NUSCAS_2026_12_29: "
          "+24 poses n27_* do Nuscas */")
    troca("POSE_XB27_CAIR_VOLTA };",
          "POSE_XB27_CAIR_VOLTA, /* TRIPLO27_NUSCAS_2026_12_29 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_bt27_cair_volta"\n};',
          '"extra_bt27_cair_volta",'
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
    troca("static const int BASE_B[4279]={",
          "static const int BASE_B[4303]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<4350?BASE_B[pose-71]:pose; /* TRIPLO27_BATUTA_2026_12_29 */",
          "return pose>=71&&pose<4374?BASE_B[pose-71]:pose; /* TRIPLO27_NUSCAS_2026_12_29 */")
    troca("    case POSE_XB27_CAIR_VOLTA: return !(ch==1);",
          "    case POSE_XB27_CAIR_VOLTA: return !(ch==1);\n"
          "    /* TRIPLO27_NUSCAS_2026_12_29: POSE_XN27_* so no Nuscas */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==2||ch==9);")
    src = src.replace("#define TEX_MAX 4913 /* TRIPLO27_BATUTA_2026_12_29: pior par 4350+563=4913 */",
                      "#define TEX_MAX 4961 /* TRIPLO27_NUSCAS_2026_12_29: pior par 4374+587=4961 */ /* TRIPLO27_BATUTA_2026_12_29: pior par 4350+563=4913 */",1)
    src = src.replace("TEX_MAX!=4913", "TEX_MAX!=4961")
    src = src.replace("texTotal!=4913", "texTotal!=4961")
    src = src.replace("NPOSE+563!=4913", "NPOSE+587!=4961")
    src = src.replace("NPOSE+563!=TEX_MAX", "NPOSE+587!=TEX_MAX")
    src = src.replace("NCHAR*NPOSE!=47850", "NCHAR*NPOSE!=48114")
    src = src.replace("NPOSE!=4350", "NPOSE!=4374")
    src = src.replace("ultima!=4349 /* TRIPLO27_BATUTA_2026_12_29 */", "ultima!=4373 /* TRIPLO27_NUSCAS_2026_12_29 */")
    src = src.replace("conta[0]!=4350||conta[1]!=563", "conta[0]!=4374||conta[1]!=563")
    src = src.replace("conta[0]!=4350", "conta[0]!=4374")
    # espelho Nuscas 563->587, novo maximo
    src = src.replace("4278+563>TEX_MAX", "4302+587>TEX_MAX")
    src = src.replace("(c2?563:NPOSE) /* TRIPLO26_NUSCAS_2026_12_29 espelho Nuscas 563 */", "(c2?587:NPOSE) /* TRIPLO27_NUSCAS_2026_12_29 espelho Nuscas 587 */")
    src = src.replace('if(conta[0]!=563) ok=0; /* espelho Nuscas: 563 (179+24 n11+24 n12+24 n13+24 n14+24 n15+24 n16+24 n17+24 n18+24 n19+24 n20+24 n21+24 n22+24 n23+24 n24+24 n25+24 n26) TRIPLO26_NUSCAS_2026_12_29 */', 'if(conta[0]!=587) ok=0; /* espelho Nuscas: 587 (179+24 n11+24 n12+24 n13+24 n14+24 n15+24 n16+24 n17+24 n18+24 n19+24 n20+24 n21+24 n22+24 n23+24 n24+24 n25+24 n26+24 n27) TRIPLO27_NUSCAS_2026_12_29 */')
    src = src.replace("proprias+golpes+4279!=NPOSE", "proprias+golpes+4303!=NPOSE")
    src = src.replace("for(p2=3966;p2<NPOSE;p2++) /* TRIPLO27_BATUTA_2026_12_29: cache enche teto 4913 */", "for(p2=3966;p2<NPOSE;p2++) /* TRIPLO27_NUSCAS_2026_12_29: cache enche teto 4961 */")
    src = src.replace('"2.425.0"', '"2.426.0"')
    troca('#define VERSAO "2.426.0"',
          '#define VERSAO "2.426.0" /* TRIPLO27_NUSCAS_2026_12_29: '
          '24 poses n27_* do Nuscas viram POSE_XN27_* '
          'com PNG proprio nuscas, token trocado nos clips proprios declarados no manifesto, Nuscas 624->648 derivados zerados, espelho 563->587, '
          'ticks/caixas intactos; Jhonatan fora; local '
          'sem subir ainda, nao pronto */')
    main_p.write_text(src)
    man = {"data": "2026-12-29", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses POSE_XN27 do Nuscas")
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
