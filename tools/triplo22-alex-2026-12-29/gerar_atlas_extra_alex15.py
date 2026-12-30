"""Atlas extra alex15 -- triplo22 Alex 2026-12-29 (local, sem subir).
24 a22_* em extra_alex15 rgba5551 frames 3866-3889 FR_XA15, dono 5;
so par solo/selecao, fallback equivalente. R36S NPOSE 3246->3270
POSE_XA22_* PNG proprio alex. Clips proprios/vizinhos declarados. Ticks/caixas intactos, nada apagado, copia sem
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

# (pose, clip 3DS, clip R36S); proprios onde ha, vizinhos declarados (3DS entrar_volta/sair_prep no BLOQ_TROCA e voltas no IDLE; R36S sair_volta no VITORIA se GUARDA_SAIDA esgotou)
POSES = [
 ("a22_virar_defesa_prep", "CLIP_ALEX_BLOQ_TROCA_TICK_Q", "CLIP_VIRAR_GUARDA_ALEX"),
 ("a22_virar_defesa_volta", "CLIP_ALEX_BLOQ_TROCA_TICK_Q", "CLIP_VIRAR_GUARDA_ALEX"),
 ("a22_cair_prep", "CLIP_ALEX_QUEDA_PEND_TICK_Q", "CLIP_CAIR_AR_ALEX"),
 ("a22_cair_volta", "CLIP_ALEX_CAIR_CHAO_TICK_Q", "CLIP_CAIR_CHAO_ALEX"),
 ("a22_levantar_prep", "CLIP_ALEX_LEVANTAR_TICK_Q", "CLIP_LEVANTAR_ALEX"),
 ("a22_levantar_volta", "CLIP_ALEX_LEVANTAR_TICK_Q", "CLIP_LEVANTAR_ALEX"),
 ("a22_tonto_prep", "CLIP_ALEX_TONTO_TICK_Q", "CLIP_TONTO_ALEX"),
 ("a22_tonto_volta", "CLIP_ALEX_TONTO_TICK_Q", "CLIP_TONTO_ALEX"),
 ("a22_virar_agachado_prep", "CLIP_ALEX_VIRAR_AGACH_TICK_Q", "CLIP_VIRAR_AGACHADO_ALEX"),
 ("a22_virar_agachado_volta", "CLIP_ALEX_VIRAR_AGACH_TICK_Q", "CLIP_VIRAR_AGACHADO_ALEX"),
 ("a22_pouso_prep", "CLIP_ALEX_POUSO_TICK_Q", "CLIP_POUSO_ALEX"),
 ("a22_pouso_volta", "CLIP_ALEX_ANDAR_TICK_Q", "CLIP_POUSO_ALEX"),
 ("a22_pouso_corrida_prep", "CLIP_ALEX_CORRER_TICK_Q", "CLIP_CORRER_ALEX"),
 ("a22_pouso_corrida_volta", "CLIP_ALEX_CORRER_TICK_Q", "CLIP_CORRER_ALEX"),
 ("a22_pouso_andar_prep", "CLIP_ALEX_ANDAR_TICK_Q", "CLIP_ANDAR_ALEX"),
 ("a22_pouso_andar_volta", "CLIP_ALEX_ANDAR_TICK_Q", "CLIP_ANDAR_ALEX"),
 ("a22_pouso_agachado_prep", "CLIP_ALEX_AGACHAR_TICK_Q", "CLIP_AGACHAR_DESCER_ALEX"),
 ("a22_pouso_agachado_volta", "CLIP_ALEX_AGACHAR_TICK_Q", "CLIP_AGACHAR_DESCER_ALEX"),
 ("a22_entrar_guarda_prep", "CLIP_ALEX_BLOQUEAR_TICK_Q", "CLIP_GUARDA_ENTRADA_PE_ALEX"),
 ("a22_entrar_guarda_volta", "CLIP_ALEX_BLOQ_TROCA_TICK_Q", "CLIP_GUARDA_ENTRADA_PE_ALEX"),
 ("a22_sair_guarda_passo_prep", "CLIP_ALEX_BLOQ_TROCA_TICK_Q", "CLIP_GUARDA_SAIDA_ALEX"),
 ("a22_sair_guarda_passo_volta", "CLIP_ALEX_IDLE_TICK_Q", "CLIP_VITORIA_ALEX"),
 ("a22_entrar_guarda_agachado_prep", "CLIP_ALEX_BLOQUEAR_AGACH_TICK_Q", "CLIP_GUARDA_ENTRADA_BAIXA_ALEX"),
 ("a22_entrar_guarda_agachado_volta", "CLIP_ALEX_IDLE_TICK_Q", "CLIP_GUARDA_ENTRADA_BAIXA_ALEX"),
]
FRAME0 = 3866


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
    if "TRIPLO22_ALEX_2026_12_29" in src and manifesto_p.exists():
        print("3ds: atlas extra alex15 ja aplicado (idempotente)")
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
        tela, fator = encaixar(MOB / "alex/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_alex15_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_alex15.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_alex15_t3x.h").write_text(
        "/* stub atlas extra_alex15 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_alex15_t3x[]={0};\n"
        "static const unsigned int extra_alex15_t3x_size=1;\n")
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
        novo = f"FR_XA15_{i:02d}"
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

    troca('#include "extra_nuscas14_t3x.h" /* TRIPLO22_NUSCAS_2026_12_29 */',
          '#include "extra_nuscas14_t3x.h" /* TRIPLO22_NUSCAS_2026_12_29 */\n'
          '#include "extra_alex15_t3x.h" /* TRIPLO22_ALEX_2026_12_29 */')
    defs = [f"#define FR_XA15_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XN14_23 3865",
          "#define FR_XN14_23 3865\n"
          "/* TRIPLO22_ALEX_2026_12_29 frames extra 3866-3889 (a22_* Alex) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.491.0"',
          '#define VERSAO_JOGO "0.492.0" /* TRIPLO22_ALEX_2026_12_29: '
          'atlas novo extra_alex15 (24 poses a22_* do Alex '
          'preparacao/volta de virar_defesa/cair/levantar/tonto/virar_agachado/pouso/pouso_corrida/pouso_andar/pouso_agachado/entrar_guarda/sair_guarda_passo/entrar_guarda_agachado, vizinhos declarados) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Alex 504->528; '
          'Jhonatan fora; local sem subir ainda, nao pronto */ /* 0.491.0')
    troca("if(frame<0)frame=0;if(frame>3865)frame=3865; /* TRIPLO22_NUSCAS_2026_12_29 */",
          "if(frame<0)frame=0;if(frame>3889)frame=3889; /* TRIPLO22_ALEX_2026_12_29 */")
    m = re.search(r"static const short EXTRA_EQ\[3560\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 3584
    src = (src[:m.start()] + f"static const short EXTRA_EQ[3584]="
           f"{{{eq_total}}};" + src[m.end():])
    src, nch = re.subn(r"frame<3842\?1:2;", r"frame<3842?1:frame<3866?2:5;", src, count=1); assert nch == 1, "cadeia dono"
    src, nch = re.subn(r"frame<3842\?extraBatuta16:extraNuscas14;", r"frame<3842?extraBatuta16:frame<3866?extraNuscas14:extraAlex15;", src, count=1); assert nch == 1, "cadeia atlas"
    src, nch = re.subn(r"frame<3842\?frame-3818:frame-3842;", r"frame<3842?frame-3818:frame<3866?frame-3842:frame-3866;", src, count=1); assert nch == 1, "cadeia indice"
    troca("static C2D_SpriteSheet extraNuscas14; /* TRIPLO22_NUSCAS_2026_12_29 */",
          "static C2D_SpriteSheet extraNuscas14; /* TRIPLO22_NUSCAS_2026_12_29 */\n"
          "static C2D_SpriteSheet extraAlex15; /* TRIPLO22_ALEX_2026_12_29 */")
    troca(" /* TRIPLO22_NUSCAS_2026_12_29: n22_* do Nuscas so residente */\n"
          " if(quer&&atlasResidente[2]&&!extraNuscas14)\n"
          "  extraNuscas14=carregarAtlas(extra_nuscas14_t3x,\n"
          "   extra_nuscas14_t3x_size);\n"
          " else if(!quer&&extraNuscas14){\n"
          "  C2D_SpriteSheetFree(extraNuscas14);extraNuscas14=NULL;}",
          " /* TRIPLO22_NUSCAS_2026_12_29: n22_* do Nuscas so residente */\n"
          " if(quer&&atlasResidente[2]&&!extraNuscas14)\n"
          "  extraNuscas14=carregarAtlas(extra_nuscas14_t3x,\n"
          "   extra_nuscas14_t3x_size);\n"
          " else if(!quer&&extraNuscas14){\n"
          "  C2D_SpriteSheetFree(extraNuscas14);extraNuscas14=NULL;}\n"
          " /* TRIPLO22_ALEX_2026_12_29: a22_* do Alex so residente */\n"
          " if(quer&&atlasResidente[5]&&!extraAlex15)\n"
          "  extraAlex15=carregarAtlas(extra_alex15_t3x,\n"
          "   extra_alex15_t3x_size);\n"
          " else if(!quer&&extraAlex15){\n"
          "  C2D_SpriteSheetFree(extraAlex15);extraAlex15=NULL;}")
    troca(" if(quem==2&&extraNuscas14){C2D_SpriteSheetFree(extraNuscas14);extraNuscas14=NULL;} /* TRIPLO22_NUSCAS_2026_12_29 */",
          " if(quem==2&&extraNuscas14){C2D_SpriteSheetFree(extraNuscas14);extraNuscas14=NULL;} /* TRIPLO22_NUSCAS_2026_12_29 */\n"
          " if(quem==5&&extraAlex15){C2D_SpriteSheetFree(extraAlex15);extraAlex15=NULL;} /* TRIPLO22_ALEX_2026_12_29 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>3865)return; /* TRIPLO22_NUSCAS_2026_12_29 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>3889)return; /* TRIPLO22_ALEX_2026_12_29 */")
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
    print(f"3ds: 24 poses extra alex15, gfx.zip {len(entradas)} "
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
    if "TRIPLO22_ALEX_2026_12_29" in src and manifesto_p.exists():
        print("r36s: POSE_XA22 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/alex/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 3246, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[3175\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 3175, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 3246 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 3246, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XA22_" + pose[4:].upper()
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
        tela, fator = encaixar(MOB / "alex/skin1" / f"{pose}.png",
                               molde, frac_ref)
        if tela.size != (bw, bh):
            tela = tela.resize((bw, bh), Image.LANCZOS)
        arq = "extra_" + pose + ".png"
        tela.save(destino / arq, optimize=True)
        registros.append({"pose": pose, "token": token,
                          "pose_idx": 3246 + i, "arquivo": arq,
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

    troca("#define NPOSE 3246 /* TRIPLO22_NUSCAS_2026_12_29: +24 poses n22_* do Nuscas */",
          "#define NPOSE 3270 /* TRIPLO22_ALEX_2026_12_29: "
          "+24 poses a22_* do Alex */")
    troca("POSE_XN22_ENTRAR_GUARDA_AGACHADO_VOLTA };",
          "POSE_XN22_ENTRAR_GUARDA_AGACHADO_VOLTA, /* TRIPLO22_ALEX_2026_12_29 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_n22_entrar_guarda_agachado_volta"\n};',
          '"extra_n22_entrar_guarda_agachado_volta",'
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
    troca("static const int BASE_B[3175]={",
          "static const int BASE_B[3199]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<3246?BASE_B[pose-71]:pose; /* TRIPLO22_NUSCAS_2026_12_29 */",
          "return pose>=71&&pose<3270?BASE_B[pose-71]:pose; /* TRIPLO22_ALEX_2026_12_29 */")
    troca("    case POSE_XN22_ENTRAR_GUARDA_AGACHADO_VOLTA: return !(ch==2||ch==9);",
          "    case POSE_XN22_ENTRAR_GUARDA_AGACHADO_VOLTA: return !(ch==2||ch==9);\n"
          "    /* TRIPLO22_ALEX_2026_12_29: POSE_XA22_* so no Alex */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==5||ch==9);")
    src = src.replace("#define TEX_MAX 3713 /* TRIPLO22_NUSCAS_2026_12_29: pior par 3246+467=3713 */",
                      "#define TEX_MAX 3737 /* TRIPLO22_ALEX_2026_12_29: pior par 3270+467=3737 */ /* TRIPLO22_NUSCAS_2026_12_29: pior par 3246+467=3713 */",1)
    src = src.replace("TEX_MAX!=3713", "TEX_MAX!=3737")
    src = src.replace("texTotal!=3713", "texTotal!=3737")
    src = src.replace("NPOSE+467!=3713", "NPOSE+467!=3737")
    src = src.replace("NCHAR*NPOSE!=35706", "NCHAR*NPOSE!=35970")
    src = src.replace("NPOSE!=3246", "NPOSE!=3270")
    src = src.replace("conta[0]!=3246", "conta[0]!=3270")
    src = src.replace("3246+467>TEX_MAX", "3270+467>TEX_MAX")
    src = src.replace("proprias+golpes+3175!=NPOSE", "proprias+golpes+3199!=NPOSE")
    src = src.replace('"2.379.0"', '"2.380.0"')
    src = src.replace("ultima!=3245", "ultima!=3269")
    # corrigido no caminho: cache enche teto (2958->2982) e
    # espelho Alex conta[1] 443->467
    src = src.replace("for(p2=2958;p2<NPOSE;p2++) /* TRIPLO22_NUSCAS_2026_12_29: cache enche teto 3713 */",
                      "for(p2=2982;p2<NPOSE;p2++) /* TRIPLO22_ALEX_2026_12_29: cache enche teto 3737 */")
    src = src.replace("if(conta[0]!=3270||conta[1]!=443||ultima!=3269) ok=0; /* Alex 179+24 a11+24 a12+24 a13+24 a14+24 a15+24 a16+24 a17+24 a18+24 a19+24 a20+24 a21 TRIPLO21_ALEX_2026_12_29 */",
                      "if(conta[0]!=3270||conta[1]!=467||ultima!=3269) ok=0; /* Alex 179+24 a11+24 a12+24 a13+24 a14+24 a15+24 a16+24 a17+24 a18+24 a19+24 a20+24 a21+24 a22 TRIPLO22_ALEX_2026_12_29 */")
    src = src.replace("CLIP_GUARDA_ENTRADA_PE_ALEX[2].pose) ok=0;",
                      "poseBaseB(CLIP_GUARDA_ENTRADA_PE_ALEX[2].pose)) ok=0; /* TRIPLO22_ALEX_2026_12_29: quadro virou POSE_XA22, compara a base */")
    troca('#define VERSAO "2.380.0"',
          '#define VERSAO "2.380.0" /* TRIPLO22_ALEX_2026_12_29: '
          '24 poses a22_* do Alex viram POSE_XA22_* '
          'com PNG proprio alex, token trocado em clip proprio/vizinho '
          '(declarados), Alex 504->528, '
          'ticks/caixas intactos; Jhonatan fora; local '
          'sem subir ainda, nao pronto */')
    main_p.write_text(src)
    man = {"data": "2026-12-29", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses POSE_XA22 do Alex")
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
