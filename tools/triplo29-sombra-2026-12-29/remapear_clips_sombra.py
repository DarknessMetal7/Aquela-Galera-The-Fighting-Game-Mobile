#!/usr/bin/env python3
"""Remapeia 24 so29_* Sombra referencia repetida sem hit= clip proprio/vizinho, ticks intactos. 0.588.0/code651 -> 0.589.0/code652. Idempotente."""
import json, re
from collections import Counter
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
VIZ = ["CLIP_ANDAR_FIM_SOMBRA","CLIP_ANDAR_TRAS_SOMBRA","CLIP_APANHAR_AEREO_SOMBRA",
       "CLIP_DASH_TRAS_SOMBRA","CLIP_REC_AEREA_SOMBRA","CLIP_MAX_SOMBRA",
       "CLIP_POUSO_ANDAR_SOMBRA","CLIP_LEVANTAR_SOMBRA","CLIP_ENTRAR_GUARDA_SOMBRA",
       "CLIP_SAIR_GUARDA_PASSO_SOMBRA","CLIP_VIRAR_AGACHADO_SOMBRA","CLIP_VIRAR_SOMBRA",
       "CLIP_PRE_PULO_SOMBRA","CLIP_ANDAR_INICIO_SOMBRA","CLIP_CORRIDA_INICIO_SOMBRA",
       "CLIP_CORRIDA_INICIO_PARADO_SOMBRA","CLIP_DESCER_DEFESA_SOMBRA","CLIP_DESCER_SOMBRA",
       "CLIP_ENTRAR_GUARDA_AGACHADO_SOMBRA","CLIP_FREDA_SOMBRA","CLIP_POUSO_AGACHADO_SOMBRA",
       "CLIP_POUSO_CORRIDA_SOMBRA","CLIP_POUSO_SOMBRA","CLIP_SAIR_GUARDA_AGACHADO_SOMBRA",
       "CLIP_SUBIR_DEFESA_SOMBRA","CLIP_SUBIR_SOMBRA","CLIP_VIRAR_CORRIDA_SOMBRA",
       "CLIP_ENTRADA_SOMBRA","CLIP_TAUNT_SOMBRA","CLIP_VITORIA_SOMBRA",
       "CLIP_DERROTA_SOMBRA","CLIP_IDLE_SOMBRA","CLIP_SAIR_GUARDA_SOMBRA",
       "CLIP_ANDAR_SOMBRA","CLIP_CORRER_SOMBRA","CLIP_ESQUIVA_SOMBRA",
       "CLIP_ROLAMENTO_SOMBRA","CLIP_APANHAR_SOMBRA","CLIP_CAIR_SOMBRA",
       "CLIP_TONTO_SOMBRA","CLIP_BLOQUEAR_SOMBRA","CLIP_AGACHAR_SOMBRA"]  # vizinhos declarados: clips proprios esgotaram repetida/s2 livre
TEMAS = [
 ("garra_frente","CLIP_TAUNT_SOMBRA"),("garra_baixa","CLIP_AGACHAR_SOMBRA"),
 ("garra_cruzada","CLIP_BLOQUEAR_SOMBRA"),("especial","CLIP_MAX_SOMBRA"),
 ("super","CLIP_MAX_SOMBRA"),("empurrao","CLIP_DASH_FRENTE_SOMBRA"),
 ("taunt","CLIP_TAUNT_SOMBRA"),("vitoria","CLIP_VITORIA_SOMBRA"),
 ("derrota","CLIP_DERROTA_SOMBRA"),("bloquear","CLIP_BLOQUEAR_SOMBRA"),
 ("tonto","CLIP_TONTO_SOMBRA"),("max","CLIP_MAX_SOMBRA"),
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
    if "TRIPLO29_SOMBRA_2026_12_29" in kt:
        print("ja aplicado"); return
    clips = clips_e_quadros(kt)
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"so29_{pose}"
        candidatos, frac_alvo = MAPA[pose]; achou = None
        for cname in candidatos:
            frames = clips.get(cname)
            if not frames: continue
            cont = Counter(f["token"] for f in frames if not f["hit"])
            cand = []
            for i, f in enumerate(frames):
                if f["hit"] or f["token"].startswith(("so29_","s2_b_")): continue
                if cont[f["token"]] < 2 and not f["token"].startswith("s2_"): continue  # s2_* base repetida entre clips sombra (proprio esgotou repetida interna)
                if f["pos"] in usados: continue
                esc = re.search(r'escY = ([\d.]+)f', f["params"])
                dist = abs(float(esc.group(1))-1) if esc else .05
                cand.append((dist+abs(i/max(1,len(frames)-1)-frac_alvo)*.5,
                             f["pos"], f["token"], cname, i))
            if cand:
                cand.sort(); achou = cand[0]; break
        if not achou: raise SystemExit(f"SEM SLOT {pose}")
        _, pos, token, cname, idx = achou; usados.add(pos)
        ressalva = ("prep/volta sem hit; referencia base s2 repetida entre clips sem hit "
                    "(derivados zerados)" if cname == candidatos[0] else
                    f"prep/volta sem hit; vizinho {cname} declarado "
                    "(clip proprio sem repetida livre)")
        trocas.append((pos, token, alvo, cname, idx, ressalva))
    for pos, token, alvo, *_ in sorted(trocas, reverse=True):
        assert kt[pos:pos+len(token)] == token
        kt = kt[:pos]+alvo+kt[pos+len(token):]
    poses = [i["pose"] for i in MAN["poses"]]
    linhas = "\n".join(f'        "so29_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.589.0 triplo29 Sombra: canvas 520 pes na base\n"
           "    private fun fatorPoseSo2920261229(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseMu2920261229(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseMu2920261229(pose) ?:\n        fatorPoseSo2920261229(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"so29_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO28_SOMBRA = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.589.0 triplo29 Sombra (so sombra; copia de estilos le a pasta do copiado)\n"
                    f"    private val POSES_PRELOAD_TRIPLO29_SOMBRA = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO28_SOMBRA\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO28_SOMBRA +\n                        POSES_PRELOAD_TRIPLO29_SOMBRA\n", 1)
    velho = 'private val VERSAO_JOGO = "0.588.0" /* TRIPLO29_MUSHI_2026_12_29'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.589.0" /* TRIPLO29_SOMBRA_2026_12_29: '
            '24 poses novas so29_* do Sombra prep/volta de garra_frente/garra_baixa/garra_cruzada/especial/super/empurrao/taunt/vitoria/derrota/bloquear/tonto/max (folhas chroma verde da opcao D olhos vermelhos + contato triplo28, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, capuz roxo rasgado rosto vazio olhos vermelhos garras abertas nada escrito do que copiou) canvas 520, '
            'cada uma substituindo referencia repetida sem hit do clip proprio/vizinho declarado, ticks/caixas '
            'intactos (derivados zerados, Sombra 648->672 poses novas); '
            'fatorPoseSo2920261229 1.1818f, preload so sombra, copia de estilos sem duplicar; '
            'ressalvas bracos definidos/pele visivel alguns, voltas le guarda, empurrao_prep garra estendida le ativo, especial/super/max aura roxa grande, derrota curvado, tonto estrelas, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.588.0 /* TRIPLO29_MUSHI_2026_12_29')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 651" in g and 'versionName = "0.588.0"' in g
    GRADLE.write_text(g.replace("versionCode = 651","versionCode = 652").replace('versionName = "0.588.0"','versionName = "0.589.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.589.0/652 trocas",len(trocas))
if __name__ == "__main__": main()
