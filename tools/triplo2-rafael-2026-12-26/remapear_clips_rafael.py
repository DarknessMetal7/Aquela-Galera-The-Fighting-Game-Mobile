"""Remapeia clips inserindo 24 poses rf2_* do Rafael (2026-12-26).
Cada pose substitui UM slot blend r2_b_* sem hit do clip
semantico (61 clips/918 slots, blend 510->486).
fatorPoseRf2Rafael20261226, preload so rafael, 0.269->0.270/333.
Idempotente TRIPLO2_RAFAEL_2026_12_26.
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
 "vitoria_cambaleio": (["CLIP_VITORIA_RAFAEL"], 0.6, ""),
 "esquiva_tombo": (["CLIP_ESQUIVA_RAFAEL"], 0.5, ""),
 "cair_sentado": (["CLIP_CAIR_RAFAEL"], 0.5, "cair sentado no ar"),
 "rolamento_meio": (["CLIP_ROLAMENTO_RAFAEL"], 0.5, "cabeca no chao no meio do giro"),
 "max_carga": (["CLIP_MAX_RAFAEL"], 0.45, ""),
 "entrada_tropeco": (["CLIP_ENTRADA_RAFAEL"], 0.35, ""),
 "taunt_riso": (["CLIP_TAUNT_RAFAEL"], 0.5, ""),
 "tonto_giro": (["CLIP_TONTO_RAFAEL"], 0.5, "olhos em espiral"),
 "derrota_joelhos": (["CLIP_DERROTA_RAFAEL"], 0.7, ""),
 "andar_tras_passada": (["CLIP_ANDAR_TRAS_RAFAEL"], 0.5, ""),
 "unico_chute_giro": (["CLIP_UNICO_RAFAEL"], 0.5, ""),
 "super_carga": (["CLIP_SUPER_RAFAEL"], 0.45, "aura rosada do despill"),
 "recuo_guarda": (["CLIP_RECUO_RAFAEL"], 0.5, ""),
 "frente_palma": (["CLIP_FRENTE_RAFAEL"], 0.5, "palma vizinha da forte"),
 "forte_palma": (["CLIP_FORTE_RAFAEL"], 0.5, "palma vizinha da frente"),
 "especial_giro": (["CLIP_ESPECIAL_RAFAEL"], 0.5, "arco grande"),
 "correr_tropeco": (["CLIP_CORRER_RAFAEL"], 0.5, ""),
 "rec_aerea_giro": (["CLIP_REC_AEREA_RAFAEL"], 0.5, ""),
 "levantar_apoio": (["CLIP_LEVANTAR_RAFAEL"], 0.6, ""),
 "empurrao_ombro": (["CLIP_EMPURRAO_CD_RAFAEL"], 0.5, "palmas fundidas"),
 "andar_passada": (["CLIP_ANDAR_RAFAEL"], 0.5, ""),
 "rasteira_varrida": (["CLIP_RASTEIRA_RAFAEL"], 0.5, ""),
 "pular_subida": (["CLIP_PULAR_RAFAEL"], 0.35, ""),
 "chute_recupera": (["CLIP_CHUTE_RAFAEL"], 0.8, "le extensao total"),
}

def main():
    kt = KT.read_text()
    if "TRIPLO2_RAFAEL_2026_12_26" in kt:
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
        alvo = f"rf2_{pose}"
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
                if not token.startswith("r2_b_"):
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
    linhas = "\n".join(f'        "rf2_{p}" -> 1.1818f'
                       for p in sorted(poses))
    fun = ("\n    // 0.270.0 triplo2 Rafael 2026-12-26: "
           "canvas comum 520, pes na base\n"
           "    private fun fatorPoseRf2Rafael20261226(pose: String): "
           "Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora_cadeia = ("        fatorPoseSo2Sombra20261226(pose) ?:\n"
                     "        1f")
    assert kt.count(ancora_cadeia) == 1
    kt = kt.replace(ancora_cadeia,
                    "        fatorPoseSo2Sombra20261226(pose) ?:\n"
                    "        fatorPoseRf2Rafael20261226(pose) ?:\n"
                    "        1f", 1)
    ancora_fun = ("    private fun fatorPosePvVideo(pose: String): "
                  "Float? = when (pose) {")
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun + "\n" + ancora_fun, 1)

    lista = ", ".join(f'"rf2_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO2_SOMBRA = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre,
                    "    // 0.270.0 poses triplo2 do Rafael "
                    "(so rafael; Sombra copiando le a pasta rafael)\n"
                    "    private val POSES_PRELOAD_TRIPLO2_RAFAEL = "
                    f"listOf({lista})\n\n" + ancora_pre, 1)
    ramo = ('                        POSES_PRELOAD_TRIPLO2_SOMBRA\n'
            '                    else -> POSES_PRELOAD +\n')
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo,
                    '                        POSES_PRELOAD_TRIPLO2_SOMBRA\n'
                    '                    "rafael" -> POSES_PRELOAD +\n'
                    '                        (POSES_PRELOAD_NOVOS[def.pasta]\n'
                    '                            ?: emptyList()) + POSES_PRELOAD_VAR_GENERICO + POSES_PRELOAD_TRIPLO +\n'
                    '                        POSES_PRELOAD_TRIPLO2_RAFAEL\n'
                    '                    else -> POSES_PRELOAD +\n', 1)

    velho = 'private val VERSAO_JOGO = "0.269.0" /* TRIPLO2_SOMBRA_2026_12_26'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.270.0" '
            '/* TRIPLO2_RAFAEL_2026_12_26: 24 poses novas rf2_* do '
            'Rafael Magrao (folhas chroma magenta 3x2 geradas da '
            'direcao aprovada 2026-12-24 + contato video/triplo, '
            'conferidas, sem aprovacao do Guigo ainda, nenhuma '
            'folha descartada, magro cabelo curto cacheado topo '
            'descolorido acinzentado bigode fino faixa vertical '
            'queixo piercing nariz regata preta faixa vermelha '
            'cargo preta tenis vermelho-preto, bebado Chin '
            'cambaleando) recortadas, escala pela referencia em '
            'pe da folha canvas 520 pes na base, cada uma '
            'substituindo um slot blend r2_b_* sem hit do clip '
            'semantico dos maiores buracos mantendo ticks/dx/dy/'
            'esc/rot/smear/ghost/hurt/hit (blend 510->486/918, '
            'Rafael 72 poses novas distintas, 346->370 sprites); '
            'fatorPoseRf2Rafael20261226 1.1818f, preload so no '
            'rafael (Sombra copiando le a pasta rafael, sem '
            'duplicar); ressalvas frente/forte palmas vizinhas, '
            'especial arco grande, empurrao palmas fundidas, '
            'chute recupera le extensao, rolamento cabeca no '
            'chao, super aura rosada; tamanho do lutador Mobile '
            'nao mexido; Jhonatan fora; local sem subir, nao '
            'pronto, nao igual ao video, falta CI/aparelho/'
            'Guigo */ '
            '// 0.269.0 /* TRIPLO2_SOMBRA_2026_12_26')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)

    g = GRADLE.read_text()
    assert "versionCode = 332" in g and 'versionName = "0.269.0"' in g
    g = g.replace("versionCode = 332", "versionCode = 333")
    g = g.replace('versionName = "0.269.0"', 'versionName = "0.270.0"')
    GRADLE.write_text(g)

    (Path(__file__).parent / "trocas-clips.json").write_text(
        json.dumps([{"pose": a, "slot_antigo": t, "clip": c,
                     "quadro": i, "ressalva": r}
                    for _p, t, a, c, i, r in trocas],
                   ensure_ascii=False, indent=1), encoding="utf-8")
    print("versao 0.270.0/333")


if __name__ == "__main__":
    main()
