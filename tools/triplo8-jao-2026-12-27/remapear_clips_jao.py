#!/usr/bin/env python3
"""Remapeia clips: 24 j8_* Jao substituem slot blend j2_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 338->314/918.
Versao 0.344.0/407 -> 0.345.0/408. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "esquiva_saida": (["CLIP_ESQUIVA_JAO"], .8, "saida"),
 "tonto_giro": (["CLIP_TONTO_JAO"], .5, "giro"),
 "cair_rolando": (["CLIP_CAIR_JAO"], .5, "rolando"),
 "rolamento_saida": (["CLIP_ROLAMENTO_JAO"], .8, "saida"),
 "andar_tras": (["CLIP_ANDAR_TRAS_JAO"], .5, ""),
 "taunt_saida": (["CLIP_TAUNT_JAO"], .8, "aponta dedo"),
 "entrada_saida": (["CLIP_ENTRADA_JAO"], .8, "saida"),
 "max_saida": (["CLIP_MAX_JAO"], .8, "chamas roxas pes"),
 "vitoria_saida": (["CLIP_VITORIA_JAO"], .8, "saida"),
 "rasteira_saida": (["CLIP_RASTEIRA_JAO"], .8, "saida"),
 "soco_saida": (["CLIP_SOCO_JAO"], .8, "saida"),
 "chute_saida": (["CLIP_CHUTE_JAO"], .8, "saida"),
 "empurrao_cd_saida": (["CLIP_EMPURRAO_CD_JAO"], .8, "palmas abertas"),
 "recuo_saida": (["CLIP_RECUO_JAO"], .8, "saida"),
 "forte_saida": (["CLIP_FORTE_JAO"], .8, "saida"),
 "levantar": (["CLIP_LEVANTAR_JAO"], .5, ""),
 "rec_aerea_saida": (["CLIP_REC_AEREA_JAO"], .8, "saida"),
 "derrota_chao": (["CLIP_DERROTA_JAO"], .8, "horizontal chao"),
 "soco_aereo_saida": (["CLIP_SOCO_AEREO_JAO"], .8, "saida"),
 "impacto_guarda": (["CLIP_IMPACTO_GUARDA_JAO"], .5, "bracos altos"),
 "bloquear": (["CLIP_BLOQUEAR_JAO"], .5, ""),
 "agachar": (["CLIP_AGACHAR_JAO"], .5, ""),
 "especial_prep": (["CLIP_ESPECIAL_JAO"], .35, "prep"),
 "super_prep": (["CLIP_SUPER_JAO"], .35, "chama roxa maos"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO8_JAO_2026_12_27" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"j8_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("j2_b_") or "hit" in params: continue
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
    linhas = "\n".join(f'        "j8_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.345.0 triplo8 Jao: canvas 520 pes na base\n"
           "    private fun fatorPoseJ8Jao20261227(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseGl8Gil20261227(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseGl8Gil20261227(pose) ?:\n        fatorPoseJ8Jao20261227(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"j8_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO7_JAO = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.345.0 triplo8 Jao (so joao; Sombra copia le a pasta joao)\n"
                    f"    private val POSES_PRELOAD_TRIPLO8_JAO = listOf({lista})\n\n"+ancora_pre, 1)
    # ramo preload alex
    ramo = "POSES_PRELOAD_TRIPLO7_JAO"
    # segunda ocorrencia e o uso no ramo
    idxs = [m.start() for m in re.finditer(ramo, kt)]
    assert len(idxs) >= 2, idxs
    pos = idxs[-1] + len(ramo)
    kt = kt[:pos] + " +\n                        POSES_PRELOAD_TRIPLO8_JAO" + kt[pos:]
    velho = 'private val VERSAO_JOGO = "0.344.0" /* TRIPLO8_GIL_2026_12_27'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.345.0" /* TRIPLO8_JAO_2026_12_27: '
            '24 poses novas j8_* do Jao Sequela (folhas chroma magenta da direcao aprovada 2026-12-24 '
            '+ contato triplo7, conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) '
            'canvas 520, cada uma substituindo slot blend j2_b_* sem hit do clip semantico, '
            'ticks/caixas intactos (blend 338->314/918, Jao 216->240 poses novas); '
            'fatorPoseJ8Jao20261227 1.1818f, preload so joao, Sombra sem duplicar; '
            'ressalvas bracos definidos, taunt aponta dedo, tonto maos na cabeca, cair/derrota horizontais, rolamento mao no chao, MAX chamas roxas nos pes, vitoria bracos baixos, empurrao palmas abertas, impacto bracos altos, especial/super chama roxa grande, '
            'Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.344.0 /* TRIPLO8_GIL_2026_12_27')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 407" in g and 'versionName = "0.344.0"' in g
    GRADLE.write_text(g.replace("versionCode = 407","versionCode = 408").replace('versionName = "0.344.0"','versionName = "0.345.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.345.0/408 trocas",len(trocas))
if __name__ == "__main__": main()
