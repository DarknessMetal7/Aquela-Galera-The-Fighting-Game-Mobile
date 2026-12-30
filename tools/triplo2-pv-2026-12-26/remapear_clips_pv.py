"""Remapeia clips inserindo 24 poses pv3_* do PV (2026-12-26).
Cada pose substitui UM slot blend pv2_b_* sem hit do clip
semantico (61 clips/918 slots, blend 478->454).
fatorPosePv3Pv20261226, preload so pv, 0.272->0.273/336.
Idempotente TRIPLO2_PV_2026_12_26.
"""
import json, re
from pathlib import Path

BASE = Path(__file__).resolve().parents[3]
KT = BASE / ("mobile/app/src/main/java/br/com/darknessmetal7/"
             "guigofighters/MainActivity.kt")
GRADLE = BASE / "mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent
                  / "manifesto-assets.json").read_text())

MAPA = {
 "vitoria_quique": (["CLIP_VITORIA_PV"], 0.6, ""),
 "cair_joelho": (["CLIP_CAIR_PV"], 0.5, ""),
 "rolamento_giro": (["CLIP_ROLAMENTO_PV"], 0.5, ""),
 "max_quique": (["CLIP_MAX_PV"], 0.45, ""),
 "entrada_corrente": (["CLIP_ENTRADA_PV"], 0.35, ""),
 "taunt_chama": (["CLIP_TAUNT_PV"], 0.5, ""),
 "esquiva_abaixa": (["CLIP_ESQUIVA_PV"], 0.5, ""),
 "tonto_quique": (["CLIP_TONTO_PV"], 0.5, ""),
 "derrota_joelhos": (["CLIP_DERROTA_PV"], 0.7, ""),
 "unico_chute_giro": (["CLIP_UNICO_PV"], 0.5, "de costas parciais"),
 "super_tornado_prep": (["CLIP_SUPER_PV"], 0.45, ""),
 "recuo_quique": (["CLIP_RECUO_PV"], 0.5, ""),
 "frente_cotovelo": (["CLIP_FRENTE_PV"], 0.5, ""),
 "forte_chute_alto": (["CLIP_FORTE_PV"], 0.5, ""),
 "especial_tornado": (["CLIP_ESPECIAL_PV"], 0.5, "escala menor na folha"),
 "levantar_quique": (["CLIP_LEVANTAR_PV"], 0.6, ""),
 "andar_tras_quique": (["CLIP_ANDAR_TRAS_PV"], 0.5, ""),
 "rec_aerea_giro": (["CLIP_REC_AEREA_PV"], 0.5, ""),
 "empurrao_palmas": (["CLIP_EMPURRAO_CD_PV"], 0.5, ""),
 "correr_passada": (["CLIP_CORRER_PV"], 0.5, ""),
 "rasteira_varrida": (["CLIP_RASTEIRA_PV"], 0.5, ""),
 "chute_recupera": (["CLIP_CHUTE_PV"], 0.8, "le joelho levantado"),
 "chute_aereo_giro": (["CLIP_CHUTE_AEREO_PV"], 0.5, ""),
 "andar_quique": (["CLIP_ANDAR_PV"], 0.5, ""),
}

