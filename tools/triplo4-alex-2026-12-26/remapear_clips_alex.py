#!/usr/bin/env python3
"""Remapeia clips: 24 a4_* Alex substituem slot blend a_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 485->461/918.
Versao 0.294.0/357 -> 0.295.0/358. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "bloquear_bracos_cruzados": (["CLIP_BLOQUEAR_ALEX"], 0.5, ""),
 "bloquear_agachado_baixo": (["CLIP_BLOQUEAR_AGACHADO_ALEX"], 0.5, ""),
 "agachar_descendo": (["CLIP_AGACHAR_ALEX"], 0.6, ""),
 "impacto_guarda_recua": (["CLIP_IMPACTO_GUARDA_ALEX"], 0.5, ""),
 "impacto_guarda_agachado_recua": (["CLIP_IMPACTO_GUARDA_AGACHADO_ALEX"], 0.5, ""),
 "apanhar_recuo_cabeca": (["CLIP_APANHAR_ALEX"], 0.65, "boca aberta"),
 "soco_preciso_prep": (["CLIP_ALEX_SOCO_PRECISO"], 0.3, "palma aberta mirando"),
 "soco_baixo_esticado": (["CLIP_ALEX_SOCO_BAIXO"], 0.5, ""),
 "soco_aereo_descendo": (["CLIP_ALEX_SOCO_AEREO"], 0.5, "aereo"),
 "chute_aereo_descendo": (["CLIP_ALEX_CHUTE_AEREO"], 0.5, "perna dobrada le salto"),
 "corte_costas_prep": (["CLIP_ALEX_CORTE_COSTAS"], 0.3, ""),
 "avanco_rapido_passo": (["CLIP_ALEX_AVANCO_RAPIDO"], 0.5, "aereo inclinado"),
 "dash_tras_passo": (["CLIP_DASH_TRAS_ALEX"], 0.5, "aereo sentado"),
 "dash_frente_ombro": (["CLIP_DASH_FRENTE_ALEX"], 0.5, ""),
 "virar_olhar_ombro": (["CLIP_VIRAR_ALEX"], 0.5, "costas parciais"),
 "virar_agachado_giro": (["CLIP_VIRAR_AGACHADO_ALEX"], 0.5, "le pouso agachado"),
 "pouso_joelho_dobrado": (["CLIP_POUSO_ALEX"], 0.5, ""),
 "pouso_agachado_mao_chao": (["CLIP_POUSO_AGACHADO_ALEX"], 0.5, ""),
 "entrar_guarda_passo": (["CLIP_ENTRAR_GUARDA_ALEX"], 0.5, ""),
 "sair_guarda_passo": (["CLIP_SAIR_GUARDA_ALEX"], 0.5, "olhando pra cima"),
 "subir_guarda_passo": (["CLIP_SUBIR_ALEX"], 0.5, "vizinho descer"),
 "descer_guarda_passo": (["CLIP_DESCER_ALEX"], 0.5, "vizinho subir"),
 "pre_pulo_agachado": (["CLIP_PRE_PULO_ALEX"], 1.0, "le salto agachado aereo"),
 "idle_quicando": (["CLIP_IDLE_ALEX"], 0.5, ""),
}
def main():
    kt = KT.read_text()
    if "TRIPLO4_ALEX_2026_12_26" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"a4_{pose}"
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
    linhas = "\n".join(f'        "a4_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.295.0 triplo4 Alex: canvas 520 pes na base\n"
           "    private fun fatorPoseA4Alex20261226(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseN4Nuscas20261226(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseN4Nuscas20261226(pose) ?:\n        fatorPoseA4Alex20261226(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"a4_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO3_ALEX = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.295.0 triplo4 Alex (so alex; Sombra copia le a pasta alex)\n"
                    f"    private val POSES_PRELOAD_TRIPLO4_ALEX = listOf({lista})\n\n"+ancora_pre, 1)
    # ramo preload alex
    ramo = "POSES_PRELOAD_TRIPLO3_ALEX"
    # segunda ocorrencia e o uso no ramo
    idxs = [m.start() for m in re.finditer(ramo, kt)]
    assert len(idxs) >= 2, idxs
    pos = idxs[-1] + len(ramo)
    kt = kt[:pos] + " +\n                        POSES_PRELOAD_TRIPLO4_ALEX" + kt[pos:]
    velho = 'private val VERSAO_JOGO = "0.294.0" /* TRIPLO4_NUSCAS_2026_12_26'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.295.0" /* TRIPLO4_ALEX_2026_12_26: '
            '24 poses novas a4_* do Alex Freire (folhas chroma magenta da folha D aprovada '
            '+ contato triplo3, conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) '
            'canvas 520, cada uma substituindo slot blend a_b_* sem hit do clip semantico, '
            'ticks/caixas intactos (blend 485->461/918, Alex 120->144 poses novas); '
            'fatorPoseA4Alex20261226 1.1818f, preload so alex, Sombra sem duplicar; '
            'ressalvas chute_aereo perna dobrada, dash_tras aereo sentado, virar costas parciais, '
            'pre_pulo le salto agachado, subir/descer vizinhos; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.294.0 /* TRIPLO4_NUSCAS_2026_12_26')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 357" in g and 'versionName = "0.294.0"' in g
    GRADLE.write_text(g.replace("versionCode = 357","versionCode = 358").replace('versionName = "0.294.0"','versionName = "0.295.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.295.0/358 trocas",len(trocas))
if __name__ == "__main__": main()
