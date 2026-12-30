"""Atlas extra gil14 -- triplo22 Gil Kurtinho 2026-12-29 (local, sem subir).
24 gl22_* em extra_gil14 rgba5551 frames 3962-4009 FR_XG14, dono 10;
so par solo/selecao, fallback equivalente. R36S NPOSE 3366->3390
POSE_XGL22_* PNG proprio gil-marvila. Clips proprios/genericos/vizinhos declarados. Ticks/caixas intactos, nada apagado, copia sem
duplicar. 78%/22%, Jhonatan fora."""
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

# (pose, clip 3DS, clip R36S); proprios Gil onde ha, genericos DARK/vizinhos declarados onde clip proprio nao existe/esgotar (pouso generico, tonto generico, sair passo entrada; R36S vitoria/tonto/taunt proprios, chute/apanhar_baixo vizinhos)
POSES = [
 ("gl22_virar_defesa_prep", "CLIP_DARK_CAIR_KO_TICK_Q", "CLIP_VITORIA_GIL"),
 ("gl22_virar_defesa_volta", "CLIP_DARK_CAIR_KO_TICK_Q", "CLIP_VITORIA_GIL"),
 ("gl22_cair_prep", "CLIP_GIL_CAIR_CHAO_TICK_Q", "CLIP_TONTO_GIL"),
 ("gl22_cair_volta", "CLIP_GIL_CAIR_CHAO_TICK_Q", "CLIP_TONTO_GIL"),
 ("gl22_levantar_prep", "CLIP_GIL_LEVANTAR_TICK_Q", "CLIP_VITORIA_GIL"),
 ("gl22_levantar_volta", "CLIP_GIL_LEVANTAR_TICK_Q", "CLIP_VITORIA_GIL"),
 ("gl22_tonto_prep", "CLIP_GIL_CAIR_TICK_Q", "CLIP_TONTO_GIL"),
 ("gl22_tonto_volta", "CLIP_GIL_CAIR_TICK_Q", "CLIP_TONTO_GIL"),
 ("gl22_virar_agachado_prep", "CLIP_GIL_BLOQUEAR_AGACH_TICK_Q", "CLIP_CHUTE_BAIXO_DARK"),
 ("gl22_virar_agachado_volta", "CLIP_GIL_BLOQUEAR_AGACH_TICK_Q", "CLIP_CHUTE_BAIXO_DARK"),
 ("gl22_pouso_prep", "CLIP_GIL_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_GIL"),
 ("gl22_pouso_volta", "CLIP_GIL_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_GIL"),
 ("gl22_pouso_corrida_prep", "CLIP_GIL_CAIR_CHAO_TICK_Q", "CLIP_CHUTE_DARK"),
 ("gl22_pouso_corrida_volta", "CLIP_GIL_CAIR_CHAO_TICK_Q", "CLIP_CHUTE_DARK"),
 ("gl22_pouso_andar_prep", "CLIP_GIL_CAIR_CHAO_TICK_Q", "CLIP_CHUTE_DARK"),
 ("gl22_pouso_andar_volta", "CLIP_GIL_CAIR_CHAO_TICK_Q", "CLIP_CHUTE_DARK"),
 ("gl22_pouso_agachado_prep", "CLIP_GIL_APANH_AGACH_TICK_Q", "CLIP_TAUNT_GIL"), # chute_baixo esgotou R36S, vizinho taunt proprio declarado
 ("gl22_pouso_agachado_volta", "CLIP_GIL_APANH_AGACH_TICK_Q", "CLIP_TAUNT_GIL"), # chute_baixo esgotou R36S, vizinho taunt proprio declarado
 ("gl22_entrar_guarda_prep", "CLIP_DARK_CAIR_KO_TICK_Q", "CLIP_VITORIA_GIL"),
 ("gl22_entrar_guarda_volta", "CLIP_DARK_CAIR_KO_TICK_Q", "CLIP_VITORIA_GIL"),
 ("gl22_sair_guarda_passo_prep", "CLIP_GIL_ESQUIVA_TICK_Q", "CLIP_TAUNT_GIL"),
 ("gl22_sair_guarda_passo_volta", "CLIP_GIL_ESQUIVA_TICK_Q", "CLIP_TAUNT_GIL"),
 ("gl22_entrar_guarda_agachado_prep", "CLIP_GIL_BLOQUEAR_AGACH_TICK_Q", "CLIP_TAUNT_GIL"), # chute_baixo esgotou R36S, vizinho taunt proprio declarado
 ("gl22_entrar_guarda_agachado_volta", "CLIP_GIL_BLOQUEAR_AGACH_TICK_Q", "CLIP_TAUNT_GIL"), # chute_baixo esgotou R36S, vizinho taunt proprio declarado
]
FRAME0 = 3986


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
    if "TRIPLO22_GIL_2026_12_29" in src and manifesto_p.exists():
        print("3ds: atlas extra gil14 ja aplicado (idempotente)")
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
        arq = f"extra_gil14_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_gil14.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_gil14_t3x.h").write_text(
        "/* stub atlas extra_gil14 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_gil14_t3x[]={0};\n"
        "static const unsigned int extra_gil14_t3x_size=1;\n")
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
        novo = f"FR_XG14_{i:02d}"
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

    troca('#include "extra_rafael14_t3x.h" /* TRIPLO22_RAFAEL_2026_12_29 */',
          '#include "extra_rafael14_t3x.h" /* TRIPLO22_RAFAEL_2026_12_29 */\n'
          '#include "extra_gil14_t3x.h" /* TRIPLO22_GIL_2026_12_29 */')
    defs = [f"#define FR_XG14_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XR14_23 3985",
          "#define FR_XR14_23 3985\n"
          "/* TRIPLO22_GIL_2026_12_29 frames extra 3962-4009 (gl22_* Gil) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.496.0"',
          '#define VERSAO_JOGO "0.497.0" /* TRIPLO22_GIL_2026_12_29: '
          'atlas novo extra_gil14 (24 poses gl22_* do Gil Kurtinho '
          'preparacao/volta de virar_defesa/cair/levantar/tonto/virar_agachado/pouso/pouso_corrida/pouso_andar/pouso_agachado/entrar_guarda/sair_guarda_passo/entrar_guarda_agachado, vizinhos declarados) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Gil 504->528; '
          'Jhonatan fora; local sem subir ainda, nao pronto */ /* 0.496.0')
    troca("if(frame<0)frame=0;if(frame>3985)frame=3985; /* TRIPLO22_RAFAEL_2026_12_29 */",
          "if(frame<0)frame=0;if(frame>4009)frame=4009; /* TRIPLO22_GIL_2026_12_29 */")
    m = re.search(r"static const short EXTRA_EQ\[3680\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 3704
    src = (src[:m.start()] + f"static const short EXTRA_EQ[3704]="
           f"{{{eq_total}}};" + src[m.end():])
    src, nch = re.subn(r"frame<3914\?3:frame<3938\?4:frame<3962\?6:9;", r"frame<3914?3:frame<3938?4:frame<3962?6:frame<3986?9:10;", src, count=1); assert nch == 1, "cadeia dono"
    src, nch = re.subn(r"frame<3914\?extraPiu15:frame<3938\?extraMushi14:frame<3962\?extraSombra16:extraRafael14;", r"frame<3914?extraPiu15:frame<3938?extraMushi14:frame<3962?extraSombra16:frame<3986?extraRafael14:extraGil14;", src, count=1); assert nch == 1, "cadeia atlas"
    src, nch = re.subn(r"frame<3914\?frame-3890:frame<3938\?frame-3914:frame<3962\?frame-3938:frame-3962;", r"frame<3914?frame-3890:frame<3938?frame-3914:frame<3962?frame-3938:frame<3986?frame-3962:frame-3986;", src, count=1); assert nch == 1, "cadeia indice"
    troca("static C2D_SpriteSheet extraRafael14; /* TRIPLO22_RAFAEL_2026_12_29 */",
          "static C2D_SpriteSheet extraRafael14; /* TRIPLO22_RAFAEL_2026_12_29 */\n"
          "static C2D_SpriteSheet extraGil14; /* TRIPLO22_GIL_2026_12_29 */")
    troca(" /* TRIPLO22_RAFAEL_2026_12_29: rf22_* do Rafael so residente */\n"
          " if(quer&&atlasResidente[9]&&!extraRafael14)\n"
          "  extraRafael14=carregarAtlas(extra_rafael14_t3x,\n"
          "   extra_rafael14_t3x_size);\n"
          " else if(!quer&&extraRafael14){\n"
          "  C2D_SpriteSheetFree(extraRafael14);extraRafael14=NULL;}",
          " /* TRIPLO22_RAFAEL_2026_12_29: rf22_* do Rafael so residente */\n"
          " if(quer&&atlasResidente[9]&&!extraRafael14)\n"
          "  extraRafael14=carregarAtlas(extra_rafael14_t3x,\n"
          "   extra_rafael14_t3x_size);\n"
          " else if(!quer&&extraRafael14){\n"
          "  C2D_SpriteSheetFree(extraRafael14);extraRafael14=NULL;}\n"
          " /* TRIPLO22_GIL_2026_12_29: gl22_* do Gil so residente */\n"
          " if(quer&&atlasResidente[10]&&!extraGil14)\n"
          "  extraGil14=carregarAtlas(extra_gil14_t3x,\n"
          "   extra_gil14_t3x_size);\n"
          " else if(!quer&&extraGil14){\n"
          "  C2D_SpriteSheetFree(extraGil14);extraGil14=NULL;}")
    troca(" if(quem==9&&extraRafael14){C2D_SpriteSheetFree(extraRafael14);extraRafael14=NULL;} /* TRIPLO22_RAFAEL_2026_12_29 */",
          " if(quem==9&&extraRafael14){C2D_SpriteSheetFree(extraRafael14);extraRafael14=NULL;} /* TRIPLO22_RAFAEL_2026_12_29 */\n"
          " if(quem==10&&extraGil14){C2D_SpriteSheetFree(extraGil14);extraGil14=NULL;} /* TRIPLO22_GIL_2026_12_29 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>3985)return; /* TRIPLO22_RAFAEL_2026_12_29 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>4009)return; /* TRIPLO22_GIL_2026_12_29 */")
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
    print(f"3ds: 24 poses extra gil14, gfx.zip {len(entradas)} "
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
    if "TRIPLO22_GIL_2026_12_29" in src and manifesto_p.exists():
        print("r36s: POSE_XGL22 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/gil-marvila/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 3366, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[3295\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 3295, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 3366 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 3366, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XGL22_" + pose[5:].upper()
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
                          "pose_idx": 3390 + i, "arquivo": arq,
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

    troca("#define NPOSE 3366 /* TRIPLO22_RAFAEL_2026_12_29: +24 poses rf22_* do Rafael */",
          "#define NPOSE 3390 /* TRIPLO22_GIL_2026_12_29: "
          "+24 poses gl22_* do Gil */")
    troca("POSE_XRF22_ENTRAR_GUARDA_AGACHADO_VOLTA };",
          "POSE_XRF22_ENTRAR_GUARDA_AGACHADO_VOLTA, /* TRIPLO22_GIL_2026_12_29 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_rf22_entrar_guarda_agachado_volta"\n};',
          '"extra_rf22_entrar_guarda_agachado_volta",'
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
    troca("static const int BASE_B[3295]={",
          "static const int BASE_B[3319]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<3366?BASE_B[pose-71]:pose; /* TRIPLO22_RAFAEL_2026_12_29 */",
          "return pose>=71&&pose<3390?BASE_B[pose-71]:pose; /* TRIPLO22_GIL_2026_12_29 */")
    troca("    case POSE_XRF22_ENTRAR_GUARDA_AGACHADO_VOLTA: return !(ch==8||ch==9);",
          "    case POSE_XRF22_ENTRAR_GUARDA_AGACHADO_VOLTA: return !(ch==8||ch==9);\n"
          "    /* TRIPLO22_GIL_2026_12_29: POSE_XGL22_* so no Gil */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==9);")
    src = src.replace("#define TEX_MAX 3833 /* TRIPLO22_RAFAEL_2026_12_29: pior par 3366+467=3833 */",
                      "#define TEX_MAX 3857 /* TRIPLO22_GIL_2026_12_29: pior par 3390+467=3857 */ /* TRIPLO22_RAFAEL_2026_12_29: pior par 3366+467=3833 */",1)
    src = src.replace("TEX_MAX!=3833", "TEX_MAX!=3857")
    src = src.replace("texTotal!=3833", "texTotal!=3857")
    src = src.replace("NPOSE+467!=3833", "NPOSE+467!=3857")
    src = src.replace("NCHAR*NPOSE!=37026", "NCHAR*NPOSE!=37290")
    src = src.replace("NPOSE!=3366", "NPOSE!=3390")
    src = src.replace("conta[0]!=3366", "conta[0]!=3390")
    src = src.replace("3366+467>TEX_MAX", "3390+467>TEX_MAX")
    src = src.replace("proprias+golpes+3295!=NPOSE", "proprias+golpes+3319!=NPOSE")
    src = src.replace('"2.384.0"', '"2.385.0"')
    src = src.replace("ultima!=3365", "ultima!=3389")
    # corrigido no caminho: cache enche teto (2958->2982) e
    # cache teto
    src = src.replace("for(p2=3078;p2<NPOSE;p2++) /* TRIPLO22_RAFAEL_2026_12_29: cache enche teto 3833 */",
                      "for(p2=3102;p2<NPOSE;p2++) /* TRIPLO22_GIL_2026_12_29: cache enche teto 3857 */")
    pass # espelho max 467 mantido (Gil ch=9)
    troca('#define VERSAO "2.385.0"',
          '#define VERSAO "2.385.0" /* TRIPLO22_GIL_2026_12_29: '
          '24 poses gl22_* do Gil viram POSE_XGL22_* '
          'com PNG proprio gil-marvila, token trocado em clip proprio/vizinho '
          '(declarados), Gil 504->528, '
          'ticks/caixas intactos; Jhonatan fora; local '
          'sem subir ainda, nao pronto */')
    main_p.write_text(src)
    man = {"data": "2026-12-29", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses POSE_XGL22 do Gil")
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
