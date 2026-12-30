#!/usr/bin/env python3
"""Remapeia clips: 24 rf21_* Rafael substituem slot blend r2_b_* sem hit
do clip proprio/vizinho declarado, ticks/caixas intactos. Blend 90->66/942.
Versao 0.509.0/code572 -> 0.510.0/code573. Idempotente pelo marcador."""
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
 "taunt": ["CLIP_TAUNT_RAFAEL"],
 "vitoria": ["CLIP_VITORIA_RAFAEL"],
 "apanhar_aereo": ["CLIP_APANHAR_AEREO_RAFAEL","CLIP_REC_AEREA_RAFAEL"],
 "tonto": ["CLIP_TONTO_RAFAEL"],
 "cair": ["CLIP_CAIR_RAFAEL"],
 "rolamento": ["CLIP_ROLAMENTO_RAFAEL"],
 "esquiva": ["CLIP_ESQUIVA_RAFAEL"],
 "andar_tras": ["CLIP_ANDAR_TRAS_RAFAEL"],
 "impacto_guarda": ["CLIP_IMPACTO_GUARDA_RAFAEL","CLIP_BLOQUEAR_RAFAEL"],
 "impacto_guarda_agachado": ["CLIP_IMPACTO_GUARDA_AGACHADO_RAFAEL","CLIP_BLOQUEAR_AGACHADO_RAFAEL"],
 "derrota": ["CLIP_DERROTA_RAFAEL"],
 "sair_guarda": ["CLIP_SAIR_GUARDA_RAFAEL","CLIP_SAIR_GUARDA_PASSO_RAFAEL"],
}
MAPA = {}
for base, clips in PROPRIO.items():
    for suf, frac in (("prep",0.15),("volta",0.9)):
        cand = clips + [c for c in VIZ if c not in clips]
        MAPA[f"{base}_{suf}"] = (cand, frac,
          "preparacao/volta ativa sem hit; vizinho declarado onde o clip proprio esgotou")
def main():
    kt = KT.read_text()
    if "TRIPLO21_RAFAEL_2026_12_29" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"rf21_{pose}"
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
    linhas = "\n".join(f'        "rf21_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.510.0 triplo21 Rafael: canvas 520 pes na base\n"
           "    private fun fatorPoseRf2120261229(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseSo2120261229(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseSo2120261229(pose) ?:\n        fatorPoseRf2120261229(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"rf21_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO20_RAFAEL = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.510.0 triplo21 Rafael (so rafael; Sombra copia le a pasta rafael)\n"
                    f"    private val POSES_PRELOAD_TRIPLO21_RAFAEL = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO20_RAFAEL\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO20_RAFAEL +\n                        POSES_PRELOAD_TRIPLO21_RAFAEL\n", 1)
    velho = 'private val VERSAO_JOGO = "0.509.0" /* TRIPLO21_SOMBRA_2026_12_29'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.510.0" /* TRIPLO21_RAFAEL_2026_12_29: '
            '24 poses novas rf21_* do Rafael Magrao preparacao/volta de taunt/vitoria/apanhar_aereo/tonto/cair/rolamento/esquiva/andar_tras/impacto_guarda/impacto_guarda_agachado/derrota/sair_guarda (folhas chroma magenta da direcao aprovada 2026-12-24 + contato triplo20, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, magrao bracos finos topo descolorido bigode fino faixa no queixo piercing faixa vermelha na cintura cambaleando) canvas 520, '
            'cada uma substituindo slot blend r2_b_* sem hit do clip proprio/vizinho declarado, ticks/caixas '
            'intactos (blend 90->66/942, Rafael 480->504 poses novas); '
            'fatorPoseRf2120261229 1.1818f, preload so rafael, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, voltas le guarda/cambaleio, cair horizontal, rolamento sem bola, derrota ajoelhado, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.509.0 /* TRIPLO21_SOMBRA_2026_12_29')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 572" in g and 'versionName = "0.509.0"' in g
    GRADLE.write_text(g.replace("versionCode = 572","versionCode = 573").replace('versionName = "0.509.0"','versionName = "0.510.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i)
    print("versao 0.510.0/573 trocas",len(trocas), "blend", kt.count('QuadroAnim("r2_b_'))
if __name__ == "__main__": main()
