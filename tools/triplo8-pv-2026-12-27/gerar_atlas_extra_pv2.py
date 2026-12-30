#!/usr/bin/env python3
"""Atlas extra pv2 -- triplo8 PV 2026-12-27 manha (local, sem subir).

Aplica as 24 poses pv9_* do PV (triplo8, Mobile 0.346.0)
sem slot livre no 3DS. Atlas novo extra_pv2
em rgba5551, frames 818-841, tokens FR_XPV2_00..23, carregado
so no par solo/selecao (igual var/meio/extra; turma/menu/time
nao carregam e caem no equivalente = token original do clip,
heap dos conjuntos grandes identico). Token trocado num quadro
sem hitbox do clip semantico; ticks/transform/caixas intactos.
Nada apagado, levas/historia intactas, Sombra sem duplicar
(quem!=11 cai no equivalente, igual extra_pv).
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
 ("pv9_esquiva_saida", "CLIP_ESQUIVA_Q"),
 ("pv9_tonto_balanco", "CLIP_TONTO_Q"),
 ("pv9_cair_chao", "CLIP_CAIR_Q"),
 ("pv9_rolamento_saida", "CLIP_ROLAMENTO_Q"),
 ("pv9_andar_tras_passo", "CLIP_DASH_TRAS_Q"),
 ("pv9_taunt_riso", "CLIP_TAUNT_Q"),
 ("pv9_entrada_salto", "CLIP_ENTRADA_Q"),
 ("pv9_max_aura", "CLIP_MAX_Q"),
 ("pv9_vitoria_punho", "CLIP_VITORIA_Q"),
 ("pv9_rasteira_saida", "CLIP_APANHAR_AGACHADO_Q"),
 ("pv9_soco_saida", "CLIP_CORRER_Q"),
 ("pv9_chute_saida", "CLIP_CORRER_Q"),
 ("pv9_empurrao_cd_saida", "CLIP_DASH_FRENTE_Q"),
 ("pv9_recuo_saida", "CLIP_IDLE_Q"),
 ("pv9_forte_saida", "CLIP_CORRER_Q"),
 ("pv9_levantar_joelho", "CLIP_LEVANTAR_Q"),
 ("pv9_rec_aerea_queda", "CLIP_REC_AEREA_Q"),
 ("pv9_derrota_chao", "CLIP_CAIR_KO_Q"),
 ("pv9_soco_aereo_saida", "CLIP_PULAR_Q"),
 ("pv9_impacto_guarda_empurrao", "CLIP_APANHAR_Q"),
 ("pv9_bloquear_firme", "CLIP_IDLE_Q"),
 ("pv9_agachar_guarda", "CLIP_IDLE_Q"),
 ("pv9_especial_prep", "CLIP_CORRER_Q"),
 ("pv9_super_prep", "CLIP_SUPER_TICK_Q"),
]
FRAME0 = 818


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
    if "TRIPLO8_PV_2026_12_27" in src and manifesto_p.exists():
        print("3ds: atlas extra_pv2 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    enum = valores_enum(src)
    registros = []
    idle = Image.open(gfx / "meio_pv_10.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    molde = Image.new("RGBA", (128, 104), (0, 0, 0, 0))
    molde.putpixel((0, 103), (0, 0, 0, 255))
    linhas = ["--atlas -f rgba5551 -z auto"]
    for i, (pose, _c) in enumerate(POSES):
        tela, fator = encaixar(MOB / "pv/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_pv2_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_pv2.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_pv2_t3x.h").write_text(
        "/* stub atlas extra_pv2 p/ syntax check "
        "(2026-12-27 triplo8 pv) */\n"
        "static const unsigned char extra_pv2_t3x[]={0};\n"
        "static const unsigned int extra_pv2_t3x_size=1;\n")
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
        novo = f"FR_XPV2_{i:02d}"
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

    troca('#include "extra_jao3_t3x.h" /* TRIPLO8_JAO_2026_12_27 */',
          '#include "extra_jao3_t3x.h" /* TRIPLO8_JAO_2026_12_27 */\n'
          '#include "extra_pv2_t3x.h" /* TRIPLO8_PV_2026_12_27 */')
    defs = [f"#define FR_XPV2_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XJ3_23 817",
          "#define FR_XJ3_23 817\n"
          "/* TRIPLO8_PV_2026_12_27 frames extra 818-841 (pv9_* PV) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.334.0"',
          '#define VERSAO_JOGO "0.335.0" /* TRIPLO8_PV_2026_12_27: '
          'atlas novo extra_pv2 (24 poses pv9_* do PV '
          'triplo8) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, PV 216->240; '
          'Jhonatan fora; local sem subir, nao pronto */ /* 0.334.0')
    troca("if(frame<0)frame=0;if(frame>817)frame=817; /* TRIPLO8_JAO_2026_12_27 */",
          "if(frame<0)frame=0;if(frame>841)frame=841; /* TRIPLO8_PV_2026_12_27 */")
    m = re.search(r"static const short EXTRA_EQ\[512\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 536
    src = (src[:m.start()] + f"static const short EXTRA_EQ[536]="
           f"{{{eq_total}}};" + src[m.end():])
    m = re.search(r"  int dono=[^\n]*;", src); assert m
    linha = m.group(0)
    troca(linha, linha.replace("frame<794?10:7;", "frame<794?10:frame<818?7:11;"))
    troca("frame<794?extraGil2:extraJao3;",
          "frame<794?extraGil2:frame<818?extraJao3:extraPv2;")
    m = re.search(r"  int idx=frame<311[^\n]*;", src); assert m
    linha = m.group(0)
    assert linha.rstrip().endswith("frame-794;"), linha[-80:]
    troca(linha, linha.replace("frame-794;", "frame<818?frame-794:frame-818;"))
    troca("static C2D_SpriteSheet extraJao3; /* TRIPLO8_JAO_2026_12_27 */",
          "static C2D_SpriteSheet extraJao3; /* TRIPLO8_JAO_2026_12_27 */\n"
          "static C2D_SpriteSheet extraPv2; /* TRIPLO8_PV_2026_12_27 */")
    troca(" /* TRIPLO8_JAO_2026_12_27: j8_* do Jao so residente */\n"
          " if(quer&&atlasResidente[7]&&!extraJao3)\n"
          "  extraJao3=carregarAtlas(extra_jao3_t3x,\n"
          "   extra_jao3_t3x_size);\n"
          " else if(!quer&&extraJao3){\n"
          "  C2D_SpriteSheetFree(extraJao3);extraJao3=NULL;}",
          " /* TRIPLO8_JAO_2026_12_27: j8_* do Jao so residente */\n"
          " if(quer&&atlasResidente[7]&&!extraJao3)\n"
          "  extraJao3=carregarAtlas(extra_jao3_t3x,\n"
          "   extra_jao3_t3x_size);\n"
          " else if(!quer&&extraJao3){\n"
          "  C2D_SpriteSheetFree(extraJao3);extraJao3=NULL;}\n"
          " /* TRIPLO8_PV_2026_12_27: pv9_* do PV so residente */\n"
          " if(quer&&atlasResidente[11]&&!extraPv2)\n"
          "  extraPv2=carregarAtlas(extra_pv2_t3x,\n"
          "   extra_pv2_t3x_size);\n"
          " else if(!quer&&extraPv2){\n"
          "  C2D_SpriteSheetFree(extraPv2);extraPv2=NULL;}")
    troca(" if(quem==7&&extraJao3){C2D_SpriteSheetFree(extraJao3);extraJao3=NULL;} /* TRIPLO8_JAO_2026_12_27 */",
          " if(quem==7&&extraJao3){C2D_SpriteSheetFree(extraJao3);extraJao3=NULL;} /* TRIPLO8_JAO_2026_12_27 */\n"
          " if(quem==11&&extraPv2){C2D_SpriteSheetFree(extraPv2);extraPv2=NULL;} /* TRIPLO8_PV_2026_12_27 */")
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
    print(f"3ds: 24 poses extra_pv2, gfx.zip {len(entradas)} "
          f"entradas/{len(dados)} bytes sha256 {sha[:12]}")
    for r in registros:
        print(r["pose"], "frame", r["frame"], r["clip"], "quadro",
              r["quadro"], r["token_antes"], "->", r["token"],
              "eq", r["equivalente"], "canvas", r["canvas"])
    return man


if __name__ == "__main__":
    aplicar_3ds()
