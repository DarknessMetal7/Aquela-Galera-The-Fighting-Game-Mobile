#!/usr/bin/env python3
"""Remapeia clips inserindo as 24 poses z_* do Batuta (2026-12-26).

Molde: tools/triplo2-batuta-2026-12-26/remapear_clips_batuta.py.
Cada pose nova substitui UM slot blend v_b_* (sem hit=) do clip
semantico dela, mantendo ticks/dx/dy/esc/rot/smear/ghost/hurt/hit:
frame data, caixas, dano, save/replay/PvP intactos. Tambem:
- fatorPoseZB20261226: 24 entradas novas 1.1818f, subfuncao nova
  ligada na cadeia depois do fatorPoseY20261226 e antes do 1f;
- preload POSES_PRELOAD_TRIPLO3_BATUTA so no ramo rodolpho (Sombra
  copiando o Batuta usa def=LUTADORES[estilo] em criarLutador e
  sombraProprio=false/defSprite=l.def no desenho, entao le
  sprites/rodolpho/skin1/z_* -- sem duplicar na pasta sombra);
- versao 0.258.0/code321 -> 0.259.0/code322 (local, sem subir;
  HUD video da rodada anterior preservado, nao revertido).
Idempotente pelo marcador TRIPLO3_BATUTA_2026_12_26.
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
 "idle_exalando_guarda_aberta": (["CLIP_IDLE_BATUTA"], 0.35, ""),
 "idle_peso_trocado": (["CLIP_IDLE_BATUTA"], 0.7, ""),
 "dash_frente_freada": (["CLIP_FREDA_BATUTA"], 0.6,
                        "folha le avanco/lunge, nao freada pura"),
 "backdash_pouso": (["CLIP_DASH_TRAS_BATUTA"], 0.8,
                    "folha le agachamento em guarda; direcao "
                    "so no jogo"),
 "agachar_descendo": (["CLIP_DESCER_BATUTA"], 0.6, ""),
 "agachar_subindo": (["CLIP_SUBIR_BATUTA"], 0.4, ""),
 "defender_impacto_forte": (["CLIP_IMPACTO_GUARDA_BATUTA"], 0.5, ""),
 "defender_agachado_impacto": (
     ["CLIP_IMPACTO_GUARDA_AGACHADO_BATUTA"], 0.5, ""),
 "pular_subida_joelhos": (["CLIP_PULAR_BATUTA"], 0.3, ""),
 "pular_queda": (["CLIP_PULAR_BATUTA"], 0.7, ""),
 "pouso_joelho_mao_chao": (["CLIP_POUSO_AGACHADO_BATUTA"], 0.5,
                           "joelho com pele exposta na folha"),
 "apanhar_rosto_virando": (["CLIP_APANHAR_BATUTA"], 0.35, ""),
 "apanhar_corpo_dobrando": (["CLIP_APANHAR_BATUTA"], 0.65, ""),
 "cair_girando": (["CLIP_CAIR_BATUTA"], 0.45, ""),
 "levantar_apoiando_mao": (["CLIP_LEVANTAR_BATUTA"], 0.4,
                           "vizinha do rolamento_fim x_*; tronco "
                           "mais baixo, mao a frente"),
 "soco_aereo_descendente": (["CLIP_BATUTA_SOCO_AEREO"], 0.5,
                            "pose ativa em slot sem hit= "
                            "(regra da leva)"),
 "soco_pesado_carga": (["CLIP_BATUTA_SOCO_PESADO"], 0.2,
                       "punho armado sem tatuagem visivel"),
 "chute_baixo_recolhendo": (["CLIP_BATUTA_RASTEIRA"], 0.85,
                            "perna recolhida le quase passo; "
                            "pose mais fraca da leva"),
 "chute_aereo_joelho": (["CLIP_BATUTA_CHUTE_AEREO"], 0.5,
                        "pose ativa em slot sem hit= "
                        "(regra da leva)"),
 "ombrada_impacto_avancado": (["CLIP_BATUTA_OMBRADA"], 0.55,
                              "pose ativa em slot sem hit= "
                              "(regra da leva)"),
 "super_carga_profunda": (["CLIP_MAX_BATUTA"], 0.25, ""),
 "super_recuperacao": (["CLIP_MAX_BATUTA"], 0.85, ""),
 "taunt_chamando": (["CLIP_TAUNT_BATUTA"], 0.5,
                    "dedos aproximados na folha"),
 "ko_sentado_encostado": (["CLIP_DERROTA_BATUTA"], 0.9,
                          "um braco atras do corpo na folha"),
}


def main():
    kt = KT.read_text()
    if "TRIPLO3_BATUTA_2026_12_26" in kt:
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
                if not token.startswith("v_b_"):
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

    # fatorPose z_* Batuta (24 novas, sem colisao de token)
    poses = [i["pose"] for i in MAN["poses"]]
    novas = sorted(poses)
    assert len(novas) == 24
    linhas = "\n".join(f'        "z_{p}" -> 1.1818f' for p in novas)
    fun = ("\n    // 0.259.0 triplo3 Batuta 2026-12-26: "
           "canvas comum 520, pes na base\n"
           "    private fun fatorPoseZB20261226(pose: String): "
           "Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora_cadeia = ("        fatorPoseY20261226(pose) ?:\n"
                     "        1f")
    assert kt.count(ancora_cadeia) == 1
    kt = kt.replace(ancora_cadeia,
                    "        fatorPoseY20261226(pose) ?:\n"
                    "        fatorPoseZB20261226(pose) ?:\n"
                    "        1f", 1)
    ancora_fun = ("    private fun fatorPosePvVideo(pose: String): "
                  "Float? = when (pose) {")
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun + "\n" + ancora_fun, 1)

    # preload z_* so no ramo rodolpho
    lista = ", ".join(f'"z_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO2_BATUTA = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre,
                    "    // 0.259.0 poses triplo3 do Batuta "
                    "(so rodolpho; Sombra copiando le a pasta dele)\n"
                    f"    private val POSES_PRELOAD_TRIPLO3_BATUTA = "
                    f"listOf({lista})\n\n" + ancora_pre, 1)
    ramo = ('"rodolpho" -> POSES_PRELOAD +\n'
            '                        POSES_PRELOAD_BATUTA + '
            'POSES_PRELOAD_VAR_BATUTA +\n'
            '                        POSES_PRELOAD_VAR_GENERICO'
            ' + POSES_PRELOAD_TRIPLO +\n'
            '                        POSES_PRELOAD_TRIPLO2_BATUTA\n')
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo,
                    ramo[:-1] + " +\n"
                    "                        "
                    "POSES_PRELOAD_TRIPLO3_BATUTA\n", 1)

    # versao (mantem o historico que segue na mesma linha;
    # HUD video da rodada anterior preservado)
    velho = 'private val VERSAO_JOGO = "0.258.0" /* TRIPLO3_DARKNESS_2026_12_26:'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.259.0" '
            '/* TRIPLO3_BATUTA_2026_12_26: 24 poses novas z_* do '
            'Batuta (folhas geradas da folha D aprovada, '
            'conferidas, sem aprovacao do Guigo ainda) recortadas '
            'chroma verde, escala pela referencia em pe da folha '
            'canvas 520 pes na base, cada uma substituindo um slot '
            'blend v_b_* sem hit do clip semantico mantendo ticks/'
            'dx/dy/esc/rot/smear/ghost/hurt/hit (blend 517->493/'
            '904); fatorPoseZB20261226 1.1818f, preload so no '
            'rodolpho (Sombra copiando o Batuta le a pasta '
            'rodolpho, sem duplicar); HUD video 2026-12-26 '
            'preservado (vida menta 8 segmentos, retrato roxo, '
            'energia ciano, botoes escada, combo grande, '
            'guindaste recuado); ressalvas dash freada le avanco, '
            'chute baixo recolhendo quase passo, soco pesado '
            'carga sem tatuagem no punho; Jhonatan fora; local '
            'sem subir, nao pronto, nao igual ao video, falta CI/'
            'aparelho/Guigo */ // 0.258.0 /* TRIPLO3_DARKNESS_2026_12_26:')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)

    g = GRADLE.read_text()
    assert "versionCode = 321" in g and 'versionName = "0.258.0"' in g
    g = g.replace("versionCode = 321", "versionCode = 322")
    g = g.replace('versionName = "0.258.0"', 'versionName = "0.259.0"')
    GRADLE.write_text(g)

    (Path(__file__).parent / "trocas-clips.json").write_text(
        json.dumps([{"pose": a, "slot_antigo": t, "clip": c,
                     "quadro": i, "ressalva": r}
                    for _p, t, a, c, i, r in trocas],
                   ensure_ascii=False, indent=1), encoding="utf-8")
    print("versao 0.259.0/322")


if __name__ == "__main__":
    main()
