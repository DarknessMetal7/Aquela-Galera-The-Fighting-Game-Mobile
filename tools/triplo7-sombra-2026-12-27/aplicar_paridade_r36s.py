#!/usr/bin/env python3
"""Paridade triplo7 Sombra R36S: 24/24 em slot variante livre do sombra
(fit no canvas do slot, sem LARG novo, semantica aproximada declarada).
Backup antes. Bump R36S 2.209->2.210. Idempotente pelo backup.
3DS vai em atlas extra_sombra3 (gerar_atlas_extra_sombra3.py)."""
import json, shutil
from pathlib import Path
from PIL import Image

BASE = Path(__file__).resolve().parents[3]
MOB = BASE / "mobile"
R36 = BASE.parent / "r36s-ports/aquela-galera"
MAN = json.loads((Path(__file__).parent / "manifesto-assets.json").read_text())
POSES = [i["pose"] for i in MAN["poses"]]
MAPA_R36 = {
 "entrada_surgindo_manto": "soco_c",
 "taunt_garras_altas": "tonto2_c",
 "vitoria_manto_aponta": "andar25_b",
 "max_carga_trevas": "soco25_b",
 "andar_passo_manto": "andar15_b",
 "correr_inclinado_manto": "correr15_b",
 "pular_subindo_manto": "pular15_b",
 "apanhar_recuo_garras": "hit15_b",
 "apanhar_aereo_giro": "hit25_b",
 "bloquear_manto_garras": "bloquear15_b",
 "bloquear_agachado_baixo": "agachar15_c",
 "agachar_manto_baixo": "agachar_b",
 "cair_costas_manto": "pular25_b",
 "levantar_apoio_garra": "levantar15_b",
 "rolamento_manto_bola": "esquiva2_c",
 "esquiva_saida_baixa": "dash2_b",
 "rec_aerea_giro_manto": "dash3_b",
 "dash_tras_manto": "agachar2_b",
 "virar_passo_manto": "chute25_b",
 "freada_derrapagem_manto": "chute15_b",
 "pouso_joelho_garra": "chute_b",
 "impacto_guarda_recuo": "soco_b",
 "impacto_guarda_agachado_baixo": "soco15_b",
 "derrota_joelhos_manto": "soco2_b",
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
b3 = Path(__file__).parent / "backups/3ds-slots"; b3.mkdir(parents=True, exist_ok=True)
br = Path(__file__).parent / "backups/r36s-slots"; br.mkdir(parents=True, exist_ok=True)
for item in MAN["poses"]:
    pose = item["pose"]
    slotr = MAPA_R36[pose] + ".png"
    mr, cr = fit(item, R36 / "gamedata/sprites/sombra/skin1" / slotr, br / slotr)
    aplicadas.append({"pose": pose, "slot_r36s": slotr,
                      "molde_r36s": mr, "conteudo_r36s": cr})
    print(pose, "->", slotr, mr, cr)
(Path(__file__).parent / "paridade.json").write_text(
    json.dumps(aplicadas, ensure_ascii=False, indent=1), encoding="utf-8")

main = R36 / "src/main.c"; s = main.read_text()
if "TRIPLO7_SOMBRA_2026_12_27" not in s:
    assert s.count('#define VERSAO "2.209.0"') == 1
    s = s.replace('#define VERSAO "2.209.0"',
        '#define VERSAO "2.210.0" /* TRIPLO7_SOMBRA_2026_12_27: 24/24 poses so7_* do Sombra '
        'Mobile 0.331.0 em slot variante livre (sombra segue 187 PNG, ch=11), fit no canvas '
        'do slot sem LARG novo, Sombra 192->216, sem tocar levas anteriores nem tick/caixa; '
        'ressalva poses largas menores no slot; Jhonatan fora; local sem subir, nao pronto */ /* 2.209.0', 1)
    n = s.count('"2.209.0"')
    s = s.replace('"2.209.0"', '"2.210.0"')
    main.write_text(s); print("r36s bump pinos", n)
print("aplicadas", len(aplicadas))
