"""Atlas extra pv19 -- triplo28 PV Pvoi 2026-12-29 (local, sem subir).
24 pv28_* em extra_pv19 rgba5551 frames 5426-5449 FR_XPV19, dono 11;
so par solo/selecao, fallback equivalente. Vizinhos declarados: 3DS clips tematicos do Jhonatan (clips PV esgotaram livres, Jhonatan fora; ANDAR esgotado, entrada/idle/andar/correr vao no CORRER),
R36S CLIP_IDLE_PIU 24 vizinhos declarados (pose restrita ch=10, outro lutador cai no fallback
BASE_B equivalente). R36S NPOSE 4806->4830 POSE_XPV28_* PNG proprio
paulo-vitor-pv, so-PV ch=10. Ticks/caixas intactos, nada apagado,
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
 ("pv28_entrada_prep", "CLIP_JHONATAN_CORRER_TICK_Q", "CLIP_IDLE_PIU"),
 ("pv28_entrada_volta", "CLIP_JHONATAN_CORRER_TICK_Q", "CLIP_IDLE_PIU"),
 ("pv28_idle_prep", "CLIP_JHONATAN_CORRER_TICK_Q", "CLIP_IDLE_PIU"),
 ("pv28_idle_volta", "CLIP_JHONATAN_CORRER_TICK_Q", "CLIP_IDLE_PIU"),
 ("pv28_andar_prep", "CLIP_JHONATAN_CORRER_TICK_Q", "CLIP_IDLE_PIU"),
 ("pv28_andar_volta", "CLIP_JHONATAN_CORRER_TICK_Q", "CLIP_IDLE_PIU"),
 ("pv28_correr_prep", "CLIP_JHONATAN_CORRER_TICK_Q", "CLIP_IDLE_PIU"),
 ("pv28_correr_volta", "CLIP_JHONATAN_CORRER_TICK_Q", "CLIP_IDLE_PIU"),
 ("pv28_pular_prep", "CLIP_JHONATAN_ESQUIVA_TICK_Q", "CLIP_IDLE_PIU"),
 ("pv28_pular_volta", "CLIP_JHONATAN_ESQUIVA_TICK_Q", "CLIP_IDLE_PIU"),
 ("pv28_dash_frente_prep", "CLIP_JHONATAN_ESQUIVA_TICK_Q", "CLIP_IDLE_PIU"),
 ("pv28_dash_frente_volta", "CLIP_JHONATAN_ESQUIVA_TICK_Q", "CLIP_IDLE_PIU"),
 ("pv28_dash_tras_prep", "CLIP_JHONATAN_DASH_TRAS_TICK_Q", "CLIP_IDLE_PIU"),
 ("pv28_dash_tras_volta", "CLIP_JHONATAN_DASH_TRAS_TICK_Q", "CLIP_IDLE_PIU"),
 ("pv28_esquiva_prep", "CLIP_JHONATAN_ESQUIVA_TICK_Q", "CLIP_IDLE_PIU"),
 ("pv28_esquiva_volta", "CLIP_JHONATAN_ESQUIVA_TICK_Q", "CLIP_IDLE_PIU"),
 ("pv28_rolamento_prep", "CLIP_JHONATAN_ROLAMENTO_TICK_Q", "CLIP_IDLE_PIU"),
 ("pv28_rolamento_volta", "CLIP_JHONATAN_ROLAMENTO_TICK_Q", "CLIP_IDLE_PIU"),
 ("pv28_agachar_prep", "CLIP_JHONATAN_APANH_AGACH_TICK_Q", "CLIP_IDLE_PIU"),
 ("pv28_agachar_volta", "CLIP_JHONATAN_APANH_AGACH_TICK_Q", "CLIP_IDLE_PIU"),
 ("pv28_apanhar_prep", "CLIP_JHONATAN_APANHAR_TICK_Q", "CLIP_IDLE_PIU"),
 ("pv28_apanhar_volta", "CLIP_JHONATAN_APANHAR_TICK_Q", "CLIP_IDLE_PIU"),
 ("pv28_cair_prep", "CLIP_JHONATAN_CAIR_KO_TICK_Q", "CLIP_IDLE_PIU"),
 ("pv28_cair_volta", "CLIP_JHONATAN_CAIR_KO_TICK_Q", "CLIP_IDLE_PIU"),
]
FRAME0 = 5426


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
    if "TRIPLO28_PV_2026_12_29" in src and manifesto_p.exists():
        print("3ds: atlas extra pv19 ja aplicado (idempotente)")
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
        arq = f"extra_pv19_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_pv19.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_pv19_t3x.h").write_text(
        "/* stub atlas extra_pv19 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_pv19_t3x[]={0};\n"
        "static const unsigned int extra_pv19_t3x_size=1;\n")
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
        novo = f"FR_XPV19_{i:02d}"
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

    troca('#include "extra_jao20_t3x.h" /* TRIPLO28_JAO_2026_12_29 */',
          '#include "extra_jao20_t3x.h" /* TRIPLO28_JAO_2026_12_29 */\n'
          '#include "extra_pv19_t3x.h" /* TRIPLO28_PV_2026_12_29 */')
    defs = [f"#define FR_XPV19_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XJ20_23 5425",
          "#define FR_XJ20_23 5425\n"
          "/* TRIPLO28_PV_2026_12_29 frames extra 5426-5449 (pv28_* PV) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.556.0"',
          '#define VERSAO_JOGO "0.557.0" /* TRIPLO28_PV_2026_12_29: '
          'atlas novo extra_pv19 (24 poses pv28_* do PV Pvoi '
          'prep/volta de entrada/idle/andar/correr/pular/dash_frente/dash_tras/esquiva/rolamento/agachar/apanhar/cair, vizinhos declarados no manifesto) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, PV 624->648 derivados zerados; '
          'Jhonatan fora; local sem subir ainda, nao pronto */ /* 0.556.0')
    troca("if(frame<0)frame=0;if(frame>5425)frame=5425; /* TRIPLO28_JAO_2026_12_29 */",
          "if(frame<0)frame=0;if(frame>5449)frame=5449; /* TRIPLO28_PV_2026_12_29 */")
    m = re.search(r"static const short EXTRA_EQ\[5120\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 5144
    src = (src[:m.start()] + f"static const short EXTRA_EQ[5144]="
           f"{{{eq_total}}};" + src[m.end():])
    src, nch = re.subn(r"frame<5066\?4:frame<5090\?6:frame<5114\?9:frame<5138\?10:frame<5162\?7:frame<5186\?11:frame<5210\?0:frame<5234\?1:frame<5258\?2:frame<5282\?5:frame<5306\?3:frame<5330\?4:frame<5354\?6:frame<5378\?9:frame<5402\?10:7;", r"frame<5066?4:frame<5090?6:frame<5114?9:frame<5138?10:frame<5162?7:frame<5186?11:frame<5210?0:frame<5234?1:frame<5258?2:frame<5282?5:frame<5306?3:frame<5330?4:frame<5354?6:frame<5378?9:frame<5402?10:frame<5426?7:11;", src, count=1); assert nch == 1, "cadeia"
    src, nch = re.subn(r"frame<5306\?extraPiu20:frame<5330\?extraMushi19:frame<5354\?extraSombra21:frame<5378\?extraRafael20:frame<5402\?extraGil19:extraJao20;", r"frame<5306?extraPiu20:frame<5330?extraMushi19:frame<5354?extraSombra21:frame<5378?extraRafael20:frame<5402?extraGil19:frame<5426?extraJao20:extraPv19;", src, count=1); assert nch == 1, "cadeia atlas"
    src, nch = re.subn(r"frame<5306\?frame-5282:frame<5330\?frame-5306:frame<5354\?frame-5330:frame<5378\?frame-5354:frame<5402\?frame-5378:frame-5402;", r"frame<5306?frame-5282:frame<5330?frame-5306:frame<5354?frame-5330:frame<5378?frame-5354:frame<5402?frame-5378:frame<5426?frame-5402:frame-5426;", src, count=1); assert nch == 1, "cadeia indice"
    troca("static C2D_SpriteSheet extraJao20; /* TRIPLO28_JAO_2026_12_29 */",
          "static C2D_SpriteSheet extraJao20; /* TRIPLO28_JAO_2026_12_29 */\n"
          "static C2D_SpriteSheet extraPv19; /* TRIPLO28_PV_2026_12_29 */")
    troca(" /* TRIPLO28_JAO_2026_12_29: j28_* do Jao so residente */\n"
          " if(quer&&atlasResidente[7]&&!extraJao20)\n"
          "  extraJao20=carregarAtlas(extra_jao20_t3x,\n"
          "   extra_jao20_t3x_size);\n"
          " else if(!quer&&extraJao20){\n"
          "  C2D_SpriteSheetFree(extraJao20);extraJao20=NULL;}",
          " /* TRIPLO28_JAO_2026_12_29: j28_* do Jao so residente */\n"
          " if(quer&&atlasResidente[7]&&!extraJao20)\n"
          "  extraJao20=carregarAtlas(extra_jao20_t3x,\n"
          "   extra_jao20_t3x_size);\n"
          " else if(!quer&&extraJao20){\n"
          "  C2D_SpriteSheetFree(extraJao20);extraJao20=NULL;}\n"
          " /* TRIPLO28_PV_2026_12_29: pv28_* do PV so residente */\n"
          " if(quer&&atlasResidente[11]&&!extraPv19)\n"
          "  extraPv19=carregarAtlas(extra_pv19_t3x,\n"
          "   extra_pv19_t3x_size);\n"
          " else if(!quer&&extraPv19){\n"
          "  C2D_SpriteSheetFree(extraPv19);extraPv19=NULL;}")
    troca(" if(quem==7&&extraJao20){C2D_SpriteSheetFree(extraJao20);extraJao20=NULL;} /* TRIPLO28_JAO_2026_12_29 */",
          " if(quem==7&&extraJao20){C2D_SpriteSheetFree(extraJao20);extraJao20=NULL;} /* TRIPLO28_JAO_2026_12_29 */\n"
          " if(quem==11&&extraPv19){C2D_SpriteSheetFree(extraPv19);extraPv19=NULL;} /* TRIPLO28_PV_2026_12_29 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>5425)return; /* TRIPLO28_JAO_2026_12_29 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>5449)return; /* TRIPLO28_PV_2026_12_29 */")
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
    print(f"3ds: 24 poses extra pv19, gfx.zip {len(entradas)} "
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
    if "TRIPLO28_PV_2026_12_29" in src and manifesto_p.exists():
        print("r36s: POSE_XPV28 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/paulo-vitor-pv/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 4806, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[4735]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 4735, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 4806 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 4806, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XPV28_" + pose[5:].upper()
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
                          "pose_idx": 4806 + i, "arquivo": arq,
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

    troca("#define NPOSE 4806 /* TRIPLO28_JAO_2026_12_29: +24 poses j28_* do Jao */",
          "#define NPOSE 4830 /* TRIPLO28_PV_2026_12_29: "
          "+24 poses pv28_* do PV */")
    troca("POSE_XJ28_CAIR_VOLTA };",
          "POSE_XJ28_CAIR_VOLTA, /* TRIPLO28_PV_2026_12_29 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_j28_cair_volta"\n};',
          '"extra_j28_cair_volta",'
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
    troca("static const int BASE_B[4735]={",
          "static const int BASE_B[4759]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<4806?BASE_B[pose-71]:pose; /* TRIPLO28_JAO_2026_12_29 */",
          "return pose>=71&&pose<4830?BASE_B[pose-71]:pose; /* TRIPLO28_PV_2026_12_29 */")
    troca("    case POSE_XJ28_CAIR_VOLTA: return !(ch==6);",
          "    case POSE_XJ28_CAIR_VOLTA: return !(ch==6);\n"
          "    /* TRIPLO28_PV_2026_12_29: POSE_XPV28_* so no PV */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==10);")
    src = src.replace("#define TEX_MAX 5417 /* TRIPLO28_JAO_2026_12_29: pior par 4806+611=5417 */",
                      "#define TEX_MAX 5441 /* TRIPLO28_PV_2026_12_29: pior par 4830+611=5441 */ /* TRIPLO28_JAO_2026_12_29: pior par 4806+611=5417 */",1)
    src = src.replace("TEX_MAX!=5417", "TEX_MAX!=5441")
    src = src.replace("texTotal!=5417", "texTotal!=5441")
    src = src.replace("NPOSE+611!=5417", "NPOSE+611!=5441")
    src = src.replace("NPOSE+611!=TEX_MAX", "NPOSE+611!=TEX_MAX")
    src = src.replace("NCHAR*NPOSE!=52866", "NCHAR*NPOSE!=53130")
    src = src.replace("NPOSE!=4806", "NPOSE!=4830")
    src = src.replace("ultima!=4805 /* TRIPLO28_JAO_2026_12_29 */", "ultima!=4829 /* TRIPLO28_PV_2026_12_12_29 */".replace("12_12","12"))
    src = src.replace("conta[0]!=4806", "conta[0]!=4830")
    # espelho maximo segue 611 (Alex/Nuscas), PV ch=10 abaixo do maximo
    src = src.replace("conta[0]!=4806||conta[1]!=611||ultima!=4805 /* TRIPLO28_JAO_2026_12_29 */", "conta[0]!=4830||conta[1]!=611||ultima!=4829 /* TRIPLO28_PV_2026_12_29 */")
    src = src.replace("4734+611>TEX_MAX", "4758+611>TEX_MAX")
    src = src.replace("proprias+golpes+4735!=NPOSE", "proprias+golpes+4759!=NPOSE")
    src = src.replace("for(p2=4374;p2<NPOSE;p2++) /* TRIPLO28_JAO_2026_12_29: cache enche teto 5417 (inicio 4350->4374, espelho maximo segue 611) */", "for(p2=4398;p2<NPOSE;p2++) /* TRIPLO28_PV_2026_12_29: cache enche teto 5441 (inicio 4374->4398, espelho maximo segue 611) */")
    src = src.replace('"2.444.0"', '"2.445.0"')
    troca('#define VERSAO "2.445.0"',
          '#define VERSAO "2.445.0" /* TRIPLO28_PV_2026_12_29: '
          '24 poses pv28_* do PV viram POSE_XPV28_* '
          'com PNG proprio paulo-vitor-pv, token trocado nos vizinhos CLIP_IDLE_PIU declarados, PV 624->648 derivados zerados, so-PV ch=10, '
          'ticks/caixas intactos; Jhonatan fora; local '
          'sem subir ainda, nao pronto */')
    main_p.write_text(src)
    man = {"data": "2026-12-29", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses POSE_XPV28 do PV")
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
