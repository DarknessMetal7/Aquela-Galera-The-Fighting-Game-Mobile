#!/usr/bin/env python3
"""Remapeia clips inserindo as 24 poses x_* do Darkness (2026-12-26).

Molde: tools/triplo-2026-12-25/remapear_clips.py. Cada pose nova
substitui UM slot blend w_b_* (sem hit=, ainda nao ocupado por
t_/x_) do clip semantico dela, mantendo ticks/dx/dy/esc/rot/
smear/ghost/hurt/hit do slot: frame data, caixas, dano,
save/replay/PvP intactos. Tambem:
- fatorPoseX20261226: x_* -> 520/440 = 1.1818f (canvas comum),
  subfuncao nova ligada na cadeia antes do 1f final (nunca
  engordar when existente: Method too large);
- preload POSES_PRELOAD_TRIPLO2 so no ramo guigo (Sombra copiando
  o Darkness usa def=LUTADORES[estilo] e sombraProprio=false,
  entao le sprites/guigo/skin1/x_* -- sem duplicar na pasta
  sombra; prova no README da leva);
- versao 0.255.0/code318 -> 0.256.0/code319 (local, sem subir).
Idempotente pelo marcador TRIPLO2_DARKNESS_2026_12_26.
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
 "virar_meio": (["CLIP_VIRAR_DARKNESS"], 0.5, ""),
 "tonto_cambaleio": (["CLIP_TONTO_DARKNESS"], 0.5, ""),
 "bloquear_agachado": (["CLIP_BLOQUEAR_AGACHADO_DARKNESS",
                        "CLIP_IMPACTO_GUARDA_AGACHADO_DARKNESS"],
                       0.5, ""),
 "apanhar_agachado": (["CLIP_APANHAR_DARKNESS"], 0.6,
                      "sem clip de apanhar agachado; clip de apanhar"),
 "apanhar_aereo": (["CLIP_APANHAR_AEREO_DARKNESS"], 0.5, ""),
 "cair_costas": (["CLIP_CAIR_DARKNESS"], 0.55, ""),
 "levantar_rolando": (["CLIP_LEVANTAR_DARKNESS",
                       "CLIP_ROLAMENTO_DARKNESS"], 0.5, ""),
 "esquiva_rolamento": (["CLIP_ESQUIVA_DARKNESS",
                        "CLIP_ROLAMENTO_DARKNESS"], 0.5, ""),
 "dash_fim": (["CLIP_DASH_FRENTE_DARKNESS"], 0.85, ""),
 "correr_freio": (["CLIP_FREDA_DARKNESS",
                   "CLIP_CORRER_DARKNESS"], 0.6, ""),
 "garra_curta_recupera": (["CLIP_GARRA_DESCENDENTE",
                           "CLIP_GARRAS_REKKA1"], 0.85, ""),
 "chute_recupera": (["CLIP_GARRA_LARGO"], 0.85,
                    "Darkness sem clip de chute; garra larga "
                    "(onde o t_chute_alto ja entrou)"),
 "garras_cruzadas_fim": (["CLIP_GARRA_CRUZADA"], 0.85, ""),
 "especial_recupera": (["CLIP_GARRA_ESPECIAL_DARKNESS"], 0.85, ""),
 "super_carga_profunda": (["CLIP_MAX_DARKNESS"], 0.25, ""),
 "super_recupera": (["CLIP_MAX_DARKNESS"], 0.85, ""),
 "teleporte_saindo": (["CLIP_TELEPORTE_SOMBRIO"], 0.2, ""),
 "teleporte_chegando": (["CLIP_TELEPORTE_SOMBRIO"], 0.8, ""),
 "entrada_passo": (["CLIP_ENTRADA_DARKNESS"], 0.4, ""),
 "taunt_garra_alta": (["CLIP_TAUNT_DARKNESS"], 0.5, ""),
 "vitoria_cabelo": (["CLIP_VITORIA_DARKNESS"], 0.6, ""),
 "idle_peso": (["CLIP_IDLE_DARKNESS"], 0.5, ""),
 "ko_deitado": (["CLIP_DERROTA_DARKNESS"], 0.85, ""),
 "varrida_recupera": (["CLIP_GARRA_RASTEIRA",
                       "CLIP_GARRA_BAIXA"], 0.85, ""),
}


def main():
    kt = KT.read_text()
    if "TRIPLO2_DARKNESS_2026_12_26" in kt:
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
        alvo = f"x_{pose}"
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

    # fatorPose x_* (subfuncao nova, cadeia antes do 1f final)
    poses = [i["pose"] for i in MAN["poses"]]
    linhas = "\n".join(f'        "x_{p}" -> 1.1818f'
                       for p in sorted(poses))
    fun = ("\n    // 0.256.0 triplo2 Darkness 2026-12-26: "
           "canvas comum 520, pes na base\n"
           "    private fun fatorPoseX20261226(pose: String): "
           "Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora_cadeia = ("        fatorPoseTriplo20261225(pose) ?:\n"
                     "        1f")
    assert kt.count(ancora_cadeia) == 1
    kt = kt.replace(ancora_cadeia,
                    "        fatorPoseTriplo20261225(pose) ?:\n"
                    "        fatorPoseX20261226(pose) ?:\n"
                    "        1f", 1)
    ancora_fun = ("    private fun fatorPosePvVideo(pose: String): "
                  "Float? = when (pose) {")
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun + "\n" + ancora_fun, 1)

    # preload x_* so no ramo guigo
    lista = ", ".join(f'"x_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre,
                    "    // 0.256.0 poses triplo2 do Darkness "
                    "(so guigo; Sombra copiando le a pasta dele)\n"
                    f"    private val POSES_PRELOAD_TRIPLO2 = "
                    f"listOf({lista})\n\n" + ancora_pre, 1)
    ramo_guigo = ('"guigo" -> POSES_PRELOAD +\n'
                  '                        POSES_PRELOAD_DARKNESS + '
                  'POSES_PRELOAD_VAR_DARKNESS +\n'
                  '                        POSES_PRELOAD_VAR_GENERICO'
                  ' + POSES_PRELOAD_TRIPLO\n')
    assert kt.count(ramo_guigo) == 1, kt.count(ramo_guigo)
    kt = kt.replace(ramo_guigo,
                    ramo_guigo[:-1] + " +\n"
                    "                        POSES_PRELOAD_TRIPLO2\n",
                    1)

    # versao (mantem o historico que segue na mesma linha)
    velho = 'private val VERSAO_JOGO = "0.255.0" /* CARDS_JAO_PV_2026_12_26:'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.256.0" '
            '/* TRIPLO2_DARKNESS_2026_12_26: 24 poses novas x_* do '
            'Darkness (folhas geradas da opcao D, conferidas, sem '
            'aprovacao do Guigo ainda) recortadas chroma verde, '
            'escala pela referencia em pe da folha canvas 520 pes '
            'na base, cada uma substituindo um slot blend w_b_* '
            'sem hit do clip semantico mantendo ticks/dx/dy/esc/'
            'rot/smear/ghost/hurt/hit; fatorPoseX20261226 1.1818f, '
            'preload so no guigo (Sombra copiando o Darkness le a '
            'pasta guigo, sem duplicar); Jhonatan fora; local sem '
            'subir, nao pronto, nao igual ao video, falta CI/'
            'aparelho/Guigo */ // 0.255.0 /* CARDS_JAO_PV_2026_12_26:')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)

    g = GRADLE.read_text()
    assert "versionCode = 318" in g and 'versionName = "0.255.0"' in g
    g = g.replace("versionCode = 318", "versionCode = 319")
    g = g.replace('versionName = "0.255.0"', 'versionName = "0.256.0"')
    GRADLE.write_text(g)

    (Path(__file__).parent / "trocas-clips.json").write_text(
        json.dumps([{"pose": a, "slot_antigo": t, "clip": c,
                     "quadro": i, "ressalva": r}
                    for _p, t, a, c, i, r in trocas],
                   ensure_ascii=False, indent=1), encoding="utf-8")
    print("versao 0.256.0/319")


if __name__ == "__main__":
    main()
