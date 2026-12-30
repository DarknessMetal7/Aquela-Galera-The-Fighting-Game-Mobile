"""Atlas extra alex18 -- triplo25 Alex 2026-12-29 (local, sem subir).
24 a25_* em extra_alex18 rgba5551 frames 4658-4681 FR_XA18, dono 5;
so par solo/selecao, fallback equivalente. R36S NPOSE 4038->4062
POSE_XA25_* PNG proprio alex, espelho 515->539. Clips proprios/vizinhos declarados (soco_preciso/soco_baixo no SOCO, soco_aereo no PULAR/SOCO, chute_baixo/rasteira/avanco no CHUTE/CHUTE_BAIXO, cair no CAIR_KO/CAIR_AR, pouso no PULAR/POUSO (POUSO esgotou), soco no IDLE (SOCO esgotou), avanco no DASH_FRENTE (AVANCO esgotou), rasteira no AGACHAR, guardas agachadas no BLOQUEAR_AGACH/GUARDA). Ticks/caixas intactos, nada apagado, copia sem
duplicar. 81%/19%, Jhonatan fora."""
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

# (pose, clip 3DS, clip R36S); proprios Alex, vizinhos declarados no docstring
POSES = [
 ("a25_soco_preciso_saida", "CLIP_ALEX_IDLE_TICK_Q", "CLIP_SOCO_ALEX"), # SOCO esgotou 3DS, vizinho IDLE declarado
 ("a25_soco_baixo_prep", "CLIP_ALEX_IDLE_TICK_Q", "CLIP_SOCO_BAIXO_ALEX"), # SOCO esgotou 3DS, vizinho IDLE declarado
 ("a25_soco_aereo_subida", "CLIP_ALEX_PULAR_TICK_Q", "CLIP_SOCO_ALEX"),
 ("a25_chute_baixo_meio", "CLIP_ALEX_CHUTE_TICK_Q", "CLIP_CHUTE_BAIXO_ALEX"),
 ("a25_chute_baixo_saida", "CLIP_ALEX_CHUTE_TICK_Q", "CLIP_CHUTE_BAIXO_ALEX"),
 ("a25_rasteira_saida", "CLIP_ALEX_AGACHAR_TICK_Q", "CLIP_CHUTE_BAIXO_ALEX"), # CHUTE so 2 livres 3DS, vizinho AGACHAR declarado
 ("a25_avanco_baixo_forte_inicio", "CLIP_ALEX_DASH_FRENTE_TICK_Q", "CLIP_CHUTE_BAIXO_ALEX"), # AVANCO esgotou 3DS, vizinho DASH_FRENTE declarado
 ("a25_avanco_baixo_forte_meio", "CLIP_ALEX_DASH_FRENTE_TICK_Q", "CLIP_CHUTE_BAIXO_ALEX"), # AVANCO esgotou 3DS, vizinho DASH_FRENTE declarado
 ("a25_avanco_baixo_forte_saida", "CLIP_ALEX_DASH_FRENTE_TICK_Q", "CLIP_CHUTE_BAIXO_ALEX"), # AVANCO esgotou 3DS, vizinho DASH_FRENTE declarado
 ("a25_corte_costas_inicio", "CLIP_ALEX_COSTAS_TICK_Q", "CLIP_COSTAS_ALEX"),
 ("a25_apanhar_meio", "CLIP_ALEX_APANHAR_TICK_Q", "CLIP_APANHAR_ALEX"),
 ("a25_tonto_inicio", "CLIP_ALEX_TONTO_TICK_Q", "CLIP_TONTO_ALEX"),
 ("a25_tonto_balanco", "CLIP_ALEX_TONTO_TICK_Q", "CLIP_TONTO_ALEX"),
 ("a25_tonto_recupera", "CLIP_ALEX_TONTO_TICK_Q", "CLIP_TONTO_ALEX"),
 ("a25_cair_meio", "CLIP_ALEX_CAIR_KO_TICK_Q", "CLIP_CAIR_AR_ALEX"),
 ("a25_rec_aerea_saida", "CLIP_ALEX_REC_AEREA_TICK_Q", "CLIP_REC_AEREA_ALEX"),
 ("a25_virar_agachado_saida", "CLIP_ALEX_VIRAR_AGACH_TICK_Q", "CLIP_VIRAR_AGACHADO_ALEX"),
 ("a25_pouso_andar_meio", "CLIP_ALEX_PULAR_TICK_Q", "CLIP_POUSO_ALEX"), # POUSO esgotou 3DS, vizinho PULAR declarado
 ("a25_pouso_agachado_saida", "CLIP_ALEX_PULAR_TICK_Q", "CLIP_POUSO_ALEX"), # POUSO esgotou 3DS, vizinho PULAR declarado
 ("a25_entrar_guarda_agachado_meio", "CLIP_ALEX_BLOQUEAR_AGACH_TICK_Q", "CLIP_GUARDA_ENTRADA_BAIXA_ALEX"),
 ("a25_sair_guarda_agachado_meio", "CLIP_ALEX_BLOQUEAR_AGACH_TICK_Q", "CLIP_GUARDA_SEG_BAIXA_ALEX"), # GUARDA_SAIDA esgotou R36S, vizinho GUARDA_SEG_BAIXA declarado
 ("a25_corrida_inicio_saida", "CLIP_ALEX_CORRER_TICK_Q", "CLIP_CORRER_ALEX"),
 ("a25_andar_tras_meio", "CLIP_ALEX_ANDAR_TICK_Q", "CLIP_ANDAR_ALEX"),
 ("a25_impacto_guarda_agachado_meio", "CLIP_ALEX_BLOQUEAR_AGACH_TICK_Q", "CLIP_BLOQUEAR_BAIXO_ALEX"),
]
FRAME0 = 4658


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
    if "TRIPLO25_ALEX_2026_12_29" in src and manifesto_p.exists():
        print("3ds: atlas extra alex18 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    enum = valores_enum(src)
    registros = []
    # 1) PNGs + .t3s + stub
    idle = Image.open(gfx / "alex_var43.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    molde = Image.new("RGBA", (128, 104), (0, 0, 0, 0))
    molde.putpixel((0, 103), (0, 0, 0, 255))
    linhas = ["--atlas -f rgba5551 -z auto"]
    for i, (pose, _c3, _cr) in enumerate(POSES):
        tela, fator = encaixar(MOB / "alex/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_alex18_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_alex18.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_alex18_t3x.h").write_text(
        "/* stub atlas extra_nuscas17 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_alex18_t3x[]={0};\n"
        "static const unsigned int extra_alex18_t3x_size=1;\n")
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
        novo = f"FR_XA18_{i:02d}"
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

    troca('#include "extra_nuscas17_t3x.h" /* TRIPLO25_NUSCAS_2026_12_29 */',
          '#include "extra_nuscas17_t3x.h" /* TRIPLO25_NUSCAS_2026_12_29 */\n'
          '#include "extra_alex18_t3x.h" /* TRIPLO25_ALEX_2026_12_29 */')
    defs = [f"#define FR_XA18_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XN17_23 4657",
          "#define FR_XN17_23 4657\n"
          "/* TRIPLO25_ALEX_2026_12_29 frames extra 4658-4681 (a25_* Alex) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.524.0"',
          '#define VERSAO_JOGO "0.525.0" /* TRIPLO25_ALEX_2026_12_29: '
          'atlas novo extra_alex18 (24 poses a25_* do Alex '
          'inicio/meio/saida de soco_preciso/soco_baixo/soco_aereo/chute_baixo/rasteira/avanco_baixo_forte/corte_costas/apanhar/tonto/cair/rec_aerea/virar_agachado/pouso/guardas_agachadas/corrida_inicio/andar_tras/impacto_guarda_agachado, vizinhos declarados onde clip proprio nao existe) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Alex 576->600 blend 25->1; '
          'Jhonatan fora; local sem subir ainda, nao pronto */ /* 0.524.0')
    troca("if(frame<0)frame=0;if(frame>4657)frame=4657; /* TRIPLO25_NUSCAS_2026_12_29 */",
          "if(frame<0)frame=0;if(frame>4681)frame=4681; /* TRIPLO25_ALEX_2026_12_29 */")
    m = re.search(r"static const short EXTRA_EQ\[4352\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 4376
    src = (src[:m.start()] + f"static const short EXTRA_EQ[4376]="
           f"{{{eq_total}}};" + src[m.end():])
    src, nch = re.subn(r"frame<4562\?7:frame<4586\?11:frame<4610\?0:frame<4634\?1:2;", r"frame<4562?7:frame<4586?11:frame<4610?0:frame<4634?1:frame<4658?2:5;", src, count=1); assert nch == 1, "cadeia dono"
    src, nch = re.subn(r"frame<4562\?extraJao17:frame<4586\?extraPv16:frame<4610\?extraDarkness19:frame<4634\?extraBatuta19:extraNuscas17;", r"frame<4562?extraJao17:frame<4586?extraPv16:frame<4610?extraDarkness19:frame<4634?extraBatuta19:frame<4658?extraNuscas17:extraAlex18;", src, count=1); assert nch == 1, "cadeia atlas"
    src, nch = re.subn(r"frame<4562\?frame-4538:frame<4586\?frame-4562:frame<4610\?frame-4586:frame<4634\?frame-4610:frame-4634;", r"frame<4562?frame-4538:frame<4586?frame-4562:frame<4610?frame-4586:frame<4634?frame-4610:frame<4658?frame-4634:frame-4658;", src, count=1); assert nch == 1, "cadeia indice"
    troca("static C2D_SpriteSheet extraNuscas17; /* TRIPLO25_NUSCAS_2026_12_29 */",
          "static C2D_SpriteSheet extraNuscas17; /* TRIPLO25_NUSCAS_2026_12_29 */\n"
          "static C2D_SpriteSheet extraAlex18; /* TRIPLO25_ALEX_2026_12_29 */")
    troca(" /* TRIPLO25_NUSCAS_2026_12_29: n25_* do Nuscas so residente */\n"
          " if(quer&&atlasResidente[2]&&!extraNuscas17)\n"
          "  extraNuscas17=carregarAtlas(extra_nuscas17_t3x,\n"
          "   extra_nuscas17_t3x_size);\n"
          " else if(!quer&&extraNuscas17){\n"
          "  C2D_SpriteSheetFree(extraNuscas17);extraNuscas17=NULL;}",
          " /* TRIPLO25_NUSCAS_2026_12_29: n25_* do Nuscas so residente */\n"
          " if(quer&&atlasResidente[2]&&!extraNuscas17)\n"
          "  extraNuscas17=carregarAtlas(extra_nuscas17_t3x,\n"
          "   extra_nuscas17_t3x_size);\n"
          " else if(!quer&&extraNuscas17){\n"
          "  C2D_SpriteSheetFree(extraNuscas17);extraNuscas17=NULL;}\n"
          " /* TRIPLO25_ALEX_2026_12_29: a25_* do Alex so residente */\n"
          " if(quer&&atlasResidente[5]&&!extraAlex18)\n"
          "  extraAlex18=carregarAtlas(extra_alex18_t3x,\n"
          "   extra_alex18_t3x_size);\n"
          " else if(!quer&&extraAlex18){\n"
          "  C2D_SpriteSheetFree(extraAlex18);extraAlex18=NULL;}")
    troca(" if(quem==2&&extraNuscas17){C2D_SpriteSheetFree(extraNuscas17);extraNuscas17=NULL;} /* TRIPLO25_NUSCAS_2026_12_29 */",
          " if(quem==2&&extraNuscas17){C2D_SpriteSheetFree(extraNuscas17);extraNuscas17=NULL;} /* TRIPLO25_NUSCAS_2026_12_29 */\n"
          " if(quem==5&&extraAlex18){C2D_SpriteSheetFree(extraAlex18);extraAlex18=NULL;} /* TRIPLO25_ALEX_2026_12_29 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>4657)return; /* TRIPLO25_NUSCAS_2026_12_29 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>4681)return; /* TRIPLO25_ALEX_2026_12_29 */")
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
    print(f"3ds: 24 poses extra alex18, gfx.zip {len(entradas)} "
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
    if "TRIPLO25_ALEX_2026_12_29" in src and manifesto_p.exists():
        print("r36s: POSE_XA25 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/alex/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 4038, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[3967\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 3967, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 4038 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 4038, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XA25_" + pose[4:].upper()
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
                          "pose_idx": 4038 + i, "arquivo": arq,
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

    troca("#define NPOSE 4038 /* TRIPLO25_NUSCAS_2026_12_29: +24 poses n25_* do Nuscas */",
          "#define NPOSE 4062 /* TRIPLO25_ALEX_2026_12_29: "
          "+24 poses a25_* do Alex */")
    troca("POSE_XN25_DERROTA_SAIDA };",
          "POSE_XN25_DERROTA_SAIDA, /* TRIPLO25_ALEX_2026_12_29 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_n25_derrota_saida"\n};',
          '"extra_n25_derrota_saida",'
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
    troca("static const int BASE_B[3967]={",
          "static const int BASE_B[3991]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<4038?BASE_B[pose-71]:pose; /* TRIPLO25_NUSCAS_2026_12_29 */",
          "return pose>=71&&pose<4062?BASE_B[pose-71]:pose; /* TRIPLO25_ALEX_2026_12_29 */")
    troca("    case POSE_XN25_DERROTA_SAIDA: return !(ch==2||ch==9);",
          "    case POSE_XN25_DERROTA_SAIDA: return !(ch==2||ch==9);\n"
          "    /* TRIPLO25_ALEX_2026_12_29: POSE_XA25_* so no Alex */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==5||ch==9);")
    src = src.replace("#define TEX_MAX 4577 /* TRIPLO25_NUSCAS_2026_12_29: pior par 4038+539=4577 */",
                      "#define TEX_MAX 4601 /* TRIPLO25_ALEX_2026_12_29: pior par 4062+539=4601 */ /* TRIPLO25_NUSCAS_2026_12_29: pior par 4038+539=4577 */",1)
    src = src.replace("TEX_MAX!=4577", "TEX_MAX!=4601")
    src = src.replace("texTotal!=4577", "texTotal!=4601")
    src = src.replace("NPOSE+539!=4577", "NPOSE+539!=4601")
    src = src.replace("NPOSE+539!=TEX_MAX", "NPOSE+539!=TEX_MAX")
    src = src.replace("NCHAR*NPOSE!=44418", "NCHAR*NPOSE!=44682")
    src = src.replace("NPOSE!=4038", "NPOSE!=4062")
    src = src.replace("ultima!=4037 /* TRIPLO25_NUSCAS_2026_12_29 */", "ultima!=4061 /* TRIPLO25_ALEX_2026_12_29 */")
    src = src.replace("conta[0]!=4038", "conta[0]!=4062")
    src = src.replace("4038+539>TEX_MAX", "4062+539>TEX_MAX")
    src = src.replace("proprias+golpes+3967!=NPOSE", "proprias+golpes+3991!=NPOSE")
    src = src.replace("for(p2=3678;p2<NPOSE;p2++) /* TRIPLO25_NUSCAS_2026_12_29: cache enche teto 4577 */", "for(p2=3702;p2<NPOSE;p2++) /* TRIPLO25_ALEX_2026_12_29: cache enche teto 4601 */")
    src = src.replace('"2.412.0"', '"2.413.0"')
    # espelho Alex 515->539 (loop c2 ja esta em 539)
    src = src.replace("if(conta[0]!=4062||conta[1]!=515||ultima!=4061 /* TRIPLO25_ALEX_2026_12_29 */ /* TRIPLO24_PV_2026_12_29 */) ok=0; /* Alex 179+24 a11+24 a12+24 a13+24 a14+24 a15+24 a16+24 a17+24 a18+24 a19+24 a20+24 a21+24 a22+24 a23+24 a24 TRIPLO24_ALEX_2026_12_29 */",
                      "if(conta[0]!=4062||conta[1]!=539||ultima!=4061 /* TRIPLO25_ALEX_2026_12_29 */) ok=0; /* Alex 179+24 a11+24 a12+24 a13+24 a14+24 a15+24 a16+24 a17+24 a18+24 a19+24 a20+24 a21+24 a22+24 a23+24 a24+24 a25 TRIPLO25_ALEX_2026_12_29 */")
    troca('#define VERSAO "2.413.0"',
          '#define VERSAO "2.413.0" /* TRIPLO25_ALEX_2026_12_29: '
          '24 poses a25_* do Alex viram POSE_XA25_* '
          'com PNG proprio alex, token trocado em clip proprio/vizinho declarado, Alex 576->600 blend 25->1, espelho 515->539, '
          'ticks/caixas intactos; Jhonatan fora; local '
          'sem subir ainda, nao pronto */')
    main_p.write_text(src)
    man = {"data": "2026-12-29", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses POSE_XA25 do Alex")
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
