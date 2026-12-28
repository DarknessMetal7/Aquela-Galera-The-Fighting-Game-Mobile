"""Remapeia clips: 24 dk11_* Darkness substituem slot blend w_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 345->321/976.
Versao 0.392.0/455 -> 0.393.0/456. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "cruzada_meio_garras": (["CLIP_GARRA_CRUZADA"], .4, "meio ativa sem hit arco roxo"),
 "gancho_subida_garras": (["CLIP_GARRA_GANCHO"], .4, "subida ativa sem hit arco roxo"),
 "rasteira_varrida_garras": (["CLIP_GARRA_RASTEIRA"], .4, "varrida ativa sem hit sentado"),
 "rekka2_meio_garras": (["CLIP_GARRAS_REKKA2"], .4, "meio ativa sem hit arco roxo"),
 "rekka3_meio_garras": (["CLIP_GARRAS_REKKA3"], .4, "meio ativa sem hit arco roxo duplo"),
 "teleporte_saida2_garras": (["CLIP_TELEPORTE_SOMBRIO"], .7, "saida aura roxa pes grande ativa sem hit"),
 "aerea_meio_garras": (["CLIP_GARRA_AEREA"], .4, "meio aereo ativa sem hit"),
 "aerea_cruzada_meio_garras": (["CLIP_GARRA_AEREA_CRUZADA"], .4, "meio aereo cruzado ativa sem hit"),
 "descendente_meio_garras": (["CLIP_GARRA_DESCENDENTE"], .4, "mergulho ativa sem hit horizontal"),
 "empurrao_meio_garras": (["CLIP_GARRA_EMPURRAO_CD"], .4, "palmas garra ativa sem hit"),
 "largo_meio_garras": (["CLIP_GARRA_LARGO"], .4, "meio ativa sem hit"),
 "especial_meio_garras": (["CLIP_GARRA_ESPECIAL_DARKNESS"], .4, "meio ativa sem hit rastro roxo"),
 "baixa_meio_garras": (["CLIP_GARRA_BAIXA"], .4, "meio agachado ativa sem hit"),
 "rekka1_meio_garras": (["CLIP_GARRA_REKKA1"], .4, "meio ativa sem hit"),
 "recuo_meio_garras": (["CLIP_GARRA_RECUO"], .4, "meio ativa sem hit"),
 "gancho_saida2_garras": (["CLIP_GARRA_GANCHO"], .8, "saida em pe fraca le idle ativa sem hit"),
 "rasteira_saida2_garras": (["CLIP_GARRA_RASTEIRA"], .8, "saida ativa sem hit"),
 "largo_saida2_garras": (["CLIP_GARRA_LARGO"], .8, "saida ativa sem hit"),
 "especial_saida2_garras": (["CLIP_GARRA_ESPECIAL_DARKNESS"], .8, "saida aura pes ativa sem hit"),
 "teleporte_meio_garras": (["CLIP_TELEPORTE_SOMBRIO"], .4, "meio aura roxa grande ativa sem hit"),
 "aerea_pouso2_garras": (["CLIP_GARRA_AEREA"], .8, "pouso ativa sem hit"),
 "descendente_pouso_garras": (["CLIP_GARRA_DESCENDENTE"], .8, "pouso agachado ativa sem hit"),
 "empurrao_saida2_garras": (["CLIP_GARRA_EMPURRAO_CD"], .8, "saida ativa sem hit"),
 "rekka2_saida_garras": (["CLIP_GARRAS_REKKA2"], .8, "saida ativa sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO11_DARKNESS_2026_12_27" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"dk11_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("w_b_") or "hit" in params: continue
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
    linhas = "\n".join(f'        "dk11_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.393.0 triplo11 Darkness: canvas 520 pes na base\n"
           "    private fun fatorPoseDk1120261227(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseDk1020261227(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseDk1020261227(pose) ?:\n        fatorPoseDk1120261227(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"dk11_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO8_PV = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.393.0 triplo11 Darkness (so guigo; Sombra copia le a pasta guigo)\n"
                    f"    private val POSES_PRELOAD_TRIPLO11 = listOf({lista})\n\n"+ancora_pre, 1)
    # ramo preload guigo
    ramo = "POSES_PRELOAD_TRIPLO10 +"
    # segunda ocorrencia e o uso no ramo
    idxs = [m.start() for m in re.finditer(ramo, kt)]
    assert len(idxs) >= 2, idxs
    pos = idxs[-1] + len(ramo)
    kt = kt[:pos] + "\n                        POSES_PRELOAD_TRIPLO11 +" + kt[pos:]
    velho = 'private val VERSAO_JOGO = "0.392.0" /* AUDITORIA_MENUS_SONS_MUSICA_2026_12_27'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.393.0" /* TRIPLO11_DARKNESS_2026_12_27: '
            '24 poses novas dk11_* do Darkness nos golpes registrados (folhas chroma verde da opcao D + contato triplo10, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend w_b_* sem hit do clip semantico, ticks/caixas '
            'intactos (blend 345->321/976, Darkness 288->312 poses novas); '
            'fatorPoseDk1120261227 1.1818f, preload so guigo, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, gancho_saida2 le idle, teleporte/especial aura roxa grande, descendente horizontal, '
            'empurrao palmas garra, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.392.0 /* AUDITORIA_MENUS_SONS_MUSICA_2026_12_27')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 455" in g and 'versionName = "0.392.0"' in g
    GRADLE.write_text(g.replace("versionCode = 455","versionCode = 456").replace('versionName = "0.392.0"','versionName = "0.393.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.393.0/456 trocas",len(trocas))
if __name__ == "__main__": main()
