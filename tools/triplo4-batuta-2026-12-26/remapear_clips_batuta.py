#!/usr/bin/env python3
"""Remapeia clips inserindo as 24 poses q_* do Batuta (2026-12-26).

Molde: tools/triplo3-batuta-2026-12-26/remapear_clips_batuta.py.
Cada pose nova substitui UM slot blend v_b_* (sem hit=) do clip
semantico dela, mantendo ticks/dx/dy/esc/rot/smear/ghost/hurt/hit:
frame data, caixas, dano, save/replay/PvP intactos. Blend nos
clips do Batuta 493 -> 469 de 904. Tambem:
- fatorPoseQB20261226: 24 entradas novas 1.1818f, subfuncao nova
  ligada na cadeia depois do fatorPoseK20261226 e antes do 1f;
- preload POSES_PRELOAD_TRIPLO4_BATUTA so no ramo rodolpho (Sombra
  copiando o Batuta usa def=LUTADORES[estilo] em criarLutador e
  sombraProprio=false/defSprite=l.def no desenho, entao le
  sprites/rodolpho/skin1/q_* -- sem duplicar na pasta sombra);
- versao 0.260.0/code323 -> 0.261.0/code324 (local, sem subir).
Ressalvas: poses ativas (super/chute/empurrao/rasteira/soco aereo/
punho especial) em slot sem hit= pela regra da leva; taunt palma
no peito vizinha da vitoria punho no peito; rec aerea vizinha do
apanhar aereo; empurrao palmas fundidas; chute aereo le joelhada.
Idempotente pelo marcador TRIPLO4_BATUTA_2026_12_26.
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
 "vitoria_punho_peito": (["CLIP_VITORIA_BATUTA"], 0.5, ""),
 "esquiva_desvio_tronco": (["CLIP_ESQUIVA_BATUTA"], 0.5, ""),
 "cair_impacto_chao": (["CLIP_CAIR_BATUTA"], 0.7, ""),
 "tonto_joelhos_bambos": (["CLIP_TONTO_BATUTA"], 0.5, ""),
 "andartras_guarda_alta_ponta_pe": (["CLIP_ANDAR_TRAS_BATUTA"],
     0.5, "aereo na ponta do pe na folha"),
 "taunt_batendo_peito": (["CLIP_TAUNT_BATUTA"], 0.5,
     "palma no peito, vizinha da vitoria punho no peito"),
 "entrada_apontando": (["CLIP_ENTRADA_BATUTA"], 0.5,
     "braco que aponta sem tatuagem"),
 "rolamento_ombro_chao": (["CLIP_ROLAMENTO_BATUTA"], 0.5, ""),
 "super_disparo_punho": (["CLIP_MAX_BATUTA"], 0.55,
     "pose ativa em slot sem hit=; barba curta de perfil"),
 "chute_pesado_prep_joelho_alto": (["CLIP_BATUTA_CHUTE_PESADO"],
     0.3, "pose ativa em slot sem hit="),
 "levantar_giro_guarda": (["CLIP_LEVANTAR_BATUTA"], 0.65, ""),
 "rec_aerea_giro": (["CLIP_REC_AEREA_BATUTA"], 0.5,
     "arqueada, vizinha do apanhar aereo"),
 "empurrao_palmas": (["CLIP_BATUTA_EMPURRAO_CD"], 0.55,
     "pose ativa em slot sem hit=; palmas fundidas numa so"),
 "chute_aereo_mergulho": (["CLIP_BATUTA_CHUTE_AEREO"], 0.55,
     "pose ativa em slot sem hit=; le joelhada descendente"),
 "recuo_guarda_deslizando": (["CLIP_BATUTA_RECUO_GUARDA"], 0.5,
     "direcao do deslize so le no jogo"),
 "derrota_rolando_lado": (["CLIP_DERROTA_BATUTA"], 0.8, ""),
 "rasteira_varrida_giro": (["CLIP_BATUTA_RASTEIRA"], 0.55,
     "pose ativa em slot sem hit="),
 "andar_contato_calcanhar_frente": (["CLIP_ANDAR_BATUTA"], 0.4,
     "calcanhar pouco marcado na folha"),
 "apanhar_aereo_arqueado": (["CLIP_APANHAR_AEREO_BATUTA"], 0.5, ""),
 "soco_aereo_subindo": (["CLIP_BATUTA_SOCO_AEREO"], 0.35,
     "pose ativa em slot sem hit=; braco tatuado embaixo"),
 "punho_especial_carga_baixa": (["CLIP_BATUTA_PUNHO_ESPECIAL"],
     0.3, "pose ativa em slot sem hit="),
 "agachar_guarda_baixa": (["CLIP_AGACHAR_BATUTA"], 0.7, ""),
 "bloquear_guarda_fechada": (["CLIP_BLOQUEAR_BATUTA"], 0.5,
     "rosto escondido atras dos antebracos"),
 "bloquear_agachado_fechado": (
     ["CLIP_BLOQUEAR_AGACHADO_BATUTA"], 0.5,
     "rosto escondido atras dos antebracos"),
}


def main():
    kt = KT.read_text()
    if "TRIPLO4_BATUTA_2026_12_26" in kt:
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
        alvo = f"q_{pose}"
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

    poses = [i["pose"] for i in MAN["poses"]]
    linhas = "\n".join(f'        "q_{p}" -> 1.1818f'
                       for p in sorted(poses))
    fun = ("\n    // 0.261.0 triplo4 Batuta 2026-12-26: "
           "canvas comum 520, pes na base\n"
           "    private fun fatorPoseQB20261226(pose: String): "
           "Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora_cadeia = ("        fatorPoseK20261226(pose) ?:\n"
                     "        1f")
    assert kt.count(ancora_cadeia) == 1
    kt = kt.replace(ancora_cadeia,
                    "        fatorPoseK20261226(pose) ?:\n"
                    "        fatorPoseQB20261226(pose) ?:\n"
                    "        1f", 1)
    ancora_fun = ("    private fun fatorPosePvVideo(pose: String): "
                  "Float? = when (pose) {")
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun + "\n" + ancora_fun, 1)

    lista = ", ".join(f'"q_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO3_BATUTA = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre,
                    "    // 0.261.0 poses triplo4 do Batuta "
                    "(so rodolpho; Sombra copiando le a pasta dele)\n"
                    "    private val POSES_PRELOAD_TRIPLO4_BATUTA = "
                    f"listOf({lista})\n\n" + ancora_pre, 1)
    ramo = ('"rodolpho" -> POSES_PRELOAD +\n'
            '                        POSES_PRELOAD_BATUTA + '
            'POSES_PRELOAD_VAR_BATUTA +\n'
            '                        POSES_PRELOAD_VAR_GENERICO'
            ' + POSES_PRELOAD_TRIPLO +\n'
            '                        POSES_PRELOAD_TRIPLO2_BATUTA +\n'
            '                        POSES_PRELOAD_TRIPLO3_BATUTA\n')
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo,
                    ramo[:-1] + " +\n"
                    "                        "
                    "POSES_PRELOAD_TRIPLO4_BATUTA\n", 1)

    velho = 'private val VERSAO_JOGO = "0.260.0" /* TRIPLO4_DARKNESS_2026_12_26'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.261.0" '
            '/* TRIPLO4_BATUTA_2026_12_26: 24 poses novas q_* do '
            'Batuta (folhas geradas da folha D aprovada + contato '
            'triplo3, conferidas, sem aprovacao do Guigo ainda, '
            'nenhuma folha descartada) recortadas chroma verde, '
            'escala pela referencia em pe da folha canvas 520 pes '
            'na base, cada uma substituindo um slot blend v_b_* '
            'sem hit do clip semantico mantendo ticks/dx/dy/esc/'
            'rot/smear/ghost/hurt/hit (blend 493->469/904, Batuta '
            '120 poses novas distintas); fatorPoseQB20261226 '
            '1.1818f, preload so no rodolpho (Sombra copiando o '
            'Batuta le a pasta rodolpho, sem duplicar); ressalvas '
            'taunt palma no peito vizinha da vitoria, rec aerea '
            'vizinha do apanhar aereo, empurrao palmas fundidas, '
            'chute aereo le joelhada, bloquear rosto escondido, '
            'poses ativas em slot sem hit; Jhonatan fora; local '
            'sem subir, nao pronto, nao igual ao video, falta CI/'
            'aparelho/Guigo */ // 0.260.0 /* TRIPLO4_DARKNESS_2026_12_26')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)

    g = GRADLE.read_text()
    assert "versionCode = 323" in g and 'versionName = "0.260.0"' in g
    g = g.replace("versionCode = 323", "versionCode = 324")
    g = g.replace('versionName = "0.260.0"', 'versionName = "0.261.0"')
    GRADLE.write_text(g)

    (Path(__file__).parent / "trocas-clips.json").write_text(
        json.dumps([{"pose": a, "slot_antigo": t, "clip": c,
                     "quadro": i, "ressalva": r}
                    for _p, t, a, c, i, r in trocas],
                   ensure_ascii=False, indent=1), encoding="utf-8")
    print("versao 0.261.0/324")


if __name__ == "__main__":
    main()
