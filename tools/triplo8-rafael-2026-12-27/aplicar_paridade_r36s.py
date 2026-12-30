#!/usr/bin/env python3
"""Paridade triplo8 Rafael R36S: 24/24 em slot variante/intermediario livre do rafael
(fit no canvas do slot, sem LARG novo, semantica aproximada declarada).
Backup antes. Bump R36S 2.222->2.223. Idempotente pelo backup.
3DS vai em atlas extra_rafael2 (gerar_atlas_extra_rafael2.py)."""
import json, shutil
from pathlib import Path
from PIL import Image

BASE = Path(__file__).resolve().parents[3]
MOB = BASE / "mobile"
R36 = BASE.parent / "r36s-ports/aquela-galera"
MAN = json.loads((Path(__file__).parent / "manifesto-assets.json").read_text())
POSES = [i["pose"] for i in MAN["poses"]]
MAPA_R36 = {
 "esquiva_cambaleio_saida": "virar2",
 "tonto_giro_cambaleio": "tonto3_b",
 "cair_rolando_cambaleio": "hit25_b",
 "rolamento_saida_cambaleio": "agachar_b",
 "andar_tras_cambaleio": "andar25",
 "taunt_cambaleio_saida": "taunt_c",
 "entrada_cambaleio_saida": "idle15",
 "max_cambaleio_saida": "taunt25_c",
 "vitoria_cambaleio_saida": "vitoria2_b",
 "rasteira_cambaleio_saida": "bloquear25_c",
 "soco_cambaleio_saida": "soco_c",
 "chute_cambaleio_saida": "vitoria15",
 "empurrao_cd_cambaleio_saida": "soco2_b",
 "recuo_cambaleio_saida": "bloquear25",
 "forte_cambaleio_saida": "soco25_b",
 "levantar_cambaleio": "levantar15",
 "rec_aerea_cambaleio_saida": "levantar25",
 "derrota_chao_cambaleio": "hit25",
 "soco_aereo_cambaleio_saida": "soco25",
 "impacto_guarda_cambaleio": "bloquear15",
 "bloquear_cambaleio": "taunt15",
 "agachar_cambaleio": "idle25",
 "especial_cambaleio_prep": "taunt25",
 "super_cambaleio_prep": "andar15",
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
    mr, cr = fit(item, R36 / "gamedata/sprites/rafael-nazario/skin1" / slotr, br / slotr)
    aplicadas.append({"pose": pose, "slot_r36s": slotr,
                      "molde_r36s": mr, "conteudo_r36s": cr})
    print(pose, "->", slotr, mr, cr)
(Path(__file__).parent / "paridade.json").write_text(
    json.dumps(aplicadas, ensure_ascii=False, indent=1), encoding="utf-8")

main = R36 / "src/main.c"; s = main.read_text()
if "TRIPLO8_RAFAEL_2026_12_27" not in s:
    assert s.count('#define VERSAO "2.222.0"') == 1
    s = s.replace('#define VERSAO "2.222.0"',
        '#define VERSAO "2.223.0" /* TRIPLO8_RAFAEL_2026_12_27: 24/24 poses rf8_* do Rafael '
        'Mobile 0.343.0 em slot variante/intermediario livre (rafael-nazario segue 187 PNG, ch=8), fit no canvas '
        'do slot sem LARG novo, Rafael 216->240, sem tocar levas anteriores nem tick/caixa; '
        'ressalva poses largas menores no slot; Jhonatan fora; local sem subir, nao pronto */ /* 2.222.0', 1)
    n = s.count('"2.222.0"')
    s = s.replace('"2.222.0"', '"2.223.0"')
    main.write_text(s); print("r36s bump pinos", n)
print("aplicadas", len(aplicadas))
