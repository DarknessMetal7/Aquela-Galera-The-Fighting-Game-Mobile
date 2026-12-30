#!/usr/bin/env python3
# Teste focado USINA_2026_12_26: fundo novo nas 3 versoes, sem
# letreiro gigante duplicado, formatos/pinos certos. So host.
import hashlib
import pathlib
import zipfile
from PIL import Image

H = pathlib.Path.home()
falhas = []
def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)

mob_png = H / "workspace/jogo-luta-3ds/mobile/app/src/main/assets/cenarios/bar.png"
ds_png = H / "workspace/jogo-luta-3ds/3ds/gfx/cenario_bar.png"
r36_png = H / "workspace/r36s-ports/aquela-galera/gamedata/cenarios/bar.png"
for nome, p, tam in [("mobile 960x540 P", mob_png, (960, 540)),
                     ("3ds 448x252 P", ds_png, (448, 252)),
                     ("r36s 960x540 P", r36_png, (960, 540))]:
    im = Image.open(p)
    chk(nome, im.size == tam and im.mode == "P")
chk("mobile==r36s mesmo asset",
    mob_png.read_bytes() == r36_png.read_bytes())
chk("r36s dentro do loader (<=2MB, <=600k px)",
    r36_png.stat().st_size <= 2 * 1024 * 1024 and 960 * 540 <= 600000)

mob = (H / "workspace/jogo-luta-3ds/mobile/app/src/main/java/br/com/"
       "darknessmetal7/guigofighters/MainActivity.kt").read_text(errors="surrogateescape")
ds = (H / "workspace/jogo-luta-3ds/3ds/source/main.c").read_text(errors="surrogateescape")
r36 = (H / "workspace/r36s-ports/aquela-galera/src/main.c").read_text(errors="surrogateescape")
chk("mobile veu leve 38", "Color.argb(38, 4, 2, 12)" in mob)
chk("mobile versao bump rodada 0.263.0", '"0.263.0"' in mob)
chk("3ds roxo so acento", "CORA(168,85,247,pulso/2)" in ds)
chk("3ds versao bump rodada 0.239.0", '"0.239.0"' in ds)
chk("r36s carrega cenarios/bar.png", '"%s/cenarios/bar.png"' in r36)
chk("r36s versao bump rodada 2.140.0", '"2.140.0"' in r36)
# letreiros gigantes de codigo fora do caminho da luta no R36S:
# OPEN/CERVEJA so podem restar no fallback procedural antigo
luz = r36[r36.index("static void desenhaLuzCena"):r36.index("static void desenhaPosCena")]
chk("r36s luz sem OPEN/CERVEJA/USINA gigante",
    '"OPEN"' not in luz and '"CERVEJA"' not in luz and '"USINA DO METAL"' not in luz)

gfx = H / "workspace/jogo-luta-3ds/3ds/gfx.zip"
dados = gfx.read_bytes()
chk("gfx.zip tamanho pino", len(dados) == 30620662)
chk("gfx.zip sha pino", hashlib.sha256(dados).hexdigest() ==
        "8cf42dec1a1e8ea340af9adb79787cea507715daa580822a2b288008bf0b8e0f")
with zipfile.ZipFile(gfx) as z:
    chk("gfx.zip 1962 entradas testzip limpo",
        len(z.namelist()) == 1962 and z.testzip() is None)
    chk("gfx.zip cenario_bar novo",
        z.read("gfx/cenario_bar.png") == ds_png.read_bytes())
print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
