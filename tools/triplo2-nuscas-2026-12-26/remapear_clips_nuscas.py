"""Remapeia clips inserindo as 24 poses n2_* do Nuscas (2026-12-26).

Molde: tools/triplo4-batuta-2026-12-26/remapear_clips_batuta.py.
Cada pose nova substitui UM slot blend u_b_* (sem hit=) do clip
semantico dela (maiores buracos auditados: esquiva 20, tonto 19,
cair 19, rolamento 18, andar tras 18 sem pose nova, taunt 17,
MAX 17, vitoria 16, levantar 14, derrota/entrada/rasteira/
empurrao/chute aereo 13, giro avancando/rec aerea/soco aereo 12,
correr 11, soco baixo 11, chute rodado/andar/apanhar aereo/soco
giratorio/bloquear agachado 10), mantendo ticks/dx/dy/esc/rot/
smear/ghost/hurt/hit: frame data, caixas, dano, save/replay/PvP
intactos. Blend nos clips do Nuscas 542 -> 518 de 918. Tambem:
- fatorPoseN2Nuscas20261226: 24 entradas novas 1.1818f, subfuncao
  nova ligada na cadeia depois do fatorPoseQB20261226 e antes 1f;
- preload POSES_PRELOAD_TRIPLO2_NUSCAS so no ramo nuscas (Sombra
  copiando o Nuscas usa def=LUTADORES[estilo] em criarLutador e
  sombraProprio=false/defSprite=l.def no desenho, entao le
  sprites/nuscas/skin1/n2_* -- sem duplicar na pasta sombra);
- card do Nuscas de frente (card_frente.png 900x1200, molde dos
  outros cards, rosto de frente fiel a folha D; veredito do Guigo
  pendente) aplicado do webp gerado conferido;
- versao 0.262.0/code325 -> 0.263.0/code326 (local, sem subir).
Ressalvas: poses ativas em slot sem hit= pela regra da leva;
esquiva le guarda agachada; taunt mao le apontando; empurrao
palmas fundidas; chute aereo joelho dobrado; correr aereo; soco
giratorio extensao total; bloquear rosto escondido.
Idempotente pelo marcador TRIPLO2_NUSCAS_2026_12_26.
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
 "esquiva_desvio_lateral": (["CLIP_ESQUIVA_NUSCAS"], 0.5,
     "le guarda agachada, desvio lateral fraco"),
 "tonto_cabeca_girando": (["CLIP_TONTO_NUSCAS"], 0.5, ""),
 "cair_girando_costas": (["CLIP_CAIR_NUSCAS"], 0.5, ""),
 "rolamento_saida_guarda": (["CLIP_ROLAMENTO_NUSCAS"], 0.8, ""),
 "andartras_guarda_alta": (["CLIP_ANDAR_TRAS_NUSCAS"], 0.5,
     "direcao do passo so le no jogo"),
 "taunt_chamando_mao": (["CLIP_TAUNT_NUSCAS"], 0.5,
     "mao chamando le apontando"),
 "super_giro_total_meio": (["CLIP_MAX_NUSCAS"], 0.55,
     "pose ativa em slot sem hit="),
 "vitoria_folha_alta": (["CLIP_VITORIA_NUSCAS"], 0.6, ""),
 "levantar_giro_guarda": (["CLIP_LEVANTAR_NUSCAS"], 0.65, ""),
 "derrota_joelhos_caindo": (["CLIP_DERROTA_NUSCAS"], 0.7, ""),
 "entrada_passo_folhas": (["CLIP_ENTRADA_NUSCAS"], 0.5, ""),
 "rasteira_giro_baixo": (["CLIP_NUSCAS_RASTEIRA"], 0.55,
     "pose ativa em slot sem hit=; perna estendida alta"),
 "empurrao_palmas_folhas": (["CLIP_NUSCAS_EMPURRAO_CD"], 0.55,
     "pose ativa em slot sem hit=; palmas fundidas numa so"),
 "chute_aereo_mergulho": (["CLIP_NUSCAS_CHUTE_AEREO"], 0.55,
     "pose ativa em slot sem hit=; joelho dobrado"),
 "giro_avancando_meio": (["CLIP_NUSCAS_GIRO_AVANCANDO"], 0.5,
     "pose ativa em slot sem hit=; costas parciais do giro"),
 "rec_aerea_virando": (["CLIP_REC_AEREA_NUSCAS"], 0.5, ""),
 "soco_aereo_descendente": (["CLIP_NUSCAS_SOCO_AEREO"], 0.55,
     "pose ativa em slot sem hit="),
 "correr_impulso_baixo": (["CLIP_CORRER_NUSCAS"], 0.5,
     "aereo, dois pes fora do chao"),
 "soco_baixo_prep": (["CLIP_NUSCAS_SOCO_BAIXO"], 0.3,
     "pose ativa em slot sem hit="),
 "chute_rodado_prep_joelho": (["CLIP_NUSCAS_CHUTE_RODADO"], 0.3,
     "pose ativa em slot sem hit="),
 "andar_contato_frente": (["CLIP_ANDAR_NUSCAS"], 0.4, ""),
 "apanhar_aereo_arqueado": (["CLIP_APANHAR_AEREO_NUSCAS"], 0.5, ""),
 "soco_giratorio_meio": (["CLIP_NUSCAS_SOCO_GIRATORIO"], 0.5,
     "pose ativa em slot sem hit=; extensao total"),
 "bloquear_agachado_fechado": (
     ["CLIP_BLOQUEAR_AGACHADO_NUSCAS"], 0.5,
     "rosto escondido atras dos antebracos"),
}


def main():
    kt = KT.read_text()
    if "TRIPLO2_NUSCAS_2026_12_26" in kt:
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
        alvo = f"n2_{pose}"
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
                if not token.startswith("u_b_"):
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
    linhas = "\n".join(f'        "n2_{p}" -> 1.1818f'
                       for p in sorted(poses))
    fun = ("\n    // 0.263.0 triplo2 Nuscas 2026-12-26: "
           "canvas comum 520, pes na base\n"
           "    private fun fatorPoseN2Nuscas20261226(pose: String): "
           "Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora_cadeia = ("        fatorPoseQB20261226(pose) ?:\n"
                     "        1f")
    assert kt.count(ancora_cadeia) == 1
    kt = kt.replace(ancora_cadeia,
                    "        fatorPoseQB20261226(pose) ?:\n"
                    "        fatorPoseN2Nuscas20261226(pose) ?:\n"
                    "        1f", 1)
    ancora_fun = ("    private fun fatorPosePvVideo(pose: String): "
                  "Float? = when (pose) {")
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun + "\n" + ancora_fun, 1)

    lista = ", ".join(f'"n2_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO4_BATUTA = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre,
                    "    // 0.263.0 poses triplo2 do Nuscas "
                    "(so nuscas; Sombra copiando le a pasta dele)\n"
                    "    private val POSES_PRELOAD_TRIPLO2_NUSCAS = "
                    f"listOf({lista})\n\n" + ancora_pre, 1)
    ramo = ('"nuscas" -> POSES_PRELOAD +\n'
            '                        POSES_PRELOAD_NUSCAS + '
            'POSES_PRELOAD_VAR_NUSCAS +\n'
            '                        POSES_PRELOAD_VAR_GENERICO'
            ' + POSES_PRELOAD_TRIPLO\n')
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo,
                    ramo[:-1] + " +\n"
                    "                        "
                    "POSES_PRELOAD_TRIPLO2_NUSCAS\n", 1)

    velho = 'private val VERSAO_JOGO = "0.262.0" /* CENARIOS_2026_12_26'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.263.0" '
            '/* TRIPLO2_NUSCAS_2026_12_26: 24 poses novas n2_* do '
            'Nuscas Samambaia (folhas chroma magenta geradas da '
            'folha D aprovada + contato triplo, conferidas, sem '
            'aprovacao do Guigo ainda, nenhuma folha descartada) '
            'recortadas, escala pela referencia em pe da folha '
            'canvas 520 pes na base, cada uma substituindo um slot '
            'blend u_b_* sem hit do clip semantico dos maiores '
            'buracos mantendo ticks/dx/dy/esc/rot/smear/ghost/hurt/'
            'hit (blend 542->518/918, Nuscas 72 poses novas '
            'distintas); fatorPoseN2Nuscas20261226 1.1818f, preload '
            'so no nuscas (Sombra copiando o Nuscas le a pasta '
            'nuscas, sem duplicar); card do Nuscas de frente fiel a '
            'folha D no molde dos outros (era perfil, semelhanca '
            'fraca; veredito do Guigo pendente); ressalvas esquiva '
            'guarda agachada, taunt mao apontando, empurrao palmas '
            'fundidas, chute aereo joelho dobrado, correr aereo, '
            'soco giratorio extensao total, bloquear rosto '
            'escondido, poses ativas em slot sem hit; tamanho do '
            'lutador Mobile nao mexido; Jhonatan fora; local sem '
            'subir, nao pronto, nao igual ao video, falta CI/'
            'aparelho/Guigo */ // 0.262.0 /* CENARIOS_2026_12_26')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)

    g = GRADLE.read_text()
    assert "versionCode = 325" in g and 'versionName = "0.262.0"' in g
    g = g.replace("versionCode = 325", "versionCode = 326")
    g = g.replace('versionName = "0.262.0"', 'versionName = "0.263.0"')
    GRADLE.write_text(g)

    # card de frente do Nuscas (900x1200, molde dos outros)
    from PIL import Image
    card_src = (BASE / "opcoes/nuscas-triplo2-2026-12-26"
                / "media-generation-create-one-vertical-3-4-illust-0-"
                  "d2be53d0-9907-4344-8751-42da60e8da2a.webp")
    card = Image.open(card_src).convert("RGB")
    card.resize((900, 1200), Image.LANCZOS).save(
        BASE / "mobile/app/src/main/assets/sprites/nuscas/skin1"
               "/card_frente.png")
    card.resize((900, 1200), Image.LANCZOS).save(
        BASE / "opcoes/nuscas-triplo2-2026-12-26"
               "/card-nuscas-frente-ilustracao.png")
    print("card nuscas frente aplicado mobile 900x1200")

    (Path(__file__).parent / "trocas-clips.json").write_text(
        json.dumps([{"pose": a, "slot_antigo": t, "clip": c,
                     "quadro": i, "ressalva": r}
                    for _p, t, a, c, i, r in trocas],
                   ensure_ascii=False, indent=1), encoding="utf-8")
    print("versao 0.263.0/326")


if __name__ == "__main__":
    main()
