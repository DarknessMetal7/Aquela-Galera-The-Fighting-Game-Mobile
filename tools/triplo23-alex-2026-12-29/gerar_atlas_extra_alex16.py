"""Atlas extra alex16 -- triplo23 Alex 2026-12-29 (local, sem subir).
24 a23_* em extra_alex16 rgba5551 frames 4130-4153 FR_XA16, dono 5;
so par solo/selecao, fallback equivalente. R36S NPOSE 3510->3534
POSE_XA23_* PNG proprio alex. Clips proprios/vizinhos declarados. Ticks/caixas intactos, nada apagado, copia sem
duplicar. 79%/21%, Jhonatan fora."""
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
 ("a23_avanco_baixo_forte_prep", "CLIP_ALEX_CHUTE_TICK_Q", "CLIP_CHUTE_BAIXO_ALEX"),
 ("a23_avanco_baixo_forte_volta", "CLIP_ALEX_CHUTE_TICK_Q", "CLIP_CHUTE_BAIXO_ALEX"),
 ("a23_chute_aereo_prep", "CLIP_ALEX_PULAR_TICK_Q", "CLIP_PULO_ALEX"),
 ("a23_chute_aereo_volta", "CLIP_ALEX_PULAR_TICK_Q", "CLIP_PULO_ALEX"),
 ("a23_soco_aereo_prep", "CLIP_ALEX_PULAR_TICK_Q", "CLIP_SOCO_ALEX"),
 ("a23_soco_aereo_volta", "CLIP_ALEX_PULAR_TICK_Q", "CLIP_SOCO_ALEX"),
 ("a23_andar_tras_prep", "CLIP_ALEX_ANDAR_TICK_Q", "CLIP_ANDAR_ALEX"),
 ("a23_andar_tras_volta", "CLIP_ALEX_ANDAR_TICK_Q", "CLIP_ANDAR_ALEX"),
 ("a23_corrida_inicio_parado_prep", "CLIP_ALEX_CORRER_TICK_Q", "CLIP_CORRER_ALEX"),
 ("a23_corrida_inicio_parado_volta", "CLIP_ALEX_CORRER_TICK_Q", "CLIP_CORRER_ALEX"),
 ("a23_sair_guarda_agachado_prep", "CLIP_ALEX_BLOQ_TROCA_TICK_Q", "CLIP_GUARDA_SEG_BAIXA_ALEX"),
 ("a23_sair_guarda_agachado_volta", "CLIP_ALEX_BLOQ_TROCA_TICK_Q", "CLIP_GUARDA_SEG_BAIXA_ALEX"),
 ("a23_descer_defesa_prep", "CLIP_ALEX_AGACHAR_TICK_Q", "CLIP_AGACHAR_DESCER_ALEX"),
 ("a23_descer_defesa_volta", "CLIP_ALEX_AGACHAR_TICK_Q", "CLIP_AGACHAR_DESCER_ALEX"),
 ("a23_subir_defesa_prep", "CLIP_ALEX_VIRAR_AGACH_TICK_Q", "CLIP_AGACHAR_SUBIR_ALEX"),
 ("a23_subir_defesa_volta", "CLIP_ALEX_VIRAR_AGACH_TICK_Q", "CLIP_AGACHAR_SUBIR_ALEX"),
 ("a23_impacto_guarda_prep", "CLIP_ALEX_IDLE_TICK_Q", "CLIP_GUARDA_SEG_PE_ALEX"),
 ("a23_impacto_guarda_volta", "CLIP_ALEX_IDLE_TICK_Q", "CLIP_GUARDA_SEG_PE_ALEX"),
 ("a23_impacto_guarda_agachado_prep", "CLIP_ALEX_IDLE_TICK_Q", "CLIP_BLOQUEAR_BAIXO_ALEX"),
 ("a23_impacto_guarda_agachado_volta", "CLIP_ALEX_IDLE_TICK_Q", "CLIP_BLOQUEAR_BAIXO_ALEX"),
 ("a23_apanhar_aereo_prep", "CLIP_ALEX_APANH_AR_TICK_Q", "CLIP_APANHAR_AEREO_ALEX"),
 ("a23_apanhar_aereo_volta", "CLIP_ALEX_APANH_AR_TICK_Q", "CLIP_APANHAR_AEREO_ALEX"),
 ("a23_bloquear_agachado_prep", "CLIP_ALEX_IDLE_TICK_Q", "CLIP_BLOQUEAR_BAIXO_ALEX"),
 ("a23_bloquear_agachado_volta", "CLIP_ALEX_IDLE_TICK_Q", "CLIP_BLOQUEAR_BAIXO_ALEX"),
]
FRAME0 = 4130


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
    if "TRIPLO23_ALEX_2026_12_29" in src and manifesto_p.exists():
        print("3ds: atlas extra alex16 ja aplicado (idempotente)")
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
        arq = f"extra_alex16_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_alex16.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_alex16_t3x.h").write_text(
        "/* stub atlas extra_alex16 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_alex16_t3x[]={0};\n"
        "static const unsigned int extra_alex16_t3x_size=1;\n")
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
        novo = f"FR_XA16_{i:02d}"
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

    troca('#include "extra_nuscas15_t3x.h" /* TRIPLO23_NUSCAS_2026_12_29 */',
          '#include "extra_nuscas15_t3x.h" /* TRIPLO23_NUSCAS_2026_12_29 */\n'
          '#include "extra_alex16_t3x.h" /* TRIPLO23_ALEX_2026_12_29 */')
    defs = [f"#define FR_XA16_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XN15_23 4129",
          "#define FR_XN15_23 4129\n"
          "/* TRIPLO23_ALEX_2026_12_29 frames extra 4130-4153 (a23_* Alex) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.502.0"',
          '#define VERSAO_JOGO "0.503.0" /* TRIPLO23_ALEX_2026_12_29: '
          'atlas novo extra_alex16 (24 poses a23_* do Alex '
          'preparacao/volta de avanco_baixo_forte/chute_aereo/soco_aereo/andar_tras/corrida_inicio_parado/sair_guarda_agachado/descer_defesa/subir_defesa/impacto_guarda/impacto_guarda_agachado/apanhar_aereo/bloquear_agachado, vizinhos declarados) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Alex 528->552; '
          'Jhonatan fora; local sem subir ainda, nao pronto */ /* 0.502.0')
    troca("if(frame<0)frame=0;if(frame>4129)frame=4129; /* TRIPLO23_NUSCAS_2026_12_29 */",
          "if(frame<0)frame=0;if(frame>4153)frame=4153; /* TRIPLO23_ALEX_2026_12_29 */")
    m = re.search(r"static const short EXTRA_EQ\[3824\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 3848
    src = (src[:m.start()] + f"static const short EXTRA_EQ[3848]="
           f"{{{eq_total}}};" + src[m.end():])
    src, nch = re.subn(r"frame<4082\?0:frame<4106\?1:2;", r"frame<4082?0:frame<4106?1:frame<4130?2:5;", src, count=1); assert nch == 1, "cadeia dono"
    src, nch = re.subn(r"frame<4082\?extraDarkness17:frame<4106\?extraBatuta17:extraNuscas15;", r"frame<4082?extraDarkness17:frame<4106?extraBatuta17:frame<4130?extraNuscas15:extraAlex16;", src, count=1); assert nch == 1, "cadeia atlas"
    src, nch = re.subn(r"frame<4082\?frame-4058:frame<4106\?frame-4082:frame-4106;", r"frame<4082?frame-4058:frame<4106?frame-4082:frame<4130?frame-4106:frame-4130;", src, count=1); assert nch == 1, "cadeia indice"
    troca("static C2D_SpriteSheet extraNuscas15; /* TRIPLO23_NUSCAS_2026_12_29 */",
          "static C2D_SpriteSheet extraNuscas15; /* TRIPLO23_NUSCAS_2026_12_29 */\n"
          "static C2D_SpriteSheet extraAlex16; /* TRIPLO23_ALEX_2026_12_29 */")
    troca(" /* TRIPLO23_NUSCAS_2026_12_29: n23_* do Nuscas so residente */\n"
          " if(quer&&atlasResidente[2]&&!extraNuscas15)\n"
          "  extraNuscas15=carregarAtlas(extra_nuscas15_t3x,\n"
          "   extra_nuscas15_t3x_size);\n"
          " else if(!quer&&extraNuscas15){\n"
          "  C2D_SpriteSheetFree(extraNuscas15);extraNuscas15=NULL;}",
          " /* TRIPLO23_NUSCAS_2026_12_29: n23_* do Nuscas so residente */\n"
          " if(quer&&atlasResidente[2]&&!extraNuscas15)\n"
          "  extraNuscas15=carregarAtlas(extra_nuscas15_t3x,\n"
          "   extra_nuscas15_t3x_size);\n"
          " else if(!quer&&extraNuscas15){\n"
          "  C2D_SpriteSheetFree(extraNuscas15);extraNuscas15=NULL;}\n"
          " /* TRIPLO23_ALEX_2026_12_29: a23_* do Alex so residente */\n"
          " if(quer&&atlasResidente[5]&&!extraAlex16)\n"
          "  extraAlex16=carregarAtlas(extra_alex16_t3x,\n"
          "   extra_alex16_t3x_size);\n"
          " else if(!quer&&extraAlex16){\n"
          "  C2D_SpriteSheetFree(extraAlex16);extraAlex16=NULL;}")
    troca(" if(quem==2&&extraNuscas15){C2D_SpriteSheetFree(extraNuscas15);extraNuscas15=NULL;} /* TRIPLO23_NUSCAS_2026_12_29 */",
          " if(quem==2&&extraNuscas15){C2D_SpriteSheetFree(extraNuscas15);extraNuscas15=NULL;} /* TRIPLO23_NUSCAS_2026_12_29 */\n"
          " if(quem==5&&extraAlex16){C2D_SpriteSheetFree(extraAlex16);extraAlex16=NULL;} /* TRIPLO23_ALEX_2026_12_29 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>4129)return; /* TRIPLO23_NUSCAS_2026_12_29 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>4153)return; /* TRIPLO23_ALEX_2026_12_29 */")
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
    print(f"3ds: 24 poses extra alex16, gfx.zip {len(entradas)} "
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
    if "TRIPLO23_ALEX_2026_12_29" in src and manifesto_p.exists():
        print("r36s: POSE_XA23 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/alex/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 3510, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[3439\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 3439, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 3510 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 3510, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XA23_" + pose[4:].upper()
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
                          "pose_idx": 3510 + i, "arquivo": arq,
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

    troca("#define NPOSE 3510 /* TRIPLO23_NUSCAS_2026_12_29: +24 poses n23_* do Nuscas */",
          "#define NPOSE 3534 /* TRIPLO23_ALEX_2026_12_29: "
          "+24 poses a23_* do Alex */")
    troca("POSE_XN23_BLOQUEAR_AGACHADO_VOLTA };",
          "POSE_XN23_BLOQUEAR_AGACHADO_VOLTA, /* TRIPLO23_ALEX_2026_12_29 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_n23_bloquear_agachado_volta"\n};',
          '"extra_n23_bloquear_agachado_volta",'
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
    troca("static const int BASE_B[3439]={",
          "static const int BASE_B[3463]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<3510?BASE_B[pose-71]:pose; /* TRIPLO23_NUSCAS_2026_12_29 */",
          "return pose>=71&&pose<3534?BASE_B[pose-71]:pose; /* TRIPLO23_ALEX_2026_12_29 */")
    troca("    case POSE_XN23_BLOQUEAR_AGACHADO_VOLTA: return !(ch==2||ch==9);",
          "    case POSE_XN23_BLOQUEAR_AGACHADO_VOLTA: return !(ch==2||ch==9);\n"
          "    /* TRIPLO23_ALEX_2026_12_29: POSE_XA23_* so no Alex */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==5||ch==9);")
    src = src.replace("#define TEX_MAX 4001 /* TRIPLO23_NUSCAS_2026_12_29: pior par 3510+491=4001 */",
                      "#define TEX_MAX 4025 /* TRIPLO23_ALEX_2026_12_29: pior par 3534+491=4025 */ /* TRIPLO23_NUSCAS_2026_12_29: pior par 3510+491=4001 */",1)
    src = src.replace("TEX_MAX!=4001", "TEX_MAX!=4025")
    src = src.replace("texTotal!=4001", "texTotal!=4025")
    src = src.replace("NPOSE+491!=4001", "NPOSE+491!=4025")
    src = src.replace("NCHAR*NPOSE!=38610", "NCHAR*NPOSE!=38874")
    src = src.replace("NPOSE!=3510", "NPOSE!=3534")
    src = src.replace("conta[0]!=3510", "conta[0]!=3534")
    src = src.replace("3510+491>TEX_MAX", "3534+491>TEX_MAX")
    src = src.replace("proprias+golpes+3439!=NPOSE", "proprias+golpes+3463!=NPOSE")
    src = src.replace("for(p2=3198;p2<NPOSE;p2++) /* TRIPLO23_NUSCAS_2026_12_29: cache enche teto 4001 */", "for(p2=3222;p2<NPOSE;p2++) /* TRIPLO23_ALEX_2026_12_29: cache enche teto 4025 */")
    src = src.replace('"2.390.0"', '"2.391.0"')
    src = src.replace("ultima!=3509", "ultima!=3533")
    pass # tHit pino conferido no gate
    troca('#define VERSAO "2.391.0"',
          '#define VERSAO "2.391.0" /* TRIPLO23_ALEX_2026_12_29: '
          '24 poses a23_* do Alex viram POSE_XA23_* '
          'com PNG proprio alex, token trocado em clip proprio/vizinho '
          '(declarados), Alex 528->552, espelho 467->491, '
          'ticks/caixas intactos; Jhonatan fora; local '
          'sem subir ainda, nao pronto */')
    src = src.replace("if(conta[0]!=3534||conta[1]!=467||ultima!=3533) ok=0; /* Alex 179+24 a11+24 a12+24 a13+24 a14+24 a15+24 a16+24 a17+24 a18+24 a19+24 a20+24 a21+24 a22 TRIPLO22_ALEX_2026_12_29 */","if(conta[0]!=3534||conta[1]!=491||ultima!=3533) ok=0; /* Alex 179+24 a11+24 a12+24 a13+24 a14+24 a15+24 a16+24 a17+24 a18+24 a19+24 a20+24 a21+24 a22+24 a23 TRIPLO23_ALEX_2026_12_29 */")
    pass # espelho c2 ja 491 (Batuta/Nuscas)
    pass # NPOSE+491 ja vigente
    main_p.write_text(src)
    man = {"data": "2026-12-29", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses POSE_XA23 do Alex")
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
