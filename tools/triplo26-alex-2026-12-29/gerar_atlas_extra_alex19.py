"""Atlas extra alex19 -- triplo26 Alex 2026-12-29 (local, sem subir).
24 a26_* em extra_alex19 rgba5551 frames 4874-4897 FR_XA19, dono 5;
so par solo/selecao, fallback equivalente. R36S NPOSE 4254->4278
POSE_XA26_* PNG proprio alex, so-Alex ch=5/9. Clips proprios/vizinhos
declarados no manifesto. Ticks/caixas intactos, nada apagado, copia sem
duplicar. 82%/18%, Jhonatan fora."""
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
 ("a26_entrada_prep", "CLIP_ALEX_ENTRADA_TICK_Q", "CLIP_ENTRADA_ALEX"),
 ("a26_entrada_volta", "CLIP_ALEX_ENTRADA_TICK_Q", "CLIP_ENTRADA_ALEX"),
 ("a26_taunt_prep", "CLIP_ALEX_TAUNT_TICK_Q", "CLIP_TAUNT_ALEX"),
 ("a26_taunt_volta", "CLIP_ALEX_TAUNT_TICK_Q", "CLIP_TAUNT_ALEX"),
 ("a26_max_prep", "CLIP_ALEX_MAX_TICK_Q", "CLIP_MAX_ALEX"),
 ("a26_max_volta", "CLIP_ALEX_MAX_TICK_Q", "CLIP_MAX_ALEX"),
 ("a26_andar_prep", "CLIP_ALEX_ANDAR_TICK_Q", "CLIP_ANDAR_ALEX"),
 ("a26_correr_prep", "CLIP_ALEX_CORRER_TICK_Q", "CLIP_CORRER_ALEX"),
 ("a26_pular_prep", "CLIP_ALEX_PULAR_TICK_Q", "CLIP_PULO_ALEX"),
 ("a26_apanhar_prep", "CLIP_ALEX_APANHAR_TICK_Q", "CLIP_APANHAR_ALEX"),
 ("a26_esquiva_prep", "CLIP_ALEX_ESQUIVA_TICK_Q", "CLIP_ESQUIVA_ALEX"),
 ("a26_vitoria_prep", "CLIP_ALEX_VITORIA_TICK_Q", "CLIP_VITORIA_ALEX"),
 ("a26_impacto_guarda_agachado_prep", "CLIP_ALEX_BLOQUEAR_AGACH_TICK_Q", "CLIP_BLOQUEAR_BAIXO_ALEX"),
 ("a26_soco_preciso_prep", "CLIP_ALEX_IDLE_TICK_Q", "CLIP_SOCO_ALEX"), # SOCO esgotou 3DS, vizinho IDLE declarado
 ("a26_chute_aereo_prep", "CLIP_ALEX_PULAR_TICK_Q", "CLIP_CHUTE_ALEX"), # CHUTE esgotou 3DS, vizinho PULAR declarado
 ("a26_empurrao_cd_prep", "CLIP_ALEX_IDLE_TICK_Q", "CLIP_CD_ALEX"), # BLOQ_TROCA esgotou 3DS, vizinho IDLE declarado
 ("a26_sumico_costas_prep", "CLIP_ALEX_SUMICO_TICK_Q", "CLIP_COSTAS_ALEX"),
 ("a26_avanco_rapido_prep", "CLIP_ALEX_DASH_FRENTE_TICK_Q", "CLIP_CORRER_ALEX"), # AVANCO esgotou 3DS vizinho DASH_FRENTE; DASH_FRENTE esgotou R36S vizinho CORRER declarados
 ("a26_sumico_curto_prep", "CLIP_ALEX_SUMICO_TICK_Q", "CLIP_COSTAS_ALEX"),
 ("a26_corte_costas_volta", "CLIP_ALEX_COSTAS_TICK_Q", "CLIP_COSTAS_ALEX"),
 ("a26_dash_frente_prep", "CLIP_ALEX_DASH_FRENTE_TICK_Q", "CLIP_CORRER_ALEX"), # DASH_FRENTE esgotou R36S, vizinho CORRER declarado
 ("a26_dash_tras_prep", "CLIP_ALEX_DASH_TRAS_TICK_Q", "CLIP_DASH_TRAS_ALEX"),
 ("a26_freada_prep", "CLIP_ALEX_SKID_TICK_Q", "CLIP_FREIO_ALEX"),
 ("a26_pre_pulo_prep", "CLIP_ALEX_PULAR_TICK_Q", "CLIP_PULO_ALEX"),
]
FRAME0 = 4874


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
    if "TRIPLO26_ALEX_2026_12_29" in src and manifesto_p.exists():
        print("3ds: atlas extra alex19 ja aplicado (idempotente)")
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
        arq = f"extra_alex19_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_alex19.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_alex19_t3x.h").write_text(
        "/* stub atlas extra_alex19 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_alex19_t3x[]={0};\n"
        "static const unsigned int extra_alex19_t3x_size=1;\n")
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
        novo = f"FR_XA19_{i:02d}"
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

    troca('#include "extra_nuscas18_t3x.h" /* TRIPLO26_NUSCAS_2026_12_29 */',
          '#include "extra_nuscas18_t3x.h" /* TRIPLO26_NUSCAS_2026_12_29 */\n'
          '#include "extra_alex19_t3x.h" /* TRIPLO26_ALEX_2026_12_29 */')
    defs = [f"#define FR_XA19_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XN18_23 4873",
          "#define FR_XN18_23 4873\n"
          "/* TRIPLO26_ALEX_2026_12_29 frames extra 4874-4897 (a26_* Alex) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.533.0"',
          '#define VERSAO_JOGO "0.534.0" /* TRIPLO26_ALEX_2026_12_29: '
          'atlas novo extra_alex19 (24 poses a26_* do Alex '
          'prep/volta de entrada/taunt/max/andar/correr/pular/apanhar/esquiva/vitoria/impacto_guarda_agachado/soco_preciso/chute_aereo/empurrao_cd/sumico_costas/avanco_rapido/sumico_curto/corte_costas/dash_frente/dash_tras/freada/pre_pulo, clips proprios/vizinhos declarados no manifesto) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Alex 600->624 blend 1->0; '
          'Jhonatan fora; local sem subir ainda, nao pronto */ /* 0.533.0')
    troca("if(frame<0)frame=0;if(frame>4873)frame=4873; /* TRIPLO26_NUSCAS_2026_12_29 */",
          "if(frame<0)frame=0;if(frame>4897)frame=4897; /* TRIPLO26_ALEX_2026_12_29 */")
    m = re.search(r"static const short EXTRA_EQ\[4568\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 4592
    src = (src[:m.start()] + f"static const short EXTRA_EQ[4592]="
           f"{{{eq_total}}};" + src[m.end():])
    src, nch = re.subn(r"frame<4850\?11:2;", r"frame<4850?11:frame<4874?2:5;", src, count=1); assert nch == 1, "cadeia dono"
    src, nch = re.subn(r"frame<4850\?extraPv17:extraNuscas18;", r"frame<4850?extraPv17:frame<4874?extraNuscas18:extraAlex19;", src, count=1); assert nch == 1, "cadeia atlas"
    src, nch = re.subn(r"frame<4850\?frame-4826:frame-4850;", r"frame<4850?frame-4826:frame<4874?frame-4850:frame-4874;", src, count=1); assert nch == 1, "cadeia indice"
    troca("static C2D_SpriteSheet extraPv17; /* TRIPLO25_PV_2026_12_29 */",
          "static C2D_SpriteSheet extraPv17; /* TRIPLO25_PV_2026_12_29 */\n"
          "static C2D_SpriteSheet extraAlex19; /* TRIPLO26_ALEX_2026_12_29 */")
    troca(" /* TRIPLO25_PV_2026_12_29: pv25_* do PV so residente */\n"
          " if(quer&&atlasResidente[11]&&!extraPv17)\n"
          "  extraPv17=carregarAtlas(extra_pv17_t3x,\n"
          "   extra_pv17_t3x_size);\n"
          " else if(!quer&&extraPv17){\n"
          "  C2D_SpriteSheetFree(extraPv17);extraPv17=NULL;}",
          " /* TRIPLO25_PV_2026_12_29: pv25_* do PV so residente */\n"
          " if(quer&&atlasResidente[11]&&!extraPv17)\n"
          "  extraPv17=carregarAtlas(extra_pv17_t3x,\n"
          "   extra_pv17_t3x_size);\n"
          " else if(!quer&&extraPv17){\n"
          "  C2D_SpriteSheetFree(extraPv17);extraPv17=NULL;}\n"
          " /* TRIPLO26_ALEX_2026_12_29: a26_* do Alex so residente */\n"
          " if(quer&&atlasResidente[5]&&!extraAlex19)\n"
          "  extraAlex19=carregarAtlas(extra_alex19_t3x,\n"
          "   extra_alex19_t3x_size);\n"
          " else if(!quer&&extraAlex19){\n"
          "  C2D_SpriteSheetFree(extraAlex19);extraAlex19=NULL;}")
    troca(" if(quem==11&&extraPv17){C2D_SpriteSheetFree(extraPv17);extraPv17=NULL;} /* TRIPLO25_PV_2026_12_29 */",
          " if(quem==11&&extraPv17){C2D_SpriteSheetFree(extraPv17);extraPv17=NULL;} /* TRIPLO25_PV_2026_12_29 */\n"
          " if(quem==5&&extraAlex19){C2D_SpriteSheetFree(extraAlex19);extraAlex19=NULL;} /* TRIPLO26_ALEX_2026_12_29 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>4873)return; /* TRIPLO26_NUSCAS_2026_12_29 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>4897)return; /* TRIPLO26_ALEX_2026_12_29 */")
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
    print(f"3ds: 24 poses extra alex19, gfx.zip {len(entradas)} "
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
    if "TRIPLO26_ALEX_2026_12_29" in src and manifesto_p.exists():
        print("r36s: POSE_XA26 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/alex/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 4254, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[4183\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 4183, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 4254 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 4254, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XA26_" + pose[4:].upper()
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
                          "pose_idx": 4254 + i, "arquivo": arq,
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

    troca("#define NPOSE 4254 /* TRIPLO26_NUSCAS_2026_12_29: +24 poses n26_* do Nuscas */",
          "#define NPOSE 4278 /* TRIPLO26_ALEX_2026_12_29: "
          "+24 poses a26_* do Alex */")
    troca("POSE_XN26_VITORIA_PREP };",
          "POSE_XN26_VITORIA_PREP, /* TRIPLO26_ALEX_2026_12_29 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_n26_vitoria_prep"\n};',
          '"extra_n26_vitoria_prep",'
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
    troca("static const int BASE_B[4183]={",
          "static const int BASE_B[4207]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<4254?BASE_B[pose-71]:pose; /* TRIPLO26_NUSCAS_2026_12_29 */",
          "return pose>=71&&pose<4278?BASE_B[pose-71]:pose; /* TRIPLO26_ALEX_2026_12_29 */")
    troca("    case POSE_XPV25_VIRAR_CORRIDA_MEIO: return !(ch==10);",
          "    case POSE_XPV25_VIRAR_CORRIDA_MEIO: return !(ch==10);\n"
          "    /* TRIPLO26_ALEX_2026_12_29: POSE_XA26_* so no Alex */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==5||ch==9);")
    src = src.replace("#define TEX_MAX 4817 /* TRIPLO26_NUSCAS_2026_12_29: pior par 4254+563=4817 */",
                      "#define TEX_MAX 4841 /* TRIPLO26_ALEX_2026_12_29: pior par 4278+563=4841 */ /* TRIPLO26_NUSCAS_2026_12_29: pior par 4254+563=4817 */",1)
    src = src.replace("TEX_MAX!=4817", "TEX_MAX!=4841")
    src = src.replace("texTotal!=4817", "texTotal!=4841")
    src = src.replace("NPOSE+563!=4817", "NPOSE+563!=4841")
    src = src.replace("NPOSE+539!=TEX_MAX", "NPOSE+539!=TEX_MAX")
    src = src.replace("NCHAR*NPOSE!=46794", "NCHAR*NPOSE!=47058")
    src = src.replace("NPOSE!=4254", "NPOSE!=4278")
    src = src.replace("ultima!=4253 /* TRIPLO26_NUSCAS_2026_12_29 */", "ultima!=4277 /* TRIPLO26_ALEX_2026_12_29 */")
    src = src.replace("conta[0]!=4254", "conta[0]!=4278")
    src = src.replace("conta[1]!=539||ultima!=4277", "conta[1]!=563||ultima!=4277") /* espelho Alex 539->563 */
    src = src.replace("4254+563>TEX_MAX", "4278+563>TEX_MAX")
    src = src.replace("proprias+golpes+4183!=NPOSE", "proprias+golpes+4207!=NPOSE")
    src = src.replace("for(p2=3870;p2<NPOSE;p2++) /* TRIPLO26_NUSCAS_2026_12_29: cache enche teto 4817 */", "for(p2=3894;p2<NPOSE;p2++) /* TRIPLO26_ALEX_2026_12_29: cache enche teto 4841 */")
    src = src.replace('"2.421.0"', '"2.422.0"')
    troca('#define VERSAO "2.422.0"',
          '#define VERSAO "2.422.0" /* TRIPLO26_ALEX_2026_12_29: '
          '24 poses a26_* do Alex viram POSE_XA26_* '
          'com PNG proprio alex, token trocado nos clips proprios/vizinhos declarados no manifesto, Alex 600->624 blend 1->0, '
          'ticks/caixas intactos; Jhonatan fora; local '
          'sem subir ainda, nao pronto */')
    main_p.write_text(src)
    man = {"data": "2026-12-29", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses POSE_XA26 do Alex")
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
