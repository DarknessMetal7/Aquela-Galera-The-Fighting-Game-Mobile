"""Atlas extra rafael17 -- triplo25 Rafael Magrao 2026-12-29 (local, sem subir).
24 rf25_* em extra_rafael17 rgba5551 frames 4754-4777 FR_XR17, dono 9;
so par solo/selecao, fallback equivalente. R36S NPOSE 4134->4158
POSE_XRF25_* PNG proprio rafael-nazario, so-Rafael ch=8/9. Vizinhos
declarados (3DS cair_chao 15 + apanhar 9, cair_ko esgotado; R36S
vitoria 14 + taunt 10). Ticks/caixas intactos, nada apagado, copia
sem duplicar. 81%/19%, Jhonatan fora."""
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
 ("rf25_correr_meio", "CLIP_RAFAEL_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_RAFAEL"),
 ("rf25_corrida_inicio_meio", "CLIP_RAFAEL_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_RAFAEL"),
 ("rf25_corrida_inicio_saida", "CLIP_RAFAEL_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_RAFAEL"),
 ("rf25_pre_pulo_meio", "CLIP_RAFAEL_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_RAFAEL"),
 ("rf25_pouso_agachado_meio", "CLIP_RAFAEL_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_RAFAEL"),
 ("rf25_pouso_agachado_saida", "CLIP_RAFAEL_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_RAFAEL"),
 ("rf25_max_meio", "CLIP_RAFAEL_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_RAFAEL"),
 ("rf25_max_saida", "CLIP_RAFAEL_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_RAFAEL"),
 ("rf25_max_recupera", "CLIP_RAFAEL_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_RAFAEL"),
 ("rf25_virar_defesa_meio", "CLIP_RAFAEL_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_RAFAEL"),
 ("rf25_descer_meio", "CLIP_RAFAEL_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_RAFAEL"),
 ("rf25_descer_saida", "CLIP_RAFAEL_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_RAFAEL"),
 ("rf25_subir_meio", "CLIP_RAFAEL_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_RAFAEL"),
 ("rf25_subir_saida", "CLIP_RAFAEL_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_RAFAEL"),
 ("rf25_andar_inicio_meio", "CLIP_RAFAEL_CAIR_CHAO_TICK_Q", "CLIP_TAUNT_RAFAEL"),
 ("rf25_andar_fim_meio", "CLIP_RAFAEL_APANHAR_TICK_Q", "CLIP_TAUNT_RAFAEL"),
 ("rf25_entrar_guarda_agachado_meio", "CLIP_RAFAEL_APANHAR_TICK_Q", "CLIP_TAUNT_RAFAEL"),
 ("rf25_entrar_guarda_agachado_saida", "CLIP_RAFAEL_APANHAR_TICK_Q", "CLIP_TAUNT_RAFAEL"),
 ("rf25_unico_meio", "CLIP_RAFAEL_APANHAR_TICK_Q", "CLIP_TAUNT_RAFAEL"),
 ("rf25_unico_saida", "CLIP_RAFAEL_APANHAR_TICK_Q", "CLIP_TAUNT_RAFAEL"),
 ("rf25_unico_recupera", "CLIP_RAFAEL_APANHAR_TICK_Q", "CLIP_TAUNT_RAFAEL"),
 ("rf25_frente_meio", "CLIP_RAFAEL_APANHAR_TICK_Q", "CLIP_TAUNT_RAFAEL"),
 ("rf25_frente_saida", "CLIP_RAFAEL_APANHAR_TICK_Q", "CLIP_TAUNT_RAFAEL"),
 ("rf25_frente_recupera", "CLIP_RAFAEL_APANHAR_TICK_Q", "CLIP_TAUNT_RAFAEL"),
]
FRAME0 = 4754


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
    if "TRIPLO25_RAFAEL_2026_12_29" in src and manifesto_p.exists():
        print("3ds: atlas extra rafael17 ja aplicado (idempotente)")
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
        tela, fator = encaixar(MOB / "rafael/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_rafael17_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_rafael17.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_rafael17_t3x.h").write_text(
        "/* stub atlas extra_rafael17 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_rafael17_t3x[]={0};\n"
        "static const unsigned int extra_rafael17_t3x_size=1;\n")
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
        novo = f"FR_XR17_{i:02d}"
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

    troca('#include "extra_sombra19_t3x.h" /* TRIPLO25_SOMBRA_2026_12_29 */',
          '#include "extra_sombra19_t3x.h" /* TRIPLO25_SOMBRA_2026_12_29 */\n'
          '#include "extra_rafael17_t3x.h" /* TRIPLO25_RAFAEL_2026_12_29 */')
    defs = [f"#define FR_XR17_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XS19_23 4753",
          "#define FR_XS19_23 4753\n"
          "/* TRIPLO25_RAFAEL_2026_12_29 frames extra 4754-4777 (rf25_* Rafael) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.528.0"',
          '#define VERSAO_JOGO "0.529.0" /* TRIPLO25_RAFAEL_2026_12_29: '
          'atlas novo extra_rafael17 (24 poses rf25_* do Rafael '
          'meio/saida/recupera de correr/corrida_inicio/pre_pulo/pouso_agachado/max/virar_defesa/descer/subir/andar_inicio/andar_fim/entrar_guarda_agachado/unico/frente, vizinhos declarados cair_chao 15 + apanhar 9, cair_ko esgotado) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Rafael 576->600 blend 27->4; '
          'Jhonatan fora; local sem subir ainda, nao pronto */ /* 0.528.0')
    troca("if(frame<0)frame=0;if(frame>4753)frame=4753; /* TRIPLO25_SOMBRA_2026_12_29 */",
          "if(frame<0)frame=0;if(frame>4777)frame=4777; /* TRIPLO25_RAFAEL_2026_12_29 */")
    m = re.search(r"static const short EXTRA_EQ\[4448\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 4472
    src = (src[:m.start()] + f"static const short EXTRA_EQ[4472]="
           f"{{{eq_total}}};" + src[m.end():])
    src, nch = re.subn(r"frame<4634\?1:frame<4658\?2:frame<4682\?5:frame<4706\?3:frame<4730\?4:6;", r"frame<4634?1:frame<4658?2:frame<4682?5:frame<4706?3:frame<4730?4:frame<4754?6:9;", src, count=1); assert nch == 1, "cadeia dono"
    src, nch = re.subn(r"frame<4634\?extraBatuta19:frame<4658\?extraNuscas17:frame<4682\?extraAlex18:frame<4706\?extraPiu18:frame<4730\?extraMushi17:extraSombra19;", r"frame<4634?extraBatuta19:frame<4658?extraNuscas17:frame<4682?extraAlex18:frame<4706?extraPiu18:frame<4730?extraMushi17:frame<4754?extraSombra19:extraRafael17;", src, count=1); assert nch == 1, "cadeia atlas"
    src, nch = re.subn(r"frame<4634\?frame-4610:frame<4658\?frame-4634:frame<4682\?frame-4658:frame<4706\?frame-4682:frame<4730\?frame-4706:frame-4730;", r"frame<4634?frame-4610:frame<4658?frame-4634:frame<4682?frame-4658:frame<4706?frame-4682:frame<4730?frame-4706:frame<4754?frame-4730:frame-4754;", src, count=1); assert nch == 1, "cadeia indice"
    troca("static C2D_SpriteSheet extraSombra19; /* TRIPLO25_SOMBRA_2026_12_29 */",
          "static C2D_SpriteSheet extraSombra19; /* TRIPLO25_SOMBRA_2026_12_29 */\n"
          "static C2D_SpriteSheet extraRafael17; /* TRIPLO25_RAFAEL_2026_12_29 */")
    troca(" /* TRIPLO25_SOMBRA_2026_12_29: so25_* do Sombra so residente */\n"
          " if(quer&&atlasResidente[6]&&!extraSombra19)\n"
          "  extraSombra19=carregarAtlas(extra_sombra19_t3x,\n"
          "   extra_sombra19_t3x_size);\n"
          " else if(!quer&&extraSombra19){\n"
          "  C2D_SpriteSheetFree(extraSombra19);extraSombra19=NULL;}",
          " /* TRIPLO25_SOMBRA_2026_12_29: so25_* do Sombra so residente */\n"
          " if(quer&&atlasResidente[6]&&!extraSombra19)\n"
          "  extraSombra19=carregarAtlas(extra_sombra19_t3x,\n"
          "   extra_sombra19_t3x_size);\n"
          " else if(!quer&&extraSombra19){\n"
          "  C2D_SpriteSheetFree(extraSombra19);extraSombra19=NULL;}\n"
          " /* TRIPLO25_RAFAEL_2026_12_29: rf25_* do Rafael so residente */\n"
          " if(quer&&atlasResidente[9]&&!extraRafael17)\n"
          "  extraRafael17=carregarAtlas(extra_rafael17_t3x,\n"
          "   extra_rafael17_t3x_size);\n"
          " else if(!quer&&extraRafael17){\n"
          "  C2D_SpriteSheetFree(extraRafael17);extraRafael17=NULL;}")
    troca(" if(quem==6&&extraSombra19){C2D_SpriteSheetFree(extraSombra19);extraSombra19=NULL;} /* TRIPLO25_SOMBRA_2026_12_29 */",
          " if(quem==6&&extraSombra19){C2D_SpriteSheetFree(extraSombra19);extraSombra19=NULL;} /* TRIPLO25_SOMBRA_2026_12_29 */\n"
          " if(quem==9&&extraRafael17){C2D_SpriteSheetFree(extraRafael17);extraRafael17=NULL;} /* TRIPLO25_RAFAEL_2026_12_29 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>4753)return; /* TRIPLO25_SOMBRA_2026_12_29 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>4777)return; /* TRIPLO25_RAFAEL_2026_12_29 */")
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
    print(f"3ds: 24 poses extra rafael17, gfx.zip {len(entradas)} "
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
    if "TRIPLO25_RAFAEL_2026_12_29" in src and manifesto_p.exists():
        print("r36s: POSE_XRF25 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/rafael-nazario/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 4134, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[4063\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 4063, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 4134 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 4134, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XRF25_" + pose[5:].upper()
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
        tela, fator = encaixar(MOB / "rafael/skin1" / f"{pose}.png",
                               molde, frac_ref)
        if tela.size != (bw, bh):
            tela = tela.resize((bw, bh), Image.LANCZOS)
        arq = "extra_" + pose + ".png"
        tela.save(destino / arq, optimize=True)
        registros.append({"pose": pose, "token": token,
                          "pose_idx": 4134 + i, "arquivo": arq,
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

    troca("#define NPOSE 4134 /* TRIPLO25_SOMBRA_2026_12_29: +24 poses so25_* do Sombra */",
          "#define NPOSE 4158 /* TRIPLO25_RAFAEL_2026_12_29: "
          "+24 poses rf25_* do Rafael */")
    troca("POSE_XSO25_VITORIA_SAIDA };",
          "POSE_XSO25_VITORIA_SAIDA, /* TRIPLO25_RAFAEL_2026_12_29 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_so25_vitoria_saida"\n};',
          '"extra_so25_vitoria_saida",'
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
    troca("static const int BASE_B[4063]={",
          "static const int BASE_B[4087]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<4134?BASE_B[pose-71]:pose; /* TRIPLO25_SOMBRA_2026_12_29 */",
          "return pose>=71&&pose<4158?BASE_B[pose-71]:pose; /* TRIPLO25_RAFAEL_2026_12_29 */")
    troca("    case POSE_XSO25_VITORIA_SAIDA: return !(ch==11);",
          "    case POSE_XSO25_VITORIA_SAIDA: return !(ch==11);\n"
          "    /* TRIPLO25_RAFAEL_2026_12_29: POSE_XRF25_* so no Rafael */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==8||ch==9);")
    src = src.replace("#define TEX_MAX 4673 /* TRIPLO25_SOMBRA_2026_12_29: pior par 4134+539=4673 */",
                      "#define TEX_MAX 4697 /* TRIPLO25_RAFAEL_2026_12_29: pior par 4158+539=4697 */ /* TRIPLO25_SOMBRA_2026_12_29: pior par 4134+539=4673 */",1)
    src = src.replace("TEX_MAX!=4673", "TEX_MAX!=4697")
    src = src.replace("texTotal!=4673", "texTotal!=4697")
    src = src.replace("NPOSE+539!=4673", "NPOSE+539!=4697")
    src = src.replace("NPOSE+539!=TEX_MAX", "NPOSE+539!=TEX_MAX")
    src = src.replace("NCHAR*NPOSE!=45474", "NCHAR*NPOSE!=45738")
    src = src.replace("NPOSE!=4134", "NPOSE!=4158")
    src = src.replace("ultima!=4133 /* TRIPLO25_SOMBRA_2026_12_29 */", "ultima!=4157 /* TRIPLO25_RAFAEL_2026_12_29 */")
    src = src.replace("conta[0]!=4134", "conta[0]!=4158")
    src = src.replace("4134+539>TEX_MAX", "4158+539>TEX_MAX")
    src = src.replace("proprias+golpes+4063!=NPOSE", "proprias+golpes+4087!=NPOSE")
    src = src.replace("for(p2=3774;p2<NPOSE;p2++) /* TRIPLO25_SOMBRA_2026_12_29: cache enche teto 4673 */", "for(p2=3798;p2<NPOSE;p2++) /* TRIPLO25_RAFAEL_2026_12_29: cache enche teto 4697 */")
    src = src.replace('"2.416.0"', '"2.417.0"')
    troca('#define VERSAO "2.417.0"',
          '#define VERSAO "2.417.0" /* TRIPLO25_RAFAEL_2026_12_29: '
          '24 poses rf25_* do Rafael viram POSE_XRF25_* '
          'com PNG proprio rafael-nazario, token trocado nos vizinhos CLIP_VITORIA_RAFAEL 14 + CLIP_TAUNT_RAFAEL 10 declarados, Rafael 576->600 blend 27->4, '
          'ticks/caixas intactos; Jhonatan fora; local '
          'sem subir ainda, nao pronto */')
    main_p.write_text(src)
    man = {"data": "2026-12-29", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses POSE_XRF25 do Rafael")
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
