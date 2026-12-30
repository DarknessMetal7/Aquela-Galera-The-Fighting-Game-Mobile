"""Atlas extra 8 -- 2026-12-27 manha (local, sem subir).

Aplica as 24 poses dk9_* do Darkness (triplo9, Mobile 0.336.0)
que ficaram sem slot no 3DS e no R36S.
3DS: atlas novo extra_darkness3 em rgba5551, frames 578-601,
tokens FR_XD3_00..23, carregado so no par solo/selecao (igual
var/meio/extra; turma/menu/time nao carregam e caem no
equivalente = token original do clip, heap dos conjuntos
grandes identico). Token trocado num quadro sem hitbox do
clip semantico; ticks/transform/caixas intactos.
R36S: NPOSE 222->246, poses viram POSE_XD9_* com PNG proprio
em guigo/skin1 (extra_dk9_*.png), token trocado em clip proprio
do Darkness, canvas/altura/ancora = pose-base do slot,
poseSemArquivo so-Darkness, TEX_MAX 402->426 (pior par
246+179=425). Sem clip proprio dedicado no R36S/3DS para
andar-tras (clip andar), garra recuo (dash tras), garra
aerea (pulo) e especial prep (super/MAX) -- declarado.
Nada apagado, levas/historia intactas, Sombra sem duplicar.
60%/40%, Jhonatan fora.
Uso: gerar_atlas_extra8.py [3ds|r36s|tudo]
"""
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

