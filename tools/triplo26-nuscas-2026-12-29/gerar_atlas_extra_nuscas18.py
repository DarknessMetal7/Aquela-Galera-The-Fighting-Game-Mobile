"""Atlas extra nuscas18 -- triplo26 Nuscas 2026-12-29 (local, sem subir).
24 n26_* em extra_nuscas18 rgba5551 frames 4850-4873 FR_XN18, dono 2;
so par solo/selecao, fallback equivalente. R36S NPOSE 4230->4254
POSE_XN26_* PNG proprio nuscas, so-Nuscas ch=2/9. Clips proprios/vizinhos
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
 ('n26_giro_troca_inicio', 'CLIP_NUSCAS_CAIR_CHAO_TICK_Q', 'CLIP_GIRO_NUSCAS'),
 ('n26_giro_troca_recupera', 'CLIP_NUSCAS_CAIR_CHAO_TICK_Q', 'CLIP_GIRO_NUSCAS'),
 ('n26_giro_troca_fim', 'CLIP_NUSCAS_CAIR_CHAO_TICK_Q', 'CLIP_GIRO_NUSCAS'),
 ('n26_giro_muda_inicio', 'CLIP_NUSCAS_CAIR_CHAO_TICK_Q', 'CLIP_GIRO_NUSCAS'),
 ('n26_giro_muda_prep', 'CLIP_NUSCAS_CAIR_CHAO_TICK_Q', 'CLIP_GIRO_NUSCAS'),
 ('n26_giro_muda_recupera', 'CLIP_NUSCAS_CAIR_CHAO_TICK_Q', 'CLIP_GIRO_NUSCAS'),
 ('n26_giro_muda_fim', 'CLIP_NUSCAS_CAIR_CHAO_TICK_Q', 'CLIP_GIRO_NUSCAS'),
 ('n26_rasteira_recupera', 'CLIP_NUSCAS_CHUTE_TICK_Q', 'CLIP_CHUTE_BAIXO_NUSCAS'),
 ('n26_rolamento_saida', 'CLIP_NUSCAS_ROLAMENTO_TICK_Q', 'CLIP_ROLAMENTO_NUSCAS'),
 ('n26_entrada_prep', 'CLIP_NUSCAS_ENTRADA_TICK_Q', 'CLIP_ENTRADA_NUSCAS'),
 ('n26_entrada_volta', 'CLIP_NUSCAS_ENTRADA_TICK_Q', 'CLIP_ENTRADA_NUSCAS'),
 ('n26_taunt_prep', 'CLIP_NUSCAS_TAUNT_TICK_Q', 'CLIP_TAUNT_NUSCAS'),
 ('n26_taunt_volta', 'CLIP_NUSCAS_TAUNT_TICK_Q', 'CLIP_TAUNT_NUSCAS'),
 ('n26_max_prep', 'CLIP_NUSCAS_MAX_TICK_Q', 'CLIP_MAX_NUSCAS'),
 ('n26_max_volta', 'CLIP_NUSCAS_MAX_TICK_Q', 'CLIP_MAX_NUSCAS'),
 ('n26_andar_prep', 'CLIP_NUSCAS_ANDAR_TICK_Q', 'CLIP_ANDAR_NUSCAS'),
 ('n26_correr_prep', 'CLIP_NUSCAS_CORRER_TICK_Q', 'CLIP_CORRER_NUSCAS'),
 ('n26_pular_prep', 'CLIP_NUSCAS_PULAR_TICK_Q', 'CLIP_PULO_NUSCAS'),
 ('n26_apanhar_prep', 'CLIP_NUSCAS_APANHAR_TICK_Q', 'CLIP_APANHAR_NUSCAS'),
 ('n26_esquiva_prep', 'CLIP_NUSCAS_ESQUIVA_TICK_Q', 'CLIP_ESQUIVA_NUSCAS'),
 ('n26_soco_giratorio_prep', 'CLIP_NUSCAS_SOCO_TICK_Q', 'CLIP_SOCO_NUSCAS'),
 ('n26_chute_rodado_prep', 'CLIP_NUSCAS_CHUTE_GIR_TICK_Q', 'CLIP_CHUTE_NUSCAS'),
 ('n26_giro_avancando_prep', 'CLIP_NUSCAS_CAIR_CHAO_TICK_Q', 'CLIP_GIRO_NUSCAS'),
 ('n26_vitoria_prep', 'CLIP_NUSCAS_VITORIA_TICK_Q', 'CLIP_VITORIA_NUSCAS'),
]
FRAME0 = 4850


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
    if "TRIPLO26_NUSCAS_2026_12_29" in src and manifesto_p.exists():
        print("3ds: atlas extra nuscas18 ja aplicado (idempotente)")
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
        tela, fator = encaixar(MOB / "nuscas/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_nuscas18_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_nuscas18.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_nuscas18_t3x.h").write_text(
        "/* stub atlas extra_nuscas18 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_nuscas18_t3x[]={0};\n"
        "static const unsigned int extra_nuscas18_t3x_size=1;\n")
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
        novo = f"FR_XN18_{i:02d}"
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

    troca('#include "extra_pv17_t3x.h" /* TRIPLO25_PV_2026_12_29 */',
          '#include "extra_pv17_t3x.h" /* TRIPLO25_PV_2026_12_29 */\n'
          '#include "extra_nuscas18_t3x.h" /* TRIPLO26_NUSCAS_2026_12_29 */')
    defs = [f"#define FR_XN18_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XPV17_23 4849",
          "#define FR_XPV17_23 4849\n"
          "/* TRIPLO26_NUSCAS_2026_12_29 frames extra 4850-4873 (n26_* Nuscas) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.532.0"',
          '#define VERSAO_JOGO "0.533.0" /* TRIPLO26_NUSCAS_2026_12_29: '
          'atlas novo extra_nuscas18 (24 poses n26_* do Nuscas '
          'inicio/prep/recupera/fim/volta de giros/rasteira/rolamento/entrada/taunt/max/andar/correr/pular/apanhar/esquiva/soco_giratorio/chute_rodado/giro_avancando/vitoria, clips proprios/vizinhos declarados no manifesto) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Nuscas 600->624 blend 9->0; '
          'Jhonatan fora; local sem subir ainda, nao pronto */ /* 0.532.0')
    troca("if(frame<0)frame=0;if(frame>4849)frame=4849; /* TRIPLO25_PV_2026_12_29 */",
          "if(frame<0)frame=0;if(frame>4873)frame=4873; /* TRIPLO26_NUSCAS_2026_12_29 */")
    m = re.search(r"static const short EXTRA_EQ\[4544\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 4568
    src = (src[:m.start()] + f"static const short EXTRA_EQ[4568]="
           f"{{{eq_total}}};" + src[m.end():])
    src, nch = re.subn(r"frame<4634\?1:frame<4658\?2:frame<4682\?5:frame<4706\?3:frame<4730\?4:frame<4754\?6:frame<4778\?9:frame<4802\?10:frame<4826\?7:11;", r"frame<4634?1:frame<4658?2:frame<4682?5:frame<4706?3:frame<4730?4:frame<4754?6:frame<4778?9:frame<4802?10:frame<4826?7:frame<4850?11:2;", src, count=1); assert nch == 1, "cadeia dono"
    src, nch = re.subn(r"frame<4634\?extraBatuta19:frame<4658\?extraNuscas17:frame<4682\?extraAlex18:frame<4706\?extraPiu18:frame<4730\?extraMushi17:frame<4754\?extraSombra19:frame<4778\?extraRafael17:frame<4802\?extraGil17:frame<4826\?extraJao18:extraPv17;", r"frame<4634?extraBatuta19:frame<4658?extraNuscas17:frame<4682?extraAlex18:frame<4706?extraPiu18:frame<4730?extraMushi17:frame<4754?extraSombra19:frame<4778?extraRafael17:frame<4802?extraGil17:frame<4826?extraJao18:frame<4850?extraPv17:extraNuscas18;", src, count=1); assert nch == 1, "cadeia atlas"
    src, nch = re.subn(r"frame<4634\?frame-4610:frame<4658\?frame-4634:frame<4682\?frame-4658:frame<4706\?frame-4682:frame<4730\?frame-4706:frame<4754\?frame-4730:frame<4778\?frame-4754:frame<4802\?frame-4778:frame<4826\?frame-4802:frame-4826;", r"frame<4634?frame-4610:frame<4658?frame-4634:frame<4682?frame-4658:frame<4706?frame-4682:frame<4730?frame-4706:frame<4754?frame-4730:frame<4778?frame-4754:frame<4802?frame-4778:frame<4826?frame-4802:frame<4850?frame-4826:frame-4850;", src, count=1); assert nch == 1, "cadeia indice"
    troca("static C2D_SpriteSheet extraPv17; /* TRIPLO25_PV_2026_12_29 */",
          "static C2D_SpriteSheet extraPv17; /* TRIPLO25_PV_2026_12_29 */\n"
          "static C2D_SpriteSheet extraNuscas18; /* TRIPLO26_NUSCAS_2026_12_29 */")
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
          " /* TRIPLO26_NUSCAS_2026_12_29: n26_* do Nuscas so residente */\n"
          " if(quer&&atlasResidente[2]&&!extraNuscas18)\n"
          "  extraNuscas18=carregarAtlas(extra_nuscas18_t3x,\n"
          "   extra_nuscas18_t3x_size);\n"
          " else if(!quer&&extraNuscas18){\n"
          "  C2D_SpriteSheetFree(extraNuscas18);extraNuscas18=NULL;}")
    troca(" if(quem==11&&extraPv17){C2D_SpriteSheetFree(extraPv17);extraPv17=NULL;} /* TRIPLO25_PV_2026_12_29 */",
          " if(quem==11&&extraPv17){C2D_SpriteSheetFree(extraPv17);extraPv17=NULL;} /* TRIPLO25_PV_2026_12_29 */\n"
          " if(quem==2&&extraNuscas18){C2D_SpriteSheetFree(extraNuscas18);extraNuscas18=NULL;} /* TRIPLO26_NUSCAS_2026_12_29 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>4849)return; /* TRIPLO25_PV_2026_12_29 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>4873)return; /* TRIPLO26_NUSCAS_2026_12_29 */")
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
    print(f"3ds: 24 poses extra nuscas18, gfx.zip {len(entradas)} "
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
    if "TRIPLO26_NUSCAS_2026_12_29" in src and manifesto_p.exists():
        print("r36s: POSE_XN26 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/nuscas/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 4230, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[4159\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 4159, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 4230 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 4230, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XN26_" + pose[4:].upper()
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
                          "pose_idx": 4230 + i, "arquivo": arq,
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

    troca("#define NPOSE 4230 /* TRIPLO25_PV_2026_12_29: +24 poses pv25_* do PV */",
          "#define NPOSE 4254 /* TRIPLO26_NUSCAS_2026_12_29: "
          "+24 poses n26_* do Nuscas */")
    troca("POSE_XPV25_VIRAR_CORRIDA_MEIO };",
          "POSE_XPV25_VIRAR_CORRIDA_MEIO, /* TRIPLO26_NUSCAS_2026_12_29 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_pv25_virar_corrida_meio"\n};',
          '"extra_pv25_virar_corrida_meio",'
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
    troca("static const int BASE_B[4159]={",
          "static const int BASE_B[4183]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<4230?BASE_B[pose-71]:pose; /* TRIPLO25_PV_2026_12_29 */",
          "return pose>=71&&pose<4254?BASE_B[pose-71]:pose; /* TRIPLO26_NUSCAS_2026_12_29 */")
    troca("    case POSE_XPV25_VIRAR_CORRIDA_MEIO: return !(ch==10);",
          "    case POSE_XPV25_VIRAR_CORRIDA_MEIO: return !(ch==10);\n"
          "    /* TRIPLO26_NUSCAS_2026_12_29: POSE_XN26_* so no Nuscas */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==2||ch==9);")
    src = src.replace("#define TEX_MAX 4769 /* TRIPLO25_PV_2026_12_29: pior par 4230+539=4769 */",
                      "#define TEX_MAX 4817 /* TRIPLO26_NUSCAS_2026_12_29: pior par 4254+563=4817 */ /* TRIPLO25_PV_2026_12_29: pior par 4230+539=4769 */",1)
    src = src.replace("TEX_MAX!=4769", "TEX_MAX!=4817")
    src = src.replace("texTotal!=4769", "texTotal!=4817")
    src = src.replace("NPOSE+539!=4769", "NPOSE+563!=4817")
    src = src.replace("NPOSE+539!=TEX_MAX", "NPOSE+539!=TEX_MAX")
    src = src.replace("NCHAR*NPOSE!=46530", "NCHAR*NPOSE!=46794")
    src = src.replace("NPOSE!=4230", "NPOSE!=4254")
    src = src.replace("ultima!=4229 /* TRIPLO25_PV_2026_12_29 */", "ultima!=4253 /* TRIPLO26_NUSCAS_2026_12_29 */")
    src = src.replace("conta[0]!=4230", "conta[0]!=4254")
    src = src.replace("4230+539>TEX_MAX", "4254+563>TEX_MAX")
    src = src.replace("proprias+golpes+4159!=NPOSE", "proprias+golpes+4183!=NPOSE")
    src = src.replace("for(p2=3870;p2<NPOSE;p2++) /* TRIPLO25_PV_2026_12_29: cache enche teto 4769 */", "for(p2=3870;p2<NPOSE;p2++) /* TRIPLO26_NUSCAS_2026_12_29: cache enche teto 4817 */")
    src = src.replace("if(conta[0]!=539) ok=0; /* espelho Nuscas: 539 (179+24 n11+24 n12+24 n13+24 n14+24 n15+24 n16+24 n17+24 n18+24 n19+24 n20+24 n21+24 n22+24 n23+24 n24+24 n25) TRIPLO25_NUSCAS_2026_12_29 */", "if(conta[0]!=563) ok=0; /* espelho Nuscas: 563 (179+24 n11+24 n12+24 n13+24 n14+24 n15+24 n16+24 n17+24 n18+24 n19+24 n20+24 n21+24 n22+24 n23+24 n24+24 n25+24 n26) TRIPLO26_NUSCAS_2026_12_29 */")
    src = src.replace('"2.420.0"', '"2.421.0"')
    troca('#define VERSAO "2.421.0"',
          '#define VERSAO "2.421.0" /* TRIPLO26_NUSCAS_2026_12_29: '
          '24 poses n26_* do Nuscas viram POSE_XN26_* '
          'com PNG proprio nuscas, token trocado nos clips proprios/vizinhos declarados no manifesto, Nuscas 600->624 blend 9->0, '
          'ticks/caixas intactos; Jhonatan fora; local '
          'sem subir ainda, nao pronto */')
    main_p.write_text(src)
    man = {"data": "2026-12-29", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses POSE_XN26 do Nuscas")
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
