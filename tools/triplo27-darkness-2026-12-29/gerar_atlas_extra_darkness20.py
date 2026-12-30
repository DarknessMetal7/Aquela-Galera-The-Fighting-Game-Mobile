"""Atlas extra darkness20 -- triplo27 Darkness 2026-12-29 (local, sem subir).
24 dk27_* em extra_darkness20 rgba5551 frames 4922-4945 FR_XD20, dono 0;
so par solo/selecao, fallback equivalente. R36S NPOSE 4302->4326
POSE_XD27_* PNG proprio guigo, so-Darkness ch=0. Vizinhos declarados
(3DS cair_chao 17 + apanhar_tick 7, clips proprios esgotados; R36S
taunt generico 9 + cair_chao generico 13 + derrota generica 2).
Ticks/caixas intactos, nada apagado, Sombra sem duplicar. 83%/17%,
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

# (pose, clip 3DS, clip R36S); 3DS 15 no cair_chao proprio + 9 no apanhar proprio (cair_ko esgotado), R36S 14 vitoria + 10 taunt vizinhos declarados (vitoria esgotou livres)
POSES = [
 ("dk27_cruzada_prep_garras", "CLIP_CAIR_CHAO_Q", "CLIP_TAUNT"),
 ("dk27_cruzada_volta_garras", "CLIP_CAIR_CHAO_Q", "CLIP_TAUNT"),
 ("dk27_baixa_prep_garras", "CLIP_CAIR_CHAO_Q", "CLIP_TAUNT"),
 ("dk27_baixa_volta_garras", "CLIP_CAIR_CHAO_Q", "CLIP_TAUNT"),
 ("dk27_gancho_prep_garras", "CLIP_CAIR_CHAO_Q", "CLIP_TAUNT"),
 ("dk27_gancho_volta_garras", "CLIP_CAIR_CHAO_Q", "CLIP_TAUNT"),
 ("dk27_rasteira_prep_garras", "CLIP_CAIR_CHAO_Q", "CLIP_TAUNT"),
 ("dk27_rasteira_volta_garras", "CLIP_CAIR_CHAO_Q", "CLIP_TAUNT"),
 ("dk27_rekka1_prep_garras", "CLIP_CAIR_CHAO_Q", "CLIP_TAUNT"),
 ("dk27_rekka1_volta_garras", "CLIP_CAIR_CHAO_Q", "CLIP_CAIR_CHAO"),
 ("dk27_rekka3_prep_garras", "CLIP_CAIR_CHAO_Q", "CLIP_CAIR_CHAO"),
 ("dk27_rekka3_volta_garras", "CLIP_CAIR_CHAO_Q", "CLIP_CAIR_CHAO"),
 ("dk27_aerea_cruzada_prep_garras", "CLIP_CAIR_CHAO_Q", "CLIP_CAIR_CHAO"),
 ("dk27_aerea_cruzada_volta_garras", "CLIP_CAIR_CHAO_Q", "CLIP_CAIR_CHAO"),
 ("dk27_largo_prep_garras", "CLIP_CAIR_CHAO_Q", "CLIP_CAIR_CHAO"),
 ("dk27_largo_volta_garras", "CLIP_CAIR_CHAO_Q", "CLIP_CAIR_CHAO"),
 ("dk27_taunt_prep_garras", "CLIP_CAIR_CHAO_Q", "CLIP_CAIR_CHAO"),
 ("dk27_taunt_volta_garras", "CLIP_APANHAR_TICK_Q", "CLIP_CAIR_CHAO"),
 ("dk27_vitoria_prep_garras", "CLIP_APANHAR_TICK_Q", "CLIP_CAIR_CHAO"),
 ("dk27_vitoria_volta_garras", "CLIP_APANHAR_TICK_Q", "CLIP_CAIR_CHAO"),
 ("dk27_max_prep_garras", "CLIP_APANHAR_TICK_Q", "CLIP_CAIR_CHAO"),
 ("dk27_max_volta_garras", "CLIP_APANHAR_TICK_Q", "CLIP_CAIR_CHAO"),
 ("dk27_bloquear_prep_garras", "CLIP_APANHAR_TICK_Q", "CLIP_DERROTA"),
 ("dk27_bloquear_volta_garras", "CLIP_APANHAR_TICK_Q", "CLIP_DERROTA"),
]
FRAME0 = 4922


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
    if "TRIPLO27_DARKNESS_2026_12_29" in src and manifesto_p.exists():
        print("3ds: atlas extra darkness20 ja aplicado (idempotente)")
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
        tela, fator = encaixar(MOB / "guigo/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_darkness20_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_darkness20.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_darkness20_t3x.h").write_text(
        "/* stub atlas extra_darkness20 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_darkness20_t3x[]={0};\n"
        "static const unsigned int extra_darkness20_t3x_size=1;\n")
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
        novo = f"FR_XD20_{i:02d}"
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

    troca('#include "extra_rafael18_t3x.h" /* TRIPLO26_RAFAEL_2026_12_29 */',
          '#include "extra_rafael18_t3x.h" /* TRIPLO26_RAFAEL_2026_12_29 */\n'
          '#include "extra_darkness20_t3x.h" /* TRIPLO27_DARKNESS_2026_12_29 */')
    defs = [f"#define FR_XD20_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XR18_23 4921",
          "#define FR_XR18_23 4921\n"
          "/* TRIPLO27_DARKNESS_2026_12_29 frames extra 4922-4945 (dk27_* Darkness) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.535.0"',
          '#define VERSAO_JOGO "0.536.0" /* TRIPLO27_DARKNESS_2026_12_29: '
          'atlas novo extra_darkness20 (24 poses dk27_* do Darkness '
          'prep/volta de garra cruzada/baixa/gancho/rasteira/rekka1/rekka3/garra aerea cruzada/largo/taunt/vitoria/max/bloquear, vizinhos declarados no manifesto) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Darkness 648->672 derivados zerados; '
          'Jhonatan fora; local sem subir ainda, nao pronto */ /* 0.535.0')
    troca("if(frame<0)frame=0;if(frame>4921)frame=4921; /* TRIPLO26_RAFAEL_2026_12_29 */",
          "if(frame<0)frame=0;if(frame>4945)frame=4945; /* TRIPLO27_DARKNESS_2026_12_29 */")
    m = re.search(r"static const short EXTRA_EQ\[4616\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 4640
    src = (src[:m.start()] + f"static const short EXTRA_EQ[4640]="
           f"{{{eq_total}}};" + src[m.end():])
    src, nch = re.subn(r"frame<4850\?11:frame<4874\?2:frame<4898\?5:9;", r"frame<4850?11:frame<4874?2:frame<4898?5:frame<4922?9:0;", src, count=1); assert nch == 1, "cadeia dono"
    src, nch = re.subn(r"frame<4850\?extraPv17:frame<4874\?extraNuscas18:frame<4898\?extraAlex19:extraRafael18;", r"frame<4850?extraPv17:frame<4874?extraNuscas18:frame<4898?extraAlex19:frame<4922?extraRafael18:extraDarkness20;", src, count=1); assert nch == 1, "cadeia atlas"
    src, nch = re.subn(r"frame<4850\?frame-4826:frame<4874\?frame-4850:frame<4898\?frame-4874:frame-4898;", r"frame<4850?frame-4826:frame<4874?frame-4850:frame<4898?frame-4874:frame<4922?frame-4898:frame-4922;", src, count=1); assert nch == 1, "cadeia indice"
    troca("static C2D_SpriteSheet extraRafael18; /* TRIPLO26_RAFAEL_2026_12_29 */",
          "static C2D_SpriteSheet extraRafael18; /* TRIPLO26_RAFAEL_2026_12_29 */\n"
          "static C2D_SpriteSheet extraDarkness20; /* TRIPLO27_DARKNESS_2026_12_29 */")
    troca(" /* TRIPLO26_RAFAEL_2026_12_29: rf26_* do Rafael so residente */\n"
          " if(quer&&atlasResidente[9]&&!extraRafael18)\n"
          "  extraRafael18=carregarAtlas(extra_rafael18_t3x,\n"
          "   extra_rafael18_t3x_size);\n"
          " else if(!quer&&extraRafael18){\n"
          "  C2D_SpriteSheetFree(extraRafael18);extraRafael18=NULL;}",
          " /* TRIPLO26_RAFAEL_2026_12_29: rf26_* do Rafael so residente */\n"
          " if(quer&&atlasResidente[9]&&!extraRafael18)\n"
          "  extraRafael18=carregarAtlas(extra_rafael18_t3x,\n"
          "   extra_rafael18_t3x_size);\n"
          " else if(!quer&&extraRafael18){\n"
          "  C2D_SpriteSheetFree(extraRafael18);extraRafael18=NULL;}\n"
          " /* TRIPLO27_DARKNESS_2026_12_29: dk27_* do Darkness so residente */\n"
          " if(quer&&atlasResidente[0]&&!extraDarkness20)\n"
          "  extraDarkness20=carregarAtlas(extra_darkness20_t3x,\n"
          "   extra_darkness20_t3x_size);\n"
          " else if(!quer&&extraDarkness20){\n"
          "  C2D_SpriteSheetFree(extraDarkness20);extraDarkness20=NULL;}")
    troca(" if(quem==9&&extraRafael18){C2D_SpriteSheetFree(extraRafael18);extraRafael18=NULL;} /* TRIPLO26_RAFAEL_2026_12_29 */",
          " if(quem==9&&extraRafael18){C2D_SpriteSheetFree(extraRafael18);extraRafael18=NULL;} /* TRIPLO26_RAFAEL_2026_12_29 */\n"
          " if(quem==0&&extraDarkness20){C2D_SpriteSheetFree(extraDarkness20);extraDarkness20=NULL;} /* TRIPLO27_DARKNESS_2026_12_29 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>4921)return; /* TRIPLO26_RAFAEL_2026_12_29 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>4945)return; /* TRIPLO27_DARKNESS_2026_12_29 */")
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
    print(f"3ds: 24 poses extra darkness20, gfx.zip {len(entradas)} "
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
    if "TRIPLO27_DARKNESS_2026_12_29" in src and manifesto_p.exists():
        print("r36s: POSE_XD27 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/guigo/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 4302, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[4231\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 4231, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 4302 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 4302, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XD27_" + pose[5:].upper()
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
                          "pose_idx": 4302 + i, "arquivo": arq,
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

    troca("#define NPOSE 4302 /* TRIPLO26_RAFAEL_2026_12_29: +24 poses rf26_* do Rafael */",
          "#define NPOSE 4326 /* TRIPLO27_DARKNESS_2026_12_29: "
          "+24 poses dk27_* do Darkness */")
    troca("POSE_XRF26_BLOQUEAR_VOLTA };",
          "POSE_XRF26_BLOQUEAR_VOLTA, /* TRIPLO27_DARKNESS_2026_12_29 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_rf26_bloquear_volta"\n};',
          '"extra_a26_pre_pulo_prep",'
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
    troca("static const int BASE_B[4231]={",
          "static const int BASE_B[4255]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<4302?BASE_B[pose-71]:pose; /* TRIPLO26_RAFAEL_2026_12_29 */",
          "return pose>=71&&pose<4326?BASE_B[pose-71]:pose; /* TRIPLO27_DARKNESS_2026_12_29 */")
    troca("    case POSE_XRF26_BLOQUEAR_VOLTA: return !(ch==8||ch==9);",
          "    case POSE_XRF26_BLOQUEAR_VOLTA: return !(ch==8||ch==9);\n"
          "    /* TRIPLO27_DARKNESS_2026_12_29: POSE_XD27_* so no Darkness */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==0);")
    src = src.replace("#define TEX_MAX 4865 /* TRIPLO26_RAFAEL_2026_12_29: pior par 4302+563=4865 */",
                      "#define TEX_MAX 4889 /* TRIPLO27_DARKNESS_2026_12_29: pior par 4326+563=4889 */ /* TRIPLO26_RAFAEL_2026_12_29: pior par 4302+563=4865 */",1)
    src = src.replace("TEX_MAX!=4865", "TEX_MAX!=4889")
    src = src.replace("texTotal!=4865", "texTotal!=4889")
    src = src.replace("NPOSE+563!=4865", "NPOSE+563!=4889")
    src = src.replace("NPOSE+539!=TEX_MAX", "NPOSE+539!=TEX_MAX")
    src = src.replace("NCHAR*NPOSE!=47322", "NCHAR*NPOSE!=47586")
    src = src.replace("NPOSE!=4302", "NPOSE!=4326")
    src = src.replace("ultima!=4301 /* TRIPLO26_RAFAEL_2026_12_29 */", "ultima!=4325 /* TRIPLO27_DARKNESS_2026_12_29 */")
    src = src.replace("conta[0]!=4302", "conta[0]!=4326")
    # espelho segue 563 (Alex/Rafael)
    src = src.replace("4302+563>TEX_MAX", "4326+563>TEX_MAX")
    src = src.replace("proprias+golpes+4231!=NPOSE", "proprias+golpes+4255!=NPOSE")
    src = src.replace("for(p2=3918;p2<NPOSE;p2++) /* TRIPLO26_RAFAEL_2026_12_29: cache enche teto 4865 */", "for(p2=3942;p2<NPOSE;p2++) /* TRIPLO27_DARKNESS_2026_12_29: cache enche teto 4889 */")
    src = src.replace('"2.423.0"', '"2.424.0"')
    troca('#define VERSAO "2.424.0"',
          '#define VERSAO "2.424.0" /* TRIPLO27_DARKNESS_2026_12_29: '
          '24 poses dk27_* do Darkness viram POSE_XD27_* '
          'com PNG proprio guigo, token trocado nos clips proprios/vizinhos declarados no manifesto, Darkness 648->672 derivados zerados, '
          'ticks/caixas intactos; Jhonatan fora; local '
          'sem subir ainda, nao pronto */')
    main_p.write_text(src)
    man = {"data": "2026-12-29", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses POSE_XD27 do Darkness")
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
