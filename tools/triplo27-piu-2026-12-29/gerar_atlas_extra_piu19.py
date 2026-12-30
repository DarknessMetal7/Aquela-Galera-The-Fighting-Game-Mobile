"""Atlas extra piu19 triplo27 Piu 2026-12-29 local sem subir. 24 p27_* extra_piu19 frames 5018-5041 FR_XP19 dono 3; R36S NPOSE 4398->4422 POSE_XP27_* piu ch=3/9 espelho Piu 539->563. Clips proprios/vizinhos declarados no manifesto. Ticks intactos, Sombra sem duplicar, 83%/17%."""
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

# (pose, clip 3DS, clip R36S); 3DS rodado_curto/chute_rodado/agachar/soco_esforcado no IDLE e bloquear no APANHAR vizinhos declarados (CHUTE/AGACHAR/SOCO/BLOQUEAR esgotaram livres), R36S rodado_curto/chute_rodado na VITORIA vizinha declarada (CHUTE esgotou livres)
POSES = [
 ("p27_rodado_curto_prep", "CLIP_PIU_IDLE_TICK_Q", "CLIP_VITORIA_PIU"),
 ("p27_rodado_curto_volta", "CLIP_PIU_IDLE_TICK_Q", "CLIP_VITORIA_PIU"),
 ("p27_chute_rodado_prep", "CLIP_PIU_IDLE_TICK_Q", "CLIP_VITORIA_PIU"),
 ("p27_chute_rodado_volta", "CLIP_PIU_IDLE_TICK_Q", "CLIP_VITORIA_PIU"),
 ("p27_vitoria_prep", "CLIP_PIU_VITORIA_TICK_Q", "CLIP_VITORIA_PIU"),
 ("p27_vitoria_volta", "CLIP_PIU_VITORIA_TICK_Q", "CLIP_VITORIA_PIU"),
 ("p27_derrota_prep", "CLIP_PIU_CAIR_KO_TICK_Q", "CLIP_DERROTA_PIU"),
 ("p27_derrota_volta", "CLIP_PIU_CAIR_KO_TICK_Q", "CLIP_DERROTA_PIU"),
 ("p27_bloquear_prep", "CLIP_PIU_APANHAR_TICK_Q", "CLIP_BLOQUEAR_PIU"),
 ("p27_bloquear_volta", "CLIP_PIU_APANHAR_TICK_Q", "CLIP_BLOQUEAR_PIU"),
 ("p27_agachar_prep", "CLIP_PIU_IDLE_TICK_Q", "CLIP_AGACHAR_DESCER_PIU"),
 ("p27_agachar_volta", "CLIP_PIU_IDLE_TICK_Q", "CLIP_AGACHAR_SUBIR_PIU"),
 ("p27_apanhar_prep", "CLIP_PIU_APANHAR_TICK_Q", "CLIP_APANHAR_PIU"),
 ("p27_apanhar_volta", "CLIP_PIU_APANHAR_TICK_Q", "CLIP_APANHAR_PIU"),
 ("p27_esquiva_prep", "CLIP_PIU_ESQUIVA_TICK_Q", "CLIP_ESQUIVA_PIU"),
 ("p27_esquiva_volta", "CLIP_PIU_ESQUIVA_TICK_Q", "CLIP_ESQUIVA_PIU"),
 ("p27_soco_esforcado_prep", "CLIP_PIU_IDLE_TICK_Q", "CLIP_SOCO_PIU"),
 ("p27_soco_esforcado_volta", "CLIP_PIU_IDLE_TICK_Q", "CLIP_SOCO_PIU"),
 ("p27_tonto_prep", "CLIP_PIU_TONTO_TICK_Q", "CLIP_TONTO_PIU"),
 ("p27_tonto_volta", "CLIP_PIU_TONTO_TICK_Q", "CLIP_TONTO_PIU"),
 ("p27_rolamento_prep", "CLIP_PIU_ROLAMENTO_TICK_Q", "CLIP_ROLAMENTO_PIU"),
 ("p27_rolamento_volta", "CLIP_PIU_ROLAMENTO_TICK_Q", "CLIP_ROLAMENTO_PIU"),
 ("p27_cair_prep", "CLIP_PIU_QUEDA_PEND_TICK_Q", "CLIP_CAIR_AR_PIU"),
 ("p27_cair_volta", "CLIP_PIU_CAIR_CHAO_TICK_Q", "CLIP_CAIR_CHAO_PIU"),
]
FRAME0 = 5018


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
    if "TRIPLO27_PIU_2026_12_29" in src and manifesto_p.exists():
        print("3ds: atlas extra piu19 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    enum = valores_enum(src)
    registros = []
    # 1) PNGs + .t3s + stub
    idle = Image.open(gfx / "piu_var43.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    molde = Image.new("RGBA", (128, 104), (0, 0, 0, 0))
    molde.putpixel((0, 103), (0, 0, 0, 255))
    linhas = ["--atlas -f rgba5551 -z auto"]
    for i, (pose, _c3, _cr) in enumerate(POSES):
        tela, fator = encaixar(MOB / "piu/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_piu19_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_piu19.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_piu19_t3x.h").write_text(
        "/* stub atlas extra_piu19 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_piu19_t3x[]={0};\n"
        "static const unsigned int extra_piu19_t3x_size=1;\n")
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
        novo = f"FR_XP19_{i:02d}"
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

    troca('#include "extra_alex20_t3x.h" /* TRIPLO27_ALEX_2026_12_29 */',
          '#include "extra_alex20_t3x.h" /* TRIPLO27_ALEX_2026_12_29 */\n'
          '#include "extra_piu19_t3x.h" /* TRIPLO27_PIU_2026_12_29 */')
    defs = [f"#define FR_XP19_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XA20_23 5017",
          "#define FR_XA20_23 5017\n"
          "/* TRIPLO27_PIU_2026_12_29 frames extra 5018-5041 (p27_* Piu) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.539.0"',
          '#define VERSAO_JOGO "0.540.0" /* TRIPLO27_PIU_2026_12_29: '
          'atlas novo extra_piu19 (24 poses p27_* do Piu '
          'prep/volta de rodado_curto/chute_rodado/vitoria/derrota/bloquear/agachar/apanhar/esquiva/soco_esforcado/tonto/rolamento/cair, clips proprios/vizinhos declarados) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Piu 624->648 derivados zerados; '
          'Jhonatan fora; local sem subir ainda, nao pronto */ /* 0.539.0')
    troca("if(frame<0)frame=0;if(frame>5017)frame=5017; /* TRIPLO27_ALEX_2026_12_29 */",
          "if(frame<0)frame=0;if(frame>5041)frame=5041; /* TRIPLO27_PIU_2026_12_29 */")
    m = re.search(r"static const short EXTRA_EQ\[4712\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 4736
    src = (src[:m.start()] + f"static const short EXTRA_EQ[4736]="
           f"{{{eq_total}}};" + src[m.end():])
    src, nch = re.subn(r"frame<4898\?5:frame<4922\?9:frame<4946\?0:frame<4970\?1:frame<4994\?2:5;", r"frame<4898?5:frame<4922?9:frame<4946?0:frame<4970?1:frame<4994?2:frame<5018?5:3;", src, count=1); assert nch == 1, "cadeia dono"
    src, nch = re.subn(r"frame<4898\?extraAlex19:frame<4922\?extraRafael18:frame<4946\?extraDarkness20:frame<4970\?extraBatuta20:frame<4994\?extraNuscas19:extraAlex20;", r"frame<4898?extraAlex19:frame<4922?extraRafael18:frame<4946?extraDarkness20:frame<4970?extraBatuta20:frame<4994?extraNuscas19:frame<5018?extraAlex20:extraPiu19;", src, count=1); assert nch == 1, "cadeia atlas"
    src, nch = re.subn(r"frame<4898\?frame-4874:frame<4922\?frame-4898:frame<4946\?frame-4922:frame<4970\?frame-4946:frame<4994\?frame-4970:frame-4994;", r"frame<4898?frame-4874:frame<4922?frame-4898:frame<4946?frame-4922:frame<4970?frame-4946:frame<4994?frame-4970:frame<5018?frame-4994:frame-5018;", src, count=1); assert nch == 1, "cadeia indice"
    troca("static C2D_SpriteSheet extraAlex20; /* TRIPLO27_ALEX_2026_12_29 */",
          "static C2D_SpriteSheet extraAlex20; /* TRIPLO27_ALEX_2026_12_29 */\n"
          "static C2D_SpriteSheet extraPiu19; /* TRIPLO27_PIU_2026_12_29 */")
    troca(" /* TRIPLO27_ALEX_2026_12_29: a27_* do Alex so residente */\n"
          " if(quer&&atlasResidente[5]&&!extraAlex20)\n"
          "  extraAlex20=carregarAtlas(extra_alex20_t3x,\n"
          "   extra_alex20_t3x_size);\n"
          " else if(!quer&&extraAlex20){\n"
          "  C2D_SpriteSheetFree(extraAlex20);extraAlex20=NULL;}",
          " /* TRIPLO27_ALEX_2026_12_29: a27_* do Alex so residente */\n"
          " if(quer&&atlasResidente[5]&&!extraAlex20)\n"
          "  extraAlex20=carregarAtlas(extra_alex20_t3x,\n"
          "   extra_alex20_t3x_size);\n"
          " else if(!quer&&extraAlex20){\n"
          "  C2D_SpriteSheetFree(extraAlex20);extraAlex20=NULL;}\n"
          " /* TRIPLO27_PIU_2026_12_29: p27_* do Piu so residente */\n"
          " if(quer&&atlasResidente[3]&&!extraPiu19)\n"
          "  extraPiu19=carregarAtlas(extra_piu19_t3x,\n"
          "   extra_piu19_t3x_size);\n"
          " else if(!quer&&extraPiu19){\n"
          "  C2D_SpriteSheetFree(extraPiu19);extraPiu19=NULL;}")
    troca(" if(quem==5&&extraAlex20){C2D_SpriteSheetFree(extraAlex20);extraAlex20=NULL;} /* TRIPLO27_ALEX_2026_12_29 */",
          " if(quem==5&&extraAlex20){C2D_SpriteSheetFree(extraAlex20);extraAlex20=NULL;} /* TRIPLO27_ALEX_2026_12_29 */\n"
          " if(quem==3&&extraPiu19){C2D_SpriteSheetFree(extraPiu19);extraPiu19=NULL;} /* TRIPLO27_PIU_2026_12_29 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>5017)return; /* TRIPLO27_ALEX_2026_12_29 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>5041)return; /* TRIPLO27_PIU_2026_12_29 */")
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
    print(f"3ds: 24 poses extra piu19, gfx.zip {len(entradas)} "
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
    if "TRIPLO27_PIU_2026_12_29" in src and manifesto_p.exists():
        print("r36s: POSE_XP27 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/piu/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 4398, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[4327\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 4327, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 4398 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 4398, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XP27_" + pose[4:].upper()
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
        tela, fator = encaixar(MOB / "piu/skin1" / f"{pose}.png",
                               molde, frac_ref)
        if tela.size != (bw, bh):
            tela = tela.resize((bw, bh), Image.LANCZOS)
        arq = "extra_" + pose + ".png"
        tela.save(destino / arq, optimize=True)
        registros.append({"pose": pose, "token": token,
                          "pose_idx": 4398 + i, "arquivo": arq,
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

    troca("#define NPOSE 4398 /* TRIPLO27_ALEX_2026_12_29: +24 poses a27_* do Alex */",
          "#define NPOSE 4422 /* TRIPLO27_PIU_2026_12_29: "
          "+24 poses p27_* do Piu */")
    troca("POSE_XA27_CAIR_VOLTA };",
          "POSE_XN27_CAIR_VOLTA, /* TRIPLO27_PIU_2026_12_29 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_a27_cair_volta"\n};',
          '"extra_a27_cair_volta",'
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
    troca("static const int BASE_B[4327]={",
          "static const int BASE_B[4351]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<4398?BASE_B[pose-71]:pose; /* TRIPLO27_ALEX_2026_12_29 */",
          "return pose>=71&&pose<4422?BASE_B[pose-71]:pose; /* TRIPLO27_PIU_2026_12_29 */")
    troca("    case POSE_XA27_CAIR_VOLTA: return !(ch==5||ch==9);",
          "    case POSE_XA27_CAIR_VOLTA: return !(ch==5||ch==9);\n"
          "    /* TRIPLO27_PIU_2026_12_29: POSE_XP27_* so no Piu */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==3||ch==9);")
    src = src.replace("#define TEX_MAX 4985 /* TRIPLO27_ALEX_2026_12_29: pior par 4398+587=4985 */",
                      "#define TEX_MAX 5009 /* TRIPLO27_PIU_2026_12_29: pior par 4422+587=5009 */ /* TRIPLO27_ALEX_2026_12_29: pior par 4398+587=4985 */",1)
    src = src.replace("TEX_MAX!=4985", "TEX_MAX!=5009")
    src = src.replace("texTotal!=4985", "texTotal!=5009")
    src = src.replace("NPOSE+587!=4985", "NPOSE+587!=5009")
    src = src.replace("NCHAR*NPOSE!=48378", "NCHAR*NPOSE!=48642")
    src = src.replace("NPOSE!=4398", "NPOSE!=4422")
    src = src.replace("conta[0]!=4398||conta[1]!=539", "conta[0]!=4422||conta[1]!=539")
    src = src.replace("conta[0]!=4398||conta[1]!=587||ultima!=4397 /* TRIPLO27_ALEX_2026_12_29 */", "conta[0]!=4422||conta[1]!=587||ultima!=4421 /* TRIPLO27_PIU_2026_12_29 */")
    src = src.replace("4326+587>TEX_MAX", "4350+587>TEX_MAX")
    src = src.replace("proprias+golpes+4327!=NPOSE", "proprias+golpes+4351!=NPOSE")
    src = src.replace("for(p2=3990;p2<NPOSE;p2++) /* TRIPLO27_ALEX_2026_12_29: cache enche teto 4985 */", "for(p2=4014;p2<NPOSE;p2++) /* TRIPLO27_PIU_2026_12_29: cache enche teto 5009 */")
    src = src.replace('"2.427.0"', '"2.428.0"')
    troca('#define VERSAO "2.428.0"',
          '#define VERSAO "2.428.0" /* TRIPLO27_PIU_2026_12_29: '
          '24 poses p27_* do Piu viram POSE_XP27_* '
          'com PNG proprio piu, token trocado nos clips proprios/vizinhos declarados no manifesto, Piu 624->648 derivados zerados, espelho Piu 539->563, '
          'ticks/caixas intactos; Jhonatan fora; local '
          'sem subir ainda, nao pronto */')
    main_p.write_text(src)
    man = {"data": "2026-12-29", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses POSE_XP27 do Piu")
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
