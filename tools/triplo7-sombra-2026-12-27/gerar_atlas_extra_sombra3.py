#!/usr/bin/env python3
"""Atlas extra sombra3 -- triplo7 Sombra 2026-12-27 manha (local, sem subir).

Aplica as 24 poses so7_* do Sombra (triplo7, Mobile 0.331.0)
sem slot livre no 3DS. Atlas novo extra_sombra3
em rgba5551, frames 530-553, tokens FR_XS3_00..23, carregado
so no par solo/selecao (igual var/meio/extra; turma/menu/time
nao carregam e caem no equivalente = token original do clip,
heap dos conjuntos grandes identico). Token trocado num quadro
sem hitbox do clip semantico; ticks/transform/caixas intactos.
Nada apagado, levas/historia intactas, Sombra sem duplicar
(quem!=6 cai no equivalente, igual extra_sombra2).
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
 ("so7_entrada_surgindo_manto", "CLIP_ENTRADA_Q"),
 ("so7_taunt_garras_altas", "CLIP_TAUNT_Q"),
 ("so7_vitoria_manto_aponta", "CLIP_VITORIA_Q"),
 ("so7_max_carga_trevas", "CLIP_MAX_Q"),
 ("so7_andar_passo_manto", "CLIP_ANDAR_Q"),
 ("so7_correr_inclinado_manto", "CLIP_CORRER_Q"),
 ("so7_pular_subindo_manto", "CLIP_PULAR_Q"),
 ("so7_apanhar_recuo_garras", "CLIP_APANHAR_Q"),
 ("so7_apanhar_aereo_giro", "CLIP_APANHAR_AEREO_Q"),
 ("so7_bloquear_manto_garras", "CLIP_BLOQUEAR_Q"),
 ("so7_bloquear_agachado_baixo", "CLIP_BLOQUEAR_AGACHADO_Q"),
 ("so7_agachar_manto_baixo", "CLIP_DARK_AGACHAR_TICK_Q"),
 ("so7_cair_costas_manto", "CLIP_CAIR_Q"),
 ("so7_levantar_apoio_garra", "CLIP_LEVANTAR_Q"),
 ("so7_rolamento_manto_bola", "CLIP_ROLAMENTO_Q"),
 ("so7_esquiva_saida_baixa", "CLIP_ESQUIVA_Q"),
 ("so7_rec_aerea_giro_manto", "CLIP_REC_AEREA_Q"),
 ("so7_dash_tras_manto", "CLIP_DASH_TRAS_Q"),
 ("so7_virar_passo_manto", "CLIP_VIRAR_Q"),
 ("so7_freada_derrapagem_manto", "CLIP_DARK_SKID_TICK_Q"),
 ("so7_pouso_joelho_garra", "CLIP_POUSO_Q"),
 ("so7_impacto_guarda_recuo", "CLIP_BLOQUEAR_TICK_Q"),
 ("so7_impacto_guarda_agachado_baixo", "CLIP_BLOQUEAR_AGACH_TICK_Q"),
 ("so7_derrota_joelhos_manto", "CLIP_SOMBRA_CAIR_KO_TICK_Q"),
]
FRAME0 = 530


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
    if "TRIPLO7_SOMBRA_2026_12_27" in src and manifesto_p.exists():
        print("3ds: atlas extra_sombra3 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    enum = valores_enum(src)
    registros = []
    idle = Image.open(gfx / "meio_sombra_10.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    molde = Image.new("RGBA", (128, 104), (0, 0, 0, 0))
    molde.putpixel((0, 103), (0, 0, 0, 255))
    linhas = ["--atlas -f rgba5551 -z auto"]
    for i, (pose, _c) in enumerate(POSES):
        tela, fator = encaixar(MOB / "sombra/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_sombra3_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_sombra3.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_sombra3_t3x.h").write_text(
        "/* stub atlas extra_sombra3 p/ syntax check "
        "(2026-12-27 triplo7 sombra) */\n"
        "static const unsigned char extra_sombra3_t3x[]={0};\n"
        "static const unsigned int extra_sombra3_t3x_size=1;\n")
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
        novo = f"FR_XS3_{i:02d}"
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

    troca('#include "extra_piu2_t3x.h" /* ATLAS_EXTRA6_2026_12_27 */',
          '#include "extra_piu2_t3x.h" /* ATLAS_EXTRA6_2026_12_27 */\n'
          '#include "extra_sombra3_t3x.h" /* TRIPLO7_SOMBRA_2026_12_27 */')
    defs = [f"#define FR_XS3_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XP2_23 529",
          "#define FR_XP2_23 529\n"
          "/* TRIPLO7_SOMBRA_2026_12_27 frames extra 530-553 (so7_* Sombra) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.312.0"',
          '#define VERSAO_JOGO "0.313.0" /* TRIPLO7_SOMBRA_2026_12_27: '
          'atlas novo extra_sombra3 (24 poses so7_* do Sombra '
          'triplo7) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Sombra 192->216; '
          'Jhonatan fora; local sem subir, nao pronto */ /* 0.312.0')
    troca("if(frame<0)frame=0;if(frame>529)frame=529; /* ATLAS_EXTRA6_2026_12_27 */",
          "if(frame<0)frame=0;if(frame>553)frame=553; /* TRIPLO7_SOMBRA_2026_12_27 */")
    m = re.search(r"static const short EXTRA_EQ\[224\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 248
    src = (src[:m.start()] + f"static const short EXTRA_EQ[248]="
           f"{{{eq_total}}};" + src[m.end():])
    troca("  int dono=frame<311?0:frame<339?1:frame<394?6:frame<398?2:frame<401?3:frame<403?4:frame<410?5:frame<416?7:frame<422?9:frame<428?10:frame<434?11:frame<458?0:frame<482?1:frame<506?5:3; /* ATLAS_EXTRA6_2026_12_27 */",
          "  int dono=frame<311?0:frame<339?1:frame<394?6:frame<398?2:frame<401?3:frame<403?4:frame<410?5:frame<416?7:frame<422?9:frame<428?10:frame<434?11:frame<458?0:frame<482?1:frame<506?5:frame<530?3:6; /* TRIPLO7_SOMBRA_2026_12_27 */")
    troca("   frame<434?extraPv:frame<458?extraDarkness2:frame<482?extraBatuta2:frame<506?extraAlex2:extraPiu2;",
          "   frame<434?extraPv:frame<458?extraDarkness2:frame<482?extraBatuta2:frame<506?extraAlex2:frame<530?extraPiu2:extraSombra3;")
    m = re.search(r"  int idx=frame<311[^\n]*;", src)
    assert m, "idx"
    troca(m.group(0),
          "  int idx=frame<311?frame-306:frame<339?frame-311:"
          "frame<370?frame-339:frame<394?frame-370:"
          "frame<398?frame-394:frame<401?frame-398:"
          "frame<403?frame-401:frame<410?frame-403:"
          "frame<416?frame-410:frame<422?frame-416:"
          "frame<428?frame-422:frame<434?frame-428:"
          "frame<458?frame-434:frame<482?frame-458:frame<506?frame-482:frame<530?frame-506:frame-530;")
    m = re.search(r"  int nn=frame<311[^\n]*;", src)
    assert m, "nn"
    troca(m.group(0),
          "  int nn=frame<311?5:frame<339?28:frame<370?31:"
          "frame<394?24:frame<398?4:frame<401?3:frame<403?2:"
          "frame<410?7:frame<434?6:24;")
    troca("static C2D_SpriteSheet extraPiu2; /* ATLAS_EXTRA6_2026_12_27 */",
          "static C2D_SpriteSheet extraPiu2; /* ATLAS_EXTRA6_2026_12_27 */\n"
          "static C2D_SpriteSheet extraSombra3; /* TRIPLO7_SOMBRA_2026_12_27 */")
    troca(" else if(!quer&&extraSombra2){\n"
          "  C2D_SpriteSheetFree(extraSombra2);extraSombra2=NULL;}",
          " else if(!quer&&extraSombra2){\n"
          "  C2D_SpriteSheetFree(extraSombra2);extraSombra2=NULL;}\n"
          " if(quer&&sombra&&!extraSombra3) /* TRIPLO7_SOMBRA_2026_12_27 */\n"
          "  extraSombra3=carregarAtlas(extra_sombra3_t3x,\n"
          "   extra_sombra3_t3x_size);\n"
          " else if(!quer&&extraSombra3){\n"
          "  C2D_SpriteSheetFree(extraSombra3);extraSombra3=NULL;}")
    troca(" if(quem==3&&extraPiu2){C2D_SpriteSheetFree(extraPiu2);extraPiu2=NULL;} /* ATLAS_EXTRA6_2026_12_27 */",
          " if(quem==3&&extraPiu2){C2D_SpriteSheetFree(extraPiu2);extraPiu2=NULL;} /* ATLAS_EXTRA6_2026_12_27 */\n"
          " if(quem==6&&extraSombra3){C2D_SpriteSheetFree(extraSombra3);extraSombra3=NULL;} /* TRIPLO7_SOMBRA_2026_12_27 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>529)return; /* ATLAS_EXTRA6_2026_12_27 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>553)return; /* TRIPLO7_SOMBRA_2026_12_27 */")
    troca(" if(frame>=370){ /* TRIPLO6_SOMBRA_2026_12_27 */",
          " if(frame>=530){ /* TRIPLO7_SOMBRA_2026_12_27 */\n"
          "  sheetS=extraSombra3;idxS=frame-530;nS=24;\n"
          "  if(!imgAtlasOk(sheetS,idxS,nS))\n"
          "   return desenharSombraSpriteInt(FR_SD_GUARDA,cx,pes,\n"
          "    altura,virado,escX,escY,inclinacao,flash,alfa,contorno);}\n"
          " else if(frame>=370){ /* TRIPLO6_SOMBRA_2026_12_27 */")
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
    print(f"3ds: 24 poses extra_sombra3, gfx.zip {len(entradas)} "
          f"entradas/{len(dados)} bytes sha256 {sha[:12]}")
    for r in registros:
        print(r["pose"], "frame", r["frame"], r["clip"], "quadro",
              r["quadro"], r["token_antes"], "->", r["token"],
              "eq", r["equivalente"], "canvas", r["canvas"])
    return man


if __name__ == "__main__":
    aplicar_3ds()
