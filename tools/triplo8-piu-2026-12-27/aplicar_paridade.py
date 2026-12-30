#!/usr/bin/env python3
"""Paridade triplo8 Piu: R36S 24/24 em slot variante da familia
(backup antes, fit no canvas do slot, sem LARG novo); 3DS atlas
piu_f esgotado, 0/24 declarado pra atlas novo (precedente
triplo7 Piu/atlas extra depois). Bump 3DS 0.326->0.327,
R36S 2.219->2.220. Idempotente."""
import json, shutil
from pathlib import Path
from PIL import Image
BASE = Path(__file__).resolve().parents[3]
MOB = BASE / "mobile"
R36 = BASE.parent / "r36s-ports/aquela-galera"
MAN = json.loads((Path(__file__).parent / "manifesto-assets.json").read_text())
MAPA = {
 "esquiva_recua_chao": "esquiva_b", "tonto_maos_cabeca": "tonto_b",
 "cair_rolando_lado": "cair_b", "rolamento_saida_joelho": "esquiva3_b",
 "andar_tras_passo_longo": "andar3_b", "taunt_ritmo_aceno": "taunt_b",
 "max_aura_subindo": "especial_c", "vitoria_punho_alto": "vitoria_b",
 "chute_rodado_saida": "chute2_b", "rasteira_saida": "chute15_c",
 "chute_aereo_saida": "chute3_b", "empurrao_cd_saida": "especial2_b",
 "rodado_curto_saida": "dash_b", "rodado_forte_prep": "especial_b",
 "beat_final_prep": "especial15_c",
 "levantar_joelho_guarda": "levantar_b",
 "rodado_esforcado_saida": "dash2_c",
 "recuo_tropecando_saida": "dash3_c",
 "rec_aerea_abrindo": "pular_b", "derrota_caido_lado": "cair25_b",
 "soco_aereo_saida": "soco2_b", "impacto_guarda_recuo": "bloquear_b",
 "bloquear_passo_tras": "bloquear2_b", "agachar_guarda_baixa": "agachar_b",
}
destino = R36 / "gamedata/sprites/piu/skin1"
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
if "TRIPLO8_PIU_2026_12_27" not in s:
    assert s.count('#define VERSAO_JOGO "0.326.0"') == 1
    s = s.replace('#define VERSAO_JOGO "0.326.0"',
        '#define VERSAO_JOGO "0.327.0" /* TRIPLO8_PIU_2026_12_27: 0/24 poses p8_* do Piu '
        'Mobile 0.340.0 sem slot (atlas piu_f esgotado), precisa atlas novo em frente '
        'propria, declarado; Piu 216->240 no Mobile/R36S; Jhonatan fora; local sem subir, '
        'nao pronto */ /* 0.326.0', 1)
    main3.write_text(s); print("3ds bump 0.327.0 (0/24)")
main = R36 / "src/main.c"; s = main.read_text()
if "TRIPLO8_PIU_2026_12_27" not in s:
    assert s.count('#define VERSAO "2.219.0"') == 1
    s = s.replace('#define VERSAO "2.219.0"',
        '#define VERSAO "2.220.0" /* TRIPLO8_PIU_2026_12_27: 24/24 poses p8_* do Piu '
        'Mobile 0.340.0 em slot variante da familia (piu segue 187 PNG, ch=3), fit no canvas '
        'do slot sem LARG novo, Piu 216->240, sem tocar tick/caixa; ressalva poses largas '
        'menores no slot; Jhonatan fora; local sem subir, nao pronto */ /* 2.219.0', 1)
    n = s.count('"2.219.0"')
    s = s.replace('"2.219.0"', '"2.220.0"')
    main.write_text(s); print("r36s bump pinos", n)
print("aplicadas R36S", len(aplicadas), "3DS 0/24")
