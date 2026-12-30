"""Atlas extra mushi16 -- triplo24 Mushi 2026-12-29 (local, sem subir).
24 mu24_* em extra_mushi16 rgba5551 frames 4442-4465 FR_XMU16, dono 4;
so par solo/selecao, fallback equivalente. R36S NPOSE 3822->3846
POSE_XMU24_* PNG proprio mushi, espelho 515. Clips proprios/vizinhos declarados. Ticks/caixas intactos, nada apagado, copia sem
duplicar. 80%/20%, Jhonatan fora."""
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
 ("mu24_palma_judo_prep", "CLIP_MUSHI_SOCO_TICK_Q", "CLIP_SOCO_MUSHI"),
 ("mu24_palma_judo_volta", "CLIP_MUSHI_SOCO_TICK_Q", "CLIP_SOCO_MUSHI"),
 ("mu24_palma_baixa_prep", "CLIP_MUSHI_AGACHAR_TICK_Q", "CLIP_SOCO_BAIXO_MUSHI"),
 ("mu24_palma_baixa_volta", "CLIP_MUSHI_AGACHAR_TICK_Q", "CLIP_SOCO_BAIXO_MUSHI"),
 ("mu24_rasteira_judo_prep", "CLIP_MUSHI_AGACHAR_TICK_Q", "CLIP_CHUTE_BAIXO_MUSHI"),
 ("mu24_rasteira_judo_volta", "CLIP_MUSHI_AGACHAR_TICK_Q", "CLIP_CHUTE_BAIXO_MUSHI"),
 ("mu24_avanco_agarrao_prep", "CLIP_MUSHI_AGARRAO_TICK_Q", "CLIP_AGARRAO_MUSHI"),
 ("mu24_avanco_agarrao_volta", "CLIP_MUSHI_AGARRAO_TICK_Q", "CLIP_AGARRAO_MUSHI"),
 ("mu24_entrada_prep", "CLIP_MUSHI_ENTRADA_TICK_Q", "CLIP_ENTRADA_MUSHI"),
 ("mu24_entrada_volta", "CLIP_MUSHI_ENTRADA_TICK_Q", "CLIP_ENTRADA_MUSHI"),
 ("mu24_taunt_prep", "CLIP_MUSHI_TAUNT_TICK_Q", "CLIP_TAUNT_MUSHI"),
 ("mu24_taunt_volta", "CLIP_MUSHI_TAUNT_TICK_Q", "CLIP_TAUNT_MUSHI"),
 ("mu24_max_prep", "CLIP_MUSHI_MAX_TICK_Q", "CLIP_MAX_MUSHI"),
 ("mu24_max_volta", "CLIP_MUSHI_MAX_TICK_Q", "CLIP_MAX_MUSHI"),
 ("mu24_andar_prep", "CLIP_MUSHI_ANDAR_TICK_Q", "CLIP_ANDAR_MUSHI"),
 ("mu24_andar_volta", "CLIP_MUSHI_ANDAR_TICK_Q", "CLIP_ANDAR_MUSHI"),
 ("mu24_correr_prep", "CLIP_MUSHI_CORRER_TICK_Q", "CLIP_CORRER_MUSHI"),
 ("mu24_correr_volta", "CLIP_MUSHI_CORRER_TICK_Q", "CLIP_CORRER_MUSHI"),
 ("mu24_pular_prep", "CLIP_MUSHI_PULAR_TICK_Q", "CLIP_PULO_MUSHI"),
 ("mu24_pular_volta", "CLIP_MUSHI_PULAR_TICK_Q", "CLIP_PULO_MUSHI"),
 ("mu24_apanhar_prep", "CLIP_MUSHI_APANHAR_TICK_Q", "CLIP_APANHAR_MUSHI"),
 ("mu24_apanhar_volta", "CLIP_MUSHI_APANHAR_TICK_Q", "CLIP_APANHAR_MUSHI"),
 ("mu24_esquiva_prep", "CLIP_MUSHI_ESQUIVA_TICK_Q", "CLIP_ESQUIVA_MUSHI"),
 ("mu24_esquiva_volta", "CLIP_MUSHI_ESQUIVA_TICK_Q", "CLIP_ESQUIVA_MUSHI"),
]
FRAME0 = 4442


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
    if "TRIPLO24_MUSHI_2026_12_29" in src and manifesto_p.exists():
        print("3ds: atlas extra mushi16 ja aplicado (idempotente)")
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
        tela, fator = encaixar(MOB / "mushi/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_mushi16_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_mushi16.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_mushi16_t3x.h").write_text(
        "/* stub atlas extra_mushi16 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_mushi16_t3x[]={0};\n"
        "static const unsigned int extra_mushi16_t3x_size=1;\n")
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
        novo = f"FR_XMU16_{i:02d}"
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

    troca('#include "extra_piu17_t3x.h" /* TRIPLO24_PIU_2026_12_29 */',
          '#include "extra_piu17_t3x.h" /* TRIPLO24_PIU_2026_12_29 */\n'
          '#include "extra_mushi16_t3x.h" /* TRIPLO24_MUSHI_2026_12_29 */')
    defs = [f"#define FR_XMU16_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XP17_23 4441",
          "#define FR_XP17_23 4441\n"
          "/* TRIPLO24_MUSHI_2026_12_29 frames extra 4442-4465 (mu24_* Mushi) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.515.0"',
          '#define VERSAO_JOGO "0.516.0" /* TRIPLO24_MUSHI_2026_12_29: '
          'atlas novo extra_mushi16 (24 poses mu24_* do Mushi '
          'preparacao/volta de palma_judo/palma_baixa/rasteira_judo/avanco_agarrao/entrada/taunt/max/andar/correr/pular/apanhar/esquiva, vizinhos declarados) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Mushi 552->576 blend 0; '
          'Jhonatan fora; local sem subir ainda, nao pronto */ /* 0.515.0')
    troca("if(frame<0)frame=0;if(frame>4441)frame=4441; /* TRIPLO24_PIU_2026_12_29 */",
          "if(frame<0)frame=0;if(frame>4465)frame=4465; /* TRIPLO24_MUSHI_2026_12_29 */")
    m = re.search(r"static const short EXTRA_EQ\[4136\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 4160
    src = (src[:m.start()] + f"static const short EXTRA_EQ[4160]="
           f"{{{eq_total}}};" + src[m.end():])
    src, nch = re.subn(r"frame<4346\?0:frame<4370\?1:frame<4394\?2:frame<4418\?5:3;", r"frame<4346?0:frame<4370?1:frame<4394?2:frame<4418?5:frame<4442?3:4;", src, count=1); assert nch == 1, "cadeia dono"
    src, nch = re.subn(r"frame<4346\?extraDarkness18:frame<4370\?extraBatuta18:frame<4394\?extraNuscas16:frame<4418\?extraAlex17:extraPiu17;", r"frame<4346?extraDarkness18:frame<4370?extraBatuta18:frame<4394?extraNuscas16:frame<4418?extraAlex17:frame<4442?extraPiu17:extraMushi16;", src, count=1); assert nch == 1, "cadeia atlas"
    src, nch = re.subn(r"frame<4346\?frame-4322:frame<4370\?frame-4346:frame<4394\?frame-4370:frame<4418\?frame-4394:frame-4418;", r"frame<4346?frame-4322:frame<4370?frame-4346:frame<4394?frame-4370:frame<4418?frame-4394:frame<4442?frame-4418:frame-4442;", src, count=1); assert nch == 1, "cadeia indice"
    troca("static C2D_SpriteSheet extraPiu17; /* TRIPLO24_PIU_2026_12_29 */",
          "static C2D_SpriteSheet extraPiu17; /* TRIPLO24_PIU_2026_12_29 */\n"
          "static C2D_SpriteSheet extraMushi16; /* TRIPLO24_MUSHI_2026_12_29 */")
    troca(" /* TRIPLO24_PIU_2026_12_29: p24_* do Piu so residente */\n"
          " if(quer&&atlasResidente[3]&&!extraPiu17)\n"
          "  extraPiu17=carregarAtlas(extra_piu17_t3x,\n"
          "   extra_piu17_t3x_size);\n"
          " else if(!quer&&extraPiu17){\n"
          "  C2D_SpriteSheetFree(extraPiu17);extraPiu17=NULL;}",
          " /* TRIPLO24_PIU_2026_12_29: p24_* do Piu so residente */\n"
          " if(quer&&atlasResidente[3]&&!extraPiu17)\n"
          "  extraPiu17=carregarAtlas(extra_piu17_t3x,\n"
          "   extra_piu17_t3x_size);\n"
          " else if(!quer&&extraPiu17){\n"
          "  C2D_SpriteSheetFree(extraPiu17);extraPiu17=NULL;}\n"
          " /* TRIPLO24_MUSHI_2026_12_29: mu24_* do Mushi so residente */\n"
          " if(quer&&atlasResidente[4]&&!extraMushi16)\n"
          "  extraMushi16=carregarAtlas(extra_mushi16_t3x,\n"
          "   extra_mushi16_t3x_size);\n"
          " else if(!quer&&extraMushi16){\n"
          "  C2D_SpriteSheetFree(extraMushi16);extraMushi16=NULL;}")
    troca(" if(quem==3&&extraPiu17){C2D_SpriteSheetFree(extraPiu17);extraPiu17=NULL;} /* TRIPLO24_PIU_2026_12_29 */",
          " if(quem==3&&extraPiu17){C2D_SpriteSheetFree(extraPiu17);extraPiu17=NULL;} /* TRIPLO24_PIU_2026_12_29 */\n"
          " if(quem==4&&extraMushi16){C2D_SpriteSheetFree(extraMushi16);extraMushi16=NULL;} /* TRIPLO24_MUSHI_2026_12_29 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>4441)return; /* TRIPLO24_PIU_2026_12_29 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>4465)return; /* TRIPLO24_MUSHI_2026_12_29 */")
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
    print(f"3ds: 24 poses extra mushi16, gfx.zip {len(entradas)} "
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
    if "TRIPLO24_MUSHI_2026_12_29" in src and manifesto_p.exists():
        print("r36s: POSE_XMU24 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/mushi/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 3822, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[3751\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 3751, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 3822 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 3822, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XMU24_" + pose[5:].upper()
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
        tela, fator = encaixar(MOB / "mushi/skin1" / f"{pose}.png",
                               molde, frac_ref)
        if tela.size != (bw, bh):
            tela = tela.resize((bw, bh), Image.LANCZOS)
        arq = "extra_" + pose + ".png"
        tela.save(destino / arq, optimize=True)
        registros.append({"pose": pose, "token": token,
                          "pose_idx": 3822 + i, "arquivo": arq,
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

    troca("#define NPOSE 3822 /* TRIPLO24_PIU_2026_12_29: +24 poses p24_* do Piu */",
          "#define NPOSE 3846 /* TRIPLO24_MUSHI_2026_12_29: "
          "+24 poses mu24_* do Mushi */")
    troca("POSE_XP24_ESQUIVA_VOLTA };",
          "POSE_XP24_ESQUIVA_VOLTA, /* TRIPLO24_MUSHI_2026_12_29 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_p24_esquiva_volta"\n};',
          '"extra_p24_esquiva_volta",'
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
    troca("static const int BASE_B[3751]={",
          "static const int BASE_B[3775]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<3822?BASE_B[pose-71]:pose; /* TRIPLO24_PIU_2026_12_29 */",
          "return pose>=71&&pose<3846?BASE_B[pose-71]:pose; /* TRIPLO24_MUSHI_2026_12_29 */")
    troca("    case POSE_XP24_ESQUIVA_VOLTA: return !(ch==3||ch==9);",
          "    case POSE_XP24_ESQUIVA_VOLTA: return !(ch==3||ch==9);\n"
          "    /* TRIPLO24_MUSHI_2026_12_29: POSE_XMU24_* so no Mushi */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==4||ch==9);")
    src = src.replace("#define TEX_MAX 4337 /* TRIPLO24_PIU_2026_12_29: pior par 3822+515=4337 */",
                      "#define TEX_MAX 4361 /* TRIPLO24_MUSHI_2026_12_29: pior par 3846+515=4361 */ /* TRIPLO24_PIU_2026_12_29: pior par 3822+515=4337 */",1)
    src = src.replace("TEX_MAX!=4337", "TEX_MAX!=4361")
    src = src.replace("texTotal!=4337", "texTotal!=4361")
    src = src.replace("NPOSE+515!=4337", "NPOSE+515!=4361")
    src = src.replace("NCHAR*NPOSE!=42042", "NCHAR*NPOSE!=42306")
    src = src.replace("NPOSE!=3822", "NPOSE!=3846")
    src = src.replace("conta[0]!=3822", "conta[0]!=3846")
    src = src.replace("3822+515>TEX_MAX", "3846+515>TEX_MAX")
    src = src.replace("proprias+golpes+3751!=NPOSE", "proprias+golpes+3775!=NPOSE")
    src = src.replace("for(p2=3486;p2<NPOSE;p2++) /* TRIPLO24_PIU_2026_12_29: cache enche teto 4337 */", "for(p2=3510;p2<NPOSE;p2++) /* TRIPLO24_MUSHI_2026_12_29: cache enche teto 4361 */")
    src = src.replace('"2.403.0"', '"2.404.0"')
    src = src.replace("ultima!=3821", "ultima!=3845")
    pass # tHit pino conferido no gate
    troca('#define VERSAO "2.404.0"',
          '#define VERSAO "2.404.0" /* TRIPLO24_MUSHI_2026_12_29: '
          '24 poses mu24_* do Mushi viram POSE_XMU24_* '
          'com PNG proprio mushi, token trocado em clip proprio/vizinho '
          '(declarados), Mushi 552->576, '
          'ticks/caixas intactos; Jhonatan fora; local '
          'sem subir ainda, nao pronto */')
    pass # pinos conta/ultima ja atualizados acima
    src = src.replace("conta[1]!=491","conta[1]!=515") # espelho Mushi 491->515
    src = src.replace("+24 mu23 TRIPLO23_MUSHI_2026_12_29","+24 mu23+24 mu24 TRIPLO24_MUSHI_2026_12_29")
    pass # NPOSE+515 ja vigente
    main_p.write_text(src)
    man = {"data": "2026-12-29", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses POSE_XMU24 do Mushi")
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
