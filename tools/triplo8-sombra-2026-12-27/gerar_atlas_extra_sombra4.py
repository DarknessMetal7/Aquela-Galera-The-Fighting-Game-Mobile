#!/usr/bin/env python3
"""Atlas extra sombra3 -- triplo8 Sombra 2026-12-27 manha (local, sem subir).

Aplica as 24 poses so8_* do Sombra (triplo8, Mobile 0.331.0)
sem slot livre no 3DS. Atlas novo extra_sombra4
em rgba5551, frames 722-745, tokens FR_XS4_00..23, carregado
so no par solo/selecao (igual var/meio/extra; turma/menu/time
nao carregam e caem no equivalente = token original do clip,
heap dos conjuntos grandes identico). Token trocado num quadro
sem hitbox do clip semantico; ticks/transform/caixas intactos.
Nada apagado, levas/historia intactas, Sombra sem duplicar
(quem!=6 cai no equivalente, igual extra_sombra2).
64%/36%, Jhonatan fora.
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
 ("so8_esquiva_manto_saida", "CLIP_ESQUIVA_Q"),
 ("so8_taunt_garras_cruzadas", "CLIP_TAUNT_Q"),
 ("so8_vitoria_manto_aberto", "CLIP_VITORIA_Q"),
 ("so8_max_trevas_saida", "CLIP_MAX_Q"),
 ("so8_entrada_manto_erguendo", "CLIP_ENTRADA_Q"),
 ("so8_andar_manto_arrastando", "CLIP_ANDAR_Q"),
 ("so8_correr_manto_baixo", "CLIP_CORRER_Q"),
 ("so8_pular_descendo_manto", "CLIP_PULAR_Q"),
 ("so8_apanhar_giro_manto", "CLIP_APANHAR_Q"),
 ("so8_apanhar_aereo_costas", "CLIP_APANHAR_AEREO_Q"),
 ("so8_bloquear_garras_cruzadas", "CLIP_BLOQUEAR_Q"),
 ("so8_bloquear_agachado_manto", "CLIP_BLOQUEAR_AGACHADO_Q"),
 ("so8_cair_rolando_manto", "CLIP_CAIR_Q"),
 ("so8_levantar_garras_chao", "CLIP_LEVANTAR_Q"),
 ("so8_rolamento_saida_manto", "CLIP_ROLAMENTO_Q"),
 ("so8_rec_aerea_manto_aberto", "CLIP_REC_AEREA_Q"),
 ("so8_virar_defesa_manto", "CLIP_VIRAR_ANDAR_Q"),
 ("so8_freada_manto_chao", "CLIP_DARK_SKID_TICK_Q"),
 ("so8_pouso_corrida_manto", "CLIP_POUSO_Q"),
 ("so8_pouso_agachado_manto", "CLIP_POUSO_Q"),
 ("so8_impacto_guarda_manto", "CLIP_BLOQUEAR_TICK_Q"),
 ("so8_derrota_manto_chao", "CLIP_SOMBRA_CAIR_KO_TICK_Q"),
 ("so8_sair_guarda_passo_manto", "CLIP_BLOQUEAR_Q"),
 ("so8_entrar_guarda_agachado_manto", "CLIP_BLOQUEAR_AGACHADO_Q"),
]
FRAME0 = 722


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
    if "TRIPLO8_SOMBRA_2026_12_27" in src and manifesto_p.exists():
        print("3ds: atlas extra_sombra4 ja aplicado (idempotente)")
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
        arq = f"extra_sombra4_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_sombra4.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_sombra4_t3x.h").write_text(
        "/* stub atlas extra_sombra4 p/ syntax check "
        "(2026-12-27 triplo8 sombra) */\n"
        "static const unsigned char extra_sombra4_t3x[]={0};\n"
        "static const unsigned int extra_sombra4_t3x_size=1;\n")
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
        novo = f"FR_XS4_{i:02d}"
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

    troca('#include "extra_mushi2_t3x.h" /* ATLAS_EXTRA13_2026_12_27 */',
          '#include "extra_mushi2_t3x.h" /* ATLAS_EXTRA13_2026_12_27 */\n'
          '#include "extra_sombra4_t3x.h" /* TRIPLO8_SOMBRA_2026_12_27 */')
    defs = [f"#define FR_XS4_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XM2_23 721",
          "#define FR_XM2_23 721\n"
          "/* TRIPLO8_SOMBRA_2026_12_27 frames extra 722-745 (so8_* Sombra) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.330.0"',
          '#define VERSAO_JOGO "0.331.0" /* TRIPLO8_SOMBRA_2026_12_27: '
          'atlas novo extra_sombra4 (24 poses so8_* do Sombra '
          'triplo8) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Sombra 216->240; '
          'Jhonatan fora; local sem subir, nao pronto */ /* 0.330.0')
    troca("if(frame<0)frame=0;if(frame>721)frame=721; /* ATLAS_EXTRA13_2026_12_27 */",
          "if(frame<0)frame=0;if(frame>745)frame=745; /* TRIPLO8_SOMBRA_2026_12_27 */")
    m = re.search(r"static const short EXTRA_EQ\[416\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 440
    src = (src[:m.start()] + f"static const short EXTRA_EQ[440]="
           f"{{{eq_total}}};" + src[m.end():])
    m = re.search(r"  int dono=[^\n]*;", src); assert m
    linha = m.group(0)
    troca(linha, linha.replace("frame<698?3:4;", "frame<698?3:frame<722?4:6;"))
    troca("frame<698?extraPiu3:extraMushi2;",
          "frame<698?extraPiu3:frame<722?extraMushi2:extraSombra4;")
    m = re.search(r"  int idx=frame<311[^\n]*;", src); assert m
    linha = m.group(0)
    assert linha.rstrip().endswith("frame-698;"), linha[-80:]
    troca(linha, linha.replace("frame-698;", "frame<722?frame-698:frame-722;"))
    troca("static C2D_SpriteSheet extraMushi2; /* ATLAS_EXTRA13_2026_12_27 */",
          "static C2D_SpriteSheet extraMushi2; /* ATLAS_EXTRA13_2026_12_27 */\n"
          "static C2D_SpriteSheet extraSombra4; /* TRIPLO8_SOMBRA_2026_12_27 */")
    troca(" else if(!quer&&extraSombra3){\n"
          "  C2D_SpriteSheetFree(extraSombra3);extraSombra3=NULL;}",
          " else if(!quer&&extraSombra3){\n"
          "  C2D_SpriteSheetFree(extraSombra3);extraSombra3=NULL;}\n"
          " if(quer&&sombra&&!extraSombra4) /* TRIPLO8_SOMBRA_2026_12_27 */\n"
          "  extraSombra4=carregarAtlas(extra_sombra4_t3x,\n"
          "   extra_sombra4_t3x_size);\n"
          " else if(!quer&&extraSombra4){\n"
          "  C2D_SpriteSheetFree(extraSombra4);extraSombra4=NULL;}")
    troca(" if(quem==6&&extraSombra3){C2D_SpriteSheetFree(extraSombra3);extraSombra3=NULL;} /* TRIPLO7_SOMBRA_2026_12_27 */",
          " if(quem==6&&extraSombra3){C2D_SpriteSheetFree(extraSombra3);extraSombra3=NULL;} /* TRIPLO7_SOMBRA_2026_12_27 */\n"
          " if(quem==6&&extraSombra4){C2D_SpriteSheetFree(extraSombra4);extraSombra4=NULL;} /* TRIPLO8_SOMBRA_2026_12_27 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>721)return; /* ATLAS_EXTRA13_2026_12_27 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>745)return; /* TRIPLO8_SOMBRA_2026_12_27 */")
    troca(" if(frame>=530){ /* TRIPLO7_SOMBRA_2026_12_27 */",
          " if(frame>=722){ /* TRIPLO8_SOMBRA_2026_12_27 */\n"
          "  sheetS=extraSombra4;idxS=frame-722;nS=24;\n"
          "  if(!imgAtlasOk(sheetS,idxS,nS))\n"
          "   return desenharSombraSpriteInt(FR_SD_GUARDA,cx,pes,\n"
          "    altura,virado,escX,escY,inclinacao,flash,alfa,contorno);}\n"
          " else if(frame>=530){ /* TRIPLO7_SOMBRA_2026_12_27 */")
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
    print(f"3ds: 24 poses extra_sombra4, gfx.zip {len(entradas)} "
          f"entradas/{len(dados)} bytes sha256 {sha[:12]}")
    for r in registros:
        print(r["pose"], "frame", r["frame"], r["clip"], "quadro",
              r["quadro"], r["token_antes"], "->", r["token"],
              "eq", r["equivalente"], "canvas", r["canvas"])
    return man


if __name__ == "__main__":
    aplicar_3ds()
