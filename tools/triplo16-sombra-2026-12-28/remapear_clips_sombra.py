#!/usr/bin/env python3
"""Remapeia clips: 24 so16_* Sombra substituem slot blend s2_b_* sem hit
 dos clips proprios/vizinhos declarados
do clip do golpe, ticks/caixas intactos. Blend 33->9/672.
Versao 0.453.0/code505 -> 0.454.0/code506. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "entrada_prep": (["CLIP_CAIR_SOMBRA"], 0.35, "sem hit; blend restante no vizinho cair declarado, fumaca roxa grande"),
 "entrada_volta": (["CLIP_ENTRADA_SOMBRA"], 0.9, "sem hit; referencia repetida s2_* no clip proprio, nenhuma pose apagada"),
 "taunt_prep": (["CLIP_TAUNT_SOMBRA"], 0.15, "sem hit; referencia repetida no clip proprio"),
 "taunt_volta": (["CLIP_TAUNT_SOMBRA"], 0.9, "sem hit; referencia repetida no clip proprio"),
 "idle_prep": (["CLIP_IDLE_SOMBRA"], 0.15, "sem hit; referencia repetida no clip proprio, prep/volta parecidas"),
 "idle_volta": (["CLIP_SUBIR_DEFESA_SOMBRA"], 0.15, "sem hit; blend restante no vizinho subir defesa declarado"),
 "correr_prep": (["CLIP_CORRER_SOMBRA"], 0.15, "sem hit; referencia repetida no clip proprio, maos semicerradas"),
 "correr_volta": (["CLIP_CORRER_SOMBRA"], 0.9, "sem hit; referencia repetida no clip proprio"),
 "pular_prep": (["CLIP_PULAR_SOMBRA"], 0.15, "sem hit; referencia repetida no clip proprio"),
 "pular_volta": (["CLIP_PULAR_SOMBRA"], 0.9, "sem hit; referencia repetida no clip proprio"),
 "agachar_prep": (["CLIP_DESCER_DEFESA_SOMBRA"], 0.9, "sem hit; blend restante no vizinho descer defesa declarado"),
 "agachar_volta": (["CLIP_VIRAR_AGACHADO_SOMBRA"], 0.9, "sem hit; blend restante no vizinho virar agachado declarado"),
 "dash_frente_prep": (["CLIP_DASH_FRENTE_SOMBRA"], 0.15, "sem hit; referencia repetida no clip proprio"),
 "dash_frente_volta": (["CLIP_DASH_FRENTE_SOMBRA"], 0.9, "sem hit; referencia repetida no clip proprio"),
 "dash_tras_prep": (["CLIP_DASH_TRAS_SOMBRA"], 0.15, "sem hit; referencia repetida no clip proprio, le avanco"),
 "dash_tras_volta": (["CLIP_DASH_TRAS_SOMBRA"], 0.9, "sem hit; referencia repetida no clip proprio"),
 "virar_prep": (["CLIP_VIRAR_SOMBRA"], 0.15, "sem hit; referencia repetida no clip proprio, manto grande"),
 "virar_volta": (["CLIP_SAIR_GUARDA_AGACHADO_SOMBRA"], 0.15, "sem hit; blend restante no vizinho sair guarda agachado declarado"),
 "pouso_prep": (["CLIP_POUSO_AGACHADO_SOMBRA"], 0.9, "sem hit; blend restante no vizinho pouso agachado declarado"),
 "pouso_volta": (["CLIP_POUSO_AGACHADO_SOMBRA"], 0.95, "sem hit; blend restante no vizinho pouso agachado declarado"),
 "freada_prep": (["CLIP_FREDA_SOMBRA"], 0.15, "sem hit; referencia repetida no clip proprio"),
 "freada_volta": (["CLIP_FREDA_SOMBRA"], 0.9, "sem hit; referencia repetida no clip proprio, le guarda"),
 "bloquear_agachado_prep": (["CLIP_ENTRAR_GUARDA_AGACHADO_SOMBRA"], 0.9, "sem hit; blend restante no vizinho entrar guarda agachado declarado"),
 "bloquear_agachado_volta": (["CLIP_SAIR_GUARDA_AGACHADO_SOMBRA"], 0.9, "sem hit; blend restante no vizinho sair guarda agachado declarado, le guarda em pe"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO16_SOMBRA_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    from collections import Counter
    contagem = Counter(frame_re.findall(kt)[i][0] if False else m.group(1) for m in frame_re.finditer(kt))
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"so16_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if "hit =" in params: continue
                if not token.startswith("s2_b_") and not (token.startswith("s2_") and contagem[token] >= 4): continue
                pos = ini + fm.start(1)
                if pos in usados: continue
                esc = re.search(r'escY = ([\d.]+)f', params)
                dist = abs(float(esc.group(1))-1) if esc else .05
                cand.append(((0 if token.startswith('s2_b_') else 10)+dist+abs(i/max(1,len(frames)-1)-frac_alvo)*.5, pos, token, cname, i))
            if cand:
                cand.sort(); achou = cand[0]; break
        if not achou: raise SystemExit(f"SEM SLOT {pose}")
        _, pos, token, cname, idx = achou; usados.add(pos)
        trocas.append((pos, token, alvo, cname, idx, ressalva))
    for pos, token, alvo, *_ in sorted(trocas, reverse=True):
        assert kt[pos:pos+len(token)] == token
        kt = kt[:pos]+alvo+kt[pos+len(token):]
    poses = [i["pose"] for i in MAN["poses"]]
    linhas = "\n".join(f'        "so16_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.454.0 triplo16 Sombra: canvas 520 pes na base\n"
           "    private fun fatorPoseSo1620261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseMu1620261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseMu1620261228(pose) ?:\n        fatorPoseSo1620261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"so16_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO16_MUSHI = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.454.0 triplo16 Sombra (so sombra; copia de estilos sem duplicar)\n"
                    f"    private val POSES_PRELOAD_TRIPLO16_SOMBRA = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO15_SOMBRA\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO15_SOMBRA +\n                        POSES_PRELOAD_TRIPLO16_SOMBRA\n", 1)
    velho = 'private val VERSAO_JOGO = "0.453.0" /* TRIPLO16_MUSHI_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.454.0" /* TRIPLO16_SOMBRA_2026_12_28: '
            '24 poses novas so16_* do Sombra preparacao/volta de entrada/taunt/idle/correr/pular/agachar/dash/virar/pouso/freada/guarda baixa (folhas chroma verde da opcao D + contato triplo15, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, capuz roxo rasgado rosto vazio olhos vermelhos garras abertas nada escrito do que copiou) canvas 520, '
            '9 substituindo os ultimos slots blend s2_b_* sem hit em vizinhos declarados e 15 substituindo referencia repetida s2_* sem hit nos clips proprios sem apagar pose, ticks/caixas intactos (blend 9->0/672, Sombra 360->384 poses novas); '
            'fatorPoseSo1620261228 1.1818f, preload so sombra, copia de estilos sem duplicar; '
            'ressalvas bracos definidos alguns, entrada_prep fumaca roxa grande, idle prep/volta parecidas, correr maos semicerradas, dash_tras_prep le avanco, virar_prep manto grande, freada/bloquear volta le guarda, voltas le guarda, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.453.0 /* TRIPLO16_MUSHI_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 516" in g and 'versionName = "0.453.0"' in g
    GRADLE.write_text(g.replace("versionCode = 516","versionCode = 517").replace('versionName = "0.453.0"','versionName = "0.454.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.454.0/517 trocas",len(trocas))
if __name__ == "__main__": main()
