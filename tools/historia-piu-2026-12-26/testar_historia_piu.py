#!/usr/bin/env python3
"""Teste host historia Piu hp_* nas tres (2026-12-26).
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
POSES = ("chega_passo olha_cima bracos_cruzados ajeita_bone "
         "respira_calmo vira_guarda aponta_rival mao_chamando "
         "cabeca_baixa_respira mao_peito olhar_lateral "
         "guarda_rival cruzado_respiro esfrega_maos "
         "respira_fundo dedo_ceu passo_frente "
         "guarda_baixa beat_prep_cena recua_susto "
         "avanca_palma comemora_bracos_altos "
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

chk('"0.276.0"' in kt, "mobile 0.276.0")
chk("versionCode = 339" in (MOB / "app/build.gradle.kts")
    .read_text(), "mobile code339")
chk('"0.252.0"' in c3, "3ds 0.252.0")
chk('"2.153.0"' in cr, "r36s 2.153.0")

nus = MOB / "app/src/main/assets/sprites/piu/skin1"
for pose in POSES:
    im = Image.open(nus / f"hp_{pose}.png").convert("RGBA")
    bb = im.getchannel("A").getbbox()
    chk(im.height == 520 and bb[3] >= 512,
        f"hp_{pose} canvas520 pes-base {im.size}")
chk(len(list(nus.glob("*.png"))) == 607, "piu 607 sprites")
chk(not list((MOB / "app/src/main/assets/sprites/sombra/skin1")
             .glob("hp_*.png")), "sombra sem duplicar hp_*")
hashes = {hashlib.md5((nus / f"hp_{p}.png").read_bytes())
          .hexdigest() for p in POSES}
chk(len(hashes) == 24, "24 hp_* distintas entre si")

m = re.search(r"CLIP_HISTORIA_PIU.*?listOf\((.*?)"
              r"\), loop = false\)", kt, re.S)
quadros = re.findall(r'QuadroAnim\("(hp_[a-z_]+)", 15\)',
                     m.group(1)) if m else []
chk(quadros == [f"hp_{p}" for p in POSES],
    f"clip historia piu 24 quadros ordem ({len(quadros)})")
chk('"PIU" -> CLIP_HISTORIA_PIU' in kt,
    "clipCena historia Piu")
chk("idx == 0 || idx == 1 || idx == 2 || idx == 3 || idx == 5" in kt
    and "lider == 0 || lider == 1 || lider == 2 || lider == 3 || lider == 5" in kt
    and "prox == 0 || prox == 1 || prox == 2 || prox == 3 || prox == 5" in kt
    and "endingIdx == 0 || endingIdx == 1 || endingIdx == 2 || endingIdx == 3 || endingIdx == 5" in kt,
    "inicio/interludio/final piu mobile")
chk("fatorPoseHP20261226(pose)" in kt
    and "POSES_PRELOAD_HISTORIA_PIU" in kt,
    "fatorPose/preload hp_*")
# textos intactos: nenhuma fala nova da frente
chk("hp_" not in kt.split("HISTORIA_INICIO_TXT")[1][:2000]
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
chk(len(zips) == 62 and total == 5971,
    f"zips mobile 62 partes/{total} sprites")
iguais = all(conteudo.get(f"sprites/piu/skin1/hp_{p}.png")
             == hashlib.md5((nus / f"hp_{p}.png")
                            .read_bytes()).hexdigest()
             for p in POSES)
chk(iguais, "hp_* nos zips byte a byte")
wf = (MOB / ".github/workflows/build.yml").read_text()
chk("5971" in wf and "-ne 62" in wf, "workflow mobile 62/5971")

# 3DS: manifesto 24, slots imagem confere, clip tokens ordem
man3 = json.loads((DS / "tools/historia-piu-paridade-"
                   "2026-12-26.json").read_text())
chk(man3["total"] == 24, "manifesto 3ds 24")
for reg in man3["slots"].values():
    atual = hashlib.md5((DS / "gfx" / reg["arquivo"])
                        .read_bytes()).hexdigest()
    chk(atual == reg["depois"], f"3ds slot {reg['slot']} imagem")
m3 = re.search(r"CLIP_CENA_HISTORIA_PIU\[24\]=\{(.*?)\};",
               c3, re.S)
toks3 = re.findall(r"CQ\((FR_[A-Z0-9_]+),15,", m3.group(1)) \
    if m3 else []
esperado3 = [man3["slots"][f"piu/{r}"]["token"] for r in
             ("piu_f32 piu_f31 piu_f46 piu_f57 "
              "piu_f44 piu_f30 piu_f37 piu_f39 "
              "piu_f59 piu_f45 piu_f161 piu_f163 "
              "piu_f160 piu_f54 piu_f164 piu_f168 "
              "piu_f34 piu_f165 piu_f159 piu_f166 "
              "piu_f167 piu_f58 piu_f43 "
              "piu_f40").split()]
chk(toks3 == esperado3, f"clip 3ds 24 tokens ordem ({len(toks3)})")
chk("tipo==CENA_HISTORIA&&quem==3" in c3
    and "endingQuem==0||endingQuem==1||endingQuem==2||endingQuem==3||endingQuem==5" in c3
    and "prox==0||prox==1||prox==2||prox==3||prox==5" in c3, "wiring historia piu 3ds")
# gfx.zip integro e pinos
rem = (DS / "tools/remontar_gfx.py").read_text()
dados = (DS / "gfx.zip").read_bytes()
chk(hashlib.sha256(dados).hexdigest() in rem
    and str(len(dados)) in rem, "gfx.zip pino sha/tamanho")
with zipfile.ZipFile(DS / "gfx.zip") as zz:
    chk(len(zz.namelist()) == 1962, "gfx.zip 1962 entradas")
    chk(zz.testzip() is None, "gfx.zip integro")

# R36S: manifesto 24, slots, clip, LARG, zips
manr = json.loads((R36 / "tools/historia-piu-paridade-"
                   "2026-12-26.json").read_text())
chk(manr["total"] == 24, "manifesto r36s 24")
dst = R36 / "gamedata/sprites/piu/skin1"
for reg in manr["slots"].values():
    atual = hashlib.md5((dst / reg["arquivo"])
                        .read_bytes()).hexdigest()
    chk(atual == reg["depois"], f"r36s slot {reg['slot']} imagem")
chk(len(list(dst.glob("*.png"))) == 187, "piu r36s 187 png")
mr = re.search(r"CENA_HISTORIA_PIU\[24\]=\{(.*?)\};", cr, re.S)
toksr = re.findall(r"POSE_[A-Z0-9_]+", mr.group(1)) if mr else []
chk(len(toksr) == 24, f"clip r36s 24 tokens ({len(toksr)})")
chk("ch==5?CENA_HISTORIA_ALEX:ch==3?CENA_HISTORIA_PIU" in cr
    and "chBase==0||chBase==1||chBase==2||chBase==3||chBase==5" in cr
    and "cena>=21&&cena<=30" in cr, "wiring historia piu r36s")
bloco = re.search(r"LARG_POSE_LARGA\[\]\[3\] = \{(.*?)\};",
                  cr, re.S).group(1)
chk(len(re.findall(r"\{\d+,\d+,\d+\}", bloco)) == 229,
    "LARG_POSE_LARGA 229")
partes = sorted((R36 / "tools").glob("sprites-piu-parte*.zip"))
tot_r = sum(len(zipfile.ZipFile(z).namelist()) for z in partes)
chk(tot_r == 187, f"zips r36s piu {tot_r} png")

# Jhonatan fora / sem duplicar sombra nas tres (codigo)
chk("CLIP_HISTORIA_PIU" in kt
    and "CENA_HISTORIA&&quem==8" not in c3,
    "jhonatan fora do clip")

print(f"\n{'FALHAS: ' + str(falhas) if falhas else 'TUDO OK'}")
raise SystemExit(1 if falhas else 0)
