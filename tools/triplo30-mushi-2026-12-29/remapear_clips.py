#!/usr/bin/env python3
"""Remapeia clips: 24 mu30_* Mushi substituem referencia repetida
sem hit= (derivados ja zerados) do clip proprio/vizinho declarado,
ticks/caixas intactos. Versao 0.598.0/code661 -> 0.599.0/code662.
Idempotente pelo marcador. Parsing balanceado: hit dentro de
hurt=...copy(...) nao esconde o hit= do quadro."""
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
       "CLIP_ANDAR_TRAS_MUSHI","CLIP_ANDAR_INICIO_MUSHI","CLIP_BLOQUEAR_AGACHADO_MUSHI",
       "CLIP_BLOQUEAR_MUSHI","CLIP_TONTO_MUSHI","CLIP_MAX_MUSHI",
       "CLIP_ANDAR_FIM_MUSHI","CLIP_APANHAR_AEREO_MUSHI","CLIP_CORRIDA_INICIO_MUSHI",
       "CLIP_CORRIDA_INICIO_PARADO_MUSHI","CLIP_DESCER_MUSHI","CLIP_DESCER_DEFESA_MUSHI",
       "CLIP_ENTRAR_GUARDA_MUSHI","CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI","CLIP_FREDA_MUSHI",
       "CLIP_IMPACTO_GUARDA_MUSHI","CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI","CLIP_POUSO_MUSHI",
       "CLIP_POUSO_AGACHADO_MUSHI","CLIP_POUSO_ANDAR_MUSHI","CLIP_POUSO_CORRIDA_MUSHI",
       "CLIP_PRE_PULO_MUSHI","CLIP_REC_AEREA_MUSHI","CLIP_SAIR_GUARDA_AGACHADO_MUSHI",
       "CLIP_SAIR_GUARDA_PASSO_MUSHI","CLIP_SUBIR_MUSHI","CLIP_SUBIR_DEFESA_MUSHI",
       "CLIP_VIRAR_MUSHI","CLIP_VIRAR_AGACHADO_MUSHI","CLIP_VIRAR_CORRIDA_MUSHI",
       "CLIP_VIRAR_DEFESA_MUSHI"]
TEMAS = [
 ("entrada","CLIP_ENTRADA_MUSHI"),("idle","CLIP_IDLE_MUSHI"),
 ("andar","CLIP_ANDAR_MUSHI"),("correr","CLIP_CORRER_MUSHI"),
 ("pular","CLIP_PULAR_MUSHI"),("dash_frente","CLIP_DASH_FRENTE_MUSHI"),
 ("dash_tras","CLIP_DASH_TRAS_MUSHI"),("esquiva","CLIP_ESQUIVA_MUSHI"),
 ("rolamento","CLIP_ROLAMENTO_MUSHI"),("agachar","CLIP_AGACHAR_MUSHI"),
 ("apanhar","CLIP_APANHAR_MUSHI"),("cair","CLIP_CAIR_MUSHI"),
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
    if "TRIPLO30_MUSHI_2026_12_29" in kt:
        print("ja aplicado"); return
    clips = clips_e_quadros(kt)
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"mu30_{pose}"
        candidatos, frac_alvo = MAPA[pose]; achou = None
        for cname in candidatos:
            frames = clips.get(cname)
            if not frames: continue
            cont = Counter(f["token"] for f in frames if not f["hit"])
            cand = []
            for i, f in enumerate(frames):
                if f["hit"] or f["token"].startswith(("mu30_","m2_b_")): continue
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
    linhas = "\n".join(f'        "mu30_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.599.0 triplo30 Mushi: canvas 520 pes na base\n"
           "    private fun fatorPoseMu3020261229(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseP3020261229(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseP3020261229(pose) ?:\n        fatorPoseMu3020261229(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"mu30_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO29_MUSHI = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.599.0 triplo30 Mushi (so mushi; Sombra copia le a pasta mushi)\n"
                    f"    private val POSES_PRELOAD_TRIPLO30_MUSHI = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO28_MUSHI +\n                        POSES_PRELOAD_TRIPLO29_MUSHI +\n                        POSES_PRELOAD_HISTORIA_MUSHI\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO28_MUSHI +\n                        POSES_PRELOAD_TRIPLO29_MUSHI +\n                        POSES_PRELOAD_TRIPLO30_MUSHI +\n                        POSES_PRELOAD_HISTORIA_MUSHI\n", 1)
    velho = 'private val VERSAO_JOGO = "0.598.0" /* TRIPLO30_PIU_2026_12_29'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.599.0" /* TRIPLO30_MUSHI_2026_12_29: '
            '24 poses novas mu30_* do Mushi prep/volta de entrada/idle/andar/correr/pular/dash_frente/dash_tras/esquiva/rolamento/agachar/apanhar/cair (folhas chroma magenta da opcao E + contato triplo29, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, camiseta vermelha cargo cinza-escuro tenis azul sem avental/raio azul) canvas 520, '
            'cada uma substituindo referencia repetida sem hit do clip proprio/vizinho declarado, ticks/caixas '
            'intactos (derivados zerados 0, Mushi 696->720 poses novas); '
            'fatorPoseMu3020261229 1.1818f, preload so piu, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, voltas le guarda, rolamento sem bola engatinhando, cair diagonal, agachar palmas abertas, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.598.0 /* TRIPLO30_PIU_2026_12_29')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 661" in g and 'versionName = "0.598.0"' in g
    GRADLE.write_text(g.replace("versionCode = 661","versionCode = 662").replace('versionName = "0.598.0"','versionName = "0.599.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.599.0/662 trocas",len(trocas))
if __name__ == "__main__": main()
