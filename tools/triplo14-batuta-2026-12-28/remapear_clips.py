#!/usr/bin/env python3
"""Remapeia clips: 24 bt14_* Batuta substituem slot blend v_b_* sem hit
do clip do golpe, ticks/caixas intactos. Blend 252->228/928.
Versao 0.426.0/489 -> 0.427.0/490. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "soco_prep": (["CLIP_BATUTA_SOCO_PESADO","CLIP_BATUTA_EMPURRAO_CD"], 0.15, "sem hit"),
 "soco_volta": (["CLIP_BATUTA_SOCO_PESADO","CLIP_BATUTA_EMPURRAO_CD"], 0.9, "sem hit; vizinho se esgotado"),
 "soco_baixo_prep": (["CLIP_BATUTA_SOCO_BAIXO"], 0.15, "sem hit"),
 "soco_baixo_volta": (["CLIP_BATUTA_SOCO_BAIXO","CLIP_BATUTA_RASTEIRA"], 0.9, "sem hit; vizinho se esgotado"),
 "chute_prep": (["CLIP_BATUTA_CHUTE_PESADO"], 0.15, "sem hit"),
 "chute_volta": (["CLIP_BATUTA_CHUTE_PESADO"], 0.9, "sem hit"),
 "rasteira_prep": (["CLIP_BATUTA_RASTEIRA"], 0.15, "sem hit"),
 "rasteira_volta": (["CLIP_BATUTA_RASTEIRA"], 0.9, "sem hit"),
 "ombrada_prep": (["CLIP_BATUTA_OMBRADA","CLIP_DASH_FRENTE_BATUTA"], 0.15, "sem hit"),
 "ombrada_volta": (["CLIP_BATUTA_OMBRADA","CLIP_DASH_FRENTE_BATUTA"], 0.9, "sem hit; vizinho se esgotado"),
 "agarrao_prep": (["CLIP_BATUTA_AGARRAO_FORTE"], 0.15, "sem hit"),
 "agarrao_volta": (["CLIP_BATUTA_AGARRAO_FORTE"], 0.9, "sem hit"),
 "sismico_prep": (["CLIP_BATUTA_PUNHO_SISMICO"], 0.15, "sem hit"),
 "sismico_volta": (["CLIP_BATUTA_PUNHO_SISMICO","CLIP_BATUTA_AGARRAO_FORTE"], 0.9, "sem hit"),
 "sismico_forte_prep": (["CLIP_BATUTA_PUNHO_SISMICO_FORTE"], 0.15, "sem hit"),
 "sismico_forte_volta": (["CLIP_BATUTA_PUNHO_SISMICO_FORTE","CLIP_BATUTA_RECUO_GUARDA"], 0.9, "sem hit"),
 "especial_prep": (["CLIP_BATUTA_PUNHO_ESPECIAL"], 0.15, "sem hit"),
 "especial_volta": (["CLIP_BATUTA_PUNHO_ESPECIAL","CLIP_MAX_BATUTA"], 0.9, "sem hit"),
 "onda_prep": (["CLIP_BATUTA_ONDA_GIGANTE","CLIP_BATUTA_EMPURRAO_CD"], 0.15, "sem hit"),
 "onda_volta": (["CLIP_BATUTA_ONDA_GIGANTE","CLIP_BATUTA_EMPURRAO_CD"], 0.9, "sem hit"),
 "max_prep": (["CLIP_MAX_BATUTA"], 0.15, "sem hit"),
 "recuo_prep": (["CLIP_BATUTA_RECUO_GUARDA"], 0.15, "sem hit"),
 "aereo_prep": (["CLIP_BATUTA_SOCO_AEREO"], 0.2, "sem hit"),
 "aereo_volta": (["CLIP_BATUTA_CHUTE_AEREO","CLIP_BATUTA_SOCO_AEREO"], 0.85, "sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO14_BATUTA_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"bt14_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("v_b_") or "hit" in params: continue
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
    linhas = "\n".join(f'        "bt14_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.427.0 triplo14 Batuta: canvas 520 pes na base\n"
           "    private fun fatorPoseBt1420261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseDk1420261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseDk1420261228(pose) ?:\n        fatorPoseBt1420261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"bt14_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO14 = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.427.0 triplo14 Batuta (so rodolpho; Sombra copia le a pasta rodolpho)\n"
                    f"    private val POSES_PRELOAD_TRIPLO14_BATUTA = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO14\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo[:-1] + " +\n                        POSES_PRELOAD_TRIPLO14_BATUTA\n", 1)
    velho = 'private val VERSAO_JOGO = "0.426.0" /* TRIPLO14_DARKNESS_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.427.0" /* TRIPLO14_BATUTA_2026_12_28: '
            '24 poses novas bt14_* do Batuta preparacao/volta dos golpes (folhas chroma verde da opcao D + folha triplo12, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend v_b_* sem hit do clip do golpe, ticks/caixas '
            'intactos (blend 252->228/928, Batuta 360->384 poses novas); '
            'fatorPoseBt1420261228 1.1818f, preload so rodolpho, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, voltas le guarda, bracos definidos, voltas le guarda/ativa, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.426.0 /* TRIPLO14_DARKNESS_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 489" in g and 'versionName = "0.426.0"' in g
    GRADLE.write_text(g.replace("versionCode = 489","versionCode = 490").replace('versionName = "0.426.0"','versionName = "0.427.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.427.0/490 trocas",len(trocas))
if __name__ == "__main__": main()
