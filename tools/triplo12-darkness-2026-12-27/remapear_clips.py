#!/usr/bin/env python3
"""Remapeia clips: 24 dk12_* Darkness substituem slot blend w_b_* sem hit
do clip do golpe, ticks/caixas intactos. Blend 321->297/976.
Versao 0.403.0/466 -> 0.404.0/467. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "cruzada_prep_garras": (["CLIP_GARRA_CRUZADA"], 0.15, "preparacao ativa sem hit"),
 "cruzada_volta_garras": (["CLIP_GARRA_CRUZADA"], 0.9, "volta ativa sem hit"),
 "baixa_prep_garras": (["CLIP_GARRA_BAIXA"], 0.15, "preparacao ativa sem hit"),
 "baixa_volta_garras": (["CLIP_GARRA_BAIXA"], 0.9, "volta ativa sem hit"),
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
 "largo_prep_garras": (["CLIP_GARRA_LARGO"], 0.15, "preparacao ativa sem hit"),
 "largo_volta_garras": (["CLIP_GARRA_LARGO"], 0.9, "volta ativa sem hit"),
 "especial_prep_garras": (["CLIP_GARRA_ESPECIAL_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "especial_volta_garras": (["CLIP_GARRA_ESPECIAL_DARKNESS"], 0.9, "volta ativa sem hit"),
 "recuo_prep_garras": (["CLIP_GARRA_RECUO"], 0.15, "preparacao ativa sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO12_DARKNESS_2026_12_27" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"dk12_{pose}"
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
    linhas = "\n".join(f'        "dk12_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.404.0 triplo12 Darkness: canvas 520 pes na base\n"
           "    private fun fatorPoseDk1220261227(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPosePv1120261227(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPosePv1120261227(pose) ?:\n        fatorPoseDk1220261227(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"dk12_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO11_PV = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.404.0 triplo12 Darkness (so guigo; Sombra copia le a pasta guigo)\n"
                    f"    private val POSES_PRELOAD_TRIPLO12 = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO11 +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO12 +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.403.0" /* TRIPLO11_PV_2026_12_27'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.404.0" /* TRIPLO12_DARKNESS_2026_12_27: '
            '24 poses novas dk12_* do Darkness preparacao/volta dos golpes registrados (folhas chroma verde da opcao D + contato triplo11, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend w_b_* sem hit do clip do golpe, ticks/caixas '
            'intactos (blend 321->297/976, Darkness 312->336 poses novas); '
            'fatorPoseDk1220261227 1.1818f, preload so guigo, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, voltas le guarda, teleporte/especial aura roxa grande, descendente horizontal, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.403.0 /* TRIPLO11_PV_2026_12_27')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 466" in g and 'versionName = "0.403.0"' in g
    GRADLE.write_text(g.replace("versionCode = 466","versionCode = 467").replace('versionName = "0.403.0"','versionName = "0.404.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.404.0/467 trocas",len(trocas))
if __name__ == "__main__": main()
