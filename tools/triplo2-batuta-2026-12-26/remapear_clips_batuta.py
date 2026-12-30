#!/usr/bin/env python3
"""Remapeia clips inserindo as 24 poses x_* do Batuta (2026-12-26).

Molde: tools/triplo2-2026-12-26/remapear_clips.py (leva Darkness).
Cada pose nova substitui UM slot blend v_b_* (sem hit=) do clip
semantico dela, mantendo ticks/dx/dy/esc/rot/smear/ghost/hurt/hit:
frame data, caixas, dano, save/replay/PvP intactos. Tambem:
- fatorPoseXB20261226: 23 entradas novas 1.1818f (x_virar_meio ja
  esta em fatorPoseX20261226 do Darkness com o mesmo valor; token
  igual, pasta diferente por lutador), subfuncao nova ligada na
  cadeia depois do fatorPoseX20261226 e antes do 1f final;
- preload POSES_PRELOAD_TRIPLO2_BATUTA so no ramo rodolpho (Sombra
  copiando o Batuta usa def=LUTADORES[estilo] em criarLutador e
  sombraProprio=false/defSprite=l.def no desenho, entao le
  sprites/rodolpho/skin1/x_* -- sem duplicar na pasta sombra);
- versao 0.256.0/code319 -> 0.257.0/code320 (local, sem subir).
Idempotente pelo marcador TRIPLO2_BATUTA_2026_12_26.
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
 "andartras_passagem": (["CLIP_ANDAR_TRAS_BATUTA"], 0.4, ""),
 "andartras_calcanhar": (["CLIP_ANDAR_TRAS_BATUTA"], 0.65, ""),
 "tonto_esquerda": (["CLIP_TONTO_BATUTA"], 0.3, ""),
 "tonto_direita": (["CLIP_TONTO_BATUTA"], 0.55, ""),
 "tonto_cabeca_baixa": (["CLIP_TONTO_BATUTA"], 0.8, ""),
 "soco_baixo_ativo": (["CLIP_BATUTA_SOCO_BAIXO"], 0.5,
                      "pose ativa em slot sem hit= (regra da leva)"),
 "agarrao_fechando": (["CLIP_BATUTA_AGARRAO_FORTE"], 0.5, ""),
 "empurrao_ombro": (["CLIP_BATUTA_EMPURRAO_CD"], 0.5,
                    "folha le ombro/cotovelo, nao ombrada pura"),
 "onda_carga": (["CLIP_BATUTA_ONDA_GIGANTE"], 0.3,
                "esfera pequena entre palmas mantida"),
 "onda_disparo": (["CLIP_BATUTA_ONDA_GIGANTE"], 0.6,
                  "brilho minimo nas maos mantido"),
 "sismico_carga": (["CLIP_BATUTA_PUNHO_SISMICO"], 0.3, ""),
 "chute_pesado_meio": (["CLIP_BATUTA_CHUTE_PESADO"], 0.5,
                       "folha quase em extensao total, nao meio "
                       "dobrado"),
 "virar_meio": (["CLIP_VIRAR_BATUTA"], 0.4, ""),
 "virar_costas": (["CLIP_VIRAR_BATUTA"], 0.65, ""),
 "derrota_chao": (["CLIP_DERROTA_BATUTA"], 0.85, ""),
 "derrota_joelhos": (["CLIP_DERROTA_BATUTA"], 0.55, ""),
 "entrada_chegada": (["CLIP_ENTRADA_BATUTA"], 0.6, ""),
 "vitoria_final": (["CLIP_VITORIA_BATUTA"], 0.8,
                   "braco erguido sem tatuagem visivel na folha; "
                   "canvas 520 capeou a altura"),
 "correr_passagem": (["CLIP_CORRER_BATUTA"], 0.4, ""),
 "correr_contato": (["CLIP_CORRER_BATUTA"], 0.65, ""),
 "esquiva_mergulho": (["CLIP_ESQUIVA_BATUTA"], 0.5, ""),
 "rolamento_inicio": (["CLIP_ROLAMENTO_BATUTA"], 0.25, ""),
 "rolamento_fim": (["CLIP_ROLAMENTO_BATUTA"], 0.8, ""),
 "recuo_guarda_passo": (["CLIP_BATUTA_RECUO_GUARDA"], 0.5, ""),
}


def main():
    kt = KT.read_text()
    if "TRIPLO2_BATUTA_2026_12_26" in kt:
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

    # fatorPose x_* Batuta (23 novas; x_virar_meio ja no X)
    poses = [i["pose"] for i in MAN["poses"]]
    novas = [p for p in sorted(poses) if p != "virar_meio"]
    assert len(novas) == 23
    linhas = "\n".join(f'        "x_{p}" -> 1.1818f' for p in novas)
    fun = ("\n    // 0.257.0 triplo2 Batuta 2026-12-26: "
           "canvas comum 520, pes na base (x_virar_meio ja no X)\n"
           "    private fun fatorPoseXB20261226(pose: String): "
           "Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora_cadeia = ("        fatorPoseX20261226(pose) ?:\n"
                     "        1f")
    assert kt.count(ancora_cadeia) == 1
    kt = kt.replace(ancora_cadeia,
                    "        fatorPoseX20261226(pose) ?:\n"
                    "        fatorPoseXB20261226(pose) ?:\n"
                    "        1f", 1)
    ancora_fun = ("    private fun fatorPosePvVideo(pose: String): "
                  "Float? = when (pose) {")
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun + "\n" + ancora_fun, 1)

    # preload x_* so no ramo rodolpho
    lista = ", ".join(f'"x_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO2 = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre,
                    "    // 0.257.0 poses triplo2 do Batuta "
                    "(so rodolpho; Sombra copiando le a pasta dele)\n"
                    f"    private val POSES_PRELOAD_TRIPLO2_BATUTA = "
                    f"listOf({lista})\n\n" + ancora_pre, 1)
    ramo = ('"rodolpho" -> POSES_PRELOAD +\n'
            '                        POSES_PRELOAD_BATUTA + '
            'POSES_PRELOAD_VAR_BATUTA +\n'
            '                        POSES_PRELOAD_VAR_GENERICO'
            ' + POSES_PRELOAD_TRIPLO\n')
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo,
                    ramo[:-1] + " +\n"
                    "                        "
                    "POSES_PRELOAD_TRIPLO2_BATUTA\n", 1)

    # versao (mantem o historico que segue na mesma linha)
    velho = 'private val VERSAO_JOGO = "0.256.0" /* TRIPLO2_DARKNESS_2026_12_26:'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.257.0" '
            '/* TRIPLO2_BATUTA_2026_12_26: 24 poses novas x_* do '
            'Batuta (folhas geradas da folha D aprovada, '
            'conferidas, sem aprovacao do Guigo ainda) recortadas '
            'chroma verde, escala pela referencia em pe da folha '
            'canvas 520 pes na base, cada uma substituindo um slot '
            'blend v_b_* sem hit do clip semantico mantendo ticks/'
            'dx/dy/esc/rot/smear/ghost/hurt/hit; fatorPoseXB20261226 '
            '1.1818f (x_virar_meio ja no X), preload so no rodolpho '
            '(Sombra copiando o Batuta le a pasta rodolpho, sem '
            'duplicar); ressalvas empurrao ombro/cotovelo, chute '
            'quase extensao, vitoria sem tatuagem no braco erguido, '
            'esfera/brilho da onda mantidos; Jhonatan fora; local '
            'sem subir, nao pronto, nao igual ao video, falta CI/'
            'aparelho/Guigo */ // 0.256.0 /* TRIPLO2_DARKNESS_2026_12_26:')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)

    g = GRADLE.read_text()
    assert "versionCode = 319" in g and 'versionName = "0.256.0"' in g
    g = g.replace("versionCode = 319", "versionCode = 320")
    g = g.replace('versionName = "0.256.0"', 'versionName = "0.257.0"')
    GRADLE.write_text(g)

    (Path(__file__).parent / "trocas-clips.json").write_text(
        json.dumps([{"pose": a, "slot_antigo": t, "clip": c,
                     "quadro": i, "ressalva": r}
                    for _p, t, a, c, i, r in trocas],
                   ensure_ascii=False, indent=1), encoding="utf-8")
    print("versao 0.257.0/320")


if __name__ == "__main__":
    main()
