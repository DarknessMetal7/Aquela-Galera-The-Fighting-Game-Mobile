#!/usr/bin/env python3
"""Remapeia clips: 24 dk24_* Darkness substituem slot blend w_b_* sem hit
do clip do golpe, ticks/caixas intactos. Blend 33->16/976.
Versao 0.535.0/code598 -> 0.536.0/code599. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "garra_rasteira_prep_garras": (["CLIP_GARRA_RASTEIRA"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "garra_rasteira_volta_garras": (["CLIP_GARRA_RASTEIRA"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.9, "volta ativa sem hit"),
 "rekka3_prep_garras": (["CLIP_GARRAS_REKKA3"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "rekka3_volta_garras": (["CLIP_GARRAS_REKKA3"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.9, "volta ativa sem hit"),
 "garra_descendente_prep_garras": (["CLIP_GARRA_DESCENDENTE"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "garra_descendente_volta_garras": (["CLIP_GARRA_DESCENDENTE"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.9, "volta ativa sem hit"),
 "vitoria_prep_garras": (["CLIP_VITORIA_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "vitoria_volta_garras": (["CLIP_VITORIA_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.9, "volta ativa sem hit"),
 "apanhar_aereo_prep_garras": (["CLIP_APANHAR_AEREO_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "apanhar_aereo_volta_garras": (["CLIP_APANHAR_AEREO_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.9, "volta ativa sem hit"),
 "tonto_prep_garras": (["CLIP_TONTO_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "tonto_volta_garras": (["CLIP_TONTO_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.9, "volta ativa sem hit"),
 "agachar_prep_garras": (["CLIP_AGACHAR_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "agachar_volta_garras": (["CLIP_AGACHAR_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.9, "volta ativa sem hit"),
 "rolamento_prep_garras": (["CLIP_ROLAMENTO_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "rolamento_volta_garras": (["CLIP_ROLAMENTO_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.9, "volta ativa sem hit"),
 "esquiva_prep_garras": (["CLIP_ESQUIVA_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "esquiva_volta_garras": (["CLIP_ESQUIVA_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.9, "volta ativa sem hit"),
 "virar_defesa_prep_garras": (["CLIP_VIRAR_DEFESA_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "virar_defesa_volta_garras": (["CLIP_VIRAR_DEFESA_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.9, "volta ativa sem hit"),
 "impacto_guarda_prep_garras": (["CLIP_IMPACTO_GUARDA_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "impacto_guarda_volta_garras": (["CLIP_IMPACTO_GUARDA_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.9, "volta ativa sem hit"),
 "corrida_inicio_parado_prep_garras": (["CLIP_CORRIDA_INICIO_PARADO_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "corrida_inicio_parado_volta_garras": (["CLIP_CORRIDA_INICIO_PARADO_DARKNESS"]+["CLIP_ENTRADA_DARKNESS","CLIP_TAUNT_DARKNESS","CLIP_DERROTA_DARKNESS","CLIP_IDLE_DARKNESS","CLIP_SAIR_GUARDA_DARKNESS"], 0.9, "volta ativa sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO24_DARKNESS_2026_12_29" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"dk24_{pose}"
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
                    if "hit" in params or token.startswith(("dk24_","w_b_")): continue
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
    linhas = "\n".join(f'        "dk24_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.536.0 triplo24 Darkness: canvas 520 pes na base\n"
           "    private fun fatorPoseDk2420261229(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPosePv2320261229(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPosePv2320261229(pose) ?:\n        fatorPoseDk2420261229(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"dk24_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO23_PV = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.536.0 triplo24 Darkness (so guigo; Sombra copia le a pasta guigo)\n"
                    f"    private val POSES_PRELOAD_TRIPLO24 = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO23_PV +\n                        POSES_PRELOAD_TRIPLO23\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO23_PV +\n                        POSES_PRELOAD_TRIPLO23 +\n                        POSES_PRELOAD_TRIPLO24\n", 1)
    velho = 'private val VERSAO_JOGO = "0.535.0" /* TRIPLO23_PV_2026_12_29'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.536.0" /* TRIPLO24_DARKNESS_2026_12_29: '
            '24 poses novas dk24_* do Darkness preparacao/volta de garra_rasteira/rekka3/garra_descendente/vitoria/apanhar_aereo/tonto/agachar/rolamento/esquiva/virar_defesa/impacto_guarda/corrida_inicio_parado (folhas chroma verde da opcao D + contato triplo23, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, magrinho cabelao roxo maos sempre em garra) canvas 520, '
            'cada uma substituindo slot blend w_b_* sem hit do clip proprio, ticks/caixas '
            'intactos (blend 33->16/976, Darkness 600->624 poses novas); '
            'fatorPoseDk2420261229 1.1818f, preload so guigo, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, casaco grande, vitoria prep/volta cruzadas semelhantes, tonto prep maos na cabeca rosto escondido, rolamento prep mao no chao sem bola, esquiva prep palmas abertas, impacto prep maos juntas, voltas le guarda, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.535.0 /* TRIPLO23_PV_2026_12_29')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 598" in g and 'versionName = "0.535.0"' in g
    GRADLE.write_text(g.replace("versionCode = 598","versionCode = 599").replace('versionName = "0.535.0"','versionName = "0.536.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.536.0/599 trocas",len(trocas))
if __name__ == "__main__": main()
