"""Remapeia clips inserindo as 24 poses a2_* do Alex (2026-12-26).

Molde: tools/triplo2-nuscas-2026-12-26/remapear_clips_nuscas.py.
Cada pose nova substitui UM slot blend a_b_* (sem hit=) do clip
semantico dela (maiores buracos auditados: tonto/cair 20,
andar tras 18, esquiva 17, sumico curto/avanco baixo forte 15,
vitoria/entrada/levantar/empurrao 14, derrota/rolamento/taunt/
MAX/rasteira/chute baixo/chute aereo 13, sumico costas/rec
aerea/soco aereo 12, avanco baixo/correr/soco baixo 11, corte
costas 10), mantendo ticks/dx/dy/esc/rot/smear/ghost/hurt/hit.
Blend nos clips do Alex 533 -> 509 de 918. Tambem:
- fatorPoseA2Alex20261226 1.1818f ligada depois do
  fatorPoseHB20261226;
- preload POSES_PRELOAD_TRIPLO2_ALEX so no ramo alex (Sombra
  copiando o Alex le sprites/alex/skin1/a2_* -- sem duplicar);
- versao 0.265.0/code328 -> 0.266.0/code329 (local, sem subir).
Ressalvas: sumico com fantasmas afterimage; taunt aponta em vez
de chamar; max aura grande; corte_costas de costas; poses
ativas em slot sem hit=.
Idempotente pelo marcador TRIPLO2_ALEX_2026_12_26.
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
 "tonto_cambaleio_lateral": (["CLIP_TONTO_ALEX"], 0.5, ""),
 "cair_girando_costas": (["CLIP_CAIR_ALEX"], 0.5, ""),
 "andartras_guarda_alta": (["CLIP_ANDAR_TRAS_ALEX"], 0.5,
     "direcao do passo so le no jogo"),
 "esquiva_desvio_baixo": (["CLIP_ESQUIVA_ALEX"], 0.5, ""),
 "sumico_curto_meio": (["CLIP_ALEX_SUMICO_CURTO"], 0.5,
     "fantasmas afterimage desenhados; pose ativa sem hit="),
 "avanco_baixo_forte_meio": (["CLIP_ALEX_AVANCO_BAIXO_FORTE"],
     0.5, "pose ativa em slot sem hit="),
 "vitoria_aponta_ceu": (["CLIP_VITORIA_ALEX"], 0.6, ""),
 "entrada_passo_dramatico": (["CLIP_ENTRADA_ALEX"], 0.5, ""),
 "levantar_giro_guarda": (["CLIP_LEVANTAR_ALEX"], 0.65, ""),
 "empurrao_palmas": (["CLIP_ALEX_EMPURRAO_CD"], 0.55,
     "pose ativa em slot sem hit="),
 "derrota_joelhos_caindo": (["CLIP_DERROTA_ALEX"], 0.7, ""),
 "rolamento_saida_guarda": (["CLIP_ROLAMENTO_ALEX"], 0.8, ""),
 "taunt_apontando": (["CLIP_TAUNT_ALEX"], 0.5,
     "aponta em vez de chamar com o dedo"),
 "max_carga_corte": (["CLIP_MAX_ALEX"], 0.55,
     "aura grande; pose ativa em slot sem hit="),
 "rasteira_giro_baixo": (["CLIP_ALEX_RASTEIRA"], 0.55,
     "pose ativa em slot sem hit="),
 "chute_baixo_prep": (["CLIP_ALEX_CHUTE_BAIXO"], 0.3,
     "joelho armado le prep generica; sem hit="),
 "chute_aereo_mergulho": (["CLIP_ALEX_CHUTE_AEREO"], 0.55,
     "pose ativa em slot sem hit="),
 "sumico_costas_meio": (["CLIP_ALEX_SUMICO_COSTAS"], 0.5,
     "fantasmas afterimage; pose ativa sem hit="),
 "rec_aerea_virando": (["CLIP_REC_AEREA_ALEX"], 0.5, ""),
 "soco_aereo_descendente": (["CLIP_ALEX_SOCO_AEREO"], 0.55,
     "pose ativa em slot sem hit="),
 "avanco_baixo_meio": (["CLIP_ALEX_AVANCO_BAIXO"], 0.5,
     "pose ativa em slot sem hit="),
 "correr_impulso_baixo": (["CLIP_CORRER_ALEX"], 0.5, ""),
 "soco_baixo_prep": (["CLIP_ALEX_SOCO_BAIXO"], 0.3,
     "pose ativa em slot sem hit="),
 "corte_costas_meio": (["CLIP_ALEX_CORTE_COSTAS"], 0.55,
     "de costas pra camera; pose ativa sem hit="),
}


def main():
    kt = KT.read_text()
    if "TRIPLO2_ALEX_2026_12_26" in kt:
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
        alvo = f"a2_{pose}"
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
                if not token.startswith("a_b_"):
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
    linhas = "\n".join(f'        "a2_{p}" -> 1.1818f'
                       for p in sorted(poses))
    fun = ("\n    // 0.266.0 triplo2 Alex 2026-12-26: "
           "canvas comum 520, pes na base\n"
           "    private fun fatorPoseA2Alex20261226(pose: String): "
           "Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora_cadeia = ("        fatorPoseHB20261226(pose) ?:\n"
                     "        1f")
    assert kt.count(ancora_cadeia) == 1
    kt = kt.replace(ancora_cadeia,
                    "        fatorPoseHB20261226(pose) ?:\n"
                    "        fatorPoseA2Alex20261226(pose) ?:\n"
                    "        1f", 1)
    ancora_fun = ("    private fun fatorPosePvVideo(pose: String): "
                  "Float? = when (pose) {")
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun + "\n" + ancora_fun, 1)

    lista = ", ".join(f'"a2_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO2_NUSCAS = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre,
                    "    // 0.266.0 poses triplo2 do Alex "
                    "(so alex; Sombra copiando le a pasta dele)\n"
                    "    private val POSES_PRELOAD_TRIPLO2_ALEX = "
                    f"listOf({lista})\n\n" + ancora_pre, 1)
    ramo = ('"alex" -> POSES_PRELOAD +\n'
            '                        POSES_PRELOAD_ALEX + '
            'POSES_PRELOAD_VAR_ALEX +\n'
            '                        POSES_PRELOAD_VAR_GENERICO'
            ' + POSES_PRELOAD_TRIPLO\n')
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo,
                    ramo[:-1] + " +\n"
                    "                        "
                    "POSES_PRELOAD_TRIPLO2_ALEX\n", 1)

    velho = 'private val VERSAO_JOGO = "0.265.0" /* HISTORIA_BATUTA_2026_12_26'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.266.0" '
            '/* TRIPLO2_ALEX_2026_12_26: 24 poses novas a2_* do '
            'Alex Freire (folhas chroma magenta geradas da folha D '
            'aprovada + contato triplo, conferidas, sem aprovacao '
            'do Guigo ainda, nenhuma folha descartada) recortadas, '
            'escala pela referencia em pe da folha canvas 520 pes '
            'na base (folha4 sem pose em pe calibrada a 340px), '
            'cada uma substituindo um slot blend a_b_* sem hit do '
            'clip semantico dos maiores buracos mantendo ticks/dx/'
            'dy/esc/rot/smear/ghost/hurt/hit (blend 533->509/918, '
            'Alex 72 poses novas distintas, 564->588 sprites); '
            'fatorPoseA2Alex20261226 1.1818f, preload so no alex '
            '(Sombra copiando o Alex le a pasta alex, sem '
            'duplicar); ressalvas sumico com fantasmas afterimage, '
            'taunt aponta em vez de chamar, max aura grande, '
            'corte_costas de costas, chute_baixo_prep generica, '
            'poses ativas em slot sem hit; tamanho do lutador '
            'Mobile nao mexido; Jhonatan fora; local sem subir, '
            'nao pronto, nao igual ao video, falta CI/aparelho/'
            'Guigo */ // 0.265.0 /* HISTORIA_BATUTA_2026_12_26')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)

    g = GRADLE.read_text()
    assert "versionCode = 328" in g and 'versionName = "0.265.0"' in g
    g = g.replace("versionCode = 328", "versionCode = 329")
    g = g.replace('versionName = "0.265.0"', 'versionName = "0.266.0"')
    GRADLE.write_text(g)

    (Path(__file__).parent / "trocas-clips.json").write_text(
        json.dumps([{"pose": a, "slot_antigo": t, "clip": c,
                     "quadro": i, "ressalva": r}
                    for _p, t, a, c, i, r in trocas],
                   ensure_ascii=False, indent=1), encoding="utf-8")
    print("versao 0.266.0/329")


if __name__ == "__main__":
    main()
