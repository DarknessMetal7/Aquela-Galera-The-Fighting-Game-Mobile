#!/usr/bin/env python3
"""Paridade triplo8 Nuscas: R36S 24/24 em slot variante da familia
(backup antes, fit no canvas do slot, sem LARG novo); 3DS atlas
nuscas_f esgotado 82/82, 0/24 declarado pra atlas novo (precedente
triplo7 Alex/atlas extra depois). Bump 3DS 0.322->0.323,
R36S 2.217->2.218. Idempotente."""
import json, shutil
from pathlib import Path
from PIL import Image
BASE = Path(__file__).resolve().parents[3]
MOB = BASE / "mobile"
R36 = BASE.parent / "r36s-ports/aquela-galera"
MAN = json.loads((Path(__file__).parent / "manifesto-assets.json").read_text())
MAPA = {
 "esquiva_recua_baixo": "esquiva_b", "tonto_cabeca_rodando": "tonto_b",
 "cair_rolando_chao": "cair_b", "rolamento_saida_guarda": "esquiva_c",
 "andar_tras_passo_longo": "andar_b", "taunt_samambaia_aceno": "taunt_b",
 "max_aura_subindo": "especial_c", "vitoria_bracos_abertos": "vitoria_b",
 "giro_muda_lado_prep": "especial2_b", "rasteira_saida": "chute_b",
 "chute_aereo_saida": "chute2_c", "empurrao_cd_saida": "soco_c",
 "giro_troca_lado_prep": "dash3_b",
 "chute_rodado_forte_prep": "chute3_b",
 "giro_samambaia_total_prep": "especial15_c",
 "levantar_joelho_guarda": "levantar_b",
 "giro_avancando_saida": "correr_b", "giro_recuo_saida": "agachar2_b",
 "rec_aerea_abrindo": "pular_b", "derrota_caido_lado": "cair_c",
 "soco_aereo_saida": "soco_b", "impacto_guarda_recuo": "bloquear15_b",
 "bloquear_passo_tras": "bloquear_b", "agachar_guarda_baixa": "agachar15_c",
}
destino = R36 / "gamedata/sprites/nuscas/skin1"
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
if "TRIPLO8_NUSCAS_2026_12_27" not in s:
    assert s.count('#define VERSAO_JOGO "0.322.0"') == 1
    s = s.replace('#define VERSAO_JOGO "0.322.0"',
        '#define VERSAO_JOGO "0.323.0" /* TRIPLO8_NUSCAS_2026_12_27: 0/24 poses n8_* do Nuscas '
        'Mobile 0.338.0 sem slot (atlas nuscas_f esgotado 82/82), precisa atlas novo em frente '
        'propria, declarado; Nuscas 216->240 no Mobile/R36S; Jhonatan fora; local sem subir, '
        'nao pronto */ /* 0.322.0', 1)
    main3.write_text(s); print("3ds bump 0.323.0 (0/24)")
main = R36 / "src/main.c"; s = main.read_text()
if "TRIPLO8_NUSCAS_2026_12_27" not in s:
    assert s.count('#define VERSAO "2.217.0"') == 1
    s = s.replace('#define VERSAO "2.217.0"',
        '#define VERSAO "2.218.0" /* TRIPLO8_NUSCAS_2026_12_27: 24/24 poses n8_* do Nuscas '
        'Mobile 0.338.0 em slot variante da familia (nuscas segue 187 PNG, ch=2), fit no canvas '
        'do slot sem LARG novo, Nuscas 216->240, sem tocar tick/caixa; ressalva poses largas '
        'menores no slot; Jhonatan fora; local sem subir, nao pronto */ /* 2.217.0', 1)
    n = s.count('"2.217.0"')
    s = s.replace('"2.217.0"', '"2.218.0"')
    main.write_text(s); print("r36s bump pinos", n)
print("aplicadas R36S", len(aplicadas), "3DS 0/24")
