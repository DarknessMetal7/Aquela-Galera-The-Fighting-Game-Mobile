#!/usr/bin/env python3
"""Remapeia clips: 24 mu14_* Mushi substituem slot blend m2_b_* sem hit
do clip do golpe, ticks/caixas intactos. Blend 137->113/912.
Versao 0.430.0/493 -> 0.431.0/494. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "soco_prep": (["CLIP_MUSHI_PALMA_JUDO","CLIP_TAUNT_MUSHI","CLIP_MAX_MUSHI"], 0.15, "sem hit; clip proprio sem blend livre, vizinho declarado"),
 "soco_volta": (["CLIP_MUSHI_PALMA_JUDO","CLIP_MAX_MUSHI","CLIP_TAUNT_MUSHI"], 0.9, "sem hit; vizinho declarado"),
 "soco_baixo_prep": (["CLIP_MUSHI_PALMA_BAIXA","CLIP_BLOQUEAR_AGACHADO_MUSHI"], 0.15, "sem hit; vizinho declarado"),
 "soco_baixo_volta": (["CLIP_MUSHI_PALMA_BAIXA","CLIP_BLOQUEAR_AGACHADO_MUSHI","CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI"], 0.9, "sem hit; vizinho declarado"),
 "chute_prep": (["CLIP_MUSHI_CHUTE_JUDO"], 0.15, "sem hit"),
 "chute_volta": (["CLIP_MUSHI_CHUTE_JUDO"], 0.9, "sem hit"),
 "rasteira_prep": (["CLIP_MUSHI_RASTEIRA_JUDO"], 0.15, "sem hit"),
 "rasteira_volta": (["CLIP_MUSHI_RASTEIRA_JUDO","CLIP_MUSHI_CHUTE_JUDO","CLIP_BLOQUEAR_AGACHADO_MUSHI"], 0.9, "sem hit; vizinho declarado"),
 "agarrao_prep": (["CLIP_MUSHI_AVANCO_AGARRAO","CLIP_MUSHI_PROJECAO","CLIP_MAX_MUSHI","CLIP_ENTRADA_MUSHI"], 0.15, "sem hit; vizinho declarado"),
 "agarrao_volta": (["CLIP_MUSHI_PROJECAO","CLIP_ENTRADA_MUSHI","CLIP_VITORIA_MUSHI"], 0.9, "sem hit; vizinho declarado"),
 "ombrada_prep": (["CLIP_MUSHI_CONTRA_ATAQUE","CLIP_ANDAR_TRAS_MUSHI"], 0.15, "sem hit; vizinho declarado"),
 "ombrada_volta": (["CLIP_MUSHI_CONTRA_ATAQUE","CLIP_ANDAR_TRAS_MUSHI","CLIP_ENTRADA_MUSHI"], 0.9, "sem hit; vizinho declarado"),
 "especial_prep": (["CLIP_MUSHI_JUDO_LONGE","CLIP_MAX_MUSHI","CLIP_TAUNT_MUSHI"], 0.15, "sem hit; vizinho declarado"),
 "especial_volta": (["CLIP_MUSHI_JUDO_LONGE","CLIP_TAUNT_MUSHI","CLIP_MAX_MUSHI"], 0.9, "sem hit; vizinho declarado"),
 "super_prep": (["CLIP_MUSHI_QUEDA_PESADA","CLIP_MAX_MUSHI"], 0.15, "sem hit; vizinho declarado"),
 "super_volta": (["CLIP_MUSHI_QUEDA_PESADA","CLIP_VITORIA_MUSHI","CLIP_MAX_MUSHI"], 0.9, "sem hit; vizinho declarado"),
 "max_prep": (["CLIP_MAX_MUSHI"], 0.15, "sem hit"),
 "max_volta": (["CLIP_MAX_MUSHI"], 0.9, "sem hit"),
 "empurrao_prep": (["CLIP_MUSHI_EMPURRAO_CD","CLIP_ENTRADA_MUSHI","CLIP_VITORIA_MUSHI"], 0.15, "sem hit; vizinho declarado, palmas abertas"),
 "empurrao_volta": (["CLIP_MUSHI_EMPURRAO_CD","CLIP_VITORIA_MUSHI","CLIP_ENTRADA_MUSHI"], 0.9, "sem hit; vizinho declarado, volta le empurrao ativo"),
 "aereo_prep": (["CLIP_MUSHI_PALMA_AEREA","CLIP_MUSHI_CHUTE_AEREO"], 0.15, "sem hit"),
 "aereo_volta": (["CLIP_MUSHI_CHUTE_AEREO","CLIP_REC_AEREA_MUSHI"], 0.9, "sem hit"),
 "recuo_prep": (["CLIP_MUSHI_POSTURA_RECUO","CLIP_ANDAR_TRAS_MUSHI"], 0.15, "sem hit"),
 "recuo_volta": (["CLIP_MUSHI_POSTURA_RECUO","CLIP_ANDAR_TRAS_MUSHI"], 0.9, "sem hit; vizinho declarado"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO14_MUSHI_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"mu14_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("m2_b_") or "hit" in params: continue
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
    linhas = "\n".join(f'        "mu14_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.431.0 triplo14 Mushi: canvas 520 pes na base\n"
           "    private fun fatorPoseMu1420261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseP1420261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseP1420261228(pose) ?:\n        fatorPoseMu1420261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"mu14_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO14_PIU = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.431.0 triplo14 Mushi (so mushi; Sombra copia le a pasta mushi)\n"
                    f"    private val POSES_PRELOAD_TRIPLO14_MUSHI = listOf({lista})\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO12_MUSHI +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO13_MUSHI +\n                        POSES_PRELOAD_TRIPLO14_MUSHI +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.430.0" /* TRIPLO14_PIU_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.431.0" /* TRIPLO14_MUSHI_2026_12_28: '
            '24 poses novas mu14_* do Mushi preparacao/volta dos golpes (folhas chroma magenta da opcao E, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, camiseta vermelha lisa cargo cinza-escuro tenis azul cabelo cacheado escuro bigode/cavanhaque pequeno judo sem avental/raio azul) canvas 520, '
            'cada uma substituindo slot blend m2_b_* sem hit do clip do golpe, ticks/caixas intactos (blend 137->113/912, Mushi 312->336 poses novas); '
            'fatorPoseMu1420261228 1.1818f, preload so mushi, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, palmas abertas empurrao, empurrao_volta le empurrao ativo, voltas le guarda, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.430.0 /* TRIPLO14_PIU_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 493" in g and 'versionName = "0.430.0"' in g
    GRADLE.write_text(g.replace("versionCode = 493","versionCode = 494").replace('versionName = "0.430.0"','versionName = "0.431.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.431.0/494 trocas",len(trocas))
if __name__ == "__main__": main()
