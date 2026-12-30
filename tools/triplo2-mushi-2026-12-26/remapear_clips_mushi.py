"""Remapeia clips inserindo 24 poses mu2_* do Mushi (2026-12-26).
Molde triplo2-piu. Cada pose substitui UM slot blend m2_b_* sem
hit do clip semantico (maiores buracos: tonto 19, andartras 18,
cair 17, vitoria/entrada 15, taunt/max 14, esquiva 13, levantar
12, correr 11, recaerea/empurrao/chutejudo/andar 10, rolamento/
rasteira/chuteaereo 9, derrota/queda/bloqagach 8, palma/contra/
agachar/bloquear 7). Blend 377->353/888.
fatorPoseMu2Mushi20261226, preload so mushi, versao 0.267->0.268/331.
Idempotente TRIPLO2_MUSHI_2026_12_26.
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
 "tonto_cambaleio": (["CLIP_TONTO_MUSHI"], 0.5, ""),
 "andartras_guarda": (["CLIP_ANDAR_TRAS_MUSHI"], 0.5, ""),
 "cair_girando": (["CLIP_CAIR_MUSHI"], 0.5, ""),
 "vitoria_fala": (["CLIP_VITORIA_MUSHI"], 0.6, ""),
 "entrada_passo": (["CLIP_ENTRADA_MUSHI"], 0.5, ""),
 "taunt_falando": (["CLIP_TAUNT_MUSHI"], 0.5, ""),
 "max_carga": (["CLIP_MAX_MUSHI"], 0.55, ""),
 "esquiva_desvio": (["CLIP_ESQUIVA_MUSHI"], 0.5, ""),
 "levantar_apoio": (["CLIP_LEVANTAR_MUSHI"], 0.65, ""),
 "correr_impulso": (["CLIP_CORRER_MUSHI"], 0.5, ""),
 "rec_aerea_virando": (["CLIP_REC_AEREA_MUSHI"], 0.5, ""),
 "empurrao_palmas": (["CLIP_MUSHI_EMPURRAO_CD"], 0.55, "pose ativa sem hit="),
 "chute_judo_meio": (["CLIP_MUSHI_CHUTE_JUDO"], 0.55, "pose ativa sem hit="),
 "andar_passo": (["CLIP_ANDAR_MUSHI"], 0.5, ""),
 "rolamento_saida": (["CLIP_ROLAMENTO_MUSHI"], 0.8, ""),
 "rasteira_judo_meio": (["CLIP_MUSHI_RASTEIRA_JUDO"], 0.55, "pose ativa sem hit="),
 "chute_aereo_mergulho": (["CLIP_MUSHI_CHUTE_AEREO"], 0.55, "pose ativa sem hit="),
 "derrota_joelhos": (["CLIP_DERROTA_MUSHI"], 0.7, ""),
 "queda_pesada_meio": (["CLIP_MUSHI_QUEDA_PESADA"], 0.55, "le puxada baixa; pose ativa sem hit="),
 "bloquear_agachado": (["CLIP_BLOQUEAR_AGACHADO_MUSHI"], 0.5, ""),
 "palma_baixa_meio": (["CLIP_MUSHI_PALMA_BAIXA"], 0.55, "pose ativa sem hit="),
 "contra_ataque_meio": (["CLIP_MUSHI_CONTRA_ATAQUE"], 0.55, "le agarrao alto; pose ativa sem hit="),
 "agachar_descendo": (["CLIP_AGACHAR_MUSHI"], 0.5, ""),
 "bloquear_impacto": (["CLIP_BLOQUEAR_MUSHI"], 0.5, "punhos em vez de antebracos"),
}

def main():
    kt = KT.read_text()
    if "TRIPLO2_MUSHI_2026_12_26" in kt:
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
        alvo = f"mu2_{pose}"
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
                if not token.startswith("m2_b_"):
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
    linhas = "\n".join(f'        "mu2_{p}" -> 1.1818f'
                       for p in sorted(poses))
    fun = ("\n    // 0.268.0 triplo2 Mushi 2026-12-26: "
           "canvas comum 520, pes na base\n"
           "    private fun fatorPoseMu2Mushi20261226(pose: String): "
           "Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora_cadeia = ("        fatorPoseP2Piu20261226(pose) ?:\n"
                     "        1f")
    assert kt.count(ancora_cadeia) == 1
    kt = kt.replace(ancora_cadeia,
                    "        fatorPoseP2Piu20261226(pose) ?:\n"
                    "        fatorPoseMu2Mushi20261226(pose) ?:\n"
                    "        1f", 1)
    ancora_fun = ("    private fun fatorPosePvVideo(pose: String): "
                  "Float? = when (pose) {")
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun + "\n" + ancora_fun, 1)

    lista = ", ".join(f'"mu2_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO2_PIU = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre,
                    "    // 0.268.0 poses triplo2 do Mushi "
                    "(so mushi; Sombra copiando le a pasta dele)\n"
                    "    private val POSES_PRELOAD_TRIPLO2_MUSHI = "
                    f"listOf({lista})\n\n" + ancora_pre, 1)
    ramo = ('"mushi" -> POSES_PRELOAD +\n'
            '                        POSES_PRELOAD_MUSHI + POSES_PRELOAD_VAR_MUSHI +\n'
            '                        POSES_PRELOAD_VAR_GENERICO + POSES_PRELOAD_TRIPLO\n')
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo,
                    ramo[:-1] + " +\n"
                    "                        "
                    "POSES_PRELOAD_TRIPLO2_MUSHI\n", 1)

    velho = 'private val VERSAO_JOGO = "0.267.0" /* TRIPLO2_PIU_2026_12_26'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.268.0" '
            '/* TRIPLO2_MUSHI_2026_12_26: 24 poses novas mu2_* do '
            'Mushi Sales Mushimba (folhas chroma magenta geradas da '
            'opcao E aprovada + contato triplo, conferidas, sem '
            'aprovacao do Guigo ainda, nenhuma folha descartada, '
            'camiseta vermelha cargo cinza-escuro tenis azul, '
            'judo/Daimon, sem avental sem raio azul) recortadas, '
            'escala pela referencia em pe da folha canvas 520 pes '
            'na base (folha2 sem pose em pe calibrada 360), cada '
            'uma substituindo um slot blend m2_b_* sem hit do clip '
            'semantico dos maiores buracos mantendo ticks/dx/dy/'
            'esc/rot/smear/ghost/hurt/hit (blend 377->353/888, '
            'Mushi 72 poses novas distintas, 558->582 sprites); '
            'fatorPoseMu2Mushi20261226 1.1818f, preload so no '
            'mushi (Sombra copiando o Mushi le a pasta mushi, sem '
            'duplicar); ressalvas queda pesada le puxada baixa, '
            'contra-ataque le agarrao alto, bloquear impacto com '
            'punhos, poses ativas em slot sem hit; tamanho do '
            'lutador Mobile nao mexido; Jhonatan fora; local sem '
            'subir, nao pronto, nao igual ao video, falta CI/'
            'aparelho/Guigo */ '
            '// 0.267.0 /* TRIPLO2_PIU_2026_12_26')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)

    g = GRADLE.read_text()
    assert "versionCode = 330" in g and 'versionName = "0.267.0"' in g
    g = g.replace("versionCode = 330", "versionCode = 331")
    g = g.replace('versionName = "0.267.0"', 'versionName = "0.268.0"')
    GRADLE.write_text(g)

    (Path(__file__).parent / "trocas-clips.json").write_text(
        json.dumps([{"pose": a, "slot_antigo": t, "clip": c,
                     "quadro": i, "ressalva": r}
                    for _p, t, a, c, i, r in trocas],
                   ensure_ascii=False, indent=1), encoding="utf-8")
    print("versao 0.268.0/331")


if __name__ == "__main__":
    main()
