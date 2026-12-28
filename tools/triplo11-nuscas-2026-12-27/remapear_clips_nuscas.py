"""Remapeia clips: 24 n11_* Nuscas substituem slot blend u_b_* sem hit do clip semantico, ticks/caixas intactos. Blend 369->345/942. Versao 0.394.0/457 -> 0.395.0/458. Idempotente."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "chute_rodado_meio": (["CLIP_NUSCAS_CHUTE_RODADO"], .4, "meio ativa sem hit"),
 "chute_rodado_saida": (["CLIP_NUSCAS_CHUTE_RODADO"], .8, "saida ativa sem hit"),
 "chute_rodado_forte_meio": (["CLIP_NUSCAS_CHUTE_RODADO_FORTE"], .4, "meio quase igual rodado ativa sem hit"),
 "chute_rodado_forte_saida": (["CLIP_NUSCAS_CHUTE_RODADO_FORTE"], .8, "saida ativa sem hit"),
 "giro_avancando_meio": (["CLIP_NUSCAS_GIRO_AVANCANDO"], .4, "meio ativa sem hit"),
 "giro_avancando_saida": (["CLIP_NUSCAS_GIRO_AVANCANDO"], .8, "saida le guarda ativa sem hit"),
 "giro_muda_lado_meio": (["CLIP_NUSCAS_GIRO_MUDA_LADO"], .4, "meio ativa sem hit"),
 "giro_muda_lado_saida": (["CLIP_NUSCAS_GIRO_MUDA_LADO"], .8, "saida le guarda ativa sem hit"),
 "giro_recuo_meio": (["CLIP_NUSCAS_GIRO_RECUO"], .4, "meio baixo ativa sem hit"),
 "giro_recuo_saida": (["CLIP_NUSCAS_GIRO_RECUO"], .8, "saida le guarda ativa sem hit"),
 "giro_troca_lado_meio": (["CLIP_NUSCAS_GIRO_TROCA_LADO"], .4, "meio aereo ativa sem hit"),
 "giro_troca_lado_saida": (["CLIP_NUSCAS_GIRO_TROCA_LADO"], .8, "saida agachada ativa sem hit"),
 "giro_samambaia_total_meio": (["CLIP_NUSCAS_GIRO_SAMAMBAIA_TOTAL"], .4, "meio chute alto ativa sem hit"),
 "giro_samambaia_total_saida": (["CLIP_NUSCAS_GIRO_SAMAMBAIA_TOTAL"], .8, "saida le guarda ativa sem hit"),
 "soco_baixo_meio": (["CLIP_NUSCAS_SOCO_BAIXO"], .4, "meio agachado ativa sem hit"),
 "soco_baixo_saida": (["CLIP_NUSCAS_SOCO_BAIXO"], .8, "saida ativa sem hit"),
 "soco_giratorio_meio": (["CLIP_NUSCAS_SOCO_GIRATORIO"], .4, "meio ativa sem hit"),
 "soco_giratorio_saida": (["CLIP_NUSCAS_SOCO_GIRATORIO"], .8, "saida le guarda ativa sem hit"),
 "soco_aereo_meio": (["CLIP_NUSCAS_SOCO_AEREO"], .4, "aereo ativa sem hit"),
 "soco_aereo_saida": (["CLIP_NUSCAS_SOCO_AEREO"], .8, "aereo descendo ativa sem hit"),
 "rasteira_meio": (["CLIP_NUSCAS_RASTEIRA"], .4, "varrida mao chao ativa sem hit"),
 "rasteira_saida": (["CLIP_NUSCAS_RASTEIRA"], .8, "saida agachada ativa sem hit"),
 "chute_aereo_meio": (["CLIP_NUSCAS_CHUTE_AEREO"], .4, "aereo ativa sem hit"),
 "chute_aereo_saida": (["CLIP_NUSCAS_CHUTE_AEREO"], .8, "aereo descendo ativa sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO11_NUSCAS_2026_12_27" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"n11_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("u_b_") or "hit" in params: continue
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
    linhas = "\n".join(f'        "n11_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.395.0 triplo11 Nuscas: canvas 520 pes na base\n"
           "    private fun fatorPoseN1120261227(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseBt1120261227(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseBt1120261227(pose) ?:\n        fatorPoseN1120261227(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"n11_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO11_BATUTA = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.395.0 triplo11 Nuscas (so nuscas; Sombra copia le a pasta nuscas)\n"
                    f"    private val POSES_PRELOAD_TRIPLO11_NUSCAS = listOf({lista})\n\n"+ancora_pre, 1)
    # ramo preload rodolpho
    ramo = "POSES_PRELOAD_TRIPLO8_NUSCAS +"
    # segunda ocorrencia e o uso no ramo
    idxs = [m.start() for m in re.finditer(ramo, kt)]
    assert len(idxs) >= 2, idxs
    pos = idxs[-1] + len(ramo)
    kt = kt[:pos] + "\n                        POSES_PRELOAD_TRIPLO11_NUSCAS +" + kt[pos:]
    velho = 'private val VERSAO_JOGO = "0.394.0" /* TRIPLO11_BATUTA_2026_12_27'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.395.0" /* TRIPLO11_NUSCAS_2026_12_27: '
            '24 poses novas n11_* do Nuscas nos golpes registrados (folhas chroma magenta da opcao D + contato triplo8, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend u_b_* sem hit do clip semantico, ticks/caixas '
            'intactos (blend 369->345/942, Nuscas 240->264 poses novas); '
            'fatorPoseN1120261227 1.1818f, preload so nuscas, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, chute_rodado_forte_meio/samambaia_meio quase iguais ao rodado, saidas le guarda, franja magenta nos giros, '
            'ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.394.0 /* TRIPLO11_BATUTA_2026_12_27')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 457" in g and 'versionName = "0.394.0"' in g
    GRADLE.write_text(g.replace("versionCode = 457","versionCode = 458").replace('versionName = "0.394.0"','versionName = "0.395.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.395.0/458 trocas",len(trocas))
if __name__ == "__main__": main()
