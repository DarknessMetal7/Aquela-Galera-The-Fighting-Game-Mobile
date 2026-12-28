"""Remapeia clips: 24 dk10_* Darkness substituem slot blend w_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 390->366/952.
Versao 0.346.0/409 -> 0.347.0/410. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "esquiva_saida_garras": (["CLIP_ESQUIVA_DARKNESS"], .7, "saida"),
 "tonto_maos_cabeca_garras": (["CLIP_TONTO_DARKNESS"], .5, "maos na cabeca"),
 "cair_rolando_garras": (["CLIP_CAIR_DARKNESS"], .7, "horizontal"),
 "rolamento_saida_garras": (["CLIP_ROLAMENTO_DARKNESS"], .8, "saida agachado"),
 "andar_tras_passo_garras": (["CLIP_ANDAR_TRAS_DARKNESS"], .5, ""),
 "taunt_garra_levantada": (["CLIP_TAUNT_DARKNESS"], .5, "garra alto"),
 "entrada_salto_garras": (["CLIP_ENTRADA_DARKNESS"], .5, "le guarda"),
 "max_explosao_garras": (["CLIP_MAX_DARKNESS"], .5, "aura roxa pes grande"),
 "vitoria_garras_alto": (["CLIP_VITORIA_DARKNESS"], .5, ""),
 "garra_baixa_prep": (["CLIP_GARRA_BAIXA"], .25, "ativa sem hit"),
 "rasteira_prep_garras": (["CLIP_GARRA_RASTEIRA"], .25, "ativa sem hit sentado"),
 "garra_cruzada_saida": (["CLIP_GARRA_CRUZADA"], .8, "saida ativa sem hit"),
 "empurrao_cd_prep_garras": (["CLIP_GARRA_EMPURRAO_CD"], .25, "prep ativa sem hit"),
 "garra_recuo_saida": (["CLIP_GARRA_RECUO"], .8, "saida ativa sem hit"),
 "especial_saida_garras": (["CLIP_GARRA_ESPECIAL_DARKNESS"], .8, "saida aura roxa bracos, ativa sem hit"),
 "levantar_giro_garras": (["CLIP_LEVANTAR_DARKNESS"], .5, "joelho chao"),
 "rec_aerea_pouso_garras": (["CLIP_REC_AEREA_DARKNESS"], .7, "pouso agachado"),
 "derrota_caido_garras": (["CLIP_DERROTA_DARKNESS"], .8, "horizontal"),
 "garra_aerea_saida": (["CLIP_GARRA_AEREA"], .8, "saida descendo ativa sem hit"),
 "impacto_guarda_garras": (["CLIP_IMPACTO_GUARDA_DARKNESS"], .5, "faisca"),
 "bloquear_firme_garras": (["CLIP_BLOQUEAR_DARKNESS"], .5, "bracos cruzados garra pouco visivel"),
 "agachar_guarda_garras": (["CLIP_AGACHAR_DARKNESS"], .5, "maos cabeca"),
 "rekka1_prep_garra": (["CLIP_GARRA_REKKA1"], .25, "prep ativa sem hit"),
 "teleporte_prep_garras": (["CLIP_TELEPORTE_SOMBRIO"], .25, "prep aura roxa grande ativa sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO10_DARKNESS_2026_12_27" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"dk10_{pose}"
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
    linhas = "\n".join(f'        "dk10_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.347.0 triplo10 Darkness: canvas 520 pes na base\n"
           "    private fun fatorPoseDk1020261227(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPosePv9Pv20261227(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPosePv9Pv20261227(pose) ?:\n        fatorPoseDk1020261227(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"dk10_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO8_PV = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.347.0 triplo10 Darkness (so pv; Sombra copia le a pasta pv)\n"
                    f"    private val POSES_PRELOAD_TRIPLO10 = listOf({lista})\n\n"+ancora_pre, 1)
    # ramo preload guigo
    ramo = "POSES_PRELOAD_TRIPLO9 +"
    # segunda ocorrencia e o uso no ramo
    idxs = [m.start() for m in re.finditer(ramo, kt)]
    assert len(idxs) >= 2, idxs
    pos = idxs[-1] + len(ramo)
    kt = kt[:pos] + "\n                        POSES_PRELOAD_TRIPLO10 +" + kt[pos:]
    velho = 'private val VERSAO_JOGO = "0.346.0" /* TRIPLO8_PV_2026_12_27'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.347.0" /* TRIPLO10_DARKNESS_2026_12_27: '
            '24 poses novas dk10_* do Darkness (folhas chroma verde da opcao D + contato triplo9, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend w_b_* sem hit do clip semantico, ticks/caixas '
            'intactos (blend 390->366/952, Darkness 264->288 poses novas); '
            'fatorPoseDk1020261227 1.1818f, preload so guigo, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, cair/derrota horizontais, MAX/especial/teleporte aura roxa grande, '
            'bloquear bracos cruzados, agachar maos cabeca, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.346.0 /* TRIPLO8_PV_2026_12_27')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 409" in g and 'versionName = "0.346.0"' in g
    GRADLE.write_text(g.replace("versionCode = 409","versionCode = 410").replace('versionName = "0.346.0"','versionName = "0.347.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.347.0/410 trocas",len(trocas))
if __name__ == "__main__": main()
