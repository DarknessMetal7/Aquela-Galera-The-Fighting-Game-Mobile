#!/usr/bin/env python3
"""Paridade triplo8 Sombra R36S: 24/24 em slot variante livre do sombra
(fit no canvas do slot, sem LARG novo, semantica aproximada declarada).
Backup antes. Bump R36S 2.221->2.222. Idempotente pelo backup.
3DS vai em atlas extra_sombra4 (gerar_atlas_extra_sombra3.py)."""
import json, shutil
from pathlib import Path
from PIL import Image

BASE = Path(__file__).resolve().parents[3]
MOB = BASE / "mobile"
R36 = BASE.parent / "r36s-ports/aquela-galera"
MAN = json.loads((Path(__file__).parent / "manifesto-assets.json").read_text())
POSES = [i["pose"] for i in MAN["poses"]]
MAPA_R36 = {
 "esquiva_manto_saida": "esquiva_c",
 "taunt_garras_cruzadas": "taunt_c",
 "vitoria_manto_aberto": "vitoria_b",
 "max_trevas_saida": "especial_c",
 "entrada_manto_erguendo": "idle_b",
 "andar_manto_arrastando": "andar_b",
 "correr_manto_baixo": "correr_b",
 "pular_descendo_manto": "pular_b",
 "apanhar_giro_manto": "hit_b",
 "apanhar_aereo_costas": "hit2_b",
 "bloquear_garras_cruzadas": "bloquear_b",
 "bloquear_agachado_manto": "bloquear2_b",
 "cair_rolando_manto": "cair15_c",
 "levantar_garras_chao": "levantar25_b",
 "rolamento_saida_manto": "esquiva3_b",
 "rec_aerea_manto_aberto": "pular2_b",
 "virar_defesa_manto": "virar_b",
 "freada_manto_chao": "dash_b",
 "pouso_corrida_manto": "agachar2_c",
 "pouso_agachado_manto": "agachar_c",
 "impacto_guarda_manto": "bloquear15_c",
 "derrota_manto_chao": "cair25_b",
 "sair_guarda_passo_manto": "bloquear2_c",
 "entrar_guarda_agachado_manto": "agachar25_c",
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
    mr, cr = fit(item, R36 / "gamedata/sprites/sombra/skin1" / slotr, br / slotr)
    aplicadas.append({"pose": pose, "slot_r36s": slotr,
                      "molde_r36s": mr, "conteudo_r36s": cr})
    print(pose, "->", slotr, mr, cr)
(Path(__file__).parent / "paridade.json").write_text(
    json.dumps(aplicadas, ensure_ascii=False, indent=1), encoding="utf-8")

main = R36 / "src/main.c"; s = main.read_text()
if "TRIPLO8_SOMBRA_2026_12_27" not in s:
    assert s.count('#define VERSAO "2.221.0"') == 1
    s = s.replace('#define VERSAO "2.221.0"',
        '#define VERSAO "2.222.0" /* TRIPLO8_SOMBRA_2026_12_27: 24/24 poses so8_* do Sombra '
        'Mobile 0.342.0 em slot variante da familia (sombra segue 187 PNG, ch=11), fit no canvas '
        'do slot sem LARG novo, Sombra 216->240, sem tocar levas anteriores nem tick/caixa; '
        'ressalva poses largas menores no slot; Jhonatan fora; local sem subir, nao pronto */ /* 2.221.0', 1)
    n = s.count('"2.221.0"')
    s = s.replace('"2.221.0"', '"2.222.0"')
    main.write_text(s); print("r36s bump pinos", n)
print("aplicadas", len(aplicadas))
