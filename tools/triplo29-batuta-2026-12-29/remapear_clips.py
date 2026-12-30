#!/usr/bin/env python3
"""Remapeia clips: 24 bt29_* Batuta substituem referencia repetida
sem hit= (derivados ja zerados) do clip proprio/vizinho declarado,
ticks/caixas intactos. Versao 0.583.0/code646 -> 0.584.0/code647.
Idempotente pelo marcador. Parsing balanceado: hit dentro de
hurt=...copy(...) nao esconde o hit= do quadro."""
import json, re
from collections import Counter
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
VIZ = ["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_VITORIA_BATUTA",
       "CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA",
       "CLIP_ANDAR_BATUTA","CLIP_CORRER_BATUTA","CLIP_ESQUIVA_BATUTA",
       "CLIP_ROLAMENTO_BATUTA","CLIP_APANHAR_BATUTA","CLIP_CAIR_BATUTA",
       "CLIP_AGACHAR_BATUTA","CLIP_PULAR_BATUTA","CLIP_DASH_FRENTE_BATUTA",
       "CLIP_DASH_TRAS_BATUTA","CLIP_BATUTA_OMBRADA","CLIP_LEVANTAR_BATUTA",
       "CLIP_ANDAR_TRAS_BATUTA","CLIP_ANDAR_INICIO_BATUTA","CLIP_BLOQUEAR_AGACHADO_BATUTA"]
TEMAS = [
 ("soco","CLIP_BATUTA_SOCO_PESADO"),("chute","CLIP_BATUTA_CHUTE_PESADO"),
 ("sismico","CLIP_BATUTA_PUNHO_SISMICO"),("especial","CLIP_BATUTA_PUNHO_ESPECIAL"),
 ("super","CLIP_BATUTA_ONDA_GIGANTE"),("empurrao","CLIP_BATUTA_EMPURRAO_CD"),
 ("taunt","CLIP_TAUNT_BATUTA"),("vitoria","CLIP_VITORIA_BATUTA"),
 ("derrota","CLIP_DERROTA_BATUTA"),("bloquear","CLIP_BLOQUEAR_BATUTA"),
 ("tonto","CLIP_TONTO_BATUTA"),("max","CLIP_MAX_BATUTA"),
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
    if "TRIPLO29_BATUTA_2026_12_29" in kt:
        print("ja aplicado"); return
    clips = clips_e_quadros(kt)
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"bt29_{pose}"
        candidatos, frac_alvo = MAPA[pose]; achou = None
        for cname in candidatos:
            frames = clips.get(cname)
            if not frames: continue
            cont = Counter(f["token"] for f in frames if not f["hit"])
            cand = []
            for i, f in enumerate(frames):
                if f["hit"] or f["token"].startswith(("bt29_","v_b_")): continue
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
    linhas = "\n".join(f'        "bt29_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.584.0 triplo29 Batuta: canvas 520 pes na base\n"
           "    private fun fatorPoseBt2920261229(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseDk2920261229(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseDk2920261229(pose) ?:\n        fatorPoseBt2920261229(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"bt29_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO28_BATUTA = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.584.0 triplo29 Batuta (so rodolpho; Sombra copia le a pasta rodolpho)\n"
                    f"    private val POSES_PRELOAD_TRIPLO29_BATUTA = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO27_BATUTA +\n                        POSES_PRELOAD_TRIPLO28_BATUTA +\n                        POSES_PRELOAD_HISTORIA_BATUTA\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO27_BATUTA +\n                        POSES_PRELOAD_TRIPLO28_BATUTA +\n                        POSES_PRELOAD_TRIPLO29_BATUTA +\n                        POSES_PRELOAD_HISTORIA_BATUTA\n", 1)
    velho = 'private val VERSAO_JOGO = "0.583.0" /* TRIPLO29_DARKNESS_2026_12_29'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.584.0" /* TRIPLO29_BATUTA_2026_12_29: '
            '24 poses novas bt29_* do Batuta prep/volta de soco/chute/sismico/especial/super/empurrao/taunt/vitoria/derrota/bloquear/tonto/max (folhas chroma verde da opcao D + contato triplo28, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, barbudo fade alargador braco tatuado regata/bermuda cargo pretas pulseiras de cravo) canvas 520, '
            'cada uma substituindo referencia repetida sem hit do clip proprio/vizinho declarado, ticks/caixas '
            'intactos (derivados zerados 0/928, Batuta 696->720 poses novas); '
            'fatorPoseBt2920261229 1.1818f, preload so rodolpho, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, voltas le guarda, derrota ajoelhado, tonto mao na cabeca, max aura nos pes, empurrao palmas abertas, poeira verde nos pes folha2, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.583.0 /* TRIPLO29_DARKNESS_2026_12_29')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 646" in g and 'versionName = "0.583.0"' in g
    GRADLE.write_text(g.replace("versionCode = 646","versionCode = 647").replace('versionName = "0.583.0"','versionName = "0.584.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.584.0/647 trocas",len(trocas))
if __name__ == "__main__": main()
