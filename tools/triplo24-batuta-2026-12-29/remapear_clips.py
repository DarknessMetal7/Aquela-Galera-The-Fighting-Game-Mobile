#!/usr/bin/env python3
"""Remapeia clips: 24 bt24_* Batuta substituem slot blend v_b_* sem hit
do clip do golpe (9 slots blend; 15 referencia repetida sem hit onde o
blend do clip esgotou), ticks/caixas intactos. Blend 12->3/928.
Versao 0.536.0/code599 -> 0.537.0/code600. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "chute_pesado_prep": (["CLIP_BATUTA_CHUTE_PESADO"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.15, "preparacao ativa sem hit"),
 "chute_pesado_volta": (["CLIP_BATUTA_CHUTE_PESADO"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.9, "volta ativa sem hit"),
 "chute_aereo_prep": (["CLIP_BATUTA_CHUTE_AEREO"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.15, "preparacao ativa sem hit"),
 "chute_aereo_volta": (["CLIP_BATUTA_CHUTE_AEREO"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.9, "volta ativa sem hit"),
 "vitoria_prep": (["CLIP_VITORIA_BATUTA"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.15, "preparacao ativa sem hit"),
 "vitoria_volta": (["CLIP_VITORIA_BATUTA"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.9, "volta ativa sem hit"),
 "andar_prep": (["CLIP_ANDAR_BATUTA"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.15, "preparacao ativa sem hit"),
 "andar_volta": (["CLIP_ANDAR_BATUTA"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.9, "volta ativa sem hit"),
 "andar_fim_prep": (["CLIP_ANDAR_FIM_BATUTA"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.15, "preparacao ativa sem hit"),
 "andar_fim_volta": (["CLIP_ANDAR_FIM_BATUTA"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.9, "volta ativa sem hit"),
 "virar_corrida_prep": (["CLIP_VIRAR_CORRIDA_BATUTA"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.15, "preparacao ativa sem hit"),
 "virar_corrida_volta": (["CLIP_VIRAR_CORRIDA_BATUTA"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.9, "volta ativa sem hit"),
 "virar_defesa_prep": (["CLIP_VIRAR_DEFESA_BATUTA"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.15, "preparacao ativa sem hit"),
 "virar_defesa_volta": (["CLIP_VIRAR_DEFESA_BATUTA"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.9, "volta ativa sem hit"),
 "pouso_andar_prep": (["CLIP_POUSO_ANDAR_BATUTA"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.15, "preparacao ativa sem hit"),
 "pouso_andar_volta": (["CLIP_POUSO_ANDAR_BATUTA"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.9, "volta ativa sem hit"),
 "tonto_prep": (["CLIP_TONTO_BATUTA"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.15, "preparacao ativa sem hit"),
 "tonto_volta": (["CLIP_TONTO_BATUTA"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.9, "volta ativa sem hit"),
 "agachar_prep": (["CLIP_AGACHAR_BATUTA"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.15, "preparacao ativa sem hit"),
 "agachar_volta": (["CLIP_AGACHAR_BATUTA"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.9, "volta ativa sem hit"),
 "rolamento_prep": (["CLIP_ROLAMENTO_BATUTA"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.15, "preparacao ativa sem hit"),
 "rolamento_volta": (["CLIP_ROLAMENTO_BATUTA"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.9, "volta ativa sem hit"),
 "esquiva_prep": (["CLIP_ESQUIVA_BATUTA"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.15, "preparacao ativa sem hit"),
 "esquiva_volta": (["CLIP_ESQUIVA_BATUTA"]+["CLIP_ENTRADA_BATUTA","CLIP_TAUNT_BATUTA","CLIP_DERROTA_BATUTA","CLIP_IDLE_BATUTA","CLIP_SAIR_GUARDA_BATUTA"], 0.9, "volta ativa sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO24_BATUTA_2026_12_29" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"bt24_{pose}"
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
                    if "hit" in params or token.startswith(("bt24_","v_b_")): continue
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
    linhas = "\n".join(f'        "bt24_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.537.0 triplo24 Batuta: canvas 520 pes na base\n"
           "    private fun fatorPoseBt2420261229(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseDk2420261229(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseDk2420261229(pose) ?:\n        fatorPoseBt2420261229(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"bt24_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO24 = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.537.0 triplo24 Batuta (so rodolpho; Sombra copia le a pasta rodolpho)\n"
                    f"    private val POSES_PRELOAD_TRIPLO24_BATUTA = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO23_BATUTA +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO24_BATUTA +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.536.0" /* TRIPLO24_DARKNESS_2026_12_29'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.537.0" /* TRIPLO24_BATUTA_2026_12_29: '
            '24 poses novas bt24_* do Batuta preparacao/volta de chute_pesado/chute_aereo/vitoria/andar/andar_fim/virar_corrida/virar_defesa/pouso_andar/tonto/agachar/rolamento/esquiva (folhas chroma verde da opcao D + contato triplo23, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, barbudo fade alargador braco tatuado regata/bermuda cargo pretas pulseiras de cravo) canvas 520, '
            'cada uma substituindo slot blend v_b_* sem hit do clip proprio (9 slots blend; 15 referencia repetida sem hit onde o blend do clip esgotou), ticks/caixas '
            'intactos (blend 12->3/928, Batuta 600->624 poses novas); '
            'fatorPoseBt2420261229 1.1818f, preload so rodolpho, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, voltas le guarda, andar poses semelhantes, agachar_prep le avanco, rolamento_prep horizontal sem bola, tonto_prep mao na cabeca, vitoria_volta parado, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.536.0 /* TRIPLO24_DARKNESS_2026_12_29')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 599" in g and 'versionName = "0.536.0"' in g
    GRADLE.write_text(g.replace("versionCode = 599","versionCode = 600").replace('versionName = "0.536.0"','versionName = "0.537.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.537.0/600 trocas",len(trocas))
if __name__ == "__main__": main()
