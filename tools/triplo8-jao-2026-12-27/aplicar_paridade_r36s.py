#!/usr/bin/env python3
"""Paridade triplo8 Jao R36S: 24/24 em slot variante/intermediario livre do joao
(fit no canvas do slot, sem LARG novo, semantica aproximada declarada).
Backup antes. Bump R36S 2.224->2.224. Idempotente pelo backup.
3DS vai em atlas extra_jao3 (gerar_atlas_extra_joao2.py)."""
import json, shutil
from pathlib import Path
from PIL import Image

BASE = Path(__file__).resolve().parents[3]
MOB = BASE / "mobile"
R36 = BASE.parent / "r36s-ports/aquela-galera"
MAN = json.loads((Path(__file__).parent / "manifesto-assets.json").read_text())
POSES = [i["pose"] for i in MAN["poses"]]
MAPA_R36 = {
 "esquiva_saida": "esquiva_c",
 "tonto_giro": "tonto3_c",
 "cair_rolando": "cair25_c",
 "rolamento_saida": "esquiva3_c",
 "andar_tras": "andar2_b",
 "taunt_saida": "taunt_c",
 "entrada_saida": "idle25_c",
 "max_saida": "taunt25_c",
 "vitoria_saida": "vitoria2_b",
 "rasteira_saida": "chute2_c",
 "soco_saida": "soco25_c",
 "chute_saida": "chute15_c",
 "empurrao_cd_saida": "dash2_c",
 "recuo_saida": "bloquear25_c",
 "forte_saida": "dash3_c",
 "levantar": "levantar_b",
 "rec_aerea_saida": "hit2_c",
 "derrota_chao": "cair_c",
 "soco_aereo_saida": "pular2_c",
 "impacto_guarda": "bloquear15_c",
 "bloquear": "bloquear_c",
 "agachar": "agachar25_c",
 "especial_prep": "especial15_c",
 "super_prep": "especial_c",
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
    mr, cr = fit(item, R36 / "gamedata/sprites/joao-sequela/skin1" / slotr, br / slotr)
    aplicadas.append({"pose": pose, "slot_r36s": slotr,
                      "molde_r36s": mr, "conteudo_r36s": cr})
    print(pose, "->", slotr, mr, cr)
(Path(__file__).parent / "paridade.json").write_text(
    json.dumps(aplicadas, ensure_ascii=False, indent=1), encoding="utf-8")

main = R36 / "src/main.c"; s = main.read_text()
if "TRIPLO8_JAO_2026_12_27" not in s:
    assert s.count('#define VERSAO "2.224.0"') == 1
    s = s.replace('#define VERSAO "2.224.0"',
        '#define VERSAO "2.225.0" /* TRIPLO8_JAO_2026_12_27: 24/24 poses j8_* do Jao '
        'Mobile 0.345.0 em slot variante/intermediario livre (joao-sequela segue 187 PNG, ch=6), fit no canvas '
        'do slot sem LARG novo, Jao 216->240, sem tocar levas anteriores nem tick/caixa; '
        'ressalva poses largas menores no slot; Jhonatan fora; local sem subir, nao pronto */ /* 2.224.0', 1)
    n = s.count('"2.224.0"')
    s = s.replace('"2.224.0"', '"2.225.0"')
    main.write_text(s); print("r36s bump pinos", n)
print("aplicadas", len(aplicadas))
