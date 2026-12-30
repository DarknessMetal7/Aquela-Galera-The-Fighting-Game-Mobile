"""Atlas extra 9 -- 2026-12-27 manha (local, sem subir).

Aplica as 24 poses bt9_* do Batuta (triplo9, Mobile 0.337.0)
que ficaram sem slot no 3DS. Atlas novo extra_batuta3 em
rgba5551, frames 602-625, tokens FR_XB3_00..23, carregado so
no par solo/selecao (igual var/meio/extra; turma/menu/time nao
carregam e caem no equivalente = token original do clip, heap
dos conjuntos grandes identico). Token trocado num quadro sem
hitbox do clip semantico; ticks/transform/caixas intactos.
Sem clip dedicado para andar-tras (clip andar), ombrada
(prensa), onda/sismico (punho), chute/soco pesado (chute/soco),
especial (super) e recuo saida (bloquear) -- declarado.
Nada apagado, levas/historia intactas, Sombra sem duplicar.
60%/40%, Jhonatan fora.
"""
import hashlib
import importlib.util
import json
import re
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

POSES = [
 ("bt9_entrada_passo", "CLIP_BATUTA_ENTRADA_TICK_Q"),
 ("bt9_taunt_chamando", "CLIP_BATUTA_TAUNT_TICK_Q"),
 ("bt9_vitoria_punho_alto", "CLIP_BATUTA_VITORIA_TICK_Q"),
 ("bt9_tonto_cambaleia", "CLIP_BATUTA_TONTO_TICK_Q"),
 ("bt9_derrota_joelhos", "CLIP_BATUTA_CAIR_KO_TICK_Q"),
 ("bt9_andar_passo", "CLIP_BATUTA_ANDAR_TICK_Q"),
 ("bt9_andar_tras_passo", "CLIP_BATUTA_ANDAR_TICK_Q"),
 ("bt9_correr_passada", "CLIP_BATUTA_CORRER_TICK_Q"),
 ("bt9_pular_subindo", "CLIP_BATUTA_PULAR_TICK_Q"),
 ("bt9_rolamento_bola", "CLIP_BATUTA_ROLAMENTO_TICK_Q"),
 ("bt9_esquiva_passo", "CLIP_BATUTA_ESQUIVA_TICK_Q"),
 ("bt9_cair_costas", "CLIP_BATUTA_CAIR_CHAO_TICK_Q"),
 ("bt9_levantar_apoio", "CLIP_BATUTA_LEVANTAR_TICK_Q"),
 ("bt9_rec_aerea_giro", "CLIP_BATUTA_REC_AEREA_TICK_Q"),
 ("bt9_max_aura", "CLIP_BATUTA_MAX_TICK_Q"),
 ("bt9_virar_defesa", "CLIP_BATUTA_VIRAR_TICK_Q"),
 ("bt9_freada_poeira", "CLIP_BATUTA_SKID_TICK_Q"),
 ("bt9_ombrada_prep", "CLIP_BATUTA_PRENSA_TICK_Q"),
 ("bt9_onda_prep", "CLIP_BATUTA_PUNHO_TICK_Q"),
 ("bt9_sismico_prep", "CLIP_BATUTA_PUNHO_TICK_Q"),
 ("bt9_chute_pesado_prep", "CLIP_BATUTA_CHUTE_TICK_Q"),
 ("bt9_soco_pesado_prep", "CLIP_BATUTA_SOCO_TICK_Q"),
 ("bt9_especial_prep", "CLIP_BATUTA_SUPER_TICK_Q"),
 ("bt9_recuo_saida", "CLIP_BATUTA_BLOQUEAR_TICK_Q"),
]
FRAME0 = 602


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
        if tok.startswith("FR_X"):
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
    if "ATLAS_EXTRA9_2026_12_27" in src and manifesto_p.exists():
        print("3ds: atlas extra9 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    enum = valores_enum(src)
    registros = []
    idle = Image.open(gfx / "batuta_var43.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    molde = Image.new("RGBA", (128, 104), (0, 0, 0, 0))
    molde.putpixel((0, 103), (0, 0, 0, 255))
    linhas = ["--atlas -f rgba5551 -z auto"]
    telas = []
    for i, (pose, _c) in enumerate(POSES):
        tela, fator = encaixar(MOB / "rodolpho/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_batuta3_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        telas.append(tela)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_batuta3.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_batuta3_t3x.h").write_text(
        "/* stub atlas extra_batuta3 p/ syntax check "
        "(2026-12-27 atlas extra9) */\n"
        "static const unsigned char extra_batuta3_t3x[]={0};\n"
        "static const unsigned int extra_batuta3_t3x_size=1;\n")
    # contato (nao e captura)
    contato = Image.new("RGBA", (128 * 6, 104 * 4), (40, 40, 48, 255))
    for i, tela in enumerate(telas):
        contato.alpha_composite(tela, ((i % 6) * 128, (i // 6) * 104))
    contato.save(AQUI / "contato-extra-batuta3.png")
    usados = {}
    eq = []
    for i, (pose, clip) in enumerate(POSES):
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
        novo = f"FR_XB3_{i:02d}"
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

    troca('#include "extra_darkness3_t3x.h" /* ATLAS_EXTRA8_2026_12_27 */',
          '#include "extra_darkness3_t3x.h" /* ATLAS_EXTRA8_2026_12_27 */\n'
          '#include "extra_batuta3_t3x.h" /* ATLAS_EXTRA9_2026_12_27 */')
    defs = [f"#define FR_XB3_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XD3_23 601",
          "#define FR_XD3_23 601\n"
          "/* ATLAS_EXTRA9_2026_12_27 frames extra 602-625 (bt9_* Batuta) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.321.0"',
          '#define VERSAO_JOGO "0.322.0" /* ATLAS_EXTRA9_2026_12_27: '
          'atlas novo extra_batuta3 (24 poses bt9_* do Batuta '
          'triplo9 sem slot) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos; Jhonatan fora; '
          'local sem subir, nao pronto */ /* 0.321.0')
    troca("if(frame<0)frame=0;if(frame>601)frame=601; /* ATLAS_EXTRA8_2026_12_27 */",
          "if(frame<0)frame=0;if(frame>625)frame=625; /* ATLAS_EXTRA9_2026_12_27 */")
    m = re.search(r"static const short EXTRA_EQ\[296\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 320
    src = (src[:m.start()] + f"static const short EXTRA_EQ[320]="
           f"{{{eq_total}}};" + src[m.end():])
    troca("frame<554?6:frame<578?7:0; /* ATLAS_EXTRA8_2026_12_27 */",
          "frame<554?6:frame<578?7:frame<602?0:1; /* ATLAS_EXTRA9_2026_12_27 */")
    troca("frame<554?extraSombra3:frame<578?extraJao2:extraDarkness3;",
          "frame<554?extraSombra3:frame<578?extraJao2:frame<602?extraDarkness3:extraBatuta3;")
    troca("frame<554?frame-530:frame<578?frame-554:frame-578;",
          "frame<554?frame-530:frame<578?frame-554:frame<602?frame-578:frame-602;")
    troca("static C2D_SpriteSheet extraDarkness3; /* ATLAS_EXTRA8_2026_12_27 */",
          "static C2D_SpriteSheet extraDarkness3; /* ATLAS_EXTRA8_2026_12_27 */\n"
          "static C2D_SpriteSheet extraBatuta3; /* ATLAS_EXTRA9_2026_12_27 */")
    troca(" else if(!quer&&extraDarkness3){\n"
          "  C2D_SpriteSheetFree(extraDarkness3);extraDarkness3=NULL;}}",
          " else if(!quer&&extraDarkness3){\n"
          "  C2D_SpriteSheetFree(extraDarkness3);extraDarkness3=NULL;}\n"
          " /* ATLAS_EXTRA9_2026_12_27: bt9_* do Batuta so residente */\n"
          " if(quer&&atlasResidente[1]&&!extraBatuta3)\n"
          "  extraBatuta3=carregarAtlas(extra_batuta3_t3x,\n"
          "   extra_batuta3_t3x_size);\n"
          " else if(!quer&&extraBatuta3){\n"
          "  C2D_SpriteSheetFree(extraBatuta3);extraBatuta3=NULL;}}")
    troca(" if(quem==1&&extraBatuta2){C2D_SpriteSheetFree(extraBatuta2);extraBatuta2=NULL;} /* ATLAS_EXTRA4_2026_12_27 */",
          " if(quem==1&&extraBatuta2){C2D_SpriteSheetFree(extraBatuta2);extraBatuta2=NULL;} /* ATLAS_EXTRA4_2026_12_27 */\n"
          " if(quem==1&&extraBatuta3){C2D_SpriteSheetFree(extraBatuta3);extraBatuta3=NULL;} /* ATLAS_EXTRA9_2026_12_27 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>601)return; /* ATLAS_EXTRA8_2026_12_27 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>625)return; /* ATLAS_EXTRA9_2026_12_27 */")
    main_p.write_text(src)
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
    print(f"3ds: 24 poses extra9, gfx.zip {len(entradas)} "
          f"entradas/{len(dados)} bytes sha256 {sha[:12]}")
    for r in registros:
        print(r["pose"], "frame", r["frame"], r["clip"], "quadro",
              r["quadro"], r["token_antes"], "->", r["token"],
              "eq", r["equivalente"], "canvas", r["canvas"])
    return man


if __name__ == "__main__":
    aplicar_3ds()
