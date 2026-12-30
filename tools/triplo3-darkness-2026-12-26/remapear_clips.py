#!/usr/bin/env python3
"""Remapeia clips inserindo as 24 poses y_* do Darkness (2026-12-26).

Molde: tools/triplo2-2026-12-26/remapear_clips.py. Cada pose nova
substitui UM slot blend w_b_* sem hit= do clip semantico dela,
mantendo ticks/dx/dy/esc/rot/smear/ghost/hurt/hit: frame data,
caixas, dano, save/replay/PvP intactos. Blend nos clips do
Darkness 558 -> 534 de 952. Tambem:
- fatorPoseY20261226: y_* -> 520/440 = 1.1818f, subfuncao nova
  ligada na cadeia depois do XB e antes do 1f final;
- preload POSES_PRELOAD_TRIPLO3 so no ramo guigo (Sombra copiando
  o Darkness usa def do estilo copiado e sombraProprio=false,
  entao le sprites/guigo/skin1/y_* -- sem duplicar na pasta
  sombra; prova no README/teste da leva);
- versao 0.257.0/code320 -> 0.258.0/code321 (local, sem subir).
Ressalvas: poses ativas (rekka2/rekka3/garra aerea/varrida)
entram em slot sem hit= pela regra da leva; andar tras so le a
direcao no movimento; rekka3 le fim do rasgo; correr_contato pe
sem contato claro; taunt sorriso marcado.
Idempotente pelo marcador TRIPLO3_DARKNESS_2026_12_26.
"""
import json, re
from pathlib import Path

BASE = Path(__file__).resolve().parents[3]
KT = BASE / ("mobile/app/src/main/java/br/com/darknessmetal7/"
             "guigofighters/MainActivity.kt")
GRADLE = BASE / "mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent
                  / "manifesto-assets.json").read_text())

# pose -> ([clips candidatos em ordem], fracao alvo no clip, ressalva)
MAPA = {
 "tonto_esquerda": (["CLIP_TONTO_DARKNESS"], 0.3, ""),
 "tonto_direita": (["CLIP_TONTO_DARKNESS"], 0.55, ""),
 "tonto_cabeca_baixa": (["CLIP_TONTO_DARKNESS"], 0.8, ""),
 "andartras_passagem": (["CLIP_ANDAR_TRAS_DARKNESS"], 0.35,
                        "direcao so le no movimento"),
 "andartras_calcanhar": (["CLIP_ANDAR_TRAS_DARKNESS"], 0.65,
                         "direcao so le no movimento"),
 "virar_costas": (["CLIP_VIRAR_DARKNESS"], 0.75, ""),
 "rolamento_inicio": (["CLIP_ROLAMENTO_DARKNESS"], 0.25, ""),
 "rolamento_fim": (["CLIP_ROLAMENTO_DARKNESS"], 0.8, ""),
 "derrota_joelhos": (["CLIP_DERROTA_DARKNESS"], 0.6, ""),
 "rekka2_cruzado": (["CLIP_GARRAS_REKKA2"], 0.55,
                    "pose ativa em slot sem hit pela regra"),
 "rekka3_descendente": (["CLIP_GARRAS_REKKA3"], 0.7,
                        "le fim do rasgo; ativa sem hit"),
 "garra_aerea_mergulho": (["CLIP_GARRA_AEREA"], 0.55,
                          "pose ativa em slot sem hit"),
 "entrada_chegada": (["CLIP_ENTRADA_DARKNESS"], 0.75, ""),
 "vitoria_final": (["CLIP_VITORIA_DARKNESS"], 0.85,
                   "altura capeada pelo canvas 520"),
 "defender_agachado_impacto":
     (["CLIP_IMPACTO_GUARDA_AGACHADO_DARKNESS"], 0.5, ""),
 "correr_passagem": (["CLIP_CORRER_DARKNESS"], 0.35, ""),
 "correr_contato": (["CLIP_CORRER_DARKNESS"], 0.65,
                    "pe da frente sem contato claro na folha"),
 "esquiva_mergulho": (["CLIP_ESQUIVA_DARKNESS"], 0.35, ""),
 "garra_baixa_varrida": (["CLIP_GARRA_RASTEIRA"], 0.5,
                         "pose ativa em slot sem hit"),
 "dash_inicio": (["CLIP_DASH_FRENTE_DARKNESS"], 0.3, ""),
 "backdash_pouso": (["CLIP_DASH_TRAS_DARKNESS"], 0.85, ""),
 "pular_subida": (["CLIP_PULAR_DARKNESS"], 0.2, ""),
 "pouso_agachado": (["CLIP_POUSO_AGACHADO_DARKNESS"], 0.6, ""),
 "taunt_garra_baixa": (["CLIP_TAUNT_DARKNESS"], 0.8,
                       "sorriso de dentes marcado na folha"),
}


