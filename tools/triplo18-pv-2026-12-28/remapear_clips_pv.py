#!/usr/bin/env python3
"""Remapeia clips: 24 pv18_* Jao substituem slot blend pv2_b_* sem hit
do clip proprio/vizinho declarado, ticks/caixas intactos. Blend 126->102/942.
Versao 0.479.0/code542 -> 0.480.0/code543. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
VIZ = ["CLIP_TONTO_PV","CLIP_CAIR_PV","CLIP_ANDAR_TRAS_PV",
 "CLIP_VITORIA_PV","CLIP_ESQUIVA_PV","CLIP_LEVANTAR_PV",
 "CLIP_ENTRADA_PV","CLIP_TAUNT_PV","CLIP_CHUTE_AEREO_PV",
 "CLIP_ROLAMENTO_PV","CLIP_REC_AEREA_PV",
 "CLIP_SAIR_GUARDA_AGACHADO_PV","CLIP_ENTRAR_GUARDA_AGACHADO_PV",
 "CLIP_POUSO_ANDAR_PV","CLIP_DERROTA_PV","CLIP_AGACHAR_PV"]
PROPRIO = {
 "entrada": ["CLIP_ENTRADA_PV"],
 "taunt": ["CLIP_TAUNT_PV"],
 "pular": ["CLIP_PULAR_PV","CLIP_PRE_PULO_PV","CLIP_POUSO_PV"],
 "apanhar": ["CLIP_APANHAR_PV"],
 "bloquear": ["CLIP_BLOQUEAR_PV","CLIP_ENTRAR_GUARDA_PV","CLIP_SAIR_GUARDA_PV"],
 "agachar": ["CLIP_AGACHAR_PV","CLIP_ENTRAR_GUARDA_AGACHADO_PV"],
 "cair": ["CLIP_CAIR_PV"],
 "levantar": ["CLIP_LEVANTAR_PV"],
 "rolamento": ["CLIP_ROLAMENTO_PV","CLIP_ESQUIVA_PV"],
 "esquiva": ["CLIP_ESQUIVA_PV","CLIP_ROLAMENTO_PV"],
 "rec_aerea": ["CLIP_REC_AEREA_PV","CLIP_APANHAR_AEREO_PV"],
 "andar_tras": ["CLIP_ANDAR_TRAS_PV","CLIP_ANDAR_FIM_PV"],
}
MAPA = {}
for base, clips in PROPRIO.items():
    for suf, frac in (("prep",0.15),("volta",0.9)):
        cand = clips + [c for c in VIZ if c not in clips]
        MAPA[f"{base}_{suf}"] = (cand, frac,
          "preparacao/volta ativa sem hit; vizinho declarado onde o clip proprio esgotou")
def main():
    kt = KT.read_text()
    if "TRIPLO18_PV_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"pv18_{pose}"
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
        if not achou: raise SystemExit(f"SEM SLOT {pose}")
        _, pos, token, cname, idx = achou; usados.add(pos)
        trocas.append((pos, token, alvo, cname, idx, ressalva))
    for pos, token, alvo, *_ in sorted(trocas, reverse=True):
        assert kt[pos:pos+len(token)] == token
        kt = kt[:pos]+alvo+kt[pos+len(token):]
    poses = [i["pose"] for i in MAN["poses"]]
    linhas = "\n".join(f'        "pv18_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.480.0 triplo18 PV: canvas 520 pes na base\n"
           "    private fun fatorPosePv1820261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseJ1820261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseJ1820261228(pose) ?:\n        fatorPosePv1820261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"pv18_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO18_JAO = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.480.0 triplo18 PV (so pv; Sombra sem duplicar)\n"
                    f"    private val POSES_PRELOAD_TRIPLO18_PV = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO17_PV\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO17_PV +\n                        POSES_PRELOAD_TRIPLO18_PV\n", 1)
    velho = 'private val VERSAO_JOGO = "0.479.0" /* TRIPLO18_JAO_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.480.0" /* TRIPLO18_PV_2026_12_28: '
            '24 poses novas pv18_* do PV Pvoi preparacao/volta de entrada/taunt/pular/apanhar/bloquear/agachar/cair/levantar/rolamento/esquiva/rec_aerea/andar_tras (folhas chroma magenta da direcao aprovada 2026-12-24 + contato triplo17, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, magro nao musculoso bracos finos degrade bigode fino cavanhaque curto tatuagens corrente dourada camiseta bege calca verde escura botas pretas) canvas 520, '
            'cada uma substituindo slot blend pv2_b_* sem hit do clip proprio/vizinho declarado, ticks/caixas '
            'intactos (blend 126->102/942, Jao 408->432 poses novas); '
            'fatorPosePv1820261228 1.1818f, preload so pv, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, taunt palma aberta, cair horizontal, rolamento tuck, esquiva le agachar, voltas le guarda, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.479.0 /* TRIPLO18_JAO_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 542" in g and 'versionName = "0.479.0"' in g
    GRADLE.write_text(g.replace("versionCode = 542","versionCode = 543").replace('versionName = "0.479.0"','versionName = "0.480.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i)
    print("versao 0.480.0/543 trocas",len(trocas), "blend", kt.count('QuadroAnim("pv2_b_'))
if __name__ == "__main__": main()
