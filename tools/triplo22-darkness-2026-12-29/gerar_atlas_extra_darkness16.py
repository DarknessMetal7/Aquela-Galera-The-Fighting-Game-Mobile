"""Atlas extra darkness16 -- triplo22 Darkness 2026-12-29 (local, sem subir).
24 dk22_* em extra_darkness16 rgba5551 frames 3794-3817 FR_XD16, dono 0;
so par solo/selecao, fallback equivalente. R36S NPOSE 3174->3198
POSE_XD22_* PNG proprio guigo. Clips proprios/genericos/vizinhos declarados. Ticks/caixas intactos, nada apagado, copia sem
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

# (pose, clip 3DS, clip R36S); proprios PV onde ha, genericos DARK/vizinhos declarados onde clip proprio nao existe/esgotar
POSES = [
 ("dk22_max_prep_garras", "CLIP_DARK_CHUTE_TICK_Q", "CLIP_VITORIA_DARK"),
 ("dk22_max_volta_garras", "CLIP_DARK_CHUTE_TICK_Q", "CLIP_VITORIA_DARK"),
 ("dk22_andar_prep_garras", "CLIP_DARK_CHUTE_TICK_Q", "CLIP_VITORIA_DARK"),
 ("dk22_andar_volta_garras", "CLIP_DARK_CHUTE_TICK_Q", "CLIP_VITORIA_DARK"),
 ("dk22_tonto_prep_garras", "CLIP_DARK_TONTO_TICK_Q", "CLIP_TONTO_DARK"),
 ("dk22_tonto_volta_garras", "CLIP_DARK_TONTO_TICK_Q", "CLIP_TONTO_DARK"),
 ("dk22_cair_prep_garras", "CLIP_DARK_QUEDA_PEND_TICK_Q", "CLIP_TONTO_DARK"),
 ("dk22_cair_volta_garras", "CLIP_DARK_CAIR_CHAO_TICK_Q", "CLIP_TONTO_DARK"),
 ("dk22_esquiva_prep_garras", "CLIP_DARK_CAIR_CHAO_TICK_Q", "CLIP_TONTO_DARK"),
 ("dk22_esquiva_volta_garras", "CLIP_DARK_CAIR_CHAO_TICK_Q", "CLIP_TONTO_DARK"),
 ("dk22_virar_agachado_prep_garras", "CLIP_DARK_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_DARK"),
 ("dk22_virar_agachado_volta_garras", "CLIP_DARK_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_DARK"),
 ("dk22_descer_prep_garras", "CLIP_DARK_QUEDA_PEND_TICK_Q", "CLIP_TONTO_DARK"),
 ("dk22_descer_volta_garras", "CLIP_DARK_QUEDA_PEND_TICK_Q", "CLIP_TONTO_DARK"),
 ("dk22_pouso_prep_garras", "CLIP_DARK_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_DARK"),
 ("dk22_pouso_volta_garras", "CLIP_DARK_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_DARK"),
 ("dk22_pouso_andar_prep_garras", "CLIP_DARK_CHUTE_TICK_Q", "CLIP_VITORIA_DARK"),
 ("dk22_pouso_andar_volta_garras", "CLIP_DARK_CHUTE_TICK_Q", "CLIP_VITORIA_DARK"),
 ("dk22_pouso_agachado_prep_garras", "CLIP_DARK_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_DARK"),
 ("dk22_pouso_agachado_volta_garras", "CLIP_DARK_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_DARK"),
 ("dk22_entrar_guarda_agachado_prep_garras", "CLIP_DARK_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_DARK"),
 ("dk22_entrar_guarda_agachado_volta_garras", "CLIP_DARK_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_DARK"),
 ("dk22_impacto_guarda_agachado_prep_garras", "CLIP_DARK_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_DARK"),
 ("dk22_impacto_guarda_agachado_volta_garras", "CLIP_DARK_CAIR_CHAO_TICK_Q", "CLIP_VITORIA_DARK"),
]
FRAME0 = 3794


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
    if "TRIPLO22_DARKNESS_2026_12_29" in src and manifesto_p.exists():
        print("3ds: atlas extra darkness16 ja aplicado (idempotente)")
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
        tela, fator = encaixar(MOB / "guigo/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_darkness16_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_darkness16.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_darkness16_t3x.h").write_text(
        "/* stub atlas extra_darkness16 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_darkness16_t3x[]={0};\n"
        "static const unsigned int extra_darkness16_t3x_size=1;\n")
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
        novo = f"FR_XD16_{i:02d}"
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

    troca('#include "extra_pv13_t3x.h" /* TRIPLO21_PV_2026_12_29 */',
          '#include "extra_pv13_t3x.h" /* TRIPLO21_PV_2026_12_29 */\n'
          '#include "extra_darkness16_t3x.h" /* TRIPLO22_DARKNESS_2026_12_29 */')
    defs = [f"#define FR_XD16_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XPV13_23 3793",
          "#define FR_XPV13_23 3793\n"
          "/* TRIPLO22_DARKNESS_2026_12_29 frames extra 3794-3817 (dk22_* Darkness) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.488.0"',
          '#define VERSAO_JOGO "0.489.0" /* TRIPLO22_DARKNESS_2026_12_29: '
          'atlas novo extra_darkness16 (24 poses dk22_* do Darkness '
          'preparacao/volta de max/andar/tonto/cair/esquiva/virar_agachado/descer/pouso/pouso_andar/pouso_agachado/entrar_guarda_agachado/impacto_guarda_agachado, vizinhos declarados clips proprios esgotados, cadeia atlas Gil13 corrigida) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Darkness 552->576; '
          'Jhonatan fora; local sem subir ainda, nao pronto */ /* 0.488.0')
    troca("if(frame<0)frame=0;if(frame>3793)frame=3793; /* TRIPLO21_PV_2026_12_29 */",
          "if(frame<0)frame=0;if(frame>3817)frame=3817; /* TRIPLO22_DARKNESS_2026_12_29 */")
    m = re.search(r"static const short EXTRA_EQ\[3488\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 3512
    src = (src[:m.start()] + f"static const short EXTRA_EQ[3512]="
           f"{{{eq_total}}};" + src[m.end():])
    src, nch = re.subn(r"frame<3722\?9:frame<3770\?7:11;", r"frame<3722?9:frame<3746?10:frame<3770?7:frame<3794?11:0;", src, count=1); assert nch == 1, "cadeia dono"
    src, nch = re.subn(r"frame<3722\?extraRafael13:frame<3770\?extraJao14:extraPv13;", r"frame<3722?extraRafael13:frame<3746?extraGil13:frame<3770?extraJao14:frame<3794?extraPv13:extraDarkness16;", src, count=1); assert nch == 1, "cadeia atlas"
    src, nch = re.subn(r"frame<3722\?frame-3698:frame<3770\?frame-3746:frame-3770;", r"frame<3722?frame-3698:frame<3746?frame-3722:frame<3770?frame-3746:frame<3794?frame-3770:frame-3794;", src, count=1); assert nch == 1, "cadeia indice"
    troca("static C2D_SpriteSheet extraPv13; /* TRIPLO21_PV_2026_12_29 */",
          "static C2D_SpriteSheet extraPv13; /* TRIPLO21_PV_2026_12_29 */\n"
          "static C2D_SpriteSheet extraDarkness16; /* TRIPLO22_DARKNESS_2026_12_29 */")
    troca(" /* TRIPLO21_PV_2026_12_29: pv21_* do PV so residente */\n"
          " if(quer&&atlasResidente[11]&&!extraPv13)\n"
          "  extraPv13=carregarAtlas(extra_pv13_t3x,\n"
          "   extra_pv13_t3x_size);\n"
          " else if(!quer&&extraPv13){\n"
          "  C2D_SpriteSheetFree(extraPv13);extraPv13=NULL;}",
          " /* TRIPLO21_PV_2026_12_29: pv21_* do PV so residente */\n"
          " if(quer&&atlasResidente[11]&&!extraPv13)\n"
          "  extraPv13=carregarAtlas(extra_pv13_t3x,\n"
          "   extra_pv13_t3x_size);\n"
          " else if(!quer&&extraPv13){\n"
          "  C2D_SpriteSheetFree(extraPv13);extraPv13=NULL;}\n"
          " /* TRIPLO22_DARKNESS_2026_12_29: dk22_* do Darkness so residente */\n"
          " if(quer&&atlasResidente[0]&&!extraDarkness16)\n"
          "  extraDarkness16=carregarAtlas(extra_darkness16_t3x,\n"
          "   extra_darkness16_t3x_size);\n"
          " else if(!quer&&extraDarkness16){\n"
          "  C2D_SpriteSheetFree(extraDarkness16);extraDarkness16=NULL;}")
    troca(" if(quem==11&&extraPv13){C2D_SpriteSheetFree(extraPv13);extraPv13=NULL;} /* TRIPLO21_PV_2026_12_29 */",
          " if(quem==11&&extraPv13){C2D_SpriteSheetFree(extraPv13);extraPv13=NULL;} /* TRIPLO21_PV_2026_12_29 */\n"
          " if(quem==0&&extraDarkness16){C2D_SpriteSheetFree(extraDarkness16);extraDarkness16=NULL;} /* TRIPLO22_DARKNESS_2026_12_29 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>3793)return; /* TRIPLO21_PV_2026_12_29 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>3817)return; /* TRIPLO22_DARKNESS_2026_12_29 */")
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
    print(f"3ds: 24 poses extra darkness16, gfx.zip {len(entradas)} "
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
    if "TRIPLO22_DARKNESS_2026_12_29" in src and manifesto_p.exists():
        print("r36s: POSE_XD22 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/guigo/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 3174, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[3103\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 3103, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 3174 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 3174, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XD22_" + pose[5:].upper()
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
        tela, fator = encaixar(MOB / "guigo/skin1" / f"{pose}.png",
                               molde, frac_ref)
        if tela.size != (bw, bh):
            tela = tela.resize((bw, bh), Image.LANCZOS)
        arq = "extra_" + pose + ".png"
        tela.save(destino / arq, optimize=True)
        registros.append({"pose": pose, "token": token,
                          "pose_idx": 3174 + i, "arquivo": arq,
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

    troca("#define NPOSE 3174 /* TRIPLO21_PV_2026_12_29: +24 poses pv21_* do PV */",
          "#define NPOSE 3198 /* TRIPLO22_DARKNESS_2026_12_29: "
          "+24 poses dk22_* do Darkness */")
    troca("POSE_XPV21_SAIR_GUARDA_VOLTA };",
          "POSE_XPV21_SAIR_GUARDA_VOLTA, /* TRIPLO22_DARKNESS_2026_12_29 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_pv21_sair_guarda_volta"\n};',
          '"extra_pv21_sair_guarda_volta",'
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
    troca("static const int BASE_B[3103]={",
          "static const int BASE_B[3127]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<3174?BASE_B[pose-71]:pose; /* TRIPLO21_PV_2026_12_29 */",
          "return pose>=71&&pose<3198?BASE_B[pose-71]:pose; /* TRIPLO22_DARKNESS_2026_12_29 */")
    troca("    case POSE_XPV21_SAIR_GUARDA_VOLTA: return !(ch==10);",
          "    case POSE_XPV21_SAIR_GUARDA_VOLTA: return !(ch==10);\n"
          "    /* TRIPLO22_DARKNESS_2026_12_29: POSE_XD22_* so no Darkness */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==0);")
    src = src.replace("#define TEX_MAX 3617 /* TRIPLO21_PV_2026_12_29: pior par 3174+443=3617 */",
                      "#define TEX_MAX 3641 /* TRIPLO22_DARKNESS_2026_12_29: pior par 3198+443=3641 */")
    src = src.replace("TEX_MAX!=3617", "TEX_MAX!=3641")
    src = src.replace("texTotal!=3617", "texTotal!=3641")
    src = src.replace("NPOSE+443!=3617", "NPOSE+443!=3641")
    src = src.replace("NCHAR*NPOSE!=34914", "NCHAR*NPOSE!=35178")
    src = src.replace("NPOSE!=3174", "NPOSE!=3198")
    src = src.replace("conta[0]!=3174", "conta[0]!=3198")
    src = src.replace("3174+443>TEX_MAX", "3198+443>TEX_MAX")
    src = src.replace("proprias+golpes+3103!=NPOSE", "proprias+golpes+3127!=NPOSE")
    src = src.replace("for(p2=2910;p2<NPOSE;p2++) /* TRIPLO21_PV_2026_12_29: cache enche teto 3617 */", "for(p2=2934;p2<NPOSE;p2++) /* TRIPLO22_DARKNESS_2026_12_29: cache enche teto 3641 */")
    src = src.replace('"2.376.0"', '"2.377.0"')
    src = src.replace("ultima!=3173", "ultima!=3197")
    src = src.replace("tHit!=20 /* TRIPLO21_PV_2026_12_29 pv21 impacto guarda base repetida", "tHit!=20 /* TRIPLO22_DARKNESS_2026_12_29 dk22 impacto guarda agachado base repetida, pino mantido */ /* TRIPLO21_PV_2026_12_29 pv21 impacto guarda base repetida")
    troca('#define VERSAO "2.377.0"',
          '#define VERSAO "2.377.0" /* TRIPLO22_DARKNESS_2026_12_29: '
          '24 poses dk22_* do Darkness viram POSE_XD22_* '
          'com PNG proprio guigo, token trocado em clip proprio/vizinho '
          '(declarados), Darkness 552->576, '
          'ticks/caixas intactos; Jhonatan fora; local '
          'sem subir ainda, nao pronto */')
    pass # espelho 443 mantido (Darkness ch=0)
    pass # conta[1]=443 mantido
    pass # loop c2 ja em 443
    main_p.write_text(src)
    man = {"data": "2026-12-29", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses POSE_XD22 do Darkness")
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
