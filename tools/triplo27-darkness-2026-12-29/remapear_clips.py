#!/usr/bin/env python3
"""Remapeia clips: 24 dk27_* Darkness substituem referencia repetida
sem hit= (derivados ja zerados) do clip proprio/vizinho declarado,
ticks/caixas intactos. Versao 0.560.0/code623 -> 0.561.0/code624.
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
       "CLIP_ROLAMENTO_DARKNESS","CLIP_APANHAR_DARKNESS","CLIP_CAIR_DARKNESS"]
TEMAS = [
 ("cruzada","CLIP_GARRA_CRUZADA"),("baixa","CLIP_GARRA_BAIXA"),
 ("gancho","CLIP_GARRA_GANCHO"),("rasteira","CLIP_GARRA_RASTEIRA"),
 ("rekka1","CLIP_GARRA_REKKA1"),("rekka3","CLIP_GARRAS_REKKA3"),
 ("aerea_cruzada","CLIP_GARRA_AEREA_CRUZADA"),("largo","CLIP_GARRA_LARGO"),
 ("taunt","CLIP_TAUNT_DARKNESS"),("vitoria","CLIP_VITORIA_DARKNESS"),
 ("max","CLIP_MAX_DARKNESS"),("bloquear","CLIP_BLOQUEAR_DARKNESS"),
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
    if "TRIPLO27_DARKNESS_2026_12_29" in kt:
        print("ja aplicado"); return
    clips = clips_e_quadros(kt)
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"dk27_{pose}"
        candidatos, frac_alvo = MAPA[pose]; achou = None
        for cname in candidatos:
            frames = clips.get(cname)
            if not frames: continue
            cont = Counter(f["token"] for f in frames if not f["hit"])
            cand = []
            for i, f in enumerate(frames):
                if f["hit"] or f["token"].startswith(("dk27_","w_b_")): continue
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
    linhas = "\n".join(f'        "dk27_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.561.0 triplo27 Darkness: canvas 520 pes na base\n"
           "    private fun fatorPoseDk2720261229(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseRf2620261229(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseRf2620261229(pose) ?:\n        fatorPoseDk2720261229(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"dk27_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO25 = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.561.0 triplo27 Darkness (so guigo; Sombra copia le a pasta guigo)\n"
                    f"    private val POSES_PRELOAD_TRIPLO27 = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO25 +\n                        POSES_PRELOAD_TRIPLO8 +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO25 +\n                        POSES_PRELOAD_TRIPLO27 +\n                        POSES_PRELOAD_TRIPLO8 +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.560.0" /* TRIPLO26_RAFAEL_2026_12_29'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.561.0" /* TRIPLO27_DARKNESS_2026_12_29: '
            '24 poses novas dk27_* do Darkness prep/volta de garra cruzada/baixa/gancho/rasteira/rekka1/rekka3/garra aerea cruzada/largo/taunt/vitoria/max/bloquear (folhas chroma verde da opcao D + contato triplo25, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, magrinho cabelao roxo maos sempre em garra) canvas 520, '
            'cada uma substituindo referencia repetida sem hit do clip proprio/vizinho declarado, ticks/caixas '
            'intactos (derivados zerados 0/976, Darkness 648->672 poses novas); '
            'fatorPoseDk2720261229 1.1818f, preload so guigo, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, casaco grande, voltas le guarda, largo_prep le ativo, max aura roxa grande nos pes, bloquear_volta aura residual, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.560.0 /* TRIPLO26_RAFAEL_2026_12_29')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 623" in g and 'versionName = "0.560.0"' in g
    GRADLE.write_text(g.replace("versionCode = 623","versionCode = 624").replace('versionName = "0.560.0"','versionName = "0.561.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.561.0/624 trocas",len(trocas))
if __name__ == "__main__": main()
