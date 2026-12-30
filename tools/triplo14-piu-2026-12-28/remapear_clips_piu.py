#!/usr/bin/env python3
"""Remapeia clips: 24 p14_* Piu substituem slot blend p_b_* sem hit
do clip do golpe, ticks/caixas intactos. Blend 234->210/942.
Versao 0.429.0/492 -> 0.430.0/493. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "soco_prep": (["CLIP_PIU_SOCO_ESFORCADO","CLIP_PIU_ESFORCO"], 0.15, "sem hit; vizinho esforco declarado"),
 "soco_volta": (["CLIP_PIU_SOCO_ESFORCADO","CLIP_PIU_BEAT_FINAL"], 0.9, "sem hit"),
 "soco_baixo_prep": (["CLIP_PIU_SOCO_BAIXO"], 0.15, "sem hit"),
 "soco_baixo_volta": (["CLIP_PIU_SOCO_BAIXO"], 0.9, "sem hit"),
 "chute_rodado_prep": (["CLIP_PIU_CHUTE_RODADO","CLIP_PIU_RODADO_FORTE"], 0.15, "sem hit"),
 "chute_rodado_volta": (["CLIP_PIU_CHUTE_RODADO","CLIP_PIU_RODADO_FORTE"], 0.9, "sem hit"),
 "rasteira_prep": (["CLIP_PIU_RASTEIRA"], 0.15, "sem hit"),
 "rasteira_volta": (["CLIP_PIU_RASTEIRA"], 0.9, "sem hit"),
 "rodado_curto_prep": (["CLIP_PIU_RODADO_CURTO"], 0.15, "sem hit"),
 "rodado_curto_volta": (["CLIP_PIU_RODADO_CURTO"], 0.9, "sem hit"),
 "agarrao_prep": (["CLIP_PIU_RODADO_ESFORCADO"], 0.15, "sem hit; agarrao vizinho rodado declarado"),
 "agarrao_volta": (["CLIP_PIU_RODADO_ESFORCADO"], 0.9, "sem hit; agarrao vizinho rodado declarado"),
 "especial_prep": (["CLIP_PIU_ESFORCO"], 0.15, "sem hit"),
 "especial_volta": (["CLIP_PIU_ESFORCO"], 0.9, "sem hit"),
 "beat_final_prep": (["CLIP_PIU_BEAT_FINAL"], 0.15, "sem hit"),
 "beat_final_volta": (["CLIP_PIU_BEAT_FINAL"], 0.9, "sem hit"),
 "max_prep": (["CLIP_MAX_PIU"], 0.15, "sem hit"),
 "max_volta": (["CLIP_MAX_PIU"], 0.9, "sem hit"),
 "empurrao_prep": (["CLIP_PIU_EMPURRAO_CD","CLIP_PIU_RODADO_ESFORCADO"], 0.15, "sem hit"),
 "empurrao_volta": (["CLIP_PIU_EMPURRAO_CD","CLIP_PIU_RODADO_ESFORCADO"], 0.9, "sem hit; volta le empurrao ativo"),
 "aereo_prep": (["CLIP_PIU_SOCO_AEREO","CLIP_PIU_CHUTE_AEREO"], 0.15, "sem hit"),
 "aereo_volta": (["CLIP_PIU_CHUTE_AEREO","CLIP_PULAR_PIU"], 0.9, "sem hit"),
 "recuo_prep": (["CLIP_PIU_RECUO_TROPECANDO"], 0.15, "sem hit"),
 "recuo_volta": (["CLIP_PIU_RECUO_TROPECANDO"], 0.9, "sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO14_PIU_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"p14_{pose}"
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
    linhas = "\n".join(f'        "p14_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.430.0 triplo14 Piu: canvas 520 pes na base\n"
           "    private fun fatorPoseP1420261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseA1420261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseA1420261228(pose) ?:\n        fatorPoseP1420261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"p14_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO14_ALEX = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.430.0 triplo14 Piu (so piu; Sombra copia le a pasta piu)\n"
                    f"    private val POSES_PRELOAD_TRIPLO14_PIU = listOf({lista})\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO13_PIU +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO14_PIU +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.429.0" /* TRIPLO14_ALEX_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.430.0" /* TRIPLO14_PIU_2026_12_28: '
            '24 poses novas p14_* do Piu preparacao/volta dos golpes (folhas chroma magenta da opcao C cordao reto + contato triplo13, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, bone azul-branco pra tras camiseta/jeans azuis cordao dourado reto centrado magro sem pato/microfone/notas) canvas 520, '
            'cada uma substituindo slot blend p_b_* sem hit do clip do golpe, ticks/caixas intactos (blend 234->210/942, Piu 312->336 poses novas); '
            'fatorPoseP1420261228 1.1818f, preload so piu, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, cordao com medalhao nem sempre reto, empurrao_volta le empurrao ativo, voltas le guarda, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.429.0 /* TRIPLO14_ALEX_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 492" in g and 'versionName = "0.429.0"' in g
    GRADLE.write_text(g.replace("versionCode = 492","versionCode = 493").replace('versionName = "0.429.0"','versionName = "0.430.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.430.0/493 trocas",len(trocas))
if __name__ == "__main__": main()
