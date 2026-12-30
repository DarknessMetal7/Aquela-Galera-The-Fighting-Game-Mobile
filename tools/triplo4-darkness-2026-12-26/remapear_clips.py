#!/usr/bin/env python3
"""Remapeia clips inserindo as 24 poses k_* do Darkness (2026-12-26).

Molde: tools/triplo3-darkness-2026-12-26/remapear_clips.py. Cada
pose nova substitui UM slot blend w_b_* sem hit= do clip
semantico dela, mantendo ticks/dx/dy/esc/rot/smear/ghost/hurt/
hit: frame data, caixas, dano, save/replay/PvP intactos. Blend
nos clips do Darkness 534 -> 510 de 952. Chute medio vai pro
CLIP_GARRA_LARGO (ataque 2 no chao do Darkness, o clip que usa
w_chute com HIT_CHUTE; nao ha clip de chute generico dele).
Tambem:
- fatorPoseK20261226: k_* -> 520/440 = 1.1818f, subfuncao nova
  ligada na cadeia depois do ZB e antes do 1f final;
- preload POSES_PRELOAD_TRIPLO4 so no ramo guigo (Sombra
  copiando o Darkness usa def do estilo copiado e
  sombraProprio=false, entao le sprites/guigo/skin1/k_* -- sem
  duplicar na pasta sombra; prova no README/teste da leva);
- versao 0.259.0/code322 -> 0.260.0/code323 (bump da rodada
  inteira: USINA_2026_12_26 + TRIPLO4_DARKNESS_2026_12_26 +
  testes vermelhos obsoletos; local, sem subir).
Ressalvas: poses ativas (rekka1/garras/chute) entram em slot
sem hit= pela regra da leva; defender_impacto_alto rosto
escondido; rekka1_recupera garra enrolada quase punho;
agachar_descendo mao no chao; cargas cabelo no rosto; chute
medio nao e baixo.
Idempotente pelo marcador TRIPLO4_DARKNESS_2026_12_26.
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
 "defender_impacto_alto": (["CLIP_IMPACTO_GUARDA_DARKNESS"], 0.45,
                           "rosto escondido atras dos antebracos"),
 "defender_passo_tras": (["CLIP_SAIR_GUARDA_PASSO_DARKNESS",
                          "CLIP_BLOQUEAR_DARKNESS"], 0.5, ""),
 "apanhar_cabeca_tras": (["CLIP_APANHAR_DARKNESS"], 0.3, ""),
 "apanhar_barriga_dobrado": (["CLIP_APANHAR_DARKNESS"], 0.65, ""),
 "cair_girando_lado": (["CLIP_CAIR_DARKNESS",
                        "CLIP_APANHAR_AEREO_DARKNESS"], 0.5, ""),
 "levantar_apoio_garra": (["CLIP_LEVANTAR_DARKNESS"], 0.4, ""),
 "rekka1_prep_baixa": (["CLIP_GARRA_REKKA1"], 0.25,
                       "pose ativa em slot sem hit pela regra"),
 "rekka1_recupera": (["CLIP_GARRA_REKKA1"], 0.8,
                     "garra de tras enrolada, quase punho"),
 "garra_dupla_descendente": (["CLIP_GARRA_DESCENDENTE",
                              "CLIP_GARRA_CRUZADA"], 0.5,
                             "pose ativa em slot sem hit"),
 "garra_gancho_curto": (["CLIP_GARRA_GANCHO"], 0.5,
                        "pose ativa em slot sem hit"),
 "especial_prep_agachado": (["CLIP_GARRA_ESPECIAL_DARKNESS"], 0.3,
                            "cabelo cobre o rosto na carga"),
 "super_prep_ajoelhado": (["CLIP_MAX_DARKNESS"], 0.3,
                          "cabelo cobre o rosto na carga"),
 "idle_respiracao_alta": (["CLIP_IDLE_DARKNESS"], 0.3, ""),
 "idle_garra_baixando": (["CLIP_IDLE_DARKNESS"], 0.7, ""),
 "agachar_descendo": (["CLIP_DESCER_DARKNESS",
                       "CLIP_AGACHAR_DARKNESS"], 0.5,
                      "mao ja no chao: fim da descida"),
 "agachar_subindo": (["CLIP_SUBIR_DARKNESS",
                      "CLIP_AGACHAR_DARKNESS"], 0.5, ""),
 "chute_medio_prep": (["CLIP_GARRA_LARGO"], 0.3,
                      "chute medio, nao baixo; ativa sem hit"),
 "chute_medio_extensao": (["CLIP_GARRA_LARGO"], 0.55,
                          "chute medio, nao baixo; ativa sem hit"),
 "entrada_virada_casaco": (["CLIP_ENTRADA_DARKNESS"], 0.45, ""),
 "vitoria_garra_peito": (["CLIP_VITORIA_DARKNESS"], 0.5, ""),
 "taunt_chama_garras": (["CLIP_TAUNT_DARKNESS"], 0.45, ""),
 "andar_contato_frente": (["CLIP_ANDAR_DARKNESS"], 0.4, ""),
 "correr_suspensao": (["CLIP_CORRER_DARKNESS"], 0.5, ""),
 "pular_descida_garra": (["CLIP_PULAR_DARKNESS"], 0.75, ""),
}


def main():
    kt = KT.read_text()
    if "TRIPLO4_DARKNESS_2026_12_26" in kt:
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
        alvo = f"k_{pose}"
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
    linhas = "\n".join(f'        "k_{p}" -> 1.1818f'
                       for p in sorted(poses))
    fun = ("\n    // 0.258.0 triplo3 Darkness 2026-12-26: "
           "canvas comum 520, pes na base\n"
           "    private fun fatorPoseK20261226(pose: String): "
           "Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora_cadeia = ("        fatorPoseZB20261226(pose) ?:\n"
                     "        1f")
    assert kt.count(ancora_cadeia) == 1
    kt = kt.replace(ancora_cadeia,
                    "        fatorPoseZB20261226(pose) ?:\n"
                    "        fatorPoseK20261226(pose) ?:\n"
                    "        1f", 1)
    ancora_fun = ("    private fun fatorPosePvVideo(pose: String): "
                  "Float? = when (pose) {")
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun + "\n" + ancora_fun, 1)

    # preload k_* so no ramo guigo
    lista = ", ".join(f'"k_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre,
                    "    // 0.260.0 poses triplo4 do Darkness "
                    "(so guigo; Sombra copiando le a pasta dele)\n"
                    f"    private val POSES_PRELOAD_TRIPLO4 = "
                    f"listOf({lista})\n\n" + ancora_pre, 1)
    ramo_guigo = ('"guigo" -> POSES_PRELOAD +\n'
                  '                        POSES_PRELOAD_DARKNESS + '
                  'POSES_PRELOAD_VAR_DARKNESS +\n'
                  '                        POSES_PRELOAD_VAR_GENERICO'
                  ' + POSES_PRELOAD_TRIPLO +\n'
                  '                        POSES_PRELOAD_TRIPLO2 +\n'
                  '                        POSES_PRELOAD_TRIPLO3\n')
    assert kt.count(ramo_guigo) == 1, kt.count(ramo_guigo)
    kt = kt.replace(ramo_guigo,
                    ramo_guigo[:-1] + " +\n"
                    "                        POSES_PRELOAD_TRIPLO4\n",
                    1)

    # versao (mantem o historico que segue na mesma linha)
    velho = 'private val VERSAO_JOGO = "0.259.0" /* TRIPLO3_BATUTA_2026_12_26:'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.260.0" '
            '/* TRIPLO4_DARKNESS_2026_12_26 + USINA_2026_12_26: '
            '24 poses novas k_* do Darkness (folhas geradas da '
            'opcao D, conferidas, sem aprovacao do Guigo ainda) '
            'recortadas chroma verde grade 3x2, escala pela '
            'referencia em pe da folha canvas 520 pes na base, '
            'cada uma substituindo um slot blend w_b_* sem hit '
            'do clip semantico mantendo ticks/dx/dy/esc/rot/'
            'smear/ghost/hurt/hit (blend 534->510/952, chute '
            'medio no CLIP_GARRA_LARGO que usa w_chute); '
            'fatorPoseK20261226 1.1818f, preload so no guigo '
            '(Sombra copiando o Darkness le a pasta guigo, sem '
            'duplicar); fundo novo da Usina do Metal ambar com '
            'veu leve (cenarios/bar.png, overlay recuado, sem '
            'mexer gameplay); 4 testes vermelhos pre-existentes '
            'resolvidos como obsoletos (docs/testes-vermelhos-'
            '2026-12-26, exit 0, sem tocar codigo do jogo); '
            'ressalvas defender rosto escondido, rekka1 '
            'recupera garra quase punho, agachar descendo mao '
            'no chao, cargas cabelo no rosto, chute medio nao '
            'baixo; Jhonatan fora; local sem subir, nao pronto, '
            'nao igual ao video, falta CI/aparelho/Guigo */ '
            '// 0.259.0 /* TRIPLO3_BATUTA_2026_12_26:')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)

    g = GRADLE.read_text()
    assert "versionCode = 322" in g and 'versionName = "0.259.0"' in g
    g = g.replace("versionCode = 322", "versionCode = 323")
    g = g.replace('versionName = "0.259.0"', 'versionName = "0.260.0"')
    GRADLE.write_text(g)

    (Path(__file__).parent / "trocas-clips.json").write_text(
        json.dumps([{"pose": a, "slot_antigo": t, "clip": c,
                     "quadro": i, "ressalva": r}
                    for _p, t, a, c, i, r in trocas],
                   ensure_ascii=False, indent=1), encoding="utf-8")
    print("versao 0.260.0/323")


if __name__ == "__main__":
    main()
