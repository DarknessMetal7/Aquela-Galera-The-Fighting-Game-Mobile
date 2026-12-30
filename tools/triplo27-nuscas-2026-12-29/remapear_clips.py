#!/usr/bin/env python3
"""Remapeia 24 n27_* Nuscas referencia repetida sem hit= clip proprio/vizinho, ticks intactos. 0.562.0/code625 -> 0.563.0/code626. Idempotente."""
import json, re
from collections import Counter
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
VIZ = ["CLIP_ENTRADA_NUSCAS","CLIP_TAUNT_NUSCAS","CLIP_VITORIA_NUSCAS",
       "CLIP_DERROTA_NUSCAS","CLIP_IDLE_NUSCAS","CLIP_SAIR_GUARDA_NUSCAS",
       "CLIP_ANDAR_NUSCAS","CLIP_CORRER_NUSCAS","CLIP_ESQUIVA_NUSCAS",
       "CLIP_ROLAMENTO_NUSCAS","CLIP_APANHAR_NUSCAS","CLIP_CAIR_NUSCAS"]
TEMAS = [
 ("samambaia","CLIP_NUSCAS_GIRO_SAMAMBAIA_TOTAL"),("chute_rodado_forte","CLIP_NUSCAS_CHUTE_RODADO_FORTE"),
 ("vitoria","CLIP_VITORIA_NUSCAS"),("derrota","CLIP_DERROTA_NUSCAS"),
 ("bloquear","CLIP_BLOQUEAR_NUSCAS"),("agachar","CLIP_AGACHAR_NUSCAS"),
 ("apanhar","CLIP_APANHAR_NUSCAS"),("esquiva","CLIP_ESQUIVA_NUSCAS"),
 ("soco_baixo","CLIP_NUSCAS_SOCO_BAIXO"),("tonto","CLIP_TONTO_NUSCAS"),
 ("rolamento","CLIP_ROLAMENTO_NUSCAS"),("cair","CLIP_CAIR_NUSCAS"),
]
MAPA = {}
for tema, clip in TEMAS:
    MAPA[f"{tema}_prep"] = ([clip]+VIZ, 0.15)
    MAPA[f"{tema}_volta"] = ([clip]+VIZ, 0.9)

def clips_e_quadros(kt):
    clips = {}
    for m in re.finditer(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\(', kt):
        i = m.end(); depth = 1; j = i
        while depth and j < len(kt):
            if kt[j] == '(': depth += 1
            elif kt[j] == ')': depth -= 1
            j += 1
        body = kt[i:j-1]
        frames = []
        for fm in re.finditer(r'QuadroAnim\("([^"]+)",\s*(\d+)', body):
            k = fm.end(); d = 1
            while d and k < len(body):
                if body[k] == '(': d += 1
                elif body[k] == ')': d -= 1
                k += 1
            params = body[fm.end():k-1]
            frames.append({"token": fm.group(1), "hit": "hit" in params,
                           "params": params, "pos": i + fm.start(1)})
        clips[m.group(1)] = frames
    return clips

def main():
    kt = KT.read_text()
    if "TRIPLO27_NUSCAS_2026_12_29" in kt:
        print("ja aplicado"); return
    clips = clips_e_quadros(kt)
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"n27_{pose}"
        candidatos, frac_alvo = MAPA[pose]; achou = None
        for cname in candidatos:
            frames = clips.get(cname)
            if not frames: continue
            cont = Counter(f["token"] for f in frames if not f["hit"])
            cand = []
            for i, f in enumerate(frames):
                if f["hit"] or f["token"].startswith(("n27_","u_b_")): continue
                if cont[f["token"]] < 2: continue
                if f["pos"] in usados: continue
                esc = re.search(r'escY = ([\d.]+)f', f["params"])
                dist = abs(float(esc.group(1))-1) if esc else .05
                cand.append((dist+abs(i/max(1,len(frames)-1)-frac_alvo)*.5,
                             f["pos"], f["token"], cname, i))
            if cand:
                cand.sort(); achou = cand[0]; break
        if not achou: raise SystemExit(f"SEM SLOT {pose}")
        _, pos, token, cname, idx = achou; usados.add(pos)
        ressalva = ("prep/volta sem hit; referencia repetida sem hit "
                    "(derivados zerados)" if cname == candidatos[0] else
                    f"prep/volta sem hit; vizinho {cname} declarado "
                    "(clip proprio sem repetida livre)")
        trocas.append((pos, token, alvo, cname, idx, ressalva))
    for pos, token, alvo, *_ in sorted(trocas, reverse=True):
        assert kt[pos:pos+len(token)] == token
        kt = kt[:pos]+alvo+kt[pos+len(token):]
    poses = [i["pose"] for i in MAN["poses"]]
    linhas = "\n".join(f'        "n27_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.563.0 triplo27 Nuscas: canvas 520 pes na base\n"
           "    private fun fatorPoseN2720261229(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseBt2720261229(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseBt2720261229(pose) ?:\n        fatorPoseN2720261229(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"n27_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO25 = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.563.0 triplo27 Nuscas (so nuscas; Sombra copia le a pasta nuscas)\n"
                    f"    private val POSES_PRELOAD_TRIPLO27_NUSCAS = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO26_NUSCAS +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO27_NUSCAS +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.562.0" /* TRIPLO27_BATUTA_2026_12_29'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.563.0" /* TRIPLO27_NUSCAS_2026_12_29: '
            '24 poses novas n27_* do Nuscas prep/volta de samambaia/chute_rodado_forte/vitoria/derrota/bloquear/agachar/apanhar/esquiva/soco_baixo/tonto/rolamento/cair (folhas chroma magenta da opcao D + contato triplo26, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, cabelo cacheado escuro barba cheia camiseta verde-oliva cargo preta magro sem casaco/touca/computador) canvas 520, '
            'cada uma substituindo referencia repetida sem hit do clip proprio/vizinho declarado, ticks/caixas '
            'intactos (derivados zerados 0/942, Nuscas 624->648 poses novas); '
            'fatorPoseN2720261229 1.1818f, preload so nuscas, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, voltas le guarda, vitoria_prep braco erguido, derrota ajoelhado, tonto maos na cabeca estrelas, rolamento sem bola, cair diagonal, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.562.0 /* TRIPLO27_BATUTA_2026_12_29')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 625" in g and 'versionName = "0.562.0"' in g
    GRADLE.write_text(g.replace("versionCode = 625","versionCode = 626").replace('versionName = "0.562.0"','versionName = "0.563.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.563.0/626 trocas",len(trocas))
if __name__ == "__main__": main()
