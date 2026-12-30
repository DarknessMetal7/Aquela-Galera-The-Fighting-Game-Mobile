"""Atlas extra darkness19 -- triplo25 Darkness 2026-12-29 (local, sem subir).
24 dk25_* em extra_darkness19 rgba5551 frames 4586-4609 FR_XD19, dono 0;
so par solo/selecao, fallback equivalente. R36S NPOSE 3966->3990
POSE_XD25_* PNG proprio guigo, so-Darkness ch=0. Clips proprios/vizinhos declarados. Ticks/caixas intactos, nada apagado, copia sem
duplicar. 81%/19%, Jhonatan fora."""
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
 ("dk25_rekka2_prep_garras", "CLIP_CAIR_KO_Q", "CLIP_GARRA_DARK2"),
 ("dk25_rekka2_volta_garras", "CLIP_CAIR_KO_Q", "CLIP_GARRA_DARK2"),
 ("dk25_recuo_prep_garras", "CLIP_CAIR_KO_Q", "CLIP_GARRA_DARK2"),
 ("dk25_recuo_volta_garras", "CLIP_CAIR_KO_Q", "CLIP_GARRA_DARK2"),
 ("dk25_virar_corrida_prep_garras", "CLIP_CAIR_KO_Q", "CLIP_GARRA_DARK2"),
 ("dk25_virar_corrida_volta_garras", "CLIP_CAIR_KO_Q", "CLIP_GARRA_DARK2"),
 ("dk25_tonto_prep_garras", "CLIP_CAIR_KO_Q", "CLIP_ASSENTA_HIT_DARK"),
 ("dk25_tonto_balanco_garras", "CLIP_CAIR_KO_Q", "CLIP_ASSENTA_HIT_DARK"),
 ("dk25_tonto_cambaleio_garras", "CLIP_CAIR_KO_Q", "CLIP_ASSENTA_HIT_DARK"),
 ("dk25_tonto_volta_garras", "CLIP_CAIR_CHAO_Q", "CLIP_ASSENTA_HIT_DARK"),
 ("dk25_tonto_recupera_garras", "CLIP_CAIR_CHAO_Q", "CLIP_TAUNT_DARK"),
 ("dk25_subir_prep_garras", "CLIP_CAIR_CHAO_Q", "CLIP_SOCO_BAIXO_DARK"),
 ("dk25_subir_volta_garras", "CLIP_CAIR_CHAO_Q", "CLIP_SOCO_BAIXO_DARK"),
 ("dk25_pouso_corrida_prep_garras", "CLIP_CAIR_CHAO_Q", "CLIP_SUPER_DARK_CHAMADA"),
 ("dk25_pouso_corrida_volta_garras", "CLIP_CAIR_CHAO_Q", "CLIP_SUPER_DARK_CHAMADA"),
 ("dk25_pouso_andar_prep_garras", "CLIP_CAIR_CHAO_Q", "CLIP_SUPER_DARK"),
 ("dk25_pouso_andar_volta_garras", "CLIP_CAIR_CHAO_Q", "CLIP_VITORIA"), # SUPER_DARK_SEQ quadro0 pinado (POSE_ESP), vizinho generico declarado
 ("dk25_pouso_agachado_prep_garras", "CLIP_CAIR_CHAO_Q", "CLIP_IDLE_DARK"),
 ("dk25_entrar_guarda_prep_garras", "CLIP_CAIR_CHAO_Q", "CLIP_VITORIA"), # DERROTA_DARK quadro35 pinado (POSE_CAIR15_B), vizinho generico declarado
 ("dk25_corrida_inicio_prep_garras", "CLIP_CAIR_CHAO_Q", "CLIP_GARRA_DARK2"),
 ("dk25_corrida_inicio_volta_garras", "CLIP_CAIR_CHAO_Q", "CLIP_VITORIA"),
 ("dk25_andar_tras_prep_garras", "CLIP_CAIR_CHAO_Q", "CLIP_VITORIA"),
 ("dk25_andar_tras_volta_garras", "CLIP_CAIR_CHAO_Q", "CLIP_VITORIA"),
 ("dk25_impacto_guarda_agachado_prep_garras", "CLIP_CAIR_CHAO_Q", "CLIP_VITORIA"),
]
FRAME0 = 4586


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
    if "TRIPLO25_DARKNESS_2026_12_29" in src and manifesto_p.exists():
        print("3ds: atlas extra darkness19 ja aplicado (idempotente)")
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
        arq = f"extra_darkness19_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_darkness19.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_darkness19_t3x.h").write_text(
        "/* stub atlas extra_darkness19 p/ syntax check "
        "(2026-12-27 atlas extra pv3) */\n"
        "static const unsigned char extra_darkness19_t3x[]={0};\n"
        "static const unsigned int extra_darkness19_t3x_size=1;\n")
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
        novo = f"FR_XD19_{i:02d}"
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

    troca('#include "extra_pv16_t3x.h" /* TRIPLO24_PV_2026_12_29 */',
          '#include "extra_pv16_t3x.h" /* TRIPLO24_PV_2026_12_29 */\n'
          '#include "extra_darkness19_t3x.h" /* TRIPLO25_DARKNESS_2026_12_29 */')
    defs = [f"#define FR_XD19_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XPV16_23 4585",
          "#define FR_XPV16_23 4585\n"
          "/* TRIPLO25_DARKNESS_2026_12_29 frames extra 4586-4609 (dk25_* Darkness) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.521.0"',
          '#define VERSAO_JOGO "0.522.0" /* TRIPLO25_DARKNESS_2026_12_29: '
          'atlas novo extra_darkness19 (24 poses dk25_* do Darkness '
          'preparacao/volta de rekka2/recuo/virar_corrida/tonto/subir/pousos/entrar_guarda/corrida_inicio/andar_tras/impacto_guarda_agachado, vizinhos declarados CLIP_CAIR_KO_Q/CLIP_CAIR_CHAO_Q clips proprios esgotados) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Darkness 624->648; '
          'Jhonatan fora; local sem subir ainda, nao pronto */ /* 0.521.0')
    troca("if(frame<0)frame=0;if(frame>4585)frame=4585; /* TRIPLO24_PV_2026_12_29 */",
          "if(frame<0)frame=0;if(frame>4609)frame=4609; /* TRIPLO25_DARKNESS_2026_12_29 */")
    m = re.search(r"static const short EXTRA_EQ\[4280\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 4304
    src = (src[:m.start()] + f"static const short EXTRA_EQ[4304]="
           f"{{{eq_total}}};" + src[m.end():])
    src, nch = re.subn(r"frame<4346\?0:frame<4370\?1:frame<4394\?2:frame<4418\?5:frame<4442\?3:frame<4466\?4:frame<4490\?6:frame<4514\?9:frame<4538\?10:frame<4562\?7:11;", r"frame<4346?0:frame<4370?1:frame<4394?2:frame<4418?5:frame<4442?3:frame<4466?4:frame<4490?6:frame<4514?9:frame<4538?10:frame<4562?7:frame<4586?11:0;", src, count=1); assert nch == 1, "cadeia dono"
    src, nch = re.subn(r"frame<4346\?extraDarkness18:frame<4370\?extraBatuta18:frame<4394\?extraNuscas16:frame<4418\?extraAlex17:frame<4442\?extraPiu17:frame<4466\?extraMushi16:frame<4490\?extraSombra18:frame<4514\?extraRafael16:frame<4538\?extraGil16:frame<4562\?extraJao17:extraPv16;", r"frame<4346?extraDarkness18:frame<4370?extraBatuta18:frame<4394?extraNuscas16:frame<4418?extraAlex17:frame<4442?extraPiu17:frame<4466?extraMushi16:frame<4490?extraSombra18:frame<4514?extraRafael16:frame<4538?extraGil16:frame<4562?extraJao17:frame<4586?extraPv16:extraDarkness19;", src, count=1); assert nch == 1, "cadeia atlas"
    src, nch = re.subn(r"frame<4346\?frame-4322:frame<4370\?frame-4346:frame<4394\?frame-4370:frame<4418\?frame-4394:frame<4442\?frame-4418:frame<4466\?frame-4442:frame<4490\?frame-4466:frame<4514\?frame-4490:frame<4538\?frame-4514:frame<4562\?frame-4538:frame-4562;", r"frame<4346?frame-4322:frame<4370?frame-4346:frame<4394?frame-4370:frame<4418?frame-4394:frame<4442?frame-4418:frame<4466?frame-4442:frame<4490?frame-4466:frame<4514?frame-4490:frame<4538?frame-4514:frame<4562?frame-4538:frame<4586?frame-4562:frame-4586;", src, count=1); assert nch == 1, "cadeia indice"
    troca("static C2D_SpriteSheet extraPv16; /* TRIPLO24_PV_2026_12_29 */",
          "static C2D_SpriteSheet extraPv16; /* TRIPLO24_PV_2026_12_29 */\n"
          "static C2D_SpriteSheet extraDarkness19; /* TRIPLO25_DARKNESS_2026_12_29 */")
    troca(" /* TRIPLO24_PV_2026_12_29: pv24_* do PV so residente */\n"
          " if(quer&&atlasResidente[11]&&!extraPv16)\n"
          "  extraPv16=carregarAtlas(extra_pv16_t3x,\n"
          "   extra_pv16_t3x_size);\n"
          " else if(!quer&&extraPv16){\n"
          "  C2D_SpriteSheetFree(extraPv16);extraPv16=NULL;}",
          " /* TRIPLO24_PV_2026_12_29: pv24_* do PV so residente */\n"
          " if(quer&&atlasResidente[11]&&!extraPv16)\n"
          "  extraPv16=carregarAtlas(extra_pv16_t3x,\n"
          "   extra_pv16_t3x_size);\n"
          " else if(!quer&&extraPv16){\n"
          "  C2D_SpriteSheetFree(extraPv16);extraPv16=NULL;}\n"
          " /* TRIPLO25_DARKNESS_2026_12_29: dk25_* do Darkness so residente */\n"
          " if(quer&&atlasResidente[0]&&!extraDarkness19)\n"
          "  extraDarkness19=carregarAtlas(extra_darkness19_t3x,\n"
          "   extra_darkness19_t3x_size);\n"
          " else if(!quer&&extraDarkness19){\n"
          "  C2D_SpriteSheetFree(extraDarkness19);extraDarkness19=NULL;}")
    troca(" if(quem==11&&extraPv16){C2D_SpriteSheetFree(extraPv16);extraPv16=NULL;} /* TRIPLO24_PV_2026_12_29 */",
          " if(quem==11&&extraPv16){C2D_SpriteSheetFree(extraPv16);extraPv16=NULL;} /* TRIPLO24_PV_2026_12_29 */\n"
          " if(quem==0&&extraDarkness19){C2D_SpriteSheetFree(extraDarkness19);extraDarkness19=NULL;} /* TRIPLO25_DARKNESS_2026_12_29 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>4585)return; /* TRIPLO24_PV_2026_12_29 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>4609)return; /* TRIPLO25_DARKNESS_2026_12_29 */")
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
    print(f"3ds: 24 poses extra darkness19, gfx.zip {len(entradas)} "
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
    if "TRIPLO25_DARKNESS_2026_12_29" in src and manifesto_p.exists():
        print("r36s: POSE_XD25 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/guigo/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 3966, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[3895\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 3895, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 3966 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "BATD_W", "BATD_ANC", "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 3966, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XD25_" + pose[5:].upper()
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
                          "pose_idx": 3966 + i, "arquivo": arq,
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

    troca("#define NPOSE 3966 /* TRIPLO24_PV_2026_12_29: +24 poses pv24_* do PV */",
          "#define NPOSE 3990 /* TRIPLO25_DARKNESS_2026_12_29: "
          "+24 poses dk25_* do Darkness */")
    troca("POSE_XPV24_ESQUIVA_VOLTA };",
          "POSE_XPV24_ESQUIVA_VOLTA, /* TRIPLO25_DARKNESS_2026_12_29 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_pv24_esquiva_volta"\n};',
          '"extra_pv24_esquiva_volta",'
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
    troca("static const int BASE_B[3895]={",
          "static const int BASE_B[3919]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<3966?BASE_B[pose-71]:pose; /* TRIPLO24_PV_2026_12_29 */",
          "return pose>=71&&pose<3990?BASE_B[pose-71]:pose; /* TRIPLO25_DARKNESS_2026_12_29 */")
    troca("    case POSE_XPV24_ESQUIVA_VOLTA: return !(ch==10);",
          "    case POSE_XPV24_ESQUIVA_VOLTA: return !(ch==10);\n"
          "    /* TRIPLO25_DARKNESS_2026_12_29: POSE_XD25_* so no Darkness */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return !(ch==0);")
    src = src.replace("#define TEX_MAX 4481 /* TRIPLO24_PV_2026_12_29: pior par 3966+515=4481 */",
                      "#define TEX_MAX 4505 /* TRIPLO25_DARKNESS_2026_12_29: pior par 3990+515=4505 */ /* TRIPLO24_PV_2026_12_29: pior par 3966+515=4481 */",1)
    src = src.replace("TEX_MAX!=4481", "TEX_MAX!=4505")
    src = src.replace("texTotal!=4481", "texTotal!=4505")
    src = src.replace("NPOSE+515!=4481", "NPOSE+515!=4505")
    src = src.replace("NCHAR*NPOSE!=43626", "NCHAR*NPOSE!=43890")
    src = src.replace("NPOSE!=3966", "NPOSE!=3990")
    src = src.replace("ultima!=3965", "ultima!=3989 /* TRIPLO25_DARKNESS_2026_12_29 */")
    src = src.replace("conta[0]!=3966", "conta[0]!=3990")
    src = src.replace("3966+515>TEX_MAX", "3990+515>TEX_MAX")
    src = src.replace("proprias+golpes+3895!=NPOSE", "proprias+golpes+3919!=NPOSE")
    src = src.replace("for(p2=3630;p2<NPOSE;p2++) /* TRIPLO24_PV_2026_12_29: cache enche teto 4481 */", "for(p2=3654;p2<NPOSE;p2++) /* TRIPLO25_DARKNESS_2026_12_29: cache enche teto 4505 */")
    src = src.replace('"2.409.0"', '"2.410.0"')
    src = src.replace("ultima!=3941", "ultima!=3965")
    pass # tHit pino conferido no gate
    troca('#define VERSAO "2.410.0"',
          '#define VERSAO "2.410.0" /* TRIPLO25_DARKNESS_2026_12_29: '
          '24 poses dk25_* do Darkness viram POSE_XD25_* '
          'com PNG proprio guigo, token trocado em clip proprio/vizinho declarado (GARRA_DARK2/ASSENTA_HIT_DARK/TAUNT_DARK/SOCO_BAIXO_DARK/SUPER_DARK/IDLE_DARK/DERROTA_DARK e generico CLIP_VITORIA onde proprios esgotaram), Darkness 624->648, '
          'ticks/caixas intactos; Jhonatan fora; local '
          'sem subir ainda, nao pronto */')
    pass # pinos conta/ultima ja atualizados acima
    pass # espelho max 515 mantido (PV ch=10)
    pass
    pass # NPOSE+515 ja vigente
    main_p.write_text(src)
    man = {"data": "2026-12-29", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses POSE_XD25 do Darkness")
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
