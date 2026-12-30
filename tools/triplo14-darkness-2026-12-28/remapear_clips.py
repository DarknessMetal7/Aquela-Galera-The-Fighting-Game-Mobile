#!/usr/bin/env python3
"""Remapeia clips: 24 dk14_* Darkness substituem slot blend w_b_* sem hit
do clip do golpe, ticks/caixas intactos. Blend 273->249/976.
Versao 0.425.0/488 -> 0.426.0/489. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "cruzada_prep_garras": (["CLIP_GARRA_CRUZADA","CLIP_GARRA_REKKA1"], 0.15, "preparacao ativa sem hit"),
 "cruzada_volta_garras": (["CLIP_GARRA_CRUZADA","CLIP_GARRA_REKKA1"], 0.9, "volta ativa sem hit"),
 "baixa_prep_garras": (["CLIP_GARRA_BAIXA"], 0.15, "preparacao ativa sem hit"),
 "baixa_volta_garras": (["CLIP_GARRA_BAIXA","CLIP_GARRA_RASTEIRA"], 0.9, "volta ativa sem hit"),
 "gancho_prep_garras": (["CLIP_GARRA_GANCHO"], 0.15, "preparacao ativa sem hit"),
 "gancho_volta_garras": (["CLIP_GARRA_GANCHO"], 0.9, "volta ativa sem hit"),
 "rasteira_prep_garras": (["CLIP_GARRA_RASTEIRA"], 0.15, "preparacao ativa sem hit"),
 "rekka1_prep_garras": (["CLIP_GARRA_REKKA1"], 0.15, "preparacao ativa sem hit"),
 "rekka1_volta_garras": (["CLIP_GARRA_REKKA1"], 0.9, "volta ativa sem hit"),
 "rekka2_prep_garras": (["CLIP_GARRAS_REKKA2"], 0.15, "preparacao ativa sem hit"),
 "rekka2_volta_garras": (["CLIP_GARRAS_REKKA2"], 0.9, "volta ativa sem hit"),
 "rekka3_prep_garras": (["CLIP_GARRAS_REKKA3"], 0.15, "preparacao ativa sem hit"),
 "teleporte_prep_garras": (["CLIP_TELEPORTE_SOMBRIO"], 0.15, "preparacao ativa sem hit"),
 "teleporte_volta_garras": (["CLIP_TELEPORTE_SOMBRIO"], 0.9, "volta ativa sem hit"),
 "aerea_prep_garras": (["CLIP_GARRA_AEREA"], 0.2, "preparacao ativa sem hit"),
 "aerea_cruzada_prep_garras": (["CLIP_GARRA_AEREA_CRUZADA"], 0.2, "preparacao ativa sem hit"),
 "aerea_cruzada_volta_garras": (["CLIP_GARRA_AEREA_CRUZADA"], 0.85, "volta ativa sem hit"),
 "descendente_prep_garras": (["CLIP_GARRA_DESCENDENTE"], 0.2, "preparacao ativa sem hit"),
 "empurrao_prep_garras": (["CLIP_GARRA_EMPURRAO_CD"], 0.15, "preparacao ativa sem hit"),
 "largo_prep_garras": (["CLIP_GARRA_LARGO","CLIP_GARRA_GANCHO"], 0.15, "preparacao ativa sem hit"),
 "largo_volta_garras": (["CLIP_GARRA_LARGO","CLIP_GARRA_RECUO"], 0.9, "volta ativa sem hit"),
 "especial_prep_garras": (["CLIP_GARRA_ESPECIAL_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "especial_volta_garras": (["CLIP_GARRA_ESPECIAL_DARKNESS"], 0.9, "volta ativa sem hit"),
 "recuo_prep_garras": (["CLIP_GARRA_RECUO"], 0.15, "preparacao ativa sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO14_DARKNESS_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"dk14_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("w_b_") or "hit" in params: continue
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
    linhas = "\n".join(f'        "dk14_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.426.0 triplo14 Darkness: canvas 520 pes na base\n"
           "    private fun fatorPoseDk1420261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPosePv1320261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPosePv1320261228(pose) ?:\n        fatorPoseDk1420261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"dk14_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO13_PV = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.426.0 triplo14 Darkness (so guigo; Sombra copia le a pasta guigo)\n"
                    f"    private val POSES_PRELOAD_TRIPLO14 = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO13_PV\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo[:-1] + " +\n                        POSES_PRELOAD_TRIPLO14\n", 1)
    velho = 'private val VERSAO_JOGO = "0.425.0" /* TRIPLO13_PV_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.426.0" /* TRIPLO14_DARKNESS_2026_12_28: '
            '24 poses novas dk14_* do Darkness preparacao/volta dos golpes registrados (folhas chroma verde da opcao D + opcao D, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend w_b_* sem hit do clip do golpe, ticks/caixas '
            'intactos (blend 273->249/976, Darkness 360->384 poses novas); '
            'fatorPoseDk1420261228 1.1818f, preload so guigo, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, voltas le guarda, bracos definidos, voltas le guarda/ativa, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.425.0 /* TRIPLO13_PV_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 488" in g and 'versionName = "0.425.0"' in g
    GRADLE.write_text(g.replace("versionCode = 488","versionCode = 489").replace('versionName = "0.425.0"','versionName = "0.426.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.426.0/489 trocas",len(trocas))
if __name__ == "__main__": main()
