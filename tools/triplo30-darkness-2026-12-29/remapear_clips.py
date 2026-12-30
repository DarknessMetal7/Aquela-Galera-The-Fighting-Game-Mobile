#!/usr/bin/env python3
"""Remapeia clips: 24 dk30_* Darkness substituem referencia repetida
sem hit= (derivados ja zerados) do clip proprio/vizinho declarado,
ticks/caixas intactos. Versao 0.593.0/code656 -> 0.594.0/code657.
Idempotente pelo marcador. Parsing balanceado: hit dentro de
hurt=...copy(...) nao esconde o hit= do quadro."""
import json, re
from collections import Counter
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
VIZ = ["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_VITORIA_DARKNESS",
       "CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS",
       "CLIP_ANDAR_DARKNESS","CLIP_CORRER_DARKNESS","CLIP_ESQUIVA_DARKNESS",
       "CLIP_ROLAMENTO_DARKNESS","CLIP_APANHAR_DARKNESS","CLIP_CAIR_DARKNESS",
       "CLIP_ANDAR_FIM_DARKNESS","CLIP_ANDAR_INICIO_DARKNESS","CLIP_ANDAR_TRAS_DARKNESS",
       "CLIP_APANHAR_AEREO_DARKNESS","CLIP_BLOQUEAR_DARKNESS","CLIP_BLOQUEAR_AGACHADO_DARKNESS",
       "CLIP_CORRIDA_INICIO_DARKNESS","CLIP_DASH_FRENTE_DARKNESS","CLIP_DASH_TRAS_DARKNESS",
       "CLIP_DESCER_DARKNESS","CLIP_ENTRAR_GUARDA_DARKNESS","CLIP_FREDA_DARKNESS",
       "CLIP_GARRA_ESPECIAL_DARKNESS","CLIP_IMPACTO_GUARDA_DARKNESS","CLIP_LEVANTAR_DARKNESS",
       "CLIP_MAX_DARKNESS","CLIP_POUSO_DARKNESS","CLIP_POUSO_ANDAR_DARKNESS",
       "CLIP_PRE_PULO_DARKNESS","CLIP_PULAR_DARKNESS","CLIP_REC_AEREA_DARKNESS",
       "CLIP_SUBIR_DARKNESS","CLIP_TONTO_DARKNESS","CLIP_VIRAR_DARKNESS","CLIP_AGACHAR_DARKNESS"]
TEMAS = [
 ("entrada","CLIP_ENTRADA_DARKNESS"),("idle","CLIP_IDLE_DARKNESS"),
 ("andar","CLIP_ANDAR_DARKNESS"),("correr","CLIP_CORRER_DARKNESS"),
 ("pular","CLIP_PULAR_DARKNESS"),("dash_frente","CLIP_DASH_FRENTE_DARKNESS"),
 ("dash_tras","CLIP_DASH_TRAS_DARKNESS"),("esquiva","CLIP_ESQUIVA_DARKNESS"),
 ("rolamento","CLIP_ROLAMENTO_DARKNESS"),("agachar","CLIP_AGACHAR_DARKNESS"),
 ("apanhar","CLIP_APANHAR_DARKNESS"),("cair","CLIP_CAIR_DARKNESS"),
]
MAPA = {}
for tema, clip in TEMAS:
    MAPA[f"{tema}_prep_garras"] = ([clip]+VIZ, 0.15)
    MAPA[f"{tema}_volta_garras"] = ([clip]+VIZ, 0.9)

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
    if "TRIPLO30_DARKNESS_2026_12_29" in kt:
        print("ja aplicado"); return
    clips = clips_e_quadros(kt)
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"dk30_{pose}"
        candidatos, frac_alvo = MAPA[pose]; achou = None
        for cname in candidatos:
            frames = clips.get(cname)
            if not frames: continue
            cont = Counter(f["token"] for f in frames if not f["hit"])
            cand = []
            for i, f in enumerate(frames):
                if f["hit"] or f["token"].startswith(("dk30_","w_b_")): continue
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
    linhas = "\n".join(f'        "dk30_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.594.0 triplo30 Darkness: canvas 520 pes na base\n"
           "    private fun fatorPoseDk3020261229(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPosePv2920261229(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPosePv2920261229(pose) ?:\n        fatorPoseDk3020261229(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"dk30_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO25 = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.594.0 triplo30 Darkness (so guigo; Sombra copia le a pasta guigo)\n"
                    f"    private val POSES_PRELOAD_TRIPLO30 = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO28 +\n                        POSES_PRELOAD_TRIPLO29 +\n                        POSES_PRELOAD_TRIPLO8 +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO28 +\n                        POSES_PRELOAD_TRIPLO29 +\n                        POSES_PRELOAD_TRIPLO30 +\n                        POSES_PRELOAD_TRIPLO8 +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.593.0" /* TRIPLO29_PV_2026_12_29'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.594.0" /* TRIPLO30_DARKNESS_2026_12_29: '
            '24 poses novas dk30_* do Darkness prep/volta de entrada/idle/andar/correr/pular/dash_frente/dash_tras/esquiva/rolamento/agachar/apanhar/cair (folhas chroma verde da opcao D + contato triplo29, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, magrinho cabelao roxo maos sempre em garra) canvas 520, '
            'cada uma substituindo referencia repetida sem hit do clip proprio/vizinho declarado, ticks/caixas '
            'intactos (derivados zerados 0, Darkness 720->744 poses novas); '
            'fatorPoseDk3020261229 1.1818f, preload so guigo, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, casaco grande, voltas le guarda, rolamento sem bola, cair diagonal/ajoelhado, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.593.0 /* TRIPLO29_PV_2026_12_29')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 656" in g and 'versionName = "0.593.0"' in g
    GRADLE.write_text(g.replace("versionCode = 656","versionCode = 657").replace('versionName = "0.593.0"','versionName = "0.594.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.594.0/657 trocas",len(trocas))
if __name__ == "__main__": main()
