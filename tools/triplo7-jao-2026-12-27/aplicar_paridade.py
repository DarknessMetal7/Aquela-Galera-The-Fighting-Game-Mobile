#!/usr/bin/env python3
"""Paridade triplo7 Jao: 3DS 0/24 (joao_f esgotado 82/82, atlas novo
em frente propria, declarado); R36S 24/24 em slot variante livre
(fit no canvas, sem LARG novo). Backup antes.
Bump 3DS 0.315->0.316, R36S 2.212->2.213. Idempotente."""
import json, shutil
from pathlib import Path
from PIL import Image

BASE = Path(__file__).resolve().parents[3]
MOB = BASE / "mobile"
R36 = BASE.parent / "r36s-ports/aquela-galera"
MAN = json.loads((Path(__file__).parent / "manifesto-assets.json").read_text())
MAPA_R36 = {
 "entrada_gorro": "andar25_b", "taunt_chamando": "agachar2_b",
 "vitoria_bracos_alto": "idle15_b", "tonto_maos_cabeca": "hit25_b",
 "derrota_joelhos": "agachar_b", "andar_passo": "andar15_b",
 "andar_tras_passo": "andar_b", "correr_passo": "correr15_b",
 "pular_joelhos": "pular15_b", "rolamento_ombro": "esquiva2_c",
 "esquiva_recuo": "dash2_b", "cair_costas": "hit15_b",
 "levantar_apoio": "levantar15_b", "rec_aerea_giro": "pular25_b",
 "max_carga": "bloquear15_b", "dash_frente_baixo": "dash3_b",
 "virar_passo": "soco_c", "freada_derrapagem": "chute_b",
 "rasteira_prep": "chute15_b", "soco_prep": "soco_b",
 "chute_prep": "chute25_b", "empurrao_cd_prep": "soco25_b",
 "recuo_prep": "soco2_b", "forte_prep": "soco15_b",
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
    mr, cr = fit(item, R36 / "gamedata/sprites/joao-sequela/skin1" / slotr, br / slotr)
    aplicadas.append({"pose": pose, "slot_3ds": None,
                      "slot_r36s": slotr, "molde_r36s": mr,
                      "conteudo_r36s": cr})
    print(pose, "-> 3DS sem slot |", slotr, mr, cr)
(Path(__file__).parent / "paridade.json").write_text(
    json.dumps(aplicadas, ensure_ascii=False, indent=1), encoding="utf-8")

main3 = BASE / "3ds/source/main.c"; s = main3.read_text()
if "TRIPLO7_JAO_2026_12_27" not in s:
    assert s.count('#define VERSAO_JOGO "0.315.0"') == 1
    s = s.replace('#define VERSAO_JOGO "0.315.0"',
        '#define VERSAO_JOGO "0.316.0" /* TRIPLO7_JAO_2026_12_27: 24 poses j7_* do Jao '
        'Mobile 0.334.0 SEM SLOT livre no atlas 3DS (0/24 aplicadas, joao_f esgotado, '
        'precisa atlas novo em frente propria), Jao 192->216 no Mobile/R36S, sem tocar '
        'levas anteriores nem tick/caixa, gfx.zip inalterado; Jhonatan fora; local sem '
        'subir, nao pronto */ /* 0.315.0', 1)
    main3.write_text(s); print("3ds bump 0.316.0")

main = R36 / "src/main.c"; s = main.read_text()
if "TRIPLO7_JAO_2026_12_27" not in s:
    assert s.count('#define VERSAO "2.212.0"') == 1
    s = s.replace('#define VERSAO "2.212.0"',
        '#define VERSAO "2.213.0" /* TRIPLO7_JAO_2026_12_27: 24/24 poses j7_* do Jao '
        'Mobile 0.334.0 em slot variante livre (joao-sequela segue 187 PNG, ch=6), fit no canvas '
        'do slot sem LARG novo, Jao 192->216, sem tocar levas anteriores nem tick/caixa; '
        'ressalva poses largas menores no slot; Jhonatan fora; local sem subir, nao pronto */ /* 2.212.0', 1)
    n = s.count('"2.212.0"')
    s = s.replace('"2.212.0"', '"2.213.0"')
    main.write_text(s); print("r36s bump pinos", n)
print("aplicadas r36s", len(aplicadas))
