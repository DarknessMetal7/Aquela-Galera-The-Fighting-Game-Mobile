#!/usr/bin/env python3
"""Remapeia clips: 24 rf19_* Rafael substituem slot blend r2_b_* sem hit
do clip proprio/vizinho declarado, ticks/caixas intactos. Blend 138->114/942.
Versao 0.487.0/code550 -> 0.488.0/code551. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
VIZ = ["CLIP_TONTO_RAFAEL","CLIP_CAIR_RAFAEL","CLIP_ANDAR_TRAS_RAFAEL",
 "CLIP_VITORIA_RAFAEL","CLIP_ESQUIVA_RAFAEL","CLIP_LEVANTAR_RAFAEL",
 "CLIP_ENTRADA_RAFAEL","CLIP_TAUNT_RAFAEL","CLIP_ROLAMENTO_RAFAEL",
 "CLIP_REC_AEREA_RAFAEL","CLIP_POUSO_ANDAR_RAFAEL","CLIP_DERROTA_RAFAEL",
 "CLIP_AGACHAR_RAFAEL","CLIP_APANHAR_RAFAEL"]
PROPRIO = {
 "tonto": ["CLIP_TONTO_RAFAEL","CLIP_APANHAR_RAFAEL"],
 "impacto_guarda": ["CLIP_IMPACTO_GUARDA_RAFAEL","CLIP_BLOQUEAR_RAFAEL"],
 "impacto_guarda_agachado": ["CLIP_IMPACTO_GUARDA_AGACHADO_RAFAEL","CLIP_BLOQUEAR_AGACHADO_RAFAEL"],
 "cair": ["CLIP_CAIR_RAFAEL"],
 "sumico": ["CLIP_VIRAR_RAFAEL","CLIP_VIRAR_AGACHADO_RAFAEL","CLIP_VIRAR_DEFESA_RAFAEL","CLIP_VIRAR_CORRIDA_RAFAEL"],
 "vitoria": ["CLIP_VITORIA_RAFAEL","CLIP_ENTRADA_RAFAEL"],
 "recuo": ["CLIP_RECUO_RAFAEL","CLIP_DASH_TRAS_RAFAEL","CLIP_ANDAR_TRAS_RAFAEL"],
 "apanhar_aereo": ["CLIP_APANHAR_AEREO_RAFAEL","CLIP_REC_AEREA_RAFAEL"],
 "andar_tras": ["CLIP_ANDAR_TRAS_RAFAEL","CLIP_ANDAR_FIM_RAFAEL"],
 "pouso_andar": ["CLIP_POUSO_ANDAR_RAFAEL","CLIP_ANDAR_RAFAEL","CLIP_ANDAR_FIM_RAFAEL"],
 "rolamento": ["CLIP_ROLAMENTO_RAFAEL","CLIP_ESQUIVA_RAFAEL"],
 "esquiva": ["CLIP_ESQUIVA_RAFAEL","CLIP_ROLAMENTO_RAFAEL"],
}
MAPA = {}
for base, clips in PROPRIO.items():
    for suf, frac in (("prep",0.15),("volta",0.9)):
        cand = clips + [c for c in VIZ if c not in clips]
        MAPA[f"{base}_{suf}"] = (cand, frac,
          "preparacao/volta ativa sem hit; vizinho declarado onde o clip proprio esgotou")
def main():
    kt = KT.read_text()
    if "TRIPLO19_RAFAEL_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"rf19_{pose}"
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
    linhas = "\n".join(f'        "rf19_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.488.0 triplo19 Rafael: canvas 520 pes na base\n"
           "    private fun fatorPoseRf1920261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseSo1920261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseSo1920261228(pose) ?:\n        fatorPoseRf1920261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"rf19_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO18_RAFAEL = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.488.0 triplo19 Rafael (so rafael; Sombra copia le a pasta rafael)\n"
                    f"    private val POSES_PRELOAD_TRIPLO19_RAFAEL = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO18_RAFAEL\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO18_RAFAEL +\n                        POSES_PRELOAD_TRIPLO19_RAFAEL\n", 1)
    velho = 'private val VERSAO_JOGO = "0.487.0" /* TRIPLO19_SOMBRA_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.488.0" /* TRIPLO19_RAFAEL_2026_12_28: '
            '24 poses novas rf19_* do Rafael Magrao preparacao/volta de tonto/impacto_guarda/impacto_guarda_agachado/cair/sumico/vitoria/recuo/apanhar_aereo/andar_tras/pouso_andar/rolamento/esquiva (folhas chroma magenta da direcao aprovada 2026-12-24 + contato triplo18, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, magrao bracos finos topo descolorido bigode fino faixa no queixo piercing faixa vermelha na cintura cambaleando) canvas 520, '
            'cada uma substituindo slot blend r2_b_* sem hit do clip proprio/vizinho declarado, ticks/caixas '
            'intactos (blend 138->114/942, Rafael 432->456 poses novas); '
            'fatorPoseRf1920261228 1.1818f, preload so rafael, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, vitoria sorriso largo, cair horizontal, voltas le guarda/cambaleio, rolamento sem bola, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.487.0 /* TRIPLO19_SOMBRA_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 550" in g and 'versionName = "0.487.0"' in g
    GRADLE.write_text(g.replace("versionCode = 550","versionCode = 551").replace('versionName = "0.487.0"','versionName = "0.488.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i)
    print("versao 0.488.0/551 trocas",len(trocas), "blend", kt.count('QuadroAnim("r2_b_'))
if __name__ == "__main__": main()
