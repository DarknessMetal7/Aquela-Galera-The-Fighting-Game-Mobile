#!/usr/bin/env python3
"""Paridade triplo8 Batuta: R36S 24/24 em slot variante livre (backup antes,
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
 "bloquear_antebracos": "bloquear25_b", "bloquear_agachado": "bloquear2_b",
 "agachar_mao_joelho": "agachar25_b", "impacto_guarda_recua": "bloquear15_c",
 "impacto_agachado_recua": "bloquear25_c", "apanhar_tronco": "hit15_b",
 "apanhar_aereo_caindo": "hit2_b", "soco_baixo_prep": "soco2_b",
 "rasteira_perna_chao": "chute25_b", "dash_tras_passo": "dash2_c",
 "virar_agachado_olhar": "virar2_b", "pouso_joelhos": "cair15_b",
 "pouso_agachado_mao_chao": "cair25_b", "entrar_guarda_passo": "idle25_b",
 "sair_guarda_relaxa": "idle2_b", "subir_guarda": "levantar25_b",
 "descer_agachando": "agachar25_c", "pre_pulo_agachado": "agachar2_c",
 "corrida_inicio_lanco": "correr2_b", "andar_inicio_passo": "andar2_b",
 "andar_fim_guarda": "andar3_b", "recuo_guarda_passo": "bloquear2_c",
 "agarrao_forte_prep": "especial2_b", "empurrao_cd_prep": "especial_c",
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
if "TRIPLO8_BATUTA_2026_12_27" not in s:
    assert s.count('#define VERSAO "2.204.0"') == 1
    s = s.replace('#define VERSAO "2.204.0"',
        '#define VERSAO "2.205.0" /* TRIPLO8_BATUTA_2026_12_27: 24/24 poses bt8_* do Batuta '
        'Mobile 0.326.0 em slot variante livre (rodolpho segue 187 PNG, ch=1), fit no canvas '
        'do slot sem LARG novo, Batuta 216->240, sem tocar levas anteriores nem tick/caixa; '
        'ressalva poses largas menores no slot; Jhonatan fora; local sem subir, nao pronto */ /* 2.204.0', 1)
    n = s.count('"2.204.0"')
    s = s.replace('"2.204.0"', '"2.205.0"')
    main.write_text(s); print("r36s bump pinos", n)

main3 = BASE / "3ds/source/main.c"; s = main3.read_text()
if "TRIPLO8_BATUTA_2026_12_27" not in s:
    assert s.count('#define VERSAO_JOGO "0.304.0"') == 1
    s = s.replace('#define VERSAO_JOGO "0.304.0"',
        '#define VERSAO_JOGO "0.305.0" /* TRIPLO8_BATUTA_2026_12_27: 24 poses bt8_* do Batuta '
        'Mobile 0.326.0 SEM SLOT livre no atlas 3DS (0/24 aplicadas, atlas var/meio/f/extra '
        'esgotado, precisa atlas novo em frente propria), Batuta 216->240 no Mobile/R36S, '
        'sem tocar levas anteriores nem tick/caixa, gfx.zip inalterado; Jhonatan fora; '
        'local sem subir, nao pronto */ /* 0.304.0', 1)
    main3.write_text(s); print("3ds bump")
print("aplicadas r36s", len(aplicadas))
