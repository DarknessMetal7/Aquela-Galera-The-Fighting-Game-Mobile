"""Atlas extra jao18 -- triplo25 Jao Sequela 2026-12-29 (local, sem subir).
24 j25_* em extra_jao18 rgba5551 frames 4802-4825 FR_XJ18, dono 7;
so par solo/selecao, fallback equivalente. R36S NPOSE 4182->4206
POSE_XJ25_* PNG proprio joao-sequela, so-Jao ch=6. Vizinhos
declarados (3DS cair_chao 10 + apanhar 12 + levantar 2, cair_ko esgotado; R36S
vitoria Jao 3 + tonto Jao 2 + vitoria generica 9 + taunt generico 10). Ticks/caixas
intactos, nada apagado, copia sem duplicar. 81%/19%, Jhonatan fora."""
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
 ("j25_corrida_inicio_meio", "CLIP_JAO_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_JAO"),
 ("j25_corrida_inicio_saida", "CLIP_JAO_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_JAO"),
 ("j25_pouso_agachado_meio", "CLIP_JAO_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_JAO"),
 ("j25_freda_meio", "CLIP_JAO_CAIR_CHAO_TICK_Q", "CLIP_TONTO_JAO"),
 ("j25_max_meio", "CLIP_JAO_CAIR_CHAO_TICK_Q", "CLIP_TONTO_JAO"),
 ("j25_impacto_guarda_agachado_meio", "CLIP_JAO_CAIR_CHAO_TICK_Q", "CLIP_VITORIA"),
 ("j25_subir_meio", "CLIP_JAO_CAIR_CHAO_TICK_Q", "CLIP_VITORIA"),
 ("j25_subir_saida", "CLIP_JAO_CAIR_CHAO_TICK_Q", "CLIP_VITORIA"),
 ("j25_subir_defesa_meio", "CLIP_JAO_CAIR_CHAO_TICK_Q", "CLIP_VITORIA"),
 ("j25_andar_fim_meio", "CLIP_JAO_CAIR_CHAO_TICK_Q", "CLIP_VITORIA"),
 ("j25_entrar_guarda_agachado_meio", "CLIP_JAO_APANHAR_TICK_Q", "CLIP_VITORIA"),
 ("j25_sair_guarda_agachado_meio", "CLIP_JAO_APANHAR_TICK_Q", "CLIP_VITORIA"),
 ("j25_unico_inicio", "CLIP_JAO_APANHAR_TICK_Q", "CLIP_VITORIA"),
 ("j25_unico_meio", "CLIP_JAO_APANHAR_TICK_Q", "CLIP_VITORIA"),
 ("j25_unico_giro", "CLIP_JAO_APANHAR_TICK_Q", "CLIP_TAUNT"),
 ("j25_unico_saida", "CLIP_JAO_APANHAR_TICK_Q", "CLIP_TAUNT"),
 ("j25_unico_recupera", "CLIP_JAO_APANHAR_TICK_Q", "CLIP_TAUNT"),
 ("j25_unico_fim", "CLIP_JAO_APANHAR_TICK_Q", "CLIP_TAUNT"),
 ("j25_correr_meio", "CLIP_JAO_APANHAR_TICK_Q", "CLIP_TAUNT"),
 ("j25_virar_defesa_meio", "CLIP_JAO_APANHAR_TICK_Q", "CLIP_TAUNT"),
 ("j25_descer_meio", "CLIP_JAO_APANHAR_TICK_Q", "CLIP_TAUNT"),
 ("j25_andar_inicio_meio", "CLIP_JAO_APANHAR_TICK_Q", "CLIP_TAUNT"),
 ("j25_frente_meio", "CLIP_JAO_LEVANTAR_TICK_Q", "CLIP_TAUNT"),
 ("j25_virar_corrida_meio", "CLIP_JAO_LEVANTAR_TICK_Q", "CLIP_TAUNT"),
]
FRAME0 = 4802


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
    if "TRIPLO25_JAO_2026_12_29" in src and manifesto_p.exists():
        print("3ds: atlas extra jao18 ja aplicado (idempotente)")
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
        tela, fator = encaixar(MOB / "joao/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_jao18_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_jao18.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_jao18_t3x.h").write_text(
        "/* stub atlas extra_jao18 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_jao18_t3x[]={0};\n"
        "static const unsigned int extra_jao18_t3x_size=1;\n")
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
        novo = f"FR_XJ18_{i:02d}"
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

    troca('#include "extra_gil17_t3x.h" /* TRIPLO25_GIL_2026_12_29 */',
          '#include "extra_gil17_t3x.h" /* TRIPLO25_GIL_2026_12_29 */\n'
          '#include "extra_jao18_t3x.h" /* TRIPLO25_JAO_2026_12_29 */')
    defs = [f"#define FR_XJ18_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XG17_23 4801",
          "#define FR_XG17_23 4801\n"
          "/* TRIPLO25_JAO_2026_12_29 frames extra 4802-4825 (j25_* Gil) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.530.0"',
          '#define VERSAO_JOGO "0.531.0" /* TRIPLO25_JAO_2026_12_29: '
          'atlas novo extra_jao18 (24 poses j25_* do Jao Sequela '
          'meio/saida de corrida_inicio/pouso_agachado/freda/max/impacto_guarda_agachado/subir/subir_defesa/andar_fim/entrar_guarda_agachado/sair_guarda_agachado/unico/correr/virar_defesa/descer/andar_inicio/frente/virar_corrida, vizinhos declarados cair_chao 10 + apanhar 12 + levantar 2, cair_ko esgotado) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Jao 576->600 blend 11->0; '
          'Jhonatan fora; local sem subir ainda, nao pronto */ /* 0.530.0')
    troca("if(frame<0)frame=0;if(frame>4801)frame=4801; /* TRIPLO25_GIL_2026_12_29 */",
          "if(frame<0)frame=0;if(frame>4825)frame=4825; /* TRIPLO25_JAO_2026_12_29 */")
    m = re.search(r"static const short EXTRA_EQ\[4496\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 4520
    src = (src[:m.start()] + f"static const short EXTRA_EQ[4520]="
           f"{{{eq_total}}};" + src[m.end():])
    src, nch = re.subn(r"frame<4634\?1:frame<4658\?2:frame<4682\?5:frame<4706\?3:frame<4730\?4:frame<4754\?6:frame<4778\?9:10;", r"frame<4634?1:frame<4658?2:frame<4682?5:frame<4706?3:frame<4730?4:frame<4754?6:frame<4778?9:frame<4802?10:7;", src, count=1); assert nch == 1, "cadeia dono"
    src, nch = re.subn(r"frame<4634\?extraBatuta19:frame<4658\?extraNuscas17:frame<4682\?extraAlex18:frame<4706\?extraPiu18:frame<4730\?extraMushi17:frame<4754\?extraSombra19:frame<4778\?extraRafael17:extraGil17;", r"frame<4634?extraBatuta19:frame<4658?extraNuscas17:frame<4682?extraAlex18:frame<4706?extraPiu18:frame<4730?extraMushi17:frame<4754?extraSombra19:frame<4778?extraRafael17:frame<4802?extraGil17:extraJao18;", src, count=1); assert nch == 1, "cadeia atlas"
    src, nch = re.subn(r"frame<4634\?frame-4610:frame<4658\?frame-4634:frame<4682\?frame-4658:frame<4706\?frame-4682:frame<4730\?frame-4706:frame<4754\?frame-4730:frame<4778\?frame-4754:frame-4778;", r"frame<4634?frame-4610:frame<4658?frame-4634:frame<4682?frame-4658:frame<4706?frame-4682:frame<4730?frame-4706:frame<4754?frame-4730:frame<4778?frame-4754:frame<4802?frame-4778:frame-4802;", src, count=1); assert nch == 1, "cadeia indice"
    troca("static C2D_SpriteSheet extraGil17; /* TRIPLO25_GIL_2026_12_29 */",
          "static C2D_SpriteSheet extraGil17; /* TRIPLO25_GIL_2026_12_29 */\n"
          "static C2D_SpriteSheet extraJao18; /* TRIPLO25_JAO_2026_12_29 */")
    troca(" /* TRIPLO25_GIL_2026_12_29: gl25_* do Gil so residente */\n"
          " if(quer&&atlasResidente[10]&&!extraGil17)\n"
          "  extraGil17=carregarAtlas(extra_gil17_t3x,\n"
          "   extra_gil17_t3x_size);\n"
          " else if(!quer&&extraGil17){\n"
          "  C2D_SpriteSheetFree(extraGil17);extraGil17=NULL;}",
          " /* TRIPLO25_GIL_2026_12_29: gl25_* do Gil so residente */\n"
          " if(quer&&atlasResidente[10]&&!extraGil17)\n"
          "  extraGil17=carregarAtlas(extra_gil17_t3x,\n"
          "   extra_gil17_t3x_size);\n"
          " else if(!quer&&extraGil17){\n"
          "  C2D_SpriteSheetFree(extraGil17);extraGil17=NULL;}\n"
          " /* TRIPLO25_JAO_2026_12_29: j25_* do Jao so residente */\n"
          " if(quer&&atlasResidente[7]&&!extraJao18)\n"
          "  extraJao18=carregarAtlas(extra_jao18_t3x,\n"
          "   extra_jao18_t3x_size);\n"
          " else if(!quer&&extraJao18){\n"
          "  C2D_SpriteSheetFree(extraJao18);extraJao18=NULL;}")
    troca(" if(quem==10&&extraGil17){C2D_SpriteSheetFree(extraGil17);extraGil17=NULL;} /* TRIPLO25_GIL_2026_12_29 */",
          " if(quem==10&&extraGil17){C2D_SpriteSheetFree(extraGil17);extraGil17=NULL;} /* TRIPLO25_GIL_2026_12_29 */\n"
          " if(quem==7&&extraJao18){C2D_SpriteSheetFree(extraJao18);extraJao18=NULL;} /* TRIPLO25_JAO_2026_12_29 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>4801)return; /* TRIPLO25_GIL_2026_12_29 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>4825)return; /* TRIPLO25_JAO_2026_12_29 */")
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
    print(f"3ds: 24 poses extra jao18, gfx.zip {len(entradas)} "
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
    if "TRIPLO25_JAO_2026_12_29" in src and manifesto_p.exists():
        print("r36s: POSE_XJ25 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/joao-sequela/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 4182, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[4111\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 4111, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 4182 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 4182, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XJ25_" + pose[4:].upper()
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
        tela, fator = encaixar(MOB / "joao/skin1" / f"{pose}.png",
                               molde, frac_ref)
        if tela.size != (bw, bh):
            tela = tela.resize((bw, bh), Image.LANCZOS)
        arq = "extra_" + pose + ".png"
        tela.save(destino / arq, optimize=True)
        registros.append({"pose": pose, "token": token,
                          "pose_idx": 4182 + i, "arquivo": arq,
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

    troca("#define NPOSE 4182 /* TRIPLO25_GIL_2026_12_29: +24 poses gl25_* do Gil */",
          "#define NPOSE 4206 /* TRIPLO25_JAO_2026_12_29: "
          "+24 poses j25_* do Jao */")
    troca("POSE_XGL25_VIRAR_CORRIDA_MEIO };",
          "POSE_XRF25_FRENTE_RECUPERA, /* TRIPLO25_JAO_2026_12_29 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_gl25_virar_corrida_meio"\n};',
          '"extra_gl25_virar_corrida_meio",'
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
    troca("static const int BASE_B[4111]={",
          "static const int BASE_B[4135]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<4182?BASE_B[pose-71]:pose; /* TRIPLO25_GIL_2026_12_29 */",
          "return pose>=71&&pose<4206?BASE_B[pose-71]:pose; /* TRIPLO25_JAO_2026_12_29 */")
    troca("    case POSE_XGL25_VIRAR_CORRIDA_MEIO: return !(ch==9);",
          "    case POSE_XGL25_VIRAR_CORRIDA_MEIO: return !(ch==9);\n"
          "    /* TRIPLO25_JAO_2026_12_29: POSE_XJ25_* so no Jao */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==6);")
    src = src.replace("#define TEX_MAX 4721 /* TRIPLO25_GIL_2026_12_29: pior par 4182+539=4721 */",
                      "#define TEX_MAX 4745 /* TRIPLO25_JAO_2026_12_29: pior par 4206+539=4745 */ /* TRIPLO25_GIL_2026_12_29: pior par 4182+539=4721 */",1)
    src = src.replace("TEX_MAX!=4721", "TEX_MAX!=4745")
    src = src.replace("texTotal!=4721", "texTotal!=4745")
    src = src.replace("NPOSE+539!=4721", "NPOSE+539!=4745")
    src = src.replace("NPOSE+539!=TEX_MAX", "NPOSE+539!=TEX_MAX")
    src = src.replace("NCHAR*NPOSE!=46002", "NCHAR*NPOSE!=46266")
    src = src.replace("NPOSE!=4182", "NPOSE!=4206")
    src = src.replace("ultima!=4181 /* TRIPLO25_GIL_2026_12_29 */", "ultima!=4205 /* TRIPLO25_JAO_2026_12_29 */")
    src = src.replace("conta[0]!=4182", "conta[0]!=4206")
    src = src.replace("4182+539>TEX_MAX", "4206+539>TEX_MAX")
    src = src.replace("proprias+golpes+4111!=NPOSE", "proprias+golpes+4135!=NPOSE")
    src = src.replace("for(p2=3822;p2<NPOSE;p2++) /* TRIPLO25_GIL_2026_12_29: cache enche teto 4721 */", "for(p2=3846;p2<NPOSE;p2++) /* TRIPLO25_JAO_2026_12_29: cache enche teto 4745 */")
    src = src.replace('"2.418.0"', '"2.419.0"')
    troca('#define VERSAO "2.419.0"',
          '#define VERSAO "2.419.0" /* TRIPLO25_JAO_2026_12_29: '
          '24 poses j25_* do Jao viram POSE_XJ25_* '
          'com PNG proprio joao-sequela, token trocado nos vizinhos CLIP_VITORIA_JAO 3 + CLIP_TONTO_JAO 2 + CLIP_VITORIA generica 9 + CLIP_TAUNT generico 10 declarados, Jao 576->600 blend 11->0, '
          'ticks/caixas intactos; Jhonatan fora; local '
          'sem subir ainda, nao pronto */')
    main_p.write_text(src)
    man = {"data": "2026-12-29", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses POSE_XJ25 do Jao")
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
