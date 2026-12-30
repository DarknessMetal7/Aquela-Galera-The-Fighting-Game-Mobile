"""Atlas extra jao13 -- triplo20 Jao Sequela 2026-12-28 (local, sem subir).
24 j20_* em extra_jao13 rgba5551 frames 3482-3505 FR_XJ13, dono 7;
so par solo/selecao, fallback equivalente. R36S NPOSE 2862->2886
POSE_XJ20_* PNG proprio joao-sequela. Clips proprios/genericos/vizinhos declarados. Ticks/caixas intactos, nada apagado, copia sem
duplicar. 76%/24%, Jhonatan fora."""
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

# (pose, clip 3DS, clip R36S); proprios Gil onde ha, genericos DARK/vizinhos declarados onde clip proprio nao existe/esgotar
POSES = [
 ('j20_max_prep', 'CLIP_DARK_ENTRADA_TICK_Q', 'CLIP_TAUNT_JAO'), # max generico esgotou 3DS, vizinho taunt declarado
 ('j20_max_volta', 'CLIP_DARK_ENTRADA_TICK_Q', 'CLIP_TAUNT_JAO'),
 ('j20_andar_prep', 'CLIP_DARK_ENTRADA_TICK_Q', 'CLIP_TAUNT_JAO'), # R36S andar fora do ciclo, vizinho proprio declarado
 ('j20_andar_volta', 'CLIP_DARK_ENTRADA_TICK_Q', 'CLIP_TAUNT_JAO'),
 ('j20_bloquear_prep', 'CLIP_DARK_IDLE_TICK_Q', 'CLIP_TAUNT_JAO'),
 ('j20_bloquear_volta', 'CLIP_DARK_IDLE_TICK_Q', 'CLIP_TAUNT_JAO'),
 ('j20_bloquear_agachado_prep', 'CLIP_JAO_BLOQUEAR_AGACH_TICK_Q', 'CLIP_APANHAR_BAIXO_DARK'),
 ('j20_bloquear_agachado_volta', 'CLIP_JAO_BLOQUEAR_AGACH_TICK_Q', 'CLIP_APANHAR_BAIXO_DARK'),
 ('j20_agachar_prep', 'CLIP_DARK_APANH_AGACH_TICK_Q', 'CLIP_TONTO_JAO'),
 ('j20_agachar_volta', 'CLIP_DARK_APANH_AGACH_TICK_Q', 'CLIP_TONTO_JAO'),
 ('j20_levantar_prep', 'CLIP_JAO_LEVANTAR_TICK_Q', 'CLIP_VITORIA_JAO'),
 ('j20_levantar_volta', 'CLIP_JAO_LEVANTAR_TICK_Q', 'CLIP_VITORIA_JAO'),
 ('j20_rec_aerea_prep', 'CLIP_DARK_APANH_AR_TICK_Q', 'CLIP_TONTO_JAO'),
 ('j20_rec_aerea_volta', 'CLIP_DARK_APANH_AR_TICK_Q', 'CLIP_TONTO_JAO'),
 ('j20_virar_corrida_prep', 'CLIP_JAO_ESQUIVA_TICK_Q', 'CLIP_TAUNT_JAO'),
 ('j20_virar_corrida_volta', 'CLIP_JAO_ESQUIVA_TICK_Q', 'CLIP_TAUNT_JAO'),
 ('j20_descer_defesa_prep', 'CLIP_DARK_IDLE_TICK_Q', 'CLIP_TONTO_JAO'),
 ('j20_descer_defesa_volta', 'CLIP_DARK_IDLE_TICK_Q', 'CLIP_TONTO_JAO'),
 ('j20_subir_defesa_prep', 'CLIP_DARK_IDLE_TICK_Q', 'CLIP_TAUNT_JAO'),
 ('j20_subir_defesa_volta', 'CLIP_DARK_IDLE_TICK_Q', 'CLIP_TAUNT_JAO'),
 ('j20_pouso_corrida_prep', 'CLIP_JAO_ESQUIVA_TICK_Q', 'CLIP_TAUNT_JAO'),
 ('j20_pouso_corrida_volta', 'CLIP_JAO_ESQUIVA_TICK_Q', 'CLIP_TAUNT_JAO'),
 ('j20_sair_guarda_agachado_prep', 'CLIP_DARK_APANH_AGACH_TICK_Q', 'CLIP_APANHAR_BAIXO_DARK'),
 ('j20_sair_guarda_agachado_volta', 'CLIP_DARK_APANH_AGACH_TICK_Q', 'CLIP_APANHAR_BAIXO_DARK'),
]
FRAME0 = 3482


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
    if "TRIPLO20_JAO_2026_12_28" in src and manifesto_p.exists():
        print("3ds: atlas extra jao13 ja aplicado (idempotente)")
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
        arq = f"extra_jao13_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_jao13.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_jao13_t3x.h").write_text(
        "/* stub atlas extra_jao13 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_jao13_t3x[]={0};\n"
        "static const unsigned int extra_jao13_t3x_size=1;\n")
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
        novo = f"FR_XJ13_{i:02d}"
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

    troca('#include "extra_gil12_t3x.h" /* TRIPLO20_GIL_2026_12_28 */',
          '#include "extra_gil12_t3x.h" /* TRIPLO20_GIL_2026_12_28 */\n'
          '#include "extra_jao13_t3x.h" /* TRIPLO20_JAO_2026_12_28 */')
    defs = [f"#define FR_XJ13_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XG12_23 3481",
          "#define FR_XG12_23 3481\n"
          "/* TRIPLO20_JAO_2026_12_28 frames extra 3482-3505 (j20_* Jao) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.475.0"',
          '#define VERSAO_JOGO "0.476.0" /* TRIPLO20_JAO_2026_12_28: '
          'atlas novo extra_jao13 (24 poses j20_* do Jao Sequela '
          'preparacao/volta de max/andar/bloquear/bloquear_agachado/agachar/levantar/rec_aerea/virar_corrida/descer_defesa/subir_defesa/pouso_corrida/sair_guarda_agachado, vizinhos declarados) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Jao 456->480; '
          'Jhonatan fora; local sem subir ainda, nao pronto */ /* 0.475.0')
    troca("if(frame<0)frame=0;if(frame>3481)frame=3481; /* TRIPLO20_GIL_2026_12_28 */",
          "if(frame<0)frame=0;if(frame>3505)frame=3505; /* TRIPLO20_JAO_2026_12_28 */")
    m = re.search(r"static const short EXTRA_EQ\[3176\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 3200
    src = (src[:m.start()] + f"static const short EXTRA_EQ[3200]="
           f"{{{eq_total}}};" + src[m.end():])
    src, nch = re.subn(r"(frame<3458\?9:)10;", r"\g<1>frame<3482?10:7;", src, count=1); assert nch == 1, "cadeia dono"
    src, nch = re.subn(r"(frame<3458\?extraRafael12:)extraGil12;", r"\g<1>frame<3482?extraGil12:extraJao13;", src, count=1); assert nch == 1, "cadeia atlas"
    src, nch = re.subn(r"(frame<3458\?frame-3434:)frame-3458;", r"\g<1>frame<3482?frame-3458:frame-3482;", src, count=1); assert nch == 1, "cadeia indice"
    troca("static C2D_SpriteSheet extraGil12; /* TRIPLO20_GIL_2026_12_28 */",
          "static C2D_SpriteSheet extraGil12; /* TRIPLO20_GIL_2026_12_28 */\n"
          "static C2D_SpriteSheet extraJao13; /* TRIPLO20_JAO_2026_12_28 */")
    troca(" /* TRIPLO20_GIL_2026_12_28: gl20_* do Gil so residente */\n"
          " if(quer&&atlasResidente[10]&&!extraGil12)\n"
          "  extraGil12=carregarAtlas(extra_gil12_t3x,\n"
          "   extra_gil12_t3x_size);\n"
          " else if(!quer&&extraGil12){\n"
          "  C2D_SpriteSheetFree(extraGil12);extraGil12=NULL;}",
          " /* TRIPLO20_GIL_2026_12_28: gl20_* do Gil so residente */\n"
          " if(quer&&atlasResidente[10]&&!extraGil12)\n"
          "  extraGil12=carregarAtlas(extra_gil12_t3x,\n"
          "   extra_gil12_t3x_size);\n"
          " else if(!quer&&extraGil12){\n"
          "  C2D_SpriteSheetFree(extraGil12);extraGil12=NULL;}\n"
          " /* TRIPLO20_JAO_2026_12_28: j20_* do Jao so residente */\n"
          " if(quer&&atlasResidente[7]&&!extraJao13)\n"
          "  extraJao13=carregarAtlas(extra_jao13_t3x,\n"
          "   extra_jao13_t3x_size);\n"
          " else if(!quer&&extraJao13){\n"
          "  C2D_SpriteSheetFree(extraJao13);extraJao13=NULL;}")
    troca(" if(quem==10&&extraGil12){C2D_SpriteSheetFree(extraGil12);extraGil12=NULL;} /* TRIPLO20_GIL_2026_12_28 */",
          " if(quem==10&&extraGil12){C2D_SpriteSheetFree(extraGil12);extraGil12=NULL;} /* TRIPLO20_GIL_2026_12_28 */\n"
          " if(quem==7&&extraJao13){C2D_SpriteSheetFree(extraJao13);extraJao13=NULL;} /* TRIPLO20_JAO_2026_12_28 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>3481)return; /* TRIPLO20_GIL_2026_12_28 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>3505)return; /* TRIPLO20_JAO_2026_12_28 */")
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
    man = {"data": "2026-12-28", "plataforma": "3ds", "total": 24,
           "gfx_entradas": len(entradas), "gfx_bytes": len(dados),
           "gfx_sha256": sha, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"3ds: 24 poses extra jao13, gfx.zip {len(entradas)} "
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
    if "TRIPLO20_JAO_2026_12_28" in src and manifesto_p.exists():
        print("r36s: POSE_XJ20 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/joao-sequela/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 2862, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[2791\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 2791, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 2862 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 2862, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XGL20_" + pose[5:].upper()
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
                          "pose_idx": 2862 + i, "arquivo": arq,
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

    troca("#define NPOSE 2862 /* TRIPLO20_GIL_2026_12_28: +24 poses gl20_* do Gil */",
          "#define NPOSE 2886 /* TRIPLO20_JAO_2026_12_28: "
          "+24 poses j20_* do Jao */")
    troca("POSE_XGL20_SAIR_GUARDA_AGACHADO_VOLTA };",
          "POSE_XGL20_SAIR_GUARDA_AGACHADO_VOLTA, /* TRIPLO20_JAO_2026_12_28 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_gl20_sair_guarda_agachado_volta"\n};',
          '"extra_gl20_sair_guarda_agachado_volta",'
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
    troca("static const int BASE_B[2791]={",
          "static const int BASE_B[2815]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<2862?BASE_B[pose-71]:pose; /* TRIPLO20_GIL_2026_12_28 */",
          "return pose>=71&&pose<2886?BASE_B[pose-71]:pose; /* TRIPLO20_JAO_2026_12_28 */")
    troca("    case POSE_XGL20_SAIR_GUARDA_AGACHADO_VOLTA: return !(ch==9);",
          "    case POSE_XGL20_SAIR_GUARDA_AGACHADO_VOLTA: return !(ch==9);\n"
          "    /* TRIPLO20_JAO_2026_12_28: POSE_XJ20_* so no Jao */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==6);")
    src = src.replace("#define TEX_MAX 3281 /* TRIPLO20_GIL_2026_12_28: pior par 2862+419=3281 */",
                      "#define TEX_MAX 3305 /* TRIPLO20_JAO_2026_12_28: pior par 2886+419=3305 */")
    src = src.replace("TEX_MAX!=3281", "TEX_MAX!=3305")
    src = src.replace("texTotal!=3281", "texTotal!=3305")
    src = src.replace("NPOSE+419!=3281", "NPOSE+419!=3305")
    src = src.replace("NCHAR*NPOSE!=31482", "NCHAR*NPOSE!=31746")
    src = src.replace("NPOSE!=2862", "NPOSE!=2886")
    src = src.replace("conta[0]!=2862", "conta[0]!=2886")
    src = src.replace("2862+419>TEX_MAX", "2886+419>TEX_MAX")
    src = src.replace("proprias+golpes+2791!=NPOSE", "proprias+golpes+2815!=NPOSE")
    src = src.replace("for(p2=2622;p2<NPOSE;p2++) /* TRIPLO20_GIL_2026_12_28: cache enche teto 3281 */", "for(p2=2646;p2<NPOSE;p2++) /* TRIPLO20_JAO_2026_12_28: cache enche teto 3305 */")
    src = src.replace('"2.363.0"', '"2.364.0"')
    src = src.replace("ultima!=2861", "ultima!=2885")
    src = src.replace("tHit!=20 /* TRIPLO20_GIL_2026_12_28 gl20 bloquear base repetida, pino mantido */", "tHit!=20 /* TRIPLO20_JAO_2026_12_28 j20 bloquear base repetida, pino mantido */ /* TRIPLO20_GIL_2026_12_28 gl20 bloquear base repetida, pino mantido */")
    troca('#define VERSAO "2.364.0"',
          '#define VERSAO "2.364.0" /* TRIPLO20_JAO_2026_12_28: '
          '24 poses j20_* do Jao viram POSE_XJ20_* '
          'com PNG proprio joao-sequela, token trocado em clip proprio/vizinho '
          '(declarados), Jao 456->480, '
          'ticks/caixas intactos; Jhonatan fora; local '
          'sem subir ainda, nao pronto */')
    pass # espelho 419 mantido (Jao ch=6)
    pass # conta[1]=419 mantido
    pass # loop c2 ja em 419
    main_p.write_text(src)
    man = {"data": "2026-12-28", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses POSE_XJ20 do Jao")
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
