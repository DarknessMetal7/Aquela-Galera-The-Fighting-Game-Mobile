#!/usr/bin/env python3
"""Remapeia clips: 24 dk25_* Darkness substituem slot blend w_b_* sem hit
do clip do golpe, ticks/caixas intactos. Blend 16->0/976.
Versao 0.546.0/code609 -> 0.547.0/code610. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "rekka2_prep_garras": (["CLIP_GARRAS_REKKA2"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.15, "preparacao/volta ativa sem hit"),
 "rekka2_volta_garras": (["CLIP_GARRAS_REKKA2"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.9, "preparacao/volta ativa sem hit"),
 "recuo_prep_garras": (["CLIP_GARRA_RECUO"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.15, "preparacao/volta ativa sem hit"),
 "recuo_volta_garras": (["CLIP_GARRA_RECUO"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.9, "preparacao/volta ativa sem hit"),
 "virar_corrida_prep_garras": (["CLIP_VIRAR_CORRIDA_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.15, "preparacao/volta ativa sem hit"),
 "virar_corrida_volta_garras": (["CLIP_VIRAR_CORRIDA_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.9, "preparacao/volta ativa sem hit"),
 "tonto_prep_garras": (["CLIP_TONTO_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.35, "preparacao/volta ativa sem hit"),
 "tonto_balanco_garras": (["CLIP_TONTO_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.4, "preparacao/volta ativa sem hit"),
 "tonto_cambaleio_garras": (["CLIP_TONTO_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.45, "preparacao/volta ativa sem hit"),
 "tonto_volta_garras": (["CLIP_TONTO_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.65, "preparacao/volta ativa sem hit"),
 "tonto_recupera_garras": (["CLIP_TONTO_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.75, "preparacao/volta ativa sem hit"),
 "subir_prep_garras": (["CLIP_SUBIR_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.15, "preparacao/volta ativa sem hit"),
 "subir_volta_garras": (["CLIP_SUBIR_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.9, "preparacao/volta ativa sem hit"),
 "pouso_corrida_prep_garras": (["CLIP_POUSO_CORRIDA_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.15, "preparacao/volta ativa sem hit"),
 "pouso_corrida_volta_garras": (["CLIP_POUSO_CORRIDA_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.9, "preparacao/volta ativa sem hit"),
 "pouso_andar_prep_garras": (["CLIP_POUSO_ANDAR_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.15, "preparacao/volta ativa sem hit"),
 "pouso_andar_volta_garras": (["CLIP_POUSO_ANDAR_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.9, "preparacao/volta ativa sem hit"),
 "pouso_agachado_prep_garras": (["CLIP_POUSO_AGACHADO_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.15, "preparacao/volta ativa sem hit"),
 "entrar_guarda_prep_garras": (["CLIP_ENTRAR_GUARDA_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.15, "preparacao/volta ativa sem hit"),
 "corrida_inicio_prep_garras": (["CLIP_CORRIDA_INICIO_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.15, "preparacao/volta ativa sem hit"),
 "corrida_inicio_volta_garras": (["CLIP_CORRIDA_INICIO_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.9, "preparacao/volta ativa sem hit"),
 "andar_tras_prep_garras": (["CLIP_ANDAR_TRAS_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.15, "preparacao/volta ativa sem hit"),
 "andar_tras_volta_garras": (["CLIP_ANDAR_TRAS_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.9, "preparacao/volta ativa sem hit"),
 "impacto_guarda_agachado_prep_garras": (["CLIP_IMPACTO_GUARDA_AGACHADO_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.15, "preparacao/volta ativa sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO25_DARKNESS_2026_12_29" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"dk25_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("w_b_") or "hit" in params: continue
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
                    if "hit" in params or token.startswith(("dk25_","w_b_")): continue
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
    linhas = "\n".join(f'        "dk25_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.547.0 triplo25 Darkness: canvas 520 pes na base\n"
           "    private fun fatorPoseDk2520261229(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPosePv2420261229(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPosePv2420261229(pose) ?:\n        fatorPoseDk2520261229(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"dk25_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO24_PV = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.547.0 triplo25 Darkness (so guigo; Sombra copia le a pasta guigo)\n"
                    f"    private val POSES_PRELOAD_TRIPLO25 = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO22 +\n                        POSES_PRELOAD_TRIPLO8 +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO22 +\n                        POSES_PRELOAD_TRIPLO23 +\n                        POSES_PRELOAD_TRIPLO24 +\n                        POSES_PRELOAD_TRIPLO25 +\n                        POSES_PRELOAD_TRIPLO8 +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.546.0" /* TRIPLO24_PV_2026_12_29'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.547.0" /* TRIPLO25_DARKNESS_2026_12_29: '
            '24 poses novas dk25_* do Darkness preparacao/volta de rekka2/recuo/virar_corrida/tonto/subir/pouso_corrida/pouso_andar/pouso_agachado/entrar_guarda/corrida_inicio/andar_tras/impacto_guarda_agachado (folhas chroma verde da opcao D + contato triplo24, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, magrinho cabelao roxo maos sempre em garra) canvas 520, '
            'cada uma substituindo slot blend w_b_* sem hit do clip proprio, ticks/caixas '
            'intactos (blend 33->16/976, Darkness 600->624 poses novas); '
            'fatorPoseDk2520261229 1.1818f, preload so guigo, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, casaco grande, voltas le guarda, pouso_corrida/corrida_inicio no ar, andar_tras le andar, impacto agachado bracos cruzados rosto coberto, ativas sem hit; preload triplo23/24/25 no ramo guigo; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.546.0 /* TRIPLO24_PV_2026_12_29')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 609" in g and 'versionName = "0.546.0"' in g
    GRADLE.write_text(g.replace("versionCode = 609","versionCode = 610").replace('versionName = "0.546.0"','versionName = "0.547.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.547.0/610 trocas",len(trocas))
if __name__ == "__main__": main()
