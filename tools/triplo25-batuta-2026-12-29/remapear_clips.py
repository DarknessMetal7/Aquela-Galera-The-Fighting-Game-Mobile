#!/usr/bin/env python3
"""Remapeia clips: 24 bt25_* Batuta substituem slot blend v_b_* sem hit
do clip do golpe (3 slots blend restantes nos clips de chute; 21 referencia repetida sem hit onde o
blend do clip esgotou), ticks/caixas intactos. Blend 3->0/928 zerado.
Versao 0.547.0/code610 -> 0.548.0/code611. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "chute_pesado_meio": (["CLIP_BATUTA_CHUTE_PESADO"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.65, "preparacao/volta ativa sem hit"),
 "chute_pesado_saida": (["CLIP_BATUTA_CHUTE_PESADO"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.9, "preparacao/volta ativa sem hit"),
 "chute_aereo_subida": (["CLIP_BATUTA_CHUTE_AEREO"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.1, "preparacao/volta ativa sem hit"),
 "chute_aereo_descida": (["CLIP_BATUTA_CHUTE_AEREO"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.55, "preparacao/volta ativa sem hit"),
 "entrada_prep": (["CLIP_ENTRADA_BATUTA"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.15, "preparacao/volta ativa sem hit"),
 "entrada_volta": (["CLIP_ENTRADA_BATUTA"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.9, "preparacao/volta ativa sem hit"),
 "taunt_prep": (["CLIP_TAUNT_BATUTA"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.15, "preparacao/volta ativa sem hit"),
 "taunt_volta": (["CLIP_TAUNT_BATUTA"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.9, "preparacao/volta ativa sem hit"),
 "max_prep": (["CLIP_MAX_BATUTA"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.15, "preparacao/volta ativa sem hit"),
 "max_volta": (["CLIP_MAX_BATUTA"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.9, "preparacao/volta ativa sem hit"),
 "soco_pesado_prep": (["CLIP_BATUTA_SOCO_PESADO"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.15, "preparacao/volta ativa sem hit"),
 "soco_pesado_volta": (["CLIP_BATUTA_SOCO_PESADO"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.9, "preparacao/volta ativa sem hit"),
 "sismico_prep": (["CLIP_BATUTA_PUNHO_SISMICO"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.15, "preparacao/volta ativa sem hit"),
 "sismico_volta": (["CLIP_BATUTA_PUNHO_SISMICO"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.9, "preparacao/volta ativa sem hit"),
 "onda_prep": (["CLIP_BATUTA_ONDA_GIGANTE"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.15, "preparacao/volta ativa sem hit"),
 "onda_volta": (["CLIP_BATUTA_ONDA_GIGANTE"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.9, "preparacao/volta ativa sem hit"),
 "ombrada_prep": (["CLIP_BATUTA_OMBRADA"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.15, "preparacao/volta ativa sem hit"),
 "ombrada_volta": (["CLIP_BATUTA_OMBRADA"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.9, "preparacao/volta ativa sem hit"),
 "agarrao_prep": (["CLIP_BATUTA_AGARRAO_FORTE"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.15, "preparacao/volta ativa sem hit"),
 "agarrao_volta": (["CLIP_BATUTA_AGARRAO_FORTE"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.9, "preparacao/volta ativa sem hit"),
 "empurrao_cd_prep": (["CLIP_BATUTA_EMPURRAO_CD"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.15, "preparacao/volta ativa sem hit"),
 "empurrao_cd_volta": (["CLIP_BATUTA_EMPURRAO_CD"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.9, "preparacao/volta ativa sem hit"),
 "rasteira_prep": (["CLIP_BATUTA_RASTEIRA"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.15, "preparacao/volta ativa sem hit"),
 "rasteira_volta": (["CLIP_BATUTA_RASTEIRA"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.9, "preparacao/volta ativa sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO25_BATUTA_2026_12_29" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"bt25_{pose}"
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
        if not achou:
            from collections import Counter
            for cname in candidatos:
                if cname not in clips: continue
                ini, fim = clips[cname]
                frames = list(frame_re.finditer(kt[ini:fim]))
                cont = Counter(fm.group(1) for fm in frames)
                cand = []
                for i, fm in enumerate(frames):
                    token, params = fm.group(1), fm.group(3)
                    if "hit" in params or token.startswith(("bt25_","v_b_")): continue
                    if cont[token] < 2: continue
                    pos = ini + fm.start(1)
                    if pos in usados: continue
                    esc = re.search(r'escY = ([\d.]+)f', params)
                    dist = abs(float(esc.group(1))-1) if esc else .05
                    cand.append((dist+abs(i/max(1,len(frames)-1)-frac_alvo)*.5, pos, token, cname, i))
                if cand:
                    cand.sort(); achou = cand[0]
                    ressalva = ressalva + "; referencia repetida sem hit (blend esgotado)"
                    break
        if not achou: raise SystemExit(f"SEM SLOT {pose}")
        _, pos, token, cname, idx = achou; usados.add(pos)
        trocas.append((pos, token, alvo, cname, idx, ressalva))
    for pos, token, alvo, *_ in sorted(trocas, reverse=True):
        assert kt[pos:pos+len(token)] == token
        kt = kt[:pos]+alvo+kt[pos+len(token):]
    poses = [i["pose"] for i in MAN["poses"]]
    linhas = "\n".join(f'        "bt25_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.548.0 triplo25 Batuta: canvas 520 pes na base\n"
           "    private fun fatorPoseBt2520261229(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseDk2520261229(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseDk2520261229(pose) ?:\n        fatorPoseBt2520261229(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"bt25_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO25 = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.548.0 triplo25 Batuta (so rodolpho; Sombra copia le a pasta rodolpho)\n"
                    f"    private val POSES_PRELOAD_TRIPLO25_BATUTA = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO24_BATUTA +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO25_BATUTA +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.547.0" /* TRIPLO25_DARKNESS_2026_12_29'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.548.0" /* TRIPLO25_BATUTA_2026_12_29: '
            '24 poses novas bt25_* do Batuta chute_pesado_meio/saida, chute_aereo_subida/descida, preparacao/volta de entrada/taunt/max/soco_pesado/sismico/onda/ombrada/agarrao/empurrao_cd/rasteira (folhas chroma verde da opcao D + contato triplo24, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, barbudo fade alargador braco tatuado regata/bermuda cargo pretas pulseiras de cravo) canvas 520, '
            'cada uma substituindo slot blend v_b_* sem hit do clip proprio (3 slots blend restantes nos clips de chute; 21 referencia repetida sem hit onde o blend do clip esgotou), ticks/caixas '
            'intactos (blend 3->0/928 zerado, Batuta 624->648 poses novas); '
            'fatorPoseBt2520261229 1.1818f, preload so rodolpho, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, voltas le guarda, chute_pesado_meio le ativo, taunt_prep palma aberta, max/soco_volta aura nos pes, rasteira_prep de frente, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.547.0 /* TRIPLO25_DARKNESS_2026_12_29')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 610" in g and 'versionName = "0.547.0"' in g
    GRADLE.write_text(g.replace("versionCode = 610","versionCode = 611").replace('versionName = "0.547.0"','versionName = "0.548.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.548.0/611 trocas",len(trocas))
if __name__ == "__main__": main()
