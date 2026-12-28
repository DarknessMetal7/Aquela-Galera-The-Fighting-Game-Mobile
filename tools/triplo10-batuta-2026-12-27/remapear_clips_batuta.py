#!/usr/bin/env python3
"""Remapeia clips: 24 bt10_* Batuta substituem slot blend v_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 349->325/904.
Versao 0.347.0/410 -> 0.348.0/411. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "esquiva_saida": (["CLIP_ESQUIVA_BATUTA"], .75, ""),
 "tonto_saida": (["CLIP_TONTO_BATUTA"], .75, "mao na testa"),
 "cair_saida": (["CLIP_CAIR_BATUTA"], .75, "sentado apoiado"),
 "rolamento_saida": (["CLIP_ROLAMENTO_BATUTA"], .75, "mao no chao"),
 "andar_tras_saida": (["CLIP_ANDAR_TRAS_BATUTA"], .75, ""),
 "taunt_saida": (["CLIP_TAUNT_BATUTA"], .75, "queixo alto bracos definidos"),
 "max_saida": (["CLIP_MAX_BATUTA"], .75, "aura roxa pes"),
 "vitoria_saida": (["CLIP_VITORIA_BATUTA"], .75, ""),
 "rasteira_saida": (["CLIP_BATUTA_RASTEIRA"], .75, "ativa sem hit le chute correndo"),
 "chute_aereo_saida": (["CLIP_BATUTA_CHUTE_AEREO"], .75, "ativa sem hit"),
 "empurrao_saida": (["CLIP_BATUTA_EMPURRAO_CD"], .75, "ativa sem hit le agachar"),
 "ombrada_saida": (["CLIP_BATUTA_OMBRADA"], .75, "ativa sem hit"),
 "sismico_saida": (["CLIP_BATUTA_PUNHO_SISMICO_FORTE"], .75, "ativa sem hit poeira"),
 "soco_baixo_saida": (["CLIP_BATUTA_SOCO_BAIXO"], .75, "ativa sem hit"),
 "agarrao_saida": (["CLIP_BATUTA_AGARRAO_FORTE"], .75, "ativa sem hit bracos abertos"),
 "levantar_saida": (["CLIP_LEVANTAR_BATUTA"], .75, ""),
 "rec_aerea_saida": (["CLIP_REC_AEREA_BATUTA"], .75, ""),
 "derrota_saida": (["CLIP_DERROTA_BATUTA"], .9, "horizontal chao"),
 "soco_aereo_saida": (["CLIP_BATUTA_SOCO_AEREO"], .75, "ativa sem hit le soco no chao"),
 "impacto_saida": (["CLIP_IMPACTO_GUARDA_BATUTA"], .75, ""),
 "bloquear_saida": (["CLIP_BLOQUEAR_BATUTA"], .75, ""),
 "agachar_saida": (["CLIP_AGACHAR_BATUTA"], .75, ""),
 "especial_saida": (["CLIP_BATUTA_PUNHO_ESPECIAL"], .75, "ativa sem hit brilho roxo"),
 "recuo_final": (["CLIP_BATUTA_RECUO_GUARDA"], .9, ""),
}
def main():
    kt = KT.read_text()
    if "TRIPLO10_BATUTA_2026_12_27" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"bt10_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("v_b_") or "hit" in params: continue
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
    linhas = "\n".join(f'        "bt10_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.348.0 triplo10 Batuta: canvas 520 pes na base\n"
           "    private fun fatorPoseBt10Batuta20261227(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseBt9Batuta20261227(pose) ?:"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseBt10Batuta20261227(pose) ?:\n        fatorPoseBt9Batuta20261227(pose) ?:", 1)
    ancora_fun = "    private fun fatorPoseBt9Batuta20261227(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"bt10_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO10 = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.348.0 triplo10 Batuta (so rodolpho; Sombra copia le a pasta dele)\n"
                    f"    private val POSES_PRELOAD_TRIPLO10_BATUTA = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO10 +\n"
    assert kt.count(ramo) == 1
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO10_BATUTA +\n" + ramo, 1)
    velho = 'private val VERSAO_JOGO = "0.347.0" /* TRIPLO10_DARKNESS_2026_12_27:'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.348.0" /* TRIPLO10_BATUTA_2026_12_27: '
            '24 poses novas bt10_* do Batuta (folhas chroma verde da folha D + contato triplo9, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend v_b_* sem hit do clip semantico, ticks/caixas '
            'intactos (blend 349->325/904, Batuta 264->288 poses novas); '
            'fatorPoseBt10Batuta20261227 1.1818f, preload so rodolpho, Sombra sem duplicar; '
            'ressalvas bracos definidos, taunt queixo alto, tonto mao na testa, cair sentado, '
            'rolamento mao no chao, derrota horizontal, MAX aura roxa, rasteira le chute correndo, ativas sem hit; '
            'Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.347.0 /* TRIPLO10_DARKNESS_2026_12_27:')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 410" in g and 'versionName = "0.347.0"' in g
    GRADLE.write_text(g.replace("versionCode = 410","versionCode = 411").replace('versionName = "0.347.0"','versionName = "0.348.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.348.0/411 trocas",len(trocas))
if __name__ == "__main__": main()
