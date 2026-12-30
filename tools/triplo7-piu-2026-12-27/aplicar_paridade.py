#!/usr/bin/env python3
"""Paridade triplo7 Piu: 3DS 0/24 (piu_f esgotado, atlas novo em
frente propria, declarado); R36S 24/24 em slot variante livre
(fit no canvas, sem LARG novo). Backup antes.
Bump 3DS 0.309->0.310, R36S 2.207->2.208. Idempotente."""
import json, shutil
from pathlib import Path
from PIL import Image

BASE = Path(__file__).resolve().parents[3]
MOB = BASE / "mobile"
R36 = BASE.parent / "r36s-ports/aquela-galera"
MAN = json.loads((Path(__file__).parent / "manifesto-assets.json").read_text())
MAPA_R36 = {
 "entrada_ajusta_bone": "andar25_b",
 "taunt_chamando_aponta": "soco_b",
 "vitoria_bracos_alto": "soco_c",
 "tonto_balanco_tras": "hit25_b",
 "derrota_joelhos_cabeca": "agachar2_b",
 "andar_passo_guarda": "andar15_b",
 "andar_tras_guarda_passo": "agachar15_c",
 "correr_inclinado_frente": "correr15_b",
 "pular_subindo_guarda": "pular15_b",
 "rolamento_ombro_bola": "esquiva2_c",
 "esquiva_saida_bracos": "dash2_b",
 "cair_costas_arqueado": "hit15_b",
 "levantar_apoio_mao": "levantar15_b",
 "rec_aerea_torcendo_giro": "pular25_b",
 "max_carga_azul": "especial15_b",
 "dash_frente_lanco_baixo": "dash3_b",
 "virar_passo_costas_olhar": "idle15_b",
 "freada_derrapagem_tras": "bloquear15_b",
 "chute_rodado_prep_perna": "chute_b",
 "rodado_esforcado_prep_agachado": "chute25_b",
 "esforco_carga_punhos": "especial25_b",
 "empurrao_cd_prep_palmas": "soco15_b",
 "recuo_tropecando_bracos": "soco25_b",
 "soco_esforcado_prep_coice": "chute15_b",
}

def fit(item, alvo, backup):
    if not backup.exists():
        shutil.copy2(alvo, backup)
    molde = Image.open(backup)
    im = Image.open(MOB / "app/src/main/assets" / item["arquivo"])
    conteudo = im.crop(im.getbbox())
    esc = min(molde.width / conteudo.width, molde.height / conteudo.height)
    nw, nh = max(1, round(conteudo.width * esc)), max(1, round(conteudo.height * esc))
    red = conteudo.resize((nw, nh), Image.LANCZOS)
    canvas = Image.new("RGBA", molde.size, (0, 0, 0, 0))
    canvas.paste(red, ((molde.width - nw) // 2, molde.height - nh), red)
    canvas.save(alvo, optimize=True)
    return list(molde.size), [nw, nh]

aplicadas = []
br = Path(__file__).parent / "backups/r36s-slots"; br.mkdir(parents=True, exist_ok=True)
for item in MAN["poses"]:
    pose = item["pose"]
    slotr = MAPA_R36[pose] + ".png"
    mr, cr = fit(item, R36 / "gamedata/sprites/piu/skin1" / slotr, br / slotr)
    aplicadas.append({"pose": pose, "slot_3ds": None,
                      "slot_r36s": slotr, "molde_r36s": mr,
                      "conteudo_r36s": cr})
    print(pose, "-> 3DS sem slot |", slotr, mr, cr)
(Path(__file__).parent / "paridade.json").write_text(
    json.dumps(aplicadas, ensure_ascii=False, indent=1), encoding="utf-8")

main3 = BASE / "3ds/source/main.c"; s = main3.read_text()
if "TRIPLO7_PIU_2026_12_27" not in s:
    assert s.count('#define VERSAO_JOGO "0.309.0"') == 1
    s = s.replace('#define VERSAO_JOGO "0.309.0"',
        '#define VERSAO_JOGO "0.310.0" /* TRIPLO7_PIU_2026_12_27: 24 poses p7_* do Piu '
        'Mobile 0.329.0 SEM SLOT livre no atlas 3DS (0/24 aplicadas, piu_f esgotado, '
        'precisa atlas novo em frente propria), Piu 192->216 no Mobile/R36S, sem tocar '
        'levas anteriores nem tick/caixa, gfx.zip inalterado; Jhonatan fora; local sem '
        'subir, nao pronto */ /* 0.309.0', 1)
    main3.write_text(s); print("3ds bump 0.310.0")

main = R36 / "src/main.c"; s = main.read_text()
if "TRIPLO7_PIU_2026_12_27" not in s:
    assert s.count('#define VERSAO "2.207.0"') == 1
    s = s.replace('#define VERSAO "2.207.0"',
        '#define VERSAO "2.208.0" /* TRIPLO7_PIU_2026_12_27: 24/24 poses p7_* do Piu '
        'Mobile 0.329.0 em slot variante livre (piu segue 187 PNG, ch=3), fit no canvas '
        'do slot sem LARG novo, Piu 192->216, sem tocar levas anteriores nem tick/caixa; '
        'ressalva poses largas menores no slot; Jhonatan fora; local sem subir, nao pronto */ /* 2.207.0', 1)
    n = s.count('"2.207.0"')
    s = s.replace('"2.207.0"', '"2.208.0"')
    main.write_text(s); print("r36s bump pinos", n)
print("aplicadas r36s", len(aplicadas))