def main():
    kt = KT.read_text()
    if "TRIPLO3_DARKNESS_2026_12_26" in kt:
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
        alvo = f"y_{pose}"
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
                if not token.startswith("w_b_"):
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

    # fatorPose y_* (subfuncao nova, cadeia antes do 1f final)
    poses = [i["pose"] for i in MAN["poses"]]
    linhas = "\n".join(f'        "y_{p}" -> 1.1818f'
                       for p in sorted(poses))
    fun = ("\n    // 0.258.0 triplo3 Darkness 2026-12-26: "
           "canvas comum 520, pes na base\n"
           "    private fun fatorPoseY20261226(pose: String): "
           "Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora_cadeia = ("        fatorPoseXB20261226(pose) ?:\n"
                     "        1f")
    assert kt.count(ancora_cadeia) == 1
    kt = kt.replace(ancora_cadeia,
                    "        fatorPoseXB20261226(pose) ?:\n"
                    "        fatorPoseY20261226(pose) ?:\n"
                    "        1f", 1)
    ancora_fun = ("    private fun fatorPosePvVideo(pose: String): "
                  "Float? = when (pose) {")
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun + "\n" + ancora_fun, 1)

    # preload y_* so no ramo guigo
    lista = ", ".join(f'"y_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre,
                    "    // 0.258.0 poses triplo3 do Darkness "
                    "(so guigo; Sombra copiando le a pasta dele)\n"
                    f"    private val POSES_PRELOAD_TRIPLO3 = "
                    f"listOf({lista})\n\n" + ancora_pre, 1)
    ramo_guigo = ('"guigo" -> POSES_PRELOAD +\n'
                  '                        POSES_PRELOAD_DARKNESS + '
                  'POSES_PRELOAD_VAR_DARKNESS +\n'
                  '                        POSES_PRELOAD_VAR_GENERICO'
                  ' + POSES_PRELOAD_TRIPLO +\n'
                  '                        POSES_PRELOAD_TRIPLO2\n')
    assert kt.count(ramo_guigo) == 1, kt.count(ramo_guigo)
    kt = kt.replace(ramo_guigo,
                    ramo_guigo[:-1] + " +\n"
                    "                        POSES_PRELOAD_TRIPLO3\n",
                    1)

    # versao (mantem o historico que segue na mesma linha)
    velho = 'private val VERSAO_JOGO = "0.257.0" /* TRIPLO2_BATUTA_2026_12_26:'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.258.0" '
            '/* TRIPLO3_DARKNESS_2026_12_26: 24 poses novas y_* do '
            'Darkness (folhas geradas da opcao D, conferidas, sem '
            'aprovacao do Guigo ainda) recortadas chroma verde, '
            'escala pela referencia em pe da folha canvas 520 pes '
            'na base, cada uma substituindo um slot blend w_b_* '
            'sem hit do clip semantico mantendo ticks/dx/dy/esc/'
            'rot/smear/ghost/hurt/hit (blend 558->534/952); '
            'fatorPoseY20261226 1.1818f, preload so no guigo '
            '(Sombra copiando o Darkness le a pasta guigo, sem '
            'duplicar); ressalvas andar tras so no movimento, '
            'rekka3 fim do rasgo, correr contato pe sem contato '
            'claro, taunt sorriso marcado; Jhonatan fora; local '
            'sem subir, nao pronto, nao igual ao video, falta CI/'
            'aparelho/Guigo */ // 0.257.0 /* TRIPLO2_BATUTA_2026_12_26:')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)

    g = GRADLE.read_text()
    assert "versionCode = 320" in g and 'versionName = "0.257.0"' in g
    g = g.replace("versionCode = 320", "versionCode = 321")
    g = g.replace('versionName = "0.257.0"', 'versionName = "0.258.0"')
    GRADLE.write_text(g)

    (Path(__file__).parent / "trocas-clips.json").write_text(
        json.dumps([{"pose": a, "slot_antigo": t, "clip": c,
                     "quadro": i, "ressalva": r}
                    for _p, t, a, c, i, r in trocas],
                   ensure_ascii=False, indent=1), encoding="utf-8")
    print("versao 0.258.0/321")


if __name__ == "__main__":
    main()
