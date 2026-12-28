"""Atlas extra 9 -- 2026-12-27 manha (local, sem subir).

Aplica as 24 poses bt10_* do Batuta (triplo10, Mobile 0.348.0)
que ficaram sem slot no 3DS. Atlas novo extra_batuta4 em
rgba5551, frames 866-889, tokens FR_XB4_00..23, carregado so
no par solo/selecao (igual var/meio/extra; turma/menu/time nao
carregam e caem no equivalente = token original do clip, heap
dos conjuntos grandes identico). Token trocado num quadro sem
hitbox do clip semantico; ticks/transform/caixas intactos.
Clips vizinhos: andar-tras no andar, rasteira no chute,
chute/soco aereo no pular, empurrao/ombrada na prensa,
sismico/soco baixo no punho/soco, especial no super,
impacto/recuo no bloquear -- declarado.
Nada apagado, levas/historia intactas, Sombra sem duplicar.
65%/35%, Jhonatan fora.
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
 ("bt10_esquiva_saida", "CLIP_BATUTA_ESQUIVA_TICK_Q"),
 ("bt10_tonto_saida", "CLIP_BATUTA_TONTO_TICK_Q"),
 ("bt10_cair_saida", "CLIP_BATUTA_CAIR_CHAO_TICK_Q"),
 ("bt10_rolamento_saida", "CLIP_BATUTA_ROLAMENTO_TICK_Q"),
 ("bt10_andar_tras_saida", "CLIP_BATUTA_ANDAR_TICK_Q"),
 ("bt10_taunt_saida", "CLIP_BATUTA_TAUNT_TICK_Q"),
 ("bt10_max_saida", "CLIP_BATUTA_MAX_TICK_Q"),
 ("bt10_vitoria_saida", "CLIP_BATUTA_VITORIA_TICK_Q"),
 ("bt10_rasteira_saida", "CLIP_BATUTA_CHUTE_TICK_Q"),
 ("bt10_chute_aereo_saida", "CLIP_BATUTA_PULAR_TICK_Q"),
 ("bt10_empurrao_saida", "CLIP_BATUTA_PRENSA_TICK_Q"),
 ("bt10_ombrada_saida", "CLIP_BATUTA_PRENSA_TICK_Q"),
 ("bt10_sismico_saida", "CLIP_BATUTA_PUNHO_TICK_Q"),
 ("bt10_soco_baixo_saida", "CLIP_BATUTA_SOCO_TICK_Q"),
 ("bt10_agarrao_saida", "CLIP_BATUTA_AGARRAO_TICK_Q"),
 ("bt10_levantar_saida", "CLIP_BATUTA_LEVANTAR_TICK_Q"),
 ("bt10_rec_aerea_saida", "CLIP_BATUTA_REC_AEREA_TICK_Q"),
 ("bt10_derrota_saida", "CLIP_BATUTA_CAIR_KO_TICK_Q"),
 ("bt10_soco_aereo_saida", "CLIP_BATUTA_PULAR_TICK_Q"),
 ("bt10_impacto_saida", "CLIP_BATUTA_BLOQUEAR_TICK_Q"),
 ("bt10_bloquear_saida", "CLIP_BATUTA_BLOQUEAR_TICK_Q"),
 ("bt10_agachar_saida", "CLIP_BATUTA_AGACHAR_TICK_Q"),
 ("bt10_especial_saida", "CLIP_BATUTA_SUPER_TICK_Q"),
 ("bt10_recuo_final", "CLIP_BATUTA_BLOQUEAR_TICK_Q"),
]
FRAME0 = 866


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
    if "TRIPLO10_BATUTA_2026_12_27" in src and manifesto_p.exists():
        print("3ds: atlas extra batuta4 ja aplicado (idempotente)")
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
        arq = f"extra_batuta4_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        telas.append(tela)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_batuta4.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_batuta4_t3x.h").write_text(
        "/* stub atlas extra_batuta4 p/ syntax check "
        "(2026-12-27 triplo10 batuta) */\n"
        "static const unsigned char extra_batuta4_t3x[]={0};\n"
        "static const unsigned int extra_batuta4_t3x_size=1;\n")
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
        novo = f"FR_XB4_{i:02d}"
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

    troca('#include "extra_darkness4_t3x.h" /* TRIPLO10_DARKNESS_2026_12_27 */',
          '#include "extra_darkness4_t3x.h" /* TRIPLO10_DARKNESS_2026_12_27 */\n'
          '#include "extra_batuta4_t3x.h" /* TRIPLO10_BATUTA_2026_12_27 */')
    defs = [f"#define FR_XB4_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XD4_23 865",
          "#define FR_XD4_23 865\n"
          "/* TRIPLO10_BATUTA_2026_12_27 frames extra 866-889 (bt10_* Batuta) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.336.0"',
          '#define VERSAO_JOGO "0.337.0" /* TRIPLO10_BATUTA_2026_12_27: '
          'atlas novo extra_batuta4 (24 poses bt10_* do Batuta '
          'triplo10) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos; Jhonatan fora; '
          'Batuta 264->288; Jhonatan fora; local sem subir, nao pronto */ /* 0.336.0')
    troca("if(frame<0)frame=0;if(frame>865)frame=865; /* TRIPLO10_DARKNESS_2026_12_27 */",
          "if(frame<0)frame=0;if(frame>889)frame=889; /* TRIPLO10_BATUTA_2026_12_27 */")
    m = re.search(r"static const short EXTRA_EQ\[560\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 584
    src = (src[:m.start()] + f"static const short EXTRA_EQ[584]="
           f"{{{eq_total}}};" + src[m.end():])
    troca("frame<818?7:frame<842?11:0;",
          "frame<818?7:frame<842?11:frame<866?0:1;")
    troca("frame<818?extraJao3:frame<842?extraPv2:extraDarkness4;",
          "frame<818?extraJao3:frame<842?extraPv2:frame<866?extraDarkness4:extraBatuta4;")
    troca("frame<818?frame-794:frame<842?frame-818:frame-842;",
          "frame<818?frame-794:frame<842?frame-818:frame<866?frame-842:frame-866;")
    troca("static C2D_SpriteSheet extraDarkness4; /* TRIPLO10_DARKNESS_2026_12_27 */",
          "static C2D_SpriteSheet extraDarkness4; /* TRIPLO10_DARKNESS_2026_12_27 */\n"
          "static C2D_SpriteSheet extraBatuta4; /* TRIPLO10_BATUTA_2026_12_27 */")
    troca(" else if(!quer&&extraDarkness4){\n"
          "  C2D_SpriteSheetFree(extraDarkness4);extraDarkness4=NULL;}",
          " else if(!quer&&extraDarkness4){\n"
          "  C2D_SpriteSheetFree(extraDarkness4);extraDarkness4=NULL;}\n"
          " /* TRIPLO10_BATUTA_2026_12_27: bt10_* do Batuta so residente */\n"
          " if(quer&&atlasResidente[1]&&!extraBatuta4)\n"
          "  extraBatuta4=carregarAtlas(extra_batuta4_t3x,\n"
          "   extra_batuta4_t3x_size);\n"
          " else if(!quer&&extraBatuta4){\n"
          "  C2D_SpriteSheetFree(extraBatuta4);extraBatuta4=NULL;}")
    troca(" if(quem==0&&extraDarkness4){C2D_SpriteSheetFree(extraDarkness4);extraDarkness4=NULL;} /* TRIPLO10_DARKNESS_2026_12_27 */",
          " if(quem==0&&extraDarkness4){C2D_SpriteSheetFree(extraDarkness4);extraDarkness4=NULL;} /* TRIPLO10_DARKNESS_2026_12_27 */\n"
          " if(quem==1&&extraBatuta4){C2D_SpriteSheetFree(extraBatuta4);extraBatuta4=NULL;} /* TRIPLO10_BATUTA_2026_12_27 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>865)return; /* TRIPLO10_DARKNESS_2026_12_27 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>889)return; /* TRIPLO10_BATUTA_2026_12_27 */")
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
    print(f"3ds: 24 poses extra batuta4, gfx.zip {len(entradas)} "
          f"entradas/{len(dados)} bytes sha256 {sha[:12]}")
    for r in registros:
        print(r["pose"], "frame", r["frame"], r["clip"], "quadro",
              r["quadro"], r["token_antes"], "->", r["token"],
              "eq", r["equivalente"], "canvas", r["canvas"])
    return man


if __name__ == "__main__":
    aplicar_3ds()
