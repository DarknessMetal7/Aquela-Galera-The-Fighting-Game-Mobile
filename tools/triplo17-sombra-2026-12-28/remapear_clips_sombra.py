#!/usr/bin/env python3
"""Remapeia clips: 24 so17_* Sombra substituem referencia repetida s2_* sem hit (derivados ja zerados) nos clips proprios/vizinhos declarados, ticks/caixas intactos. Blend 0/672. Versao 0.464.0/code527 -> 0.465.0/code528. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "ombrada_prep": (["CLIP_DASH_FRENTE_SOMBRA","CLIP_CORRER_SOMBRA"], 0.15, "sem hit; referencia repetida s2_* vizinho dash frente declarado, golpe copia estilo"),
 "ombrada_volta": (["CLIP_CORRER_SOMBRA","CLIP_DASH_FRENTE_SOMBRA"], 0.9, "sem hit; referencia repetida vizinho declarado"),
 "agarrao_prep": (["CLIP_ENTRADA_SOMBRA","CLIP_TAUNT_SOMBRA"], 0.15, "sem hit; referencia repetida vizinho declarado, garras abertas"),
 "agarrao_volta": (["CLIP_TAUNT_SOMBRA","CLIP_ENTRADA_SOMBRA"], 0.9, "sem hit; referencia repetida vizinho declarado"),
 "especial_prep": (["CLIP_MAX_SOMBRA","CLIP_TAUNT_SOMBRA"], 0.15, "sem hit; referencia repetida vizinho declarado, energia roxa grande"),
 "especial_volta": (["CLIP_VITORIA_SOMBRA","CLIP_MAX_SOMBRA"], 0.9, "sem hit; referencia repetida vizinho declarado"),
 "super_prep": (["CLIP_MAX_SOMBRA"], 0.15, "sem hit; referencia repetida vizinho max declarado, aura grande nos pes"),
 "super_volta": (["CLIP_MAX_SOMBRA","CLIP_VITORIA_SOMBRA"], 0.9, "sem hit; referencia repetida vizinho declarado"),
 "max_prep": (["CLIP_MAX_SOMBRA"], 0.35, "sem hit; referencia repetida vizinho max declarado, chamas roxas grandes"),
 "max_volta": (["CLIP_VITORIA_SOMBRA","CLIP_MAX_SOMBRA"], 0.9, "sem hit; referencia repetida vizinho declarado"),
 "empurrao_prep": (["CLIP_ENTRADA_SOMBRA","CLIP_VITORIA_SOMBRA"], 0.15, "sem hit; referencia repetida vizinho declarado, uma garra a frente"),
 "empurrao_volta": (["CLIP_VITORIA_SOMBRA","CLIP_TAUNT_SOMBRA"], 0.9, "sem hit; referencia repetida vizinho declarado"),
 "recuo_prep": (["CLIP_DASH_TRAS_SOMBRA","CLIP_ANDAR_TRAS_SOMBRA"], 0.15, "sem hit; referencia repetida vizinho declarado"),
 "recuo_volta": (["CLIP_ANDAR_TRAS_SOMBRA","CLIP_DASH_TRAS_SOMBRA"], 0.9, "sem hit; referencia repetida vizinho declarado"),
 "aereo_prep": (["CLIP_PULAR_SOMBRA","CLIP_APANHAR_AEREO_SOMBRA"], 0.15, "sem hit; referencia repetida vizinho declarado"),
 "aereo_volta": (["CLIP_REC_AEREA_SOMBRA","CLIP_POUSO_SOMBRA"], 0.9, "sem hit; referencia repetida vizinho declarado"),
 "vitoria_prep": (["CLIP_VITORIA_SOMBRA"], 0.15, "sem hit; referencia repetida no clip proprio"),
 "vitoria_volta": (["CLIP_VITORIA_SOMBRA"], 0.9, "sem hit; referencia repetida no clip proprio, volta ereto"),
 "andar_prep": (["CLIP_ANDAR_INICIO_SOMBRA","CLIP_ANDAR_SOMBRA"], 0.15, "sem hit; referencia repetida no clip proprio"),
 "andar_volta": (["CLIP_ANDAR_FIM_SOMBRA","CLIP_ANDAR_SOMBRA"], 0.9, "sem hit; referencia repetida no clip proprio"),
 "tonto_prep": (["CLIP_TONTO_SOMBRA"], 0.15, "sem hit; referencia repetida no clip proprio, mao no capuz"),
 "tonto_volta": (["CLIP_TONTO_SOMBRA"], 0.9, "sem hit; referencia repetida no clip proprio"),
 "esquiva_prep": (["CLIP_ESQUIVA_SOMBRA","CLIP_ROLAMENTO_SOMBRA"], 0.15, "sem hit; referencia repetida no clip proprio, le agachar"),
 "esquiva_volta": (["CLIP_ESQUIVA_SOMBRA","CLIP_ROLAMENTO_SOMBRA"], 0.9, "sem hit; referencia repetida no clip proprio"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO17_SOMBRA_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    from collections import Counter
    contagem = Counter(frame_re.findall(kt)[i][0] if False else m.group(1) for m in frame_re.finditer(kt))
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"so17_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if "hit =" in params: continue
                if not token.startswith("s2_b_") and not (token.startswith("s2_") and contagem[token] >= 2): continue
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
    linhas = "\n".join(f'        "so17_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.465.0 triplo17 Sombra: canvas 520 pes na base\n"
           "    private fun fatorPoseSo1720261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseMu1720261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseMu1720261228(pose) ?:\n        fatorPoseSo1720261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"so17_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO17_MUSHI = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.465.0 triplo17 Sombra (so sombra; copia de estilos sem duplicar)\n"
                    f"    private val POSES_PRELOAD_TRIPLO17_SOMBRA = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO16_SOMBRA\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO16_SOMBRA +\n                        POSES_PRELOAD_TRIPLO17_SOMBRA\n", 1)
    velho = 'private val VERSAO_JOGO = "0.464.0" /* TRIPLO17_MUSHI_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.465.0" /* TRIPLO17_SOMBRA_2026_12_28: '
            '24 poses novas so17_* do Sombra preparacao/volta de ombrada/agarrao/especial/super/max/empurrao/recuo/aereo/vitoria/andar/tonto/esquiva (folhas chroma verde da opcao D + contato triplo16, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, capuz roxo rasgado rosto vazio olhos vermelhos garras abertas nada escrito do que copiou) canvas 520, '
            'derivados ja zerados: substituindo referencia repetida s2_* sem hit nos clips proprios/vizinhos declarados sem apagar pose, ticks/caixas intactos (blend 0/672, Sombra 384->408 poses novas); '
            'fatorPoseSo1720261228 1.1818f, preload so sombra, copia de estilos sem duplicar; '
            'ressalvas bracos definidos alguns, especial/super/max aura roxa grande, empurrao uma garra, vitoria volta ereto, tonto mao no capuz, esquiva le agachar, voltas le guarda, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.464.0 /* TRIPLO17_MUSHI_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 527" in g and 'versionName = "0.464.0"' in g
    GRADLE.write_text(g.replace("versionCode = 527","versionCode = 528").replace('versionName = "0.464.0"','versionName = "0.465.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.465.0/528 trocas",len(trocas))
if __name__ == "__main__": main()
