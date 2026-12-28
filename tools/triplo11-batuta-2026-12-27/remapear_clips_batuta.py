"""Remapeia clips: 24 bt11_* Batuta substituem slot blend v_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 324->300/928.
Versao 0.393.0/456 -> 0.394.0/457. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "soco_baixo_meio": (["CLIP_BATUTA_SOCO_BAIXO"], .4, "meio agachado ativa sem hit"),
 "soco_baixo_saida": (["CLIP_BATUTA_SOCO_BAIXO"], .8, "saida ativa sem hit"),
 "empurrao_meio": (["CLIP_BATUTA_EMPURRAO_CD"], .4, "palma unica visivel ativa sem hit"),
 "empurrao_saida": (["CLIP_BATUTA_EMPURRAO_CD"], .8, "saida ativa sem hit"),
 "agarrao_meio": (["CLIP_BATUTA_AGARRAO_FORTE"], .4, "alcance ativa sem hit"),
 "agarrao_saida": (["CLIP_BATUTA_AGARRAO_FORTE"], .8, "saida le guarda ativa sem hit"),
 "ombrada_meio": (["CLIP_BATUTA_OMBRADA"], .4, "avanço ativa sem hit"),
 "ombrada_saida": (["CLIP_BATUTA_OMBRADA"], .8, "saida ativa sem hit"),
 "recuo_meio": (["CLIP_BATUTA_RECUO_GUARDA"], .4, "guarda alta ativa sem hit"),
 "recuo_saida": (["CLIP_BATUTA_RECUO_GUARDA"], .8, "saida ativa sem hit"),
 "chute_pesado_meio": (["CLIP_BATUTA_CHUTE_PESADO"], .4, "meio ativa sem hit"),
 "chute_pesado_saida": (["CLIP_BATUTA_CHUTE_PESADO"], .8, "joelho alto ativa sem hit"),
 "rasteira_meio": (["CLIP_BATUTA_RASTEIRA"], .4, "varrida ativa sem hit"),
 "rasteira_saida": (["CLIP_BATUTA_RASTEIRA"], .8, "saida le corrida ativa sem hit"),
 "chute_aereo_meio": (["CLIP_BATUTA_CHUTE_AEREO"], .4, "aereo ativa sem hit"),
 "chute_aereo_saida": (["CLIP_BATUTA_CHUTE_AEREO"], .8, "aereo agachado ativa sem hit"),
 "soco_aereo_meio": (["CLIP_BATUTA_SOCO_AEREO"], .4, "aereo ativa sem hit"),
 "soco_aereo_saida": (["CLIP_BATUTA_SOCO_AEREO"], .8, "aereo agachado ativa sem hit"),
 "sismico_forte_meio": (["CLIP_BATUTA_PUNHO_SISMICO_FORTE"], .4, "punho no chao brilho verde ativa sem hit"),
 "sismico_forte_saida": (["CLIP_BATUTA_PUNHO_SISMICO_FORTE"], .8, "saida le carga brilho verde ativa sem hit"),
 "punho_especial_meio": (["CLIP_BATUTA_PUNHO_ESPECIAL"], .4, "carga correndo brilho verde ativa sem hit"),
 "punho_especial_saida": (["CLIP_BATUTA_PUNHO_ESPECIAL"], .8, "saida ativa sem hit"),
 "max_meio": (["CLIP_MAX_BATUTA"], .4, "carga brilho verde ativa sem hit"),
 "max_saida": (["CLIP_MAX_BATUTA"], .8, "saida le idle ativa sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO11_BATUTA_2026_12_27" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"bt11_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("v_b_") or "hit" in params: continue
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
    linhas = "\n".join(f'        "bt11_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.394.0 triplo11 Batuta: canvas 520 pes na base\n"
           "    private fun fatorPoseBt1120261227(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseDk1120261227(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseDk1120261227(pose) ?:\n        fatorPoseBt1120261227(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"bt11_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO11 = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.394.0 triplo11 Batuta (so guigo; Sombra copia le a pasta guigo)\n"
                    f"    private val POSES_PRELOAD_TRIPLO11_BATUTA = listOf({lista})\n\n"+ancora_pre, 1)
    # ramo preload rodolpho
    ramo = "POSES_PRELOAD_TRIPLO10_BATUTA +"
    # segunda ocorrencia e o uso no ramo
    idxs = [m.start() for m in re.finditer(ramo, kt)]
    assert len(idxs) >= 2, idxs
    pos = idxs[-1] + len(ramo)
    kt = kt[:pos] + "\n                        POSES_PRELOAD_TRIPLO11_BATUTA +" + kt[pos:]
    velho = 'private val VERSAO_JOGO = "0.393.0" /* TRIPLO11_DARKNESS_2026_12_27'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.394.0" /* TRIPLO11_BATUTA_2026_12_27: '
            '24 poses novas bt11_* do Batuta nos golpes registrados (folhas chroma verde da opcao D + contato triplo10, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend v_b_* sem hit do clip semantico, ticks/caixas '
            'intactos (blend 324->300/928, Batuta 288->312 poses novas); '
            'fatorPoseBt1120261227 1.1818f, preload so guigo, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, empurrao_meio palma unica, agarrao_saida/max_saida le guarda/idle, rasteira_saida le corrida, sismico/especial/max brilho verde, '
            'ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.393.0 /* TRIPLO11_DARKNESS_2026_12_27')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 456" in g and 'versionName = "0.393.0"' in g
    GRADLE.write_text(g.replace("versionCode = 456","versionCode = 457").replace('versionName = "0.393.0"','versionName = "0.394.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.394.0/457 trocas",len(trocas))
if __name__ == "__main__": main()
