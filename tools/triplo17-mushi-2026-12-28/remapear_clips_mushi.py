#!/usr/bin/env python3
"""Remapeia clips: 24 mu17_* Mushi substituem slot blend m2_b_* sem hit
do clip do golpe/vizinho declarado, ticks/caixas intactos. Blend 65->41/912.
Versao 0.463.0/code526 -> 0.464.0/code527. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "ombrada_prep": (["CLIP_TONTO_MUSHI", "CLIP_CAIR_MUSHI", "CLIP_ANDAR_TRAS_MUSHI", "CLIP_VITORIA_MUSHI", "CLIP_ESQUIVA_MUSHI", "CLIP_LEVANTAR_MUSHI", "CLIP_ENTRADA_MUSHI", "CLIP_TAUNT_MUSHI", "CLIP_MUSHI_CHUTE_AEREO", "CLIP_ROLAMENTO_MUSHI", "CLIP_REC_AEREA_MUSHI", "CLIP_SAIR_GUARDA_AGACHADO_MUSHI", "CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI", "CLIP_POUSO_ANDAR_MUSHI", "CLIP_DERROTA_MUSHI"], 0.15, "preparacao/volta ativa sem hit; vizinho declarado onde o clip proprio esgotou (blend do Mushi ja baixo)"),
 "ombrada_volta": (["CLIP_TONTO_MUSHI", "CLIP_CAIR_MUSHI", "CLIP_ANDAR_TRAS_MUSHI", "CLIP_VITORIA_MUSHI", "CLIP_ESQUIVA_MUSHI", "CLIP_LEVANTAR_MUSHI", "CLIP_ENTRADA_MUSHI", "CLIP_TAUNT_MUSHI", "CLIP_MUSHI_CHUTE_AEREO", "CLIP_ROLAMENTO_MUSHI", "CLIP_REC_AEREA_MUSHI", "CLIP_SAIR_GUARDA_AGACHADO_MUSHI", "CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI", "CLIP_POUSO_ANDAR_MUSHI", "CLIP_DERROTA_MUSHI"], 0.9, "preparacao/volta ativa sem hit; vizinho declarado onde o clip proprio esgotou (blend do Mushi ja baixo)"),
 "agarrao_prep": (["CLIP_TONTO_MUSHI", "CLIP_CAIR_MUSHI", "CLIP_ANDAR_TRAS_MUSHI", "CLIP_VITORIA_MUSHI", "CLIP_ESQUIVA_MUSHI", "CLIP_LEVANTAR_MUSHI", "CLIP_ENTRADA_MUSHI", "CLIP_TAUNT_MUSHI", "CLIP_MUSHI_CHUTE_AEREO", "CLIP_ROLAMENTO_MUSHI", "CLIP_REC_AEREA_MUSHI", "CLIP_SAIR_GUARDA_AGACHADO_MUSHI", "CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI", "CLIP_POUSO_ANDAR_MUSHI", "CLIP_DERROTA_MUSHI"], 0.15, "preparacao/volta ativa sem hit; vizinho declarado onde o clip proprio esgotou (blend do Mushi ja baixo)"),
 "agarrao_volta": (["CLIP_TONTO_MUSHI", "CLIP_CAIR_MUSHI", "CLIP_ANDAR_TRAS_MUSHI", "CLIP_VITORIA_MUSHI", "CLIP_ESQUIVA_MUSHI", "CLIP_LEVANTAR_MUSHI", "CLIP_ENTRADA_MUSHI", "CLIP_TAUNT_MUSHI", "CLIP_MUSHI_CHUTE_AEREO", "CLIP_ROLAMENTO_MUSHI", "CLIP_REC_AEREA_MUSHI", "CLIP_SAIR_GUARDA_AGACHADO_MUSHI", "CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI", "CLIP_POUSO_ANDAR_MUSHI", "CLIP_DERROTA_MUSHI"], 0.9, "preparacao/volta ativa sem hit; vizinho declarado onde o clip proprio esgotou (blend do Mushi ja baixo)"),
 "especial_prep": (["CLIP_TONTO_MUSHI", "CLIP_CAIR_MUSHI", "CLIP_ANDAR_TRAS_MUSHI", "CLIP_VITORIA_MUSHI", "CLIP_ESQUIVA_MUSHI", "CLIP_LEVANTAR_MUSHI", "CLIP_ENTRADA_MUSHI", "CLIP_TAUNT_MUSHI", "CLIP_MUSHI_CHUTE_AEREO", "CLIP_ROLAMENTO_MUSHI", "CLIP_REC_AEREA_MUSHI", "CLIP_SAIR_GUARDA_AGACHADO_MUSHI", "CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI", "CLIP_POUSO_ANDAR_MUSHI", "CLIP_DERROTA_MUSHI"], 0.15, "preparacao/volta ativa sem hit; vizinho declarado onde o clip proprio esgotou (blend do Mushi ja baixo)"),
 "especial_volta": (["CLIP_TONTO_MUSHI", "CLIP_CAIR_MUSHI", "CLIP_ANDAR_TRAS_MUSHI", "CLIP_VITORIA_MUSHI", "CLIP_ESQUIVA_MUSHI", "CLIP_LEVANTAR_MUSHI", "CLIP_ENTRADA_MUSHI", "CLIP_TAUNT_MUSHI", "CLIP_MUSHI_CHUTE_AEREO", "CLIP_ROLAMENTO_MUSHI", "CLIP_REC_AEREA_MUSHI", "CLIP_SAIR_GUARDA_AGACHADO_MUSHI", "CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI", "CLIP_POUSO_ANDAR_MUSHI", "CLIP_DERROTA_MUSHI"], 0.9, "preparacao/volta ativa sem hit; vizinho declarado onde o clip proprio esgotou (blend do Mushi ja baixo)"),
 "super_prep": (["CLIP_TONTO_MUSHI", "CLIP_CAIR_MUSHI", "CLIP_ANDAR_TRAS_MUSHI", "CLIP_VITORIA_MUSHI", "CLIP_ESQUIVA_MUSHI", "CLIP_LEVANTAR_MUSHI", "CLIP_ENTRADA_MUSHI", "CLIP_TAUNT_MUSHI", "CLIP_MUSHI_CHUTE_AEREO", "CLIP_ROLAMENTO_MUSHI", "CLIP_REC_AEREA_MUSHI", "CLIP_SAIR_GUARDA_AGACHADO_MUSHI", "CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI", "CLIP_POUSO_ANDAR_MUSHI", "CLIP_DERROTA_MUSHI"], 0.15, "preparacao/volta ativa sem hit; vizinho declarado onde o clip proprio esgotou (blend do Mushi ja baixo)"),
 "super_volta": (["CLIP_TONTO_MUSHI", "CLIP_CAIR_MUSHI", "CLIP_ANDAR_TRAS_MUSHI", "CLIP_VITORIA_MUSHI", "CLIP_ESQUIVA_MUSHI", "CLIP_LEVANTAR_MUSHI", "CLIP_ENTRADA_MUSHI", "CLIP_TAUNT_MUSHI", "CLIP_MUSHI_CHUTE_AEREO", "CLIP_ROLAMENTO_MUSHI", "CLIP_REC_AEREA_MUSHI", "CLIP_SAIR_GUARDA_AGACHADO_MUSHI", "CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI", "CLIP_POUSO_ANDAR_MUSHI", "CLIP_DERROTA_MUSHI"], 0.9, "preparacao/volta ativa sem hit; vizinho declarado onde o clip proprio esgotou (blend do Mushi ja baixo)"),
 "max_prep": (["CLIP_TONTO_MUSHI", "CLIP_CAIR_MUSHI", "CLIP_ANDAR_TRAS_MUSHI", "CLIP_VITORIA_MUSHI", "CLIP_ESQUIVA_MUSHI", "CLIP_LEVANTAR_MUSHI", "CLIP_ENTRADA_MUSHI", "CLIP_TAUNT_MUSHI", "CLIP_MUSHI_CHUTE_AEREO", "CLIP_ROLAMENTO_MUSHI", "CLIP_REC_AEREA_MUSHI", "CLIP_SAIR_GUARDA_AGACHADO_MUSHI", "CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI", "CLIP_POUSO_ANDAR_MUSHI", "CLIP_DERROTA_MUSHI"], 0.15, "preparacao/volta ativa sem hit; vizinho declarado onde o clip proprio esgotou (blend do Mushi ja baixo)"),
 "max_volta": (["CLIP_TONTO_MUSHI", "CLIP_CAIR_MUSHI", "CLIP_ANDAR_TRAS_MUSHI", "CLIP_VITORIA_MUSHI", "CLIP_ESQUIVA_MUSHI", "CLIP_LEVANTAR_MUSHI", "CLIP_ENTRADA_MUSHI", "CLIP_TAUNT_MUSHI", "CLIP_MUSHI_CHUTE_AEREO", "CLIP_ROLAMENTO_MUSHI", "CLIP_REC_AEREA_MUSHI", "CLIP_SAIR_GUARDA_AGACHADO_MUSHI", "CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI", "CLIP_POUSO_ANDAR_MUSHI", "CLIP_DERROTA_MUSHI"], 0.9, "preparacao/volta ativa sem hit; vizinho declarado onde o clip proprio esgotou (blend do Mushi ja baixo)"),
 "empurrao_prep": (["CLIP_TONTO_MUSHI", "CLIP_CAIR_MUSHI", "CLIP_ANDAR_TRAS_MUSHI", "CLIP_VITORIA_MUSHI", "CLIP_ESQUIVA_MUSHI", "CLIP_LEVANTAR_MUSHI", "CLIP_ENTRADA_MUSHI", "CLIP_TAUNT_MUSHI", "CLIP_MUSHI_CHUTE_AEREO", "CLIP_ROLAMENTO_MUSHI", "CLIP_REC_AEREA_MUSHI", "CLIP_SAIR_GUARDA_AGACHADO_MUSHI", "CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI", "CLIP_POUSO_ANDAR_MUSHI", "CLIP_DERROTA_MUSHI"], 0.15, "preparacao/volta ativa sem hit; vizinho declarado onde o clip proprio esgotou (blend do Mushi ja baixo)"),
 "empurrao_volta": (["CLIP_TONTO_MUSHI", "CLIP_CAIR_MUSHI", "CLIP_ANDAR_TRAS_MUSHI", "CLIP_VITORIA_MUSHI", "CLIP_ESQUIVA_MUSHI", "CLIP_LEVANTAR_MUSHI", "CLIP_ENTRADA_MUSHI", "CLIP_TAUNT_MUSHI", "CLIP_MUSHI_CHUTE_AEREO", "CLIP_ROLAMENTO_MUSHI", "CLIP_REC_AEREA_MUSHI", "CLIP_SAIR_GUARDA_AGACHADO_MUSHI", "CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI", "CLIP_POUSO_ANDAR_MUSHI", "CLIP_DERROTA_MUSHI"], 0.9, "preparacao/volta ativa sem hit; vizinho declarado onde o clip proprio esgotou (blend do Mushi ja baixo)"),
 "recuo_prep": (["CLIP_TONTO_MUSHI", "CLIP_CAIR_MUSHI", "CLIP_ANDAR_TRAS_MUSHI", "CLIP_VITORIA_MUSHI", "CLIP_ESQUIVA_MUSHI", "CLIP_LEVANTAR_MUSHI", "CLIP_ENTRADA_MUSHI", "CLIP_TAUNT_MUSHI", "CLIP_MUSHI_CHUTE_AEREO", "CLIP_ROLAMENTO_MUSHI", "CLIP_REC_AEREA_MUSHI", "CLIP_SAIR_GUARDA_AGACHADO_MUSHI", "CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI", "CLIP_POUSO_ANDAR_MUSHI", "CLIP_DERROTA_MUSHI"], 0.15, "preparacao/volta ativa sem hit; vizinho declarado onde o clip proprio esgotou (blend do Mushi ja baixo)"),
 "recuo_volta": (["CLIP_TONTO_MUSHI", "CLIP_CAIR_MUSHI", "CLIP_ANDAR_TRAS_MUSHI", "CLIP_VITORIA_MUSHI", "CLIP_ESQUIVA_MUSHI", "CLIP_LEVANTAR_MUSHI", "CLIP_ENTRADA_MUSHI", "CLIP_TAUNT_MUSHI", "CLIP_MUSHI_CHUTE_AEREO", "CLIP_ROLAMENTO_MUSHI", "CLIP_REC_AEREA_MUSHI", "CLIP_SAIR_GUARDA_AGACHADO_MUSHI", "CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI", "CLIP_POUSO_ANDAR_MUSHI", "CLIP_DERROTA_MUSHI"], 0.9, "preparacao/volta ativa sem hit; vizinho declarado onde o clip proprio esgotou (blend do Mushi ja baixo)"),
 "aereo_prep": (["CLIP_MUSHI_CHUTE_AEREO", "CLIP_TONTO_MUSHI", "CLIP_CAIR_MUSHI", "CLIP_ANDAR_TRAS_MUSHI", "CLIP_VITORIA_MUSHI", "CLIP_ESQUIVA_MUSHI", "CLIP_LEVANTAR_MUSHI", "CLIP_ENTRADA_MUSHI", "CLIP_TAUNT_MUSHI", "CLIP_ROLAMENTO_MUSHI", "CLIP_REC_AEREA_MUSHI", "CLIP_SAIR_GUARDA_AGACHADO_MUSHI", "CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI", "CLIP_POUSO_ANDAR_MUSHI", "CLIP_DERROTA_MUSHI"], 0.15, "preparacao/volta ativa sem hit; vizinho declarado onde o clip proprio esgotou (blend do Mushi ja baixo)"),
 "aereo_volta": (["CLIP_MUSHI_CHUTE_AEREO", "CLIP_TONTO_MUSHI", "CLIP_CAIR_MUSHI", "CLIP_ANDAR_TRAS_MUSHI", "CLIP_VITORIA_MUSHI", "CLIP_ESQUIVA_MUSHI", "CLIP_LEVANTAR_MUSHI", "CLIP_ENTRADA_MUSHI", "CLIP_TAUNT_MUSHI", "CLIP_ROLAMENTO_MUSHI", "CLIP_REC_AEREA_MUSHI", "CLIP_SAIR_GUARDA_AGACHADO_MUSHI", "CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI", "CLIP_POUSO_ANDAR_MUSHI", "CLIP_DERROTA_MUSHI"], 0.9, "preparacao/volta ativa sem hit; vizinho declarado onde o clip proprio esgotou (blend do Mushi ja baixo)"),
 "vitoria_prep": (["CLIP_VITORIA_MUSHI", "CLIP_TONTO_MUSHI", "CLIP_CAIR_MUSHI", "CLIP_ANDAR_TRAS_MUSHI", "CLIP_ESQUIVA_MUSHI", "CLIP_LEVANTAR_MUSHI", "CLIP_ENTRADA_MUSHI", "CLIP_TAUNT_MUSHI", "CLIP_MUSHI_CHUTE_AEREO", "CLIP_ROLAMENTO_MUSHI", "CLIP_REC_AEREA_MUSHI", "CLIP_SAIR_GUARDA_AGACHADO_MUSHI", "CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI", "CLIP_POUSO_ANDAR_MUSHI", "CLIP_DERROTA_MUSHI"], 0.15, "preparacao/volta ativa sem hit; vizinho declarado onde o clip proprio esgotou (blend do Mushi ja baixo)"),
 "vitoria_volta": (["CLIP_VITORIA_MUSHI", "CLIP_TONTO_MUSHI", "CLIP_CAIR_MUSHI", "CLIP_ANDAR_TRAS_MUSHI", "CLIP_ESQUIVA_MUSHI", "CLIP_LEVANTAR_MUSHI", "CLIP_ENTRADA_MUSHI", "CLIP_TAUNT_MUSHI", "CLIP_MUSHI_CHUTE_AEREO", "CLIP_ROLAMENTO_MUSHI", "CLIP_REC_AEREA_MUSHI", "CLIP_SAIR_GUARDA_AGACHADO_MUSHI", "CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI", "CLIP_POUSO_ANDAR_MUSHI", "CLIP_DERROTA_MUSHI"], 0.9, "preparacao/volta ativa sem hit; vizinho declarado onde o clip proprio esgotou (blend do Mushi ja baixo)"),
 "andar_prep": (["CLIP_TONTO_MUSHI", "CLIP_CAIR_MUSHI", "CLIP_ANDAR_TRAS_MUSHI", "CLIP_VITORIA_MUSHI", "CLIP_ESQUIVA_MUSHI", "CLIP_LEVANTAR_MUSHI", "CLIP_ENTRADA_MUSHI", "CLIP_TAUNT_MUSHI", "CLIP_MUSHI_CHUTE_AEREO", "CLIP_ROLAMENTO_MUSHI", "CLIP_REC_AEREA_MUSHI", "CLIP_SAIR_GUARDA_AGACHADO_MUSHI", "CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI", "CLIP_POUSO_ANDAR_MUSHI", "CLIP_DERROTA_MUSHI"], 0.15, "preparacao/volta ativa sem hit; vizinho declarado onde o clip proprio esgotou (blend do Mushi ja baixo)"),
 "andar_volta": (["CLIP_TONTO_MUSHI", "CLIP_CAIR_MUSHI", "CLIP_ANDAR_TRAS_MUSHI", "CLIP_VITORIA_MUSHI", "CLIP_ESQUIVA_MUSHI", "CLIP_LEVANTAR_MUSHI", "CLIP_ENTRADA_MUSHI", "CLIP_TAUNT_MUSHI", "CLIP_MUSHI_CHUTE_AEREO", "CLIP_ROLAMENTO_MUSHI", "CLIP_REC_AEREA_MUSHI", "CLIP_SAIR_GUARDA_AGACHADO_MUSHI", "CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI", "CLIP_POUSO_ANDAR_MUSHI", "CLIP_DERROTA_MUSHI"], 0.9, "preparacao/volta ativa sem hit; vizinho declarado onde o clip proprio esgotou (blend do Mushi ja baixo)"),
 "tonto_prep": (["CLIP_TONTO_MUSHI", "CLIP_CAIR_MUSHI", "CLIP_ANDAR_TRAS_MUSHI", "CLIP_VITORIA_MUSHI", "CLIP_ESQUIVA_MUSHI", "CLIP_LEVANTAR_MUSHI", "CLIP_ENTRADA_MUSHI", "CLIP_TAUNT_MUSHI", "CLIP_MUSHI_CHUTE_AEREO", "CLIP_ROLAMENTO_MUSHI", "CLIP_REC_AEREA_MUSHI", "CLIP_SAIR_GUARDA_AGACHADO_MUSHI", "CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI", "CLIP_POUSO_ANDAR_MUSHI", "CLIP_DERROTA_MUSHI"], 0.15, "preparacao/volta ativa sem hit; vizinho declarado onde o clip proprio esgotou (blend do Mushi ja baixo)"),
 "tonto_volta": (["CLIP_TONTO_MUSHI", "CLIP_CAIR_MUSHI", "CLIP_ANDAR_TRAS_MUSHI", "CLIP_VITORIA_MUSHI", "CLIP_ESQUIVA_MUSHI", "CLIP_LEVANTAR_MUSHI", "CLIP_ENTRADA_MUSHI", "CLIP_TAUNT_MUSHI", "CLIP_MUSHI_CHUTE_AEREO", "CLIP_ROLAMENTO_MUSHI", "CLIP_REC_AEREA_MUSHI", "CLIP_SAIR_GUARDA_AGACHADO_MUSHI", "CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI", "CLIP_POUSO_ANDAR_MUSHI", "CLIP_DERROTA_MUSHI"], 0.9, "preparacao/volta ativa sem hit; vizinho declarado onde o clip proprio esgotou (blend do Mushi ja baixo)"),
 "esquiva_prep": (["CLIP_ESQUIVA_MUSHI", "CLIP_TONTO_MUSHI", "CLIP_CAIR_MUSHI", "CLIP_ANDAR_TRAS_MUSHI", "CLIP_VITORIA_MUSHI", "CLIP_LEVANTAR_MUSHI", "CLIP_ENTRADA_MUSHI", "CLIP_TAUNT_MUSHI", "CLIP_MUSHI_CHUTE_AEREO", "CLIP_ROLAMENTO_MUSHI", "CLIP_REC_AEREA_MUSHI", "CLIP_SAIR_GUARDA_AGACHADO_MUSHI", "CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI", "CLIP_POUSO_ANDAR_MUSHI", "CLIP_DERROTA_MUSHI"], 0.15, "preparacao/volta ativa sem hit; vizinho declarado onde o clip proprio esgotou (blend do Mushi ja baixo)"),
 "esquiva_volta": (["CLIP_ESQUIVA_MUSHI", "CLIP_TONTO_MUSHI", "CLIP_CAIR_MUSHI", "CLIP_ANDAR_TRAS_MUSHI", "CLIP_VITORIA_MUSHI", "CLIP_LEVANTAR_MUSHI", "CLIP_ENTRADA_MUSHI", "CLIP_TAUNT_MUSHI", "CLIP_MUSHI_CHUTE_AEREO", "CLIP_ROLAMENTO_MUSHI", "CLIP_REC_AEREA_MUSHI", "CLIP_SAIR_GUARDA_AGACHADO_MUSHI", "CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI", "CLIP_POUSO_ANDAR_MUSHI", "CLIP_DERROTA_MUSHI"], 0.9, "preparacao/volta ativa sem hit; vizinho declarado onde o clip proprio esgotou (blend do Mushi ja baixo)"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO17_MUSHI_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"mu17_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("m2_b_") or "hit" in params: continue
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
    linhas = "\n".join(f'        "mu17_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.464.0 triplo17 Mushi: canvas 520 pes na base\n"
           "    private fun fatorPoseMu1720261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseP1720261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseP1720261228(pose) ?:\n        fatorPoseMu1720261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"mu17_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO17_PIU = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.464.0 triplo17 Mushi (so mushi; Sombra copia le a pasta mushi)\n"
                    f"    private val POSES_PRELOAD_TRIPLO17_MUSHI = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO16_MUSHI +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO17_MUSHI +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.463.0" /* TRIPLO17_PIU_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.464.0" /* TRIPLO17_MUSHI_2026_12_28: '
            '24 poses novas mu17_* do Mushi preparacao/volta de ombrada/agarrao/especial/super/max/empurrao/recuo/aereo/vitoria/andar/tonto/esquiva (folhas chroma magenta da opcao E + contato triplo16, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend m2_b_* sem hit do clip do golpe/vizinho declarado, ticks/caixas '
            'intactos (blend 65->41/912, Mushi 384->408 poses novas); '
            'fatorPoseMu1720261228 1.1818f, preload so mushi, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, agarrao prep palmas abertas estendidas, empurrao prep palmas juntas, recuo prep palmas abertas, vitoria prep braco alto sorriso largo, tonto mao na testa, esquiva prep le agachar/dash, voltas le guarda, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.463.0 /* TRIPLO17_PIU_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 526" in g and 'versionName = "0.463.0"' in g
    GRADLE.write_text(g.replace("versionCode = 526","versionCode = 527").replace('versionName = "0.463.0"','versionName = "0.464.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.464.0/527 trocas",len(trocas))
if __name__ == "__main__": main()
