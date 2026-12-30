#!/usr/bin/env python3
"""Paridade triplo8 PV R36S: 24/24 em slot variante/intermediario livre do pv
(fit no canvas do slot, sem LARG novo, semantica aproximada declarada).
Backup antes. Bump R36S 2.225->2.226. Idempotente pelo backup.
3DS vai em atlas extra_pv2 (gerar_atlas_extra_pv2.py)."""
import json, shutil
from pathlib import Path
from PIL import Image

BASE = Path(__file__).resolve().parents[3]
MOB = BASE / "mobile"
R36 = BASE.parent / "r36s-ports/aquela-galera"
MAN = json.loads((Path(__file__).parent / "manifesto-assets.json").read_text())
POSES = [i["pose"] for i in MAN["poses"]]
MAPA_R36 = {
 "esquiva_saida": "dash_b", "tonto_balanco": "tonto_c",
 "cair_chao": "cair2_c", "rolamento_saida": "esquiva3_b",
 "andar_tras_passo": "andar_b", "taunt_riso": "taunt2_b",
 "entrada_salto": "idle25_c", "max_aura": "especial_c",
 "vitoria_punho": "vitoria_b", "rasteira_saida": "chute_b",
 "soco_saida": "soco2_b", "chute_saida": "chute15_c",
 "empurrao_cd_saida": "dash2_c", "recuo_saida": "bloquear_c",
 "forte_saida": "soco_b", "levantar_joelho": "levantar_b",
 "rec_aerea_queda": "hit2_c", "derrota_chao": "cair_c",
 "soco_aereo_saida": "pular_b", "impacto_guarda_empurrao": "hit25_b",
 "bloquear_firme": "bloquear_b", "agachar_guarda": "agachar_b",
 "especial_prep": "especial_b", "super_prep": "especial2_c",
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
    mr, cr = fit(item, R36 / "gamedata/sprites/paulo-vitor-pv/skin1" / slotr, br / slotr)
    aplicadas.append({"pose": pose, "slot_r36s": slotr,
                      "molde_r36s": mr, "conteudo_r36s": cr})
    print(pose, "->", slotr, mr, cr)
(Path(__file__).parent / "paridade.json").write_text(
    json.dumps(aplicadas, ensure_ascii=False, indent=1), encoding="utf-8")

main = R36 / "src/main.c"; s = main.read_text()
if "TRIPLO8_PV_2026_12_27" not in s:
    assert s.count('#define VERSAO "2.225.0"') == 1
    s = s.replace('#define VERSAO "2.225.0"',
        '#define VERSAO "2.226.0" /* TRIPLO8_PV_2026_12_27: 24/24 poses pv9_* do PV '
        'Mobile 0.346.0 em slot variante/intermediario livre (paulo-vitor-pv segue 187 PNG, ch=10), fit no canvas '
        'do slot sem LARG novo, PV 216->240, sem tocar levas anteriores nem tick/caixa; '
        'ressalva poses largas menores no slot; Jhonatan fora; local sem subir, nao pronto */ /* 2.225.0', 1)
    n = s.count('"2.225.0"')
    s = s.replace('"2.225.0"', '"2.226.0"')
    main.write_text(s); print("r36s bump pinos", n)
print("aplicadas", len(aplicadas))
