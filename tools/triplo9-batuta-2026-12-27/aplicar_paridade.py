#!/usr/bin/env python3
"""Paridade triplo9 Batuta: R36S 24/24 em slot variante livre (backup antes,
fit no canvas do slot, pes na base, sem LARG novo); 3DS atlas esgotado
0/24 declarado (precedente triplo7/atlas extra depois). Bump. Idempotente."""
import json, shutil
from pathlib import Path
from PIL import Image

BASE = Path(__file__).resolve().parents[3]
MOB = BASE / "mobile"
R36 = BASE.parent / "r36s-ports/aquela-galera"
MAN = json.loads((Path(__file__).parent / "manifesto-assets.json").read_text())
MAPA = {
 "entrada_passo": "idle25_c", "taunt_chamando": "taunt15_b",
 "vitoria_punho_alto": "vitoria15_b", "tonto_cambaleia": "tonto2_b",
 "derrota_joelhos": "cair15_c", "andar_passo": "andar_b",
 "andar_tras_passo": "andar25", "correr_passada": "correr25_b",
 "pular_subindo": "pular2_b", "rolamento_bola": "esquiva3_b",
 "esquiva_passo": "esquiva_b", "cair_costas": "cair2_b",
 "levantar_apoio": "levantar_b", "rec_aerea_giro": "hit2_c",
 "max_aura": "especial15_c", "virar_defesa": "virar_b",
 "freada_poeira": "dash3_c", "ombrada_prep": "dash4_b",
 "onda_prep": "especial2_c", "sismico_prep": "soco25_c",
 "chute_pesado_prep": "chute2_b", "soco_pesado_prep": "soco_c",
 "especial_prep": "especial25", "recuo_saida": "bloquear_c",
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
if "TRIPLO9_BATUTA_2026_12_27" not in s:
    assert s.count('#define VERSAO "2.216.0"') == 1
    s = s.replace('#define VERSAO "2.216.0"',
        '#define VERSAO "2.217.0" /* TRIPLO9_BATUTA_2026_12_27: 24/24 poses bt9_* do Batuta '
        'Mobile 0.337.0 em slot variante livre (rodolpho segue 187 PNG, ch=1), fit no canvas '
        'do slot sem LARG novo, Batuta 240->264, sem tocar levas anteriores nem tick/caixa; '
        'ressalva poses largas menores no slot; Jhonatan fora; local sem subir, nao pronto */ /* 2.216.0', 1)
    n = s.count('"2.216.0"')
    s = s.replace('"2.216.0"', '"2.217.0"')
    main.write_text(s); print("r36s bump pinos", n)

main3 = BASE / "3ds/source/main.c"; s = main3.read_text()
if "TRIPLO9_BATUTA_2026_12_27" not in s:
    assert s.count('#define VERSAO_JOGO "0.320.0"') == 1
    s = s.replace('#define VERSAO_JOGO "0.320.0"',
        '#define VERSAO_JOGO "0.321.0" /* TRIPLO9_BATUTA_2026_12_27: 24 poses bt9_* do Batuta '
        'Mobile 0.337.0 SEM SLOT livre no atlas 3DS (0/24 aplicadas, atlas var/meio/f/extra '
        'esgotado, precisa atlas novo em frente propria), Batuta 240->264 no Mobile/R36S, '
        'sem tocar levas anteriores nem tick/caixa, gfx.zip inalterado; Jhonatan fora; '
        'local sem subir, nao pronto */ /* 0.320.0', 1)
    main3.write_text(s); print("3ds bump")
print("aplicadas r36s", len(aplicadas))
