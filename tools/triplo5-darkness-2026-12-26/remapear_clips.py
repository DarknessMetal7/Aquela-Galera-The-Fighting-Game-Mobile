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
- fatorPoseZ20261226: k_* -> 520/440 = 1.1818f, subfuncao nova
  ligada na cadeia depois do ZB e antes do 1f final;
- preload POSES_PRELOAD_TRIPLO5 so no ramo guigo (Sombra
  copiando o Darkness usa def do estilo copiado e
  sombraProprio=false, entao le sprites/guigo/skin1/k_* -- sem
  duplicar na pasta sombra; prova no README/teste da leva);
- versao 0.259.0/code322 -> 0.260.0/code323 (bump da rodada
  inteira: USINA_2026_12_26 + TRIPLO5_DARKNESS_2026_12_26 +
  testes vermelhos obsoletos; local, sem subir).
Ressalvas: poses ativas (rekka1/garras/chute) entram em slot
sem hit= pela regra da leva; defender_impacto_alto rosto
escondido; rekka1_recupera garra enrolada quase punho;
agachar_descendo mao no chao; cargas cabelo no rosto; chute
medio nao e baixo.
Idempotente pelo marcador TRIPLO5_DARKNESS_2026_12_26.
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
 "tonto_balanco_frente": (["CLIP_TONTO_DARKNESS"], 0.3, ""),
 "tonto_balanco_tras": (["CLIP_TONTO_DARKNESS"], 0.7, ""),
 "andar_tras_passo_longo": (["CLIP_ANDAR_TRAS_DARKNESS"], 0.35, "mao perto do queixo enrolada"),
 "andar_tras_cruzado": (["CLIP_ANDAR_TRAS_DARKNESS"], 0.7, ""),
 "virar_meio_perfil": (["CLIP_VIRAR_DARKNESS"], 0.5, "costas parciais no meio do giro"),
 "virar_completa_garra": (["CLIP_VIRAR_DARKNESS"], 0.9, ""),
 "rolar_entrada_ombro": (["CLIP_ROLAMENTO_DARKNESS"], 0.2, ""),
 "rolar_meio_costas": (["CLIP_ROLAMENTO_DARKNESS"], 0.5, "bola de costas, sem rosto"),
 "rolar_saida_agachado": (["CLIP_ROLAMENTO_DARKNESS"], 0.85, ""),
 "ko_caindo_joelhos": (["CLIP_DERROTA_DARKNESS","CLIP_CAIR_DARKNESS"], 0.4, ""),
 "ko_deitado_lado": (["CLIP_DERROTA_DARKNESS","CLIP_CAIR_DARKNESS"], 0.8, ""),
 "derrota_sentado": (["CLIP_DERROTA_DARKNESS"], 0.6, ""),
 "entrada_passo_lento": (["CLIP_ENTRADA_DARKNESS"], 0.25, ""),
 "entrada_bracos_cruzados": (["CLIP_ENTRADA_DARKNESS"], 0.55, "assinatura bracos cruzados"),
 "entrada_garra_alta": (["CLIP_ENTRADA_DARKNESS"], 0.85, ""),
 "vitoria_bracos_abertos": (["CLIP_VITORIA_DARKNESS"], 0.35, ""),
 "vitoria_costas_casaco": (["CLIP_VITORIA_DARKNESS"], 0.65, "costas parciais"),
 "vitoria_ajoelhado_garra_chao": (["CLIP_VITORIA_DARKNESS"], 0.9, "cabelo cobre o rosto"),
 "rekka2_prep_alta": (["CLIP_GARRAS_REKKA2"], 0.25, "ativa sem hit"),
 "rekka2_meio_rasgo": (["CLIP_GARRAS_REKKA2"], 0.55, "ativa sem hit"),
 "rekka3_prep_giro": (["CLIP_GARRAS_REKKA3"], 0.3, "ativa sem hit"),
 "chute_baixo_prep": (["CLIP_GARRA_LARGO"], 0.2, "chute baixo de verdade; ativa sem hit"),
 "chute_baixo_extensao": (["CLIP_GARRA_LARGO"], 0.65, "extensao baixa; ativa sem hit"),
 "rekka3_recupera_baixa": (["CLIP_GARRAS_REKKA3"], 0.85, ""),
}


