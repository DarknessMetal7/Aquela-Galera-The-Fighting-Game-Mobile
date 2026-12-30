#!/usr/bin/env python3
"""Remapeia clips: 24 a3_* Alex substituem slot blend a_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 509->485/918.
Versao 0.285.0/348 -> 0.286.0/349. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "tonto_joelhos_bambos": (["CLIP_TONTO_ALEX"], .55, "olhos em espiral"),
 "cair_impacto_chao": (["CLIP_CAIR_ALEX"], .6, ""),
 "andartras_ponta_pe": (["CLIP_ANDAR_TRAS_ALEX"], .5, "aereo ponta pe"),
 "esquiva_mergulho_lateral": (["CLIP_ESQUIVA_ALEX"], .55, ""),
 "sumico_curto_saida": (["CLIP_ALEX_SUMICO_CURTO"], .8, "aura grande"),
 "avanco_baixo_forte_saida": (["CLIP_ALEX_AVANCO_BAIXO_FORTE"], .8, "ativa sem hit"),
 "vitoria_punho_peito": (["CLIP_VITORIA_ALEX"], .55, ""),
 "entrada_apontando_publico": (["CLIP_ENTRADA_ALEX"], .7, ""),
 "levantar_apoio_joelho": (["CLIP_LEVANTAR_ALEX"], .5, ""),
 "empurrao_recua": (["CLIP_ALEX_EMPURRAO_CD"], .75, "le empurrao"),
 "derrota_sentado": (["CLIP_DERROTA_ALEX"], .8, ""),
 "rolamento_entrada_ombro": (["CLIP_ROLAMENTO_ALEX"], .3, "bola cabeca chao"),
 "taunt_riso_maos_cintura": (["CLIP_TAUNT_ALEX"], .6, "riso largo"),
 "max_disparo_corte": (["CLIP_MAX_ALEX"], .65, "ativa sem hit; arco grande"),
 "rasteira_varrida": (["CLIP_ALEX_RASTEIRA"], .6, "ativa sem hit"),
 "chute_baixo_extensao": (["CLIP_ALEX_CHUTE_BAIXO"], .6, "ativa sem hit; le chute medio"),
 "chute_aereo_prep": (["CLIP_ALEX_CHUTE_AEREO"], .3, "ativa sem hit"),
 "sumico_costas_saida": (["CLIP_ALEX_SUMICO_COSTAS"], .8, "aura roxa grande"),
 "rec_aerea_giro": (["CLIP_REC_AEREA_ALEX"], .55, ""),
 "soco_aereo_subindo": (["CLIP_ALEX_SOCO_AEREO"], .45, "ativa sem hit"),
 "avanco_baixo_saida": (["CLIP_ALEX_AVANCO_BAIXO"], .8, "ativa sem hit"),
 "correr_contato_chao": (["CLIP_CORRER_ALEX"], .5, ""),
 "andar_contato_calcanhar": (["CLIP_ANDAR_ALEX"], .5, ""),
 "apanhar_aereo_arqueado": (["CLIP_APANHAR_AEREO_ALEX"], .5, ""),
}
def main():
    kt = KT.read_text()
    if "TRIPLO3_ALEX_2026_12_26" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"a3_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("a_b_") or "hit" in params: continue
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
    linhas = "\n".join(f'        "a3_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.286.0 triplo3 Alex: canvas 520 pes na base\n"
           "    private fun fatorPoseA3Alex20261226(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseN3Nuscas20261226(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseN3Nuscas20261226(pose) ?:\n        fatorPoseA3Alex20261226(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"a3_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO2_ALEX = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.286.0 triplo3 Alex (so alex; Sombra le a pasta dele)\n"
                    f"    private val POSES_PRELOAD_TRIPLO3_ALEX = listOf({lista})\n\n"+ancora_pre, 1)
    # ramo preload alex
    ramo = "POSES_PRELOAD_TRIPLO2_ALEX"
    # segunda ocorrencia e o uso no ramo
    idxs = [m.start() for m in re.finditer(ramo, kt)]
    assert len(idxs) >= 2, idxs
    pos = idxs[-1] + len(ramo)
    kt = kt[:pos] + " +\n                        POSES_PRELOAD_TRIPLO3_ALEX" + kt[pos:]
    velho = 'private val VERSAO_JOGO = "0.285.0" /* TRIPLO3_NUSCAS_2026_12_26'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.286.0" /* TRIPLO3_ALEX_2026_12_26: '
            '24 poses novas a3_* do Alex (folhas chroma magenta da folha D + contato triplo2, '
            'conferidas, nenhuma descartada, sem aprovacao do Guigo) canvas 520, cada uma '
            'substituindo slot blend a_b_* sem hit do clip semantico, ticks/caixas intactos '
            '(blend 509->485/918, Alex 96->120 poses novas); fatorPoseA3Alex20261226 1.1818f, '
            'preload so alex, Sombra sem duplicar; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.285.0 /* TRIPLO3_NUSCAS_2026_12_26')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 348" in g and 'versionName = "0.285.0"' in g
    GRADLE.write_text(g.replace("versionCode = 348","versionCode = 349").replace('versionName = "0.285.0"','versionName = "0.286.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.286.0/349 trocas",len(trocas))
if __name__ == "__main__": main()
