#!/usr/bin/env python3
"""Remapeia clips: 24 pv19_* PV substituem slot blend pv2_b_* sem hit
do clip proprio/vizinho declarado, ticks/caixas intactos. Blend 102->78/942.
Versao 0.490.0/code553 -> 0.491.0/code554. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
VIZ = ["CLIP_TONTO_PV","CLIP_CAIR_PV","CLIP_ANDAR_TRAS_PV",
 "CLIP_VITORIA_PV","CLIP_ESQUIVA_PV","CLIP_LEVANTAR_PV",
 "CLIP_ENTRADA_PV","CLIP_TAUNT_PV","CLIP_ROLAMENTO_PV",
 "CLIP_REC_AEREA_PV","CLIP_POUSO_ANDAR_PV","CLIP_DERROTA_PV",
 "CLIP_AGACHAR_PV","CLIP_APANHAR_PV"]
PROPRIO = {
 "tonto": ["CLIP_TONTO_PV","CLIP_APANHAR_PV"],
 "impacto_guarda": ["CLIP_IMPACTO_GUARDA_PV","CLIP_BLOQUEAR_PV"],
 "impacto_guarda_agachado": ["CLIP_IMPACTO_GUARDA_AGACHADO_PV","CLIP_BLOQUEAR_AGACHADO_PV"],
 "cair": ["CLIP_CAIR_PV"],
 "sumico": ["CLIP_VIRAR_PV","CLIP_VIRAR_AGACHADO_PV","CLIP_VIRAR_DEFESA_PV","CLIP_VIRAR_CORRIDA_PV"],
 "vitoria": ["CLIP_VITORIA_PV","CLIP_ENTRADA_PV"],
 "recuo": ["CLIP_RECUO_PV","CLIP_DASH_TRAS_PV","CLIP_ANDAR_TRAS_PV"],
 "apanhar_aereo": ["CLIP_APANHAR_AEREO_PV","CLIP_REC_AEREA_PV"],
 "andar_tras": ["CLIP_ANDAR_TRAS_PV","CLIP_ANDAR_FIM_PV"],
 "pouso_andar": ["CLIP_POUSO_ANDAR_PV","CLIP_ANDAR_PV","CLIP_ANDAR_FIM_PV"],
 "rolamento": ["CLIP_ROLAMENTO_PV","CLIP_ESQUIVA_PV"],
 "esquiva": ["CLIP_ESQUIVA_PV","CLIP_ROLAMENTO_PV"],
}
MAPA = {}
for base, clips in PROPRIO.items():
    for suf, frac in (("prep",0.15),("volta",0.9)):
        cand = clips + [c for c in VIZ if c not in clips]
        MAPA[f"{base}_{suf}"] = (cand, frac,
          "preparacao/volta ativa sem hit; vizinho declarado onde o clip proprio esgotou")
def main():
    kt = KT.read_text()
    if "TRIPLO19_PV_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"pv19_{pose}"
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
    linhas = "\n".join(f'        "pv19_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.491.0 triplo19 PV: canvas 520 pes na base\n"
           "    private fun fatorPosePv1920261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseJ1920261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseJ1920261228(pose) ?:\n        fatorPosePv1920261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"pv19_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO19_JAO = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.491.0 triplo19 PV (so pv; Sombra sem duplicar)\n"
                    f"    private val POSES_PRELOAD_TRIPLO19_PV = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO18_PV\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO18_PV +\n                        POSES_PRELOAD_TRIPLO19_PV\n", 1)
    velho = 'private val VERSAO_JOGO = "0.490.0" /* TRIPLO19_JAO_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.491.0" /* TRIPLO19_PV_2026_12_28: '
            '24 poses novas pv19_* do PV Pvoi preparacao/volta de tonto/impacto_guarda/impacto_guarda_agachado/cair/sumico/vitoria/recuo/apanhar_aereo/andar_tras/pouso_andar/rolamento/esquiva (folhas chroma magenta da direcao aprovada 2026-12-24 + contato triplo18, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, magro nao musculoso bracos finos degrade bigode fino cavanhaque curto tatuagens corrente dourada camiseta bege calca verde escura botas pretas) canvas 520, '
            'cada uma substituindo slot blend pv2_b_* sem hit do clip proprio/vizinho declarado, ticks/caixas '
            'intactos (blend 102->78/942, PV 432->456 poses novas); '
            'fatorPosePv1920261228 1.1818f, preload so pv, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, vitoria sorriso, cair horizontal, sumico de costas, voltas le guarda, rolamento sem bola, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.490.0 /* TRIPLO19_JAO_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 553" in g and 'versionName = "0.490.0"' in g
    GRADLE.write_text(g.replace("versionCode = 553","versionCode = 554").replace('versionName = "0.490.0"','versionName = "0.491.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i)
    print("versao 0.491.0/554 trocas",len(trocas), "blend", kt.count('QuadroAnim("pv2_b_'))
if __name__ == "__main__": main()
