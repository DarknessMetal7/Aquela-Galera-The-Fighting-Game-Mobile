#!/usr/bin/env python3
"""Remapeia clips: 24 a26_* Alex, 1 ultimo blend a_b_* + 23 referencia repetida sem hit, ticks/caixas intactos. Blend 1->0/942. Versao 0.558.0/code621 -> 0.559.0/code622. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "entrada_prep": (['CLIP_ENTRADA_ALEX']+['CLIP_ENTRADA_ALEX','CLIP_TAUNT_ALEX','CLIP_DERROTA_ALEX','CLIP_IDLE_ALEX','CLIP_SAIR_GUARDA_ALEX','CLIP_VITORIA_ALEX','CLIP_ESQUIVA_ALEX'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "entrada_volta": (['CLIP_ENTRADA_ALEX']+['CLIP_ENTRADA_ALEX','CLIP_TAUNT_ALEX','CLIP_DERROTA_ALEX','CLIP_IDLE_ALEX','CLIP_SAIR_GUARDA_ALEX','CLIP_VITORIA_ALEX','CLIP_ESQUIVA_ALEX'], 0.85, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "taunt_prep": (['CLIP_TAUNT_ALEX']+['CLIP_ENTRADA_ALEX','CLIP_TAUNT_ALEX','CLIP_DERROTA_ALEX','CLIP_IDLE_ALEX','CLIP_SAIR_GUARDA_ALEX','CLIP_VITORIA_ALEX','CLIP_ESQUIVA_ALEX'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "taunt_volta": (['CLIP_TAUNT_ALEX']+['CLIP_ENTRADA_ALEX','CLIP_TAUNT_ALEX','CLIP_DERROTA_ALEX','CLIP_IDLE_ALEX','CLIP_SAIR_GUARDA_ALEX','CLIP_VITORIA_ALEX','CLIP_ESQUIVA_ALEX'], 0.85, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "max_prep": (['CLIP_MAX_ALEX']+['CLIP_ENTRADA_ALEX','CLIP_TAUNT_ALEX','CLIP_DERROTA_ALEX','CLIP_IDLE_ALEX','CLIP_SAIR_GUARDA_ALEX','CLIP_VITORIA_ALEX','CLIP_ESQUIVA_ALEX'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "max_volta": (['CLIP_MAX_ALEX']+['CLIP_ENTRADA_ALEX','CLIP_TAUNT_ALEX','CLIP_DERROTA_ALEX','CLIP_IDLE_ALEX','CLIP_SAIR_GUARDA_ALEX','CLIP_VITORIA_ALEX','CLIP_ESQUIVA_ALEX'], 0.85, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "andar_prep": (['CLIP_ANDAR_ALEX']+['CLIP_ENTRADA_ALEX','CLIP_TAUNT_ALEX','CLIP_DERROTA_ALEX','CLIP_IDLE_ALEX','CLIP_SAIR_GUARDA_ALEX','CLIP_VITORIA_ALEX','CLIP_ESQUIVA_ALEX'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "correr_prep": (['CLIP_CORRER_ALEX']+['CLIP_ENTRADA_ALEX','CLIP_TAUNT_ALEX','CLIP_DERROTA_ALEX','CLIP_IDLE_ALEX','CLIP_SAIR_GUARDA_ALEX','CLIP_VITORIA_ALEX','CLIP_ESQUIVA_ALEX'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "pular_prep": (['CLIP_PULAR_ALEX']+['CLIP_ENTRADA_ALEX','CLIP_TAUNT_ALEX','CLIP_DERROTA_ALEX','CLIP_IDLE_ALEX','CLIP_SAIR_GUARDA_ALEX','CLIP_VITORIA_ALEX','CLIP_ESQUIVA_ALEX'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "apanhar_prep": (['CLIP_APANHAR_ALEX']+['CLIP_ENTRADA_ALEX','CLIP_TAUNT_ALEX','CLIP_DERROTA_ALEX','CLIP_IDLE_ALEX','CLIP_SAIR_GUARDA_ALEX','CLIP_VITORIA_ALEX','CLIP_ESQUIVA_ALEX'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "esquiva_prep": (['CLIP_ESQUIVA_ALEX']+['CLIP_ENTRADA_ALEX','CLIP_TAUNT_ALEX','CLIP_DERROTA_ALEX','CLIP_IDLE_ALEX','CLIP_SAIR_GUARDA_ALEX','CLIP_VITORIA_ALEX','CLIP_ESQUIVA_ALEX'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "vitoria_prep": (['CLIP_VITORIA_ALEX']+['CLIP_ENTRADA_ALEX','CLIP_TAUNT_ALEX','CLIP_DERROTA_ALEX','CLIP_IDLE_ALEX','CLIP_SAIR_GUARDA_ALEX','CLIP_VITORIA_ALEX','CLIP_ESQUIVA_ALEX'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "impacto_guarda_agachado_prep": (['CLIP_IMPACTO_GUARDA_AGACHADO_ALEX']+['CLIP_ENTRADA_ALEX','CLIP_TAUNT_ALEX','CLIP_DERROTA_ALEX','CLIP_IDLE_ALEX','CLIP_SAIR_GUARDA_ALEX','CLIP_VITORIA_ALEX','CLIP_ESQUIVA_ALEX'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "soco_preciso_prep": (['CLIP_ALEX_SOCO_PRECISO']+['CLIP_ENTRADA_ALEX','CLIP_TAUNT_ALEX','CLIP_DERROTA_ALEX','CLIP_IDLE_ALEX','CLIP_SAIR_GUARDA_ALEX','CLIP_VITORIA_ALEX','CLIP_ESQUIVA_ALEX'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "chute_aereo_prep": (['CLIP_ALEX_CHUTE_AEREO']+['CLIP_ENTRADA_ALEX','CLIP_TAUNT_ALEX','CLIP_DERROTA_ALEX','CLIP_IDLE_ALEX','CLIP_SAIR_GUARDA_ALEX','CLIP_VITORIA_ALEX','CLIP_ESQUIVA_ALEX'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "empurrao_cd_prep": (['CLIP_ALEX_EMPURRAO_CD']+['CLIP_ENTRADA_ALEX','CLIP_TAUNT_ALEX','CLIP_DERROTA_ALEX','CLIP_IDLE_ALEX','CLIP_SAIR_GUARDA_ALEX','CLIP_VITORIA_ALEX','CLIP_ESQUIVA_ALEX'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "sumico_costas_prep": (['CLIP_ALEX_SUMICO_COSTAS']+['CLIP_ENTRADA_ALEX','CLIP_TAUNT_ALEX','CLIP_DERROTA_ALEX','CLIP_IDLE_ALEX','CLIP_SAIR_GUARDA_ALEX','CLIP_VITORIA_ALEX','CLIP_ESQUIVA_ALEX'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "avanco_rapido_prep": (['CLIP_ALEX_AVANCO_RAPIDO']+['CLIP_ENTRADA_ALEX','CLIP_TAUNT_ALEX','CLIP_DERROTA_ALEX','CLIP_IDLE_ALEX','CLIP_SAIR_GUARDA_ALEX','CLIP_VITORIA_ALEX','CLIP_ESQUIVA_ALEX'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "sumico_curto_prep": (['CLIP_ALEX_SUMICO_CURTO']+['CLIP_ENTRADA_ALEX','CLIP_TAUNT_ALEX','CLIP_DERROTA_ALEX','CLIP_IDLE_ALEX','CLIP_SAIR_GUARDA_ALEX','CLIP_VITORIA_ALEX','CLIP_ESQUIVA_ALEX'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "corte_costas_volta": (['CLIP_ALEX_CORTE_COSTAS']+['CLIP_ENTRADA_ALEX','CLIP_TAUNT_ALEX','CLIP_DERROTA_ALEX','CLIP_IDLE_ALEX','CLIP_SAIR_GUARDA_ALEX','CLIP_VITORIA_ALEX','CLIP_ESQUIVA_ALEX'], 0.85, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "dash_frente_prep": (['CLIP_DASH_FRENTE_ALEX']+['CLIP_ENTRADA_ALEX','CLIP_TAUNT_ALEX','CLIP_DERROTA_ALEX','CLIP_IDLE_ALEX','CLIP_SAIR_GUARDA_ALEX','CLIP_VITORIA_ALEX','CLIP_ESQUIVA_ALEX'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "dash_tras_prep": (['CLIP_DASH_TRAS_ALEX']+['CLIP_ENTRADA_ALEX','CLIP_TAUNT_ALEX','CLIP_DERROTA_ALEX','CLIP_IDLE_ALEX','CLIP_SAIR_GUARDA_ALEX','CLIP_VITORIA_ALEX','CLIP_ESQUIVA_ALEX'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "freada_prep": (['CLIP_FREDA_ALEX']+['CLIP_ENTRADA_ALEX','CLIP_TAUNT_ALEX','CLIP_DERROTA_ALEX','CLIP_IDLE_ALEX','CLIP_SAIR_GUARDA_ALEX','CLIP_VITORIA_ALEX','CLIP_ESQUIVA_ALEX'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "pre_pulo_prep": (['CLIP_PRE_PULO_ALEX']+['CLIP_ENTRADA_ALEX','CLIP_TAUNT_ALEX','CLIP_DERROTA_ALEX','CLIP_IDLE_ALEX','CLIP_SAIR_GUARDA_ALEX','CLIP_VITORIA_ALEX','CLIP_ESQUIVA_ALEX'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO26_ALEX_2026_12_29" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"a26_{pose}"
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
                    if "hit" in params or token.startswith(("n26_","a_b_")): continue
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
    linhas = "\n".join(f'        "a26_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.559.0 triplo26 Alex: canvas 520 pes na base\n"
           "    private fun fatorPoseA2620261229(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseN2620261229(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseN2620261229(pose) ?:\n        fatorPoseA2620261229(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"a26_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO25_ALEX = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.559.0 triplo26 Alex (so alex; Sombra copia le a pasta alex)\n"
                    f"    private val POSES_PRELOAD_TRIPLO26_ALEX = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO25_ALEX +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO26_ALEX +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.558.0" /* TRIPLO26_NUSCAS_2026_12_29'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.559.0" /* TRIPLO26_ALEX_2026_12_29: '
            '24 poses novas a26_* do Alex prep/volta de entrada/taunt/max/andar/correr/pular/apanhar/esquiva/vitoria/impacto_guarda_agachado/soco_preciso/chute_aereo/empurrao_cd/sumico_costas/avanco_rapido/sumico_curto/corte_costas/dash_frente/dash_tras/freada/pre_pulo (folhas chroma magenta da opcao D + contato triplo25, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, cabelo cacheado escuro barba cheia camiseta verde-oliva cargo preta magro sem casaco/touca/computador) canvas 520, '
            '1 substituindo o ultimo slot blend a_b_* sem hit + 23 referencia repetida sem hit onde blend esgotou, ticks/caixas '
            'intactos (blend 1->0/942 derivados zerados, Alex 600->624 poses novas); '
            'fatorPoseA2620261229 1.1818f, preload so alex, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, sorriso largo, taunt_prep palma aberta, voltas le guarda, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.558.0 /* TRIPLO26_NUSCAS_2026_12_29')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 621" in g and 'versionName = "0.558.0"' in g
    GRADLE.write_text(g.replace("versionCode = 621","versionCode = 622").replace('versionName = "0.558.0"','versionName = "0.559.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.559.0/622 trocas",len(trocas))
if __name__ == "__main__": main()
