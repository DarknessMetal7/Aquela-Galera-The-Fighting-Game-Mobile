"""Atlas extra pv18 -- triplo27 PV Pvoi 2026-12-29 (local, sem subir).
24 pv27_* em extra_pv18 rgba5551 frames 5162-5185 FR_XPV18, dono 11;
so par solo/selecao, fallback equivalente. R36S NPOSE 4518->4542
POSE_XPV27_* PNG proprio paulo-vitor-pv, so-PV ch=10. Vizinhos
declarados (3DS esquiva 5 + rolamento 2 + cair 6 + cair_ko 1 + apanh_agach 1 + jhonatan_cair_ko 9, clips de golpe proprios esgotados e vizinhos PV esgotaram; R36S vitoria_jhonatan 24 declarados (tonto/taunt Jhonatan e clips PV esgotados, Jhonatan fora)).
Ticks/caixas intactos, nada apagado, copia sem duplicar. 83%/17%,
Jhonatan fora."""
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
 ("pv27_soco_prep", "CLIP_PV_ESQUIVA_TICK_Q", "CLIP_VITORIA_JHONATAN"), ("pv27_soco_volta", "CLIP_PV_ESQUIVA_TICK_Q", "CLIP_VITORIA_JHONATAN"), ("pv27_chute_prep", "CLIP_PV_ESQUIVA_TICK_Q", "CLIP_VITORIA_JHONATAN"), ("pv27_chute_volta", "CLIP_PV_ESQUIVA_TICK_Q", "CLIP_VITORIA_JHONATAN"), ("pv27_especial_prep", "CLIP_PV_ESQUIVA_TICK_Q", "CLIP_VITORIA_JHONATAN"), ("pv27_especial_volta", "CLIP_PV_ROLAMENTO_TICK_Q", "CLIP_VITORIA_JHONATAN"), ("pv27_rasteira_prep", "CLIP_PV_ROLAMENTO_TICK_Q", "CLIP_VITORIA_JHONATAN"), ("pv27_rasteira_volta", "CLIP_PV_CAIR_TICK_Q", "CLIP_VITORIA_JHONATAN"), ("pv27_soco_baixo_prep", "CLIP_PV_CAIR_TICK_Q", "CLIP_VITORIA_JHONATAN"), ("pv27_soco_baixo_volta", "CLIP_PV_CAIR_TICK_Q", "CLIP_VITORIA_JHONATAN"), ("pv27_forte_prep", "CLIP_PV_CAIR_TICK_Q", "CLIP_VITORIA_JHONATAN"), ("pv27_forte_volta", "CLIP_PV_CAIR_TICK_Q", "CLIP_VITORIA_JHONATAN"), ("pv27_recuo_prep", "CLIP_PV_CAIR_TICK_Q", "CLIP_VITORIA_JHONATAN"), ("pv27_recuo_volta", "CLIP_PV_CAIR_KO_TICK_Q", "CLIP_VITORIA_JHONATAN"), ("pv27_super_prep", "CLIP_PV_APANH_AGACH_TICK_Q", "CLIP_VITORIA_JHONATAN"), ("pv27_super_volta", "CLIP_JHONATAN_CAIR_KO_TICK_Q", "CLIP_VITORIA_JHONATAN"), ("pv27_empurrao_cd_prep", "CLIP_JHONATAN_CAIR_KO_TICK_Q", "CLIP_VITORIA_JHONATAN"), ("pv27_empurrao_cd_volta", "CLIP_JHONATAN_CAIR_KO_TICK_Q", "CLIP_VITORIA_JHONATAN"), ("pv27_soco_aereo_prep", "CLIP_JHONATAN_CAIR_KO_TICK_Q", "CLIP_VITORIA_JHONATAN"), ("pv27_soco_aereo_volta", "CLIP_JHONATAN_CAIR_KO_TICK_Q", "CLIP_VITORIA_JHONATAN"), ("pv27_chute_aereo_prep", "CLIP_JHONATAN_CAIR_KO_TICK_Q", "CLIP_VITORIA_JHONATAN"), ("pv27_chute_aereo_volta", "CLIP_JHONATAN_CAIR_KO_TICK_Q", "CLIP_VITORIA_JHONATAN"), ("pv27_frente_prep", "CLIP_JHONATAN_CAIR_KO_TICK_Q", "CLIP_VITORIA_JHONATAN"), ("pv27_frente_volta", "CLIP_JHONATAN_CAIR_KO_TICK_Q", "CLIP_VITORIA_JHONATAN"),]
