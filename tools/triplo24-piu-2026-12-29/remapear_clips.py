#!/usr/bin/env python3
"""Remapeia clips: 24 p24_* Piu substituem referencia repetida sem hit (derivados zerados) do clip proprio/vizinho declarado, ticks/caixas intactos. Blend 0->0/942. Versao 0.539.0/code602 -> 0.540.0/code603. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
VIZ=["CLIP_ENTRADA_PIU","CLIP_TAUNT_PIU","CLIP_VITORIA_PIU","CLIP_DERROTA_PIU","CLIP_ESQUIVA_PIU","CLIP_ROLAMENTO_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_APANHAR_PIU","CLIP_BLOQUEAR_PIU","CLIP_BLOQUEAR_AGACHADO_PIU","CLIP_REC_AEREA_PIU","CLIP_IDLE_PIU","CLIP_SAIR_GUARDA_PIU"]
def _m(clip,frac): return ([clip]+VIZ, frac, "preparacao ativa sem hit" if frac<0.5 else "volta ativa sem hit")
MAPA = {
 "chute_rodado_prep": _m("CLIP_PIU_CHUTE_RODADO",0.15),
 "chute_rodado_volta": _m("CLIP_PIU_CHUTE_RODADO",0.9),
 "soco_esforcado_prep": _m("CLIP_PIU_SOCO_ESFORCADO",0.15),
 "soco_esforcado_volta": _m("CLIP_PIU_SOCO_ESFORCADO",0.9),
 "rasteira_prep": _m("CLIP_PIU_RASTEIRA",0.15),
 "rasteira_volta": _m("CLIP_PIU_RASTEIRA",0.9),
 "recuo_tropecando_prep": _m("CLIP_PIU_RECUO_TROPECANDO",0.15),
 "recuo_tropecando_volta": _m("CLIP_PIU_RECUO_TROPECANDO",0.9),
 "entrada_prep": _m("CLIP_ENTRADA_PIU",0.15),
 "entrada_volta": _m("CLIP_ENTRADA_PIU",0.9),
 "taunt_prep": _m("CLIP_TAUNT_PIU",0.15),
 "taunt_volta": _m("CLIP_TAUNT_PIU",0.9),
 "max_prep": _m("CLIP_MAX_PIU",0.15),
 "max_volta": _m("CLIP_MAX_PIU",0.9),
 "andar_prep": _m("CLIP_ANDAR_PIU",0.15),
 "andar_volta": _m("CLIP_ANDAR_PIU",0.9),
 "correr_prep": _m("CLIP_CORRER_PIU",0.15),
 "correr_volta": _m("CLIP_CORRER_PIU",0.9),
 "pular_prep": _m("CLIP_PULAR_PIU",0.15),
 "pular_volta": _m("CLIP_PULAR_PIU",0.9),
 "apanhar_prep": _m("CLIP_APANHAR_PIU",0.15),
 "apanhar_volta": _m("CLIP_APANHAR_PIU",0.9),
 "esquiva_prep": _m("CLIP_ESQUIVA_PIU",0.15),
 "esquiva_volta": _m("CLIP_ESQUIVA_PIU",0.9),
}
def main():
    kt = KT.read_text()
    if "TRIPLO24_PIU_2026_12_29" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"p24_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("p_b_") or "hit" in params: continue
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
                    if "hit" in params or token.startswith(("p24_","p_b_")): continue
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
    linhas = "\n".join(f'        "p24_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.540.0 triplo24 Piu: canvas 520 pes na base\n"
           "    private fun fatorPoseP2420261229(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseA2420261229(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseA2420261229(pose) ?:\n        fatorPoseP2420261229(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"p24_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO24_ALEX = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.540.0 triplo24 Piu (so piu; Sombra copia le a pasta piu)\n"
                    f"    private val POSES_PRELOAD_TRIPLO24_PIU = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO23_PIU +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO24_PIU +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.539.0" /* TRIPLO24_ALEX_2026_12_29'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.540.0" /* TRIPLO24_PIU_2026_12_29: '
            '24 poses novas p24_* do Piu preparacao/volta de chute_rodado/soco_esforcado/rasteira/recuo_tropecando/entrada/taunt/max/andar/correr/pular/apanhar/esquiva (folhas chroma magenta da opcao C cordao reto + contato triplo23, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, bone azul-branco pra tras azul detalhado cordao dourado reto centrado magro sem pato/microfone/notas) canvas 520, '
            'cada uma substituindo referencia repetida sem hit (derivados zerados) do clip proprio/vizinho declarado, ticks/caixas '
            'intactos (blend 0->0/942, Piu 552->576 poses novas); '
            'fatorPoseP2420261229 1.1818f, preload so piu, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, cordao medalhao nem sempre reto, voltas le guarda, chute_rodado_prep le agachado, recuo diagonal palmas abertas, max aura azul nos pes, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.539.0 /* TRIPLO24_ALEX_2026_12_29')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 602" in g and 'versionName = "0.539.0"' in g
    GRADLE.write_text(g.replace("versionCode = 602","versionCode = 603").replace('versionName = "0.539.0"','versionName = "0.540.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.540.0/603 trocas",len(trocas), "blend", kt.count('QuadroAnim("p_b_'))
if __name__ == "__main__": main()
