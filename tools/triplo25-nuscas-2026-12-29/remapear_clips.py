#!/usr/bin/env python3
"""Remapeia clips: 24 n25_* Nuscas substituem slot blend u_b_* sem hit
do clip do golpe, ticks/caixas intactos. Blend 33->9/942.
Versao 0.548.0/code611 -> 0.549.0/code612. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "giro_troca_lado_meio": (["CLIP_NUSCAS_GIRO_TROCA_LADO"]+["CLIP_ENTRADA_NUSCAS","CLIP_TAUNT_NUSCAS","CLIP_DERROTA_NUSCAS","CLIP_IDLE_NUSCAS","CLIP_SAIR_GUARDA_NUSCAS"], 0.35, "meio/saida ativa sem hit"),
 "giro_troca_lado_saida": (["CLIP_NUSCAS_GIRO_TROCA_LADO"]+["CLIP_ENTRADA_NUSCAS","CLIP_TAUNT_NUSCAS","CLIP_DERROTA_NUSCAS","CLIP_IDLE_NUSCAS","CLIP_SAIR_GUARDA_NUSCAS"], 0.8, "meio/saida ativa sem hit"),
 "giro_muda_lado_meio": (["CLIP_NUSCAS_GIRO_MUDA_LADO"]+["CLIP_ENTRADA_NUSCAS","CLIP_TAUNT_NUSCAS","CLIP_DERROTA_NUSCAS","CLIP_IDLE_NUSCAS","CLIP_SAIR_GUARDA_NUSCAS"], 0.55, "meio/saida ativa sem hit"),
 "giro_muda_lado_saida": (["CLIP_NUSCAS_GIRO_MUDA_LADO"]+["CLIP_ENTRADA_NUSCAS","CLIP_TAUNT_NUSCAS","CLIP_DERROTA_NUSCAS","CLIP_IDLE_NUSCAS","CLIP_SAIR_GUARDA_NUSCAS"], 0.85, "meio/saida ativa sem hit"),
 "soco_baixo_volta": (["CLIP_NUSCAS_SOCO_BAIXO"]+["CLIP_ENTRADA_NUSCAS","CLIP_TAUNT_NUSCAS","CLIP_DERROTA_NUSCAS","CLIP_IDLE_NUSCAS","CLIP_SAIR_GUARDA_NUSCAS"], 0.6, "meio/saida ativa sem hit"),
 "rasteira_volta": (["CLIP_NUSCAS_RASTEIRA"]+["CLIP_ENTRADA_NUSCAS","CLIP_TAUNT_NUSCAS","CLIP_DERROTA_NUSCAS","CLIP_IDLE_NUSCAS","CLIP_SAIR_GUARDA_NUSCAS"], 0.75, "meio/saida ativa sem hit"),
 "tonto_balanco": (["CLIP_TONTO_NUSCAS"]+["CLIP_ENTRADA_NUSCAS","CLIP_TAUNT_NUSCAS","CLIP_DERROTA_NUSCAS","CLIP_IDLE_NUSCAS","CLIP_SAIR_GUARDA_NUSCAS"], 0.55, "meio/saida ativa sem hit"),
 "rolamento_meio": (["CLIP_ROLAMENTO_NUSCAS"]+["CLIP_ENTRADA_NUSCAS","CLIP_TAUNT_NUSCAS","CLIP_DERROTA_NUSCAS","CLIP_IDLE_NUSCAS","CLIP_SAIR_GUARDA_NUSCAS"], 0.7, "meio/saida ativa sem hit"),
 "rec_aerea_meio": (["CLIP_REC_AEREA_NUSCAS"]+["CLIP_ENTRADA_NUSCAS","CLIP_TAUNT_NUSCAS","CLIP_DERROTA_NUSCAS","CLIP_IDLE_NUSCAS","CLIP_SAIR_GUARDA_NUSCAS"], 0.75, "meio/saida ativa sem hit"),
 "rec_aerea_saida": (["CLIP_REC_AEREA_NUSCAS"]+["CLIP_ENTRADA_NUSCAS","CLIP_TAUNT_NUSCAS","CLIP_DERROTA_NUSCAS","CLIP_IDLE_NUSCAS","CLIP_SAIR_GUARDA_NUSCAS"], 0.85, "meio/saida ativa sem hit"),
 "virar_defesa_meio": (["CLIP_VIRAR_DEFESA_NUSCAS"]+["CLIP_ENTRADA_NUSCAS","CLIP_TAUNT_NUSCAS","CLIP_DERROTA_NUSCAS","CLIP_IDLE_NUSCAS","CLIP_SAIR_GUARDA_NUSCAS"], 0.55, "meio/saida ativa sem hit"),
 "virar_defesa_saida": (["CLIP_VIRAR_DEFESA_NUSCAS"]+["CLIP_ENTRADA_NUSCAS","CLIP_TAUNT_NUSCAS","CLIP_DERROTA_NUSCAS","CLIP_IDLE_NUSCAS","CLIP_SAIR_GUARDA_NUSCAS"], 0.7, "meio/saida ativa sem hit"),
 "virar_corrida_prep": (["CLIP_VIRAR_CORRIDA_NUSCAS"]+["CLIP_ENTRADA_NUSCAS","CLIP_TAUNT_NUSCAS","CLIP_DERROTA_NUSCAS","CLIP_IDLE_NUSCAS","CLIP_SAIR_GUARDA_NUSCAS"], 0.1, "meio/saida ativa sem hit"),
 "pouso_andar_meio": (["CLIP_POUSO_ANDAR_NUSCAS"]+["CLIP_ENTRADA_NUSCAS","CLIP_TAUNT_NUSCAS","CLIP_DERROTA_NUSCAS","CLIP_IDLE_NUSCAS","CLIP_SAIR_GUARDA_NUSCAS"], 0.4, "meio/saida ativa sem hit"),
 "andar_fim_meio": (["CLIP_ANDAR_FIM_NUSCAS"]+["CLIP_ENTRADA_NUSCAS","CLIP_TAUNT_NUSCAS","CLIP_DERROTA_NUSCAS","CLIP_IDLE_NUSCAS","CLIP_SAIR_GUARDA_NUSCAS"], 0.45, "meio/saida ativa sem hit"),
 "andar_fim_saida": (["CLIP_ANDAR_FIM_NUSCAS"]+["CLIP_ENTRADA_NUSCAS","CLIP_TAUNT_NUSCAS","CLIP_DERROTA_NUSCAS","CLIP_IDLE_NUSCAS","CLIP_SAIR_GUARDA_NUSCAS"], 0.7, "meio/saida ativa sem hit"),
 "corrida_inicio_meio": (["CLIP_CORRIDA_INICIO_NUSCAS"]+["CLIP_ENTRADA_NUSCAS","CLIP_TAUNT_NUSCAS","CLIP_DERROTA_NUSCAS","CLIP_IDLE_NUSCAS","CLIP_SAIR_GUARDA_NUSCAS"], 0.75, "meio/saida ativa sem hit"),
 "corrida_inicio_saida": (["CLIP_CORRIDA_INICIO_NUSCAS"]+["CLIP_ENTRADA_NUSCAS","CLIP_TAUNT_NUSCAS","CLIP_DERROTA_NUSCAS","CLIP_IDLE_NUSCAS","CLIP_SAIR_GUARDA_NUSCAS"], 0.95, "meio/saida ativa sem hit"),
 "andar_tras_meio": (["CLIP_ANDAR_TRAS_NUSCAS"]+["CLIP_ENTRADA_NUSCAS","CLIP_TAUNT_NUSCAS","CLIP_DERROTA_NUSCAS","CLIP_IDLE_NUSCAS","CLIP_SAIR_GUARDA_NUSCAS"], 0.3, "meio/saida ativa sem hit"),
 "andar_tras_saida": (["CLIP_ANDAR_TRAS_NUSCAS"]+["CLIP_ENTRADA_NUSCAS","CLIP_TAUNT_NUSCAS","CLIP_DERROTA_NUSCAS","CLIP_IDLE_NUSCAS","CLIP_SAIR_GUARDA_NUSCAS"], 0.65, "meio/saida ativa sem hit"),
 "impacto_guarda_agachado_meio": (["CLIP_IMPACTO_GUARDA_AGACHADO_NUSCAS"]+["CLIP_ENTRADA_NUSCAS","CLIP_TAUNT_NUSCAS","CLIP_DERROTA_NUSCAS","CLIP_IDLE_NUSCAS","CLIP_SAIR_GUARDA_NUSCAS"], 0.35, "meio/saida ativa sem hit"),
 "impacto_guarda_agachado_saida": (["CLIP_IMPACTO_GUARDA_AGACHADO_NUSCAS"]+["CLIP_ENTRADA_NUSCAS","CLIP_TAUNT_NUSCAS","CLIP_DERROTA_NUSCAS","CLIP_IDLE_NUSCAS","CLIP_SAIR_GUARDA_NUSCAS"], 0.65, "meio/saida ativa sem hit"),
 "derrota_meio": (["CLIP_DERROTA_NUSCAS"]+["CLIP_ENTRADA_NUSCAS","CLIP_TAUNT_NUSCAS","CLIP_DERROTA_NUSCAS","CLIP_IDLE_NUSCAS","CLIP_SAIR_GUARDA_NUSCAS"], 0.1, "meio/saida ativa sem hit"),
 "derrota_saida": (["CLIP_DERROTA_NUSCAS"]+["CLIP_ENTRADA_NUSCAS","CLIP_TAUNT_NUSCAS","CLIP_DERROTA_NUSCAS","CLIP_IDLE_NUSCAS","CLIP_SAIR_GUARDA_NUSCAS"], 0.35, "meio/saida ativa sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO25_NUSCAS_2026_12_29" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"n25_{pose}"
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
                    if "hit" in params or token.startswith(("n25_","u_b_")): continue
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
    linhas = "\n".join(f'        "n25_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.549.0 triplo25 Nuscas: canvas 520 pes na base\n"
           "    private fun fatorPoseN2520261229(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseBt2520261229(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseBt2520261229(pose) ?:\n        fatorPoseN2520261229(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"n25_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO25_BATUTA = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.549.0 triplo25 Nuscas (so nuscas; Sombra copia le a pasta nuscas)\n"
                    f"    private val POSES_PRELOAD_TRIPLO25_NUSCAS = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO24_NUSCAS +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO25_NUSCAS +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.548.0" /* TRIPLO25_BATUTA_2026_12_29'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.549.0" /* TRIPLO25_NUSCAS_2026_12_29: '
            '24 poses novas n25_* do Nuscas meio/saida/volta de giro_troca_lado/giro_muda_lado/soco_baixo/rasteira/tonto/rolamento/rec_aerea/virar_defesa/virar_corrida/pouso_andar/andar_fim/corrida_inicio/andar_tras/impacto_guarda_agachado/derrota (folhas chroma magenta da opcao D + contato triplo24, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, cabelo cacheado escuro barba cheia camiseta verde-oliva cargo preta magro sem casaco/touca/computador) canvas 520, '
            'cada uma substituindo slot blend u_b_* sem hit do clip proprio, ticks/caixas '
            'intactos (blend 33->9/942, Nuscas 576->600 poses novas); '
            'fatorPoseN2520261229 1.1818f, preload so nuscas, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, giros com perna alta le ativo, voltas le guarda, rolamento mao no chao sem bola, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.548.0 /* TRIPLO25_BATUTA_2026_12_29')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 611" in g and 'versionName = "0.548.0"' in g
    GRADLE.write_text(g.replace("versionCode = 611","versionCode = 612").replace('versionName = "0.548.0"','versionName = "0.549.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.549.0/612 trocas",len(trocas))
if __name__ == "__main__": main()
