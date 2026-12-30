#!/usr/bin/env python3
"""Paridade triplo7 Alex: 3DS 0/24 (alex_f esgotado, atlas novo em
frente propria, declarado); R36S 24/24 em slot variante livre
(fit no canvas, sem LARG novo). Backup antes.
Bump 3DS 0.307->0.308, R36S 2.206->2.207. Idempotente."""
import json, shutil
from pathlib import Path
from PIL import Image

BASE = Path(__file__).resolve().parents[3]
MOB = BASE / "mobile"
R36 = BASE.parent / "r36s-ports/aquela-galera"
MAN = json.loads((Path(__file__).parent / "manifesto-assets.json").read_text())
MAPA_R36 = {
 "entrada_ajusta_bandana": "andar15_b",
 "taunt_chamando_aponta": "soco_b",
 "vitoria_chifres_rock": "soco_c",
 "tonto_balanco_tras": "hit25_b",
 "derrota_joelhos_cabeca": "cair15_b",
 "andar_passo_guarda": "andar25_b",
 "andar_tras_guarda_passo": "agachar2_b",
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
 "freada_derrapagem_tras": "agachar15_c",
 "rasteira_prep_mao_chao": "chute_b",
 "avanco_rapido_prep_lanco": "chute25_b",
 "sumico_curto_prep_agachado": "bloquear15_b",
 "sumico_costas_prep_cruzado": "soco2_b",
 "empurrao_cd_prep_palmas": "soco15_b",
 "avanco_baixo_prep_lanco": "chute15_b",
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
    mr, cr = fit(item, R36 / "gamedata/sprites/alex/skin1" / slotr, br / slotr)
    aplicadas.append({"pose": pose, "slot_3ds": None,
                      "slot_r36s": slotr, "molde_r36s": mr,
                      "conteudo_r36s": cr})
    print(pose, "-> 3DS sem slot |", slotr, mr, cr)
(Path(__file__).parent / "paridade.json").write_text(
    json.dumps(aplicadas, ensure_ascii=False, indent=1), encoding="utf-8")

main3 = BASE / "3ds/source/main.c"; s = main3.read_text()
if "TRIPLO7_ALEX_2026_12_27" not in s:
    assert s.count('#define VERSAO_JOGO "0.307.0"') == 1
    s = s.replace('#define VERSAO_JOGO "0.307.0"',
        '#define VERSAO_JOGO "0.308.0" /* TRIPLO7_ALEX_2026_12_27: 24 poses a7_* do Alex '
        'Mobile 0.328.0 SEM SLOT livre no atlas 3DS (0/24 aplicadas, alex_f esgotado, '
        'precisa atlas novo em frente propria), Alex 192->216 no Mobile/R36S, sem tocar '
        'levas anteriores nem tick/caixa, gfx.zip inalterado; Jhonatan fora; local sem '
        'subir, nao pronto */ /* 0.307.0', 1)
    main3.write_text(s); print("3ds bump 0.308.0")

main = R36 / "src/main.c"; s = main.read_text()
if "TRIPLO7_ALEX_2026_12_27" not in s:
    assert s.count('#define VERSAO "2.206.0"') == 1
    s = s.replace('#define VERSAO "2.206.0"',
        '#define VERSAO "2.207.0" /* TRIPLO7_ALEX_2026_12_27: 24/24 poses a7_* do Alex '
        'Mobile 0.328.0 em slot variante livre (alex segue 187 PNG, ch=5), fit no canvas '
        'do slot sem LARG novo, Alex 192->216, sem tocar levas anteriores nem tick/caixa; '
        'ressalva poses largas menores no slot; Jhonatan fora; local sem subir, nao pronto */ /* 2.206.0', 1)
    n = s.count('"2.206.0"')
    s = s.replace('"2.206.0"', '"2.207.0"')
    main.write_text(s); print("r36s bump pinos", n)
print("aplicadas r36s", len(aplicadas))
