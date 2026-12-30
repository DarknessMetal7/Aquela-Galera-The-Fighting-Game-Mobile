#!/usr/bin/env python3
"""Remapeia clips: 24 mu22_* Mushi substituem referencia repetida sem hit (derivados zerados) do clip proprio/vizinho declarado, ticks/caixas intactos. Blend 0->0/912. Versao 0.518.0/code581 -> 0.519.0/code582. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "virar_defesa_prep": (['CLIP_VIRAR_DEFESA_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "virar_defesa_volta": (['CLIP_VIRAR_DEFESA_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "cair_prep": (['CLIP_CAIR_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "cair_volta": (['CLIP_CAIR_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "levantar_prep": (['CLIP_LEVANTAR_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "levantar_volta": (['CLIP_LEVANTAR_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "tonto_prep": (['CLIP_TONTO_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "tonto_volta": (['CLIP_TONTO_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "virar_agachado_prep": (['CLIP_VIRAR_AGACHADO_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "virar_agachado_volta": (['CLIP_VIRAR_AGACHADO_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "pouso_prep": (['CLIP_POUSO_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "pouso_volta": (['CLIP_POUSO_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "pouso_corrida_prep": (['CLIP_POUSO_CORRIDA_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "pouso_corrida_volta": (['CLIP_POUSO_CORRIDA_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "pouso_andar_prep": (['CLIP_POUSO_ANDAR_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "pouso_andar_volta": (['CLIP_POUSO_ANDAR_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "pouso_agachado_prep": (['CLIP_POUSO_AGACHADO_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "pouso_agachado_volta": (['CLIP_POUSO_AGACHADO_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "entrar_guarda_prep": (['CLIP_ENTRAR_GUARDA_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "entrar_guarda_volta": (['CLIP_ENTRAR_GUARDA_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "sair_guarda_passo_prep": (['CLIP_SAIR_GUARDA_PASSO_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "sair_guarda_passo_volta": (['CLIP_SAIR_GUARDA_PASSO_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "entrar_guarda_agachado_prep": (['CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "entrar_guarda_agachado_volta": (['CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO22_MUSHI_2026_12_29" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"mu22_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("m2_b_") or "hit" in params: continue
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
                    if "hit" in params or token.startswith(("mu22_","m2_b_")): continue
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
    linhas = "\n".join(f'        "mu22_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.519.0 triplo22 Mushi: canvas 520 pes na base\n"
           "    private fun fatorPoseMu2220261229(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseP2220261229(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseP2220261229(pose) ?:\n        fatorPoseMu2220261229(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"mu22_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO21_MUSHI = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.519.0 triplo22 Mushi (so mushi; Sombra copia le a pasta mushi)\n"
                    f"    private val POSES_PRELOAD_TRIPLO22_MUSHI = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO21_MUSHI +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO22_MUSHI +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.518.0" /* TRIPLO22_PIU_2026_12_29'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.519.0" /* TRIPLO22_MUSHI_2026_12_29: '
            '24 poses novas mu22_* do Mushi preparacao/volta de virar_defesa/cair/levantar/tonto/virar_agachado/pouso/pouso_corrida/pouso_andar/pouso_agachado/entrar_guarda/sair_guarda_passo/entrar_guarda_agachado (folhas chroma magenta da opcao E + contato triplo21, camiseta vermelha cargo cinza-escuro tenis azul sem avental/raio azul, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo referencia repetida sem hit (derivados zerados) do clip proprio/vizinho declarado, ticks/caixas '
            'intactos (blend 0->0/912, Mushi 480->504 poses novas); '
            'fatorPoseMu2220261229 1.1818f, preload so mushi, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, cair diagonal, levantar ajoelhado, tonto estrelas, pouso_corrida no ar, entrar_guarda palma aberta, voltas le guarda, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.518.0 /* TRIPLO22_PIU_2026_12_29')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 581" in g and 'versionName = "0.518.0"' in g
    GRADLE.write_text(g.replace('versionCode = 581','versionCode = 582').replace('versionName = "0.518.0"','versionName = "0.519.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.519.0/582 trocas",len(trocas))
if __name__ == "__main__": main()