def main():
    kt = KT.read_text()
    if "TRIPLO2_PV_2026_12_26" in kt:
        print("ja aplicado")
        return
    clip_re = re.compile(
        r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", '
        r'listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2))
             for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados = set()
    trocas = []
    for item in MAN["poses"]:
        pose = item["pose"]
        alvo = f"pv3_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]
        achou = None
        for cname in candidatos:
            if cname not in clips:
                continue
            ini, fim = clips[cname]
            trecho = kt[ini:fim]
            frames = list(frame_re.finditer(trecho))
            cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("pv2_b_"):
                    continue
                if "hit" in params:
                    continue
                pos = ini + fm.start(1)
                if pos in usados:
                    continue
                esc = re.search(r'escY = ([\d.]+)f', params)
                dist_esc = abs(float(esc.group(1)) - 1) if esc else 0.05
                frac = i / max(1, len(frames) - 1)
                cand.append((dist_esc + abs(frac - frac_alvo) * 0.5,
                             pos, token, cname, i))
            if cand:
                cand.sort()
                achou = cand[0]
                break
        if not achou:
            raise SystemExit(f"SEM SLOT: {pose} {candidatos}")
        _, pos, token, cname, idx = achou
        usados.add(pos)
        trocas.append((pos, token, alvo, cname, idx, ressalva))
    for pos, token, alvo, cname, idx, _r in sorted(trocas,
                                                   reverse=True):
        assert kt[pos:pos + len(token)] == token
        kt = kt[:pos] + alvo + kt[pos + len(token):]
    print("trocas", len(trocas))
    for _pos, token, alvo, cname, idx, ressalva in trocas:
        print(alvo, "<-", token, "em", cname, "quadro", idx,
              ("RESSALVA: " + ressalva) if ressalva else "")

    poses = [i["pose"] for i in MAN["poses"]]
    linhas = "\n".join(f'        "pv3_{p}" -> 1.1818f'
                       for p in sorted(poses))
    fun = ("\n    // 0.273.0 triplo2 PV 2026-12-26: "
           "canvas comum 520, pes na base\n"
           "    private fun fatorPosePv3Pv20261226(pose: String): "
           "Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora_cadeia = ("        fatorPoseJa2Jao20261226(pose) ?:\n"
                     "        1f")
    assert kt.count(ancora_cadeia) == 1
    kt = kt.replace(ancora_cadeia,
                    "        fatorPoseJa2Jao20261226(pose) ?:\n"
                    "        fatorPosePv3Pv20261226(pose) ?:\n"
                    "        1f", 1)
    ancora_fun = ("    private fun fatorPosePvVideo(pose: String): "
                  "Float? = when (pose) {")
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun + "\n" + ancora_fun, 1)

    lista = ", ".join(f'"pv3_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO2_JAO = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre,
                    "    // 0.273.0 poses triplo2 do PV "
                    "(so pv; Sombra copiando le a pasta pv)\n"
                    "    private val POSES_PRELOAD_TRIPLO2_PV = "
                    f"listOf({lista})\n\n" + ancora_pre, 1)
    ramo = ('                        POSES_PRELOAD_TRIPLO2_JAO\n'
            '                    else -> POSES_PRELOAD +\n')
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo,
                    '                        POSES_PRELOAD_TRIPLO2_JAO\n'
                    '                    "pv" -> POSES_PRELOAD +\n'
                    '                        (POSES_PRELOAD_NOVOS[def.pasta]\n'
                    '                            ?: emptyList()) + POSES_PRELOAD_VAR_GENERICO + POSES_PRELOAD_TRIPLO +\n'
                    '                        POSES_PRELOAD_TRIPLO2_PV\n'
                    '                    else -> POSES_PRELOAD +\n', 1)

    velho = 'private val VERSAO_JOGO = "0.272.0" /* TRIPLO2_JAO_2026_12_26'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.273.0" '
            '/* TRIPLO2_PV_2026_12_26: 24 poses novas pv3_* do '
            'PV Pvoi (folhas chroma magenta 3x2 geradas da '
            'direcao aprovada 2026-12-24 + contato video, '
            'conferidas, sem aprovacao do Guigo ainda, nenhuma '
            'folha descartada, magro sem musculoso excessivo '
            'degrade curto rosto magro alongado bigode fino '
            'cavanhaque curto tatuagens bracos corrente dourada '
            'camiseta bege lisa sem texto calca verde escura '
            'botas pretas, quicando estilo Joe) recortadas, '
            'escala pela referencia em pe da folha canvas 520 '
            'pes na base, cada uma substituindo um slot blend '
            'pv2_b_* sem hit do clip semantico dos maiores '
            'buracos mantendo ticks/dx/dy/esc/rot/smear/ghost/'
            'hurt/hit (blend 478->454/918, PV 72 poses novas '
            'distintas, 346->370 sprites, ultimo do triplo2: '
            'todos os 11 com 72+ poses novas); '
            'fatorPosePv3Pv20261226 1.1818f, preload so no pv '
            '(Sombra copiando le a pasta pv, sem duplicar); '
            'ressalvas unico chute de costas parciais, especial '
            'tornado escala menor na folha, chute recupera le '
            'joelho levantado; proporcao conferida lado a lado '
            'com Darkness na captura; tamanho do lutador Mobile '
            'nao mexido; Jhonatan fora; local sem subir, nao '
            'pronto, nao igual ao video, falta CI/aparelho/Guigo '
            '*/ // 0.272.0 /* TRIPLO2_JAO_2026_12_26')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)

    g = GRADLE.read_text()
    assert "versionCode = 335" in g and 'versionName = "0.272.0"' in g
    g = g.replace("versionCode = 335", "versionCode = 336")
    g = g.replace('versionName = "0.272.0"', 'versionName = "0.273.0"')
    GRADLE.write_text(g)

    (Path(__file__).parent / "trocas-clips.json").write_text(
        json.dumps([{"pose": a, "slot_antigo": t, "clip": c,
                     "quadro": i, "ressalva": r}
                    for _p, t, a, c, i, r in trocas],
                   ensure_ascii=False, indent=1), encoding="utf-8")
    print("versao 0.273.0/336")


if __name__ == "__main__":
    main()
