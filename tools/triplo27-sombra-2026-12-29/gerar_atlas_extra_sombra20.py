"""Atlas extra sombra20 triplo27 Sombra 2026-12-29 local sem subir. 24 so27_* extra_sombra20 frames 5066-5089 FR_XS20 dono 6; R36S NPOSE 4446->4470 POSE_XSO27_* sombra ch=11. Vizinhos declarados: 3DS 9 no CLIP_TREVA_TICK_Q + 15 no CLIP_SUPER_SEQ_TICK_Q (cena/cair_ko esgotaram livres), R36S 18 no CLIP_DERROTA + 4 CLIP_GUARDA_ENTRADA_BAIXA + 2 CLIP_ASSENTA_TONTO (vitoria/taunt genericos esgotaram livres). Ticks intactos, copia sem duplicar, 83%/17%."""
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

# (pose, clip 3DS, clip R36S); vizinhos declarados no docstring
POSES = [
 ("so27_garra_frente_prep", "CLIP_TREVA_TICK_Q", "CLIP_DERROTA"),
 ("so27_garra_frente_volta", "CLIP_TREVA_TICK_Q", "CLIP_DERROTA"),
 ("so27_garra_baixa_prep", "CLIP_TREVA_TICK_Q", "CLIP_DERROTA"),
 ("so27_garra_baixa_volta", "CLIP_TREVA_TICK_Q", "CLIP_DERROTA"),
 ("so27_vitoria_prep", "CLIP_TREVA_TICK_Q", "CLIP_DERROTA"),
 ("so27_vitoria_volta", "CLIP_TREVA_TICK_Q", "CLIP_DERROTA"),
 ("so27_derrota_prep", "CLIP_TREVA_TICK_Q", "CLIP_DERROTA"),
 ("so27_derrota_volta", "CLIP_TREVA_TICK_Q", "CLIP_DERROTA"),
 ("so27_bloquear_prep", "CLIP_TREVA_TICK_Q", "CLIP_DERROTA"),
 ("so27_bloquear_volta", "CLIP_SUPER_SEQ_TICK_Q", "CLIP_DERROTA"),
 ("so27_agachar_prep", "CLIP_SUPER_SEQ_TICK_Q", "CLIP_DERROTA"),
 ("so27_agachar_volta", "CLIP_SUPER_SEQ_TICK_Q", "CLIP_DERROTA"),
 ("so27_apanhar_prep", "CLIP_SUPER_SEQ_TICK_Q", "CLIP_DERROTA"),
 ("so27_apanhar_volta", "CLIP_SUPER_SEQ_TICK_Q", "CLIP_DERROTA"),
 ("so27_esquiva_prep", "CLIP_SUPER_SEQ_TICK_Q", "CLIP_DERROTA"),
 ("so27_esquiva_volta", "CLIP_SUPER_SEQ_TICK_Q", "CLIP_DERROTA"),
 ("so27_garra_rasteira_prep", "CLIP_SUPER_SEQ_TICK_Q", "CLIP_DERROTA"),
 ("so27_garra_rasteira_volta", "CLIP_SUPER_SEQ_TICK_Q", "CLIP_DERROTA"),
 ("so27_tonto_prep", "CLIP_SUPER_SEQ_TICK_Q", "CLIP_GUARDA_ENTRADA_BAIXA"),
 ("so27_tonto_volta", "CLIP_SUPER_SEQ_TICK_Q", "CLIP_GUARDA_ENTRADA_BAIXA"),
 ("so27_rolamento_prep", "CLIP_SUPER_SEQ_TICK_Q", "CLIP_GUARDA_ENTRADA_BAIXA"),
 ("so27_rolamento_volta", "CLIP_SUPER_SEQ_TICK_Q", "CLIP_GUARDA_ENTRADA_BAIXA"),
 ("so27_cair_prep", "CLIP_SUPER_SEQ_TICK_Q", "CLIP_ASSENTA_TONTO"),
 ("so27_cair_volta", "CLIP_SUPER_SEQ_TICK_Q", "CLIP_ASSENTA_TONTO"),
]
FRAME0 = 5066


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
    if "TRIPLO27_SOMBRA_2026_12_29" in src and manifesto_p.exists():
        print("3ds: atlas extra sombra20 ja aplicado (idempotente)")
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
        tela, fator = encaixar(MOB / "sombra/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_sombra20_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_sombra20.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_sombra20_t3x.h").write_text(
        "/* stub atlas extra_sombra20 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_sombra20_t3x[]={0};\n"
        "static const unsigned int extra_sombra20_t3x_size=1;\n")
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
        novo = f"FR_XS20_{i:02d}"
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

    troca('#include "extra_mushi18_t3x.h" /* TRIPLO27_MUSHI_2026_12_29 */',
          '#include "extra_mushi18_t3x.h" /* TRIPLO27_MUSHI_2026_12_29 */\n'
          '#include "extra_sombra20_t3x.h" /* TRIPLO27_SOMBRA_2026_12_29 */')
    defs = [f"#define FR_XS20_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XMU18_23 5065",
          "#define FR_XMU18_23 5065\n"
          "/* TRIPLO27_SOMBRA_2026_12_29 frames extra 5066-5089 (so27_* Sombra) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.541.0"',
          '#define VERSAO_JOGO "0.542.0" /* TRIPLO27_SOMBRA_2026_12_29: '
          'atlas novo extra_sombra20 (24 poses so27_* do Sombra '
          'prep/volta de garra_frente/garra_baixa/vitoria/derrota/bloquear/agachar/apanhar/esquiva/garra_rasteira/tonto/rolamento/cair, vizinhos declarados treva/super_seq) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Sombra 600->624 derivados zerados; '
          'Jhonatan fora; local sem subir ainda, nao pronto */ /* 0.541.0')
    troca("if(frame<0)frame=0;if(frame>5065)frame=5065; /* TRIPLO27_MUSHI_2026_12_29 */",
          "if(frame<0)frame=0;if(frame>5089)frame=5089; /* TRIPLO27_SOMBRA_2026_12_29 */")
    m = re.search(r"static const short EXTRA_EQ\[4760\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 4784
    src = (src[:m.start()] + f"static const short EXTRA_EQ[4784]="
           f"{{{eq_total}}};" + src[m.end():])
    src, nch = re.subn(r"frame<4898\?5:frame<4922\?9:frame<4946\?0:frame<4970\?1:frame<4994\?2:frame<5018\?5:frame<5042\?3:4;", r"frame<4898?5:frame<4922?9:frame<4946?0:frame<4970?1:frame<4994?2:frame<5018?5:frame<5042?3:frame<5066?4:6;", src, count=1); assert nch == 1, "cadeia dono"
    src, nch = re.subn(r"frame<4898\?extraAlex19:frame<4922\?extraRafael18:frame<4946\?extraDarkness20:frame<4970\?extraBatuta20:frame<4994\?extraNuscas19:frame<5018\?extraAlex20:frame<5042\?extraPiu19:extraMushi18;", r"frame<4898?extraAlex19:frame<4922?extraRafael18:frame<4946?extraDarkness20:frame<4970?extraBatuta20:frame<4994?extraNuscas19:frame<5018?extraAlex20:frame<5042?extraPiu19:frame<5066?extraMushi18:extraSombra20;", src, count=1); assert nch == 1, "cadeia atlas"
    src, nch = re.subn(r"frame<4898\?frame-4874:frame<4922\?frame-4898:frame<4946\?frame-4922:frame<4970\?frame-4946:frame<4994\?frame-4970:frame<5018\?frame-4994:frame<5042\?frame-5018:frame-5042;", r"frame<4898?frame-4874:frame<4922?frame-4898:frame<4946?frame-4922:frame<4970?frame-4946:frame<4994?frame-4970:frame<5018?frame-4994:frame<5042?frame-5018:frame<5066?frame-5042:frame-5066;", src, count=1); assert nch == 1, "cadeia indice"
    troca("static C2D_SpriteSheet extraMushi18; /* TRIPLO27_MUSHI_2026_12_29 */",
          "static C2D_SpriteSheet extraMushi18; /* TRIPLO27_MUSHI_2026_12_29 */\n"
          "static C2D_SpriteSheet extraSombra20; /* TRIPLO27_SOMBRA_2026_12_29 */")
    troca(" /* TRIPLO27_MUSHI_2026_12_29: mu27_* do Mushi so residente */\n"
          " if(quer&&atlasResidente[4]&&!extraMushi18)\n"
          "  extraMushi18=carregarAtlas(extra_mushi18_t3x,\n"
          "   extra_mushi18_t3x_size);\n"
          " else if(!quer&&extraMushi18){\n"
          "  C2D_SpriteSheetFree(extraMushi18);extraMushi18=NULL;}",
          " /* TRIPLO27_MUSHI_2026_12_29: mu27_* do Mushi so residente */\n"
          " if(quer&&atlasResidente[4]&&!extraMushi18)\n"
          "  extraMushi18=carregarAtlas(extra_mushi18_t3x,\n"
          "   extra_mushi18_t3x_size);\n"
          " else if(!quer&&extraMushi18){\n"
          "  C2D_SpriteSheetFree(extraMushi18);extraMushi18=NULL;}\n"
          " /* TRIPLO27_SOMBRA_2026_12_29: so27_* do Sombra so residente */\n"
          " if(quer&&atlasResidente[6]&&!extraSombra20)\n"
          "  extraSombra20=carregarAtlas(extra_sombra20_t3x,\n"
          "   extra_sombra20_t3x_size);\n"
          " else if(!quer&&extraSombra20){\n"
          "  C2D_SpriteSheetFree(extraSombra20);extraSombra20=NULL;}")
    troca(" if(quem==4&&extraMushi18){C2D_SpriteSheetFree(extraMushi18);extraMushi18=NULL;} /* TRIPLO27_MUSHI_2026_12_29 */",
          " if(quem==4&&extraMushi18){C2D_SpriteSheetFree(extraMushi18);extraMushi18=NULL;} /* TRIPLO27_MUSHI_2026_12_29 */\n"
          " if(quem==6&&extraSombra20){C2D_SpriteSheetFree(extraSombra20);extraSombra20=NULL;} /* TRIPLO27_SOMBRA_2026_12_29 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>5065)return; /* TRIPLO27_MUSHI_2026_12_29 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>5089)return; /* TRIPLO27_SOMBRA_2026_12_29 */")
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
    print(f"3ds: 24 poses extra sombra20, gfx.zip {len(entradas)} "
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
    if "TRIPLO27_SOMBRA_2026_12_29" in src and manifesto_p.exists():
        print("r36s: POSE_XSO27 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/sombra/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 4446, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[4375\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 4375, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 4446 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 4446, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XSO27_" + pose[5:].upper()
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
        tela, fator = encaixar(MOB / "sombra/skin1" / f"{pose}.png",
                               molde, frac_ref)
        if tela.size != (bw, bh):
            tela = tela.resize((bw, bh), Image.LANCZOS)
        arq = "extra_" + pose + ".png"
        tela.save(destino / arq, optimize=True)
        registros.append({"pose": pose, "token": token,
                          "pose_idx": 4446 + i, "arquivo": arq,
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

    troca("#define NPOSE 4446 /* TRIPLO27_MUSHI_2026_12_29: +24 poses mu27_* do Mushi */",
          "#define NPOSE 4470 /* TRIPLO27_SOMBRA_2026_12_29: "
          "+24 poses so27_* do Sombra */")
    troca("POSE_XMU27_CAIR_VOLTA };",
          "POSE_XMU27_CAIR_VOLTA, /* TRIPLO27_SOMBRA_2026_12_29 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_mu27_cair_volta"\n};',
          '"extra_mu27_cair_volta",'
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
    troca("static const int BASE_B[4375]={",
          "static const int BASE_B[4399]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<4446?BASE_B[pose-71]:pose; /* TRIPLO27_MUSHI_2026_12_29 */",
          "return pose>=71&&pose<4470?BASE_B[pose-71]:pose; /* TRIPLO27_SOMBRA_2026_12_29 */")
    troca("    case POSE_XMU27_CAIR_VOLTA: return !(ch==4||ch==9);",
          "    case POSE_XMU27_CAIR_VOLTA: return !(ch==4||ch==9);\n"
          "    /* TRIPLO27_SOMBRA_2026_12_29: POSE_XSO27_* so no Sombra */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==11);")
    src = src.replace("#define TEX_MAX 5033 /* TRIPLO27_MUSHI_2026_12_29: pior par 4446+587=5033 */",
                      "#define TEX_MAX 5057 /* TRIPLO27_SOMBRA_2026_12_29: pior par 4470+587=5057 */ /* TRIPLO27_MUSHI_2026_12_29: pior par 4446+587=5033 */",1)
    src = src.replace("TEX_MAX!=5033", "TEX_MAX!=5057")
    src = src.replace("texTotal!=5033", "texTotal!=5057")
    src = src.replace("NPOSE+587!=5033", "NPOSE+587!=5057")
    src = src.replace("NCHAR*NPOSE!=48906", "NCHAR*NPOSE!=49170")
    src = src.replace("NPOSE!=4446", "NPOSE!=4470")
    src = src.replace("conta[0]!=4446||conta[1]!=563", "conta[0]!=4470||conta[1]!=563")
    src = src.replace("conta[0]!=4446||conta[1]!=587||ultima!=4445 /* TRIPLO27_MUSHI_2026_12_29 */", "conta[0]!=4470||conta[1]!=587||ultima!=4469 /* TRIPLO27_SOMBRA_2026_12_29 */")
    src = src.replace("4374+587>TEX_MAX", "4398+587>TEX_MAX")
    src = src.replace("proprias+golpes+4375!=NPOSE", "proprias+golpes+4399!=NPOSE")
    src = src.replace("for(p2=4038;p2<NPOSE;p2++) /* TRIPLO27_MUSHI_2026_12_29: cache enche teto 5033 */", "for(p2=4062;p2<NPOSE;p2++) /* TRIPLO27_SOMBRA_2026_12_29: cache enche teto 5057 */")
    src = src.replace('"2.429.0"', '"2.430.0"')
    troca('#define VERSAO "2.430.0"',
          '#define VERSAO "2.430.0" /* TRIPLO27_SOMBRA_2026_12_29: '
          '24 poses so27_* do Sombra viram POSE_XSO27_* '
          'com PNG proprio sombra, token trocado nos vizinhos declarados no manifesto, Sombra 600->624 derivados zerados, so-Sombra ch=11, '
          'ticks/caixas intactos; Jhonatan fora; local '
          'sem subir ainda, nao pronto */')
    main_p.write_text(src)
    man = {"data": "2026-12-29", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses POSE_XSO27 do Sombra")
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
