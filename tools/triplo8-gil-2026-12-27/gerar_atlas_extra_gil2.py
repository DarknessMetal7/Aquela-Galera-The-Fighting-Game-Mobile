#!/usr/bin/env python3
"""Atlas extra gil2 -- triplo8 Gil 2026-12-27 manha (local, sem subir).

Aplica as 24 poses gl8_* do Gil (triplo8, Mobile 0.344.0)
sem slot livre no 3DS. Atlas novo extra_gil2
em rgba5551, frames 770-793, tokens FR_XG2_00..23, carregado
so no par solo/selecao (igual var/meio/extra; turma/menu/time
nao carregam e caem no equivalente = token original do clip,
heap dos conjuntos grandes identico). Token trocado num quadro
sem hitbox do clip semantico; ticks/transform/caixas intactos.
Nada apagado, levas/historia intactas, Sombra sem duplicar
(quem!=10 cai no equivalente, igual extra_gil).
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
 ("gl8_esquiva_saida", "CLIP_ESQUIVA_Q"),
 ("gl8_tonto_giro", "CLIP_TONTO_Q"),
 ("gl8_cair_rolando", "CLIP_CAIR_Q"),
 ("gl8_rolamento_saida", "CLIP_ROLAMENTO_Q"),
 ("gl8_andar_tras", "CLIP_ANDAR_Q"),
 ("gl8_taunt_saida", "CLIP_TAUNT_Q"),
 ("gl8_entrada_saida", "CLIP_ENTRADA_Q"),
 ("gl8_max_saida", "CLIP_MAX_Q"),
 ("gl8_vitoria_saida", "CLIP_VITORIA_Q"),
 ("gl8_rasteira_saida", "CLIP_CHUTE_Q"),
 ("gl8_soco_saida", "CLIP_ANDAR_Q"),
 ("gl8_chute_saida", "CLIP_ANDAR_Q"),
 ("gl8_empurrao_cd_saida", "CLIP_ANDAR_Q"),
 ("gl8_recuo_saida", "CLIP_IDLE_Q"),
 ("gl8_forte_saida", "CLIP_ANDAR_Q"),
 ("gl8_levantar", "CLIP_LEVANTAR_Q"),
 ("gl8_rec_aerea_saida", "CLIP_REC_AEREA_Q"),
 ("gl8_derrota_chao", "CLIP_CAIR_KO_Q"),
 ("gl8_soco_aereo_saida", "CLIP_PULAR_Q"),
 ("gl8_impacto_guarda", "CLIP_ANDAR_Q"),
 ("gl8_bloquear", "CLIP_IDLE_Q"),
 ("gl8_agachar", "CLIP_BLOQUEAR_AGACHADO_Q"),
 ("gl8_especial_prep", "CLIP_IDLE_Q"),
 ("gl8_super_prep", "CLIP_SUPER_TICK_Q"),
]
FRAME0 = 770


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
    if "TRIPLO8_GIL_2026_12_27" in src and manifesto_p.exists():
        print("3ds: atlas extra_gil2 ja aplicado (idempotente)")
        return json.loads(manifesto_p.read_text())
    enum = valores_enum(src)
    registros = []
    idle = Image.open(gfx / "meio_gil_10.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    molde = Image.new("RGBA", (128, 104), (0, 0, 0, 0))
    molde.putpixel((0, 103), (0, 0, 0, 255))
    linhas = ["--atlas -f rgba5551 -z auto"]
    for i, (pose, _c) in enumerate(POSES):
        tela, fator = encaixar(MOB / "gil/skin1" / f"{pose}.png",
                               molde, frac_ref)
        arq = f"extra_gil2_{i:02d}.png"
        tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": pose, "frame": FRAME0 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4)})
    (gfx / "extra_gil2.t3s").write_text("\n".join(linhas) + "\n")
    (base / "tools/stubs/extra_gil2_t3x.h").write_text(
        "/* stub atlas extra_gil2 p/ syntax check "
        "(2026-12-27 triplo8 gil) */\n"
        "static const unsigned char extra_gil2_t3x[]={0};\n"
        "static const unsigned int extra_gil2_t3x_size=1;\n")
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
        novo = f"FR_XG2_{i:02d}"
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

    troca('#include "extra_gil2_t3x.h" /* TRIPLO8_GIL_2026_12_27 */' if False else '#include "extra_rafael2_t3x.h" /* TRIPLO8_RAFAEL_2026_12_27 */',
          '#include "extra_rafael2_t3x.h" /* TRIPLO8_RAFAEL_2026_12_27 */\n'
          '#include "extra_gil2_t3x.h" /* TRIPLO8_GIL_2026_12_27 */')
    defs = [f"#define FR_XG2_{i:02d} {FRAME0 + i}" for i in range(24)]
    troca("#define FR_XR2_23 769",
          "#define FR_XR2_23 769\n"
          "/* TRIPLO8_GIL_2026_12_27 frames extra 770-793 (gl8_* Gil) */\n"
          + "\n".join(defs))
    troca('#define VERSAO_JOGO "0.332.0"',
          '#define VERSAO_JOGO "0.333.0" /* TRIPLO8_GIL_2026_12_27: '
          'atlas novo extra_gil2 (24 poses gl8_* do Gil '
          'triplo8) so no par solo/selecao, fallback '
          'equivalente, ticks/caixas intactos, Gil 216->240; '
          'Jhonatan fora; local sem subir, nao pronto */ /* 0.332.0')
    troca("if(frame<0)frame=0;if(frame>769)frame=769; /* TRIPLO8_RAFAEL_2026_12_27 */",
          "if(frame<0)frame=0;if(frame>793)frame=793; /* TRIPLO8_GIL_2026_12_27 */")
    m = re.search(r"static const short EXTRA_EQ\[464\]=\{([\d,]+)\};", src)
    assert m
    eq_total = m.group(1) + "," + ",".join(str(v) for v in eq)
    assert len(eq_total.split(",")) == 488
    src = (src[:m.start()] + f"static const short EXTRA_EQ[488]="
           f"{{{eq_total}}};" + src[m.end():])
    m = re.search(r"  int dono=[^\n]*;", src); assert m
    linha = m.group(0)
    troca(linha, linha.replace("frame<746?6:9;", "frame<746?6:frame<770?9:10;"))
    troca("frame<746?extraSombra4:extraRafael2;",
          "frame<746?extraSombra4:frame<770?extraRafael2:extraGil2;")
    m = re.search(r"  int idx=frame<311[^\n]*;", src); assert m
    linha = m.group(0)
    assert linha.rstrip().endswith("frame-746;"), linha[-80:]
    troca(linha, linha.replace("frame-746;", "frame<770?frame-746:frame-770;"))
    troca("static C2D_SpriteSheet extraRafael2; /* TRIPLO8_RAFAEL_2026_12_27 */",
          "static C2D_SpriteSheet extraRafael2; /* TRIPLO8_RAFAEL_2026_12_27 */\n"
          "static C2D_SpriteSheet extraGil2; /* TRIPLO8_GIL_2026_12_27 */")
    troca(" /* ATLAS_EXTRA13_2026_12_27: mu8_* do Mushi so residente */\n"
          " if(quer&&atlasResidente[4]&&!extraMushi2)\n"
          "  extraMushi2=carregarAtlas(extra_mushi2_t3x,\n"
          "   extra_mushi2_t3x_size);\n"
          " else if(!quer&&extraMushi2){\n"
          "  C2D_SpriteSheetFree(extraMushi2);extraMushi2=NULL;}",
          " /* ATLAS_EXTRA13_2026_12_27: mu8_* do Mushi so residente */\n"
          " if(quer&&atlasResidente[4]&&!extraMushi2)\n"
          "  extraMushi2=carregarAtlas(extra_mushi2_t3x,\n"
          "   extra_mushi2_t3x_size);\n"
          " else if(!quer&&extraMushi2){\n"
          "  C2D_SpriteSheetFree(extraMushi2);extraMushi2=NULL;}\n"
          " /* TRIPLO8_GIL_2026_12_27: gl8_* do Gil so residente */\n"
          " if(quer&&atlasResidente[10]&&!extraGil2)\n"
          "  extraGil2=carregarAtlas(extra_gil2_t3x,\n"
          "   extra_gil2_t3x_size);\n"
          " else if(!quer&&extraGil2){\n"
          "  C2D_SpriteSheetFree(extraGil2);extraGil2=NULL;}")
    troca(" if(quem==10&&extraGil){C2D_SpriteSheetFree(extraGil);extraGil=NULL;}",
          " if(quem==10&&extraGil){C2D_SpriteSheetFree(extraGil);extraGil=NULL;}\n"
          " if(quem==10&&extraGil2){C2D_SpriteSheetFree(extraGil2);extraGil2=NULL;} /* TRIPLO8_GIL_2026_12_27 */")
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
    print(f"3ds: 24 poses extra_gil2, gfx.zip {len(entradas)} "
          f"entradas/{len(dados)} bytes sha256 {sha[:12]}")
    for r in registros:
        print(r["pose"], "frame", r["frame"], r["clip"], "quadro",
              r["quadro"], r["token_antes"], "->", r["token"],
              "eq", r["equivalente"], "canvas", r["canvas"])
    return man


if __name__ == "__main__":
    aplicar_3ds()
