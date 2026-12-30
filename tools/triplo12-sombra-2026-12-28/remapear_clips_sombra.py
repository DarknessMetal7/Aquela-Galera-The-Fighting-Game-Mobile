#!/usr/bin/env python3
"""Remapeia clips: 24 so12_* Sombra substituem slot blend s2_b_* sem hit
do clip proprio, ticks/caixas intactos. Blend 105->81/672.
Versao 0.409.0/472 -> 0.410.0/473. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "andar_prep": (['CLIP_ANDAR_SOMBRA'], 0.15, " preparacao/volta sem hit"),
 "andar_volta": (['CLIP_ANDAR_SOMBRA'], 0.9, " preparacao/volta sem hit"),
 "correr_prep": (['CLIP_CORRER_SOMBRA'], 0.15, " preparacao/volta sem hit"),
 "correr_volta": (['CLIP_CORRER_SOMBRA'], 0.9, " preparacao/volta sem hit"),
 "apanhar_prep": (['CLIP_APANHAR_SOMBRA'], 0.15, " preparacao/volta sem hit"),
 "apanhar_volta": (['CLIP_APANHAR_SOMBRA'], 0.9, " preparacao/volta sem hit"),
 "bloquear_prep": (['CLIP_BLOQUEAR_SOMBRA'], 0.15, " preparacao/volta sem hit"),
 "bloquear_volta": (['CLIP_BLOQUEAR_SOMBRA'], 0.9, " preparacao/volta sem hit"),
 "bloquear_agachado_prep": (['CLIP_BLOQUEAR_AGACHADO_SOMBRA'], 0.15, " preparacao/volta sem hit"),
 "bloquear_agachado_volta": (['CLIP_BLOQUEAR_AGACHADO_SOMBRA'], 0.9, " preparacao/volta sem hit"),
 "pouso_prep": (['CLIP_POUSO_SOMBRA'], 0.15, " preparacao/volta sem hit"),
 "pouso_volta": (['CLIP_POUSO_SOMBRA'], 0.9, " preparacao/volta sem hit"),
 "entrar_guarda_prep": (['CLIP_ENTRAR_GUARDA_SOMBRA'], 0.15, " preparacao/volta sem hit"),
 "entrar_guarda_volta": (['CLIP_ENTRAR_GUARDA_SOMBRA'], 0.9, " preparacao/volta sem hit"),
 "sair_guarda_prep": (['CLIP_SAIR_GUARDA_SOMBRA'], 0.15, " preparacao/volta sem hit"),
 "sair_guarda_volta": (['CLIP_SAIR_GUARDA_SOMBRA'], 0.9, " preparacao/volta sem hit"),
 "impacto_agachado_prep": (['CLIP_IMPACTO_GUARDA_AGACHADO_SOMBRA'], 0.15, " preparacao/volta sem hit"),
 "impacto_agachado_volta": (['CLIP_IMPACTO_GUARDA_AGACHADO_SOMBRA'], 0.9, " preparacao/volta sem hit"),
 "parar_prep": (['CLIP_ANDAR_FIM_SOMBRA'], 0.15, " preparacao/volta sem hit"),
 "parar_volta": (['CLIP_ANDAR_FIM_SOMBRA'], 0.9, " preparacao/volta sem hit"),
 "descer_prep": (['CLIP_DESCER_SOMBRA'], 0.15, " preparacao/volta sem hit"),
 "descer_volta": (['CLIP_DESCER_SOMBRA'], 0.9, " preparacao/volta sem hit"),
 "subir_prep": (['CLIP_SUBIR_SOMBRA'], 0.15, " preparacao/volta sem hit"),
 "subir_volta": (['CLIP_SUBIR_SOMBRA'], 0.9, " preparacao/volta sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO12_SOMBRA_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"so12_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("s2_b_") or "hit" in params: continue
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
    linhas = "\n".join(f'        "so12_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.410.0 triplo12 Sombra: canvas 520 pes na base\n"
           "    private fun fatorPoseSo1220261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseMu1220261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseMu1220261228(pose) ?:\n        fatorPoseSo1220261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"so12_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO12_MUSHI = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.410.0 triplo12 Sombra (so sombra; copia de estilos sem duplicar)\n"
                    f"    private val POSES_PRELOAD_TRIPLO12_SOMBRA = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO11_SOMBRA\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo[:-1] + " +\n                        POSES_PRELOAD_TRIPLO12_SOMBRA\n", 1)
    velho = 'private val VERSAO_JOGO = "0.409.0" /* TRIPLO12_MUSHI_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.410.0" /* TRIPLO12_SOMBRA_2026_12_28: '
            '24 poses novas so12_* do Sombra preparacao/volta da movimentacao propria (folhas chroma verde da opcao D + contato triplo11, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend s2_b_* sem hit do clip proprio, ticks/caixas '
            'intactos (blend 105->81/672, Sombra 264->288 poses novas); '
            'fatorPoseSo1220261228 1.1818f, preload so sombra, copia de estilos sem duplicar; '
            'ressalvas bracos definidos alguns, voltas le guarda, impacto_agachado le guarda agachada, descer_volta/subir_prep agachado profundo, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.409.0 /* TRIPLO12_MUSHI_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 472" in g and 'versionName = "0.409.0"' in g
    GRADLE.write_text(g.replace("versionCode = 472","versionCode = 473").replace('versionName = "0.409.0"','versionName = "0.410.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.410.0/473 trocas",len(trocas))
if __name__ == "__main__": main()
