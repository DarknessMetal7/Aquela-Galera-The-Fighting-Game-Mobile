#!/usr/bin/env python3
"""Remapeia clips: 24 a12_* Alex substituem slot blend a_b_* sem hit
do clip do golpe, ticks/caixas intactos. Blend 337->313/942.
Versao 0.406.0/469 -> 0.407.0/470. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "soco_prep": (["CLIP_ALEX_SOCO_PRECISO"], 0.15, "preparacao ativa sem hit"),
 "soco_volta": (["CLIP_ALEX_SOCO_PRECISO"], 0.9, "volta le guarda ativa sem hit"),
 "soco_baixo_prep": (["CLIP_ALEX_SOCO_BAIXO"], 0.15, "preparacao ativa sem hit"),
 "soco_baixo_volta": (["CLIP_ALEX_SOCO_BAIXO"], 0.9, "volta le guarda ativa sem hit"),
 "chute_baixo_prep": (["CLIP_ALEX_CHUTE_BAIXO"], 0.15, "preparacao ativa sem hit"),
 "chute_baixo_volta": (["CLIP_ALEX_CHUTE_BAIXO"], 0.9, "volta le guarda ativa sem hit"),
 "rasteira_prep": (["CLIP_ALEX_RASTEIRA"], 0.15, "preparacao ativa sem hit"),
 "rasteira_volta": (["CLIP_ALEX_RASTEIRA"], 0.9, "volta le guarda ativa sem hit"),
 "corte_prep": (["CLIP_ALEX_CORTE_COSTAS"], 0.15, "preparacao ativa sem hit"),
 "corte_volta": (["CLIP_ALEX_CORTE_COSTAS"], 0.9, "volta le guarda ativa sem hit"),
 "agarrao_prep": (["CLIP_ALEX_EMPURRAO_CD"], 0.15, "preparacao agarrao vizinho declarado ativa sem hit"),
 "agarrao_volta": (["CLIP_ALEX_EMPURRAO_CD"], 0.9, "volta le guarda ativa sem hit"),
 "avanco_prep": (["CLIP_ALEX_AVANCO_RAPIDO"], 0.15, "preparacao ativa sem hit"),
 "avanco_volta": (["CLIP_ALEX_AVANCO_RAPIDO"], 0.9, "volta le guarda ativa sem hit"),
 "especial_prep": (["CLIP_ALEX_SUMICO_COSTAS"], 0.15, "preparacao ativa sem hit"),
 "especial_volta": (["CLIP_ALEX_SUMICO_COSTAS"], 0.9, "volta le guarda ativa sem hit"),
 "max_prep": (["CLIP_MAX_ALEX"], 0.15, "preparacao ativa sem hit"),
 "max_volta": (["CLIP_MAX_ALEX"], 0.9, "volta le guarda ativa sem hit"),
 "empurrao_prep": (["CLIP_ALEX_EMPURRAO_CD"], 0.15, "preparacao ativa sem hit"),
 "empurrao_volta": (["CLIP_ALEX_EMPURRAO_CD"], 0.9, "volta le guarda ativa sem hit"),
 "aereo_prep": (["CLIP_ALEX_CHUTE_AEREO"], 0.15, "preparacao ativa sem hit"),
 "aereo_volta": (["CLIP_ALEX_CHUTE_AEREO"], 0.9, "volta le guarda ativa sem hit"),
 "recuo_prep": (["CLIP_ALEX_SUMICO_CURTO"], 0.15, "preparacao ativa sem hit"),
 "recuo_volta": (["CLIP_ALEX_SUMICO_CURTO"], 0.9, "volta le guarda ativa sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO12_ALEX_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"a12_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("a_b_") or "hit" in params: continue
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
    linhas = "\n".join(f'        "a12_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.407.0 triplo12 Alex: canvas 520 pes na base\n"
           "    private fun fatorPoseA1220261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseN1220261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseN1220261228(pose) ?:\n        fatorPoseA1220261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"a12_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO12_NUSCAS = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.407.0 triplo12 Alex (so alex; Sombra copia le a pasta alex)\n"
                    f"    private val POSES_PRELOAD_TRIPLO12_ALEX = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO11_ALEX +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO12_ALEX +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.406.0" /* TRIPLO12_NUSCAS_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.407.0" /* TRIPLO12_ALEX_2026_12_28: '
            '24 poses novas a12_* do Alex preparacao/volta dos golpes registrados (folhas chroma magenta da opcao D, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend a_b_* sem hit do clip do golpe/vizinho declarado, ticks/caixas '
            'intactos (blend 337->313/942, Alex 264->288 poses novas); '
            'fatorPoseA1220261228 1.1818f, preload so alex, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, empurrao_volta/aereo_volta le ativo, recuo_prep/rodado_prep de costas, especial/max aura grande, voltas le guarda, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.406.0 /* TRIPLO12_NUSCAS_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 469" in g and 'versionName = "0.406.0"' in g
    GRADLE.write_text(g.replace("versionCode = 469","versionCode = 470").replace('versionName = "0.406.0"','versionName = "0.407.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.407.0/470 trocas",len(trocas))
if __name__ == "__main__": main()
