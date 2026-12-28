#!/usr/bin/env python3
"""Paridade triplo10 Batuta: R36S 24/24 em slot variante livre (backup antes,
fit no canvas do slot, pes na base, sem LARG novo); 3DS via
gerar_atlas_extra_batuta4.py. Bump. Idempotente."""
import json, shutil
from pathlib import Path
from PIL import Image

BASE = Path(__file__).resolve().parents[3]
MOB = BASE / "mobile"
R36 = BASE.parent / "r36s-ports/aquela-galera"
MAN = json.loads((Path(__file__).parent / "manifesto-assets.json").read_text())
MAPA = {
 "esquiva_saida": "esquiva_c", "tonto_saida": "tonto_c",
 "cair_saida": "cair_c", "rolamento_saida": "esquiva2_b",
 "andar_tras_saida": "idle_b", "taunt_saida": "taunt_c",
 "max_saida": "vitoria_b", "vitoria_saida": "vitoria25_b",
 "rasteira_saida": "chute_b", "chute_aereo_saida": "chute3_b",
 "empurrao_saida": "dash_b", "ombrada_saida": "dash4_c",
 "sismico_saida": "hit_b", "soco_baixo_saida": "agachar_b",
 "agarrao_saida": "idle3_b", "levantar_saida": "cair_b",
 "rec_aerea_saida": "pular_b", "derrota_saida": "cair2_c",
 "soco_aereo_saida": "pular2_c", "impacto_saida": "bloquear_b",
 "bloquear_saida": "bloquear_d", "agachar_saida": "agachar_c",
 "especial_saida": "vitoria2_b", "recuo_final": "bloquear_e",
}
destino = R36 / "gamedata/sprites/rodolpho/skin1"
backups = Path(__file__).parent / "backups/r36s-slots"
backups.mkdir(parents=True, exist_ok=True)
aplicadas = []
for item in MAN["poses"]:
    pose = item["pose"]; slot = MAPA[pose] + ".png"
    alvo = destino / slot
    if not (backups / slot).exists():
        shutil.copy2(alvo, backups / slot)
    molde = Image.open(backups / slot)
    im = Image.open(MOB / "app/src/main/assets" / item["arquivo"])
    caixa = im.getbbox()
    conteudo = im.crop(caixa)
    esc = min(molde.width / conteudo.width, molde.height / conteudo.height)
    nw, nh = max(1, round(conteudo.width * esc)), max(1, round(conteudo.height * esc))
    red = conteudo.resize((nw, nh), Image.LANCZOS)
    canvas = Image.new("RGBA", molde.size, (0, 0, 0, 0))
    canvas.paste(red, ((molde.width - nw) // 2, molde.height - nh), red)
    canvas.save(alvo, optimize=True)
    aplicadas.append({"pose": pose, "slot_r36s": slot, "molde": list(molde.size),
                      "conteudo": [nw, nh]})
    print(pose, "->", slot, molde.size, (nw, nh))
(Path(__file__).parent / "paridade-r36s.json").write_text(
    json.dumps(aplicadas, ensure_ascii=False, indent=1), encoding="utf-8")

main = R36 / "src/main.c"; s = main.read_text()
if "TRIPLO10_BATUTA_2026_12_27" not in s:
    assert s.count('#define VERSAO "2.227.0"') == 1
    s = s.replace('#define VERSAO "2.227.0"',
        '#define VERSAO "2.228.0" /* TRIPLO10_BATUTA_2026_12_27: 24/24 poses bt10_* do Batuta '
        'Mobile 0.348.0 em slot variante livre (rodolpho segue 187 PNG, ch=1), fit no canvas '
        'do slot sem LARG novo, Batuta 264->288, sem tocar levas anteriores nem tick/caixa; '
        'ressalva poses largas menores no slot; Jhonatan fora; local sem subir, nao pronto */ /* 2.227.0', 1)
    n = s.count('"2.227.0"')
    s = s.replace('"2.227.0"', '"2.228.0"')
    main.write_text(s); print("r36s bump pinos", n)

print("aplicadas r36s", len(aplicadas))
