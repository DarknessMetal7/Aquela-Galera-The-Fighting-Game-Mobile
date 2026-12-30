#!/usr/bin/env python3
"""Remapeia clips: 24 rf14_* Rafael substituem slot blend r2_b_* sem hit
do clip de golpe, ticks/caixas intactos. Blend 258->234/942.
Versao 0.432.0/495 -> 0.433.0/496. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "soco_prep": (["CLIP_SOCO_RAFAEL","CLIP_FRENTE_RAFAEL"], 0.15, "sem hit; soco sem slot blend livre, vizinho frente declarado"),
 "soco_volta": (["CLIP_SOCO_RAFAEL","CLIP_FRENTE_RAFAEL"], 0.9, "sem hit; soco sem slot blend livre, vizinho frente declarado"),
 "soco_baixo_prep": (["CLIP_SOCO_BAIXO_RAFAEL","CLIP_FRENTE_RAFAEL"], 0.15, "sem hit"),
 "soco_baixo_volta": (["CLIP_SOCO_BAIXO_RAFAEL","CLIP_FRENTE_RAFAEL"], 0.9, "sem hit; vizinho frente declarado onde esgotou"),
 "chute_prep": (["CLIP_CHUTE_RAFAEL","CLIP_CHUTE_AEREO_RAFAEL"], 0.15, "sem hit; chute sem slot blend livre, vizinho chute_aereo declarado"),
 "chute_volta": (["CLIP_CHUTE_RAFAEL","CLIP_CHUTE_AEREO_RAFAEL"], 0.9, "sem hit; chute sem slot blend livre, vizinho chute_aereo declarado"),
 "rasteira_prep": (["CLIP_RASTEIRA_RAFAEL"], 0.15, "sem hit"),
 "rasteira_volta": (["CLIP_RASTEIRA_RAFAEL"], 0.9, "sem hit"),
 "forte_prep": (["CLIP_FORTE_RAFAEL"], 0.15, "sem hit"),
 "forte_volta": (["CLIP_FORTE_RAFAEL"], 0.9, "sem hit"),
 "unico_prep": (["CLIP_UNICO_RAFAEL"], 0.15, "sem hit"),
 "unico_volta": (["CLIP_UNICO_RAFAEL"], 0.9, "sem hit"),
 "especial_prep": (["CLIP_ESPECIAL_RAFAEL"], 0.15, "sem hit"),
 "especial_volta": (["CLIP_ESPECIAL_RAFAEL"], 0.9, "sem hit"),
 "super_prep": (["CLIP_SUPER_RAFAEL"], 0.15, "sem hit"),
 "super_volta": (["CLIP_SUPER_RAFAEL"], 0.9, "sem hit"),
 "max_prep": (["CLIP_MAX_RAFAEL"], 0.15, "sem hit"),
 "max_volta": (["CLIP_MAX_RAFAEL"], 0.9, "sem hit"),
 "empurrao_prep": (["CLIP_EMPURRAO_CD_RAFAEL"], 0.15, "sem hit"),
 "empurrao_volta": (["CLIP_EMPURRAO_CD_RAFAEL"], 0.9, "sem hit"),
 "aereo_prep": (["CLIP_SOCO_AEREO_RAFAEL","CLIP_REC_AEREA_RAFAEL"], 0.15, "sem hit; vizinho rec_aerea declarado onde esgotou"),
 "aereo_volta": (["CLIP_SOCO_AEREO_RAFAEL","CLIP_REC_AEREA_RAFAEL"], 0.9, "sem hit; vizinho rec_aerea declarado onde esgotou"),
 "recuo_prep": (["CLIP_RECUO_RAFAEL"], 0.15, "sem hit"),
 "recuo_volta": (["CLIP_RECUO_RAFAEL"], 0.9, "sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO14_RAFAEL_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"rf14_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("r2_b_") or "hit" in params: continue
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
    linhas = "\n".join(f'        "rf14_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.433.0 triplo14 Rafael: canvas 520 pes na base\n"
           "    private fun fatorPoseRf1420261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseSo1420261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseSo1320261228(pose) ?:\n        fatorPoseRf1420261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"rf14_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO14_SOMBRA = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.433.0 triplo14 Rafael (so rafael; Sombra copia le a pasta rafael)\n"
                    f"    private val POSES_PRELOAD_TRIPLO14_RAFAEL = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO13_RAFAEL\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo[:-1] + " +\n                        POSES_PRELOAD_TRIPLO14_RAFAEL\n", 1)
    velho = 'private val VERSAO_JOGO = "0.432.0" /* TRIPLO14_SOMBRA_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.433.0" /* TRIPLO14_RAFAEL_2026_12_28: '
            '24 poses novas rf14_* do Rafael preparacao/volta dos golpes bebados (folhas chroma magenta da direcao aprovada 2026-12-24 + contato triplo13, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, magrao bracos finos topo descolorido bigode fino faixa no queixo piercing faixa vermelha na cintura cambaleando estilo Chin) canvas 520, '
            'cada uma substituindo slot blend r2_b_* sem hit do clip de golpe, ticks/caixas '
            'intactos (blend 258->234/942, Rafael 312->336 poses novas); '
            'fatorPoseRf1420261228 1.1818f, preload so rafael, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, empurrao palmas abertas, aereo_prep le soco ativo, especial garrafa, max sorriso largo aura nos pes, voltas le guarda, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.432.0 /* TRIPLO14_SOMBRA_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 495" in g and 'versionName = "0.432.0"' in g
    GRADLE.write_text(g.replace("versionCode = 495","versionCode = 496").replace('versionName = "0.432.0"','versionName = "0.433.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.433.0/496 trocas",len(trocas))
if __name__ == "__main__": main()
