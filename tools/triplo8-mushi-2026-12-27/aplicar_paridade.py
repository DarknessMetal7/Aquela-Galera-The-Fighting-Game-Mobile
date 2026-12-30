#!/usr/bin/env python3
"""Paridade triplo8 Mushi: R36S 24/24 em slot variante da familia
(backup antes, fit no canvas do slot, sem LARG novo); 3DS atlas
mushi_f esgotado, 0/24 declarado pra atlas novo (precedente
triplo7 Mushi/atlas extra depois). Bump 3DS 0.326->0.327,
R36S 2.219->2.220. Idempotente."""
import json, shutil
from pathlib import Path
from PIL import Image
BASE = Path(__file__).resolve().parents[3]
MOB = BASE / "mobile"
R36 = BASE.parent / "r36s-ports/aquela-galera"
MAN = json.loads((Path(__file__).parent / "manifesto-assets.json").read_text())
MAPA = {
 "esquiva_recua": "esquiva_c", "tonto_cambaleia": "tonto_c",
 "cair_rolando": "cair_c", "rolamento_saida": "esquiva3_c",
 "andar_tras_passo": "andar3_b", "taunt_provoca": "taunt_c",
 "max_explosao": "especial_c", "vitoria_bracos": "vitoria2_b",
 "rasteira_saida": "chute2_b", "chute_aereo_saida": "chute3_b",
 "empurrao_saida": "soco_c", "projecao_saida": "especial2_b",
 "contra_saida": "bloquear_c", "queda_saida": "soco25_b",
 "levantar_giro": "levantar25_b", "avanco_agarrao_saida": "dash_b",
 "postura_recuo_passo": "bloquear2_c", "rec_aerea_queda": "pular2_b",
 "derrota_deitado": "cair25_c", "judo_longe_saida": "especial15_c",
 "impacto_guarda_recua": "bloquear15_c", "bloquear_firme": "bloquear_d",
 "agachar_guarda": "agachar_c", "palma_saida": "soco15_b",
}
destino = R36 / "gamedata/sprites/mushi/skin1"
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
    conteudo = im.crop(im.getbbox())
    esc = min(molde.width / conteudo.width, molde.height / conteudo.height)
    nw, nh = max(1, round(conteudo.width * esc)), max(1, round(conteudo.height * esc))
    red = conteudo.resize((nw, nh), Image.LANCZOS)
    canvas = Image.new("RGBA", molde.size, (0, 0, 0, 0))
    canvas.paste(red, ((molde.width - nw) // 2, molde.height - nh), red)
    canvas.save(alvo, optimize=True)
    aplicadas.append({"pose": pose, "slot_r36s": slot, "molde": list(molde.size),
                      "conteudo": [nw, nh], "slot_3ds": None})
    print(pose, "->", slot, molde.size, (nw, nh))
(Path(__file__).parent / "paridade.json").write_text(
    json.dumps(aplicadas, ensure_ascii=False, indent=1), encoding="utf-8")
main3 = BASE / "3ds/source/main.c"; s = main3.read_text()
if "TRIPLO8_MUSHI_2026_12_27" not in s:
    assert s.count('#define VERSAO_JOGO "0.328.0"') == 1
    s = s.replace('#define VERSAO_JOGO "0.328.0"',
        '#define VERSAO_JOGO "0.329.0" /* TRIPLO8_MUSHI_2026_12_27: 0/24 poses mu8_* do Mushi '
        'Mobile 0.341.0 sem slot (atlas mushi_f esgotado), precisa atlas novo em frente '
        'propria, declarado; Mushi 216->240 no Mobile/R36S; Jhonatan fora; local sem subir, '
        'nao pronto */ /* 0.328.0', 1)
    main3.write_text(s); print("3ds bump 0.329.0 (0/24)")
main = R36 / "src/main.c"; s = main.read_text()
if "TRIPLO8_MUSHI_2026_12_27" not in s:
    assert s.count('#define VERSAO "2.220.0"') == 1
    s = s.replace('#define VERSAO "2.220.0"',
        '#define VERSAO "2.221.0" /* TRIPLO8_MUSHI_2026_12_27: 24/24 poses mu8_* do Mushi '
        'Mobile 0.341.0 em slot variante da familia (mushi segue 187 PNG, ch=4), fit no canvas '
        'do slot sem LARG novo, Mushi 216->240, sem tocar tick/caixa; ressalva poses largas '
        'menores no slot; Jhonatan fora; local sem subir, nao pronto */ /* 2.220.0', 1)
    n = s.count('"2.220.0"')
    s = s.replace('"2.220.0"', '"2.221.0"')
    main.write_text(s); print("r36s bump pinos", n)
print("aplicadas R36S", len(aplicadas), "3DS 0/24")
