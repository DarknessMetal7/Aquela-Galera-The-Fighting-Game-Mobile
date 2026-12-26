#!/usr/bin/env python3
"""Remapeia clips inserindo as poses t_* triplo 2026-12-25.

Cada pose nova substitui UM slot blend derivado (*_b_*33/67) do clip
semantico dela, mantendo ticks/dx/dy/esc/rot/smear/ghost/hurt/hit do
slot (precedente 0.248.0 poses-base orfas): frame data, caixas, dano,
save/replay/PvP intactos. Slot com hit= nunca e trocado. Tambem:
- fatorPoseTriplo20261225: t_* -> 520/440 (canvas comum), ligado na
  cadeia fatorPose antes do 1f final;
- preload: POSES_PRELOAD_TRIPLO somada nas listas de cada pasta;
- card Darkness: desenharIlustracaoCard usa card_frente quando
  liberado (galeria+ficha); bloqueado segue silhueta idle;
- versao 0.249.0/312 -> 0.250.0/313 (local, sem subir).
Idempotente: se ja aplicado, nao duplica.
"""
import json, re
from pathlib import Path

BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())

# pose -> clips candidatos (regex sobre o nome do clip, em ordem)
MAPA = {
 "idle_baixo": [r"CLIP_IDLE_"], "idle_virada": [r"CLIP_IDLE_DARKNESS", r"CLIP_VIRAR_DARKNESS"],
 "andar_passagem": [r"CLIP_ANDAR_"], "andar_calcanhar": [r"CLIP_ANDAR_"],
 "correr_aereo": [r"CLIP_CORRER_"], "correr_impulso": [r"CLIP_CORRER_DARKNESS", r"CLIP_CORRIDA_INICIO"],
 "dash_frente": [r"CLIP_DASH_FRENTE_"], "backdash": [r"CLIP_DASH_TRAS_"],
 "pular_antecipacao": [r"CLIP_PRE_PULO_", r"CLIP_PULAR_"], "pular_topo": [r"CLIP_PULAR_"],
 "aterrissar": [r"CLIP_POUSO_"], "cair_descida": [r"CLIP_CAIR_DARKNESS", r"CLIP_PULAR_DARKNESS"],
 "andar_agachado": [r"CLIP_AGACHAR_"], "defender_impacto": [r"CLIP_IMPACTO_GUARDA_", r"CLIP_BLOQUEAR_"],
 "rolamento_meio": [r"CLIP_ROLAMENTO_"],
 "soco_prep": [r"SOCO"], "soco_meio": [r"SOCO"], "soco_extensao": [r"SOCO"],
 "soco_recupera": [r"SOCO"], "soco_aereo": [r"SOCO_AEREO"],
 "corte_prep": [r"CLIP_ALEX_CORTE_COSTAS", r"CLIP_ALEX_AVANCO"],
 "corte_subindo": [r"CLIP_ALEX_CORTE_COSTAS", r"CLIP_ALEX_SOCO_AEREO"],
 "especial_carga": [r"ESPECIAL", r"CLIP_MAX_"], "especial_disparo": [r"CLIP_GARRA_ESPECIAL_DARKNESS", r"ESPECIAL"],
 "especial_meio": [r"GIRO", r"ESPECIAL"], "super_subindo": [r"GIRO_SAMAMBAIA", r"CLIP_MAX_"],
 "super_carga": [r"CLIP_MAX_DARKNESS"], "super_explosao": [r"CLIP_MAX_DARKNESS"],
 "uppercut_musical": [r"CLIP_PIU_SOCO_AEREO", r"CLIP_PIU_RODADO"],
 "uppercut_subindo": [r"SOCO_AEREO", r"ESPECIAL"], "uppercut_meio": [r"CLIP_BATUTA_SOCO_AEREO", r"CLIP_BATUTA_PUNHO"],
 "ombrada_prep": [r"CLIP_BATUTA_OMBRADA"], "ombrada_meio": [r"CLIP_BATUTA_OMBRADA"],
 "sismico_impacto": [r"CLIP_BATUTA_PUNHO_SISMICO", r"CLIP_BATUTA_PUNHO_ESPECIAL"],
 "giro_inicio": [r"GIRO"], "giro_meio": [r"GIRO"],
 "palma_estendendo": [r"CLIP_MUSHI_PALMA_JUDO"], "palma_recupera": [r"PALMA", r"SOCO", r"ESPECIAL"],
 "agarrao_fechando": [r"AGARRAO", r"CLIP_MUSHI_PALMA"], "projecao_meio": [r"CLIP_MUSHI_PROJECAO", r"CLIP_MUSHI_QUEDA"],
 "palma_dupla_prep": [r"CLIP_MUSHI_PALMA", r"CLIP_MAX_MUSHI"], "palma_aerea": [r"PALMA_AEREA", r"SOCO_AEREO"],
 "palma_prep": [r"CLIP_SOCO_RAFAEL", r"ESPECIAL_RAFAEL"], "palma_meio": [r"CLIP_SOCO_RAFAEL", r"ESPECIAL_RAFAEL"],
 "palma_baixa": [r"SOCO_BAIXO", r"PALMA_BAIXA", r"RASTEIRA"], "palma_subindo": [r"SOCO_AEREO", r"ESPECIAL"],
 "garra_prep": [r"CLIP_GARRA_", r"CLIP_MAX_"], "garra_meio": [r"CLIP_GARRA_", r"CLIP_ENTRADA_"], "garra_recupera": [r"CLIP_GARRA_", r"CLIP_TAUNT_"],
 "garra_horizontal": [r"CLIP_GARRA_CRUZADA", r"CLIP_GARRAS_REKKA1"],
 "garra_cruzada": [r"CLIP_GARRA_CRUZADA", r"CLIP_GARRA_AEREA_CRUZADA"],
 "garra_baixa": [r"CLIP_GARRA_BAIXA", r"CLIP_GARRA_RASTEIRA", r"CLIP_AGACHAR_"],
 "garra_subindo": [r"CLIP_GARRA_GANCHO", r"CLIP_GARRA_AEREA", r"CLIP_PULAR_"],
 "garra_aerea": [r"CLIP_GARRA_AEREA", r"CLIP_REC_AEREA_"],
 "chute_joelho": [r"CHUTE", r"CLIP_CORRER_"], "chute_alto": [r"CLIP_GARRA_LARGO", r"CLIP_GARRA_EMPURRAO"],
 "varrida": [r"RASTEIRA", r"SOCO_BAIXO", r"CHUTE_BAIXO", r"CLIP_AGACHAR_"],
 "chute_aereo": [r"CHUTE_AEREO", r"CLIP_PULAR_"],
 "apanhar_leve": [r"CLIP_APANHAR_"], "apanhar_pesado": [r"CLIP_APANHAR_"],
 "levantar_ajoelhado": [r"CLIP_LEVANTAR_"], "vitoria_garra": [r"CLIP_VITORIA_DARKNESS"],
}
# clips do lutador: sufixo/prefixo no nome; darkness tambem CLIP_GARRA_*
DONO = {"darkness":r"DARKNESS|CLIP_GARRA","batuta":r"BATUTA","nuscas":r"NUSCAS",
        "alex":r"ALEX","piu":r"PIU","mushi":r"MUSHI","sombra":r"SOMBRA",
        "rafael":r"RAFAEL","gil":r"GIL","jao":r"JAO","pv":r"_PV$|_PV_"}