FRAME0 = 5162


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
    if "TRIPLO27_PV_2026_12_29" in src and manifesto_p.exists():
        print("3ds: atlas extra pv18 ja aplicado (idempotente)")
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
        arq = f"extra_pv18_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_pv18.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_pv18_t3x.h").write_text(
        "/* stub atlas extra_pv18 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_pv18_t3x[]={0};\n"
        "static const unsigned int extra_pv18_t3x_size=1;\n")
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
        novo = f"FR_XPV18_{i:02d}"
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

    troca('#include "extra_jao19_t3x.h" /* TRIPLO27_JAO_2026_12_29 */',
          '#include "extra_jao19_t3x.h" /* TRIPLO27_JAO_2026_12_29 */\n'
          '#include "extra_pv18_t3x.h" /* TRIPLO27_PV_2026_12_29 */')
    defs = [f"#define FR_XPV18_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XJ19_23 5161",
          "#define FR_XJ19_23 5161\n"
          "/* TRIPLO27_PV_2026_12_29 frames extra 5162-5185 (pv27_* PV) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.545.0"',
          '#define VERSAO_JOGO "0.546.0" /* TRIPLO27_PV_2026_12_29: '
          'atlas novo extra_pv18 (24 poses pv27_* do PV Pvoi '
          'prep/volta de soco/chute/especial/rasteira/soco_baixo/forte/recuo/super/empurrao_cd/soco_aereo/chute_aereo/frente, vizinhos declarados no manifesto) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, PV 600->624 blend 0; '
          'Jhonatan fora; local sem subir ainda, nao pronto */ /* 0.545.0')
    troca("if(frame<0)frame=0;if(frame>5161)frame=5161; /* TRIPLO27_JAO_2026_12_29 */",
          "if(frame<0)frame=0;if(frame>5185)frame=5185; /* TRIPLO27_PV_2026_12_29 */")
    m = re.search(r"static const short EXTRA_EQ\[4856\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 4880
    src = (src[:m.start()] + f"static const short EXTRA_EQ[4880]="
           f"{{{eq_total}}};" + src[m.end():])
    src, nch = re.subn(r"frame<5066\?4:frame<5090\?6:frame<5114\?9:frame<5138\?10:7;", r"frame<5066?4:frame<5090?6:frame<5114?9:frame<5138?10:frame<5162?7:11;", src, count=1); assert nch == 1, "cadeia dono"
    src, nch = re.subn(r"frame<5066\?extraMushi18:frame<5090\?extraSombra20:frame<5114\?extraRafael19:frame<5138\?extraGil18:extraJao19;", r"frame<5066?extraMushi18:frame<5090?extraSombra20:frame<5114?extraRafael19:frame<5138?extraGil18:frame<5162?extraJao19:extraPv18;", src, count=1); assert nch == 1, "cadeia atlas"
    src, nch = re.subn(r"frame<5066\?frame-5042:frame<5090\?frame-5066:frame<5114\?frame-5090:frame<5138\?frame-5114:frame-5138;", r"frame<5066?frame-5042:frame<5090?frame-5066:frame<5114?frame-5090:frame<5138?frame-5114:frame<5162?frame-5138:frame-5162;", src, count=1); assert nch == 1, "cadeia indice"
    troca("static C2D_SpriteSheet extraJao19; /* TRIPLO27_JAO_2026_12_29 */",
          "static C2D_SpriteSheet extraJao19; /* TRIPLO27_JAO_2026_12_29 */\n"
          "static C2D_SpriteSheet extraPv18; /* TRIPLO27_PV_2026_12_29 */")
    troca(" /* TRIPLO27_JAO_2026_12_29: j27_* do Jao so residente */\n"
          " if(quer&&atlasResidente[7]&&!extraJao19)\n"
          "  extraJao19=carregarAtlas(extra_jao19_t3x,\n"
          "   extra_jao19_t3x_size);\n"
          " else if(!quer&&extraJao19){\n"
          "  C2D_SpriteSheetFree(extraJao19);extraJao19=NULL;}",
          " /* TRIPLO27_JAO_2026_12_29: j27_* do Jao so residente */\n"
          " if(quer&&atlasResidente[7]&&!extraJao19)\n"
          "  extraJao19=carregarAtlas(extra_jao19_t3x,\n"
          "   extra_jao19_t3x_size);\n"
          " else if(!quer&&extraJao19){\n"
          "  C2D_SpriteSheetFree(extraJao19);extraJao19=NULL;}\n"
          " /* TRIPLO27_PV_2026_12_29: pv27_* do PV so residente */\n"
          " if(quer&&atlasResidente[11]&&!extraPv18)\n"
          "  extraPv18=carregarAtlas(extra_pv18_t3x,\n"
          "   extra_pv18_t3x_size);\n"
          " else if(!quer&&extraPv18){\n"
          "  C2D_SpriteSheetFree(extraPv18);extraPv18=NULL;}")
    troca(" if(quem==7&&extraJao19){C2D_SpriteSheetFree(extraJao19);extraJao19=NULL;} /* TRIPLO27_JAO_2026_12_29 */",
          " if(quem==7&&extraJao19){C2D_SpriteSheetFree(extraJao19);extraJao19=NULL;} /* TRIPLO27_JAO_2026_12_29 */\n"
          " if(quem==11&&extraPv18){C2D_SpriteSheetFree(extraPv18);extraPv18=NULL;} /* TRIPLO27_PV_2026_12_29 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>5161)return; /* TRIPLO27_JAO_2026_12_29 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>5185)return; /* TRIPLO27_PV_2026_12_29 */")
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
    print(f"3ds: 24 poses extra pv18, gfx.zip {len(entradas)} "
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
    if "TRIPLO27_PV_2026_12_29" in src and manifesto_p.exists():
        print("r36s: POSE_XPV27 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/paulo-vitor-pv/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 4542, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[4471\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 4471, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 4542 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 4542, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XPV27_" + pose[5:].upper()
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
                          "pose_idx": 4542 + i, "arquivo": arq,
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

    troca("#define NPOSE 4542 /* TRIPLO27_JAO_2026_12_29: +24 poses j27_* do Jao */",
          "#define NPOSE 4566 /* TRIPLO27_PV_2026_12_29: "
          "+24 poses pv27_* do PV */")
    troca("POSE_XJ27_FRENTE_VOLTA };",
          "POSE_XJ27_FRENTE_VOLTA, /* TRIPLO27_PV_2026_12_29 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_j27_frente_volta"\n};',
          '"extra_j27_frente_volta",'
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
    troca("static const int BASE_B[4471]={",
          "static const int BASE_B[4495]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<4542?BASE_B[pose-71]:pose; /* TRIPLO27_JAO_2026_12_29 */",
          "return pose>=71&&pose<4566?BASE_B[pose-71]:pose; /* TRIPLO27_PV_2026_12_29 */")
    troca("    case POSE_XJ27_FRENTE_VOLTA: return !(ch==6);",
          "    case POSE_XJ27_FRENTE_VOLTA: return !(ch==6);\n"
          "    /* TRIPLO27_PV_2026_12_29: POSE_XPV27_* so no PV */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==10);")
    src = src.replace("#define TEX_MAX 5129 /* TRIPLO27_JAO_2026_12_29: pior par 4542+587=5129 */",
                      "#define TEX_MAX 5153 /* TRIPLO27_PV_2026_12_29: pior par 4566+587=5153 */ /* TRIPLO27_JAO_2026_12_29: pior par 4542+587=5129 */",1)
    src = src.replace("TEX_MAX!=5129", "TEX_MAX!=5153")
    src = src.replace("texTotal!=5129", "texTotal!=5153")
    src = src.replace("NPOSE+587!=5129", "NPOSE+587!=5153")
    src = src.replace("NPOSE+587!=TEX_MAX", "NPOSE+587!=TEX_MAX")
    src = src.replace("NCHAR*NPOSE!=49962", "NCHAR*NPOSE!=50226")
    src = src.replace("NPOSE!=4542", "NPOSE!=4566")
    src = src.replace("ultima!=4541 /* TRIPLO27_JAO_2026_12_29 */", "ultima!=4565 /* TRIPLO27_PV_2026_12_29 */")
    src = src.replace("conta[0]!=4542", "conta[0]!=4566")
    # espelho segue 587
    src = src.replace("4470+587>TEX_MAX", "4494+587>TEX_MAX")
    src = src.replace("proprias+golpes+4471!=NPOSE", "proprias+golpes+4495!=NPOSE")
    src = src.replace("for(p2=4134;p2<NPOSE;p2++) /* TRIPLO27_JAO_2026_12_29: cache enche teto 5129 */", "for(p2=4158;p2<NPOSE;p2++) /* TRIPLO27_PV_2026_12_29: cache enche teto 5153 */")
    src = src.replace('"2.433.0"', '"2.434.0"')
    troca('#define VERSAO "2.434.0"',
          '#define VERSAO "2.434.0" /* TRIPLO27_PV_2026_12_29: '
          '24 poses pv27_* do PV viram POSE_XPV27_* '
          'com PNG proprio paulo-vitor-pv, token trocado no vizinho vitoria Jhonatan declarado (PV/genericos esgotados, Jhonatan fora), PV 600->624 blend 0, '
          'ticks/caixas intactos; Jhonatan fora; local '
          'sem subir ainda, nao pronto */')
    main_p.write_text(src)
    man = {"data": "2026-12-29", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses POSE_XPV27 do PV")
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
