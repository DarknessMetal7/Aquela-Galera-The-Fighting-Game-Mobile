#!/usr/bin/env python3
# Teste focado CENARIOS_2026_12_26: Praca da Roldao + Sala
# de Pratica com fundo pintado nas 3 versoes, Terror
# mantido, versoes/pinos/empacotamento coerentes. So host.
import hashlib, pathlib, zipfile
from PIL import Image
H = pathlib.Path.home()
falhas = []
def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond: falhas.append(nome)

MOB = H/"workspace/jogo-luta-3ds/mobile"
DS = H/"workspace/jogo-luta-3ds/3ds"
R36 = H/"workspace/r36s-ports/aquela-galera"
for nome, p, tam in [
    ("mobile praca 960x540 P", MOB/"app/src/main/assets/cenarios/praca.png", (960,540)),
    ("mobile treino 960x540 P", MOB/"app/src/main/assets/cenarios/treino.png", (960,540)),
    ("3ds praca 448x252 P", DS/"gfx/cenario_praca.png", (448,252)),
    ("3ds treino 448x252 P", DS/"gfx/cenario_treino.png", (448,252)),
    ("r36s praca 960x540 P", R36/"gamedata/cenarios/praca.png", (960,540)),
    ("r36s treino 960x540 P", R36/"gamedata/cenarios/treino.png", (960,540))]:
    im = Image.open(p); chk(nome, im.size == tam and im.mode == "P")
chk("mobile==r36s praca",
    (MOB/"app/src/main/assets/cenarios/praca.png").read_bytes() ==
    (R36/"gamedata/cenarios/praca.png").read_bytes())
chk("mobile==r36s treino",
    (MOB/"app/src/main/assets/cenarios/treino.png").read_bytes() ==
    (R36/"gamedata/cenarios/treino.png").read_bytes())
for p in [R36/"gamedata/cenarios/praca.png", R36/"gamedata/cenarios/treino.png"]:
    chk(f"r36s loader {p.name}", p.stat().st_size <= 2*1024*1024)

mob = (MOB/"app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt").read_text(errors="surrogateescape")
ds = (DS/"source/main.c").read_text(errors="surrogateescape")
r36 = (R36/"src/main.c").read_text(errors="surrogateescape")
chk("mobile praca.png no obterCenario", '4 -> "praca"' in mob)
chk("mobile versao 0.263.0", '"0.263.0"' in mob)
chk("3ds atlas cenarios 4", "#define ATLAS_CENARIOS_N 4" in ds)
chk("3ds praca viva", "Praca viva sobre" in ds)
chk("3ds versao 0.239.0", '"0.239.0"' in ds)
chk("r36s loader praca/treino", "desenhaFundoCenPNG" in r36
    and '"%s/cenarios/%s.png"' in r36)
chk("r36s versao 2.140.0", '"2.140.0"' in r36)
chk("r36s pinos 2.140.0 sem 2.138.0 sobrando",
    'strcmp(VERSAO,"2.138.0")' not in r36)
chk("t3s com praca", "cenario_praca.png" in (DS/"gfx/cenarios.t3s").read_text())
wf = (MOB/".github/workflows/build.yml").read_text()
chk("workflow mobile confere praca.png", "cenarios/praca.png" in wf)

gfx = DS/"gfx.zip"; dados = gfx.read_bytes()
chk("gfx.zip tamanho pino", len(dados) == 30620662)
chk("gfx.zip sha pino", hashlib.sha256(dados).hexdigest() ==
    "8cf42dec1a1e8ea340af9adb79787cea507715daa580822a2b288008bf0b8e0f")
with zipfile.ZipFile(gfx) as z:
    nomes = z.namelist()
    chk("gfx.zip 1962 entradas testzip limpo",
        len(nomes) == 1962 and z.testzip() is None)
    chk("gfx.zip praca/treino novos",
        z.read("gfx/cenario_praca.png") == (DS/"gfx/cenario_praca.png").read_bytes()
        and z.read("gfx/cenario_treino.png") == (DS/"gfx/cenario_treino.png").read_bytes())
partes = (DS/"tools/gfx.zip.parte1").read_bytes() + (DS/"tools/gfx.zip.parte2").read_bytes()
chk("partes remontam o gfx.zip", partes == dados)
print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
