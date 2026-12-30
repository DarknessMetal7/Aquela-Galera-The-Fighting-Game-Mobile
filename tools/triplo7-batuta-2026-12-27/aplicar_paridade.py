#!/usr/bin/env python3
"""Paridade triplo7 Batuta: R36S 24/24 em slot variante livre (backup antes,
fit no canvas do slot, pes na base, sem LARG novo); 3DS atlas esgotado
0/24 declarado (precedente Sombra triplo5). Bump versoes. Idempotente."""
import json, shutil
from pathlib import Path
from PIL import Image

BASE = Path(__file__).resolve().parents[3]
MOB = BASE / "mobile"
R36 = BASE.parent / "r36s-ports/aquela-galera"
MAN = json.loads((Path(__file__).parent / "manifesto-assets.json").read_text())
MAPA = {
 "entrada_estalando_dedos": "idle15_b", "taunt_chamando": "taunt2",
 "vitoria_punhos_ceu": "especial25_b", "tonto_bambaleia": "tonto3",
 "derrota_ajoelha": "cair25", "andar_passo": "andar15_b",
 "andar_tras_passo": "andar25_b", "correr_passada": "correr15_b",
 "pular_subindo": "pular15_b", "rolamento_meio": "agachar15_c",
 "esquiva_recuo": "esquiva2_c", "cair_costas": "hit25_b",
 "levantar_mao_chao": "levantar15_b", "rec_aerea_pouso": "pular25_b",
 "max_carga_aura": "especial15_b", "dash_frente_passo": "dash2_b",
 "virar_passo": "dash3_b", "freada_poeira": "agachar2_b",
 "ombrada_prep": "bloquear15_b", "onda_prep_palmas": "especial_b",
 "sismico_prep_alto": "soco_b", "chute_pesado_prep": "chute15_b",
 "soco_pesado_prep": "soco15_b", "especial_saida": "soco25_b",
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

# bump R36S 2.191.0 -> 2.192.0 (pinos)
main = R36 / "src/main.c"; s = main.read_text()
if "TRIPLO7_BATUTA_2026_12_27" not in s:
    assert s.count('#define VERSAO "2.191.0"') == 1
    s = s.replace('#define VERSAO "2.191.0"',
        '#define VERSAO "2.192.0" /* TRIPLO7_BATUTA_2026_12_27: 24/24 poses bt7_* do Batuta '
        'Mobile 0.315.0 em slot variante livre (rodolpho segue 187 PNG, ch=1), fit no canvas '
        'do slot sem LARG novo, Batuta 192->216, sem tocar levas anteriores nem tick/caixa; '
        'ressalva vitoria/virar/freada slot aproximado, poses largas menores no slot; '
        'Jhonatan fora; local sem subir, nao pronto */ /* 2.191.0', 1)
    n = s.count('"2.191.0"')
    s = s.replace('"2.191.0"', '"2.192.0"')
    main.write_text(s); print("r36s bump pinos", n)

# bump 3DS 0.290.0 -> 0.291.0 (atlas esgotado, 0/24)
main3 = BASE / "3ds/source/main.c"; s = main3.read_text()
if "TRIPLO7_BATUTA_2026_12_27" not in s:
    assert s.count('#define VERSAO_JOGO "0.290.0"') == 1
    s = s.replace('#define VERSAO_JOGO "0.290.0"',
        '#define VERSAO_JOGO "0.291.0" /* TRIPLO7_BATUTA_2026_12_27: 24 poses bt7_* do Batuta '
        'Mobile 0.315.0 SEM SLOT livre no atlas 3DS (0/24 aplicadas, atlas var/meio/f esgotado '
        'desde o triplo6, precisa atlas novo em frente propria), Batuta 192->216 no Mobile/R36S, '
        'sem tocar levas anteriores nem tick/caixa, gfx.zip inalterado; Jhonatan fora; '
        'local sem subir, nao pronto */ /* 0.290.0', 1)
    main3.write_text(s); print("3ds bump")
print("aplicadas r36s", len(aplicadas))
