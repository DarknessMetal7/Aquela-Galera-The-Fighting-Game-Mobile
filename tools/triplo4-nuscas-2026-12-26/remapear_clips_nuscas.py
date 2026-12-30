#!/usr/bin/env python3
"""Remapeia clips: 24 n4_* Nuscas substituem slot blend u_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 494->470/918.
Versao 0.293.0/356 -> 0.294.0/357. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "chute_aereo_descendo": (["CLIP_NUSCAS_CHUTE_AEREO"], 0.5, "aereo"),
 "apanhar_aereo_curvado": (["CLIP_APANHAR_AEREO_NUSCAS"], 0.65, "aereo"),
 "apanhar_recuo_cabeca": (["CLIP_APANHAR_NUSCAS"], 0.65, ""),
 "agachar_descendo": (["CLIP_AGACHAR_NUSCAS"], 0.6, ""),
 "impacto_guarda_agachado_recua": (["CLIP_IMPACTO_GUARDA_AGACHADO_NUSCAS"], 0.5, ""),
 "bloquear_bracos_cruzados": (["CLIP_BLOQUEAR_NUSCAS"], 0.5, ""),
 "bloquear_agachado_baixo": (["CLIP_BLOQUEAR_AGACHADO_NUSCAS"], 0.5, ""),
 "soco_baixo_esticado": (["CLIP_NUSCAS_SOCO_BAIXO"], 0.5, "le soco em avanco"),
 "impacto_guarda_recua": (["CLIP_IMPACTO_GUARDA_NUSCAS"], 0.5, "le recuo aereo"),
 "pouso_agachado_mao_chao": (["CLIP_POUSO_AGACHADO_NUSCAS"], 0.5, ""),
 "soco_aereo_descendo": (["CLIP_NUSCAS_SOCO_AEREO"], 0.5, "aereo"),
 "soco_giratorio_prep": (["CLIP_NUSCAS_SOCO_GIRATORIO"], 0.5, "costas parciais"),
 "dash_tras_passo": (["CLIP_DASH_TRAS_NUSCAS"], 0.5, "aereo inclinado"),
 "virar_olhar_ombro": (["CLIP_VIRAR_NUSCAS"], 0.5, "costas"),
 "virar_agachado_giro": (["CLIP_VIRAR_AGACHADO_NUSCAS"], 0.5, "le rasteira"),
 "sair_guarda_agachado_passo": (["CLIP_SAIR_GUARDA_AGACHADO_NUSCAS"], 0.5, "vizinho subir/descer"),
 "pouso_joelho_dobrado": (["CLIP_POUSO_NUSCAS"], 0.5, "vizinho sair guarda"),
 "virar_corrida_freio": (["CLIP_VIRAR_CORRIDA_NUSCAS"], 0.5, "le corrida"),
 "subir_guarda_passo": (["CLIP_SUBIR_NUSCAS"], 0.5, "vizinho entrar/descer"),
 "entrar_guarda_agachado": (["CLIP_ENTRAR_GUARDA_AGACHADO_NUSCAS"], 0.5, "vizinho subir/descer"),
 "descer_guarda_passo": (["CLIP_DESCER_NUSCAS"], 0.5, "vizinho subir/entrar"),
 "dash_frente_ombro": (["CLIP_DASH_FRENTE_NUSCAS"], 0.5, ""),
 "pre_pulo_agachado": (["CLIP_PRE_PULO_NUSCAS"], 1.0, ""),
 "idle_quicando": (["CLIP_IDLE_NUSCAS"], 0.5, ""),
}
def main():
    kt = KT.read_text()
    if "TRIPLO4_NUSCAS_2026_12_26" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"n4_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("u_b_") or "hit" in params: continue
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
    linhas = "\n".join(f'        "n4_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.294.0 triplo4 Nuscas: canvas 520 pes na base\n"
           "    private fun fatorPoseN4Nuscas20261226(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPosePv4Pv20261226(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseJ3Jao20261226(pose) ?:\n        fatorPoseN4Nuscas20261226(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"n4_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO3_NUSCAS = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.294.0 triplo4 Nuscas (so nuscas; Sombra copia le a pasta nuscas)\n"
                    f"    private val POSES_PRELOAD_TRIPLO4_NUSCAS = listOf({lista})\n\n"+ancora_pre, 1)
    # ramo preload alex
    ramo = "POSES_PRELOAD_TRIPLO3_NUSCAS"
    # segunda ocorrencia e o uso no ramo
    idxs = [m.start() for m in re.finditer(ramo, kt)]
    assert len(idxs) >= 2, idxs
    pos = idxs[-1] + len(ramo)
    kt = kt[:pos] + " +\n                        POSES_PRELOAD_TRIPLO4_NUSCAS" + kt[pos:]
    velho = 'private val VERSAO_JOGO = "0.293.0" /* TRIPLO3_PV_2026_12_26'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.294.0" /* TRIPLO4_NUSCAS_2026_12_26: '
            '24 poses novas n4_* do Nuscas Samambaia (folhas chroma magenta da folha D aprovada '
            '+ contato triplo3, conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) '
            'canvas 520, cada uma substituindo slot blend u_b_* sem hit do clip semantico, '
            'ticks/caixas intactos (blend 494->470/918, Nuscas 120->144 poses novas); '
            'fatorPoseN4Nuscas20261226 1.1818f, preload so nuscas, Sombra sem duplicar; '
            'ressalvas impacto_guarda recuo aereo, soco_baixo le avanco, virar costas, '
            'subir/entrar/descer vizinhos; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.293.0 /* TRIPLO3_PV_2026_12_26')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 356" in g and 'versionName = "0.293.0"' in g
    GRADLE.write_text(g.replace("versionCode = 356","versionCode = 357").replace('versionName = "0.293.0"','versionName = "0.294.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.294.0/357 trocas",len(trocas))
if __name__ == "__main__": main()
