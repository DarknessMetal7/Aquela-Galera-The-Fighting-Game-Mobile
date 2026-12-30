#!/usr/bin/env python3
"""Atlas extra 7 -- 2026-12-27 manha (local, sem subir).

Aplica as 24 poses j7_* do Jao (triplo7, Mobile 0.334.0)
que ficaram sem slot no 3DS (0/24). Atlas novo extra_jao2
em rgba5551, frames 554-577, tokens FR_XJ2_00..23, carregado
so no par solo/selecao (igual var/meio/extra; turma/menu/time
nao carregam e caem no equivalente = token original do clip,
heap dos conjuntos grandes identico). Token trocado num quadro
sem hitbox do clip semantico; ticks/transform/caixas intactos.
Nada apagado, levas/historia intactas, Sombra sem duplicar
(quem!=7 cai no equivalente, igual extra_jao).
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
 ("j7_entrada_gorro", "CLIP_ENTRADA_Q"),
 ("j7_taunt_chamando", "CLIP_TAUNT_Q"),
 ("j7_vitoria_bracos_alto", "CLIP_VITORIA_Q"),
 ("j7_tonto_maos_cabeca", "CLIP_TONTO_Q"),
 ("j7_derrota_joelhos", "CLIP_JAO_CAIR_KO_TICK_Q"),
 ("j7_andar_passo", "CLIP_JAO_ANDAR_TICK_Q"),
 ("j7_andar_tras_passo", "CLIP_JAO_DASH_TRAS_TICK_Q"),
 ("j7_correr_passo", "CLIP_JAO_CORRER_TICK_Q"),
 ("j7_pular_joelhos", "CLIP_PULAR_Q"),
 ("j7_rolamento_ombro", "CLIP_JAO_ROLAMENTO_TICK_Q"),
 ("j7_esquiva_recuo", "CLIP_JAO_ESQUIVA_TICK_Q"),
 ("j7_cair_costas", "CLIP_JAO_CAIR_TICK_Q"),
 ("j7_levantar_apoio", "CLIP_JAO_LEVANTAR_TICK_Q"),
 ("j7_rec_aerea_giro", "CLIP_REC_AEREA_Q"),
 ("j7_max_carga", "CLIP_MAX_Q"),
 ("j7_dash_frente_baixo", "CLIP_DASH_FRENTE_Q"),
 ("j7_virar_passo", "CLIP_VIRAR_Q"),
 ("j7_freada_derrapagem", "CLIP_JAO_CORRER_TICK_Q"), # skid generico sem quadro livre (extra2)
 ("j7_rasteira_prep", "CLIP_CHUTE_Q"),
 ("j7_soco_prep", "CLIP_SOCO_Q"),
 ("j7_chute_prep", "CLIP_CHUTE_Q"),
 ("j7_empurrao_cd_prep", "CLIP_SOCO_Q"),
 ("j7_recuo_prep", "CLIP_JAO_DASH_TRAS_TICK_Q"),
 ("j7_forte_prep", "CLIP_SOCO_Q"),
]
FRAME0 = 554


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
    if "ATLAS_EXTRA7_2026_12_27" in src and manifesto_p.exists():
        print("3ds: atlas extra7 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    enum = valores_enum(src)
    registros = []
    idle = Image.open(gfx / "joao_var43.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    molde = Image.new("RGBA", (128, 104), (0, 0, 0, 0))
    molde.putpixel((0, 103), (0, 0, 0, 255))
    linhas = ["--atlas -f rgba5551 -z auto"]
    for i, (pose, _c) in enumerate(POSES):
        tela, fator = encaixar(MOB / "joao/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_jao2_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_jao2.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_jao2_t3x.h").write_text(
        "/* stub atlas extra_jao2 p/ syntax check "
        "(2026-12-27 atlas extra7) */\n"
        "static const unsigned char extra_jao2_t3x[]={0};\n"
        "static const unsigned int extra_jao2_t3x_size=1;\n")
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
        novo = f"FR_XJ2_{i:02d}"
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

    troca('#include "extra_sombra3_t3x.h" /* TRIPLO7_SOMBRA_2026_12_27 */',
          '#include "extra_sombra3_t3x.h" /* TRIPLO7_SOMBRA_2026_12_27 */\n'
          '#include "extra_jao2_t3x.h" /* ATLAS_EXTRA7_2026_12_27 */')
    defs = [f"#define FR_XJ2_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XS3_23 553",
          "#define FR_XS3_23 553\n"
          "/* ATLAS_EXTRA7_2026_12_27 frames extra 554-577 (j7_* Jao) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.316.0"',
          '#define VERSAO_JOGO "0.317.0" /* ATLAS_EXTRA7_2026_12_27: '
          'atlas novo extra_jao2 (24 poses j7_* do Jao '
          'triplo7 sem slot) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos; Jhonatan fora; '
          'local sem subir, nao pronto */ /* 0.316.0')
    troca("if(frame<0)frame=0;if(frame>553)frame=553; /* TRIPLO7_SOMBRA_2026_12_27 */",
          "if(frame<0)frame=0;if(frame>577)frame=577; /* ATLAS_EXTRA7_2026_12_27 */")
    m = re.search(r"static const short EXTRA_EQ\[248\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 272
    src = (src[:m.start()] + f"static const short EXTRA_EQ[272]="
           f"{{{eq_total}}};" + src[m.end():])
    troca("  int dono=frame<311?0:frame<339?1:frame<394?6:frame<398?2:frame<401?3:frame<403?4:frame<410?5:frame<416?7:frame<422?9:frame<428?10:frame<434?11:frame<458?0:frame<482?1:frame<506?5:frame<530?3:6; /* TRIPLO7_SOMBRA_2026_12_27 */",
          "  int dono=frame<311?0:frame<339?1:frame<394?6:frame<398?2:frame<401?3:frame<403?4:frame<410?5:frame<416?7:frame<422?9:frame<428?10:frame<434?11:frame<458?0:frame<482?1:frame<506?5:frame<530?3:frame<554?6:7; /* ATLAS_EXTRA7_2026_12_27 */")
    troca("   frame<434?extraPv:frame<458?extraDarkness2:frame<482?extraBatuta2:frame<506?extraAlex2:frame<530?extraPiu2:extraSombra3;",
          "   frame<434?extraPv:frame<458?extraDarkness2:frame<482?extraBatuta2:frame<506?extraAlex2:frame<530?extraPiu2:frame<554?extraSombra3:extraJao2;")
    m = re.search(r"  int idx=frame<311[^\n]*;", src)
    assert m, "idx"
    troca(m.group(0),
          "  int idx=frame<311?frame-306:frame<339?frame-311:"
          "frame<370?frame-339:frame<394?frame-370:"
          "frame<398?frame-394:frame<401?frame-398:"
          "frame<403?frame-401:frame<410?frame-403:"
          "frame<416?frame-410:frame<422?frame-416:"
          "frame<428?frame-422:frame<434?frame-428:"
          "frame<458?frame-434:frame<482?frame-458:frame<506?frame-482:frame<530?frame-506:frame<554?frame-530:frame-554;")
    m = re.search(r"  int nn=frame<311[^\n]*;", src)
    assert m, "nn"
    troca(m.group(0),
          "  int nn=frame<311?5:frame<339?28:frame<370?31:"
          "frame<394?24:frame<398?4:frame<401?3:frame<403?2:"
          "frame<410?7:frame<434?6:24;")
    troca("static C2D_SpriteSheet extraSombra3; /* TRIPLO7_SOMBRA_2026_12_27 */",
          "static C2D_SpriteSheet extraSombra3; /* TRIPLO7_SOMBRA_2026_12_27 */\n"
          "static C2D_SpriteSheet extraJao2; /* ATLAS_EXTRA7_2026_12_27 */")
    troca(" else if(!quer&&extraPiu2){\n"
          "  C2D_SpriteSheetFree(extraPiu2);extraPiu2=NULL;}}",
          " else if(!quer&&extraPiu2){\n"
          "  C2D_SpriteSheetFree(extraPiu2);extraPiu2=NULL;}\n"
          " /* ATLAS_EXTRA7_2026_12_27: j7_* do Jao so residente */\n"
          " if(quer&&atlasResidente[7]&&!extraJao2)\n"
          "  extraJao2=carregarAtlas(extra_jao2_t3x,\n"
          "   extra_jao2_t3x_size);\n"
          " else if(!quer&&extraJao2){\n"
          "  C2D_SpriteSheetFree(extraJao2);extraJao2=NULL;}}")
    troca(" if(quem==7&&extraJao){C2D_SpriteSheetFree(extraJao);extraJao=NULL;}",
          " if(quem==7&&extraJao){C2D_SpriteSheetFree(extraJao);extraJao=NULL;}\n"
          " if(quem==7&&extraJao2){C2D_SpriteSheetFree(extraJao2);extraJao2=NULL;} /* ATLAS_EXTRA7_2026_12_27 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>553)return; /* TRIPLO7_SOMBRA_2026_12_27 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>577)return; /* ATLAS_EXTRA7_2026_12_27 */")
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
    print(f"3ds: 24 poses extra7, gfx.zip {len(entradas)} "
          f"entradas/{len(dados)} bytes sha256 {sha[:12]}")
    for r in registros:
        print(r["pose"], "frame", r["frame"], r["clip"], "quadro",
              r["quadro"], r["token_antes"], "->", r["token"],
              "eq", r["equivalente"], "canvas", r["canvas"])
    return man


if __name__ == "__main__":
    aplicar_3ds()