# (pose, clip 3DS, clip R36S) na ordem das trocas do triplo9
POSES = [
 ("dk9_entrada_passo_garras", "CLIP_DARK_ENTRADA_TICK_Q", "CLIP_ENTRADA_DARK"),
 ("dk9_taunt_chamando_garra", "CLIP_DARK_TAUNT_TICK_Q", "CLIP_TAUNT_DARK"),
 ("dk9_vitoria_bracos_cruzados_garras", "CLIP_DARK_VITORIA_TICK_Q", "CLIP_VITORIA_DARK"),
 ("dk9_tonto_cambaleando_garras", "CLIP_DARK_TONTO_TICK_Q", "CLIP_TONTO_DARK"),
 ("dk9_derrota_joelhos_garras", "CLIP_DARK_CAIR_KO_TICK_Q", "CLIP_DERROTA_DARK"),
 ("dk9_andar_passo_garras", "CLIP_DARK_ANDAR_TICK_Q", "CLIP_ANDAR_DARK"),
 ("dk9_andar_tras_guarda_garras", "CLIP_DARK_ANDAR_TICK_Q", "CLIP_ANDAR_DARK"),
 ("dk9_correr_passada_garras", "CLIP_DARK_CORRER_TICK_Q", "CLIP_CORRER_DARK"),
 ("dk9_pular_joelhos_garras", "CLIP_DARK_PULAR_TICK_Q", "CLIP_PULO_DARK"),
 ("dk9_rolamento_ombro_garras", "CLIP_DARK_ROLAMENTO_TICK_Q", "CLIP_ROLAMENTO_DARK"),
 ("dk9_esquiva_recuo_garras", "CLIP_DARK_ESQUIVA_TICK_Q", "CLIP_ESQUIVA_DARK"),
 ("dk9_cair_costas_garras", "CLIP_DARK_CAIR_CHAO_TICK_Q", "CLIP_CAIR_CHAO_DARK"),
 ("dk9_levantar_apoio_garras", "CLIP_DARK_LEVANTAR_TICK_Q", "CLIP_LEVANTAR_DARK"),
 ("dk9_rec_aerea_giro_garras", "CLIP_DARK_REC_AEREA_TICK_Q", "CLIP_REC_AEREA_DARK"),
 ("dk9_max_carga_garras", "CLIP_DARK_MAX_TICK_Q", "CLIP_MAX_DARK"),
 ("dk9_virar_defesa_garras", "CLIP_DARK_VIRAR_TICK_Q", "CLIP_VIRAR_GUARDA_DARK"),
 ("dk9_freada_derrapagem_garras", "CLIP_DARK_SKID_TICK_Q", "CLIP_FREIO_DARK"),
 ("dk9_garra_cruzada_prep", "CLIP_GARRA1_TICK_Q", "CLIP_GARRA_DARK1"),
 ("dk9_garra_gancho_prep", "CLIP_GARRA2_TICK_Q", "CLIP_GARRA_DARK2"),
 ("dk9_rekka2_prep_garra", "CLIP_GARRA2_TICK_Q", "CLIP_GARRA_DARK2"),
 ("dk9_rekka3_prep_garra", "CLIP_GARRA3_TICK_Q", "CLIP_GARRA_DARK3"),
 ("dk9_garra_recuo_prep", "CLIP_DARK_DASH_TRAS_TICK_Q", "CLIP_DASH_TRAS_DARK"),
 ("dk9_garra_aerea_prep", "CLIP_DARK_PULAR_TICK_Q", "CLIP_PULO_DARK"),
 ("dk9_especial_prep_garras", "CLIP_DARK_MAX_TICK_Q", "CLIP_SUPER_DARK"),
]
FRAME0 = 578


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
        if i in usados or not sem_hit or i == 0 or i == n - 1:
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
    if "ATLAS_EXTRA8_2026_12_27" in src and manifesto_p.exists():
        print("3ds: atlas extra8 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    enum = valores_enum(src)
    registros = []
    # 1) PNGs + .t3s + stub
    idle = Image.open(gfx / "darkness_var43.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    molde = Image.new("RGBA", (128, 104), (0, 0, 0, 0))
    molde.putpixel((0, 103), (0, 0, 0, 255))
    linhas = ["--atlas -f rgba5551 -z auto"]
    for i, (pose, _c3, _cr) in enumerate(POSES):
        tela, fator = encaixar(MOB / "guigo/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_darkness3_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_darkness3.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_darkness3_t3x.h").write_text(
        "/* stub atlas extra_darkness3 p/ syntax check "
        "(2026-12-27 atlas extra8) */\n"
        "static const unsigned char extra_darkness3_t3x[]={0};\n"
        "static const unsigned int extra_darkness3_t3x_size=1;\n")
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
        novo = f"FR_XD3_{i:02d}"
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

    troca('#include "extra_jao2_t3x.h" /* ATLAS_EXTRA7_2026_12_27 */',
          '#include "extra_jao2_t3x.h" /* ATLAS_EXTRA7_2026_12_27 */\n'
          '#include "extra_darkness3_t3x.h" /* ATLAS_EXTRA8_2026_12_27 */')
    defs = [f"#define FR_XD3_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XJ2_23 577",
          "#define FR_XJ2_23 577\n"
          "/* ATLAS_EXTRA8_2026_12_27 frames extra 578-601 (dk9_* Darkness) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.319.0"',
          '#define VERSAO_JOGO "0.320.0" /* ATLAS_EXTRA8_2026_12_27: '
          'atlas novo extra_darkness3 (24 poses dk9_* do Darkness '
          'triplo9 sem slot) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos; Jhonatan fora; '
          'local sem subir, nao pronto */ /* 0.319.0')
    troca("if(frame<0)frame=0;if(frame>577)frame=577; /* ATLAS_EXTRA7_2026_12_27 */",
          "if(frame<0)frame=0;if(frame>601)frame=601; /* ATLAS_EXTRA8_2026_12_27 */")
    m = re.search(r"static const short EXTRA_EQ\[272\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 296
    src = (src[:m.start()] + f"static const short EXTRA_EQ[296]="
           f"{{{eq_total}}};" + src[m.end():])
    troca("frame<554?6:7; /* ATLAS_EXTRA7_2026_12_27 */",
          "frame<554?6:frame<578?7:0; /* ATLAS_EXTRA8_2026_12_27 */")
    troca("frame<554?extraSombra3:extraJao2;",
          "frame<554?extraSombra3:frame<578?extraJao2:extraDarkness3;")
    troca("frame<554?frame-530:frame-554;",
          "frame<554?frame-530:frame<578?frame-554:frame-578;")
    # nn: else ja e 24, sem mudanca
    troca("static C2D_SpriteSheet extraJao2; /* ATLAS_EXTRA7_2026_12_27 */",
          "static C2D_SpriteSheet extraJao2; /* ATLAS_EXTRA7_2026_12_27 */\n"
          "static C2D_SpriteSheet extraDarkness3; /* ATLAS_EXTRA8_2026_12_27 */")
    troca(" else if(!quer&&extraJao2){\n"
          "  C2D_SpriteSheetFree(extraJao2);extraJao2=NULL;}}",
          " else if(!quer&&extraJao2){\n"
          "  C2D_SpriteSheetFree(extraJao2);extraJao2=NULL;}\n"
          " /* ATLAS_EXTRA8_2026_12_27: dk9_* do Darkness so residente */\n"
          " if(quer&&atlasResidente[0]&&!extraDarkness3)\n"
          "  extraDarkness3=carregarAtlas(extra_darkness3_t3x,\n"
          "   extra_darkness3_t3x_size);\n"
          " else if(!quer&&extraDarkness3){\n"
          "  C2D_SpriteSheetFree(extraDarkness3);extraDarkness3=NULL;}}")
    troca(" if(quem==0&&extraDarkness2){C2D_SpriteSheetFree(extraDarkness2);extraDarkness2=NULL;} /* ATLAS_EXTRA3_2026_12_27 */",
          " if(quem==0&&extraDarkness2){C2D_SpriteSheetFree(extraDarkness2);extraDarkness2=NULL;} /* ATLAS_EXTRA3_2026_12_27 */\n"
          " if(quem==0&&extraDarkness3){C2D_SpriteSheetFree(extraDarkness3);extraDarkness3=NULL;} /* ATLAS_EXTRA8_2026_12_27 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>577)return; /* ATLAS_EXTRA7_2026_12_27 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>601)return; /* ATLAS_EXTRA8_2026_12_27 */")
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
    man = {"data": "2026-12-27", "plataforma": "3ds", "total": 24,
           "gfx_entradas": len(entradas), "gfx_bytes": len(dados),
           "gfx_sha256": sha, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"3ds: 24 poses extra8, gfx.zip {len(entradas)} "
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
    if "ATLAS_EXTRA8_2026_12_27" in src and manifesto_p.exists():
        print("r36s: atlas extra8 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    destino = base / "gamedata/sprites/guigo/skin1"
    idle = Image.open(destino / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    enum_toks = re.findall(r"POSE_[A-Z_0-9]+", re.search(
        r"enum \{ POSE_IDLE,(.*?)\};", src, re.S).group(0))
    assert len(enum_toks) == 222, len(enum_toks)
    base_b = [int(x) for x in re.findall(r"\d+", re.search(
        r"static const int BASE_B\[151\]=\{(.*?)\};", src, re.S).group(1))]
    assert len(base_b) == 151, len(base_b)

    def pose_base(tok):
        i = enum_toks.index(tok)
        return base_b[i - 71] if 71 <= i < 222 else i
    tabelas = {}
    for t in ("POSE_ALT", "POSE_ANC", "DARK_W", "DARK_H",
              "DARKD_W", "DARKD_ANC"):
        tabelas[t] = [int(x) for x in re.findall(r"-?\d+", re.sub(
            r"/\*.*?\*/", "", re.search(
                r"static const int " + t + r"\[NPOSE\] = \{(.*?)\n\};",
                src, re.S).group(1), flags=re.S))]
        assert len(tabelas[t]) == 222, (t, len(tabelas[t]))
    registros = []
    usados = {}
    novos_tokens = []
    for i, (pose, _c3, clip) in enumerate(POSES):
        token = "POSE_XD9_" + pose[4:].upper()
        novos_tokens.append(token)
        m = re.search(r"(static const QuadroClip " + clip +
                      r"\[[^\]]+\]\s*=\s*\{)(.*?)(\};)", src, re.S)
        assert m, clip
        corpo = m.group(2)
        entradas = [(cm.group(1), True, cm.span()) for cm in
                    re.finditer(r"\{(POSE_[A-Z_0-9]+)\s*,", corpo)]
        # quadros com canvas-base alto p/ nao achatar a pose
        # (derrota/cair em quadro deitado 281x78, max estreito)
        override = {"dk9_derrota_joelhos_garras": 23,
                    "dk9_cair_costas_garras": 16,
                    "dk9_max_carga_garras": 13}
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
                          "pose_idx": 222 + i, "arquivo": arq,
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

    troca("#define NPOSE 222",
          "#define NPOSE 246 /* ATLAS_EXTRA8_2026_12_27: "
          "+24 poses dk9_* do Darkness sem slot */")
    troca("POSE_XS_EMPURRAO_CD_PREP_GARRAS };",
          "POSE_XS_EMPURRAO_CD_PREP_GARRAS, /* ATLAS_EXTRA8_2026_12_27 */ "
          + ",".join(novos_tokens) + " };")
    troca('"extra_s_empurrao_cd_prep_garras"\n};',
          '"extra_s_empurrao_cd_prep_garras",'
          + ",".join(f'"extra_{r["pose"]}"' for r in registros) + "\n};")
    for tabela, chave in (("POSE_ALT", "alt"), ("POSE_ANC", "anc")):
        m = re.search(r"(static const int " + tabela +
                      r"\[NPOSE\] = \{.*?)(\n\};)", src, re.S)
        assert m, tabela
        extra = "," + ",".join(str(r[chave]) for r in registros)
        src = src[:m.end(1)] + extra + src[m.start(2):]
    m = re.search(r"(static const int DARKD_W\[NPOSE\] = \{.*?)(\n\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(
        str(tabelas["DARKD_W"][r["base_idx"]] or
            tabelas["DARK_W"][r["base_idx"]]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    m = re.search(r"(static const int DARKD_ANC\[NPOSE\] = \{.*?)(\n\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(
        str(tabelas["DARKD_ANC"][r["base_idx"]] or
            tabelas["POSE_ANC"][r["base_idx"]]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    for tabela, dim in (("DARK_W", 0), ("DARK_H", 1)):
        m = re.search(r"(static const int " + tabela +
                      r"\[NPOSE\] = \{.*?)(\n\};)", src, re.S)
        assert m, tabela
        extra = "," + ",".join(str(r["canvas"][dim]) for r in registros)
        src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("static const int BASE_B[151]={",
          "static const int BASE_B[175]={")
    m = re.search(r"(static const int BASE_B\[\d+\]=\{[^}]*?)(\n?\};)",
                  src, re.S)
    assert m
    extra = "," + ",".join(str(r["base_idx"]) for r in registros)
    src = src[:m.end(1)] + extra + src[m.start(2):]
    troca("return pose>=71&&pose<222?BASE_B[pose-71]:pose; }",
          "return pose>=71&&pose<246?BASE_B[pose-71]:pose; }"
          " /* ATLAS_EXTRA8_2026_12_27 */")
    troca("    case POSE_XS_EMPURRAO_CD_PREP_GARRAS: return 1;",
          "    case POSE_XS_EMPURRAO_CD_PREP_GARRAS: return 1;\n"
          "    /* ATLAS_EXTRA8_2026_12_27: POSE_XD9_* so no Darkness */\n"
          + "\n".join(f"    case {t}:" for t in novos_tokens)
          + " return 1;")
    # pinos de contagem/teto acompanham NPOSE novo
    src = src.replace("#define TEX_MAX 402",
                      "#define TEX_MAX 426 /* ATLAS_EXTRA8_2026_12_27: "
                      "pior par 246+179=425 */")
    src = src.replace("TEX_MAX!=402", "TEX_MAX!=426")
    src = src.replace("NPOSE+180!=402", "NPOSE+180!=426")
    src = src.replace("texTotal!=402", "texTotal!=426")
    src = src.replace("texTotal!=401", "texTotal!=425")
    src = src.replace("NCHAR*NPOSE!=2442", "NCHAR*NPOSE!=2706")
    src = src.replace("NPOSE!=222", "NPOSE!=246")
    src = src.replace("conta[0]!=222", "conta[0]!=246")
    src = src.replace("222+179>TEX_MAX", "246+179>TEX_MAX")
    src = src.replace("proprias+golpes+151!=NPOSE",
                      "proprias+golpes+175!=NPOSE")
    src = src.replace('"2.215.0"', '"2.216.0"')
    troca('#define VERSAO "2.216.0"',
          '#define VERSAO "2.216.0" /* ATLAS_EXTRA8_2026_12_27: '
          '24 poses dk9_* do Darkness sem slot viram POSE_XD9_* '
          'com PNG proprio, token trocado em clip proprio '
          '(andar-tras/recuo/aerea/especial em clip vizinho, declarado), '
          'ticks/transform intactos; Jhonatan fora; local '
          'sem subir, nao pronto */')
    main_p.write_text(src)
    man = {"data": "2026-12-27", "plataforma": "r36s",
           "total": n, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"r36s: {n} poses extra8 do Darkness")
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
