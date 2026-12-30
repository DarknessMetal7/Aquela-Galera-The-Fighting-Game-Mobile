#!/usr/bin/env python3
"""Remapeia clips: 24 pv24_* PV substituem slot blend pv2_b_* sem hit do clip proprio/vizinho declarado, ticks/caixas intactos. Blend 6->esperado apos aplicar. Versao 0.545.0/code608 -> 0.546.0/code609. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "soco_prep": (['CLIP_SOCO_PV']+['CLIP_ENTRADA_PV','CLIP_TAUNT_PV','CLIP_VITORIA_PV','CLIP_DERROTA_PV','CLIP_ESQUIVA_PV','CLIP_ROLAMENTO_PV','CLIP_ANDAR_TRAS_PV','CLIP_APANHAR_PV','CLIP_AGACHAR_PV','CLIP_BLOQUEAR_PV','CLIP_BLOQUEAR_AGACHADO_PV','CLIP_REC_AEREA_PV','CLIP_IDLE_PV','CLIP_SAIR_GUARDA_PV'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "soco_volta": (['CLIP_SOCO_PV']+['CLIP_ENTRADA_PV','CLIP_TAUNT_PV','CLIP_VITORIA_PV','CLIP_DERROTA_PV','CLIP_ESQUIVA_PV','CLIP_ROLAMENTO_PV','CLIP_ANDAR_TRAS_PV','CLIP_APANHAR_PV','CLIP_AGACHAR_PV','CLIP_BLOQUEAR_PV','CLIP_BLOQUEAR_AGACHADO_PV','CLIP_REC_AEREA_PV','CLIP_IDLE_PV','CLIP_SAIR_GUARDA_PV'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "chute_prep": (['CLIP_CHUTE_PV']+['CLIP_ENTRADA_PV','CLIP_TAUNT_PV','CLIP_VITORIA_PV','CLIP_DERROTA_PV','CLIP_ESQUIVA_PV','CLIP_ROLAMENTO_PV','CLIP_ANDAR_TRAS_PV','CLIP_APANHAR_PV','CLIP_AGACHAR_PV','CLIP_BLOQUEAR_PV','CLIP_BLOQUEAR_AGACHADO_PV','CLIP_REC_AEREA_PV','CLIP_IDLE_PV','CLIP_SAIR_GUARDA_PV'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "chute_volta": (['CLIP_CHUTE_PV']+['CLIP_ENTRADA_PV','CLIP_TAUNT_PV','CLIP_VITORIA_PV','CLIP_DERROTA_PV','CLIP_ESQUIVA_PV','CLIP_ROLAMENTO_PV','CLIP_ANDAR_TRAS_PV','CLIP_APANHAR_PV','CLIP_AGACHAR_PV','CLIP_BLOQUEAR_PV','CLIP_BLOQUEAR_AGACHADO_PV','CLIP_REC_AEREA_PV','CLIP_IDLE_PV','CLIP_SAIR_GUARDA_PV'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "especial_prep": (['CLIP_ESPECIAL_PV']+['CLIP_ENTRADA_PV','CLIP_TAUNT_PV','CLIP_VITORIA_PV','CLIP_DERROTA_PV','CLIP_ESQUIVA_PV','CLIP_ROLAMENTO_PV','CLIP_ANDAR_TRAS_PV','CLIP_APANHAR_PV','CLIP_AGACHAR_PV','CLIP_BLOQUEAR_PV','CLIP_BLOQUEAR_AGACHADO_PV','CLIP_REC_AEREA_PV','CLIP_IDLE_PV','CLIP_SAIR_GUARDA_PV'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "especial_volta": (['CLIP_ESPECIAL_PV']+['CLIP_ENTRADA_PV','CLIP_TAUNT_PV','CLIP_VITORIA_PV','CLIP_DERROTA_PV','CLIP_ESQUIVA_PV','CLIP_ROLAMENTO_PV','CLIP_ANDAR_TRAS_PV','CLIP_APANHAR_PV','CLIP_AGACHAR_PV','CLIP_BLOQUEAR_PV','CLIP_BLOQUEAR_AGACHADO_PV','CLIP_REC_AEREA_PV','CLIP_IDLE_PV','CLIP_SAIR_GUARDA_PV'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "rasteira_prep": (['CLIP_RASTEIRA_PV']+['CLIP_ENTRADA_PV','CLIP_TAUNT_PV','CLIP_VITORIA_PV','CLIP_DERROTA_PV','CLIP_ESQUIVA_PV','CLIP_ROLAMENTO_PV','CLIP_ANDAR_TRAS_PV','CLIP_APANHAR_PV','CLIP_AGACHAR_PV','CLIP_BLOQUEAR_PV','CLIP_BLOQUEAR_AGACHADO_PV','CLIP_REC_AEREA_PV','CLIP_IDLE_PV','CLIP_SAIR_GUARDA_PV'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "rasteira_volta": (['CLIP_RASTEIRA_PV']+['CLIP_ENTRADA_PV','CLIP_TAUNT_PV','CLIP_VITORIA_PV','CLIP_DERROTA_PV','CLIP_ESQUIVA_PV','CLIP_ROLAMENTO_PV','CLIP_ANDAR_TRAS_PV','CLIP_APANHAR_PV','CLIP_AGACHAR_PV','CLIP_BLOQUEAR_PV','CLIP_BLOQUEAR_AGACHADO_PV','CLIP_REC_AEREA_PV','CLIP_IDLE_PV','CLIP_SAIR_GUARDA_PV'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "entrada_prep": (['CLIP_ENTRADA_PV']+['CLIP_ENTRADA_PV','CLIP_TAUNT_PV','CLIP_VITORIA_PV','CLIP_DERROTA_PV','CLIP_ESQUIVA_PV','CLIP_ROLAMENTO_PV','CLIP_ANDAR_TRAS_PV','CLIP_APANHAR_PV','CLIP_AGACHAR_PV','CLIP_BLOQUEAR_PV','CLIP_BLOQUEAR_AGACHADO_PV','CLIP_REC_AEREA_PV','CLIP_IDLE_PV','CLIP_SAIR_GUARDA_PV'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "entrada_volta": (['CLIP_ENTRADA_PV']+['CLIP_ENTRADA_PV','CLIP_TAUNT_PV','CLIP_VITORIA_PV','CLIP_DERROTA_PV','CLIP_ESQUIVA_PV','CLIP_ROLAMENTO_PV','CLIP_ANDAR_TRAS_PV','CLIP_APANHAR_PV','CLIP_AGACHAR_PV','CLIP_BLOQUEAR_PV','CLIP_BLOQUEAR_AGACHADO_PV','CLIP_REC_AEREA_PV','CLIP_IDLE_PV','CLIP_SAIR_GUARDA_PV'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "taunt_prep": (['CLIP_TAUNT_PV']+['CLIP_ENTRADA_PV','CLIP_TAUNT_PV','CLIP_VITORIA_PV','CLIP_DERROTA_PV','CLIP_ESQUIVA_PV','CLIP_ROLAMENTO_PV','CLIP_ANDAR_TRAS_PV','CLIP_APANHAR_PV','CLIP_AGACHAR_PV','CLIP_BLOQUEAR_PV','CLIP_BLOQUEAR_AGACHADO_PV','CLIP_REC_AEREA_PV','CLIP_IDLE_PV','CLIP_SAIR_GUARDA_PV'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "taunt_volta": (['CLIP_TAUNT_PV']+['CLIP_ENTRADA_PV','CLIP_TAUNT_PV','CLIP_VITORIA_PV','CLIP_DERROTA_PV','CLIP_ESQUIVA_PV','CLIP_ROLAMENTO_PV','CLIP_ANDAR_TRAS_PV','CLIP_APANHAR_PV','CLIP_AGACHAR_PV','CLIP_BLOQUEAR_PV','CLIP_BLOQUEAR_AGACHADO_PV','CLIP_REC_AEREA_PV','CLIP_IDLE_PV','CLIP_SAIR_GUARDA_PV'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "max_prep": (['CLIP_MAX_PV']+['CLIP_ENTRADA_PV','CLIP_TAUNT_PV','CLIP_VITORIA_PV','CLIP_DERROTA_PV','CLIP_ESQUIVA_PV','CLIP_ROLAMENTO_PV','CLIP_ANDAR_TRAS_PV','CLIP_APANHAR_PV','CLIP_AGACHAR_PV','CLIP_BLOQUEAR_PV','CLIP_BLOQUEAR_AGACHADO_PV','CLIP_REC_AEREA_PV','CLIP_IDLE_PV','CLIP_SAIR_GUARDA_PV'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "max_volta": (['CLIP_MAX_PV']+['CLIP_ENTRADA_PV','CLIP_TAUNT_PV','CLIP_VITORIA_PV','CLIP_DERROTA_PV','CLIP_ESQUIVA_PV','CLIP_ROLAMENTO_PV','CLIP_ANDAR_TRAS_PV','CLIP_APANHAR_PV','CLIP_AGACHAR_PV','CLIP_BLOQUEAR_PV','CLIP_BLOQUEAR_AGACHADO_PV','CLIP_REC_AEREA_PV','CLIP_IDLE_PV','CLIP_SAIR_GUARDA_PV'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "andar_prep": (['CLIP_ANDAR_PV']+['CLIP_ENTRADA_PV','CLIP_TAUNT_PV','CLIP_VITORIA_PV','CLIP_DERROTA_PV','CLIP_ESQUIVA_PV','CLIP_ROLAMENTO_PV','CLIP_ANDAR_TRAS_PV','CLIP_APANHAR_PV','CLIP_AGACHAR_PV','CLIP_BLOQUEAR_PV','CLIP_BLOQUEAR_AGACHADO_PV','CLIP_REC_AEREA_PV','CLIP_IDLE_PV','CLIP_SAIR_GUARDA_PV'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "andar_volta": (['CLIP_ANDAR_PV']+['CLIP_ENTRADA_PV','CLIP_TAUNT_PV','CLIP_VITORIA_PV','CLIP_DERROTA_PV','CLIP_ESQUIVA_PV','CLIP_ROLAMENTO_PV','CLIP_ANDAR_TRAS_PV','CLIP_APANHAR_PV','CLIP_AGACHAR_PV','CLIP_BLOQUEAR_PV','CLIP_BLOQUEAR_AGACHADO_PV','CLIP_REC_AEREA_PV','CLIP_IDLE_PV','CLIP_SAIR_GUARDA_PV'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "correr_prep": (['CLIP_CORRER_PV']+['CLIP_ENTRADA_PV','CLIP_TAUNT_PV','CLIP_VITORIA_PV','CLIP_DERROTA_PV','CLIP_ESQUIVA_PV','CLIP_ROLAMENTO_PV','CLIP_ANDAR_TRAS_PV','CLIP_APANHAR_PV','CLIP_AGACHAR_PV','CLIP_BLOQUEAR_PV','CLIP_BLOQUEAR_AGACHADO_PV','CLIP_REC_AEREA_PV','CLIP_IDLE_PV','CLIP_SAIR_GUARDA_PV'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "correr_volta": (['CLIP_CORRER_PV']+['CLIP_ENTRADA_PV','CLIP_TAUNT_PV','CLIP_VITORIA_PV','CLIP_DERROTA_PV','CLIP_ESQUIVA_PV','CLIP_ROLAMENTO_PV','CLIP_ANDAR_TRAS_PV','CLIP_APANHAR_PV','CLIP_AGACHAR_PV','CLIP_BLOQUEAR_PV','CLIP_BLOQUEAR_AGACHADO_PV','CLIP_REC_AEREA_PV','CLIP_IDLE_PV','CLIP_SAIR_GUARDA_PV'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "pular_prep": (['CLIP_PULAR_PV']+['CLIP_ENTRADA_PV','CLIP_TAUNT_PV','CLIP_VITORIA_PV','CLIP_DERROTA_PV','CLIP_ESQUIVA_PV','CLIP_ROLAMENTO_PV','CLIP_ANDAR_TRAS_PV','CLIP_APANHAR_PV','CLIP_AGACHAR_PV','CLIP_BLOQUEAR_PV','CLIP_BLOQUEAR_AGACHADO_PV','CLIP_REC_AEREA_PV','CLIP_IDLE_PV','CLIP_SAIR_GUARDA_PV'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "pular_volta": (['CLIP_PULAR_PV']+['CLIP_ENTRADA_PV','CLIP_TAUNT_PV','CLIP_VITORIA_PV','CLIP_DERROTA_PV','CLIP_ESQUIVA_PV','CLIP_ROLAMENTO_PV','CLIP_ANDAR_TRAS_PV','CLIP_APANHAR_PV','CLIP_AGACHAR_PV','CLIP_BLOQUEAR_PV','CLIP_BLOQUEAR_AGACHADO_PV','CLIP_REC_AEREA_PV','CLIP_IDLE_PV','CLIP_SAIR_GUARDA_PV'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "apanhar_prep": (['CLIP_APANHAR_PV']+['CLIP_ENTRADA_PV','CLIP_TAUNT_PV','CLIP_VITORIA_PV','CLIP_DERROTA_PV','CLIP_ESQUIVA_PV','CLIP_ROLAMENTO_PV','CLIP_ANDAR_TRAS_PV','CLIP_APANHAR_PV','CLIP_AGACHAR_PV','CLIP_BLOQUEAR_PV','CLIP_BLOQUEAR_AGACHADO_PV','CLIP_REC_AEREA_PV','CLIP_IDLE_PV','CLIP_SAIR_GUARDA_PV'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "apanhar_volta": (['CLIP_APANHAR_PV']+['CLIP_ENTRADA_PV','CLIP_TAUNT_PV','CLIP_VITORIA_PV','CLIP_DERROTA_PV','CLIP_ESQUIVA_PV','CLIP_ROLAMENTO_PV','CLIP_ANDAR_TRAS_PV','CLIP_APANHAR_PV','CLIP_AGACHAR_PV','CLIP_BLOQUEAR_PV','CLIP_BLOQUEAR_AGACHADO_PV','CLIP_REC_AEREA_PV','CLIP_IDLE_PV','CLIP_SAIR_GUARDA_PV'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "esquiva_prep": (['CLIP_ESQUIVA_PV']+['CLIP_ENTRADA_PV','CLIP_TAUNT_PV','CLIP_VITORIA_PV','CLIP_DERROTA_PV','CLIP_ESQUIVA_PV','CLIP_ROLAMENTO_PV','CLIP_ANDAR_TRAS_PV','CLIP_APANHAR_PV','CLIP_AGACHAR_PV','CLIP_BLOQUEAR_PV','CLIP_BLOQUEAR_AGACHADO_PV','CLIP_REC_AEREA_PV','CLIP_IDLE_PV','CLIP_SAIR_GUARDA_PV'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "esquiva_volta": (['CLIP_ESQUIVA_PV']+['CLIP_ENTRADA_PV','CLIP_TAUNT_PV','CLIP_VITORIA_PV','CLIP_DERROTA_PV','CLIP_ESQUIVA_PV','CLIP_ROLAMENTO_PV','CLIP_ANDAR_TRAS_PV','CLIP_APANHAR_PV','CLIP_AGACHAR_PV','CLIP_BLOQUEAR_PV','CLIP_BLOQUEAR_AGACHADO_PV','CLIP_REC_AEREA_PV','CLIP_IDLE_PV','CLIP_SAIR_GUARDA_PV'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO24_PV_2026_12_29" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"pv24_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("pv2_b_") or "hit" in params: continue
                pos = ini + fm.start(1)
                if pos in usados: continue
                esc = re.search(r'escY = ([\d.]+)f', params)
                dist = abs(float(esc.group(1))-1) if esc else .05
                cand.append((dist+abs(i/max(1,len(frames)-1)-frac_alvo)*.5, pos, token, cname, i))
            if cand:
                cand.sort(); achou = cand[0]; break
        if not achou:
            # blend esgotado: referencia repetida sem hit no clip proprio/vizinho
            from collections import Counter
            for cname in candidatos:
                if cname not in clips: continue
                ini, fim = clips[cname]
                frames = list(frame_re.finditer(kt[ini:fim]))
                cont = Counter(fm.group(1) for fm in frames)
                cand = []
                for i, fm in enumerate(frames):
                    token, params = fm.group(1), fm.group(3)
                    if "hit" in params or token.startswith(("pv24_","pv2_b_")): continue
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
    linhas = "\n".join(f'        "pv24_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.546.0 triplo24 PV: canvas 520 pes na base\n"
           "    private fun fatorPosePv2420261229(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseJ2420261229(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseJ2420261229(pose) ?:\n        fatorPosePv2420261229(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"pv24_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO23_PV = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.546.0 triplo24 PV (so pv; Sombra copia le a pasta pv)\n"
                    f"    private val POSES_PRELOAD_TRIPLO24_PV = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO23_PV +\n                        POSES_PRELOAD_TRIPLO23 +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO23_PV +\n                        POSES_PRELOAD_TRIPLO24_PV +\n                        POSES_PRELOAD_TRIPLO23 +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.545.0" /* TRIPLO24_JAO_2026_12_29'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.546.0" /* TRIPLO24_PV_2026_12_29: '
            '24 poses novas pv24_* do PV Pvoi preparacao/volta de soco/chute/especial/rasteira/entrada/taunt/max/andar/correr/pular/apanhar/esquiva (folhas chroma magenta da direcao aprovada 2026-12-24 + contato triplo23, magro nao musculoso bracos finos degrade bigode fino cavanhaque curto tatuagens corrente dourada camiseta bege calca verde escura botas pretas, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend pv2_b_* sem hit do clip proprio/vizinho declarado, ticks/caixas '
            'intactos (blend 6->5/942 (1 slot blend + 23 referencia repetida sem hit; blend restante em MAX/UNICO), PV 552->576 poses novas); '
            'fatorPosePv2420261229 1.1818f, preload so pv, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, especial/max aura grande, taunt apontando dedo, apanhar cabeca pra tras, voltas le guarda, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.545.0 /* TRIPLO24_JAO_2026_12_29')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 608" in g and 'versionName = "0.545.0"' in g
    GRADLE.write_text(g.replace('versionCode = 608','versionCode = 609').replace('versionName = "0.545.0"','versionName = "0.546.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.546.0/609 trocas",len(trocas), "blend", kt.count('QuadroAnim("pv2_b_'))
if __name__ == "__main__": main()
