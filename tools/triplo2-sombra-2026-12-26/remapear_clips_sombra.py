"""Remapeia clips inserindo 24 poses so2_* do Sombra (2026-12-26).
Cada pose substitui UM slot blend s2_b_* sem hit do clip
semantico (48 clips proprios/672 slots, blend 299->275;
transformacao_inicio na entrada, transformacao_meio no MAX).
fatorPoseSo2Sombra20261226, preload so sombra, 0.268->0.269/332.
Idempotente TRIPLO2_SOMBRA_2026_12_26.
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
 "vitoria_garra_alta": (["CLIP_VITORIA_SOMBRA"], 0.6, ""),
 "esquiva_manto": (["CLIP_ESQUIVA_SOMBRA"], 0.5, ""),
 "cair_costas": (["CLIP_CAIR_SOMBRA"], 0.5, ""),
 "max_trevas_carga": (["CLIP_MAX_SOMBRA"], 0.45, ""),
 "levantar_meio": (["CLIP_LEVANTAR_SOMBRA"], 0.6, ""),
 "rolamento_saida": (["CLIP_ROLAMENTO_SOMBRA"], 0.8, ""),
 "taunt_chamando": (["CLIP_TAUNT_SOMBRA"], 0.5, "garra semicerrada chamando"),
 "derrota_joelhos": (["CLIP_DERROTA_SOMBRA"], 0.7, ""),
 "transformacao_inicio": (["CLIP_ENTRADA_SOMBRA"], 0.35, "fumaça com franja esverdeada leve"),
 "andar_passada": (["CLIP_ANDAR_SOMBRA"], 0.5, ""),
 "correr_manto": (["CLIP_CORRER_SOMBRA"], 0.5, ""),
 "apanhar_aereo_girando": (["CLIP_APANHAR_AEREO_SOMBRA"], 0.5, ""),
 "rec_aerea_manto": (["CLIP_REC_AEREA_SOMBRA"], 0.5, ""),
 "apanhar_barriga": (["CLIP_APANHAR_SOMBRA"], 0.5, ""),
 "bloquear_cruzado": (["CLIP_BLOQUEAR_SOMBRA"], 0.5, ""),
 "bloquear_agachado_manto": (["CLIP_BLOQUEAR_AGACHADO_SOMBRA"], 0.5, "guarda em X vizinha das outras"),
 "pular_descida_garra": (["CLIP_PULAR_SOMBRA"], 0.65, ""),
 "impacto_guarda_agachado": (["CLIP_IMPACTO_GUARDA_AGACHADO_SOMBRA"], 0.5, "guarda em X vizinha das outras"),
 "agachar_manto": (["CLIP_AGACHAR_SOMBRA"], 0.5, ""),
 "pouso_meio": (["CLIP_POUSO_SOMBRA"], 0.5, ""),
 "impacto_guarda_aberto": (["CLIP_IMPACTO_GUARDA_SOMBRA"], 0.5, "garras abertas sem cruzar"),
 "virar_manto": (["CLIP_VIRAR_SOMBRA"], 0.5, "costas parciais no virar"),
 "transformacao_meio": (["CLIP_MAX_SOMBRA"], 0.75, "pernas dissolvendo em fumaça; franja esverdeada leve"),
 "tonto_cambaleio": (["CLIP_TONTO_SOMBRA"], 0.5, ""),
}

def main():
    kt = KT.read_text()
    if "TRIPLO2_SOMBRA_2026_12_26" in kt:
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
        alvo = f"so2_{pose}"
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
                if not token.startswith("s2_b_"):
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
    linhas = "\n".join(f'        "so2_{p}" -> 1.1818f'
                       for p in sorted(poses))
    fun = ("\n    // 0.269.0 triplo2 Sombra 2026-12-26: "
           "canvas comum 520, pes na base\n"
           "    private fun fatorPoseSo2Sombra20261226(pose: String): "
           "Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora_cadeia = ("        fatorPoseMu2Mushi20261226(pose) ?:\n"
                     "        1f")
    assert kt.count(ancora_cadeia) == 1
    kt = kt.replace(ancora_cadeia,
                    "        fatorPoseMu2Mushi20261226(pose) ?:\n"
                    "        fatorPoseSo2Sombra20261226(pose) ?:\n"
                    "        1f", 1)
    ancora_fun = ("    private fun fatorPosePvVideo(pose: String): "
                  "Float? = when (pose) {")
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun + "\n" + ancora_fun, 1)

    lista = ", ".join(f'"so2_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO2_MUSHI = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre,
                    "    // 0.269.0 poses triplo2 do Sombra "
                    "(so sombra; copia dos outros intacta)\n"
                    "    private val POSES_PRELOAD_TRIPLO2_SOMBRA = "
                    f"listOf({lista})\n\n" + ancora_pre, 1)
    ramo = ('"sombra" -> POSES_PRELOAD +\n'
            '                        POSES_PRELOAD_SOMBRA + POSES_PRELOAD_VAR_SOMBRA +\n'
            '                        POSES_PRELOAD_VAR_GENERICO + POSES_PRELOAD_TRIPLO\n')
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo,
                    ramo[:-1] + " +\n"
                    "                        "
                    "POSES_PRELOAD_TRIPLO2_SOMBRA\n", 1)

    velho = 'private val VERSAO_JOGO = "0.268.0" /* TRIPLO2_MUSHI_2026_12_26'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.269.0" '
            '/* TRIPLO2_SOMBRA_2026_12_26: 24 poses novas so2_* do '
            'Sombra chefao (folhas chroma verde 3x2 geradas da '
            'opcao D aprovada + contato triplo, conferidas, sem '
            'aprovacao do Guigo ainda, nenhuma folha descartada, '
            'capuz pontudo manto roxo rasgado rosto sombra negra '
            'olhos vermelhos garras abertas, transformacao '
            'inicio na entrada e meio dissolvendo no MAX sem '
            'texto do que copiou) recortadas, escala pela '
            'referencia em pe da folha canvas 520 pes na base, '
            'cada uma substituindo um slot blend s2_b_* sem hit '
            'do clip semantico mantendo ticks/dx/dy/esc/rot/'
            'smear/ghost/hurt/hit (blend 299->275/672, Sombra 72 '
            'poses novas distintas, 526->550 sprites); '
            'fatorPoseSo2Sombra20261226 1.1818f, preload so no '
            'sombra, copia/transformacao e trava ate zerar '
            'intactas; ressalvas taunt garra semicerrada, guardas '
            'em X vizinhas, impacto guarda garras abertas, '
            'fumaca franja esverdeada leve; tamanho do lutador '
            'Mobile nao mexido; Jhonatan fora; local sem subir, '
            'nao pronto, nao igual ao video, falta CI/aparelho/'
            'Guigo */ '
            '// 0.268.0 /* TRIPLO2_MUSHI_2026_12_26')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)

    g = GRADLE.read_text()
    assert "versionCode = 331" in g and 'versionName = "0.268.0"' in g
    g = g.replace("versionCode = 331", "versionCode = 332")
    g = g.replace('versionName = "0.268.0"', 'versionName = "0.269.0"')
    GRADLE.write_text(g)

    (Path(__file__).parent / "trocas-clips.json").write_text(
        json.dumps([{"pose": a, "slot_antigo": t, "clip": c,
                     "quadro": i, "ressalva": r}
                    for _p, t, a, c, i, r in trocas],
                   ensure_ascii=False, indent=1), encoding="utf-8")
    print("versao 0.269.0/332")


if __name__ == "__main__":
    main()
