#!/usr/bin/env python3
"""Remapeia clips: 24 rf8_* Rafael substituem slot blend r2_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 366->342/918.
Versao 0.342.0/405 -> 0.343.0/406. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "esquiva_cambaleio_saida": (["CLIP_ESQUIVA_RAFAEL"], .8, "saida"),
 "tonto_giro_cambaleio": (["CLIP_TONTO_RAFAEL"], .5, "giro"),
 "cair_rolando_cambaleio": (["CLIP_CAIR_RAFAEL"], .5, "rolando"),
 "rolamento_saida_cambaleio": (["CLIP_ROLAMENTO_RAFAEL"], .8, "saida"),
 "andar_tras_cambaleio": (["CLIP_ANDAR_TRAS_RAFAEL"], .5, ""),
 "taunt_cambaleio_saida": (["CLIP_TAUNT_RAFAEL"], .8, "aponta dedo"),
 "entrada_cambaleio_saida": (["CLIP_ENTRADA_RAFAEL"], .8, "saida"),
 "max_cambaleio_saida": (["CLIP_MAX_RAFAEL"], .8, "aura vermelha pes"),
 "vitoria_cambaleio_saida": (["CLIP_VITORIA_RAFAEL"], .8, "saida"),
 "rasteira_cambaleio_saida": (["CLIP_RASTEIRA_RAFAEL"], .8, "saida"),
 "soco_cambaleio_saida": (["CLIP_SOCO_RAFAEL"], .8, "saida"),
 "chute_cambaleio_saida": (["CLIP_CHUTE_RAFAEL"], .8, "saida"),
 "empurrao_cd_cambaleio_saida": (["CLIP_EMPURRAO_CD_RAFAEL"], .8, "palmas abertas"),
 "recuo_cambaleio_saida": (["CLIP_RECUO_RAFAEL"], .8, "saida"),
 "forte_cambaleio_saida": (["CLIP_FORTE_RAFAEL"], .8, "saida"),
 "levantar_cambaleio": (["CLIP_LEVANTAR_RAFAEL"], .5, ""),
 "rec_aerea_cambaleio_saida": (["CLIP_REC_AEREA_RAFAEL"], .8, "saida"),
 "derrota_chao_cambaleio": (["CLIP_DERROTA_RAFAEL"], .8, "horizontal chao"),
 "soco_aereo_cambaleio_saida": (["CLIP_SOCO_AEREO_RAFAEL"], .8, "saida"),
 "impacto_guarda_cambaleio": (["CLIP_IMPACTO_GUARDA_RAFAEL"], .5, "bracos altos"),
 "bloquear_cambaleio": (["CLIP_BLOQUEAR_RAFAEL"], .5, ""),
 "agachar_cambaleio": (["CLIP_AGACHAR_RAFAEL"], .5, ""),
 "especial_cambaleio_prep": (["CLIP_ESPECIAL_RAFAEL"], .35, "prep"),
 "super_cambaleio_prep": (["CLIP_SUPER_RAFAEL"], .35, "aura vermelha maos"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO8_RAFAEL_2026_12_27" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"rf8_{pose}"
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
    linhas = "\n".join(f'        "rf8_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.343.0 triplo8 Rafael: canvas 520 pes na base\n"
           "    private fun fatorPoseRf8Rafael20261227(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseSo8Sombra20261227(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseSo8Sombra20261227(pose) ?:\n        fatorPoseRf8Rafael20261227(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"rf8_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO7_RAFAEL = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.343.0 triplo8 Rafael (so rafael; Sombra copia le a pasta rafael)\n"
                    f"    private val POSES_PRELOAD_TRIPLO8_RAFAEL = listOf({lista})\n\n"+ancora_pre, 1)
    # ramo preload alex
    ramo = "POSES_PRELOAD_TRIPLO7_RAFAEL"
    # segunda ocorrencia e o uso no ramo
    idxs = [m.start() for m in re.finditer(ramo, kt)]
    assert len(idxs) >= 2, idxs
    pos = idxs[-1] + len(ramo)
    kt = kt[:pos] + " +\n                        POSES_PRELOAD_TRIPLO8_RAFAEL" + kt[pos:]
    velho = 'private val VERSAO_JOGO = "0.342.0" /* TRIPLO8_SOMBRA_2026_12_27'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.343.0" /* TRIPLO8_RAFAEL_2026_12_27: '
            '24 poses novas rf8_* do Rafael Magrao (folhas chroma magenta da direcao aprovada 2026-12-24 '
            '+ contato triplo7, conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) '
            'canvas 520, cada uma substituindo slot blend r2_b_* sem hit do clip semantico, '
            'ticks/caixas intactos (blend 366->342/918, Rafael 216->240 poses novas); '
            'fatorPoseRf8Rafael20261227 1.1818f, preload so rafael, Sombra sem duplicar; '
            'ressalvas bracos definidos, taunt aponta dedo, MAX aura vermelha nos pes, derrota horizontal chao, empurrao palmas abertas, impacto bracos altos, super aura vermelha maos, '
            'Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.342.0 /* TRIPLO8_SOMBRA_2026_12_27')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 405" in g and 'versionName = "0.342.0"' in g
    GRADLE.write_text(g.replace("versionCode = 405","versionCode = 406").replace('versionName = "0.342.0"','versionName = "0.343.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.343.0/406 trocas",len(trocas))
if __name__ == "__main__": main()
