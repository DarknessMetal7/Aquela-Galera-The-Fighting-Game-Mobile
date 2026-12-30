"""Atlas extra gil19 -- triplo28 Gil Kurtinho 2026-12-29 (local, sem subir).
24 gl28_* em extra_gil19 rgba5551 frames 5378-5401 FR_XG19, dono 10;
so par solo/selecao, fallback equivalente. Vizinhos declarados: 3DS clips tematicos do Jhonatan (clips Gil esgotaram livres, Jhonatan fora),
R36S CLIP_IDLE_MUSHI 24 vizinhos declarados (pose restrita ch=9, outro lutador cai no fallback
BASE_B equivalente). R36S NPOSE 4758->4782 POSE_XGL28_* PNG proprio
gil-marvila, so-Gil ch=9. Ticks/caixas intactos, nada apagado,
Sombra sem duplicar. 84%/16%."""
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
 ("gl28_entrada_prep", "CLIP_JHONATAN_ANDAR_TICK_Q", "CLIP_IDLE_MUSHI"),
 ("gl28_entrada_volta", "CLIP_JHONATAN_ANDAR_TICK_Q", "CLIP_IDLE_MUSHI"),
 ("gl28_idle_prep", "CLIP_JHONATAN_ANDAR_TICK_Q", "CLIP_IDLE_MUSHI"),
 ("gl28_idle_volta", "CLIP_JHONATAN_ANDAR_TICK_Q", "CLIP_IDLE_MUSHI"),
 ("gl28_andar_prep", "CLIP_JHONATAN_ANDAR_TICK_Q", "CLIP_IDLE_MUSHI"),
 ("gl28_andar_volta", "CLIP_JHONATAN_ANDAR_TICK_Q", "CLIP_IDLE_MUSHI"),
 ("gl28_correr_prep", "CLIP_JHONATAN_CORRER_TICK_Q", "CLIP_IDLE_MUSHI"),
 ("gl28_correr_volta", "CLIP_JHONATAN_CORRER_TICK_Q", "CLIP_IDLE_MUSHI"),
 ("gl28_pular_prep", "CLIP_JHONATAN_ESQUIVA_TICK_Q", "CLIP_IDLE_MUSHI"),
 ("gl28_pular_volta", "CLIP_JHONATAN_ESQUIVA_TICK_Q", "CLIP_IDLE_MUSHI"),
 ("gl28_dash_frente_prep", "CLIP_JHONATAN_ESQUIVA_TICK_Q", "CLIP_IDLE_MUSHI"),
 ("gl28_dash_frente_volta", "CLIP_JHONATAN_ESQUIVA_TICK_Q", "CLIP_IDLE_MUSHI"),
 ("gl28_dash_tras_prep", "CLIP_JHONATAN_DASH_TRAS_TICK_Q", "CLIP_IDLE_MUSHI"),
 ("gl28_dash_tras_volta", "CLIP_JHONATAN_DASH_TRAS_TICK_Q", "CLIP_IDLE_MUSHI"),
 ("gl28_esquiva_prep", "CLIP_JHONATAN_ESQUIVA_TICK_Q", "CLIP_IDLE_MUSHI"),
 ("gl28_esquiva_volta", "CLIP_JHONATAN_ESQUIVA_TICK_Q", "CLIP_IDLE_MUSHI"),
 ("gl28_rolamento_prep", "CLIP_JHONATAN_ROLAMENTO_TICK_Q", "CLIP_IDLE_MUSHI"),
 ("gl28_rolamento_volta", "CLIP_JHONATAN_ROLAMENTO_TICK_Q", "CLIP_IDLE_MUSHI"),
 ("gl28_agachar_prep", "CLIP_JHONATAN_APANH_AGACH_TICK_Q", "CLIP_IDLE_MUSHI"),
 ("gl28_agachar_volta", "CLIP_JHONATAN_APANH_AGACH_TICK_Q", "CLIP_IDLE_MUSHI"),
 ("gl28_apanhar_prep", "CLIP_JHONATAN_APANHAR_TICK_Q", "CLIP_IDLE_MUSHI"),
 ("gl28_apanhar_volta", "CLIP_JHONATAN_APANHAR_TICK_Q", "CLIP_IDLE_MUSHI"),
 ("gl28_cair_prep", "CLIP_JHONATAN_CAIR_KO_TICK_Q", "CLIP_IDLE_MUSHI"),
 ("gl28_cair_volta", "CLIP_JHONATAN_CAIR_KO_TICK_Q", "CLIP_IDLE_MUSHI"),
]
FRAME0 = 5378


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
    if "TRIPLO28_GIL_2026_12_29" in src and manifesto_p.exists():
        print("3ds: atlas extra gil19 ja aplicado (idempotente)")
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
        tela, fator = encaixar(MOB / "gil/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_gil19_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_gil19.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_gil19_t3x.h").write_text(
        "/* stub atlas extra_gil19 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_gil19_t3x[]={0};\n"
        "static const unsigned int extra_gil19_t3x_size=1;\n")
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
        novo = f"FR_XG19_{i:02d}"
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

    troca('#include "extra_rafael20_t3x.h" /* TRIPLO28_RAFAEL_2026_12_29 */',
          '#include "extra_rafael20_t3x.h" /* TRIPLO28_RAFAEL_2026_12_29 */\n'
          '#include "extra_gil19_t3x.h" /* TRIPLO28_GIL_2026_12_29 */')
    defs = [f"#define FR_XG19_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XR20_23 5377",
          "#define FR_XR20_23 5377\n"
          "/* TRIPLO28_GIL_2026_12_29 frames extra 5378-5401 (gl28_* Gil) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.554.0"',
          '#define VERSAO_JOGO "0.555.0" /* TRIPLO28_GIL_2026_12_29: '
          'atlas novo extra_gil19 (24 poses gl28_* do Gil Kurtinho '
          'prep/volta de entrada/idle/andar/correr/pular/dash_frente/dash_tras/esquiva/rolamento/agachar/apanhar/cair, vizinhos declarados no manifesto) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Gil 624->648 derivados zerados; '
          'Jhonatan fora; local sem subir ainda, nao pronto */ /* 0.553.0')
    troca("if(frame<0)frame=0;if(frame>5377)frame=5377; /* TRIPLO28_RAFAEL_2026_12_29 */",
          "if(frame<0)frame=0;if(frame>5401)frame=5401; /* TRIPLO28_GIL_2026_12_29 */")
    m = re.search(r"static const short EXTRA_EQ\[5072\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 5096
    src = (src[:m.start()] + f"static const short EXTRA_EQ[5096]="
           f"{{{eq_total}}};" + src[m.end():])
    src, nch = re.subn(r"frame<5066\?4:frame<5090\?6:frame<5114\?9:frame<5138\?10:frame<5162\?7:frame<5186\?11:frame<5210\?0:frame<5234\?1:frame<5258\?2:frame<5282\?5:frame<5306\?3:frame<5330\?4:frame<5354\?6:9;", r"frame<5066?4:frame<5090?6:frame<5114?9:frame<5138?10:frame<5162?7:frame<5186?11:frame<5210?0:frame<5234?1:frame<5258?2:frame<5282?5:frame<5306?3:frame<5330?4:frame<5354?6:frame<5378?9:10;", src, count=1); assert nch == 1, "cadeia"
    src, nch = re.subn(r"frame<5066\?extraMushi18:frame<5090\?extraSombra20:frame<5114\?extraRafael19:frame<5138\?extraGil18:frame<5162\?extraJao19:frame<5186\?extraPv18:frame<5210\?extraDarkness21:frame<5234\?extraBatuta21:frame<5258\?extraNuscas20:frame<5282\?extraAlex21:frame<5306\?extraPiu20:frame<5330\?extraMushi19:frame<5354\?extraSombra21:extraRafael20;", r"frame<5066?extraMushi18:frame<5090?extraSombra20:frame<5114?extraRafael19:frame<5138?extraGil18:frame<5162?extraJao19:frame<5186?extraPv18:frame<5210?extraDarkness21:frame<5234?extraBatuta21:frame<5258?extraNuscas20:frame<5282?extraAlex21:frame<5306?extraPiu20:frame<5330?extraMushi19:frame<5378?extraRafael20:extraGil19;", src, count=1); assert nch == 1, "cadeia"
    src, nch = re.subn(r"frame<5066\?frame-5042:frame<5090\?frame-5066:frame<5114\?frame-5090:frame<5138\?frame-5114:frame<5162\?frame-5138:frame<5186\?frame-5162:frame<5210\?frame-5186:frame<5234\?frame-5210:frame<5258\?frame-5234:frame<5282\?frame-5258:frame<5306\?frame-5282:frame<5330\?frame-5306:frame<5354\?frame-5330:frame-5354;", r"frame<5066?frame-5042:frame<5090?frame-5066:frame<5114?frame-5090:frame<5138?frame-5114:frame<5162?frame-5138:frame<5186?frame-5162:frame<5210?frame-5186:frame<5234?frame-5210:frame<5258?frame-5234:frame<5282?frame-5258:frame<5306?frame-5282:frame<5330?frame-5306:frame<5378?frame-5330:frame-5378;", src, count=1); assert nch == 1, "cadeia"
    troca("static C2D_SpriteSheet extraRafael20; /* TRIPLO28_RAFAEL_2026_12_29 */",
          "static C2D_SpriteSheet extraRafael20; /* TRIPLO28_RAFAEL_2026_12_29 */\n"
          "static C2D_SpriteSheet extraGil19; /* TRIPLO28_GIL_2026_12_29 */")
    troca(" /* TRIPLO28_RAFAEL_2026_12_29: rf28_* do Rafael so residente */\n"
          " if(quer&&atlasResidente[9]&&!extraRafael20)\n"
          "  extraRafael20=carregarAtlas(extra_rafael20_t3x,\n"
          "   extra_rafael20_t3x_size);\n"
          " else if(!quer&&extraRafael20){\n"
          "  C2D_SpriteSheetFree(extraRafael20);extraRafael20=NULL;}",
          " /* TRIPLO28_RAFAEL_2026_12_29: rf28_* do Rafael so residente */\n"
          " if(quer&&atlasResidente[9]&&!extraRafael20)\n"
          "  extraRafael20=carregarAtlas(extra_rafael20_t3x,\n"
          "   extra_rafael20_t3x_size);\n"
          " else if(!quer&&extraRafael20){\n"
          "  C2D_SpriteSheetFree(extraRafael20);extraRafael20=NULL;}\n"
          " /* TRIPLO28_GIL_2026_12_29: gl28_* do Gil so residente */\n"
          " if(quer&&atlasResidente[10]&&!extraGil19)\n"
          "  extraGil19=carregarAtlas(extra_gil19_t3x,\n"
          "   extra_gil19_t3x_size);\n"
          " else if(!quer&&extraGil19){\n"
          "  C2D_SpriteSheetFree(extraGil19);extraGil19=NULL;}")
    troca(" if(quem==9&&extraRafael20){C2D_SpriteSheetFree(extraRafael20);extraRafael20=NULL;} /* TRIPLO28_RAFAEL_2026_12_29 */",
          " if(quem==9&&extraRafael20){C2D_SpriteSheetFree(extraRafael20);extraRafael20=NULL;} /* TRIPLO28_RAFAEL_2026_12_29 */\n"
          " if(quem==10&&extraGil19){C2D_SpriteSheetFree(extraGil19);extraGil19=NULL;} /* TRIPLO28_GIL_2026_12_29 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>5377)return; /* TRIPLO28_RAFAEL_2026_12_29 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>5401)return; /* TRIPLO28_GIL_2026_12_29 */")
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
    print(f"3ds: 24 poses extra gil19, gfx.zip {len(entradas)} "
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
    if "TRIPLO28_GIL_2026_12_29" in src and manifesto_p.exists():
        print("r36s: POSE_XGL28 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/gil-marvila/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 4758, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[4687]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 4687, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 4758 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 4758, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XGL28_" + pose[5:].upper()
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
        tela, fator = encaixar(MOB / "gil/skin1" / f"{pose}.png",
                               molde, frac_ref)
        if tela.size != (bw, bh):
            tela = tela.resize((bw, bh), Image.LANCZOS)
        arq = "extra_" + pose + ".png"
        tela.save(destino / arq, optimize=True)
        registros.append({"pose": pose, "token": token,
                          "pose_idx": 4758 + i, "arquivo": arq,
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

    troca("#define NPOSE 4758 /* TRIPLO28_RAFAEL_2026_12_29: +24 poses rf28_* do Rafael */",
          "#define NPOSE 4782 /* TRIPLO28_GIL_2026_12_29: "
          "+24 poses gl28_* do Gil */")
    troca("POSE_XRF28_CAIR_VOLTA };",
          "POSE_XRF28_CAIR_VOLTA, /* TRIPLO28_GIL_2026_12_29 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_rf28_cair_volta"\n};',
          '"extra_rf28_cair_volta",'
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
    troca("static const int BASE_B[4687]={",
          "static const int BASE_B[4711]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<4758?BASE_B[pose-71]:pose; /* TRIPLO28_RAFAEL_2026_12_29 */",
          "return pose>=71&&pose<4782?BASE_B[pose-71]:pose; /* TRIPLO28_GIL_2026_12_29 */")
    troca("    case POSE_XRF28_CAIR_VOLTA: return !(ch==8||ch==9);",
          "    case POSE_XRF28_CAIR_VOLTA: return !(ch==8||ch==9);\n"
          "    /* TRIPLO28_GIL_2026_12_29: POSE_XGL28_* so no Gil */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==9);")
    src = src.replace("#define TEX_MAX 5369 /* TRIPLO28_RAFAEL_2026_12_29: pior par 4758+611=5369 */",
                      "#define TEX_MAX 5393 /* TRIPLO28_GIL_2026_12_29: pior par 4782+611=5393 */ /* TRIPLO28_RAFAEL_2026_12_29: pior par 4758+611=5369 */",1)
    src = src.replace("TEX_MAX!=5369", "TEX_MAX!=5393")
    src = src.replace("texTotal!=5369", "texTotal!=5393")
    src = src.replace("NPOSE+611!=5369", "NPOSE+611!=5393")
    src = src.replace("NPOSE+611!=TEX_MAX", "NPOSE+611!=TEX_MAX")
    src = src.replace("NCHAR*NPOSE!=52338", "NCHAR*NPOSE!=52602")
    src = src.replace("NPOSE!=4758", "NPOSE!=4782")
    src = src.replace("ultima!=4757 /* TRIPLO28_RAFAEL_2026_12_29 */", "ultima!=4781 /* TRIPLO28_GIL_2026_12_29 */")
    src = src.replace("conta[0]!=4758", "conta[0]!=4782")
    # espelho maximo segue 611 (Alex/Nuscas), Gil ch=9 abaixo do maximo
    src = src.replace("conta[0]!=4758||conta[1]!=611||ultima!=4757 /* TRIPLO28_RAFAEL_2026_12_29 */", "conta[0]!=4782||conta[1]!=611||ultima!=4781 /* TRIPLO28_GIL_2026_12_29 */")
    src = src.replace("4686+611>TEX_MAX", "4710+611>TEX_MAX")
    src = src.replace("proprias+golpes+4687!=NPOSE", "proprias+golpes+4711!=NPOSE")
    src = src.replace("for(p2=4326;p2<NPOSE;p2++) /* TRIPLO28_RAFAEL_2026_12_29: cache enche teto 5369 (inicio 4302->4326, espelho maximo segue 611) */", "for(p2=4350;p2<NPOSE;p2++) /* TRIPLO28_GIL_2026_12_29: cache enche teto 5393 (inicio 4326->4350, espelho maximo segue 611) */")
    src = src.replace('"2.442.0"', '"2.443.0"')
    troca('#define VERSAO "2.443.0"',
          '#define VERSAO "2.443.0" /* TRIPLO28_GIL_2026_12_29: '
          '24 poses gl28_* do Gil viram POSE_XGL28_* '
          'com PNG proprio gil-marvila, token trocado nos vizinhos CLIP_IDLE_MUSHI declarados, Gil 624->648 derivados zerados, so-Gil ch=9, '
          'ticks/caixas intactos; Jhonatan fora; local '
          'sem subir ainda, nao pronto */')
    main_p.write_text(src)
    man = {"data": "2026-12-29", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses POSE_XGL28 do Gil")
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
