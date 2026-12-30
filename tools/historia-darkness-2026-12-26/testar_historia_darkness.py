#!/usr/bin/env python3
"""Teste host Frente 3 (2026-12-26): historia Darkness h_* +
paridade textual nas tres. Nao e aparelho/CI."""
import hashlib
import json
import re
import zipfile
from pathlib import Path

from PIL import Image

RAIZ = Path.home() / "workspace"
MOB = RAIZ / "jogo-luta-3ds/mobile"
DS = RAIZ / "jogo-luta-3ds/3ds"
R36 = RAIZ / "r36s-ports/aquela-galera"
POSES = ("chega_passo olha_lua bracos_cruzados estala_dedos "
         "garras_abrem vira_guarda aponta_garra espera_cruzado "
         "cabeca_baixa_pensa garra_peito olhar_lateral "
         "guarda_rival cruzado_perfeito estala_ansioso "
         "respira_fundo garra_levantada passo_frente "
         "guarda_baixa garra_escuridao recua_susto "
         "avanca_garra comemora_garra_alta alivio_cruzado "
         "acena_turma").split()
falhas = []


def chk(cond, msg):
    print(("OK  " if cond else "FALHA ") + msg)
    if not cond:
        falhas.append(msg)


kt = (MOB / "app/src/main/java/br/com/darknessmetal7"
      / "guigofighters/MainActivity.kt").read_text()
c3 = (DS / "source/main.c").read_text()
cr = (R36 / "src/main.c").read_text()

# versoes
chk('"0.264.0"' in kt, "mobile 0.264.0")
chk('versionCode = 327' in (MOB / "app/build.gradle.kts")
    .read_text(), "mobile code327")
chk('"0.240.0"' in c3, "3ds 0.240.0")
chk('"2.141.0"' in cr and 'strcmp(VERSAO,"2.140.0")' not in cr,
    "r36s 2.141.0 sem pino velho")

# poses mobile: arquivo, canvas 520, pes na base, sem chroma
guigo = MOB / "app/src/main/assets/sprites/guigo/skin1"
for pose in POSES:
    p = guigo / f"h_{pose}.png"
    im = Image.open(p).convert("RGBA")
    bb = im.getchannel("A").getbbox()
    chk(im.height == 520 and bb[3] >= 512,
        f"h_{pose} canvas520 pes-base {im.size} bb={bb}")
chk(len(list(guigo.glob("*.png"))) == 634, "guigo 634 sprites")
chk(not list((MOB / "app/src/main/assets/sprites/sombra/skin1")
             .glob("h_*.png")), "sombra sem duplicar h_*")

# clip mobile 24x15 sem hit + wiring cena
m = re.search(r"CLIP_HISTORIA_DARKNESS.*?listOf\((.*?)"
              r"\), loop = false\)", kt, re.S)
quadros = re.findall(r'QuadroAnim\("(h_[a-z_]+)", 15\)',
                     m.group(1)) if m else []
chk(quadros == [f"h_{p}" for p in POSES],
    f"clip historia 24 quadros ordem ({len(quadros)})")
chk('"historia" -> if (LUTADORES[idx].nome == "DARKNESS")'
    in kt, "clipCena historia so Darkness")
chk('desenharClipCena(c, idx, "historia"' in kt
    and 'if (lider == 0) "historia"' in kt
    and 'if (prox == 0) desenharClipCena(c, prox, "historia"'
    in kt, "historia inicio/interludio mobile")
chk(kt.count('"historia"') >= 6, "final campeao historia mobile")
chk("fatorPoseH20261226(pose)" in kt
    and "POSES_PRELOAD_HISTORIA" in kt, "fatorPose/preload h_*")

# zips mobile byte a byte + workflow
zips = sorted((MOB / "tools").glob("sprites-*-parte*.zip"))
total, conteudo = 0, {}
for z in zips:
    with zipfile.ZipFile(z) as zz:
        total += len(zz.namelist())
        for n in zz.namelist():
            if "/h_" in n:
                conteudo[n] = zz.read(n)
chk(len(zips) == 57 and total == 5683,
    f"workflow zips 57/5683 ({len(zips)}/{total})")
