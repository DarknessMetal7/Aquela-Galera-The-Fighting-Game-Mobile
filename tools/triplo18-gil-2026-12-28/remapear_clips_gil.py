#!/usr/bin/env python3
"""Remapeia clips: 24 gl18_* Gil substituem slot blend g2_b_* sem hit
do clip proprio/vizinho declarado, ticks/caixas intactos. Blend 138->114/942.
Versao 0.477.0/code540 -> 0.478.0/code541. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
VIZ = ["CLIP_TONTO_GIL","CLIP_CAIR_GIL","CLIP_ANDAR_TRAS_GIL",
 "CLIP_VITORIA_GIL","CLIP_ESQUIVA_GIL","CLIP_LEVANTAR_GIL",
 "CLIP_ENTRADA_GIL","CLIP_TAUNT_GIL","CLIP_CHUTE_AEREO_GIL",
 "CLIP_ROLAMENTO_GIL","CLIP_REC_AEREA_GIL",
 "CLIP_SAIR_GUARDA_AGACHADO_GIL","CLIP_ENTRAR_GUARDA_AGACHADO_GIL",
 "CLIP_POUSO_ANDAR_GIL","CLIP_DERROTA_GIL","CLIP_AGACHAR_GIL"]
PROPRIO = {
 "entrada": ["CLIP_ENTRADA_GIL"],
 "taunt": ["CLIP_TAUNT_GIL"],
 "pular": ["CLIP_PULAR_GIL","CLIP_PRE_PULO_GIL","CLIP_POUSO_GIL"],
 "apanhar": ["CLIP_APANHAR_GIL"],
 "bloquear": ["CLIP_BLOQUEAR_GIL","CLIP_ENTRAR_GUARDA_GIL","CLIP_SAIR_GUARDA_GIL"],
 "agachar": ["CLIP_AGACHAR_GIL","CLIP_ENTRAR_GUARDA_AGACHADO_GIL"],
 "cair": ["CLIP_CAIR_GIL"],
 "levantar": ["CLIP_LEVANTAR_GIL"],
 "rolamento": ["CLIP_ROLAMENTO_GIL","CLIP_ESQUIVA_GIL"],
 "esquiva": ["CLIP_ESQUIVA_GIL","CLIP_ROLAMENTO_GIL"],
 "rec_aerea": ["CLIP_REC_AEREA_GIL","CLIP_APANHAR_AEREO_GIL"],
 "andar_tras": ["CLIP_ANDAR_TRAS_GIL","CLIP_ANDAR_FIM_GIL"],
}
MAPA = {}
for base, clips in PROPRIO.items():
    for suf, frac in (("prep",0.15),("volta",0.9)):
        cand = clips + [c for c in VIZ if c not in clips]
        MAPA[f"{base}_{suf}"] = (cand, frac,
          "preparacao/volta ativa sem hit; vizinho declarado onde o clip proprio esgotou")
def main():
    kt = KT.read_text()
    if "TRIPLO18_GIL_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"gl18_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("g2_b_") or "hit" in params: continue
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
    linhas = "\n".join(f'        "gl18_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.478.0 triplo18 Gil: canvas 520 pes na base\n"
           "    private fun fatorPoseGl1820261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseRf1820261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseRf1820261228(pose) ?:\n        fatorPoseGl1820261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"gl18_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO18_RAFAEL = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.478.0 triplo18 Gil (so gil; Sombra sem duplicar)\n"
                    f"    private val POSES_PRELOAD_TRIPLO18_GIL = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO17_GIL\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO17_GIL +\n                        POSES_PRELOAD_TRIPLO18_GIL\n", 1)
    velho = 'private val VERSAO_JOGO = "0.477.0" /* TRIPLO18_RAFAEL_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.478.0" /* TRIPLO18_GIL_2026_12_28: '
            '24 poses novas gl18_* do Gil Kurtinho preparacao/volta de entrada/taunt/pular/apanhar/bloquear/agachar/cair/levantar/rolamento/esquiva/rec_aerea/andar_tras (folhas chroma magenta da direcao aprovada 2026-12-24 + contato triplo17, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, cabelao castanho ondulado ombros bigode/cavanhaque/barba curta tatuagens camiseta cinza-escuro corrente prateada cargo preta magro) canvas 520, '
            'cada uma substituindo slot blend g2_b_* sem hit do clip proprio/vizinho declarado, ticks/caixas '
            'intactos (blend 138->114/942, Gil 408->432 poses novas); '
            'fatorPoseGl1820261228 1.1818f, preload so gil, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, taunt palma aberta, cair diagonal, rolamento tuck sem bola, esquiva le pulo, voltas le guarda, bracos definidos alguns, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.477.0 /* TRIPLO18_RAFAEL_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 540" in g and 'versionName = "0.477.0"' in g
    GRADLE.write_text(g.replace("versionCode = 540","versionCode = 541").replace('versionName = "0.477.0"','versionName = "0.478.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i)
    print("versao 0.478.0/541 trocas",len(trocas), "blend", kt.count('QuadroAnim("g2_b_'))
if __name__ == "__main__": main()
