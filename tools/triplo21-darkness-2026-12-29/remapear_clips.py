#!/usr/bin/env python3
"""Remapeia clips: 24 dk21_* Darkness substituem slot blend w_b_* sem hit
do clip do golpe, ticks/caixas intactos. Blend 105->81/976.
Versao 0.502.0/code565 -> 0.503.0/code566. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "taunt_prep_garras": (["CLIP_TAUNT_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "taunt_volta_garras": (["CLIP_TAUNT_DARKNESS"], 0.9, "volta ativa sem hit"),
 "vitoria_prep_garras": (["CLIP_VITORIA_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "vitoria_volta_garras": (["CLIP_VITORIA_DARKNESS"], 0.9, "volta ativa sem hit"),
 "apanhar_aereo_prep_garras": (["CLIP_APANHAR_AEREO_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "apanhar_aereo_volta_garras": (["CLIP_APANHAR_AEREO_DARKNESS"], 0.9, "volta ativa sem hit"),
 "tonto_prep_garras": (["CLIP_TONTO_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "tonto_volta_garras": (["CLIP_TONTO_DARKNESS"], 0.9, "volta ativa sem hit"),
 "cair_prep_garras": (["CLIP_CAIR_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "cair_volta_garras": (["CLIP_CAIR_DARKNESS"], 0.9, "volta ativa sem hit"),
 "rolamento_prep_garras": (["CLIP_ROLAMENTO_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "rolamento_volta_garras": (["CLIP_ROLAMENTO_DARKNESS"], 0.9, "volta ativa sem hit"),
 "esquiva_prep_garras": (["CLIP_ESQUIVA_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "esquiva_volta_garras": (["CLIP_ESQUIVA_DARKNESS"], 0.9, "volta ativa sem hit"),
 "andar_tras_prep_garras": (["CLIP_ANDAR_TRAS_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "andar_tras_volta_garras": (["CLIP_ANDAR_TRAS_DARKNESS"], 0.9, "volta ativa sem hit"),
 "impacto_guarda_prep_garras": (["CLIP_IMPACTO_GUARDA_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "impacto_guarda_volta_garras": (["CLIP_IMPACTO_GUARDA_DARKNESS"], 0.9, "volta ativa sem hit"),
 "impacto_guarda_agachado_prep_garras": (["CLIP_IMPACTO_GUARDA_AGACHADO_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "impacto_guarda_agachado_volta_garras": (["CLIP_IMPACTO_GUARDA_AGACHADO_DARKNESS"], 0.9, "volta ativa sem hit"),
 "derrota_prep_garras": (["CLIP_DERROTA_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "derrota_volta_garras": (["CLIP_DERROTA_DARKNESS"], 0.9, "volta ativa sem hit"),
 "sair_guarda_prep_garras": (["CLIP_SAIR_GUARDA_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "sair_guarda_volta_garras": (["CLIP_SAIR_GUARDA_DARKNESS"], 0.9, "volta ativa sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO21_DARKNESS_2026_12_29" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"dk21_{pose}"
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
    linhas = "\n".join(f'        "dk21_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.503.0 triplo21 Darkness: canvas 520 pes na base\n"
           "    private fun fatorPoseDk2120261229(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPosePv2020261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPosePv2020261228(pose) ?:\n        fatorPoseDk2120261229(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"dk21_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO20_PV = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.503.0 triplo21 Darkness (so guigo; Sombra copia le a pasta guigo)\n"
                    f"    private val POSES_PRELOAD_TRIPLO21 = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO20 +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO21 +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.502.0" /* TRIPLO20_PV_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.503.0" /* TRIPLO21_DARKNESS_2026_12_29: '
            '24 poses novas dk21_* do Darkness preparacao/volta de taunt/vitoria/apanhar_aereo/tonto/cair/rolamento/esquiva/andar_tras/impacto_guarda/impacto_guarda_agachado/derrota/sair_guarda (folhas chroma verde da opcao D + contato triplo20, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, magrinho cabelao roxo maos sempre em garra) canvas 520, '
            'cada uma substituindo slot blend w_b_* sem hit do clip proprio, ticks/caixas '
            'intactos (blend 105->81/976, Darkness 528->552 poses novas); '
            'fatorPoseDk2120261229 1.1818f, preload so guigo, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, casaco grande, voltas le guarda/idle, cair horizontal, derrota ajoelhado, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.502.0 /* TRIPLO20_PV_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 565" in g and 'versionName = "0.502.0"' in g
    GRADLE.write_text(g.replace("versionCode = 565","versionCode = 566").replace('versionName = "0.502.0"','versionName = "0.503.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.503.0/566 trocas",len(trocas))
if __name__ == "__main__": main()
