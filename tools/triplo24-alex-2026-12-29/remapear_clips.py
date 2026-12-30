#!/usr/bin/env python3
"""Remapeia clips: 24 a24_* Alex substituem slot blend a_b_* sem hit
do clip do golpe, ticks/caixas intactos. Blend 49->25/942 (entrada/andar
so 1 slot cada: volta no blend do vizinho DERROTA declarado).
Versao 0.538.0/code601 -> 0.539.0/code602. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
VIZ=["CLIP_ENTRADA_ALEX","CLIP_TAUNT_ALEX","CLIP_DERROTA_ALEX","CLIP_IDLE_ALEX","CLIP_SAIR_GUARDA_ALEX"]
def _m(clip,frac): return ([clip]+VIZ, frac, "preparacao ativa sem hit" if frac<0.5 else "volta ativa sem hit")
MAPA = {
 "avanco_baixo_forte_prep": _m("CLIP_ALEX_AVANCO_BAIXO_FORTE",0.15),
 "avanco_baixo_forte_volta": _m("CLIP_ALEX_AVANCO_BAIXO_FORTE",0.9),
 "chute_baixo_prep": _m("CLIP_ALEX_CHUTE_BAIXO",0.15),
 "chute_baixo_volta": _m("CLIP_ALEX_CHUTE_BAIXO",0.9),
 "soco_aereo_prep": _m("CLIP_ALEX_SOCO_AEREO",0.15),
 "soco_aereo_volta": _m("CLIP_ALEX_SOCO_AEREO",0.9),
 "apanhar_prep": _m("CLIP_APANHAR_ALEX",0.15),
 "apanhar_volta": _m("CLIP_APANHAR_ALEX",0.9),
 "tonto_prep": _m("CLIP_TONTO_ALEX",0.15),
 "tonto_volta": _m("CLIP_TONTO_ALEX",0.9),
 "derrota_prep": _m("CLIP_DERROTA_ALEX",0.15),
 "derrota_volta": _m("CLIP_DERROTA_ALEX",0.9),
 "impacto_guarda_agachado_prep": _m("CLIP_IMPACTO_GUARDA_AGACHADO_ALEX",0.15),
 "impacto_guarda_agachado_volta": _m("CLIP_IMPACTO_GUARDA_AGACHADO_ALEX",0.9),
 "pular_prep": _m("CLIP_PULAR_ALEX",0.15),
 "pular_volta": _m("CLIP_PULAR_ALEX",0.9),
 "virar_corrida_prep": _m("CLIP_VIRAR_CORRIDA_ALEX",0.15),
 "virar_corrida_volta": _m("CLIP_VIRAR_CORRIDA_ALEX",0.9),
 "andar_fim_prep": _m("CLIP_ANDAR_FIM_ALEX",0.15),
 "andar_fim_volta": _m("CLIP_ANDAR_FIM_ALEX",0.9),
 "entrada_prep": _m("CLIP_ENTRADA_ALEX",0.15),
 "entrada_volta": _m("CLIP_ENTRADA_ALEX",0.9),
 "andar_prep": _m("CLIP_ANDAR_ALEX",0.15),
 "andar_volta": _m("CLIP_ANDAR_ALEX",0.9),
}
def main():
    kt = KT.read_text()
    if "TRIPLO24_ALEX_2026_12_29" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"a24_{pose}"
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
                    if "hit" in params or token.startswith(("a24_","a_b_")): continue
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
    linhas = "\n".join(f'        "a24_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.539.0 triplo24 Alex: canvas 520 pes na base\n"
           "    private fun fatorPoseA2420261229(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseN2420261229(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseN2420261229(pose) ?:\n        fatorPoseA2420261229(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"a24_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO24_NUSCAS = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.539.0 triplo24 Alex (so alex; Sombra copia le a pasta alex)\n"
                    f"    private val POSES_PRELOAD_TRIPLO24_ALEX = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO23_ALEX +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO24_ALEX +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.538.0" /* TRIPLO24_NUSCAS_2026_12_29'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.539.0" /* TRIPLO24_ALEX_2026_12_29: '
            '24 poses novas a24_* do Alex preparacao/volta de avanco_baixo_forte/chute_baixo/soco_aereo/apanhar/tonto/derrota/impacto_guarda_agachado/pular/virar_corrida/andar_fim/entrada/andar (folhas chroma magenta da opcao D + contato triplo23, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, careca bandana azul royal camiseta preta cargo azul royal munhequeiras pretas nao musculoso) canvas 520, '
            'cada uma substituindo slot blend a_b_* sem hit do clip proprio (entrada/andar volta no blend do vizinho DERROTA declarado), ticks/caixas '
            'intactos (blend 49->25/942, Alex 552->576 poses novas); '
            'fatorPoseA2420261229 1.1818f, preload so alex, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, sorriso largo, voltas le guarda, chute_baixo_prep joelho alto, soco_aereo_prep no ar, apanhar_prep palma aberta, tonto maos na cabeca, derrota ajoelhado, entrada_prep apontando dedo, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.538.0 /* TRIPLO24_NUSCAS_2026_12_29')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 601" in g and 'versionName = "0.538.0"' in g
    GRADLE.write_text(g.replace("versionCode = 601","versionCode = 602").replace('versionName = "0.538.0"','versionName = "0.539.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.539.0/602 trocas",len(trocas))
if __name__ == "__main__": main()
