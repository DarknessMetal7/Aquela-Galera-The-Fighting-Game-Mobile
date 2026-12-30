"""Remapeia clips inserindo 24 poses gl2_* do Gil Kurtinho (2026-12-26).
Cada pose substitui UM slot blend g2_b_* sem hit do clip
semantico (61 clips/918 slots, blend 485->461).
fatorPoseGl2Gil20261226, preload so gil, 0.270->0.271/334.
Idempotente TRIPLO2_GIL_2026_12_26.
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
 "vitoria_cabelo": (["CLIP_VITORIA_GIL"], 0.6, ""),
 "cair_costas": (["CLIP_CAIR_GIL"], 0.5, ""),
 "entrada_passo": (["CLIP_ENTRADA_GIL"], 0.35, ""),
 "max_carga": (["CLIP_MAX_GIL"], 0.45, ""),
 "taunt_chama": (["CLIP_TAUNT_GIL"], 0.5, "aponta mais que chama"),
 "rolamento_meio": (["CLIP_ROLAMENTO_GIL"], 0.5, "cabeca baixa no meio"),
 "esquiva_passo": (["CLIP_ESQUIVA_GIL"], 0.5, ""),
 "tonto_cambaleio": (["CLIP_TONTO_GIL"], 0.5, ""),
 "derrota_joelhos": (["CLIP_DERROTA_GIL"], 0.7, ""),
 "andar_tras_passada": (["CLIP_ANDAR_TRAS_GIL"], 0.5, ""),
 "rec_aerea_giro": (["CLIP_REC_AEREA_GIL"], 0.5, ""),
 "especial_arco": (["CLIP_ESPECIAL_GIL"], 0.5, "palma vizinha forte/frente"),
 "forte_palma": (["CLIP_FORTE_GIL"], 0.5, "palma vizinha especial/frente"),
 "unico_chute": (["CLIP_UNICO_GIL"], 0.5, ""),
 "frente_palma": (["CLIP_FRENTE_GIL"], 0.5, "palma vizinha especial/forte"),
 "recuo_guarda": (["CLIP_RECUO_GIL"], 0.5, ""),
 "super_carga": (["CLIP_SUPER_GIL"], 0.45, ""),
 "correr_passada": (["CLIP_CORRER_GIL"], 0.5, ""),
 "levantar_apoio": (["CLIP_LEVANTAR_GIL"], 0.6, ""),
 "empurrao_ombro": (["CLIP_EMPURRAO_CD_GIL"], 0.5, ""),
 "andar_passada": (["CLIP_ANDAR_GIL"], 0.5, ""),
 "bloquear_agachado_impacto": (["CLIP_BLOQUEAR_AGACHADO_GIL"], 0.5, "rosto escondido no cabelo"),
 "chute_recupera": (["CLIP_CHUTE_GIL"], 0.8, "le joelhada recolhendo"),
 "rasteira_varrida": (["CLIP_RASTEIRA_GIL"], 0.5, ""),
}

def main():
    kt = KT.read_text()
    if "TRIPLO2_GIL_2026_12_26" in kt:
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
        alvo = f"gl2_{pose}"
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
                if not token.startswith("g2_b_"):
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
    linhas = "\n".join(f'        "gl2_{p}" -> 1.1818f'
                       for p in sorted(poses))
    fun = ("\n    // 0.270.0 triplo2 Rafael 2026-12-26: "
           "canvas comum 520, pes na base\n"
           "    private fun fatorPoseGl2Gil20261226(pose: String): "
           "Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora_cadeia = ("        fatorPoseRf2Rafael20261226(pose) ?:\n"
                     "        1f")
    assert kt.count(ancora_cadeia) == 1
    kt = kt.replace(ancora_cadeia,
                    "        fatorPoseRf2Rafael20261226(pose) ?:\n"
                    "        fatorPoseGl2Gil20261226(pose) ?:\n"
                    "        1f", 1)
    ancora_fun = ("    private fun fatorPosePvVideo(pose: String): "
                  "Float? = when (pose) {")
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun + "\n" + ancora_fun, 1)

    lista = ", ".join(f'"gl2_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO2_RAFAEL = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre,
                    "    // 0.271.0 poses triplo2 do Gil "
                    "(so gil; Sombra copiando le a pasta gil)\n"
                    "    private val POSES_PRELOAD_TRIPLO2_GIL = "
                    f"listOf({lista})\n\n" + ancora_pre, 1)
    ramo = ('                        POSES_PRELOAD_TRIPLO2_RAFAEL\n'
            '                    else -> POSES_PRELOAD +\n')
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo,
                    '                        POSES_PRELOAD_TRIPLO2_RAFAEL\n'
                    '                    "gil" -> POSES_PRELOAD +\n'
                    '                        (POSES_PRELOAD_NOVOS[def.pasta]\n'
                    '                            ?: emptyList()) + POSES_PRELOAD_VAR_GENERICO + POSES_PRELOAD_TRIPLO +\n'
                    '                        POSES_PRELOAD_TRIPLO2_GIL\n'
                    '                    else -> POSES_PRELOAD +\n', 1)

    velho = 'private val VERSAO_JOGO = "0.270.0" /* TRIPLO2_RAFAEL_2026_12_26'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.271.0" '
            '/* TRIPLO2_GIL_2026_12_26: 24 poses novas gl2_* do '
            'Gil Kurtinho (folhas chroma magenta 3x2 geradas da '
            'direcao aprovada 2026-12-24 + contato video/triplo, '
            'conferidas, sem aprovacao do Guigo ainda, nenhuma '
            'folha descartada, magro normal cabelao castanho '
            'ondulado ate ombros rosto alongado bigode cavanhaque '
            'barba curta camiseta cinza-escuro corrente prateada '
            'tatuagens discretas cargo preta tenis preto-branco, '
            'golpes ja existentes sem estilo novo inventado) '
            'recortadas, escala pela referencia em pe da folha '
            'canvas 520 pes na base, cada uma substituindo um '
            'slot blend g2_b_* sem hit do clip semantico dos '
            'maiores buracos mantendo ticks/dx/dy/esc/rot/smear/'
            'ghost/hurt/hit (blend 485->461/918, Gil 72 poses '
            'novas distintas, 346->370 sprites); '
            'fatorPoseGl2Gil20261226 1.1818f, preload so no gil '
            '(Sombra copiando le a pasta gil, sem duplicar); '
            'ressalvas especial/forte/frente palmas vizinhas, '
            'chute recupera le joelhada, bloquear agachado rosto '
            'escondido, taunt aponta mais que chama; tamanho do '
            'lutador Mobile nao mexido; Jhonatan fora; local sem '
            'subir, nao pronto, nao igual ao video, falta CI/'
            'aparelho/Guigo */ '
            '// 0.270.0 /* TRIPLO2_RAFAEL_2026_12_26')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)

    g = GRADLE.read_text()
    assert "versionCode = 333" in g and 'versionName = "0.270.0"' in g
    g = g.replace("versionCode = 333", "versionCode = 334")
    g = g.replace('versionName = "0.270.0"', 'versionName = "0.271.0"')
    GRADLE.write_text(g)

    (Path(__file__).parent / "trocas-clips.json").write_text(
        json.dumps([{"pose": a, "slot_antigo": t, "clip": c,
                     "quadro": i, "ressalva": r}
                    for _p, t, a, c, i, r in trocas],
                   ensure_ascii=False, indent=1), encoding="utf-8")
    print("versao 0.271.0/334")


if __name__ == "__main__":
    main()
