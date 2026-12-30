#!/usr/bin/env python3
"""Remapeia clips: 24 mu12_* Mushi substituem slot blend m2_b_* sem hit
do clip do golpe/vizinho declarado, ticks/caixas intactos. Blend 185->161/912.
Versao 0.408.0/471 -> 0.409.0/472. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "palma_prep": (['CLIP_BLOQUEAR_MUSHI'], 0.15, "vizinho declarado palma sem blend proprio preparacao/volta ativa sem hit"),
 "palma_volta": (['CLIP_BLOQUEAR_MUSHI'], 0.9, "vizinho declarado palma sem blend proprio preparacao/volta ativa sem hit"),
 "palma_baixa_prep": (['CLIP_MUSHI_PALMA_BAIXA', 'CLIP_AGACHAR_MUSHI'], 0.15, " preparacao/volta ativa sem hit"),
 "palma_baixa_volta": (['CLIP_MUSHI_PALMA_BAIXA', 'CLIP_AGACHAR_MUSHI'], 0.9, " preparacao/volta ativa sem hit"),
 "chute_prep": (['CLIP_MUSHI_CHUTE_JUDO'], 0.15, " preparacao/volta ativa sem hit"),
 "chute_volta": (['CLIP_MUSHI_CHUTE_JUDO'], 0.9, " preparacao/volta ativa sem hit"),
 "rasteira_prep": (['CLIP_MUSHI_RASTEIRA_JUDO'], 0.15, " preparacao/volta ativa sem hit"),
 "rasteira_volta": (['CLIP_MUSHI_RASTEIRA_JUDO'], 0.9, " preparacao/volta ativa sem hit"),
 "agarrao_prep": (['CLIP_ENTRADA_MUSHI'], 0.15, "vizinho declarado agarrao sem blend proprio preparacao/volta ativa sem hit"),
 "agarrao_volta": (['CLIP_ENTRADA_MUSHI'], 0.9, "vizinho declarado agarrao sem blend proprio preparacao/volta ativa sem hit"),
 "projecao_prep": (['CLIP_MUSHI_PROJECAO', 'CLIP_ENTRADA_MUSHI'], 0.15, " preparacao/volta ativa sem hit"),
 "projecao_volta": (['CLIP_MUSHI_PROJECAO', 'CLIP_ENTRADA_MUSHI'], 0.9, " preparacao/volta ativa sem hit"),
 "avanco_prep": (['CLIP_CORRER_MUSHI'], 0.15, "vizinho declarado avanco sem blend proprio preparacao/volta ativa sem hit"),
 "avanco_volta": (['CLIP_CORRER_MUSHI'], 0.9, "vizinho declarado avanco sem blend proprio preparacao/volta ativa sem hit"),
 "judo_longe_prep": (['CLIP_ANDAR_MUSHI'], 0.15, "vizinho declarado judo longe sem blend proprio preparacao/volta ativa sem hit"),
 "judo_longe_volta": (['CLIP_ANDAR_MUSHI'], 0.9, "vizinho declarado judo longe sem blend proprio preparacao/volta ativa sem hit"),
 "contra_prep": (['CLIP_IMPACTO_GUARDA_MUSHI'], 0.15, "vizinho declarado contra sem blend proprio preparacao/volta ativa sem hit"),
 "contra_volta": (['CLIP_IMPACTO_GUARDA_MUSHI'], 0.9, "vizinho declarado contra sem blend proprio preparacao/volta ativa sem hit"),
 "queda_prep": (['CLIP_MUSHI_QUEDA_PESADA', 'CLIP_CAIR_MUSHI'], 0.15, " preparacao/volta ativa sem hit"),
 "queda_volta": (['CLIP_MUSHI_QUEDA_PESADA', 'CLIP_CAIR_MUSHI'], 0.9, " preparacao/volta ativa sem hit"),
 "max_prep": (['CLIP_MAX_MUSHI'], 0.15, " preparacao/volta ativa sem hit"),
 "max_volta": (['CLIP_MAX_MUSHI'], 0.9, " preparacao/volta ativa sem hit"),
 "empurrao_prep": (['CLIP_MUSHI_EMPURRAO_CD'], 0.15, " preparacao/volta ativa sem hit"),
 "empurrao_volta": (['CLIP_MUSHI_EMPURRAO_CD'], 0.9, " preparacao/volta ativa sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO12_MUSHI_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"mu12_{pose}"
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
        if not achou: raise SystemExit(f"SEM SLOT {pose}")
        _, pos, token, cname, idx = achou; usados.add(pos)
        trocas.append((pos, token, alvo, cname, idx, ressalva))
    for pos, token, alvo, *_ in sorted(trocas, reverse=True):
        assert kt[pos:pos+len(token)] == token
        kt = kt[:pos]+alvo+kt[pos+len(token):]
    poses = [i["pose"] for i in MAN["poses"]]
    linhas = "\n".join(f'        "mu12_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.409.0 triplo12 Mushi: canvas 520 pes na base\n"
           "    private fun fatorPoseMu1220261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseP1220261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseP1220261228(pose) ?:\n        fatorPoseMu1220261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"mu12_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO12_PIU = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.409.0 triplo12 Mushi (so piu; Sombra copia le a pasta piu)\n"
                    f"    private val POSES_PRELOAD_TRIPLO12_MUSHI = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO11_MUSHI +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO12_MUSHI +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.408.0" /* TRIPLO12_PIU_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.409.0" /* TRIPLO12_MUSHI_2026_12_28: '
            '24 poses novas mu12_* do Mushi preparacao/volta dos golpes registrados (folhas chroma magenta da opcao E, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend m2_b_* sem hit do clip do golpe/vizinho declarado, ticks/caixas '
            'intactos (blend 185->161/912, Mushi 264->288 poses novas); '
            'fatorPoseMu1220261228 1.1818f, preload so mushi, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, max aura azul nos pes, palma_baixa_volta dedo apontando, queda_prep bracos altos, voltas le guarda, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.408.0 /* TRIPLO12_PIU_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 471" in g and 'versionName = "0.408.0"' in g
    GRADLE.write_text(g.replace("versionCode = 471","versionCode = 472").replace('versionName = "0.408.0"','versionName = "0.409.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.409.0/472 trocas",len(trocas))
if __name__ == "__main__": main()
