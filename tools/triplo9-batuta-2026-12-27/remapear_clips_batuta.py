#!/usr/bin/env python3
"""Remapeia clips: 24 bt9_* Batuta substituem slot blend v_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 373->349/904.
Versao 0.336.0/399 -> 0.337.0/400. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "entrada_passo": (["CLIP_ENTRADA_BATUTA"], .5, ""),
 "taunt_chamando": (["CLIP_TAUNT_BATUTA"], .5, "palma aberta"),
 "vitoria_punho_alto": (["CLIP_VITORIA_BATUTA"], .5, "sorriso"),
 "tonto_cambaleia": (["CLIP_TONTO_BATUTA"], .5, "maos na cabeca"),
 "derrota_joelhos": (["CLIP_DERROTA_BATUTA"], .75, "rosto escondido"),
 "andar_passo": (["CLIP_ANDAR_BATUTA"], .5, ""),
 "andar_tras_passo": (["CLIP_ANDAR_TRAS_BATUTA"], .5, "le andar frente"),
 "correr_passada": (["CLIP_CORRER_BATUTA"], .5, ""),
 "pular_subindo": (["CLIP_PULAR_BATUTA"], .25, ""),
 "rolamento_bola": (["CLIP_ROLAMENTO_BATUTA"], .5, "bola rosto escondido"),
 "esquiva_passo": (["CLIP_ESQUIVA_BATUTA"], .5, "le recuo"),
 "cair_costas": (["CLIP_CAIR_BATUTA"], .5, "horizontal"),
 "levantar_apoio": (["CLIP_LEVANTAR_BATUTA"], .5, ""),
 "rec_aerea_giro": (["CLIP_REC_AEREA_BATUTA"], .5, ""),
 "max_aura": (["CLIP_MAX_BATUTA"], .5, "aura roxa pes"),
 "virar_defesa": (["CLIP_VIRAR_DEFESA_BATUTA"], .5, "costas parcial"),
 "freada_poeira": (["CLIP_FREDA_BATUTA"], .75, "poeira marrom"),
 "ombrada_prep": (["CLIP_BATUTA_OMBRADA"], .25, "ativa sem hit"),
 "onda_prep": (["CLIP_BATUTA_ONDA_GIGANTE"], .9, "ativa sem hit slot fim"),
 "sismico_prep": (["CLIP_BATUTA_PUNHO_SISMICO_FORTE"], .25, "ativa sem hit"),
 "chute_pesado_prep": (["CLIP_BATUTA_CHUTE_PESADO"], .25, "ativa sem hit"),
 "soco_pesado_prep": (["CLIP_BATUTA_SOCO_PESADO"], .25, "ativa sem hit"),
 "especial_prep": (["CLIP_BATUTA_PUNHO_ESPECIAL"], .25, "ativa sem hit brilho roxo"),
 "recuo_saida": (["CLIP_BATUTA_RECUO_GUARDA"], .75, ""),
}
def main():
    kt = KT.read_text()
    if "TRIPLO9_BATUTA_2026_12_27" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"bt9_{pose}"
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
    linhas = "\n".join(f'        "bt9_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.337.0 triplo9 Batuta: canvas 520 pes na base\n"
           "    private fun fatorPoseBt9Batuta20261227(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseBt8Batuta20261227(pose) ?:"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseBt9Batuta20261227(pose) ?:\n        fatorPoseBt8Batuta20261227(pose) ?:", 1)
    ancora_fun = "    private fun fatorPoseBt8Batuta20261227(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"bt9_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO9 = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.337.0 triplo9 Batuta (so rodolpho; Sombra copia le a pasta dele)\n"
                    f"    private val POSES_PRELOAD_TRIPLO9_BATUTA = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO9 +\n"
    assert kt.count(ramo) == 1
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO9_BATUTA +\n" + ramo, 1)
    velho = 'private val VERSAO_JOGO = "0.336.0" /* TRIPLO9_DARKNESS_2026_12_27:'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.337.0" /* TRIPLO9_BATUTA_2026_12_27: '
            '24 poses novas bt9_* do Batuta (folhas chroma verde da folha D + contato triplo8, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend v_b_* sem hit do clip semantico, ticks/caixas '
            'intactos (blend 373->349/904, Batuta 240->264 poses novas); '
            'fatorPoseBt9Batuta20261227 1.1818f, preload so rodolpho, Sombra sem duplicar; '
            'ressalvas bracos definidos, taunt palma aberta, vitoria sorriso, tonto maos na cabeca, '
            'rolamento bola, cair horizontal, MAX aura roxa, freada poeira, ativas sem hit; '
            'Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.336.0 /* TRIPLO9_DARKNESS_2026_12_27:')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 399" in g and 'versionName = "0.336.0"' in g
    GRADLE.write_text(g.replace("versionCode = 399","versionCode = 400").replace('versionName = "0.336.0"','versionName = "0.337.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.337.0/400 trocas",len(trocas))
if __name__ == "__main__": main()