def main():
    kt = KT.read_text()
    if "TRIPLO5_DARKNESS_2026_12_26" in kt:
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
        alvo = f"z_{pose}"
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
    linhas = "\n".join(f'        "z_{p}" -> 1.1818f'
                       for p in sorted(poses))
    fun = ("\n    // 0.258.0 triplo3 Darkness 2026-12-26: "
           "canvas comum 520, pes na base\n"
           "    private fun fatorPoseZ20261226(pose: String): "
           "Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora_cadeia = ("        fatorPosePv3Pv20261226(pose) ?:\n"
                     "        1f")
    assert kt.count(ancora_cadeia) == 1
    kt = kt.replace(ancora_cadeia,
                    "        fatorPosePv3Pv20261226(pose) ?:\n"
                    "        fatorPoseZ20261226(pose) ?:\n"
                    "        1f", 1)
    ancora_fun = ("    private fun fatorPosePvVideo(pose: String): "
                  "Float? = when (pose) {")
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun + "\n" + ancora_fun, 1)

    # preload k_* so no ramo guigo
    lista = ", ".join(f'"z_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre,
                    "    // 0.283.0 poses triplo5 do Darkness "
                    "(so guigo; Sombra copiando le a pasta dele)\n"
                    f"    private val POSES_PRELOAD_TRIPLO5 = "
                    f"listOf({lista})\n\n" + ancora_pre, 1)
    ramo_guigo = ('                        POSES_PRELOAD_TRIPLO4 +\n'
                  '                        POSES_PRELOAD_HISTORIA\n')
    assert kt.count(ramo_guigo) == 1, kt.count(ramo_guigo)
    kt = kt.replace(ramo_guigo,
                    '                        POSES_PRELOAD_TRIPLO4 +\n'
                    '                        POSES_PRELOAD_TRIPLO5 +\n'
                    '                        POSES_PRELOAD_HISTORIA\n', 1)

    # versao (mantem o historico que segue na mesma linha)
    velho = 'private val VERSAO_JOGO = "0.282.0" /* HISTORIA_PV_2026_12_26:'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.283.0" '
            '/* TRIPLO5_DARKNESS_2026_12_26: 24 poses novas z_* '
            'do Darkness (folhas chroma verde da opcao D + '
            'contato triplo4, conferidas, sem aprovacao do '
            'Guigo ainda, nenhuma descartada) recortadas grade '
            '3x2 escala por folha canvas 520 pes na base, cada '
            'uma substituindo um slot blend w_b_* sem hit do '
            'clip semantico (tonto/andar-tras/virar/rolar/KO/'
            'entrada/vitoria/rekka2/rekka3/chute baixo) mantendo '
            'ticks/dx/dy/esc/rot/smear/ghost/hurt/hit, blend '
            '510->486/952; fatorPoseZ20261226 1.1818f, preload '
            'so no guigo (Sombra copiando le a pasta guigo, sem '
            'duplicar); Darkness 144->168 poses novas distintas; '
            'ressalvas andar-tras mao enrolada, virar/vitoria '
            'costas parciais, rolar meio sem rosto, vitoria '
            'ajoelhado cabelo no rosto, ativas sem hit; '
            'Jhonatan fora; local sem subir, nao pronto, nao '
            'igual ao video, falta CI/aparelho/Guigo */ '
            '// 0.282.0 /* HISTORIA_PV_2026_12_26:')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)

    g = GRADLE.read_text()
    assert "versionCode = 345" in g and 'versionName = "0.282.0"' in g
    g = g.replace("versionCode = 345", "versionCode = 346")
    g = g.replace('versionName = "0.282.0"', 'versionName = "0.283.0"')
    GRADLE.write_text(g)

    (Path(__file__).parent / "trocas-clips.json").write_text(
        json.dumps([{"pose": a, "slot_antigo": t, "clip": c,
                     "quadro": i, "ressalva": r}
                    for _p, t, a, c, i, r in trocas],
                   ensure_ascii=False, indent=1), encoding="utf-8")
    print("versao 0.283.0/346")


if __name__ == "__main__":
    main()
