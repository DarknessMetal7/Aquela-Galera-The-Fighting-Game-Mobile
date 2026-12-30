"""Atlas extra gil16 -- triplo24 Gil Kurtinho 2026-12-29 (local, sem subir).
24 gl24_* em extra_gil16 rgba5551 frames 4514-4537 FR_XG16, dono 10;
so par solo/selecao, fallback equivalente. R36S NPOSE 3894->3918
POSE_XGL24_* PNG proprio gil-marvila, so-Gil ch=9. Clips proprios/vizinhos declarados. Ticks/caixas intactos, nada apagado, copia sem
duplicar. 80%/20%, Jhonatan fora."""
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

# (pose, clip 3DS, clip R36S); proprios PV onde ha, genericos DARK/vizinhos declarados onde clip proprio nao existe/esgotar
POSES = [
 ("gl24_soco_prep", "CLIP_GIL_CAIR_KO_TICK_Q", "CLIP_VITORIA_GIL"),
 ("gl24_soco_volta", "CLIP_GIL_CAIR_KO_TICK_Q", "CLIP_VITORIA_GIL"),
 ("gl24_chute_prep", "CLIP_GIL_CAIR_KO_TICK_Q", "CLIP_VITORIA_GIL"),
 ("gl24_chute_volta", "CLIP_GIL_CAIR_KO_TICK_Q", "CLIP_VITORIA_GIL"),
 ("gl24_especial_prep", "CLIP_GIL_CAIR_KO_TICK_Q", "CLIP_VITORIA_GIL"),
 ("gl24_especial_volta", "CLIP_GIL_CAIR_KO_TICK_Q", "CLIP_VITORIA_GIL"),
 ("gl24_rasteira_prep", "CLIP_GIL_CAIR_KO_TICK_Q", "CLIP_VITORIA_GIL"),
 ("gl24_rasteira_volta", "CLIP_GIL_CAIR_KO_TICK_Q", "CLIP_VITORIA_GIL"),
 ("gl24_entrada_prep", "CLIP_GIL_CAIR_KO_TICK_Q", "CLIP_VITORIA_GIL"),
 ("gl24_entrada_volta", "CLIP_GIL_CAIR_KO_TICK_Q", "CLIP_VITORIA_GIL"),
 ("gl24_taunt_prep", "CLIP_GIL_CAIR_KO_TICK_Q", "CLIP_VITORIA_GIL"),
 ("gl24_taunt_volta", "CLIP_GIL_CAIR_KO_TICK_Q", "CLIP_VITORIA_GIL"),
 ("gl24_max_prep", "CLIP_GIL_CAIR_KO_TICK_Q", "CLIP_VITORIA_GIL"),
 ("gl24_max_volta", "CLIP_GIL_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_GIL"),
 ("gl24_andar_prep", "CLIP_GIL_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_GIL"),
 ("gl24_andar_volta", "CLIP_GIL_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_GIL"),
 ("gl24_correr_prep", "CLIP_GIL_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_GIL"),
 ("gl24_correr_volta", "CLIP_GIL_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_GIL"),
 ("gl24_pular_prep", "CLIP_GIL_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_GIL"),
 ("gl24_pular_volta", "CLIP_GIL_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_GIL"),
 ("gl24_apanhar_prep", "CLIP_GIL_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_GIL"),
 ("gl24_apanhar_volta", "CLIP_GIL_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_GIL"),
 ("gl24_esquiva_prep", "CLIP_GIL_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_GIL"),
 ("gl24_esquiva_volta", "CLIP_GIL_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_GIL"),
]
FRAME0 = 4514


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
    if "TRIPLO24_GIL_2026_12_29" in src and manifesto_p.exists():
        print("3ds: atlas extra gil16 ja aplicado (idempotente)")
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
        arq = f"extra_gil16_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_gil16.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_gil16_t3x.h").write_text(
        "/* stub atlas extra_gil16 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_gil16_t3x[]={0};\n"
        "static const unsigned int extra_gil16_t3x_size=1;\n")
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
        novo = f"FR_XG16_{i:02d}"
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

    troca('#include "extra_rafael16_t3x.h" /* TRIPLO24_RAFAEL_2026_12_29 */',
          '#include "extra_rafael16_t3x.h" /* TRIPLO24_RAFAEL_2026_12_29 */\n'
          '#include "extra_gil16_t3x.h" /* TRIPLO24_GIL_2026_12_29 */')
    defs = [f"#define FR_XG16_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XR16_23 4513",
          "#define FR_XR16_23 4513\n"
          "/* TRIPLO24_GIL_2026_12_29 frames extra 4514-4537 (gl24_* Gil) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.518.0"',
          '#define VERSAO_JOGO "0.519.0" /* TRIPLO24_GIL_2026_12_29: '
          'atlas novo extra_gil16 (24 poses gl24_* do Gil Kurtinho '
          'preparacao/volta de soco/chute/especial/rasteira/entrada/taunt/max/andar/correr/pular/apanhar/esquiva, vizinhos declarados CLIP_GIL_CAIR_KO_TICK_Q/CLIP_GIL_CAIR_CHAO_TICK_Q declarados onde clip proprio/generico esgotou) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Gil 552->576; '
          'Jhonatan fora; local sem subir ainda, nao pronto */ /* 0.518.0')
    troca("if(frame<0)frame=0;if(frame>4513)frame=4513; /* TRIPLO24_RAFAEL_2026_12_29 */",
          "if(frame<0)frame=0;if(frame>4537)frame=4537; /* TRIPLO24_GIL_2026_12_29 */")
    m = re.search(r"static const short EXTRA_EQ\[4208\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 4232
    src = (src[:m.start()] + f"static const short EXTRA_EQ[4232]="
           f"{{{eq_total}}};" + src[m.end():])
    src, nch = re.subn(r"frame<4346\?0:frame<4370\?1:frame<4394\?2:frame<4418\?5:frame<4442\?3:frame<4466\?4:frame<4490\?6:9;", r"frame<4346?0:frame<4370?1:frame<4394?2:frame<4418?5:frame<4442?3:frame<4466?4:frame<4490?6:frame<4514?9:10;", src, count=1); assert nch == 1, "cadeia dono"
    src, nch = re.subn(r"frame<4346\?extraDarkness18:frame<4370\?extraBatuta18:frame<4394\?extraNuscas16:frame<4418\?extraAlex17:frame<4442\?extraPiu17:frame<4466\?extraMushi16:frame<4490\?extraSombra18:extraRafael16;", r"frame<4346?extraDarkness18:frame<4370?extraBatuta18:frame<4394?extraNuscas16:frame<4418?extraAlex17:frame<4442?extraPiu17:frame<4466?extraMushi16:frame<4490?extraSombra18:frame<4514?extraRafael16:extraGil16;", src, count=1); assert nch == 1, "cadeia atlas"
    src, nch = re.subn(r"frame<4346\?frame-4322:frame<4370\?frame-4346:frame<4394\?frame-4370:frame<4418\?frame-4394:frame<4442\?frame-4418:frame<4466\?frame-4442:frame<4490\?frame-4466:frame-4490;", r"frame<4346?frame-4322:frame<4370?frame-4346:frame<4394?frame-4370:frame<4418?frame-4394:frame<4442?frame-4418:frame<4466?frame-4442:frame<4490?frame-4466:frame<4514?frame-4490:frame-4514;", src, count=1); assert nch == 1, "cadeia indice"
    troca("static C2D_SpriteSheet extraRafael16; /* TRIPLO24_RAFAEL_2026_12_29 */",
          "static C2D_SpriteSheet extraRafael16; /* TRIPLO24_RAFAEL_2026_12_29 */\n"
          "static C2D_SpriteSheet extraGil16; /* TRIPLO24_GIL_2026_12_29 */")
    troca(" /* TRIPLO24_RAFAEL_2026_12_29: rf24_* do Rafael so residente */\n"
          " if(quer&&atlasResidente[9]&&!extraRafael16)\n"
          "  extraRafael16=carregarAtlas(extra_rafael16_t3x,\n"
          "   extra_rafael16_t3x_size);\n"
          " else if(!quer&&extraRafael16){\n"
          "  C2D_SpriteSheetFree(extraRafael16);extraRafael16=NULL;}",
          " /* TRIPLO24_RAFAEL_2026_12_29: rf24_* do Rafael so residente */\n"
          " if(quer&&atlasResidente[9]&&!extraRafael16)\n"
          "  extraRafael16=carregarAtlas(extra_rafael16_t3x,\n"
          "   extra_rafael16_t3x_size);\n"
          " else if(!quer&&extraRafael16){\n"
          "  C2D_SpriteSheetFree(extraRafael16);extraRafael16=NULL;}\n"
          " /* TRIPLO24_GIL_2026_12_29: gl24_* do Gil so residente */\n"
          " if(quer&&atlasResidente[10]&&!extraGil16)\n"
          "  extraGil16=carregarAtlas(extra_gil16_t3x,\n"
          "   extra_gil16_t3x_size);\n"
          " else if(!quer&&extraGil16){\n"
          "  C2D_SpriteSheetFree(extraGil16);extraGil16=NULL;}")
    troca(" if(quem==9&&extraRafael16){C2D_SpriteSheetFree(extraRafael16);extraRafael16=NULL;} /* TRIPLO24_RAFAEL_2026_12_29 */",
          " if(quem==9&&extraRafael16){C2D_SpriteSheetFree(extraRafael16);extraRafael16=NULL;} /* TRIPLO24_RAFAEL_2026_12_29 */\n"
          " if(quem==10&&extraGil16){C2D_SpriteSheetFree(extraGil16);extraGil16=NULL;} /* TRIPLO24_GIL_2026_12_29 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>4513)return; /* TRIPLO24_RAFAEL_2026_12_29 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>4537)return; /* TRIPLO24_GIL_2026_12_29 */")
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
    print(f"3ds: 24 poses extra gil16, gfx.zip {len(entradas)} "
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
    if "TRIPLO24_GIL_2026_12_29" in src and manifesto_p.exists():
        print("r36s: POSE_XGL24 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/gil-marvila/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 3894, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[3823\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 3823, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 3894 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 3894, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XGL24_" + pose[5:].upper()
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
                          "pose_idx": 3894 + i, "arquivo": arq,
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

    troca("#define NPOSE 3894 /* TRIPLO24_RAFAEL_2026_12_29: +24 poses rf24_* do Rafael */",
          "#define NPOSE 3918 /* TRIPLO24_GIL_2026_12_29: "
          "+24 poses gl24_* do Gil */")
    troca("POSE_XRF24_ESQUIVA_VOLTA };",
          "POSE_XRF24_ESQUIVA_VOLTA, /* TRIPLO24_GIL_2026_12_29 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_rf24_esquiva_volta"\n};',
          '"extra_rf24_esquiva_volta",'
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
    troca("static const int BASE_B[3823]={",
          "static const int BASE_B[3847]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<3894?BASE_B[pose-71]:pose; /* TRIPLO24_RAFAEL_2026_12_29 */",
          "return pose>=71&&pose<3918?BASE_B[pose-71]:pose; /* TRIPLO24_GIL_2026_12_29 */")
    troca("    case POSE_XRF24_ESQUIVA_VOLTA: return !(ch==8||ch==9);",
          "    case POSE_XRF24_ESQUIVA_VOLTA: return !(ch==8||ch==9);\n"
          "    /* TRIPLO24_GIL_2026_12_29: POSE_XGL24_* so no Gil */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==9);")
    src = src.replace("#define TEX_MAX 4409 /* TRIPLO24_RAFAEL_2026_12_29: pior par 3894+515=4409 */",
                      "#define TEX_MAX 4433 /* TRIPLO24_GIL_2026_12_29: pior par 3918+515=4433 */ /* TRIPLO24_RAFAEL_2026_12_29: pior par 3894+515=4409 */",1)
    src = src.replace("TEX_MAX!=4409", "TEX_MAX!=4433")
    src = src.replace("texTotal!=4409", "texTotal!=4433")
    src = src.replace("NPOSE+515!=4409", "NPOSE+515!=4433")
    src = src.replace("NCHAR*NPOSE!=42834", "NCHAR*NPOSE!=43098")
    src = src.replace("NPOSE!=3894", "NPOSE!=3918")
    src = src.replace("conta[0]!=3894", "conta[0]!=3918")
    src = src.replace("3894+515>TEX_MAX", "3918+515>TEX_MAX")
    src = src.replace("proprias+golpes+3823!=NPOSE", "proprias+golpes+3847!=NPOSE")
    src = src.replace("for(p2=3558;p2<NPOSE;p2++) /* TRIPLO24_RAFAEL_2026_12_29: cache enche teto 4409 */", "for(p2=3582;p2<NPOSE;p2++) /* TRIPLO24_GIL_2026_12_29: cache enche teto 4433 */")
    src = src.replace('"2.406.0"', '"2.407.0"')
    src = src.replace("ultima!=3893", "ultima!=3917")
    pass # tHit pino conferido no gate
    troca('#define VERSAO "2.407.0"',
          '#define VERSAO "2.407.0" /* TRIPLO24_GIL_2026_12_29: '
          '24 poses gl24_* do Gil viram POSE_XGL24_* '
          'com PNG proprio gil-marvila, token trocado no vizinho declarado CLIP_VITORIA_GIL, Gil 552->576, '
          'ticks/caixas intactos; Jhonatan fora; local '
          'sem subir ainda, nao pronto */')
    pass # pinos conta/ultima ja atualizados acima
    pass # espelho max 515 mantido (Gil ch=9)
    pass
    pass # NPOSE+515 ja vigente
    main_p.write_text(src)
    man = {"data": "2026-12-29", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses POSE_XGL24 do Gil")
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
