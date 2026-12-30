#!/usr/bin/env python3
"""Teste host historia Batuta hb_* nas tres (2026-12-26).
Nao e aparelho/CI. Local, sem subir, 60%/faltam 40%."""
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
POSES = ("chega_passo olha_cima bracos_cruzados estala_pescoco "
         "punhos_batem vira_guarda aponta_rival mao_chamando "
         "cabeca_baixa_respira punho_peito olhar_lateral "
         "guarda_rival cruzado_respiro esfrega_punhos "
         "respira_fundo punho_levantado passo_frente "
         "guarda_baixa sismico_prep_cena recua_susto "
         "avanca_punho comemora_punhos_altos "
         "alivio_maos_joelhos acena_turma").split()
falhas = []


def chk(cond, msg):
    print(("OK  " if cond else "FALHA ") + msg)
    if not cond:
        falhas.append(msg)


kt = (MOB / "app/src/main/java/br/com/darknessmetal7"
      / "guigofighters/MainActivity.kt").read_text()
c3 = (DS / "source/main.c").read_text()
cr = (R36 / "src/main.c").read_text()

chk('"0.265.0"' in kt, "mobile 0.265.0")
chk("versionCode = 328" in (MOB / "app/build.gradle.kts")
    .read_text(), "mobile code328")
chk('"0.241.0"' in c3, "3ds 0.241.0")
chk('"2.142.0"' in cr, "r36s 2.142.0")

rod = MOB / "app/src/main/assets/sprites/rodolpho/skin1"
for pose in POSES:
    im = Image.open(rod / f"hb_{pose}.png").convert("RGBA")
    bb = im.getchannel("A").getbbox()
    chk(im.height == 520 and bb[3] >= 512,
        f"hb_{pose} canvas520 pes-base {im.size}")
chk(len(list(rod.glob("*.png"))) == 651, "rodolpho 651 sprites")
chk(not list((MOB / "app/src/main/assets/sprites/sombra/skin1")
             .glob("hb_*.png")), "sombra sem duplicar hb_*")
hashes = {hashlib.md5((rod / f"hb_{p}.png").read_bytes())
          .hexdigest() for p in POSES}
chk(len(hashes) == 24, "24 hb_* distintas entre si")

m = re.search(r"CLIP_HISTORIA_BATUTA.*?listOf\((.*?)"
              r"\), loop = false\)", kt, re.S)
quadros = re.findall(r'QuadroAnim\("(hb_[a-z_]+)", 15\)',
                     m.group(1)) if m else []
chk(quadros == [f"hb_{p}" for p in POSES],
    f"clip historia batuta 24 quadros ordem ({len(quadros)})")
chk('"BATUTA" -> CLIP_HISTORIA_BATUTA' in kt,
    "clipCena historia Batuta")
chk("idx == 0 || idx == 1" in kt
    and "lider == 0 || lider == 1" in kt
    and "prox == 0 || prox == 1" in kt
    and "endingIdx == 0 || endingIdx == 1" in kt,
    "inicio/interludio/final batuta mobile")
chk("fatorPoseHB20261226(pose)" in kt
    and "POSES_PRELOAD_HISTORIA_BATUTA" in kt,
    "fatorPose/preload hb_*")
# textos intactos: nenhuma fala nova da frente
chk("hb_" not in kt.split("HISTORIA_INICIO_TXT")[1][:2000]
    if "HISTORIA_INICIO_TXT" in kt else True,
    "sem fala nova em HISTORIA_INICIO_TXT")

zips = sorted((MOB / "tools").glob("sprites-*-parte*.zip"))
total, conteudo = 0, {}
for z in zips:
    with zipfile.ZipFile(z) as zz:
        total += len(zz.namelist())
        for nome in zz.namelist():
            conteudo[nome] = hashlib.md5(
                zz.read(nome)).hexdigest()
chk(len(zips) == 58 and total == 5707,
    f"zips mobile 58 partes/{total} sprites")
iguais = all(conteudo.get(f"sprites/rodolpho/skin1/hb_{p}.png")
             == hashlib.md5((rod / f"hb_{p}.png")
                            .read_bytes()).hexdigest()
             for p in POSES)
chk(iguais, "hb_* nos zips byte a byte")
wf = (MOB / ".github/workflows/build.yml").read_text()
chk("5707" in wf and "-ne 58" in wf, "workflow mobile 58/5707")

