"""Atlas extra 10 -- 2026-12-27 manha (local, sem subir).

Aplica as 24 poses n8_* do Nuscas (triplo8, Mobile 0.338.0)
que ficaram sem slot no 3DS. Atlas novo extra_nuscas2 em
rgba5551, frames 626-649, tokens FR_XN2_00..23, carregado so
no par solo/selecao (igual var/meio/extra; turma/menu/time nao
carregam e caem no equivalente = token original do clip, heap
dos conjuntos grandes identico). Token trocado num quadro sem
hitbox do clip semantico; ticks/transform/caixas intactos.
Sem clip dedicado para andar-tras (clip andar), rasteira/
chute aereo (chute), empurrao CD/soco aereo (soco), giro
muda/troca/avancando/recuo (giro), giro samambaia total
(super) e impacto guarda (bloquear) -- declarado.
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
 ("n8_esquiva_recua_baixo", "CLIP_NUSCAS_ESQUIVA_TICK_Q"),
 ("n8_tonto_cabeca_rodando", "CLIP_NUSCAS_TONTO_TICK_Q"),
 ("n8_cair_rolando_chao", "CLIP_NUSCAS_CAIR_CHAO_TICK_Q"),
 ("n8_rolamento_saida_guarda", "CLIP_NUSCAS_ROLAMENTO_TICK_Q"),
 ("n8_andar_tras_passo_longo", "CLIP_NUSCAS_ANDAR_TICK_Q"),
 ("n8_taunt_samambaia_aceno", "CLIP_NUSCAS_TAUNT_TICK_Q"),
 ("n8_max_aura_subindo", "CLIP_NUSCAS_MAX_TICK_Q"),
 ("n8_vitoria_bracos_abertos", "CLIP_NUSCAS_VITORIA_TICK_Q"),
 ("n8_giro_muda_lado_prep", "CLIP_NUSCAS_GIRO_TICK_Q"),
 ("n8_rasteira_saida", "CLIP_NUSCAS_CHUTE_TICK_Q"),
 ("n8_chute_aereo_saida", "CLIP_NUSCAS_CHUTE_TICK_Q"),
 ("n8_empurrao_cd_saida", "CLIP_NUSCAS_SOCO_TICK_Q"),
 ("n8_giro_troca_lado_prep", "CLIP_NUSCAS_GIRO_TICK_Q"),
 ("n8_chute_rodado_forte_prep", "CLIP_NUSCAS_CHUTE_GIR_TICK_Q"),
 ("n8_giro_samambaia_total_prep", "CLIP_NUSCAS_SUPER_TICK_Q"),
 ("n8_levantar_joelho_guarda", "CLIP_NUSCAS_LEVANTAR_TICK_Q"),
 ("n8_giro_avancando_saida", "CLIP_NUSCAS_GIRO_TICK_Q"),
 ("n8_giro_recuo_saida", "CLIP_NUSCAS_GIRO_TICK_Q"),
 ("n8_rec_aerea_abrindo", "CLIP_NUSCAS_REC_AEREA_TICK_Q"),
 ("n8_derrota_caido_lado", "CLIP_NUSCAS_CAIR_KO_TICK_Q"),
 ("n8_soco_aereo_saida", "CLIP_NUSCAS_SOCO_TICK_Q"),
 ("n8_impacto_guarda_recuo", "CLIP_NUSCAS_BLOQUEAR_TICK_Q"),
 ("n8_bloquear_passo_tras", "CLIP_NUSCAS_BLOQUEAR_TICK_Q"),
 ("n8_agachar_guarda_baixa", "CLIP_NUSCAS_AGACHAR_TICK_Q"),
]
FRAME0 = 626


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
    if "ATLAS_EXTRA10_2026_12_27" in src and manifesto_p.exists():
        print("3ds: atlas extra10 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    enum = valores_enum(src)
    registros = []
    idle = Image.open(gfx / "nuscas_var43.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    molde = Image.new("RGBA", (128, 104), (0, 0, 0, 0))
    molde.putpixel((0, 103), (0, 0, 0, 255))
    linhas = ["--atlas -f rgba5551 -z auto"]
    telas = []
    for i, (pose, _c) in enumerate(POSES):
        tela, fator = encaixar(MOB / "nuscas/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_nuscas2_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        telas.append(tela)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_nuscas2.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_nuscas2_t3x.h").write_text(
        "/* stub atlas extra_nuscas2 p/ syntax check "
        "(2026-12-27 atlas extra9) */\n"
        "static const unsigned char extra_nuscas2_t3x[]={0};\n"
        "static const unsigned int extra_nuscas2_t3x_size=1;\n")
    # contato (nao e captura)
    contato = Image.new("RGBA", (128 * 6, 104 * 4), (40, 40, 48, 255))
    for i, tela in enumerate(telas):
        contato.alpha_composite(tela, ((i % 6) * 128, (i // 6) * 104))
    contato.save(AQUI / "contato-extra-nuscas2.png")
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
        novo = f"FR_XN2_{i:02d}"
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

    troca('#include "extra_batuta3_t3x.h" /* ATLAS_EXTRA9_2026_12_27 */',
          '#include "extra_batuta3_t3x.h" /* ATLAS_EXTRA9_2026_12_27 */\n'
          '#include "extra_nuscas2_t3x.h" /* ATLAS_EXTRA10_2026_12_27 */')
    defs = [f"#define FR_XN2_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XB3_23 625",
          "#define FR_XB3_23 625\n"
          "/* ATLAS_EXTRA10_2026_12_27 frames extra 626-649 (n8_* Nuscas) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.323.0"',
          '#define VERSAO_JOGO "0.324.0" /* ATLAS_EXTRA10_2026_12_27: '
          'atlas novo extra_nuscas2 (24 poses n8_* do Nuscas '
          'triplo8 sem slot) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos; Jhonatan fora; '
          'local sem subir, nao pronto */ /* 0.323.0')
    troca("if(frame<0)frame=0;if(frame>625)frame=625; /* ATLAS_EXTRA9_2026_12_27 */",
          "if(frame<0)frame=0;if(frame>649)frame=649; /* ATLAS_EXTRA10_2026_12_27 */")
    m = re.search(r"static const short EXTRA_EQ\[320\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 344
    src = (src[:m.start()] + f"static const short EXTRA_EQ[344]="
           f"{{{eq_total}}};" + src[m.end():])
    troca("frame<554?6:frame<578?7:frame<602?0:1; /* ATLAS_EXTRA9_2026_12_27 */",
          "frame<554?6:frame<578?7:frame<602?0:frame<626?1:2; /* ATLAS_EXTRA10_2026_12_27 */")
    troca("frame<554?extraSombra3:frame<578?extraJao2:frame<602?extraDarkness3:extraBatuta3;",
          "frame<554?extraSombra3:frame<578?extraJao2:frame<602?extraDarkness3:frame<626?extraBatuta3:extraNuscas2;")
    troca("frame<554?frame-530:frame<578?frame-554:frame<602?frame-578:frame-602;",
          "frame<554?frame-530:frame<578?frame-554:frame<602?frame-578:frame<626?frame-602:frame-626;")
    troca("static C2D_SpriteSheet extraBatuta3; /* ATLAS_EXTRA9_2026_12_27 */",
          "static C2D_SpriteSheet extraBatuta3; /* ATLAS_EXTRA9_2026_12_27 */\n"
          "static C2D_SpriteSheet extraNuscas2; /* ATLAS_EXTRA10_2026_12_27 */")
    troca(" else if(!quer&&extraBatuta3){\n"
          "  C2D_SpriteSheetFree(extraBatuta3);extraBatuta3=NULL;}}",
          " else if(!quer&&extraBatuta3){\n"
          "  C2D_SpriteSheetFree(extraBatuta3);extraBatuta3=NULL;}\n"
          " /* ATLAS_EXTRA10_2026_12_27: n8_* do Nuscas so residente */\n"
          " if(quer&&atlasResidente[2]&&!extraNuscas2)\n"
          "  extraNuscas2=carregarAtlas(extra_nuscas2_t3x,\n"
          "   extra_nuscas2_t3x_size);\n"
          " else if(!quer&&extraNuscas2){\n"
          "  C2D_SpriteSheetFree(extraNuscas2);extraNuscas2=NULL;}}")
    troca(" if(quem==2&&extraNuscas){C2D_SpriteSheetFree(extraNuscas);extraNuscas=NULL;}",
          " if(quem==2&&extraNuscas){C2D_SpriteSheetFree(extraNuscas);extraNuscas=NULL;}\n"
          " if(quem==2&&extraNuscas2){C2D_SpriteSheetFree(extraNuscas2);extraNuscas2=NULL;} /* ATLAS_EXTRA10_2026_12_27 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>625)return; /* ATLAS_EXTRA9_2026_12_27 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>649)return; /* ATLAS_EXTRA10_2026_12_27 */")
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
    print(f"3ds: 24 poses extra10, gfx.zip {len(entradas)} "
          f"entradas/{len(dados)} bytes sha256 {sha[:12]}")
    for r in registros:
        print(r["pose"], "frame", r["frame"], r["clip"], "quadro",
              r["quadro"], r["token_antes"], "->", r["token"],
              "eq", r["equivalente"], "canvas", r["canvas"])
    return man


if __name__ == "__main__":
    aplicar_3ds()
