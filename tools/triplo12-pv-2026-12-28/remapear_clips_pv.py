#!/usr/bin/env python3
"""Remapeia clips: 24 pv12_* PV substituem slot blend pv2_b_* sem hit do clip do golpe, ticks/caixas intactos. Blend 270->246/942. Versao 0.413.0/476 -> 0.414.0/477. Idempotente."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "soco_prep": (["CLIP_SOCO_PV","CLIP_FORTE_PV"], 0.12, "sem hit; vizinho FORTE declarado (soco sem blend livre)"),
 "soco_volta": (["CLIP_SOCO_PV","CLIP_FORTE_PV"], 0.92, "sem hit; vizinho FORTE declarado (soco sem blend livre)"),
 "soco_baixo_prep": (["CLIP_SOCO_BAIXO_PV"], 0.12, "sem hit"),
 "soco_baixo_volta": (["CLIP_SOCO_BAIXO_PV"], 0.92, "sem hit"),
 "soco_aereo_prep": (["CLIP_SOCO_AEREO_PV","CLIP_PULAR_PV"], 0.12, "sem hit; vizinho PULAR declarado (soco aereo sem blend livre)"),
 "soco_aereo_volta": (["CLIP_SOCO_AEREO_PV","CLIP_PULAR_PV"], 0.92, "sem hit; vizinho PULAR declarado (soco aereo sem blend livre)"),
 "chute_prep": (["CLIP_CHUTE_PV"], 0.12, "sem hit"),
 "chute_volta": (["CLIP_CHUTE_PV"], 0.92, "sem hit"),
 "chute_aereo_prep": (["CLIP_CHUTE_AEREO_PV"], 0.12, "sem hit"),
 "chute_aereo_volta": (["CLIP_CHUTE_AEREO_PV"], 0.92, "sem hit"),
 "rasteira_prep": (["CLIP_RASTEIRA_PV"], 0.12, "sem hit"),
 "rasteira_volta": (["CLIP_RASTEIRA_PV"], 0.92, "sem hit"),
 "empurrao_prep": (["CLIP_EMPURRAO_CD_PV"], 0.12, "sem hit"),
 "empurrao_volta": (["CLIP_EMPURRAO_CD_PV"], 0.92, "sem hit"),
 "especial_prep": (["CLIP_ESPECIAL_PV"], 0.12, "sem hit"),
 "especial_volta": (["CLIP_ESPECIAL_PV"], 0.92, "sem hit"),
 "forte_prep": (["CLIP_FORTE_PV"], 0.12, "sem hit"),
 "forte_volta": (["CLIP_FORTE_PV"], 0.92, "sem hit"),
 "frente_prep": (["CLIP_FRENTE_PV"], 0.12, "sem hit"),
 "frente_volta": (["CLIP_FRENTE_PV"], 0.92, "sem hit"),
 "recuo_prep": (["CLIP_RECUO_PV"], 0.12, "sem hit"),
 "recuo_volta": (["CLIP_RECUO_PV"], 0.92, "sem hit"),
 "super_prep": (["CLIP_SUPER_PV"], 0.12, "sem hit"),
 "super_volta": (["CLIP_SUPER_PV"], 0.92, "sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO12_PV_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"pv12_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("pv2_b_") or "hit" in params: continue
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
    linhas = "\n".join(f'        "pv12_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.414.0 triplo12 PV: canvas 520 pes na base\n"
           "    private fun fatorPosePv1220261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseJ1220261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseJ1220261228(pose) ?:\n        fatorPosePv1220261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"pv12_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO12_JAO = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.414.0 triplo12 PV (so pv)\n"
                    f"    private val POSES_PRELOAD_TRIPLO12_PV = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO11_PV\n"
    assert kt.count(ramo) == 1
    kt = kt.replace(ramo, ramo[:-1] + " +\n"
                    "                        POSES_PRELOAD_TRIPLO12_PV\n", 1)
    velho = 'private val VERSAO_JOGO = "0.413.0" /* TRIPLO12_JAO_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.414.0" /* TRIPLO12_PV_2026_12_28: '
            '24 poses novas pv12_* do PV Pvoi estilo Joe preparacao/volta dos golpes registrados (folhas chroma magenta da direcao aprovada 2026-12-24 + contato triplo11, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend pv2_b_* sem hit do clip do golpe, ticks/caixas '
            'intactos (blend 270->246/942, PV 264->288 poses novas, triplo12 fecha nos 11); '
            'fatorPosePv1220261228 1.1818f, preload so pv, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns sem musculoso demais, soco_prep/soco_baixo_prep/empurrao_prep leem ativo, especial/super aura dourada grande, voltas leem guarda, ativas sem hit; soco/soco_aereo em vizinho FORTE/PULAR declarado se usado; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.413.0 /* TRIPLO12_JAO_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 476" in g and 'versionName = "0.413.0"' in g
    GRADLE.write_text(g.replace("versionCode = 476","versionCode = 477").replace('versionName = "0.413.0"','versionName = "0.414.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.414.0/477 trocas",len(trocas))
if __name__ == "__main__": main()
