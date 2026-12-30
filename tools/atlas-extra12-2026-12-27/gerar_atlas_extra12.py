"""Atlas extra 12 -- 2026-12-27 manha (local, sem subir).

Aplica as 24 poses p8_* do Piu (triplo8, Mobile 0.340.0)
que ficaram sem slot no 3DS. Atlas novo extra_piu3 em
rgba5551, frames 674-697, tokens FR_XP3_00..23, carregado so
no par solo/selecao (igual var/meio/extra; turma/menu/time nao
carregam e caem no equivalente = token original do clip, heap
dos conjuntos grandes identico). Token trocado num quadro sem
hitbox do clip semantico; ticks/transform/caixas intactos.
Sem clip dedicado para andar-tras (clip andar), chute
rodado/rasteira/chute aereo/rodados (chute), empurrao CD/soco
aereo (soco), beat final (super), recuo tropecando (dash tras)
e impacto guarda (bloquear) -- declarado.
Nada apagado, levas/historia intactas, Sombra sem duplicar.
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
 ("p8_esquiva_recua_chao", "CLIP_PIU_ESQUIVA_TICK_Q"),
 ("p8_tonto_maos_cabeca", "CLIP_PIU_TONTO_TICK_Q"),
 ("p8_cair_rolando_lado", "CLIP_PIU_CAIR_CHAO_TICK_Q"),
 ("p8_rolamento_saida_joelho", "CLIP_PIU_ROLAMENTO_TICK_Q"),
 ("p8_andar_tras_passo_longo", "CLIP_PIU_ANDAR_TICK_Q"),
 ("p8_taunt_ritmo_aceno", "CLIP_PIU_TAUNT_TICK_Q"),
 ("p8_max_aura_subindo", "CLIP_PIU_MAX_TICK_Q"),
 ("p8_vitoria_punho_alto", "CLIP_PIU_VITORIA_TICK_Q"),
 ("p8_chute_rodado_saida", "CLIP_PIU_CHUTE_TICK_Q"),
 ("p8_rasteira_saida", "CLIP_PIU_CHUTE_TICK_Q"),
 ("p8_chute_aereo_saida", "CLIP_PIU_CHUTE_TICK_Q"),
 ("p8_empurrao_cd_saida", "CLIP_PIU_SOCO_TICK_Q"),
 ("p8_rodado_curto_saida", "CLIP_PIU_CHUTE_TICK_Q"),
 ("p8_rodado_forte_prep", "CLIP_PIU_CHUTE_TICK_Q"),
 ("p8_beat_final_prep", "CLIP_PIU_SUPER_TICK_Q"),
 ("p8_levantar_joelho_guarda", "CLIP_PIU_LEVANTAR_TICK_Q"),
 ("p8_rodado_esforcado_saida", "CLIP_PIU_CHUTE_TICK_Q"),
 ("p8_recuo_tropecando_saida", "CLIP_PIU_DASH_TRAS_TICK_Q"),
 ("p8_rec_aerea_abrindo", "CLIP_PIU_REC_AEREA_TICK_Q"),
 ("p8_derrota_caido_lado", "CLIP_PIU_CAIR_KO_TICK_Q"),
 ("p8_soco_aereo_saida", "CLIP_PIU_SOCO_TICK_Q"),
 ("p8_impacto_guarda_recuo", "CLIP_PIU_BLOQUEAR_TICK_Q"),
 ("p8_bloquear_passo_tras", "CLIP_PIU_BLOQUEAR_TICK_Q"),
 ("p8_agachar_guarda_baixa", "CLIP_PIU_AGACHAR_TICK_Q"),
]
FRAME0 = 674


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
    if "ATLAS_EXTRA12_2026_12_27" in src and manifesto_p.exists():
        print("3ds: atlas extra12 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    enum = valores_enum(src)
    registros = []
    idle = Image.open(gfx / "piu_var43.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    molde = Image.new("RGBA", (128, 104), (0, 0, 0, 0))
    molde.putpixel((0, 103), (0, 0, 0, 255))
    linhas = ["--atlas -f rgba5551 -z auto"]
    telas = []
    for i, (pose, _c) in enumerate(POSES):
        tela, fator = encaixar(MOB / "piu/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_piu3_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        telas.append(tela)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_piu3.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_piu3_t3x.h").write_text(
        "/* stub atlas extra_piu3 p/ syntax check "
        "(2026-12-27 atlas extra12) */\n"
        "static const unsigned char extra_piu3_t3x[]={0};\n"
        "static const unsigned int extra_piu3_t3x_size=1;\n")
    # contato (nao e captura)
    contato = Image.new("RGBA", (128 * 6, 104 * 4), (40, 40, 48, 255))
    for i, tela in enumerate(telas):
        contato.alpha_composite(tela, ((i % 6) * 128, (i // 6) * 104))
    contato.save(AQUI / "contato-extra-piu3.png")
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
        novo = f"FR_XP3_{i:02d}"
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

    troca('#include "extra_alex3_t3x.h" /* ATLAS_EXTRA11_2026_12_27 */',
          '#include "extra_alex3_t3x.h" /* ATLAS_EXTRA11_2026_12_27 */\n'
          '#include "extra_piu3_t3x.h" /* ATLAS_EXTRA12_2026_12_27 */')
    defs = [f"#define FR_XP3_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XA3_23 673",
          "#define FR_XA3_23 673\n"
          "/* ATLAS_EXTRA12_2026_12_27 frames extra 674-697 (p8_* Piu) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.327.0" /* TRIPLO8_PIU_2026_12_27:',
          '#define VERSAO_JOGO "0.328.0" /* ATLAS_EXTRA12_2026_12_27: '
          'atlas novo extra_piu3 (24 poses p8_* do Piu '
          'triplo8 sem slot) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos; Jhonatan fora; '
          'local sem subir, nao pronto */ /* TRIPLO8_PIU_2026_12_27:')
    troca("if(frame<0)frame=0;if(frame>673)frame=673; /* ATLAS_EXTRA11_2026_12_27 */",
          "if(frame<0)frame=0;if(frame>697)frame=697; /* ATLAS_EXTRA12_2026_12_27 */")
    m = re.search(r"static const short EXTRA_EQ\[368\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 392
    src = (src[:m.start()] + f"static const short EXTRA_EQ[392]="
           f"{{{eq_total}}};" + src[m.end():])
    troca("frame<626?1:frame<650?2:5; /* ATLAS_EXTRA11_2026_12_27 */",
          "frame<626?1:frame<650?2:frame<674?5:3; /* ATLAS_EXTRA12_2026_12_27 */")
    troca("frame<650?extraNuscas2:extraAlex3;",
          "frame<650?extraNuscas2:frame<674?extraAlex3:extraPiu3;")
    troca("frame<650?frame-626:frame-650;",
          "frame<650?frame-626:frame<674?frame-650:frame-674;")
    troca("static C2D_SpriteSheet extraAlex3; /* ATLAS_EXTRA11_2026_12_27 */",
          "static C2D_SpriteSheet extraAlex3; /* ATLAS_EXTRA11_2026_12_27 */\n"
          "static C2D_SpriteSheet extraPiu3; /* ATLAS_EXTRA12_2026_12_27 */")
    troca(" else if(!quer&&extraAlex3){\n"
          "  C2D_SpriteSheetFree(extraAlex3);extraAlex3=NULL;}}",
          " else if(!quer&&extraAlex3){\n"
          "  C2D_SpriteSheetFree(extraAlex3);extraAlex3=NULL;}\n"
          " /* ATLAS_EXTRA12_2026_12_27: p8_* do Piu so residente */\n"
          " if(quer&&atlasResidente[3]&&!extraPiu3)\n"
          "  extraPiu3=carregarAtlas(extra_piu3_t3x,\n"
          "   extra_piu3_t3x_size);\n"
          " else if(!quer&&extraPiu3){\n"
          "  C2D_SpriteSheetFree(extraPiu3);extraPiu3=NULL;}}")
    troca(" if(quem==5&&extraAlex3){C2D_SpriteSheetFree(extraAlex3);extraAlex3=NULL;} /* ATLAS_EXTRA11_2026_12_27 */",
          " if(quem==5&&extraAlex3){C2D_SpriteSheetFree(extraAlex3);extraAlex3=NULL;} /* ATLAS_EXTRA11_2026_12_27 */\n"
          " if(quem==3&&extraPiu3){C2D_SpriteSheetFree(extraPiu3);extraPiu3=NULL;} /* ATLAS_EXTRA12_2026_12_27 */")
    troca("if(quem<0||quem>=N_LUTADORES||pose<0||pose>673)return; /* ATLAS_EXTRA11_2026_12_27 */",
          "if(quem<0||quem>=N_LUTADORES||pose<0||pose>697)return; /* ATLAS_EXTRA12_2026_12_27 */")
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
    print(f"3ds: 24 poses extra12, gfx.zip {len(entradas)} "
          f"entradas/{len(dados)} bytes sha256 {sha[:12]}")
    for r in registros:
        print(r["pose"], "frame", r["frame"], r["clip"], "quadro",
              r["quadro"], r["token_antes"], "->", r["token"],
              "eq", r["equivalente"], "canvas", r["canvas"])
    return man


if __name__ == "__main__":
    aplicar_3ds()