for pose in POSES:
    rel = f"sprites/guigo/skin1/h_{pose}.png"
    chk(conteudo.get(rel) == (guigo / f"h_{pose}.png")
        .read_bytes(), f"zip byte a byte h_{pose}")
wf = (MOB / ".github/workflows/build.yml").read_text()
chk("esperado: 57" in wf and "esperado: 5683" in wf
    and "Darkness 634 PNGs" in wf, "workflow contagens")

# 3DS/R36S slots manifesto hash + clip cena
for base, nome in ((DS, "3ds"), (R36, "r36s")):
    man = json.loads((base / "tools"
                      / "historia-darkness-paridade-2026-12-26.json")
                     .read_text())
    chk(man["total"] == 24, f"{nome} manifesto 24")
    for chave, reg in man["slots"].items():
        arq = (DS / "gfx" / reg["arquivo"]) if nome == "3ds" \
            else (R36 / "gamedata/sprites/guigo/skin1"
                  / reg["arquivo"])
        chk(hashlib.md5(arq.read_bytes()).hexdigest()
            == reg["depois"], f"{nome} slot {reg['slot']} hash")
chk("CLIP_CENA_HISTORIA_DARK[24]" in c3
    and c3.count("CENA_HISTORIA") >= 6, "3ds CENA_HISTORIA")
chk("CENA_HISTORIA_DARK[24]" in cr
    and cr.count("CENA_HISTORIA") >= 6, "r36s CENA_HISTORIA")
chk("sizeof(LARG_POSE_LARGA)/sizeof(LARG_POSE_LARGA[0])!=169"
    in cr, "r36s LARG 169")
rem = (DS / "tools/remontar_gfx.py").read_text()
dados = (DS / "gfx.zip").read_bytes()
chk(f"TAMANHO_ESPERADO = {len(dados)}" in rem
    and hashlib.sha256(dados).hexdigest() in rem,
    "3ds gfx.zip pinos remontar")

# paridade falas final: mobile == 3ds == r36s (textos)
falas = ["A gente conseguiu,", "Metal demais!",
         "Death metal, punk", "Você mandou bem",
         "Girei tudo...", "Ele girou, girou",
         "Rimei, rodei e venci...", "Ele tropeçou e ainda",
         "Falei, dramatizei e", "Ele falou tanto que",
         "Foi fácil, juro!", "A gente concorda,",
         "Diagnóstico feito.", "Seco, mas ajudou",
         "Turno completo,", "Esse abraço de obra",
         "Falei, cutuquei, falei", "Ele não para de falar...",
         "Passo, ritmo e vitória", "Mandou bem demais,",
         "Acelerei até o fim", "Ele veio tão rápido",
         "Ele copiou a gente..."]
for f in falas:
    chk(f in kt and f in c3 and f in cr, f"fala final igual: {f}")
chk("A sombra caiu, parceiro!" not in cr
    and "Qua?! Show pra comemorar!" not in cr,
    "r36s falas divergentes removidas")
chk("balaoFala2" in cr, "r36s balao 2 linhas")

# intro falas canonicas nas tres; divergentes fora
for f in ['"Alex, calma!"', '"Eita!"', '"Carregando..."',
          '"Qua?!"']:
    chk(f in kt and f in c3 and f in cr, f"intro fala {f}")
chk("Calma... já giro." not in c3
    and "Ele tá estranho..." not in cr
    and '"Mushi!!"' not in kt, "intro divergentes removidas")

# verso card honesto nas tres
chk("ilustração aplicada · aguardando veredito" in kt
    and "ilustração aplicada · aguardando veredito" in c3
    and "ILUSTRAÇÃO APLICADA, AGUARDANDO VEREDITO" in cr,
    "verso card aguardando veredito")
chk("ilustração nível folha pendente" not in c3
    and "ILUSTRAÇÃO NÍVEL FOLHA PENDENTE" not in cr,
    "verso pendente removido")

# textos historia intactos (resumo card, sem fala PROPOSTA)
for f in ["passar por mim primeiro", "Não vou fingir",
          "Fala menos", "copiar o peso", "guardando a porta"]:
    chk(f not in kt and f not in c3 and f not in cr,
        f"sem fala proposta: {f}")

print(f"\nFALHAS: {len(falhas)}")
raise SystemExit(1 if falhas else 0)
