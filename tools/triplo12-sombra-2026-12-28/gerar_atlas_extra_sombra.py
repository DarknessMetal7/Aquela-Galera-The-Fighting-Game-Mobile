"""Atlas extra sombra6 -- triplo12 Sombra 2026-12-28 (local, sem subir).
24 so12_* em extra_sombra6 rgba5551 frames 1298-1321 FR_XS6, dono 6;
so par solo/selecao, fallback equivalente. R36S NPOSE 678->702
POSE_XSO12_* PNG proprio sombra. Clips genericos/vizinhos declarados. Ticks/caixas
intactos, nada apagado, Copia de estilos sem duplicar. 68%/32%, Jhonatan fora."""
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
 ("so12_andar_prep", "CLIP_ANDAR_Q", "CLIP_FREIO"),
 ("so12_andar_volta", "CLIP_ANDAR_Q", "CLIP_FREIO"),
 ("so12_correr_prep", "CLIP_CORRER_Q", "CLIP_DASH_FRENTE"),
 ("so12_correr_volta", "CLIP_CORRER_Q", "CLIP_DASH_FRENTE"),
 ("so12_apanhar_prep", "CLIP_APANHAR_Q", "CLIP_ASSENTA_HIT"),
 ("so12_apanhar_volta", "CLIP_APANHAR_Q", "CLIP_ASSENTA_HIT"),
 ("so12_bloquear_prep", "CLIP_BLOQUEAR_Q", "CLIP_ASSENTA_BLOCK"),
 ("so12_bloquear_volta", "CLIP_BLOQUEAR_Q", "CLIP_ASSENTA_BLOCK"),
 ("so12_bloquear_agachado_prep", "CLIP_BLOQUEAR_AGACHADO_Q", "CLIP_BLOQUEAR_AGACHADO"),
 ("so12_bloquear_agachado_volta", "CLIP_BLOQUEAR_AGACHADO_Q", "CLIP_BLOQUEAR_AGACHADO"),
 ("so12_pouso_prep", "CLIP_POUSO_Q", "CLIP_POUSO"),
 ("so12_pouso_volta", "CLIP_POUSO_Q", "CLIP_POUSO"),
 ("so12_entrar_guarda_prep", "CLIP_DASH_TRAS_Q", "CLIP_GUARDA_ENTRADA_PE"),
 ("so12_entrar_guarda_volta", "CLIP_DASH_TRAS_Q", "CLIP_GUARDA_ENTRADA_PE"),
 ("so12_sair_guarda_prep", "CLIP_ESQUIVA_Q", "CLIP_GUARDA_SAIDA"),
 ("so12_sair_guarda_volta", "CLIP_ESQUIVA_Q", "CLIP_GUARDA_SAIDA"),
 ("so12_impacto_agachado_prep", "CLIP_APANHAR_AGACHADO_Q", "CLIP_VIRAR_AGACHADO"),
 ("so12_impacto_agachado_volta", "CLIP_APANHAR_AGACHADO_Q", "CLIP_VIRAR_AGACHADO"),
 ("so12_parar_prep", "CLIP_SKID_Q", "CLIP_FREIO"),
 ("so12_parar_volta", "CLIP_SKID_Q", "CLIP_FREIO"),
 ("so12_descer_prep", "CLIP_AGACHAR_Q", "CLIP_AGACHAR_DESCER"),
 ("so12_descer_volta", "CLIP_AGACHAR_Q", "CLIP_AGACHAR_DESCER"),
 ("so12_subir_prep", "CLIP_LEVANTAR_Q", "CLIP_AGACHAR_SUBIR"),
 ("so12_subir_volta", "CLIP_LEVANTAR_Q", "CLIP_AGACHAR_SUBIR"),
]
FRAME0 = 1298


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
    if "TRIPLO12_SOMBRA_2026_12_28" in src and manifesto_p.exists():
        print("3ds: atlas extra sombra6 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    enum = valores_enum(src)
    registros = []
    # 1) PNGs + .t3s + stub
    idle = Image.open(gfx / "meio_sombra_10.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    molde = Image.new("RGBA", (128, 104), (0, 0, 0, 0))
    molde.putpixel((0, 103), (0, 0, 0, 255))
    linhas = ["--atlas -f rgba5551 -z auto"]
    for i, (pose, _c3, _cr) in enumerate(POSES):
        tela, fator = encaixar(MOB / "sombra/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_sombra6_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_sombra6.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_sombra6_t3x.h").write_text(
        "/* stub atlas extra_sombra6 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_sombra6_t3x[]={0};\n"
        "static const unsigned int extra_sombra6_t3x_size=1;\n")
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
        novo = f"FR_XS6_{i:02d}"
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

    troca('#include "extra_mushi4_t3x.h" /* TRIPLO12_MUSHI_2026_12_28 */',
          '#include "extra_mushi4_t3x.h" /* TRIPLO12_MUSHI_2026_12_28 */\n'
          '#include "extra_sombra6_t3x.h" /* TRIPLO12_SOMBRA_2026_12_28 */')
    defs = [f"#define FR_XS6_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XM4_23 1297",
          "#define FR_XM4_23 1297\n"
          "/* TRIPLO12_SOMBRA_2026_12_28 frames extra 1298-1321 (so12_* Sombra) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.384.0"',
          '#define VERSAO_JOGO "0.385.0" /* TRIPLO12_SOMBRA_2026_12_28: '
          'atlas novo extra_sombra6 (24 poses so12_* do Sombra '
          'preparacao/volta da movimentacao propria, clips genericos/vizinhos declarados) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Sombra 264->288; '
          'Jhonatan fora; local sem subir, nao pronto */ /* 0.384.0')
    troca("if(frame<0)frame=0;if(frame>1297)frame=1297; /* TRIPLO12_MUSHI_2026_12_28 */",
          "if(frame<0)frame=0;if(frame>1321)frame=1321; /* TRIPLO12_SOMBRA_2026_12_28 */")
    m = re.search(r"static const short EXTRA_EQ\[992\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 1016
    src = (src[:m.start()] + f"static const short EXTRA_EQ[1016]="
           f"{{{eq_total}}};" + src[m.end():])
    troca("frame<962?2:frame<986?5:frame<1010?3:frame<1034?4:frame<1058?6:frame<1082?9:frame<1106?10:frame<1130?7:frame<1154?11:frame<1178?0:frame<1202?1:frame<1226?2:frame<1250?5:frame<1274?3:4;",
          "frame<962?2:frame<986?5:frame<1010?3:frame<1034?4:frame<1058?6:frame<1082?9:frame<1106?10:frame<1130?7:frame<1154?11:frame<1178?0:frame<1202?1:frame<1226?2:frame<1250?5:frame<1274?3:frame<1298?4:6;")
    troca("frame<962?extraNuscas3:frame<986?extraAlex4:frame<1010?extraPiu4:frame<1034?extraMushi3:frame<1058?extraSombra5:frame<1082?extraRafael3:frame<1106?extraGil3:frame<1130?extraJao4:frame<1154?extraPv3:frame<1178?extraDarkness6:frame<1202?extraBatuta6:frame<1226?extraNuscas4:frame<1250?extraAlex5:frame<1274?extraPiu5:extraMushi4;",
          "frame<962?extraNuscas3:frame<986?extraAlex4:frame<1010?extraPiu4:frame<1034?extraMushi3:frame<1058?extraSombra5:frame<1082?extraRafael3:frame<1106?extraGil3:frame<1130?extraJao4:frame<1154?extraPv3:frame<1178?extraDarkness6:frame<1202?extraBatuta6:frame<1226?extraNuscas4:frame<1250?extraAlex5:frame<1274?extraPiu5:frame<1298?extraMushi4:extraSombra6;")
    troca("frame<962?frame-938:frame<986?frame-962:frame<1010?frame-986:frame<1034?frame-1010:frame<1058?frame-1034:frame<1082?frame-1058:frame<1106?frame-1082:frame<1130?frame-1106:frame<1154?frame-1130:frame<1178?frame-1154:frame<1202?frame-1178:frame<1226?frame-1202:frame<1250?frame-1226:frame<1274?frame-1250:frame-1274;",
          "frame<962?frame-938:frame<986?frame-962:frame<1010?frame-986:frame<1034?frame-1010:frame<1058?frame-1034:frame<1082?frame-1058:frame<1106?frame-1082:frame<1130?frame-1106:frame<1154?frame-1130:frame<1178?frame-1154:frame<1202?frame-1178:frame<1226?frame-1202:frame<1250?frame-1226:frame<1274?frame-1250:frame<1298?frame-1274:frame-1298;")
    troca("static C2D_SpriteSheet extraMushi4; /* TRIPLO12_MUSHI_2026_12_28 */",
          "static C2D_SpriteSheet extraMushi4; /* TRIPLO12_MUSHI_2026_12_28 */\n"
          "static C2D_SpriteSheet extraSombra6; /* TRIPLO12_SOMBRA_2026_12_28 */")
    troca(" /* TRIPLO12_MUSHI_2026_12_28: mu12_* do Mushi so residente */\n"
          " if(quer&&atlasResidente[4]&&!extraMushi4)\n"
          "  extraMushi4=carregarAtlas(extra_mushi4_t3x,\n"
          "   extra_mushi4_t3x_size);\n"
          " else if(!quer&&extraMushi4){\n"
          "  C2D_SpriteSheetFree(extraMushi4);extraMushi4=NULL;}",
          " /* TRIPLO12_MUSHI_2026_12_28: mu12_* do Mushi so residente */\n"
          " if(quer&&atlasResidente[4]&&!extraMushi4)\n"
          "  extraMushi4=carregarAtlas(extra_mushi4_t3x,\n"
          "   extra_mushi4_t3x_size);\n"
          " else if(!quer&&extraMushi4){\n"
          "  C2D_SpriteSheetFree(extraMushi4);extraMushi4=NULL;}\n"
          " /* TRIPLO12_SOMBRA_2026_12_28: so12_* do Sombra so residente */\n"
          " if(quer&&atlasResidente[6]&&!extraSombra6)\n"
          "  extraSombra6=carregarAtlas(extra_sombra6_t3x,\n"
          "   extra_sombra6_t3x_size);\n"
          " else if(!quer&&extraSombra6){\n"
          "  C2D_SpriteSheetFree(extraSombra6);extraSombra6=NULL;}")
    troca(" if(quem==4&&extraMushi4){C2D_SpriteSheetFree(extraMushi4);extraMushi4=NULL;} /* TRIPLO12_MUSHI_2026_12_28 */",
          " if(quem==4&&extraMushi4){C2D_SpriteSheetFree(extraMushi4);extraMushi4=NULL;} /* TRIPLO12_MUSHI_2026_12_28 */\n"
          " if(quem==6&&extraSombra6){C2D_SpriteSheetFree(extraSombra6);extraSombra6=NULL;} /* TRIPLO12_SOMBRA_2026_12_28 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>1297)return; /* TRIPLO12_MUSHI_2026_12_28 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>1321)return; /* TRIPLO12_SOMBRA_2026_12_28 */")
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
    print(f"3ds: 24 poses extra sombra6, gfx.zip {len(entradas)} "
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
    if "TRIPLO12_SOMBRA_2026_12_28" in src and manifesto_p.exists():
        print("r36s: atlas extra sombra6 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/sombra/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 678, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[607\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 607, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 678 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 678, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XSO12_" + pose[5:].upper()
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
        tela, fator = encaixar(MOB / "sombra/skin1" / f"{pose}.png",
                               molde, frac_ref)
        if tela.size != (bw, bh):
            tela = tela.resize((bw, bh), Image.LANCZOS)
        arq = "extra_" + pose + ".png"
        tela.save(destino / arq, optimize=True)
        registros.append({"pose": pose, "token": token,
                          "pose_idx": 678 + i, "arquivo": arq,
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

    troca("#define NPOSE 678 /* TRIPLO12_MUSHI_2026_12_28: +24 poses mu12_* do Mushi */",
          "#define NPOSE 702 /* TRIPLO12_SOMBRA_2026_12_28: "
          "+24 poses so12_* do Sombra */")
    troca("POSE_XMU12_EMPURRAO_VOLTA };",
          POSE_XMU12_EMPURRAO_VOLTA, /* TRIPLO12_SOMBRA_2026_12_28 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_mu12_empurrao_volta"\n};',
          '"extra_mu12_empurrao_volta",'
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
    troca("static const int BASE_B[607]={",
          "static const int BASE_B[631]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<678?BASE_B[pose-71]:pose; } /* TRIPLO12_MUSHI_2026_12_28 */",
          "return pose>=71&&pose<702?BASE_B[pose-71]:pose; }"
          " /* TRIPLO12_SOMBRA_2026_12_28 */")
    troca("    case POSE_XMU12_EMPURRAO_VOLTA: return !(ch==4||ch==9);",
          "    case POSE_XMU12_EMPURRAO_VOLTA: return !(ch==4||ch==9);\n"
          "    /* TRIPLO12_SOMBRA_2026_12_28: POSE_XSO12_* so no Sombra */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==11);")
    # pinos de contagem/teto acompanham NPOSE novo
    src = src.replace("#define TEX_MAX 905 /* TRIPLO12_MUSHI_2026_12_28: pior par 678+227=905 */",
                      "#define TEX_MAX 929 /* TRIPLO12_SOMBRA_2026_12_28: pior par 702+227=929 */")
    src = src.replace("TEX_MAX!=905", "TEX_MAX!=929")
    src = src.replace("texTotal!=905", "texTotal!=929")
    src = src.replace("NPOSE+227!=905", "NPOSE+227!=929")
    src = src.replace("NPOSE+203!=TEX_MAX", "NPOSE+227!=TEX_MAX")
    src = src.replace("p2<(c2?203:NPOSE)", "p2<(c2?227:NPOSE)")
    src = src.replace("NCHAR*NPOSE!=7458", "NCHAR*NPOSE!=7722")
    src = src.replace("NPOSE!=678", "NPOSE!=702")
    src = src.replace("conta[0]!=678", "conta[0]!=702")
    src = src.replace("ultima!=677", "ultima!=701")
    src = src.replace("conta[1]!=227||ultima!=677", "conta[1]!=227||ultima!=701")
    src = src.replace("678+227>TEX_MAX", "702+227>TEX_MAX")
    src = src.replace("proprias+golpes+607!=NPOSE", "proprias+golpes+631!=NPOSE")
    src = src.replace("for(p2=630;p2<NPOSE;p2++)", "for(p2=654;p2<NPOSE;p2++) /* TRIPLO12_SOMBRA_2026_12_28 */")
    src = src.replace('"2.272.0"', '"2.273.0"')  # 155 pinos de versao nos testes internos
    troca('#define VERSAO "2.273.0"',
          '#define VERSAO "2.273.0" /* TRIPLO12_SOMBRA_2026_12_28: '
          '24 poses so12_* do Sombra viram POSE_XSO12_* '
          'com PNG proprio sombra, token trocado em clip generico/vizinho '
          '(declarados), Sombra 264->288, '
          'ticks/transform intactos; Jhonatan fora; local '
          'sem subir, nao pronto */')
    main_p.write_text(src)
    man = {"data": "2026-12-28", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses extra sombra6 do Sombra")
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
