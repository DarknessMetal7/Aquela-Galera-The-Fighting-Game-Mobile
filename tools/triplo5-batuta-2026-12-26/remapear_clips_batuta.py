#!/usr/bin/env python3
"""Remapeia clips: 24 k_* Batuta substituem slot blend v_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 469->445/904.
Versao 0.283.0/346 -> 0.284.0/347. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "tonto_balanco_frente": (["CLIP_TONTO_BATUTA"], .3, ""),
 "tonto_balanco_tras": (["CLIP_TONTO_BATUTA"], .7, ""),
 "andartras_passo_cruzado": (["CLIP_ANDAR_TRAS_BATUTA"], .35, ""),
 "andartras_guarda_baixa": (["CLIP_ANDAR_TRAS_BATUTA"], .7, ""),
 "virar_meio_perfil": (["CLIP_VIRAR_BATUTA"], .5, "costas parciais"),
 "virar_completa_punho": (["CLIP_VIRAR_BATUTA"], .9, ""),
 "rolar_entrada_ombro": (["CLIP_ROLAMENTO_BATUTA"], .2, ""),
 "rolar_meio_costas": (["CLIP_ROLAMENTO_BATUTA"], .5, "bola de costas"),
 "rolar_saida_agachado": (["CLIP_ROLAMENTO_BATUTA"], .85, ""),
 "ko_caindo_joelhos": (["CLIP_DERROTA_BATUTA","CLIP_CAIR_BATUTA"], .4, ""),
 "ko_deitado_lado": (["CLIP_DERROTA_BATUTA","CLIP_CAIR_BATUTA"], .8, ""),
 "derrota_sentado": (["CLIP_DERROTA_BATUTA"], .6, ""),
 "entrada_passo_pesado": (["CLIP_ENTRADA_BATUTA"], .25, ""),
 "entrada_bracos_cruzados": (["CLIP_ENTRADA_BATUTA"], .55, ""),
 "entrada_punho_alto": (["CLIP_ENTRADA_BATUTA"], .85, ""),
 "vitoria_bracos_abertos": (["CLIP_VITORIA_BATUTA"], .35, ""),
 "vitoria_costas": (["CLIP_VITORIA_BATUTA"], .65, "costas"),
 "vitoria_ajoelhado_punho_chao": (["CLIP_VITORIA_BATUTA"], .9, ""),
 "onda_prep_baixa": (["CLIP_BATUTA_ONDA_GIGANTE"], .25, "ativa sem hit"),
 "onda_disparo": (["CLIP_BATUTA_ONDA_GIGANTE"], .55, "ativa sem hit; palmas abertas"),
 "onda_recupera": (["CLIP_BATUTA_ONDA_GIGANTE"], .85, ""),
 "sismico_prep_alta": (["CLIP_BATUTA_PUNHO_SISMICO"], .25, "ativa sem hit"),
 "sismico_impacto_chao": (["CLIP_BATUTA_PUNHO_SISMICO"], .55, "ativa sem hit"),
 "sismico_recupera": (["CLIP_BATUTA_PUNHO_SISMICO"], .85, ""),
}
def main():
    kt = KT.read_text()
    if "TRIPLO5_BATUTA_2026_12_26" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"k_{pose}"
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
    linhas = "\n".join(f'        "k_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.284.0 triplo5 Batuta: canvas 520 pes na base\n"
           "    private fun fatorPoseKB20261226(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseZ20261226(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseZ20261226(pose) ?:\n        fatorPoseKB20261226(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"k_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO4_BATUTA = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.284.0 triplo5 Batuta (so rodolpho; Sombra le a pasta dele)\n"
                    f"    private val POSES_PRELOAD_TRIPLO5_BATUTA = listOf({lista})\n\n"+ancora_pre, 1)
    # ramo preload rodolpho: acrescenta apos TRIPLO4_BATUTA no ramo
    ramo = "POSES_PRELOAD_TRIPLO4_BATUTA"
    # segunda ocorrencia e o uso no ramo
    idxs = [m.start() for m in re.finditer(ramo, kt)]
    assert len(idxs) >= 2, idxs
    pos = idxs[-1] + len(ramo)
    kt = kt[:pos] + " +\n                        POSES_PRELOAD_TRIPLO5_BATUTA" + kt[pos:]
    velho = 'private val VERSAO_JOGO = "0.283.0" /* TRIPLO5_DARKNESS_2026_12_26'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.284.0" /* TRIPLO5_BATUTA_2026_12_26: '
            '24 poses novas k_* do Batuta (folhas chroma verde da folha D + contato triplo4, '
            'conferidas, nenhuma descartada, sem aprovacao do Guigo) canvas 520, cada uma '
            'substituindo slot blend v_b_* sem hit do clip semantico, ticks/caixas intactos '
            '(blend 469->445/904, Batuta 144->168 poses novas); fatorPoseKB20261226 1.1818f, '
            'preload so rodolpho, Sombra sem duplicar; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.283.0 /* TRIPLO5_DARKNESS_2026_12_26')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 346" in g and 'versionName = "0.283.0"' in g
    GRADLE.write_text(g.replace("versionCode = 346","versionCode = 347").replace('versionName = "0.283.0"','versionName = "0.284.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.284.0/347 trocas",len(trocas))
if __name__ == "__main__": main()
