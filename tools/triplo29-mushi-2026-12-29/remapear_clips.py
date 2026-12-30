#!/usr/bin/env python3
"""Remapeia clips: 24 mu29_* Mushi substituem referencia repetida
sem hit= (derivados ja zerados) do clip proprio/vizinho declarado,
ticks/caixas intactos. Versao 0.587.0/code650 -> 0.588.0/code651.
Idempotente pelo marcador. Parsing balanceado."""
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
       "CLIP_ROLAMENTO_MUSHI","CLIP_APANHAR_MUSHI","CLIP_CAIR_MUSHI",
       "CLIP_AGACHAR_MUSHI","CLIP_PULAR_MUSHI","CLIP_DASH_FRENTE_MUSHI",
       "CLIP_DASH_TRAS_MUSHI","CLIP_LEVANTAR_MUSHI",
       "CLIP_ANDAR_TRAS_MUSHI","CLIP_ANDAR_INICIO_MUSHI","CLIP_BLOQUEAR_AGACHADO_MUSHI"]
TEMAS = [
 ("palma","CLIP_MUSHI_PALMA_JUDO"),("chute","CLIP_MUSHI_CHUTE_JUDO"),
 ("projecao","CLIP_MUSHI_PROJECAO"),("especial","CLIP_MUSHI_JUDO_LONGE"),
 ("super","CLIP_MUSHI_QUEDA_PESADA"),("empurrao","CLIP_MUSHI_EMPURRAO_CD"),
 ("taunt","CLIP_TAUNT_MUSHI"),("vitoria","CLIP_VITORIA_MUSHI"),
 ("derrota","CLIP_DERROTA_MUSHI"),("bloquear","CLIP_BLOQUEAR_MUSHI"),
 ("tonto","CLIP_TONTO_MUSHI"),("max","CLIP_MAX_MUSHI"),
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
    if "TRIPLO29_MUSHI_2026_12_29" in kt:
        print("ja aplicado"); return
    clips = clips_e_quadros(kt)
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"mu29_{pose}"
        candidatos, frac_alvo = MAPA[pose]; achou = None
        for cname in candidatos:
            frames = clips.get(cname)
            if not frames: continue
            cont = Counter(f["token"] for f in frames if not f["hit"])
            cand = []
            for i, f in enumerate(frames):
                if f["hit"] or f["token"].startswith(("mu29_","m2_b_")): continue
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
    linhas = "\n".join(f'        "mu29_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.588.0 triplo29 Mushi: canvas 520 pes na base\n"
           "    private fun fatorPoseMu2920261229(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseP2920261229(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseP2920261229(pose) ?:\n        fatorPoseMu2920261229(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"mu29_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO28_MUSHI = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.588.0 triplo29 Mushi (so mushi; Sombra copia le a pasta mushi)\n"
                    f"    private val POSES_PRELOAD_TRIPLO29_MUSHI = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO27_MUSHI +\n                        POSES_PRELOAD_TRIPLO28_MUSHI +\n                        POSES_PRELOAD_HISTORIA_MUSHI\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO27_MUSHI +\n                        POSES_PRELOAD_TRIPLO28_MUSHI +\n                        POSES_PRELOAD_TRIPLO29_MUSHI +\n                        POSES_PRELOAD_HISTORIA_MUSHI\n", 1)
    velho = 'private val VERSAO_JOGO = "0.587.0" /* TRIPLO29_PIU_2026_12_29'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.588.0" /* TRIPLO29_MUSHI_2026_12_29: '
            '24 poses novas mu29_* do Mushi prep/volta de palma/chute/projecao/especial/super/empurrao/taunt/vitoria/derrota/bloquear/tonto/max (folhas chroma magenta da opcao E + contato triplo28, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, camiseta vermelha cargo cinza-escuro tenis azul sem avental/raio azul) canvas 520, '
            'cada uma substituindo referencia repetida sem hit do clip proprio/vizinho declarado, ticks/caixas '
            'intactos (derivados zerados, Mushi 672->696 poses novas); '
            'fatorPoseMu2920261229 1.1818f, preload so mushi, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, voltas le guarda, taunt polegar pra baixo, vitoria bracos cruzados, derrota ajoelhado, tonto estrelas, max aura de fogo grande, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.587.0 /* TRIPLO29_PIU_2026_12_29')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 650" in g and 'versionName = "0.587.0"' in g
    GRADLE.write_text(g.replace("versionCode = 650","versionCode = 651").replace('versionName = "0.587.0"','versionName = "0.588.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.588.0/651 trocas",len(trocas))
if __name__ == "__main__": main()
