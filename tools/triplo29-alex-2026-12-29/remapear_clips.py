#!/usr/bin/env python3
"""Remapeia clips: 24 a29_* Alex substituem referencia repetida
sem hit= (derivados ja zerados) do clip proprio/vizinho declarado,
ticks/caixas intactos. Versao 0.585.0/code648 -> 0.586.0/code649.
Idempotente pelo marcador. Parsing balanceado."""
import json, re
from collections import Counter
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
VIZ = ["CLIP_ENTRADA_ALEX","CLIP_TAUNT_ALEX","CLIP_VITORIA_ALEX",
       "CLIP_DERROTA_ALEX","CLIP_IDLE_ALEX","CLIP_SAIR_GUARDA_ALEX",
       "CLIP_ANDAR_ALEX","CLIP_CORRER_ALEX","CLIP_ESQUIVA_ALEX",
       "CLIP_ROLAMENTO_ALEX","CLIP_APANHAR_ALEX","CLIP_CAIR_ALEX",
       "CLIP_AGACHAR_ALEX","CLIP_PULAR_ALEX","CLIP_DASH_FRENTE_ALEX",
       "CLIP_DASH_TRAS_ALEX","CLIP_LEVANTAR_ALEX",
       "CLIP_ANDAR_TRAS_ALEX","CLIP_ANDAR_INICIO_ALEX","CLIP_BLOQUEAR_AGACHADO_ALEX"]
TEMAS = [
 ("soco","CLIP_ALEX_SOCO_PRECISO"),("chute","CLIP_ALEX_CHUTE_BAIXO"),
 ("avanco","CLIP_ALEX_AVANCO_BAIXO"),("especial","CLIP_ALEX_SUMICO_CURTO"),
 ("super","CLIP_ALEX_CORTE_COSTAS"),("empurrao","CLIP_ALEX_EMPURRAO_CD"),
 ("taunt","CLIP_TAUNT_ALEX"),("vitoria","CLIP_VITORIA_ALEX"),
 ("derrota","CLIP_DERROTA_ALEX"),("bloquear","CLIP_BLOQUEAR_ALEX"),
 ("tonto","CLIP_TONTO_ALEX"),("max","CLIP_MAX_ALEX"),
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
    if "TRIPLO29_ALEX_2026_12_29" in kt:
        print("ja aplicado"); return
    clips = clips_e_quadros(kt)
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"a29_{pose}"
        candidatos, frac_alvo = MAPA[pose]; achou = None
        for cname in candidatos:
            frames = clips.get(cname)
            if not frames: continue
            cont = Counter(f["token"] for f in frames if not f["hit"])
            cand = []
            for i, f in enumerate(frames):
                if f["hit"] or f["token"].startswith(("a29_","a_b_")): continue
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
    linhas = "\n".join(f'        "a29_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.586.0 triplo29 Alex: canvas 520 pes na base\n"
           "    private fun fatorPoseA2920261229(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseN2920261229(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseN2920261229(pose) ?:\n        fatorPoseA2920261229(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"a29_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO28_ALEX = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.586.0 triplo29 Alex (so alex; Sombra copia le a pasta alex)\n"
                    f"    private val POSES_PRELOAD_TRIPLO29_ALEX = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO27_ALEX +\n                        POSES_PRELOAD_TRIPLO28_ALEX +\n                        POSES_PRELOAD_HISTORIA_ALEX\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO27_ALEX +\n                        POSES_PRELOAD_TRIPLO28_ALEX +\n                        POSES_PRELOAD_TRIPLO29_ALEX +\n                        POSES_PRELOAD_HISTORIA_ALEX\n", 1)
    velho = 'private val VERSAO_JOGO = "0.585.0" /* TRIPLO29_NUSCAS_2026_12_29'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.586.0" /* TRIPLO29_ALEX_2026_12_29: '
            '24 poses novas a29_* do Alex prep/volta de soco/chute/avanco/especial/super/empurrao/taunt/vitoria/derrota/bloquear/tonto/max (folhas chroma magenta da opcao D + contato triplo28, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, careca bandana azul royal camiseta preta cargo azul royal munhequeiras pretas nao musculoso) canvas 520, '
            'cada uma substituindo referencia repetida sem hit do clip proprio/vizinho declarado, ticks/caixas '
            'intactos (derivados zerados, Alex 672->696 poses novas); '
            'fatorPoseA2920261229 1.1818f, preload so alex, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, sorriso largo, voltas le guarda, especial/super aura azul, empurrao prep palmas abertas, taunt sinal rock, derrota ajoelhado, tonto mao na cabeca estrelas bandana caida, max aura azul nos pes, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.585.0 /* TRIPLO29_NUSCAS_2026_12_29')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 648" in g and 'versionName = "0.585.0"' in g
    GRADLE.write_text(g.replace("versionCode = 648","versionCode = 649").replace('versionName = "0.585.0"','versionName = "0.586.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.586.0/649 trocas",len(trocas))
if __name__ == "__main__": main()