# 3DS: manifesto 24, slots imagem confere, clip tokens ordem
man3 = json.loads((DS / "tools/historia-batuta-paridade-"
                   "2026-12-26.json").read_text())
chk(man3["total"] == 24, "manifesto 3ds 24")
for reg in man3["slots"].values():
    atual = hashlib.md5((DS / "gfx" / reg["arquivo"])
                        .read_bytes()).hexdigest()
    chk(atual == reg["depois"], f"3ds slot {reg['slot']} imagem")
m3 = re.search(r"CLIP_CENA_HISTORIA_BATUTA\[24\]=\{(.*?)\};",
               c3, re.S)
toks3 = re.findall(r"CQ\((FR_[A-Z0-9_]+),15,", m3.group(1)) \
    if m3 else []
esperado3 = [man3["slots"][f"rodolpho/{r}"]["token"] for r in
             ("batuta_f32 batuta_f31 batuta_f46 batuta_f57 "
              "batuta_f44 batuta_f30 batuta_f37 batuta_f39 "
              "batuta_f59 batuta_f45 batuta_f161 batuta_f163 "
              "batuta_f160 batuta_f54 batuta_f164 batuta_f168 "
              "batuta_f34 batuta_f165 batuta_f159 batuta_f166 "
              "batuta_f167 batuta_f58 batuta_f43 "
              "batuta_f40").split()]
chk(toks3 == esperado3, f"clip 3ds 24 tokens ordem ({len(toks3)})")
chk("tipo==CENA_HISTORIA&&quem==1" in c3
    and "endingQuem==0||endingQuem==1" in c3
    and "prox==0||prox==1" in c3, "wiring historia batuta 3ds")
# gfx.zip integro e pinos
rem = (DS / "tools/remontar_gfx.py").read_text()
dados = (DS / "gfx.zip").read_bytes()
chk(hashlib.sha256(dados).hexdigest() in rem
    and str(len(dados)) in rem, "gfx.zip pino sha/tamanho")
with zipfile.ZipFile(DS / "gfx.zip") as zz:
    chk(len(zz.namelist()) == 1962, "gfx.zip 1962 entradas")
    chk(zz.testzip() is None, "gfx.zip integro")

# R36S: manifesto 24, slots, clip, LARG, zips
manr = json.loads((R36 / "tools/historia-batuta-paridade-"
                   "2026-12-26.json").read_text())
chk(manr["total"] == 24, "manifesto r36s 24")
dst = R36 / "gamedata/sprites/rodolpho/skin1"
for reg in manr["slots"].values():
    atual = hashlib.md5((dst / reg["arquivo"])
                        .read_bytes()).hexdigest()
    chk(atual == reg["depois"], f"r36s slot {reg['slot']} imagem")
chk(len(list(dst.glob("*.png"))) == 187, "rodolpho r36s 187 png")
mr = re.search(r"CENA_HISTORIA_BATUTA\[24\]=\{(.*?)\};", cr, re.S)
toksr = re.findall(r"POSE_[A-Z0-9_]+", mr.group(1)) if mr else []
chk(len(toksr) == 24, f"clip r36s 24 tokens ({len(toksr)})")
chk("CENA_HISTORIA_BATUTA:CENA_HISTORIA_DARK" in cr
    and "chBase==0||chBase==1" in cr
    and "cena>=21&&cena<=24" in cr, "wiring historia batuta r36s")
bloco = re.search(r"LARG_POSE_LARGA\[\]\[3\] = \{(.*?)\};",
                  cr, re.S).group(1)
chk(len(re.findall(r"\{\d+,\d+,\d+\}", bloco)) == 173,
    "LARG_POSE_LARGA 173")
partes = sorted((R36 / "tools").glob("sprites-rodolpho-parte*.zip"))
tot_r = sum(len(zipfile.ZipFile(z).namelist()) for z in partes)
chk(tot_r == 187, f"zips r36s rodolpho {tot_r} png")

# Jhonatan fora / sem duplicar sombra nas tres (codigo)
chk("CLIP_HISTORIA_BATUTA" in kt
    and "CENA_HISTORIA&&quem==8" not in c3,
    "jhonatan fora do clip")

print(f"\n{'FALHAS: ' + str(falhas) if falhas else 'TUDO OK'}")
raise SystemExit(1 if falhas else 0)