def main():
    kt = KT.read_text()
    if "TRIPLO_2026_12_25_11" in kt:
        print("ja aplicado"); return
    # spans dos clips
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = [(m.group(1), m.start(2), m.end(2)) for m in clip_re.finditer(kt)]
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados = set()  # (clip, posicao absoluta do token)
    trocas = []
    # trabalha sobre lista de caracteres pra nao invalidar offsets
    buf = list(kt)
    for nome, info in MAN["lutadores"].items():
        prefixo = info["prefixo"]
        for item in info["poses"]:
            pose = item["pose"]; alvo = f"t_{pose}"
            achou = None
            for padrao in MAPA[pose]:
                for cname, ini, fim in clips:
                    if not re.search(DONO[nome], cname): continue
                    if not re.search(padrao, cname): continue
                    trecho = kt[ini:fim]
                    # candidatos: blend do prefixo, sem hit, ainda nao usado,
                    # preferindo escY perto de 1 e meio do clip
                    cand = []
                    frames = list(frame_re.finditer(trecho))
                    for i, fm in enumerate(frames):
                        token, params = fm.group(1), fm.group(3)
                        if "_b_" not in token or not token.startswith(prefixo+"_b_"): continue
                        if "hit" in params: continue
                        pos = ini + fm.start(1)
                        if pos in usados: continue
                        esc = re.search(r'escY = ([\d.]+)f', params)
                        dist_esc = abs(float(esc.group(1))-1) if esc else 0.05
                        cand.append((dist_esc + abs(i/len(frames)-0.4)*0.1, pos, token, cname, i))
                    if cand:
                        cand.sort(); achou = cand[0]; break
                if achou: break
            if not achou:
                raise SystemExit(f"SEM SLOT: {nome} {pose}")
            _, pos, token, cname, idx = achou
            usados.add(pos)
            # substitui token mantendo comprimento via placeholder depois
            trocas.append((pos, token, alvo, nome, cname, idx))
    # aplica da maior posicao pra menor
    for pos, token, alvo, nome, cname, idx in sorted(trocas, reverse=True):
        assert kt[pos:pos+len(token)] == token
        kt = kt[:pos] + alvo + kt[pos+len(token):]
    print("trocas", len(trocas))
    for t in sorted(trocas, key=lambda x:(x[3],x[2])):
        print(t[3], t[2], "<-", t[1], "em", t[4], "quadro", t[5])

    # fatorPose t_*
    poses_t = sorted({i["pose"] for v in MAN["lutadores"].values() for i in v["poses"]})
    linhas = "\n".join(f'        "t_{p}" -> 1.1818f' for p in poses_t)
    fun = ("\n    // 0.250.0 triplo 2026-12-25: canvas comum 520, pes na base\n"
           "    private fun fatorPoseTriplo20261225(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    kt = kt.replace("        fatorPoseDerivadosSombra(pose) ?:\n        1f",
                    "        fatorPoseDerivadosSombra(pose) ?:\n        fatorPoseTriplo20261225(pose) ?:\n        1f", 1)
    ancora = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    kt = kt.replace(ancora, fun + "\n" + ancora, 1)

    # preload triplo em todas as pastas
    lista = ", ".join(f'"t_{p}"' for p in poses_t)
    kt = kt.replace("    private val POSES_PRELOAD = listOf(",
        "    // 0.250.0 poses triplo 2026-12-25 (11 lutadores)\n"
        f"    private val POSES_PRELOAD_TRIPLO = listOf({lista}, \"card_frente\")\n\n"
        "    private val POSES_PRELOAD = listOf(", 1)
    kt = kt.replace("                        POSES_PRELOAD_VAR_GENERICO\n", "                        POSES_PRELOAD_VAR_GENERICO + POSES_PRELOAD_TRIPLO\n")
    kt = kt.replace("?: emptyList()) + POSES_PRELOAD_VAR_GENERICO\n", "?: emptyList()) + POSES_PRELOAD_VAR_GENERICO + POSES_PRELOAD_TRIPLO\n")

    # card Darkness na ilustracao (liberado); bloqueado = silhueta de sempre
    velho = """        val def = LUTADORES[idx]
        val pose = poseCardIdle(def.nome)
        val bmp = obterSprite(def, 1, pose)
            ?: obterSprite(def, 1, "idle") ?: return"""
    novo = """        val def = LUTADORES[idx]
        // 0.250.0 card ilustrado do Darkness (frente composta
        // 2026-12-25) quando liberado; bloqueado segue silhueta
        val pose = if (liberado && def.pasta == "guigo") "card_frente"
            else poseCardIdle(def.nome)
        val bmp = obterSprite(def, 1, pose)
            ?: obterSprite(def, 1, "idle") ?: return"""
    assert velho in kt
    kt = kt.replace(velho, novo, 1)

    # versao
    kt = kt.replace('private val VERSAO_JOGO = "0.249.0" /* NARRADOR_TTS_EMBUTIDO_2026_12_25 */',
        'private val VERSAO_JOGO = "0.250.0" /* TRIPLO_2026_12_25_11 poses triplo geradas dos 11 (sem Jhonatan) recortadas chroma, escala proporcao Darkness canvas 520, t_* nos clips substituindo slot blend mantendo ticks/dx/hurt/hit, card Darkness frente ilustrada; local sem subir, nao pronto, falta CI/aparelho/Guigo */', 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    g = g.replace("versionCode = 312", "versionCode = 313").replace('versionName = "0.249.0"', 'versionName = "0.250.0"')
    GRADLE.write_text(g)
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"lutador":n,"pose":a,"slot_antigo":t,"clip":c,"quadro":i} for _,t,a,n,c,i in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    print("versao 0.250.0/313, poses_t", len(poses_t))

if __name__ == "__main__":
    main()
