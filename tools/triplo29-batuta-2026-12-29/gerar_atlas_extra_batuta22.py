"""Atlas extra batuta22 -- triplo29 Batuta 2026-12-29 (local, sem subir).
24 bt29_* em extra_batuta22 rgba5551 frames 5474-5497 FR_XB22, dono 1;
so par solo/selecao, fallback equivalente. Vizinhos declarados 3DS: especial/super no SUPER, empurrao no PRENSA,
derrota/bloquear no IDLE (clips proprios esgotados/inexistentes);
R36S clips proprios (especial no PUNHO). R36S NPOSE
4854->4878 POSE_XB29_* PNG proprio rodolpho, so-Batuta ch=1, espelho 587->611.
Ticks/caixas intactos, nada apagado, Sombra sem duplicar. 85%/15%."""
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

# (pose, clip 3DS, clip R36S) vizinhos declarados
POSES = [
 ("bt29_soco_prep", "CLIP_BATUTA_SOCO_TICK_Q", "CLIP_SOCO_BATUTA"),
 ("bt29_soco_volta", "CLIP_BATUTA_SOCO_TICK_Q", "CLIP_SOCO_BATUTA"),
 ("bt29_chute_prep", "CLIP_BATUTA_CHUTE_TICK_Q", "CLIP_CHUTE_BATUTA"),
 ("bt29_chute_volta", "CLIP_BATUTA_CHUTE_TICK_Q", "CLIP_CHUTE_BATUTA"),
 ("bt29_sismico_prep", "CLIP_BATUTA_PUNHO_TICK_Q", "CLIP_PUNHO_BATUTA"),
 ("bt29_sismico_volta", "CLIP_BATUTA_PUNHO_TICK_Q", "CLIP_PUNHO_BATUTA"),
 ("bt29_especial_prep", "CLIP_BATUTA_SUPER_TICK_Q", "CLIP_PUNHO_BATUTA"),
 ("bt29_especial_volta", "CLIP_BATUTA_SUPER_TICK_Q", "CLIP_PUNHO_BATUTA"),
 ("bt29_super_prep", "CLIP_BATUTA_SUPER_TICK_Q", "CLIP_SUPER_BATUTA"),
 ("bt29_super_volta", "CLIP_BATUTA_SUPER_TICK_Q", "CLIP_SUPER_BATUTA"),
 ("bt29_empurrao_prep", "CLIP_BATUTA_PRENSA_TICK_Q", "CLIP_CD_BATUTA"),
 ("bt29_empurrao_volta", "CLIP_BATUTA_PRENSA_TICK_Q", "CLIP_CD_BATUTA"),
 ("bt29_taunt_prep", "CLIP_BATUTA_TAUNT_TICK_Q", "CLIP_TAUNT_BATUTA"),
 ("bt29_taunt_volta", "CLIP_BATUTA_TAUNT_TICK_Q", "CLIP_TAUNT_BATUTA"),
 ("bt29_vitoria_prep", "CLIP_BATUTA_VITORIA_TICK_Q", "CLIP_VITORIA_BATUTA"),
 ("bt29_vitoria_volta", "CLIP_BATUTA_VITORIA_TICK_Q", "CLIP_VITORIA_BATUTA"),
 ("bt29_derrota_prep", "CLIP_BATUTA_IDLE_TICK_Q", "CLIP_DERROTA_BATUTA"),
 ("bt29_derrota_volta", "CLIP_BATUTA_IDLE_TICK_Q", "CLIP_DERROTA_BATUTA"),
 ("bt29_bloquear_prep", "CLIP_BATUTA_IDLE_TICK_Q", "CLIP_BLOQUEAR_BATUTA"),
 ("bt29_bloquear_volta", "CLIP_BATUTA_IDLE_TICK_Q", "CLIP_BLOQUEAR_BATUTA"),
 ("bt29_tonto_prep", "CLIP_BATUTA_TONTO_TICK_Q", "CLIP_TONTO_BATUTA"),
 ("bt29_tonto_volta", "CLIP_BATUTA_TONTO_TICK_Q", "CLIP_TONTO_BATUTA"),
 ("bt29_max_prep", "CLIP_BATUTA_MAX_TICK_Q", "CLIP_MAX_BATUTA"),
 ("bt29_max_volta", "CLIP_BATUTA_MAX_TICK_Q", "CLIP_MAX_BATUTA"),
]
FRAME0 = 5474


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
    if "TRIPLO29_BATUTA_2026_12_29" in src and manifesto_p.exists():
        print("3ds: atlas extra batuta22 ja aplicado (idempotente)")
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
        tela, fator = encaixar(MOB / "rodolpho/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_batuta22_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_batuta22.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_batuta22_t3x.h").write_text(
        "/* stub atlas extra_batuta22 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_batuta22_t3x[]={0};\n"
        "static const unsigned int extra_batuta22_t3x_size=1;\n")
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
        novo = f"FR_XB22_{i:02d}"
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

    troca('#include "extra_darkness22_t3x.h" /* TRIPLO29_DARKNESS_2026_12_29 */',
          '#include "extra_darkness22_t3x.h" /* TRIPLO29_DARKNESS_2026_12_29 */\n'
          '#include "extra_batuta22_t3x.h" /* TRIPLO29_BATUTA_2026_12_29 */')
    defs = [f"#define FR_XB22_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XD22_23 5473",
          "#define FR_XD22_23 5473\n"
          "/* TRIPLO29_BATUTA_2026_12_29 frames extra 5474-5497 (bt29_* Batuta) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.558.0"',
          '#define VERSAO_JOGO "0.559.0" /* TRIPLO29_BATUTA_2026_12_29: '
          'atlas novo extra_batuta22 (24 poses bt29_* do Batuta '
          'prep/volta de soco/chute/sismico/especial/super/empurrao/taunt/vitoria/derrota/bloquear/tonto/max, vizinhos declarados no manifesto) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Batuta 696->720 derivados zerados; '
          'Jhonatan fora; local sem subir ainda, nao pronto */ /* 0.558.0')
    troca("if(frame<0)frame=0;if(frame>5473)frame=5473; /* TRIPLO29_DARKNESS_2026_12_29 */",
          "if(frame<0)frame=0;if(frame>5497)frame=5497; /* TRIPLO29_BATUTA_2026_12_29 */")
    m = re.search(r"static const short EXTRA_EQ\[5168\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 5192
    src = (src[:m.start()] + f"static const short EXTRA_EQ[5192]="
           f"{{{eq_total}}};" + src[m.end():])
    src, nch = re.subn(r"frame<5426\?7:frame<5450\?11:0;", r"frame<5426?7:frame<5450?11:frame<5474?0:1;", src, count=1); assert nch == 1, "cadeia"
    src, nch = re.subn(r"frame<5426\?extraJao20:frame<5450\?extraPv19:extraDarkness22;", r"frame<5426?extraJao20:frame<5450?extraPv19:frame<5474?extraDarkness22:extraBatuta22;", src, count=1); assert nch == 1, "cadeia atlas"
    src, nch = re.subn(r"frame<5426\?frame-5402:frame<5450\?frame-5426:frame-5450;", r"frame<5426?frame-5402:frame<5450?frame-5426:frame<5474?frame-5450:frame-5474;", src, count=1); assert nch == 1, "cadeia indice"
    troca("static C2D_SpriteSheet extraDarkness22; /* TRIPLO29_DARKNESS_2026_12_29 */",
          "static C2D_SpriteSheet extraDarkness22; /* TRIPLO29_DARKNESS_2026_12_29 */\n"
          "static C2D_SpriteSheet extraBatuta22; /* TRIPLO29_BATUTA_2026_12_29 */")
    troca(" /* TRIPLO29_DARKNESS_2026_12_29: dk29_* do Darkness so residente */\n"
          " if(quer&&atlasResidente[0]&&!extraDarkness22)\n"
          "  extraDarkness22=carregarAtlas(extra_darkness22_t3x,\n"
          "   extra_darkness22_t3x_size);\n"
          " else if(!quer&&extraDarkness22){\n"
          "  C2D_SpriteSheetFree(extraDarkness22);extraDarkness22=NULL;}",
          " /* TRIPLO29_DARKNESS_2026_12_29: dk29_* do Darkness so residente */\n"
          " if(quer&&atlasResidente[0]&&!extraDarkness22)\n"
          "  extraDarkness22=carregarAtlas(extra_darkness22_t3x,\n"
          "   extra_darkness22_t3x_size);\n"
          " else if(!quer&&extraDarkness22){\n"
          "  C2D_SpriteSheetFree(extraDarkness22);extraDarkness22=NULL;}\n"
          " /* TRIPLO29_BATUTA_2026_12_29: bt29_* do Batuta so residente */\n"
          " if(quer&&atlasResidente[1]&&!extraBatuta22)\n"
          "  extraBatuta22=carregarAtlas(extra_batuta22_t3x,\n"
          "   extra_batuta22_t3x_size);\n"
          " else if(!quer&&extraBatuta22){\n"
          "  C2D_SpriteSheetFree(extraBatuta22);extraBatuta22=NULL;}")
    troca(" if(quem==0&&extraDarkness22){C2D_SpriteSheetFree(extraDarkness22);extraDarkness22=NULL;} /* TRIPLO29_DARKNESS_2026_12_29 */",
          " if(quem==0&&extraDarkness22){C2D_SpriteSheetFree(extraDarkness22);extraDarkness22=NULL;} /* TRIPLO29_DARKNESS_2026_12_29 */\n"
          " if(quem==1&&extraBatuta22){C2D_SpriteSheetFree(extraBatuta22);extraBatuta22=NULL;} /* TRIPLO29_BATUTA_2026_12_29 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>5473)return; /* TRIPLO29_DARKNESS_2026_12_29 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>5497)return; /* TRIPLO29_BATUTA_2026_12_29 */")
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
    print(f"3ds: 24 poses extra batuta22, gfx.zip {len(entradas)} "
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
    if "TRIPLO29_BATUTA_2026_12_29" in src and manifesto_p.exists():
        print("r36s: POSE_XB29 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/rodolpho/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 4854, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[4783]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 4783, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 4854 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 4854, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XB29_" + pose[5:].upper()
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
        tela, fator = encaixar(MOB / "rodolpho/skin1" / f"{pose}.png",
                               molde, frac_ref)
        if tela.size != (bw, bh):
            tela = tela.resize((bw, bh), Image.LANCZOS)
        arq = "extra_" + pose + ".png"
        tela.save(destino / arq, optimize=True)
        registros.append({"pose": pose, "token": token,
                          "pose_idx": 4854 + i, "arquivo": arq,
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

    troca("#define NPOSE 4854 /* TRIPLO29_DARKNESS_2026_12_29: +24 poses dk29_* do Darkness */",
          "#define NPOSE 4878 /* TRIPLO29_BATUTA_2026_12_29: "
          "+24 poses bt29_* do Batuta */")
    troca("POSE_XD29_MAX_VOLTA_GARRAS };",
          "POSE_XD29_MAX_VOLTA_GARRAS, /* TRIPLO29_BATUTA_2026_12_29 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_dk29_max_volta_garras"\n};',
          '"extra_dk29_max_volta_garras",'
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
    troca("static const int BASE_B[4783]={",
          "static const int BASE_B[4807]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<4854?BASE_B[pose-71]:pose; /* TRIPLO29_DARKNESS_2026_12_29 */",
          "return pose>=71&&pose<4878?BASE_B[pose-71]:pose; /* TRIPLO29_BATUTA_2026_12_29 */")
    troca("    case POSE_XD29_MAX_VOLTA_GARRAS: return !(ch==0);",
          "    case POSE_XD29_MAX_VOLTA_GARRAS: return !(ch==0);\n"
          "    /* TRIPLO29_BATUTA_2026_12_29: POSE_XB29_* so no Batuta */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==1);")
    src = src.replace("#define TEX_MAX 5465 /* TRIPLO29_DARKNESS_2026_12_29: pior par 4854+611=5465 */",
                      "#define TEX_MAX 5489 /* TRIPLO29_BATUTA_2026_12_29: pior par 4878+611=5489 */ /* TRIPLO29_DARKNESS_2026_12_29: pior par 4854+611=5465 */",1)
    src = src.replace("TEX_MAX!=5465", "TEX_MAX!=5489")
    src = src.replace("texTotal!=5465", "texTotal!=5489")
    src = src.replace("NPOSE+611!=5465", "NPOSE+611!=5489")
    src = src.replace("NCHAR*NPOSE!=53394", "NCHAR*NPOSE!=53658")
    src = src.replace("NPOSE!=4854", "NPOSE!=4878")
    src = src.replace("ultima!=4853 /* TRIPLO29_DARKNESS_2026_12_29 */", "ultima!=4877 /* TRIPLO29_BATUTA_2026_12_29 */")
    src = src.replace("conta[0]!=4854", "conta[0]!=4878")
    src = src.replace("espelho Batuta: 587 com arquivo", "espelho Batuta: 611 com arquivo")
    src = src.replace("conta[0]!=587) ok=0; /* espelho Batuta: 611", "conta[0]!=611) ok=0; /* espelho Batuta: 611")
    src = src.replace("4782+611>TEX_MAX", "4806+611>TEX_MAX")
    src = src.replace("proprias+golpes+4783!=NPOSE", "proprias+golpes+4807!=NPOSE")
    src = src.replace("for(p2=4422;p2<NPOSE;p2++) /* TRIPLO29_DARKNESS_2026_12_29: cache enche teto 5465 (inicio 4398->4422, espelho maximo segue 611) */", "for(p2=4446;p2<NPOSE;p2++) /* TRIPLO29_BATUTA_2026_12_29: cache enche teto 5489 (inicio 4422->4446, espelho maximo segue 611) */")
    src = src.replace('"2.446.0"', '"2.447.0"')
    troca('#define VERSAO "2.447.0"',
          '#define VERSAO "2.447.0" /* TRIPLO29_BATUTA_2026_12_29: '
          '24 poses bt29_* do Batuta viram POSE_XB29_* '
          'com PNG proprio rodolpho, token trocado nos clips proprios declarados, Batuta 696->720 derivados zerados, so-Batuta ch=1, espelho 587->611, '
          'ticks/caixas intactos; Jhonatan fora; local '
          'sem subir ainda, nao pronto */')
    main_p.write_text(src)
    man = {"data": "2026-12-29", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses POSE_XB29 do Batuta")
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
