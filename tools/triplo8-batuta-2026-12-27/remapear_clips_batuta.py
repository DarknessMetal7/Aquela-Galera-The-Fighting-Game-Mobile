#!/usr/bin/env python3
"""Remapeia clips: 24 bt8_* Batuta substituem slot blend v_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 397->373/904.
Versao 0.325.0/388 -> 0.326.0/389. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "bloquear_antebracos": (["CLIP_BLOQUEAR_BATUTA"], .5, ""),
 "bloquear_agachado": (["CLIP_BLOQUEAR_AGACHADO_BATUTA"], .5, ""),
 "agachar_mao_joelho": (["CLIP_AGACHAR_BATUTA"], .5, ""),
 "impacto_guarda_recua": (["CLIP_IMPACTO_GUARDA_BATUTA"], .5, ""),
 "impacto_agachado_recua": (["CLIP_IMPACTO_GUARDA_AGACHADO_BATUTA"], .5, "cabeca baixa"),
 "apanhar_tronco": (["CLIP_APANHAR_BATUTA"], .5, "dente rangendo"),
 "apanhar_aereo_caindo": (["CLIP_APANHAR_AEREO_BATUTA"], .5, "aereo"),
 "soco_baixo_prep": (["CLIP_BATUTA_SOCO_BAIXO"], .25, "ativa sem hit"),
 "rasteira_perna_chao": (["CLIP_BATUTA_RASTEIRA"], .5, "ativa sem hit"),
 "dash_tras_passo": (["CLIP_DASH_TRAS_BATUTA"], .5, "le avanco aereo"),
 "virar_agachado_olhar": (["CLIP_VIRAR_AGACHADO_BATUTA"], .5, "costas parcial"),
 "pouso_joelhos": (["CLIP_POUSO_BATUTA"], .5, ""),
 "pouso_agachado_mao_chao": (["CLIP_POUSO_AGACHADO_BATUTA"], .5, ""),
 "entrar_guarda_passo": (["CLIP_ENTRAR_GUARDA_BATUTA"], .5, ""),
 "sair_guarda_relaxa": (["CLIP_SAIR_GUARDA_BATUTA"], .5, "relaxado"),
 "subir_guarda": (["CLIP_SUBIR_BATUTA"], .5, "vizinho descer"),
 "descer_agachando": (["CLIP_DESCER_BATUTA"], .5, "vizinho subir"),
 "pre_pulo_agachado": (["CLIP_PULAR_BATUTA"], .1, "slot pular, pre_pulo sem blend"),
 "corrida_inicio_lanco": (["CLIP_CORRIDA_INICIO_BATUTA"], .25, ""),
 "andar_inicio_passo": (["CLIP_ANDAR_INICIO_BATUTA"], .25, ""),
 "andar_fim_guarda": (["CLIP_ANDAR_FIM_BATUTA"], .75, ""),
 "recuo_guarda_passo": (["CLIP_BATUTA_RECUO_GUARDA"], .5, ""),
 "agarrao_forte_prep": (["CLIP_BATUTA_AGARRAO_FORTE"], .25, "ativa sem hit palmas abertas"),
 "empurrao_cd_prep": (["CLIP_BATUTA_EMPURRAO_CD"], .25, "ativa sem hit palmas"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO8_BATUTA_2026_12_27" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"bt8_{pose}"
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
    linhas = "\n".join(f'        "bt8_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.326.0 triplo8 Batuta: canvas 520 pes na base\n"
           "    private fun fatorPoseBt8Batuta20261227(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseBt7Batuta20261227(pose) ?:"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseBt8Batuta20261227(pose) ?:\n        fatorPoseBt7Batuta20261227(pose) ?:", 1)
    ancora_fun = "    private fun fatorPoseBt7Batuta20261227(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"bt8_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO8 = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.326.0 triplo8 Batuta (so rodolpho; Sombra copia le a pasta dele)\n"
                    f"    private val POSES_PRELOAD_TRIPLO8_BATUTA = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO8 +\n"
    assert kt.count(ramo) == 1
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO8_BATUTA +\n" + ramo, 1)
    velho = 'private val VERSAO_JOGO = "0.325.0" /* TRIPLO8_DARKNESS_2026_12_27:'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.326.0" /* TRIPLO8_BATUTA_2026_12_27: '
            '24 poses novas bt8_* do Batuta (folhas chroma verde da folha D + contato triplo7, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend v_b_* sem hit do clip semantico, ticks/caixas '
            'intactos (blend 397->373/904, Batuta 216->240 poses novas); '
            'fatorPoseBt8Batuta20261227 1.1818f, preload so rodolpho, Sombra sem duplicar; '
            'ressalvas bracos definidos, apanhar dente rangendo, dash tras le avanco, '
            'virar costas parcial, sair guarda relaxado, subir/descer vizinhos, ativas sem hit; '
            'Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.325.0 /* TRIPLO8_DARKNESS_2026_12_27:')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 388" in g and 'versionName = "0.325.0"' in g
    GRADLE.write_text(g.replace("versionCode = 388","versionCode = 389").replace('versionName = "0.325.0"','versionName = "0.326.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.326.0/389 trocas",len(trocas))
if __name__ == "__main__": main()
