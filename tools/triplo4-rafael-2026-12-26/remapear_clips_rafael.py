#!/usr/bin/env python3
"""Remapeia clips: 24 rf4_* Rafael substituem slot blend r2_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 462->438/918.
Versao 0.298.0/361 -> 0.299.0/362. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "entrada_cambaleando": (["CLIP_ENTRADA_RAFAEL"], 0.5, ""),
 "taunt_riso_bebado": (["CLIP_TAUNT_RAFAEL"], 0.5, "aponta dedo"),
 "vitoria_comemora_cambaleando": (["CLIP_VITORIA_RAFAEL"], 0.5, "sorriso largo"),
 "tonto_olhos_girando": (["CLIP_TONTO_RAFAEL"], 0.5, "olhos espiral"),
 "derrota_joelhos": (["CLIP_DERROTA_RAFAEL"], 0.5, ""),
 "andar_cambaleando": (["CLIP_ANDAR_RAFAEL"], 0.5, ""),
 "andar_tras_cambaleando": (["CLIP_ANDAR_TRAS_RAFAEL"], 0.5, ""),
 "correr_cambaleando": (["CLIP_CORRER_RAFAEL"], 0.5, ""),
 "pular_giro_bebado": (["CLIP_PULAR_RAFAEL"], 0.5, "aereo"),
 "rolamento_mao_chao": (["CLIP_ROLAMENTO_RAFAEL"], 0.5, "le agachar mao chao"),
 "esquiva_abaixa_bebado": (["CLIP_ESQUIVA_RAFAEL"], 0.5, "le agachar"),
 "cair_de_costas": (["CLIP_CAIR_RAFAEL"], 0.65, "aereo"),
 "levantar_cambaleando": (["CLIP_LEVANTAR_RAFAEL"], 0.5, ""),
 "rec_aerea_giro": (["CLIP_REC_AEREA_RAFAEL"], 0.5, "aereo"),
 "max_carregando_bebado": (["CLIP_MAX_RAFAEL"], 0.5, ""),
 "chute_cambaleando": (["CLIP_CHUTE_RAFAEL"], 0.5, ""),
 "rasteira_giro_bebado": (["CLIP_RASTEIRA_RAFAEL"], 0.5, ""),
 "empurrao_palmas_bebado": (["CLIP_EMPURRAO_CD_RAFAEL"], 0.5, "palmas abertas"),
 "especial_giro_bebado": (["CLIP_ESPECIAL_RAFAEL"], 0.5, ""),
 "forte_soco_giro": (["CLIP_FORTE_RAFAEL"], 0.5, ""),
 "unico_chute_alto_bebado": (["CLIP_UNICO_RAFAEL"], 0.5, "chute altissimo"),
 "frente_avanco_cambaleando": (["CLIP_FRENTE_RAFAEL"], 0.5, ""),
 "recuo_escorregando": (["CLIP_RECUO_RAFAEL"], 0.5, ""),
 "super_giro_final": (["CLIP_SUPER_RAFAEL"], 0.5, ""),
}
def main():
    kt = KT.read_text()
    if "TRIPLO4_RAFAEL_2026_12_26" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"rf4_{pose}"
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
    linhas = "\n".join(f'        "rf4_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.299.0 triplo4 Rafael: canvas 520 pes na base\n"
           "    private fun fatorPoseRf4Rafael20261226(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseSo4Sombra20261226(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseSo4Sombra20261226(pose) ?:\n        fatorPoseRf4Rafael20261226(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"rf4_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO3_RAFAEL = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.299.0 triplo4 Rafael (so rafael; Sombra copia le a pasta rafael)\n"
                    f"    private val POSES_PRELOAD_TRIPLO4_RAFAEL = listOf({lista})\n\n"+ancora_pre, 1)
    # ramo preload alex
    ramo = "POSES_PRELOAD_TRIPLO3_RAFAEL"
    # segunda ocorrencia e o uso no ramo
    idxs = [m.start() for m in re.finditer(ramo, kt)]
    assert len(idxs) >= 2, idxs
    pos = idxs[-1] + len(ramo)
    kt = kt[:pos] + " +\n                        POSES_PRELOAD_TRIPLO4_RAFAEL" + kt[pos:]
    velho = 'private val VERSAO_JOGO = "0.298.0" /* TRIPLO4_SOMBRA_2026_12_26:'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.299.0" /* TRIPLO4_RAFAEL_2026_12_26: '
            '24 poses novas rf4_* do Rafael Magrao (folhas chroma magenta da direcao aprovada '
            '2026-12-24 + contato triplo3, conferidas, nenhuma descartada, sem aprovacao do Guigo) '
            'canvas 520, cada uma substituindo slot blend r2_b_* sem hit do clip semantico, '
            'ticks/caixas intactos (blend 462->438/918, Rafael 120->144 poses novas); '
            'fatorPoseRf4Rafael20261226 1.1818f, preload so rafael, Sombra sem duplicar; '
            'ressalvas taunt aponta dedo, tonto olhos espiral, rolamento le agachar; '
            'Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.298.0 /* TRIPLO4_SOMBRA_2026_12_26:')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 361" in g and 'versionName = "0.298.0"' in g
    GRADLE.write_text(g.replace("versionCode = 361","versionCode = 362").replace('versionName = "0.298.0"','versionName = "0.299.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.299.0/362 trocas",len(trocas))
if __name__ == "__main__": main()
