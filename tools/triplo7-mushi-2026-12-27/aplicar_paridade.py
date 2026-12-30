#!/usr/bin/env python3
"""Paridade triplo7 Mushi: 3DS 24/24 em slot derivado mushi_f livre
(fit no canvas do slot, semantica aproximada declarada); R36S 24/24 em
slot variante livre (fit no canvas, sem LARG novo). Backup antes.
Bump 3DS 0.311->0.312, R36S 2.208->2.209. Idempotente."""
import json, shutil
from pathlib import Path
from PIL import Image

BASE = Path(__file__).resolve().parents[3]
MOB = BASE / "mobile"
R36 = BASE.parent / "r36s-ports/aquela-galera"
MAN = json.loads((Path(__file__).parent / "manifesto-assets.json").read_text())
POSES = [i["pose"] for i in MAN["poses"]]
# slots f livres conferidos contra backups triplo3-6 (24 exatos)
F_LIVRES = [30, 31, 32, 34, 37, 39, 40, 43, 44, 45, 46, 54,
            57, 58, 59, 159, 160, 161, 163, 164, 165, 166, 167, 168]
MAPA_R36 = {
 "entrada_saudacao_judo": "andar25_b", "taunt_chamando_mao": "taunt25_b",
 "vitoria_punho_alto": "vitoria15_b", "tonto_balanco": "tonto3_c",
 "derrota_joelhos": "agachar2_b", "andar_passo_guarda": "andar15_b",
 "andar_tras_guarda": "agachar15_c", "correr_inclinado": "correr15_b",
 "pular_subindo": "pular15_b", "rolamento_ombro": "esquiva2_c",
 "esquiva_saida": "dash2_b", "cair_costas": "hit15_b",
 "levantar_apoio": "levantar15_b", "rec_aerea_giro": "pular25_b",
 "max_carga": "especial15_b", "dash_frente_baixo": "dash3_b",
 "virar_passo": "idle15_b", "freada_derrapagem": "bloquear15_b",
 "rasteira_judo_prep": "chute_b", "chute_judo_prep": "chute15_b",
 "projecao_prep": "especial25_b", "empurrao_cd_prep": "soco_b",
 "contra_ataque_prep": "bloquear25_b", "queda_pesada_prep": "soco15_b",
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
for item, f in zip(MAN["poses"], F_LIVRES):
    pose = item["pose"]
    slot3 = f"mushi_f{f}.png"
    m3, c3 = fit(item, BASE / "3ds/gfx" / slot3, b3 / slot3)
    slotr = MAPA_R36[pose] + ".png"
    mr, cr = fit(item, R36 / "gamedata/sprites/mushi/skin1" / slotr, br / slotr)
    aplicadas.append({"pose": pose, "slot_3ds": slot3, "molde_3ds": m3,
                      "conteudo_3ds": c3, "slot_r36s": slotr,
                      "molde_r36s": mr, "conteudo_r36s": cr})
    print(pose, "->", slot3, m3, c3, "|", slotr, mr, cr)
(Path(__file__).parent / "paridade.json").write_text(
    json.dumps(aplicadas, ensure_ascii=False, indent=1), encoding="utf-8")

main3 = BASE / "3ds/source/main.c"; s = main3.read_text()
if "TRIPLO7_MUSHI_2026_12_27" not in s:
    assert s.count('#define VERSAO_JOGO "0.311.0"') == 1
    s = s.replace('#define VERSAO_JOGO "0.311.0"',
        '#define VERSAO_JOGO "0.312.0" /* TRIPLO7_MUSHI_2026_12_27: 24/24 poses mu7_* do Mushi '
        'Mobile 0.330.0 em slot derivado mushi_f livre (fit no canvas, semantica aproximada '
        'declarada), Mushi 192->216, sem tocar levas anteriores nem tick/caixa; '
        'Jhonatan fora; local sem subir, nao pronto */ /* 0.311.0', 1)
    main3.write_text(s); print("3ds bump 0.312.0")

main = R36 / "src/main.c"; s = main.read_text()
if "TRIPLO7_MUSHI_2026_12_27" not in s:
    assert s.count('#define VERSAO "2.208.0"') == 1
    s = s.replace('#define VERSAO "2.208.0"',
        '#define VERSAO "2.209.0" /* TRIPLO7_MUSHI_2026_12_27: 24/24 poses mu7_* do Mushi '
        'Mobile 0.330.0 em slot variante livre (mushi segue 187 PNG, ch=4), fit no canvas '
        'do slot sem LARG novo, Mushi 192->216, sem tocar levas anteriores nem tick/caixa; '
        'ressalva poses largas menores no slot; Jhonatan fora; local sem subir, nao pronto */ /* 2.208.0', 1)
    n = s.count('"2.208.0"')
    s = s.replace('"2.208.0"', '"2.209.0"')
    main.write_text(s); print("r36s bump pinos", n)
print("aplicadas", len(aplicadas))
