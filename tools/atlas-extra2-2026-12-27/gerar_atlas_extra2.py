#!/usr/bin/env python3
"""Atlas extra 2 -- 2026-12-27 madrugada (local, sem subir).

Aplica no 3DS as 40 poses triplo6 que ficaram sem slot:
Nuscas 4, Piu 3, Mushi 2, Alex 7, Jao 6, Rafael 6, Gil 6,
PV 6. Atlas novos pequenos extra_<lutador> em rgba5551,
faixa de frames 394-433, carregados so no par solo/selecao
(igual var/meio/extra; turma/menu/time nao carregam e caem
no equivalente = token original do clip, heap dos conjuntos
grandes identico). Cada pose substitui o TOKEN de um quadro
sem hitbox do clip semantico (ticks/transform/caixas
intactos); quem nao e o dono le o equivalente original --
importante nos clips genericos compartilhados por
Jao/Rafael/Gil/PV (agachar/levantar/dash_frente/skid/
especial/super). Nada apagado, levas/historia intactas,
Sombra sem duplicar. 60%/40%, Jhonatan fora.

Correcao irma declarada: desenharSombraSpriteInt tinha os
blocos frame>=370/339 sem else-if e o bloco frame>=298
sobrescrevia sheetS/idxS, derrubando as poses extra do
Sombra (339-393) no fallback; vira cadeia else-if.

Uso: gerar_atlas_extra2.py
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

# (grupo, quem, dir mobile, idle ref, letra token, frame0,
#  [(pose, clip semantico)])
GRUPOS = [
 ("nuscas", 2, "nuscas", "nuscas_var43.png", "N", 394, [
  ("n6_dash_frente_avanco", "CLIP_NUSCAS_DASH_FRENTE_TICK_Q"),
  ("n6_freada_derrapagem_recuo", "CLIP_NUSCAS_SKID_TICK_Q"),
  ("n6_giro_muda_lado_samambaia", "CLIP_NUSCAS_GIRO_TICK_Q"),
  ("n6_soco_giratorio_prep_torcao", "CLIP_NUSCAS_GIRO_TICK_Q"),
 ]),
 ("piu", 3, "piu", "piu_var43.png", "P", 398, [
  ("p6_freada_derrapagem_recuo", "CLIP_PIU_SKID_TICK_Q"),
  ("p6_rodado_curto_prep_torcao", "CLIP_PIU_CHUTE_TICK_Q"),
  ("p6_beat_final_prep_bracos_tras", "CLIP_PIU_SUPER_TICK_Q"),
 ]),
 ("mushi", 4, "mushi", "mushi_var43.png", "M", 401, [
  ("mu6_avanco_agarrao_prep", "CLIP_MUSHI_AGARRAO_TICK_Q"),
  ("mu6_judo_longe_prep", "CLIP_MUSHI_ARREMESSO_TICK_Q"),
 ]),
 ("alex", 5, "alex", "alex_var43.png", "A", 403, [
  ("a6_sair_guarda_relaxado", "CLIP_ALEX_BLOQ_TROCA_TICK_Q"),
  ("a6_subir_agachar_joelho", "CLIP_ALEX_AGACHAR_TICK_Q"),
  ("a6_descer_agachar_inclinado", "CLIP_ALEX_AGACHAR_TICK_Q"),
  ("a6_dash_frente_avanco", "CLIP_ALEX_DASH_FRENTE_TICK_Q"),
  ("a6_freada_derrapagem_recuo", "CLIP_ALEX_SKID_TICK_Q"),
  ("a6_corte_costas_prep_torcao", "CLIP_ALEX_COSTAS_TICK_Q"),
  ("a6_soco_preciso_prep_torcao", "CLIP_ALEX_SOCO_TICK_Q"),
 ]),
 ("jao", 7, "joao", "joao_var43.png", "J", 410, [
  ("j6_subir_guarda", "CLIP_LEVANTAR_Q"),
  ("j6_descer_agachando", "CLIP_AGACHAR_Q"),
  ("j6_dash_frente_mergulho", "CLIP_DASH_FRENTE_Q"),
  ("j6_freada_corrida", "CLIP_SKID_Q"),
  ("j6_especial_prep_giro", "CLIP_ESPECIAL_Q"),
  ("j6_super_prep_agachado", "CLIP_SUPER_TICK_Q"),
 ]),
 ("rafael", 9, "rafael", "rafael_var43.png", "R", 416, [
  ("rf6_subir_cambaleio", "CLIP_LEVANTAR_Q"),
  ("rf6_descer_cambaleio", "CLIP_AGACHAR_Q"),
  ("rf6_dash_frente_mergulho", "CLIP_DASH_FRENTE_Q"),
  ("rf6_freada_cambaleio", "CLIP_SKID_Q"),
  ("rf6_especial_prep_giro", "CLIP_ESPECIAL_Q"),
  ("rf6_super_prep_cambaleio", "CLIP_SUPER_TICK_Q"),
 ]),
 ("gil", 10, "gil", "gil_var43.png", "G", 422, [
  ("gl6_subir_cabelo", "CLIP_LEVANTAR_Q"),
  ("gl6_descer_agachando", "CLIP_AGACHAR_Q"),
  ("gl6_dash_frente_mergulho", "CLIP_DASH_FRENTE_Q"),
  ("gl6_freada_plantado", "CLIP_SKID_Q"),
  ("gl6_especial_prep_giro", "CLIP_ESPECIAL_Q"),
  ("gl6_super_prep_agachado", "CLIP_SUPER_TICK_Q"),
 ]),
 ("pv", 11, "pv", "pv_var43.png", "V", 428, [
  ("pv7_subir_guarda", "CLIP_LEVANTAR_Q"),
  ("pv7_descer_agachando", "CLIP_AGACHAR_Q"),
  ("pv7_dash_frente_mergulho", "CLIP_DASH_FRENTE_Q"),
  ("pv7_freada_corrida", "CLIP_SKID_Q"),
  ("pv7_especial_prep_giro", "CLIP_ESPECIAL_Q"),
  ("pv7_super_prep_agachado", "CLIP_SUPER_TICK_Q"),
 ]),
]


def encaixar(fonte_path, molde, frac_ref):
    fonte = Image.open(fonte_path).convert("RGBA")
    fonte = par.limpar_fragmentos(fonte)
    fonte = fonte.crop(fonte.getchannel("A").getbbox())
    return par._encaixar_triplo(fonte, molde, frac_ref)


def valores_enum(src):
    # explicitos + implicitos (FR_MEIO_A00=288,A01,A02=290)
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


def aplicar():
    base = RAIZ / "jogo-luta-3ds/3ds"
    gfx = base / "gfx"
    main_p = base / "source/main.c"
    src = main_p.read_text()
    manifesto_p = AQUI / "manifesto-3ds.json"
    if "ATLAS_EXTRA2_2026_12_27" in src and manifesto_p.exists():
        print("3ds: atlas extra2 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    enum = valores_enum(src)
    registros = []
    # 1) PNGs + .t3s + stubs
    for nome, quem, mob, idle_nome, letra, frame0, poses in GRUPOS:
        idle = Image.open(gfx / idle_nome).convert("RGBA")
        bb = idle.getchannel("A").getbbox()
        frac_ref = (bb[3] - bb[1]) / idle.height
        molde = Image.new("RGBA", (128, 104), (0, 0, 0, 0))
        molde.putpixel((0, 103), (0, 0, 0, 255))
        linhas = ["--atlas -f rgba5551 -z auto"]
        for i, (pose, _clip) in enumerate(poses):
            tela, fator = encaixar(MOB / mob / "skin1" / f"{pose}.png",
                                   molde, frac_ref)
            arq = f"extra_{nome}_{i:02d}.png"
            tela.save(gfx / arq, optimize=True)
            linhas.append(arq)
            registros.append({"pose": pose, "grupo": nome, "quem": quem,
                              "frame": frame0 + i, "arquivo": arq,
                              "canvas": list(tela.size),
                              "fator_largura": round(fator, 4)})
        (gfx / f"extra_{nome}.t3s").write_text("\n".join(linhas) + "\n")
        (base / f"tools/stubs/extra_{nome}_t3x.h").write_text(
            f"/* stub atlas extra_{nome} p/ syntax check "
            f"(2026-12-27 atlas extra2) */\n"
            f"static const unsigned char extra_{nome}_t3x[]={{0}};\n"
            f"static const unsigned int extra_{nome}_t3x_size=1;\n")
    # 2) remapear tokens nos clips (usados por clip, genericos
    #    compartilhados ganham quadros distintos por dono)
    usados = {}
    eq = []
    for nome, quem, mob, _idle, letra, frame0, poses in GRUPOS:
        for i, (pose, clip) in enumerate(poses):
            m = re.search(r"(static const ClipQuadro " + clip +
                          r"\[(\d+)\]=\{)(.*?)(\};)", src, re.S)
            assert m, clip
            corpo = m.group(3)
            entradas = []
            for cm in re.finditer(r"CQ\(([A-Z_0-9]+),([^)]*)\)", corpo):
                args = cm.group(2).split(",")
                sem_hit = [a.strip() for a in args[-4:]] == ["0"] * 4
                entradas.append((cm.group(1), sem_hit, cm.span()))
            frac = (i % 5 + 1) / 6.0
            idx = escolher_quadro(entradas, usados.setdefault(clip, set()),
                                  frac)
            assert idx is not None, (pose, clip)
            usados[clip].add(idx)
            tok, _sh, (a, b) = entradas[idx]
            novo = f"FR_X{letra}_{i:02d}"
            trecho = corpo[a:b]
            corpo2 = corpo[:a] + trecho.replace(tok, novo, 1) + corpo[b:]
            src = src[:m.start(3)] + corpo2 + src[m.end(3):]
            eq.append(enum.get(tok, 0))
            for r in registros:
                if r["pose"] == pose:
                    r.update({"clip": clip, "quadro": idx,
                              "token_antes": tok, "token": novo,
                              "equivalente": enum.get(tok, 0)})
    assert len(eq) == 40 and len(registros) == 40

    def troca(velho, novo, qtd=1):
        nonlocal src
        assert velho in src, velho[:90]
        src = src.replace(velho, novo, qtd)

    # 3) includes
    troca('#include "extra_sombra2_t3x.h" /* TRIPLO6_SOMBRA_2026_12_27 */',
          '#include "extra_sombra2_t3x.h" /* TRIPLO6_SOMBRA_2026_12_27 */\n'
          + "\n".join(f'#include "extra_{g[0]}_t3x.h"'
                      for g in GRUPOS)
          + " /* ATLAS_EXTRA2_2026_12_27 */")
    # 4) defines dos frames
    defs = []
    for nome, _q, _m, _i, letra, frame0, poses in GRUPOS:
        for i in range(len(poses)):
            defs.append(f"#define FR_X{letra}_{i:02d} {frame0 + i}")
    troca("#define FR_XS2_23 393",
          "#define FR_XS2_23 393\n"
          "/* ATLAS_EXTRA2_2026_12_27 frames extra 394-433 */\n"
          + "\n".join(defs))
    # 5) versao
    troca('#define VERSAO_JOGO "0.301.0"',
          '#define VERSAO_JOGO "0.302.0" /* ATLAS_EXTRA2_2026_12_27: '
          'atlas novos extra_nuscas/piu/mushi/alex/jao/rafael/gil/pv '
          '(4+3+2+7+6+6+6+6=40 poses triplo6 sem slot) so no par '
          'solo/selecao, fallback equivalente, ticks/caixas '
          'intactos; correcao irma else-if no desenho extra do '
          'Sombra; Jhonatan fora; local sem subir, nao pronto */ '
          '/* 0.301.0')
    # 6) imgLut: clamp + EXTRA_EQ 88->128 + dono/sh/idx/nn
    troca("if(frame<0)frame=0;if(frame>393)frame=393; /* TRIPLO6_SOMBRA_2026_12_27 */",
          "if(frame<0)frame=0;if(frame>433)frame=433; /* ATLAS_EXTRA2_2026_12_27 */")
    m = re.search(r"static const short EXTRA_EQ\[88\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 128
    src = (src[:m.start()] + f"static const short EXTRA_EQ[128]="
           f"{{{eq_total}}};" + src[m.end():])
    troca("  int dono=frame<311?0:frame<339?1:6;",
          "  int dono=frame<311?0:frame<339?1:frame<394?6:"
          "frame<398?2:frame<401?3:frame<403?4:frame<410?5:"
          "frame<416?7:frame<422?9:frame<428?10:11;"
          " /* ATLAS_EXTRA2_2026_12_27 */")
    troca("  C2D_SpriteSheet sh=frame<311?extraDarkness:\n"
          "   frame<339?extraBatuta:frame<370?extraSombra:extraSombra2;",
          "  C2D_SpriteSheet sh=frame<311?extraDarkness:\n"
          "   frame<339?extraBatuta:frame<370?extraSombra:\n"
          "   frame<394?extraSombra2:frame<398?extraNuscas:\n"
          "   frame<401?extraPiu:frame<403?extraMushi:\n"
          "   frame<410?extraAlex:frame<416?extraJao:\n"
          "   frame<422?extraRafael:frame<428?extraGil:extraPv;")
    troca("  int idx=frame<311?frame-306:frame<339?frame-311:frame<370?frame-339:frame-370;",
          "  int idx=frame<311?frame-306:frame<339?frame-311:"
          "frame<370?frame-339:frame<394?frame-370:"
          "frame<398?frame-394:frame<401?frame-398:"
          "frame<403?frame-401:frame<410?frame-403:"
          "frame<416?frame-410:frame<422?frame-416:"
          "frame<428?frame-422:frame-428;")
    troca("  int nn=frame<311?5:frame<339?28:frame<370?31:24;",
          "  int nn=frame<311?5:frame<339?28:frame<370?31:"
          "frame<394?24:frame<398?4:frame<401?3:frame<403?2:"
          "frame<410?7:6;")
    # 7) declaracoes
    troca("static C2D_SpriteSheet extraDarkness,extraBatuta,extraSombra,extraSombra2; /* TRIPLO6_SOMBRA_2026_12_27 */",
          "static C2D_SpriteSheet extraDarkness,extraBatuta,extraSombra,extraSombra2; /* TRIPLO6_SOMBRA_2026_12_27 */\n"
          "static C2D_SpriteSheet extraNuscas,extraPiu,extraMushi,"
          "extraAlex,extraJao,extraRafael,extraGil,extraPv;"
          " /* ATLAS_EXTRA2_2026_12_27 */")
    # 8) garantirExtra: blocos novos antes do fechamento
    blocos = []
    for nome, quem, _m, _i, _l, _f, _p in GRUPOS:
        var = "extra" + nome.capitalize()
        blocos.append(
            f" if(quer&&atlasResidente[{quem}]&&!{var})\n"
            f"  {var}=carregarAtlas(extra_{nome}_t3x,\n"
            f"   extra_{nome}_t3x_size);\n"
            f" else if(!quer&&{var}){{\n"
            f"  C2D_SpriteSheetFree({var});{var}=NULL;}}")
    troca(" else if(!quer&&extraSombra2){\n"
          "  C2D_SpriteSheetFree(extraSombra2);extraSombra2=NULL;}}",
          " else if(!quer&&extraSombra2){\n"
          "  C2D_SpriteSheetFree(extraSombra2);extraSombra2=NULL;}\n"
          " /* ATLAS_EXTRA2_2026_12_27: atlas pequenos so do par\n"
          "  * residente (max 2 de 2-7 poses no solo) */\n"
          + "\n".join(blocos) + "}")
    # 9) liberarLutador
    libs = []
    for nome, quem, _m, _i, _l, _f, _p in GRUPOS:
        var = "extra" + nome.capitalize()
        libs.append(f" if(quem=={quem}&&{var})"
                    f"{{C2D_SpriteSheetFree({var});{var}=NULL;}}")
    troca(" if(quem==1&&extraBatuta){C2D_SpriteSheetFree(extraBatuta);extraBatuta=NULL;}",
          " if(quem==1&&extraBatuta){C2D_SpriteSheetFree(extraBatuta);extraBatuta=NULL;}\n"
          + "\n".join(libs) + " /* ATLAS_EXTRA2_2026_12_27 */")
    # 10) spriteT clamp
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>393)return; /* TRIPLO6_SOMBRA_2026_12_27 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>433)return; /* ATLAS_EXTRA2_2026_12_27 */")
    # 11) correcao irma: cadeia else-if no desenho do Sombra
    troca(" if(frame>=339){ /* ATLAS_EXTRA_2026_12_27 */",
          " else if(frame>=339){ /* ATLAS_EXTRA_2026_12_27 + "
          "ATLAS_EXTRA2_2026_12_27 else-if: sem ele o bloco "
          "frame>=298 sobrescrevia o extra do Sombra */")
    troca(" if(frame>=298){ /* meios do correr/andar dele */",
          " else if(frame>=298){ /* meios do correr/andar dele */")
    main_p.write_text(src)
    # 12) gfx.zip + partes + pinos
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
    man = {"data": "2026-12-27", "plataforma": "3ds",
           "total": len(registros),
           "por_lutador": {g[0]: len(g[6]) for g in GRUPOS},
           "gfx_entradas": len(entradas), "gfx_bytes": len(dados),
           "gfx_sha256": sha, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False,
                                      indent=1) + "\n")
    print(f"3ds: {len(registros)} poses extra2, gfx.zip "
          f"{len(entradas)} entradas/{len(dados)} bytes sha256 {sha[:12]}")
    for r in registros:
        print(r["grupo"], r["pose"], "frame", r["frame"], r["clip"],
              "quadro", r["quadro"], r["token_antes"], "->", r["token"],
              "eq", r["equivalente"], "canvas", r["canvas"])
    return man


if __name__ == "__main__":
    aplicar()
