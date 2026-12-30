"""Remapeia clips inserindo 24 poses p2_* do Piu (2026-12-26).
Molde triplo2-alex. Cada pose substitui UM slot blend p_b_* sem
hit do clip semantico (maiores buracos: andartras 18, esquiva/
cair 16, tonto/vitoria/rodado curto/levantar 14, derrota/
rolamento/recuo 13, rodado forte/esforco 12, max/beat/rec
area/correr 11, taunt/entrada/rasteira/chute aereo/apanhar
aereo/agachar 10, empurrao/chute rodado 9). Blend 484->460/918.
fatorPoseP2Piu20261226, preload so piu, versao 0.266->0.267/330.
Idempotente TRIPLO2_PIU_2026_12_26.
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
 "andartras_guarda": (["CLIP_ANDAR_TRAS_PIU"], 0.5, ""),
 "esquiva_desvio_baixo": (["CLIP_ESQUIVA_PIU"], 0.5, ""),
 "cair_girando": (["CLIP_CAIR_PIU"], 0.5, ""),
 "tonto_cambaleio": (["CLIP_TONTO_PIU"], 0.5, ""),
 "vitoria_aponta_rima": (["CLIP_VITORIA_PIU"], 0.6, ""),
 "rodado_curto_meio": (["CLIP_PIU_RODADO_CURTO"], 0.55, "pose ativa sem hit="),
 "levantar_giro": (["CLIP_LEVANTAR_PIU"], 0.65, ""),
 "derrota_joelhos": (["CLIP_DERROTA_PIU"], 0.7, ""),
 "rolamento_saida": (["CLIP_ROLAMENTO_PIU"], 0.8, ""),
 "recuo_tropecando": (["CLIP_PIU_RECUO_TROPECANDO"], 0.5, "le queda pra tras, cordao balanca"),
 "rodado_forte_meio": (["CLIP_PIU_RODADO_FORTE"], 0.55, "pose ativa sem hit="),
 "esforco_carga": (["CLIP_PIU_ESFORCO"], 0.5, ""),
 "max_carga": (["CLIP_MAX_PIU"], 0.55, "notas roxas pos-despill"),
 "beat_final_meio": (["CLIP_PIU_BEAT_FINAL"], 0.55, "pose ativa sem hit=; notas roxas pos-despill"),
 "rec_aerea_virando": (["CLIP_REC_AEREA_PIU"], 0.5, ""),
 "correr_impulso": (["CLIP_CORRER_PIU"], 0.5, ""),
 "taunt_apontando": (["CLIP_TAUNT_PIU"], 0.5, ""),
 "entrada_passo": (["CLIP_ENTRADA_PIU"], 0.5, ""),
 "rasteira_giro": (["CLIP_PIU_RASTEIRA"], 0.55, "pose ativa sem hit="),
 "chute_aereo_mergulho": (["CLIP_PIU_CHUTE_AEREO"], 0.55, "pose ativa sem hit=; cordao pendurado pelo lean"),
 "apanhar_aereo": (["CLIP_APANHAR_AEREO_PIU"], 0.5, ""),
 "agachar_descendo": (["CLIP_AGACHAR_PIU"], 0.5, ""),
 "empurrao_palmas": (["CLIP_PIU_EMPURRAO_CD"], 0.55, "pose ativa sem hit="),
 "chute_rodado_meio": (["CLIP_PIU_CHUTE_RODADO"], 0.55, "pose ativa sem hit="),
}


def main():
    kt = KT.read_text()
    if "TRIPLO2_PIU_2026_12_26" in kt:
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
        alvo = f"p2_{pose}"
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
                if not token.startswith("p_b_"):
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
    linhas = "\n".join(f'        "p2_{p}" -> 1.1818f'
                       for p in sorted(poses))
    fun = ("\n    // 0.267.0 triplo2 Piu 2026-12-26: "
           "canvas comum 520, pes na base\n"
           "    private fun fatorPoseP2Piu20261226(pose: String): "
           "Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora_cadeia = ("        fatorPoseA2Alex20261226(pose) ?:\n"
                     "        1f")
    assert kt.count(ancora_cadeia) == 1
    kt = kt.replace(ancora_cadeia,
                    "        fatorPoseA2Alex20261226(pose) ?:\n"
                    "        fatorPoseP2Piu20261226(pose) ?:\n"
                    "        1f", 1)
    ancora_fun = ("    private fun fatorPosePvVideo(pose: String): "
                  "Float? = when (pose) {")
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun + "\n" + ancora_fun, 1)

    lista = ", ".join(f'"p2_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO2_ALEX = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre,
                    "    // 0.267.0 poses triplo2 do Piu "
                    "(so piu; Sombra copiando le a pasta dele)\n"
                    "    private val POSES_PRELOAD_TRIPLO2_PIU = "
                    f"listOf({lista})\n\n" + ancora_pre, 1)
    ramo = ('"piu" -> POSES_PRELOAD +\n'
            '                        POSES_PRELOAD_PIU + POSES_PRELOAD_VAR_PIU +\n'
            '                        POSES_PRELOAD_VAR_GENERICO + POSES_PRELOAD_TRIPLO\n')
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo,
                    ramo[:-1] + " +\n"
                    "                        "
                    "POSES_PRELOAD_TRIPLO2_PIU\n", 1)

    velho = 'private val VERSAO_JOGO = "0.266.0" /* TRIPLO2_ALEX_2026_12_26'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.267.0" '
            '/* TRIPLO2_PIU_2026_12_26: 24 poses novas p2_* do '
            'Piu Poi Pangua (folhas chroma magenta geradas da '
            'opcao C aprovada + contato triplo, conferidas, sem '
            'aprovacao do Guigo ainda, nenhuma folha descartada, '
            'cordao dourado reto simetrico centrado nas poses em '
            'pe) recortadas, escala pela referencia em pe da '
            'folha canvas 520 pes na base, cada uma substituindo '
            'um slot blend p_b_* sem hit do clip semantico dos '
            'maiores buracos mantendo ticks/dx/dy/esc/rot/smear/'
            'ghost/hurt/hit (blend 484->460/918, Piu 72 poses '
            'novas distintas, 559->583 sprites); '
            'fatorPoseP2Piu20261226 1.1818f, preload so no piu '
            '(Sombra copiando o Piu le a pasta piu, sem '
            'duplicar); ressalvas recuo tropecando le queda pra '
            'tras com cordao balancando, chute aereo cordao '
            'pendurado pelo lean, notas do rodado/max/beat '
            'roxas apos despill magenta, poses ativas em slot '
            'sem hit; tamanho do lutador Mobile nao mexido; '
            'Jhonatan fora; local sem subir, nao pronto, nao '
            'igual ao video, falta CI/aparelho/Guigo */ '
            '// 0.266.0 /* TRIPLO2_ALEX_2026_12_26')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)

    g = GRADLE.read_text()
    assert "versionCode = 329" in g and 'versionName = "0.266.0"' in g
    g = g.replace("versionCode = 329", "versionCode = 330")
    g = g.replace('versionName = "0.266.0"', 'versionName = "0.267.0"')
    GRADLE.write_text(g)

    (Path(__file__).parent / "trocas-clips.json").write_text(
        json.dumps([{"pose": a, "slot_antigo": t, "clip": c,
                     "quadro": i, "ressalva": r}
                    for _p, t, a, c, i, r in trocas],
                   ensure_ascii=False, indent=1), encoding="utf-8")
    print("versao 0.267.0/330")


if __name__ == "__main__":
    main()
