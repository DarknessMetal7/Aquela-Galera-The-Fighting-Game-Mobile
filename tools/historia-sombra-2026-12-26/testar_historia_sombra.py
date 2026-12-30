#!/usr/bin/env python3
"""Teste host historia Sombra hs_* nas tres (2026-12-26).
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
POSES = ("chega_passo olha_lua bracos_cruzados capuz_ajeita garras_abrem vira_guarda aponta_garra garra_chamando cabeca_baixa_respira garra_peito olhar_lateral guarda_rival cruzado_respiro transformacao_inicio_cena respira_fundo garra_levantada passo_frente guarda_baixa transformacao_meio_cena recua_susto avanca_garra comemora_garras_altas alivio_cruzado acena_turma").split()
falhas = []


def chk(cond, msg):
    print(("OK  " if cond else "FALHA ") + msg)
    if not cond:
        falhas.append(msg)


kt = (MOB / "app/src/main/java/br/com/darknessmetal7"
      / "guigofighters/MainActivity.kt").read_text()
c3 = (DS / "source/main.c").read_text()
cr = (R36 / "src/main.c").read_text()

chk('"0.278.0"' in kt, "mobile 0.278.0")
chk("versionCode = 341" in (MOB / "app/build.gradle.kts")
    .read_text(), "mobile code341")
chk('"0.254.0"' in c3, "3ds 0.254.0")
chk('"2.155.0"' in cr, "r36s 2.155.0")

nus = MOB / "app/src/main/assets/sprites/sombra/skin1"
for pose in POSES:
    im = Image.open(nus / f"hs_{pose}.png").convert("RGBA")
    bb = im.getchannel("A").getbbox()
    chk(im.height == 520 and bb[3] >= 512,
        f"hs_{pose} canvas520 pes-base {im.size}")
chk(len(list(nus.glob("*.png"))) == 574, "sombra 574 sprites")
chk(not list((MOB / "app/src/main/assets/sprites/guigo/skin1")
             .glob("hs_*.png")), "darkness sem duplicar hs_*")
hashes = {hashlib.md5((nus / f"hs_{p}.png").read_bytes())
          .hexdigest() for p in POSES}
chk(len(hashes) == 24, "24 hs_* distintas entre si")

m = re.search(r"CLIP_HISTORIA_SOMBRA.*?listOf\((.*?)"
              r"\), loop = false\)", kt, re.S)
quadros = re.findall(r'QuadroAnim\("(hs_[a-z_]+)", 15\)',
                     m.group(1)) if m else []
chk(quadros == [f"hs_{p}" for p in POSES],
    f"clip historia sombra 24 quadros ordem ({len(quadros)})")
chk('"ASSOMBRADO" -> CLIP_HISTORIA_SOMBRA' in kt,
    "clipCena historia Sombra")
chk("idx == 0 || idx == 1 || idx == 2 || idx == 3 || idx == 4 || idx == 5 || idx == 6" in kt
    and "lider == 0 || lider == 1 || lider == 2 || lider == 3 || lider == 4 || lider == 5 || lider == 6" in kt
    and "prox == 0 || prox == 1 || prox == 2 || prox == 3 || prox == 4 || prox == 5" in kt
    and "endingIdx == 0 || endingIdx == 1 || endingIdx == 2 || endingIdx == 3 || endingIdx == 4 || endingIdx == 5" in kt,
    "inicio/interludio-lider/final sombra mobile (prox chefao fora)")
chk("fatorPoseHS20261226(pose)" in kt
    and "POSES_PRELOAD_HISTORIA_SOMBRA" in kt,
    "fatorPose/preload hs_*")
# textos intactos: nenhuma fala nova da frente
chk("hs_" not in kt.split("HISTORIA_INICIO_TXT")[1][:2000]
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
chk(len(zips) == 63 and total == 6019,
    f"zips mobile 63 partes/{total} sprites")
iguais = all(conteudo.get(f"sprites/sombra/skin1/hs_{p}.png")
             == hashlib.md5((nus / f"hs_{p}.png")
                            .read_bytes()).hexdigest()
             for p in POSES)
chk(iguais, "hs_* nos zips byte a byte")
wf = (MOB / ".github/workflows/build.yml").read_text()
chk("6019" in wf and "-ne 63" in wf, "workflow mobile 63/6019")

# 3DS: manifesto 24, slots imagem confere, clip tokens ordem
man3 = json.loads((DS / "tools/historia-sombra-paridade-"
                   "2026-12-26.json").read_text())
chk(man3["total"] == 24, "manifesto 3ds 24")
for reg in man3["slots"].values():
    atual = hashlib.md5((DS / "gfx" / reg["arquivo"])
                        .read_bytes()).hexdigest()
    chk(atual == reg["depois"], f"3ds slot {reg['slot']} imagem")
m3 = re.search(r"CLIP_CENA_HISTORIA_SOMBRA\[24\]=\{(.*?)\};",
               c3, re.S)
toks3 = re.findall(r"CQ\((FR_[A-Z0-9_]+),15,", m3.group(1)) \
    if m3 else []
esperado3 = [man3["slots"][f"sombra/{r}"]["token"] for r in
             ("sombra_var19 sombra_var20 sombra_var21 sombra_var22 "
              "sombra_var24 sombra_var25 sombra_var26 sombra_var27 "
              "sombra_var28 sombra_var32 sombra_var33 sombra_var34 "
              "sombra_var37 sombra_var38 sombra_var39 sombra_var41 "
              "sombra_var42 sombra_var47 sombra_var48 sombra_var49 "
              "sombra_var51 sombra_var53 meio_sombra_15 "
              "meio_sombra_16").split()]
chk(toks3 == esperado3, f"clip 3ds 24 tokens ordem ({len(toks3)})")
chk("tipo==CENA_HISTORIA&&quem==6" in c3
    and "endingQuem==0||endingQuem==1||endingQuem==2||endingQuem==3||endingQuem==4||endingQuem==5||endingQuem==6" in c3
    and "prox==0||prox==1||prox==2||prox==3||prox==4||prox==5" in c3, "wiring historia sombra 3ds")
# gfx.zip integro e pinos
rem = (DS / "tools/remontar_gfx.py").read_text()
dados = (DS / "gfx.zip").read_bytes()
chk(hashlib.sha256(dados).hexdigest() in rem
    and str(len(dados)) in rem, "gfx.zip pino sha/tamanho")
with zipfile.ZipFile(DS / "gfx.zip") as zz:
    chk(len(zz.namelist()) == 1962, "gfx.zip 1962 entradas")
    chk(zz.testzip() is None, "gfx.zip integro")

# R36S: manifesto 24, slots, clip, LARG, zips
manr = json.loads((R36 / "tools/historia-sombra-paridade-"
                   "2026-12-26.json").read_text())
chk(manr["total"] == 24, "manifesto r36s 24")
dst = R36 / "gamedata/sprites/sombra/skin1"
for reg in manr["slots"].values():
    atual = hashlib.md5((dst / reg["arquivo"])
                        .read_bytes()).hexdigest()
    chk(atual == reg["depois"], f"r36s slot {reg['slot']} imagem")
chk(len(list(dst.glob("*.png"))) == 187, "sombra r36s 187 png")
mr = re.search(r"CENA_HISTORIA_SOMBRA\[24\]=\{(.*?)\};", cr, re.S)
toksr = re.findall(r"POSE_[A-Z0-9_]+", mr.group(1)) if mr else []
chk(len(toksr) == 24, f"clip r36s 24 tokens ({len(toksr)})")
chk("escuro==1?CENA_HISTORIA_SOMBRA:ch==5?CENA_HISTORIA_ALEX:ch==4?CENA_HISTORIA_MUSHI" in cr
    and "chBase==0||chBase==1||chBase==2||chBase==3||chBase==4||chBase==5" in cr
    and "cena>=21&&cena<=32" in cr, "wiring historia sombra r36s + mushi ch4")
bloco = re.search(r"LARG_POSE_LARGA\[\]\[3\] = \{(.*?)\};",
                  cr, re.S).group(1)
chk(len(re.findall(r"\{\d+,\d+,\d+\}", bloco)) == 239,
    "LARG_POSE_LARGA 239")
partes = sorted((R36 / "tools").glob("sprites-sombra-parte*.zip"))
tot_r = sum(len(zipfile.ZipFile(z).namelist()) for z in partes)
chk(tot_r == 187, f"zips r36s sombra {tot_r} png")

# Jhonatan fora / sem duplicar sombra nas tres (codigo)
chk("CLIP_HISTORIA_SOMBRA" in kt
    and "CENA_HISTORIA&&quem==8" not in c3,
    "jhonatan fora do clip")

chk("idx == 6 && !sombraLiberado()" in kt, "trava sombra mobile intacta")
chk("escolha==IDX_ASSOMBRADO&&!sombraLiberado()" in c3, "trava sombra 3ds intacta")
print(f"\n{'FALHAS: ' + str(falhas) if falhas else 'TUDO OK'}")
raise SystemExit(1 if falhas else 0)
