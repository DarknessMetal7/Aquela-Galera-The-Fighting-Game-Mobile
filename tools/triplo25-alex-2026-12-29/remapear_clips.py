#!/usr/bin/env python3
"""Remapeia clips: 24 a25_* Alex substituem slot blend a_b_* sem hit
do clip do golpe, ticks/caixas intactos. Blend 25->1/942.
Versao 0.549.0/code612 -> 0.550.0/code613. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "soco_preciso_saida": (["CLIP_ALEX_SOCO_PRECISO"]+["CLIP_ENTRADA_ALEX","CLIP_TAUNT_ALEX","CLIP_DERROTA_ALEX","CLIP_IDLE_ALEX","CLIP_SAIR_GUARDA_ALEX"], 0.67, "inicio/meio/saida ativa sem hit"),
 "soco_baixo_prep": (["CLIP_ALEX_SOCO_BAIXO"]+["CLIP_ENTRADA_ALEX","CLIP_TAUNT_ALEX","CLIP_DERROTA_ALEX","CLIP_IDLE_ALEX","CLIP_SAIR_GUARDA_ALEX"], 0.05, "inicio/meio/saida ativa sem hit"),
 "soco_aereo_subida": (["CLIP_ALEX_SOCO_AEREO"]+["CLIP_ENTRADA_ALEX","CLIP_TAUNT_ALEX","CLIP_DERROTA_ALEX","CLIP_IDLE_ALEX","CLIP_SAIR_GUARDA_ALEX"], 0.1, "inicio/meio/saida ativa sem hit"),
 "chute_baixo_meio": (["CLIP_ALEX_CHUTE_BAIXO"]+["CLIP_ENTRADA_ALEX","CLIP_TAUNT_ALEX","CLIP_DERROTA_ALEX","CLIP_IDLE_ALEX","CLIP_SAIR_GUARDA_ALEX"], 0.47, "inicio/meio/saida ativa sem hit"),
 "chute_baixo_saida": (["CLIP_ALEX_CHUTE_BAIXO"]+["CLIP_ENTRADA_ALEX","CLIP_TAUNT_ALEX","CLIP_DERROTA_ALEX","CLIP_IDLE_ALEX","CLIP_SAIR_GUARDA_ALEX"], 0.65, "inicio/meio/saida ativa sem hit"),
 "rasteira_saida": (["CLIP_ALEX_RASTEIRA"]+["CLIP_ENTRADA_ALEX","CLIP_TAUNT_ALEX","CLIP_DERROTA_ALEX","CLIP_IDLE_ALEX","CLIP_SAIR_GUARDA_ALEX"], 0.76, "inicio/meio/saida ativa sem hit"),
 "avanco_baixo_forte_inicio": (["CLIP_ALEX_AVANCO_BAIXO_FORTE"]+["CLIP_ENTRADA_ALEX","CLIP_TAUNT_ALEX","CLIP_DERROTA_ALEX","CLIP_IDLE_ALEX","CLIP_SAIR_GUARDA_ALEX"], 0.08, "inicio/meio/saida ativa sem hit"),
 "avanco_baixo_forte_meio": (["CLIP_ALEX_AVANCO_BAIXO_FORTE"]+["CLIP_ENTRADA_ALEX","CLIP_TAUNT_ALEX","CLIP_DERROTA_ALEX","CLIP_IDLE_ALEX","CLIP_SAIR_GUARDA_ALEX"], 0.28, "inicio/meio/saida ativa sem hit"),
 "avanco_baixo_forte_saida": (["CLIP_ALEX_AVANCO_BAIXO_FORTE"]+["CLIP_ENTRADA_ALEX","CLIP_TAUNT_ALEX","CLIP_DERROTA_ALEX","CLIP_IDLE_ALEX","CLIP_SAIR_GUARDA_ALEX"], 0.4, "inicio/meio/saida ativa sem hit"),
 "corte_costas_inicio": (["CLIP_ALEX_CORTE_COSTAS"]+["CLIP_ENTRADA_ALEX","CLIP_TAUNT_ALEX","CLIP_DERROTA_ALEX","CLIP_IDLE_ALEX","CLIP_SAIR_GUARDA_ALEX"], 0.08, "inicio/meio/saida ativa sem hit"),
 "apanhar_meio": (["CLIP_APANHAR_ALEX"]+["CLIP_ENTRADA_ALEX","CLIP_TAUNT_ALEX","CLIP_DERROTA_ALEX","CLIP_IDLE_ALEX","CLIP_SAIR_GUARDA_ALEX"], 0.75, "inicio/meio/saida ativa sem hit"),
 "tonto_inicio": (["CLIP_TONTO_ALEX"]+["CLIP_ENTRADA_ALEX","CLIP_TAUNT_ALEX","CLIP_DERROTA_ALEX","CLIP_IDLE_ALEX","CLIP_SAIR_GUARDA_ALEX"], 0.08, "inicio/meio/saida ativa sem hit"),
 "tonto_balanco": (["CLIP_TONTO_ALEX"]+["CLIP_ENTRADA_ALEX","CLIP_TAUNT_ALEX","CLIP_DERROTA_ALEX","CLIP_IDLE_ALEX","CLIP_SAIR_GUARDA_ALEX"], 0.66, "inicio/meio/saida ativa sem hit"),
 "tonto_recupera": (["CLIP_TONTO_ALEX"]+["CLIP_ENTRADA_ALEX","CLIP_TAUNT_ALEX","CLIP_DERROTA_ALEX","CLIP_IDLE_ALEX","CLIP_SAIR_GUARDA_ALEX"], 0.78, "inicio/meio/saida ativa sem hit"),
 "cair_meio": (["CLIP_CAIR_ALEX"]+["CLIP_ENTRADA_ALEX","CLIP_TAUNT_ALEX","CLIP_DERROTA_ALEX","CLIP_IDLE_ALEX","CLIP_SAIR_GUARDA_ALEX"], 0.42, "inicio/meio/saida ativa sem hit"),
 "rec_aerea_saida": (["CLIP_REC_AEREA_ALEX"]+["CLIP_ENTRADA_ALEX","CLIP_TAUNT_ALEX","CLIP_DERROTA_ALEX","CLIP_IDLE_ALEX","CLIP_SAIR_GUARDA_ALEX"], 0.85, "inicio/meio/saida ativa sem hit"),
 "virar_agachado_saida": (["CLIP_VIRAR_AGACHADO_ALEX"]+["CLIP_ENTRADA_ALEX","CLIP_TAUNT_ALEX","CLIP_DERROTA_ALEX","CLIP_IDLE_ALEX","CLIP_SAIR_GUARDA_ALEX"], 0.9, "inicio/meio/saida ativa sem hit"),
 "pouso_andar_meio": (["CLIP_POUSO_ANDAR_ALEX"]+["CLIP_ENTRADA_ALEX","CLIP_TAUNT_ALEX","CLIP_DERROTA_ALEX","CLIP_IDLE_ALEX","CLIP_SAIR_GUARDA_ALEX"], 0.42, "inicio/meio/saida ativa sem hit"),
 "pouso_agachado_saida": (["CLIP_POUSO_AGACHADO_ALEX"]+["CLIP_ENTRADA_ALEX","CLIP_TAUNT_ALEX","CLIP_DERROTA_ALEX","CLIP_IDLE_ALEX","CLIP_SAIR_GUARDA_ALEX"], 0.92, "inicio/meio/saida ativa sem hit"),
 "entrar_guarda_agachado_meio": (["CLIP_ENTRAR_GUARDA_AGACHADO_ALEX"]+["CLIP_ENTRADA_ALEX","CLIP_TAUNT_ALEX","CLIP_DERROTA_ALEX","CLIP_IDLE_ALEX","CLIP_SAIR_GUARDA_ALEX"], 0.7, "inicio/meio/saida ativa sem hit"),
 "sair_guarda_agachado_meio": (["CLIP_SAIR_GUARDA_AGACHADO_ALEX"]+["CLIP_ENTRADA_ALEX","CLIP_TAUNT_ALEX","CLIP_DERROTA_ALEX","CLIP_IDLE_ALEX","CLIP_SAIR_GUARDA_ALEX"], 0.7, "inicio/meio/saida ativa sem hit"),
 "corrida_inicio_saida": (["CLIP_CORRIDA_INICIO_ALEX"]+["CLIP_ENTRADA_ALEX","CLIP_TAUNT_ALEX","CLIP_DERROTA_ALEX","CLIP_IDLE_ALEX","CLIP_SAIR_GUARDA_ALEX"], 0.8, "inicio/meio/saida ativa sem hit"),
 "andar_tras_meio": (["CLIP_ANDAR_TRAS_ALEX"]+["CLIP_ENTRADA_ALEX","CLIP_TAUNT_ALEX","CLIP_DERROTA_ALEX","CLIP_IDLE_ALEX","CLIP_SAIR_GUARDA_ALEX"], 0.3, "inicio/meio/saida ativa sem hit"),
 "impacto_guarda_agachado_meio": (["CLIP_IMPACTO_GUARDA_AGACHADO_ALEX"]+["CLIP_ENTRADA_ALEX","CLIP_TAUNT_ALEX","CLIP_DERROTA_ALEX","CLIP_IDLE_ALEX","CLIP_SAIR_GUARDA_ALEX"], 0.35, "inicio/meio/saida ativa sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO25_ALEX_2026_12_29" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"a25_{pose}"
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
        if not achou:
            from collections import Counter
            for cname in candidatos:
                if cname not in clips: continue
                ini, fim = clips[cname]
                frames = list(frame_re.finditer(kt[ini:fim]))
                cont = Counter(fm.group(1) for fm in frames)
                cand = []
                for i, fm in enumerate(frames):
                    token, params = fm.group(1), fm.group(3)
                    if "hit" in params or token.startswith(("a25_","a_b_")): continue
                    if cont[token] < 2: continue
                    pos = ini + fm.start(1)
                    if pos in usados: continue
                    esc = re.search(r'escY = ([\d.]+)f', params)
                    dist = abs(float(esc.group(1))-1) if esc else .05
                    cand.append((dist+abs(i/max(1,len(frames)-1)-frac_alvo)*.5, pos, token, cname, i))
                if cand:
                    cand.sort(); achou = cand[0]
                    ressalva = ressalva + "; referencia repetida sem hit (blend esgotado)"
                    break
        if not achou: raise SystemExit(f"SEM SLOT {pose}")
        _, pos, token, cname, idx = achou; usados.add(pos)
        trocas.append((pos, token, alvo, cname, idx, ressalva))
    for pos, token, alvo, *_ in sorted(trocas, reverse=True):
        assert kt[pos:pos+len(token)] == token
        kt = kt[:pos]+alvo+kt[pos+len(token):]
    poses = [i["pose"] for i in MAN["poses"]]
    linhas = "\n".join(f'        "a25_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.550.0 triplo25 Alex: canvas 520 pes na base\n"
           "    private fun fatorPoseA2520261229(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseN2520261229(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseN2520261229(pose) ?:\n        fatorPoseA2520261229(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"a25_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO25_NUSCAS = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.550.0 triplo25 Alex (so alex; Sombra copia le a pasta alex)\n"
                    f"    private val POSES_PRELOAD_TRIPLO25_ALEX = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO24_ALEX +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO25_ALEX +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.549.0" /* TRIPLO25_NUSCAS_2026_12_29'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.550.0" /* TRIPLO25_ALEX_2026_12_29: '
            '24 poses novas a25_* do Alex inicio/meio/saida de soco_preciso/soco_baixo/soco_aereo/chute_baixo/rasteira/avanco_baixo_forte/corte_costas/apanhar/tonto/cair/rec_aerea/virar_agachado/pouso_andar/pouso_agachado/entrar_guarda_agachado/sair_guarda_agachado/corrida_inicio/andar_tras/impacto_guarda_agachado (folhas chroma magenta da opcao D + contato triplo24, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, careca bandana azul royal camiseta preta cargo azul royal munhequeiras pretas nao musculoso) canvas 520, '
            'cada uma substituindo slot blend a_b_* sem hit do clip proprio, ticks/caixas '
            'intactos (blend 25->1/942, Alex 576->600 poses novas); '
            'fatorPoseA2520261229 1.1818f, preload so alex, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, sorriso largo, voltas le guarda, tonto olhos em espiral, cair bandana longa, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.549.0 /* TRIPLO25_NUSCAS_2026_12_29')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 612" in g and 'versionName = "0.549.0"' in g
    GRADLE.write_text(g.replace("versionCode = 612","versionCode = 613").replace('versionName = "0.549.0"','versionName = "0.550.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.550.0/613 trocas",len(trocas))
if __name__ == "__main__": main()
