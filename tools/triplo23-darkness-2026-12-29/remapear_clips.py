#!/usr/bin/env python3
"""Remapeia clips: 24 dk23_* Darkness substituem slot blend w_b_* sem hit
do clip do golpe, ticks/caixas intactos. Blend 57->33/976.
Versao 0.524.0/code587 -> 0.525.0/code588. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "rekka2_prep_garras": (["CLIP_GARRAS_REKKA2"], 0.15, "preparacao ativa sem hit"),
 "rekka2_volta_garras": (["CLIP_GARRAS_REKKA2"], 0.9, "volta ativa sem hit"),
 "rekka3_prep_garras": (["CLIP_GARRAS_REKKA3"], 0.15, "preparacao ativa sem hit"),
 "rekka3_volta_garras": (["CLIP_GARRAS_REKKA3"], 0.9, "volta ativa sem hit"),
 "garra_recuo_prep_garras": (["CLIP_GARRA_RECUO"], 0.15, "preparacao ativa sem hit"),
 "garra_recuo_volta_garras": (["CLIP_GARRA_RECUO"], 0.9, "volta ativa sem hit"),
 "garra_aerea_cruzada_prep_garras": (["CLIP_GARRA_AEREA_CRUZADA"], 0.15, "preparacao ativa sem hit"),
 "garra_aerea_cruzada_volta_garras": (["CLIP_GARRA_AEREA_CRUZADA"], 0.9, "volta ativa sem hit"),
 "garra_empurrao_cd_prep_garras": (["CLIP_GARRA_EMPURRAO_CD"], 0.15, "preparacao ativa sem hit"),
 "garra_empurrao_cd_volta_garras": (["CLIP_GARRA_EMPURRAO_CD"], 0.9, "volta ativa sem hit"),
 "bloquear_agachado_prep_garras": (["CLIP_BLOQUEAR_AGACHADO_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "bloquear_agachado_volta_garras": (["CLIP_BLOQUEAR_AGACHADO_DARKNESS"], 0.9, "volta ativa sem hit"),
 "levantar_prep_garras": (["CLIP_LEVANTAR_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "levantar_volta_garras": (["CLIP_LEVANTAR_DARKNESS"], 0.9, "volta ativa sem hit"),
 "rec_aerea_prep_garras": (["CLIP_REC_AEREA_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "rec_aerea_volta_garras": (["CLIP_REC_AEREA_DARKNESS"], 0.9, "volta ativa sem hit"),
 "descer_defesa_prep_garras": (["CLIP_DESCER_DEFESA_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "descer_defesa_volta_garras": (["CLIP_DESCER_DEFESA_DARKNESS"], 0.9, "volta ativa sem hit"),
 "subir_defesa_prep_garras": (["CLIP_SUBIR_DEFESA_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "subir_defesa_volta_garras": (["CLIP_SUBIR_DEFESA_DARKNESS"], 0.9, "volta ativa sem hit"),
 "entrar_guarda_agachado_prep_garras": (["CLIP_ENTRAR_GUARDA_AGACHADO_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "entrar_guarda_agachado_volta_garras": (["CLIP_ENTRAR_GUARDA_AGACHADO_DARKNESS"], 0.9, "volta ativa sem hit"),
 "sair_guarda_agachado_prep_garras": (["CLIP_SAIR_GUARDA_AGACHADO_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "sair_guarda_agachado_volta_garras": (["CLIP_SAIR_GUARDA_AGACHADO_DARKNESS"], 0.9, "volta ativa sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO23_DARKNESS_2026_12_29" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"dk23_{pose}"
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
    linhas = "\n".join(f'        "dk23_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.525.0 triplo23 Darkness: canvas 520 pes na base\n"
           "    private fun fatorPoseDk2320261229(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPosePv2220261229(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPosePv2220261229(pose) ?:\n        fatorPoseDk2320261229(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"dk23_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO22_PV = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.525.0 triplo23 Darkness (so guigo; Sombra copia le a pasta guigo)\n"
                    f"    private val POSES_PRELOAD_TRIPLO23 = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO22_PV\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO22_PV +\n                        POSES_PRELOAD_TRIPLO23\n", 1)
    velho = 'private val VERSAO_JOGO = "0.524.0" /* TRIPLO22_PV_2026_12_29'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.525.0" /* TRIPLO23_DARKNESS_2026_12_29: '
            '24 poses novas dk23_* do Darkness preparacao/volta de rekka2/rekka3/garra_recuo/garra_aerea_cruzada/garra_empurrao_cd/bloquear_agachado/levantar/rec_aerea/descer_defesa/subir_defesa/entrar_guarda_agachado/sair_guarda_agachado (folhas chroma verde da opcao D + contato triplo22, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, magrinho cabelao roxo maos sempre em garra) canvas 520, '
            'cada uma substituindo slot blend w_b_* sem hit do clip proprio, ticks/caixas '
            'intactos (blend 57->33/976, Darkness 576->600 poses novas); '
            'fatorPoseDk2320261229 1.1818f, preload so guigo, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, casaco grande, empurrao prep le ativo, recuo prep garras altas, rec aerea prep casaco asa, voltas le guarda, agachados semelhantes, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.524.0 /* TRIPLO22_PV_2026_12_29')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 587" in g and 'versionName = "0.524.0"' in g
    GRADLE.write_text(g.replace("versionCode = 587","versionCode = 588").replace('versionName = "0.524.0"','versionName = "0.525.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.525.0/588 trocas",len(trocas))
if __name__ == "__main__": main()
