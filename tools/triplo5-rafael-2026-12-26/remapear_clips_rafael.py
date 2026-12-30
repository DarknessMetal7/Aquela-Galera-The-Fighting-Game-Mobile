#!/usr/bin/env python3
"""Remapeia clips: 24 rf5_* Rafael substituem slot blend r2_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 438->414/918.
Versao 0.309.0/372 -> 0.310.0/373. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "bloquear_cambaleando": (["CLIP_BLOQUEAR_RAFAEL"], 0.5, ""),
 "bloquear_agachado": (["CLIP_BLOQUEAR_AGACHADO_RAFAEL"], 0.5, ""),
 "agachar_descendo": (["CLIP_AGACHAR_RAFAEL"], 0.5, ""),
 "impacto_guarda_recua": (["CLIP_IMPACTO_GUARDA_RAFAEL"], 0.5, ""),
 "impacto_guarda_agachado": (["CLIP_IMPACTO_GUARDA_AGACHADO_RAFAEL"], 0.5, ""),
 "apanhar_cambaleando": (["CLIP_APANHAR_RAFAEL"], 0.5, "cabeca tras"),
 "apanhar_aereo": (["CLIP_APANHAR_AEREO_RAFAEL"], 0.5, "aereo"),
 "soco_baixo_cambaleando": (["CLIP_SOCO_BAIXO_RAFAEL"], 0.5, "le medio"),
 "soco_aereo_descendo": (["CLIP_SOCO_AEREO_RAFAEL"], 0.65, "aereo"),
 "chute_aereo_descendo": (["CLIP_CHUTE_AEREO_RAFAEL"], 0.65, "le queda perna estendida"),
 "dash_tras_cambaleando": (["CLIP_DASH_TRAS_RAFAEL"], 0.5, "aereo inclinado"),
 "dash_frente_cambaleando": (["CLIP_DASH_FRENTE_RAFAEL"], 0.5, ""),
 "virar_giro": (["CLIP_VIRAR_RAFAEL"], 0.5, "costas parciais"),
 "virar_agachado_giro": (["CLIP_VIRAR_AGACHADO_RAFAEL"], 0.5, "mao chao"),
 "pouso_mao_chao": (["CLIP_POUSO_RAFAEL"], 0.5, ""),
 "pouso_agachado": (["CLIP_POUSO_AGACHADO_RAFAEL"], 0.5, ""),
 "entrar_guarda_passo": (["CLIP_ENTRAR_GUARDA_RAFAEL"], 0.5, ""),
 "sair_guarda_passo": (["CLIP_SAIR_GUARDA_PASSO_RAFAEL","CLIP_SAIR_GUARDA_RAFAEL"], 0.5, ""),
 "subir_guarda_passo": (["CLIP_SUBIR_RAFAEL","CLIP_SUBIR_DEFESA_RAFAEL"], 0.5, "vizinho descer"),
 "descer_guarda_passo": (["CLIP_DESCER_RAFAEL","CLIP_DESCER_DEFESA_RAFAEL"], 0.5, "vizinho subir"),
 "pre_pulo_agachado": (["CLIP_PRE_PULO_RAFAEL"], 0.5, ""),
 "idle_quicando_bebado": (["CLIP_IDLE_RAFAEL"], 0.5, "cabeca tras"),
 "freada_escorregando": (["CLIP_FREDA_RAFAEL"], 0.5, "aereo"),
 "apanhar_giro_costas": (["CLIP_APANHAR_RAFAEL"], 0.35, "costas"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO5_RAFAEL_2026_12_26" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"rf5_{pose}"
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
    linhas = "\n".join(f'        "rf5_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.310.0 triplo5 Rafael: canvas 520 pes na base\n"
           "    private fun fatorPoseRf5Rafael20261226(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseSo5Sombra20261226(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseSo5Sombra20261226(pose) ?:\n        fatorPoseRf5Rafael20261226(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"rf5_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO4_RAFAEL = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.310.0 triplo5 Rafael (so rafael; Sombra copia le a pasta rafael)\n"
                    f"    private val POSES_PRELOAD_TRIPLO5_RAFAEL = listOf({lista})\n\n"+ancora_pre, 1)
    # ramo preload alex
    ramo = "POSES_PRELOAD_TRIPLO4_RAFAEL"
    # segunda ocorrencia e o uso no ramo
    idxs = [m.start() for m in re.finditer(ramo, kt)]
    assert len(idxs) >= 2, idxs
    pos = idxs[-1] + len(ramo)
    kt = kt[:pos] + " +\n                        POSES_PRELOAD_TRIPLO5_RAFAEL" + kt[pos:]
    velho = 'private val VERSAO_JOGO = "0.309.0" /* TRIPLO5_SOMBRA_2026_12_26:'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.310.0" /* TRIPLO5_RAFAEL_2026_12_26: '
            '24 poses novas rf5_* do Rafael Magrao (folhas chroma magenta da direcao aprovada '
            '2026-12-24 + contato triplo4, conferidas, nenhuma descartada, sem aprovacao do Guigo) '
            'canvas 520, cada uma substituindo slot blend r2_b_* sem hit do clip semantico, '
            'ticks/caixas intactos (blend 438->414/918, Rafael 144->168 poses novas); '
            'fatorPoseRf5Rafael20261226 1.1818f, preload so rafael, Sombra sem duplicar; '
            'ressalvas chute aereo le queda, virar costas, subir/descer vizinhos; '
            'Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.309.0 /* TRIPLO5_SOMBRA_2026_12_26:')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 372" in g and 'versionName = "0.309.0"' in g
    GRADLE.write_text(g.replace("versionCode = 372","versionCode = 373").replace('versionName = "0.309.0"','versionName = "0.310.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.310.0/373 trocas",len(trocas))
if __name__ == "__main__": main()
