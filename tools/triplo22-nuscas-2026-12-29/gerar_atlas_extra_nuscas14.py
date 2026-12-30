"""Atlas extra nuscas14 -- triplo22 Nuscas 2026-12-29 (local, sem subir).
24 n22_* em extra_nuscas14 rgba5551 frames 3842-3865 FR_XN14, dono 2;
so par solo/selecao, fallback equivalente. R36S NPOSE 3222->3246
POSE_XN22_* PNG proprio nuscas. Clips proprios/vizinhos declarados. Ticks/caixas intactos, nada apagado, copia sem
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

# (pose, clip 3DS, clip R36S); proprios onde ha, vizinhos declarados (3DS entrar_volta/sair_prep no BLOQ_TROCA e voltas no IDLE; R36S sair_volta no VITORIA, GUARDA_SAIDA esgotou)
POSES = [
 ("n22_virar_defesa_prep", "CLIP_NUSCAS_BLOQ_TROCA_TICK_Q", "CLIP_VIRAR_GUARDA_NUSCAS"),
 ("n22_virar_defesa_volta", "CLIP_NUSCAS_BLOQ_TROCA_TICK_Q", "CLIP_VIRAR_GUARDA_NUSCAS"),
 ("n22_cair_prep", "CLIP_NUSCAS_QUEDA_PEND_TICK_Q", "CLIP_CAIR_AR_NUSCAS"),
 ("n22_cair_volta", "CLIP_NUSCAS_CAIR_CHAO_TICK_Q", "CLIP_CAIR_CHAO_NUSCAS"),
 ("n22_levantar_prep", "CLIP_NUSCAS_LEVANTAR_TICK_Q", "CLIP_LEVANTAR_NUSCAS"),
 ("n22_levantar_volta", "CLIP_NUSCAS_LEVANTAR_TICK_Q", "CLIP_LEVANTAR_NUSCAS"),
 ("n22_tonto_prep", "CLIP_NUSCAS_TONTO_TICK_Q", "CLIP_TONTO_NUSCAS"),
 ("n22_tonto_volta", "CLIP_NUSCAS_TONTO_TICK_Q", "CLIP_TONTO_NUSCAS"),
 ("n22_virar_agachado_prep", "CLIP_NUSCAS_VIRAR_AGACH_TICK_Q", "CLIP_VIRAR_AGACHADO_NUSCAS"),
 ("n22_virar_agachado_volta", "CLIP_NUSCAS_VIRAR_AGACH_TICK_Q", "CLIP_VIRAR_AGACHADO_NUSCAS"),
 ("n22_pouso_prep", "CLIP_NUSCAS_POUSO_TICK_Q", "CLIP_POUSO_NUSCAS"),
 ("n22_pouso_volta", "CLIP_NUSCAS_POUSO_TICK_Q", "CLIP_POUSO_NUSCAS"),
 ("n22_pouso_corrida_prep", "CLIP_NUSCAS_CORRER_TICK_Q", "CLIP_CORRER_NUSCAS"),
 ("n22_pouso_corrida_volta", "CLIP_NUSCAS_CORRER_TICK_Q", "CLIP_CORRER_NUSCAS"),
 ("n22_pouso_andar_prep", "CLIP_NUSCAS_ANDAR_TICK_Q", "CLIP_ANDAR_NUSCAS"),
 ("n22_pouso_andar_volta", "CLIP_NUSCAS_ANDAR_TICK_Q", "CLIP_ANDAR_NUSCAS"),
 ("n22_pouso_agachado_prep", "CLIP_NUSCAS_AGACHAR_TICK_Q", "CLIP_AGACHAR_DESCER_NUSCAS"),
 ("n22_pouso_agachado_volta", "CLIP_NUSCAS_AGACHAR_TICK_Q", "CLIP_AGACHAR_DESCER_NUSCAS"),
 ("n22_entrar_guarda_prep", "CLIP_NUSCAS_BLOQUEAR_TICK_Q", "CLIP_GUARDA_ENTRADA_PE_NUSCAS"),
 ("n22_entrar_guarda_volta", "CLIP_NUSCAS_BLOQ_TROCA_TICK_Q", "CLIP_GUARDA_ENTRADA_PE_NUSCAS"),
 ("n22_sair_guarda_passo_prep", "CLIP_NUSCAS_BLOQ_TROCA_TICK_Q", "CLIP_GUARDA_SAIDA_NUSCAS"),
 ("n22_sair_guarda_passo_volta", "CLIP_NUSCAS_IDLE_TICK_Q", "CLIP_VITORIA_NUSCAS"),
 ("n22_entrar_guarda_agachado_prep", "CLIP_NUSCAS_BLOQUEAR_AGACH_TICK_Q", "CLIP_GUARDA_ENTRADA_BAIXA_NUSCAS"),
 ("n22_entrar_guarda_agachado_volta", "CLIP_NUSCAS_IDLE_TICK_Q", "CLIP_GUARDA_ENTRADA_BAIXA_NUSCAS"),
]
FRAME0 = 3842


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
    if "TRIPLO22_NUSCAS_2026_12_29" in src and manifesto_p.exists():
        print("3ds: atlas extra nuscas14 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    enum = valores_enum(src)
    registros = []
    # 1) PNGs + .t3s + stub
    idle = Image.open(gfx / "nuscas_var43.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    molde = Image.new("RGBA", (128, 104), (0, 0, 0, 0))
    molde.putpixel((0, 103), (0, 0, 0, 255))
    linhas = ["--atlas -f rgba5551 -z auto"]
    for i, (pose, _c3, _cr) in enumerate(POSES):
        tela, fator = encaixar(MOB / "nuscas/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_nuscas14_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_nuscas14.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_nuscas14_t3x.h").write_text(
        "/* stub atlas extra_nuscas14 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_nuscas14_t3x[]={0};\n"
        "static const unsigned int extra_nuscas14_t3x_size=1;\n")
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
        novo = f"FR_XN14_{i:02d}"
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

    troca('#include "extra_batuta16_t3x.h" /* TRIPLO22_BATUTA_2026_12_29 */',
          '#include "extra_batuta16_t3x.h" /* TRIPLO22_BATUTA_2026_12_29 */\n'
          '#include "extra_nuscas14_t3x.h" /* TRIPLO22_NUSCAS_2026_12_29 */')
    defs = [f"#define FR_XN14_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XB16_23 3841",
          "#define FR_XB16_23 3841\n"
          "/* TRIPLO22_NUSCAS_2026_12_29 frames extra 3842-3865 (n22_* Nuscas) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.490.0"',
          '#define VERSAO_JOGO "0.491.0" /* TRIPLO22_NUSCAS_2026_12_29: '
          'atlas novo extra_nuscas14 (24 poses n22_* do Nuscas '
          'preparacao/volta de virar_defesa/cair/levantar/tonto/virar_agachado/pouso/pouso_corrida/pouso_andar/pouso_agachado/entrar_guarda/sair_guarda_passo/entrar_guarda_agachado, vizinhos declarados) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Nuscas 504->528; '
          'Jhonatan fora; local sem subir ainda, nao pronto */ /* 0.490.0')
    troca("if(frame<0)frame=0;if(frame>3841)frame=3841; /* TRIPLO22_BATUTA_2026_12_29 */",
          "if(frame<0)frame=0;if(frame>3865)frame=3865; /* TRIPLO22_NUSCAS_2026_12_29 */")
    m = re.search(r"static const short EXTRA_EQ\[3536\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 3560
    src = (src[:m.start()] + f"static const short EXTRA_EQ[3560]="
           f"{{{eq_total}}};" + src[m.end():])
    src, nch = re.subn(r"frame<3818\?0:1;", r"frame<3818?0:frame<3842?1:2;", src, count=1); assert nch == 1, "cadeia dono"
    src, nch = re.subn(r"frame<3818\?extraDarkness16:extraBatuta16;", r"frame<3818?extraDarkness16:frame<3842?extraBatuta16:extraNuscas14;", src, count=1); assert nch == 1, "cadeia atlas"
    src, nch = re.subn(r"frame<3818\?frame-3794:frame-3818;", r"frame<3818?frame-3794:frame<3842?frame-3818:frame-3842;", src, count=1); assert nch == 1, "cadeia indice"
    troca("static C2D_SpriteSheet extraBatuta16; /* TRIPLO22_BATUTA_2026_12_29 */",
          "static C2D_SpriteSheet extraBatuta16; /* TRIPLO22_BATUTA_2026_12_29 */\n"
          "static C2D_SpriteSheet extraNuscas14; /* TRIPLO22_NUSCAS_2026_12_29 */")
    troca(" /* TRIPLO22_BATUTA_2026_12_29: bt22_* do Batuta so residente */\n"
          " if(quer&&atlasResidente[1]&&!extraBatuta16)\n"
          "  extraBatuta16=carregarAtlas(extra_batuta16_t3x,\n"
          "   extra_batuta16_t3x_size);\n"
          " else if(!quer&&extraBatuta16){\n"
          "  C2D_SpriteSheetFree(extraBatuta16);extraBatuta16=NULL;}",
          " /* TRIPLO22_BATUTA_2026_12_29: bt22_* do Batuta so residente */\n"
          " if(quer&&atlasResidente[1]&&!extraBatuta16)\n"
          "  extraBatuta16=carregarAtlas(extra_batuta16_t3x,\n"
          "   extra_batuta16_t3x_size);\n"
          " else if(!quer&&extraBatuta16){\n"
          "  C2D_SpriteSheetFree(extraBatuta16);extraBatuta16=NULL;}\n"
          " /* TRIPLO22_NUSCAS_2026_12_29: n22_* do Nuscas so residente */\n"
          " if(quer&&atlasResidente[2]&&!extraNuscas14)\n"
          "  extraNuscas14=carregarAtlas(extra_nuscas14_t3x,\n"
          "   extra_nuscas14_t3x_size);\n"
          " else if(!quer&&extraNuscas14){\n"
          "  C2D_SpriteSheetFree(extraNuscas14);extraNuscas14=NULL;}")
    # corrigido no caminho: triplo22 Batuta nao ganhou livre quem==1
    troca(" if(quem==0&&extraDarkness16){C2D_SpriteSheetFree(extraDarkness16);extraDarkness16=NULL;} /* TRIPLO22_DARKNESS_2026_12_29 */",
          " if(quem==0&&extraDarkness16){C2D_SpriteSheetFree(extraDarkness16);extraDarkness16=NULL;} /* TRIPLO22_DARKNESS_2026_12_29 */\n"
          " if(quem==1&&extraBatuta16){C2D_SpriteSheetFree(extraBatuta16);extraBatuta16=NULL;} /* TRIPLO22_BATUTA_2026_12_29 */\n"
          " if(quem==2&&extraNuscas14){C2D_SpriteSheetFree(extraNuscas14);extraNuscas14=NULL;} /* TRIPLO22_NUSCAS_2026_12_29 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>3841)return; /* TRIPLO22_BATUTA_2026_12_29 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>3865)return; /* TRIPLO22_NUSCAS_2026_12_29 */")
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
    print(f"3ds: 24 poses extra nuscas14, gfx.zip {len(entradas)} "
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
    if "TRIPLO22_NUSCAS_2026_12_29" in src and manifesto_p.exists():
        print("r36s: POSE_XN22 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/nuscas/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 3222, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[3151\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 3151, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 3222 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 3222, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XN22_" + pose[4:].upper()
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
                          "pose_idx": 3222 + i, "arquivo": arq,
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

    troca("#define NPOSE 3222 /* TRIPLO22_BATUTA_2026_12_29: +24 poses bt22_* do Batuta */",
          "#define NPOSE 3246 /* TRIPLO22_NUSCAS_2026_12_29: "
          "+24 poses n22_* do Nuscas */")
    troca("POSE_XB22_ENTRAR_GUARDA_AGACHADO_VOLTA };",
          "POSE_XB22_ENTRAR_GUARDA_AGACHADO_VOLTA, /* TRIPLO22_NUSCAS_2026_12_29 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_bt22_entrar_guarda_agachado_volta"\n};',
          '"extra_bt22_entrar_guarda_agachado_volta",'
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
    troca("static const int BASE_B[3151]={",
          "static const int BASE_B[3175]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<3222?BASE_B[pose-71]:pose; /* TRIPLO22_BATUTA_2026_12_29 */",
          "return pose>=71&&pose<3246?BASE_B[pose-71]:pose; /* TRIPLO22_NUSCAS_2026_12_29 */")
    troca("    case POSE_XB22_ENTRAR_GUARDA_AGACHADO_VOLTA: return !(ch==1);",
          "    case POSE_XB22_ENTRAR_GUARDA_AGACHADO_VOLTA: return !(ch==1);\n"
          "    /* TRIPLO22_NUSCAS_2026_12_29: POSE_XN22_* so no Nuscas */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==2||ch==9);")
    src = src.replace("#define TEX_MAX 3689 /* TRIPLO22_BATUTA_2026_12_29: pior par 3222+467=3689 */",
                      "#define TEX_MAX 3713 /* TRIPLO22_NUSCAS_2026_12_29: pior par 3246+467=3713 */ /* TRIPLO22_BATUTA_2026_12_29: pior par 3222+467=3689 */",1)
    src = src.replace("TEX_MAX!=3689", "TEX_MAX!=3713")
    src = src.replace("texTotal!=3689", "texTotal!=3713")
    src = src.replace("NPOSE+467!=3689", "NPOSE+467!=3713")
    src = src.replace("NCHAR*NPOSE!=35442", "NCHAR*NPOSE!=35706")
    src = src.replace("NPOSE!=3222", "NPOSE!=3246")
    src = src.replace("conta[0]!=3222", "conta[0]!=3246")
    src = src.replace("3222+467>TEX_MAX", "3246+467>TEX_MAX")
    src = src.replace("proprias+golpes+3151!=NPOSE", "proprias+golpes+3175!=NPOSE")
    src = src.replace('"2.378.0"', '"2.379.0"')
    src = src.replace("ultima!=3221", "ultima!=3245")
    # corrigidos no caminho: cache enche teto (2934->2958) e pino
    # do teste clips-nuscas-5 comparando pose crua do quadro trocado
    src = src.replace("for(p2=2934;p2<NPOSE;p2++) /* TRIPLO22_DARKNESS_2026_12_29: cache enche teto 3641 */",
                      "for(p2=2958;p2<NPOSE;p2++) /* TRIPLO22_NUSCAS_2026_12_29: cache enche teto 3713 */")
    src = src.replace("CLIP_GUARDA_ENTRADA_PE_NUSCAS[2].pose) ok=0;",
                      "poseBaseB(CLIP_GUARDA_ENTRADA_PE_NUSCAS[2].pose)) ok=0; /* TRIPLO22_NUSCAS_2026_12_29: quadro virou POSE_XN22, compara a base */")
    troca('#define VERSAO "2.379.0"',
          '#define VERSAO "2.379.0" /* TRIPLO22_NUSCAS_2026_12_29: '
          '24 poses n22_* do Nuscas viram POSE_XN22_* '
          'com PNG proprio nuscas, token trocado em clip proprio/vizinho '
          '(declarados), Nuscas 504->528, '
          'ticks/caixas intactos; Jhonatan fora; local '
          'sem subir ainda, nao pronto */')
    src = src.replace("if(conta[0]!=443) ok=0; /* espelho Nuscas: 443 (179+24 n11+24 n12+24 n13+24 n14+24 n15+24 n16+24 n17+24 n18+24 n19+24 n20+24 n21) TRIPLO21_NUSCAS_2026_12_29 */","if(conta[0]!=467) ok=0; /* espelho Nuscas: 467 (179+24 n11+24 n12+24 n13+24 n14+24 n15+24 n16+24 n17+24 n18+24 n19+24 n20+24 n21+24 n22) TRIPLO22_NUSCAS_2026_12_29 */")
    main_p.write_text(src)
    man = {"data": "2026-12-29", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses POSE_XN22 do Nuscas")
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
