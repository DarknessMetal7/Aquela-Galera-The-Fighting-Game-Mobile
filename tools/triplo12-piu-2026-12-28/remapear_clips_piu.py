#!/usr/bin/env python3
"""Remapeia clips: 24 p12_* Piu substituem slot blend p_b_* sem hit
do clip do golpe, ticks/caixas intactos. Blend 282->258/942.
Versao 0.407.0/470 -> 0.408.0/471. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "soco_prep": (["CLIP_PIU_SOCO_ESFORCADO"], 0.15, "preparacao ativa sem hit"),
 "soco_volta": (["CLIP_PIU_SOCO_ESFORCADO"], 0.9, "volta le guarda ativa sem hit"),
 "soco_baixo_prep": (["CLIP_PIU_SOCO_BAIXO"], 0.15, "preparacao ativa sem hit"),
 "soco_baixo_volta": (["CLIP_PIU_SOCO_BAIXO"], 0.9, "volta le guarda ativa sem hit"),
 "rodado_prep": (["CLIP_PIU_CHUTE_RODADO"], 0.15, "preparacao ativa sem hit"),
 "rodado_volta": (["CLIP_PIU_CHUTE_RODADO"], 0.9, "volta le guarda ativa sem hit"),
 "rasteira_prep": (["CLIP_PIU_RASTEIRA"], 0.15, "preparacao ativa sem hit"),
 "rasteira_volta": (["CLIP_PIU_RASTEIRA"], 0.9, "volta le guarda ativa sem hit"),
 "agarrao_prep": (["CLIP_PIU_EMPURRAO_CD"], 0.15, "preparacao agarrao vizinho declarado palmas abertas ativa sem hit"),
 "agarrao_volta": (["CLIP_PIU_EMPURRAO_CD"], 0.9, "volta le guarda ativa sem hit"),
 "esforco_prep": (["CLIP_PIU_ESFORCO"], 0.15, "preparacao ativa sem hit"),
 "esforco_volta": (["CLIP_PIU_ESFORCO"], 0.9, "volta le guarda ativa sem hit"),
 "rodado_curto_prep": (["CLIP_PIU_RODADO_CURTO"], 0.15, "preparacao ativa sem hit"),
 "rodado_curto_volta": (["CLIP_PIU_RODADO_CURTO"], 0.9, "volta le guarda ativa sem hit"),
 "rodado_forte_prep": (["CLIP_PIU_RODADO_FORTE"], 0.15, "preparacao ativa sem hit"),
 "rodado_forte_volta": (["CLIP_PIU_RODADO_FORTE"], 0.9, "volta le guarda ativa sem hit"),
 "max_prep": (["CLIP_MAX_PIU"], 0.15, "preparacao ativa sem hit"),
 "max_volta": (["CLIP_MAX_PIU"], 0.9, "volta le guarda ativa sem hit"),
 "empurrao_prep": (["CLIP_PIU_EMPURRAO_CD"], 0.15, "preparacao ativa sem hit"),
 "empurrao_volta": (["CLIP_PIU_EMPURRAO_CD"], 0.9, "volta le guarda ativa sem hit"),
 "aereo_prep": (["CLIP_PIU_CHUTE_AEREO"], 0.15, "preparacao ativa sem hit"),
 "aereo_volta": (["CLIP_PIU_CHUTE_AEREO"], 0.9, "volta le guarda ativa sem hit"),
 "recuo_prep": (["CLIP_PIU_RECUO_TROPECANDO"], 0.15, "preparacao ativa sem hit"),
 "recuo_volta": (["CLIP_PIU_RECUO_TROPECANDO"], 0.9, "volta le guarda ativa sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO12_PIU_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"p12_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("p_b_") or "hit" in params: continue
                pos = ini + fm.start(1)
                if pos in usados: continue
                esc = re.search(r'escY = ([\d.]+)f', params)
                dist = abs(float(esc.group(1))-1) if esc else .05
                cand.append((dist+abs(i/max(1,len(frames)-1)-frac_alvo)*.5, pos, token, cname, i))
            if cand:
                cand.sort(); achou = cand[0]; break
        if not achou: raise SystemExit(f"SEM SLOT {pose}")
        _, pos, token, cname, idx = achou; usados.add(pos)
        trocas.append((pos, token, alvo, cname, idx, ressalva))
    for pos, token, alvo, *_ in sorted(trocas, reverse=True):
        assert kt[pos:pos+len(token)] == token
        kt = kt[:pos]+alvo+kt[pos+len(token):]
    poses = [i["pose"] for i in MAN["poses"]]
    linhas = "\n".join(f'        "p12_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.408.0 triplo12 Piu: canvas 520 pes na base\n"
           "    private fun fatorPoseP1220261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseA1220261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseA1220261228(pose) ?:\n        fatorPoseP1220261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"p12_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO12_ALEX = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.408.0 triplo12 Piu (so piu; Sombra copia le a pasta piu)\n"
                    f"    private val POSES_PRELOAD_TRIPLO12_PIU = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO11_PIU +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO12_PIU +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.407.0" /* TRIPLO12_ALEX_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.408.0" /* TRIPLO12_PIU_2026_12_28: '
            '24 poses novas p12_* do Piu preparacao/volta dos golpes registrados (folhas chroma magenta da opcao C cordao dourado reto, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend p_b_* sem hit do clip do golpe/vizinho declarado, ticks/caixas '
            'intactos (blend 282->258/942, Piu 264->288 poses novas); '
            'fatorPoseP1220261228 1.1818f, preload so piu, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, cordao medalhao nem sempre reto, agarrao_prep palmas abertas, max aura azul grande, aereo_volta/recuo le queda, voltas le guarda, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.407.0 /* TRIPLO12_ALEX_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 470" in g and 'versionName = "0.407.0"' in g
    GRADLE.write_text(g.replace("versionCode = 470","versionCode = 471").replace('versionName = "0.407.0"','versionName = "0.408.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.408.0/471 trocas",len(trocas))
if __name__ == "__main__": main()
