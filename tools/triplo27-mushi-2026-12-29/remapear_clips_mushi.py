#!/usr/bin/env python3
"""Remapeia 24 mu27_* Mushi referencia repetida sem hit= clip proprio/vizinho, ticks intactos. 0.565.0/code628 -> 0.566.0/code629. Idempotente."""
import json, re
from collections import Counter
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
VIZ = ["CLIP_ENTRADA_MUSHI","CLIP_TAUNT_MUSHI","CLIP_VITORIA_MUSHI",
       "CLIP_DERROTA_MUSHI","CLIP_IDLE_MUSHI","CLIP_SAIR_GUARDA_MUSHI",
       "CLIP_ANDAR_MUSHI","CLIP_CORRER_MUSHI","CLIP_ESQUIVA_MUSHI",
       "CLIP_ROLAMENTO_MUSHI","CLIP_APANHAR_MUSHI","CLIP_CAIR_MUSHI"]
TEMAS = [
 ("palma_judo","CLIP_MUSHI_PALMA_JUDO"),("chute_judo","CLIP_MUSHI_CHUTE_JUDO"),
 ("vitoria","CLIP_VITORIA_MUSHI"),("derrota","CLIP_DERROTA_MUSHI"),
 ("bloquear","CLIP_BLOQUEAR_MUSHI"),("agachar","CLIP_AGACHAR_MUSHI"),
 ("apanhar","CLIP_APANHAR_MUSHI"),("esquiva","CLIP_ESQUIVA_MUSHI"),
 ("palma_baixa","CLIP_MUSHI_PALMA_BAIXA"),("tonto","CLIP_TONTO_MUSHI"),
 ("rolamento","CLIP_ROLAMENTO_MUSHI"),("cair","CLIP_CAIR_MUSHI"),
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
    if "TRIPLO27_MUSHI_2026_12_29" in kt:
        print("ja aplicado"); return
    clips = clips_e_quadros(kt)
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"mu27_{pose}"
        candidatos, frac_alvo = MAPA[pose]; achou = None
        for cname in candidatos:
            frames = clips.get(cname)
            if not frames: continue
            cont = Counter(f["token"] for f in frames if not f["hit"])
            cand = []
            for i, f in enumerate(frames):
                if f["hit"] or f["token"].startswith(("mu27_","m2_b_")): continue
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
    linhas = "\n".join(f'        "mu27_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.566.0 triplo27 Mushi: canvas 520 pes na base\n"
           "    private fun fatorPoseMu2720261229(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseP2720261229(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseP2720261229(pose) ?:\n        fatorPoseMu2720261229(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"mu27_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO25_MUSHI = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.566.0 triplo27 Mushi (so mushi; Sombra copia le a pasta mushi)\n"
                    f"    private val POSES_PRELOAD_TRIPLO27_MUSHI = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO25_MUSHI +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO27_MUSHI +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.565.0" /* TRIPLO27_PIU_2026_12_29'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.566.0" /* TRIPLO27_MUSHI_2026_12_29: '
            '24 poses novas mu27_* do Mushi prep/volta de palma_judo/chute_judo/vitoria/derrota/bloquear/agachar/apanhar/esquiva/palma_baixa/tonto/rolamento/cair (folhas chroma magenta da opcao E + contato triplo25, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, camiseta vermelha cargo cinza-escuro tenis azul sem avental/raio azul, apanhar_prep camiseta repintada vermelha local) canvas 520, '
            'cada uma substituindo referencia repetida sem hit do clip proprio/vizinho declarado, ticks/caixas '
            'intactos (derivados zerados 0/912, Mushi 624->648 poses novas); '
            'fatorPoseMu2720261229 1.1818f, preload so mushi, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, voltas le guarda, derrota ajoelhado, tonto mao na cabeca, rolamento sem bola, cair diagonal/horizontal, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.565.0 /* TRIPLO27_PIU_2026_12_29')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 628" in g and 'versionName = "0.565.0"' in g
    GRADLE.write_text(g.replace("versionCode = 628","versionCode = 629").replace('versionName = "0.565.0"','versionName = "0.566.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.566.0/629 trocas",len(trocas))
if __name__ == "__main__": main()
