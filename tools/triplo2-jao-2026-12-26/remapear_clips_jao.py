"""Remapeia clips inserindo 24 poses ja2_* do Jao Sequela (2026-12-26).
Cada pose substitui UM slot blend j2_b_* sem hit do clip
semantico (61 clips/918 slots, blend 482->458).
fatorPoseJa2Jao20261226, preload so joao, 0.271->0.272/335.
Idempotente TRIPLO2_JAO_2026_12_26.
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
 "vitoria_punho": (["CLIP_VITORIA_JAO"], 0.6, ""),
 "cair_costas": (["CLIP_CAIR_JAO"], 0.5, ""),
 "entrada_passo": (["CLIP_ENTRADA_JAO"], 0.35, ""),
 "max_carga": (["CLIP_MAX_JAO"], 0.45, ""),
 "taunt_chama": (["CLIP_TAUNT_JAO"], 0.5, "aponta mais que chama"),
 "rolamento_meio": (["CLIP_ROLAMENTO_JAO"], 0.5, "enrolado de costas no meio"),
 "esquiva_passo": (["CLIP_ESQUIVA_JAO"], 0.5, ""),
 "tonto_cambaleio": (["CLIP_TONTO_JAO"], 0.5, "espirais de tontura no quadro"),
 "derrota_joelhos": (["CLIP_DERROTA_JAO"], 0.7, ""),
 "andar_tras_passada": (["CLIP_ANDAR_TRAS_JAO"], 0.5, ""),
 "rec_aerea_giro": (["CLIP_REC_AEREA_JAO"], 0.5, ""),
 "especial_arco": (["CLIP_ESPECIAL_JAO"], 0.5, "palma vizinha frente"),
 "forte_soco": (["CLIP_FORTE_JAO"], 0.5, ""),
 "unico_chute": (["CLIP_UNICO_JAO"], 0.5, ""),
 "frente_palma": (["CLIP_FRENTE_JAO"], 0.5, "palma vizinha especial"),
 "recuo_guarda": (["CLIP_RECUO_JAO"], 0.5, ""),
 "super_carga": (["CLIP_SUPER_JAO"], 0.45, ""),
 "correr_passada": (["CLIP_CORRER_JAO"], 0.5, ""),
 "levantar_apoio": (["CLIP_LEVANTAR_JAO"], 0.6, ""),
 "empurrao_palmas": (["CLIP_EMPURRAO_CD_JAO"], 0.5, ""),
 "apanhar_aereo_recua": (["CLIP_APANHAR_AEREO_JAO"], 0.5, ""),
 "chute_recupera": (["CLIP_CHUTE_JAO"], 0.8, "le joelho levantado recolhendo"),
 "rasteira_varrida": (["CLIP_RASTEIRA_JAO"], 0.5, ""),
 "chute_aereo_extende": (["CLIP_CHUTE_AEREO_JAO"], 0.5, ""),
}

def main():
    kt = KT.read_text()
    if "TRIPLO2_JAO_2026_12_26" in kt:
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
        alvo = f"ja2_{pose}"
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
                if not token.startswith("j2_b_"):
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
    linhas = "\n".join(f'        "ja2_{p}" -> 1.1818f'
                       for p in sorted(poses))
    fun = ("\n    // 0.271.0 triplo2 Gil 2026-12-26: "
           "canvas comum 520, pes na base\n"
           "    private fun fatorPoseJa2Jao20261226(pose: String): "
           "Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora_cadeia = ("        fatorPoseGl2Gil20261226(pose) ?:\n"
                     "        1f")
    assert kt.count(ancora_cadeia) == 1
    kt = kt.replace(ancora_cadeia,
                    "        fatorPoseGl2Gil20261226(pose) ?:\n"
                    "        fatorPoseJa2Jao20261226(pose) ?:\n"
                    "        1f", 1)
    ancora_fun = ("    private fun fatorPosePvVideo(pose: String): "
                  "Float? = when (pose) {")
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun + "\n" + ancora_fun, 1)

    lista = ", ".join(f'"ja2_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO2_GIL = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre,
                    "    // 0.272.0 poses triplo2 do Jao "
                    "(so joao; Sombra copiando le a pasta joao)\n"
                    "    private val POSES_PRELOAD_TRIPLO2_JAO = "
                    f"listOf({lista})\n\n" + ancora_pre, 1)
    ramo = ('                        POSES_PRELOAD_TRIPLO2_GIL\n'
            '                    else -> POSES_PRELOAD +\n')
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo,
                    '                        POSES_PRELOAD_TRIPLO2_GIL\n'
                    '                    "joao" -> POSES_PRELOAD +\n'
                    '                        (POSES_PRELOAD_NOVOS[def.pasta]\n'
                    '                            ?: emptyList()) + POSES_PRELOAD_VAR_GENERICO + POSES_PRELOAD_TRIPLO +\n'
                    '                        POSES_PRELOAD_TRIPLO2_JAO\n'
                    '                    else -> POSES_PRELOAD +\n', 1)

    velho = 'private val VERSAO_JOGO = "0.271.0" /* TRIPLO2_GIL_2026_12_26'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.272.0" '
            '/* TRIPLO2_JAO_2026_12_26: 24 poses novas ja2_* do '
            'Jao Sequela (folhas chroma magenta 3x2 geradas da '
            'direcao aprovada 2026-12-24, conferidas, sem '
            'aprovacao do Guigo ainda, nenhuma folha descartada, '
            'magro bracos finos rosto magro alongado barba curta '
            'rala cavanhaque brinco gorro xadrez preto-branco '
            'camiseta branca geek jeans azul tenis preto-branco, '
            'golpes ja existentes sem estilo novo inventado) '
            'recortadas, escala pela referencia em pe da folha '
            'canvas 520 pes na base, cada uma substituindo um '
            'slot blend j2_b_* sem hit do clip semantico dos '
            'maiores buracos mantendo ticks/dx/dy/esc/rot/smear/'
            'ghost/hurt/hit (blend 482->458/918, Jao 72 poses '
            'novas distintas, 346->370 sprites); '
            'fatorPoseJa2Jao20261226 1.1818f, preload so no joao '
            '(Sombra copiando le a pasta joao, sem duplicar); '
            'ressalvas taunt aponta mais que chama, especial/'
            'frente palmas vizinhas, chute recupera le joelho '
            'levantado; proporcao conferida lado a lado com '
            'Darkness na captura; tamanho do lutador Mobile nao '
            'mexido; Jhonatan fora; local sem subir, nao pronto, '
            'nao igual ao video, falta CI/aparelho/Guigo */ '
            '// 0.271.0 /* TRIPLO2_GIL_2026_12_26')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)

    g = GRADLE.read_text()
    assert "versionCode = 334" in g and 'versionName = "0.271.0"' in g
    g = g.replace("versionCode = 334", "versionCode = 335")
    g = g.replace('versionName = "0.271.0"', 'versionName = "0.272.0"')
    GRADLE.write_text(g)

    (Path(__file__).parent / "trocas-clips.json").write_text(
        json.dumps([{"pose": a, "slot_antigo": t, "clip": c,
                     "quadro": i, "ressalva": r}
                    for _p, t, a, c, i, r in trocas],
                   ensure_ascii=False, indent=1), encoding="utf-8")
    print("versao 0.272.0/335")


if __name__ == "__main__":
    main()
