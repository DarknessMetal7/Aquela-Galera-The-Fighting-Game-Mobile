#!/usr/bin/env python3
"""Remapeia clips: 24 rf3_* Rafael substituem slot blend r2_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 486->462/918.
Versao 0.289.0/352 -> 0.290.0/353. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "chute_aereo_giro": (["CLIP_CHUTE_AEREO_RAFAEL"], 0.5, "aereo"),
 "apanhar_aereo_curvado": (["CLIP_APANHAR_AEREO_RAFAEL"], 0.65, "aereo"),
 "apanhar_recuo_bebado": (["CLIP_APANHAR_RAFAEL"], 0.65, ""),
 "agachar_cambaleando": (["CLIP_AGACHAR_RAFAEL"], 0.6, ""),
 "impacto_guarda_agachado_recua": (["CLIP_IMPACTO_GUARDA_AGACHADO_RAFAEL"], 0.5, ""),
 "bloquear_bracos_cruzados": (["CLIP_BLOQUEAR_RAFAEL"], 0.5, ""),
 "bloquear_agachado_baixo": (["CLIP_BLOQUEAR_AGACHADO_RAFAEL"], 0.5, ""),
 "soco_baixo_esticado": (["CLIP_SOCO_BAIXO_RAFAEL"], 0.5, "le avanco em pe"),
 "impacto_guarda_recua": (["CLIP_IMPACTO_GUARDA_RAFAEL"], 0.5, ""),
 "pouso_agachado_mao_chao": (["CLIP_POUSO_AGACHADO_RAFAEL"], 0.5, ""),
 "soco_aereo_descendo": (["CLIP_SOCO_AEREO_RAFAEL"], 0.5, "aereo"),
 "soco_cambaleando": (["CLIP_SOCO_RAFAEL"], 0.5, ""),
 "dash_tras_escorregando": (["CLIP_DASH_TRAS_RAFAEL"], 0.5, ""),
 "virar_olhar_ombro": (["CLIP_VIRAR_RAFAEL"], 0.5, "costas parciais"),
 "virar_agachado_giro": (["CLIP_VIRAR_AGACHADO_RAFAEL"], 0.5, ""),
 "sair_guarda_agachado_passo": (["CLIP_SAIR_GUARDA_AGACHADO_RAFAEL"], 0.5, "le passo"),
 "pouso_joelho_dobrado": (["CLIP_POUSO_RAFAEL"], 0.5, ""),
 "virar_corrida_freio": (["CLIP_VIRAR_CORRIDA_RAFAEL"], 0.5, ""),
 "subir_guarda_passo": (["CLIP_SUBIR_RAFAEL"], 0.5, ""),
 "entrar_guarda_agachado": (["CLIP_ENTRAR_GUARDA_AGACHADO_RAFAEL"], 0.5, ""),
 "descer_guarda_passo": (["CLIP_DESCER_RAFAEL"], 0.5, ""),
 "dash_frente_cabecada": (["CLIP_DASH_FRENTE_RAFAEL"], 0.5, ""),
 "pre_pulo_agachado": (["CLIP_PRE_PULO_RAFAEL"], 0.5, ""),
 "idle_bebado_balancando": (["CLIP_IDLE_RAFAEL"], 0.5, "cabeca p tras"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO3_RAFAEL_2026_12_26" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"rf3_{pose}"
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
    linhas = "\n".join(f'        "rf3_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.290.0 triplo3 Rafael: canvas 520 pes na base\n"
           "    private fun fatorPoseRf3Rafael20261226(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseSo3Sombra20261226(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseSo3Sombra20261226(pose) ?:\n        fatorPoseRf3Rafael20261226(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"rf3_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO2_RAFAEL = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.290.0 triplo3 Rafael (so rafael; Sombra copia le a pasta rafael)\n"
                    f"    private val POSES_PRELOAD_TRIPLO3_RAFAEL = listOf({lista})\n\n"+ancora_pre, 1)
    # ramo preload alex
    ramo = "POSES_PRELOAD_HISTORIA_RAFAEL"
    # segunda ocorrencia e o uso no ramo
    idxs = [m.start() for m in re.finditer(ramo, kt)]
    assert len(idxs) >= 2, idxs
    pos = idxs[-1] + len(ramo)
    kt = kt[:pos] + " +\n                        POSES_PRELOAD_TRIPLO3_RAFAEL" + kt[pos:]
    velho = 'private val VERSAO_JOGO = "0.289.0" /* TRIPLO3_SOMBRA_2026_12_26'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.290.0" /* TRIPLO3_RAFAEL_2026_12_26: '
            '24 poses novas rf3_* do Rafael Magrao (folhas chroma magenta da direcao aprovada '
            '2026-12-24 + contato triplo2, conferidas, nenhuma descartada, sem aprovacao do Guigo) '
            'canvas 520, cada uma substituindo slot blend r2_b_* sem hit do clip semantico, '
            'ticks/caixas intactos (blend 486->462/918, Rafael 96->120 poses novas); '
            'fatorPoseRf3Rafael20261226 1.1818f, preload so rafael, Sombra sem duplicar; '
            'ressalvas soco_baixo le avanco, virar costas parciais, idle cabeca p tras; '
            'Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.289.0 /* TRIPLO3_SOMBRA_2026_12_26')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 352" in g and 'versionName = "0.289.0"' in g
    GRADLE.write_text(g.replace("versionCode = 352","versionCode = 353").replace('versionName = "0.289.0"','versionName = "0.290.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.290.0/353 trocas",len(trocas))
if __name__ == "__main__": main()
