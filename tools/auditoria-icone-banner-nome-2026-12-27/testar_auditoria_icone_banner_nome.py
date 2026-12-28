#!/usr/bin/env python3
"""Auditoria icone/banner/nome do app nas tres versoes (2026-12-27).

Confere existencia/tamanho/formato dos icones, banner 3DS (+wav),
nome oficial nos textos visiveis e nos nomes de arquivo entregues.
Registro de Atividades/HOME so aparelho real prova (declarado).
Identificadores internos de compatibilidade (applicationId,
UniqueId/ProductCode, nome do .rsf) nao sao nome visivel e ficam.
"""
import json
import struct
import wave
from pathlib import Path

HOME = Path.home()
MOB = HOME / "workspace/jogo-luta-3ds/mobile"
DS = HOME / "workspace/jogo-luta-3ds/3ds"
R36 = HOME / "workspace/r36s-ports/aquela-galera"
NOME = "Aquela Galera - The Fighting Game"
falhas = []


def ok(cond, msg):
    print(("OK  " if cond else "FALHA ") + msg)
    if not cond:
        falhas.append(msg)


def png_size(p):
    d = Path(p).read_bytes()[:24]
    assert d[:8] == b"\x89PNG\r\n\x1a\n", f"nao e PNG: {p}"
    return struct.unpack(">II", d[16:24])


# Mobile: icone em todas as densidades + round + label oficial
for dens, tam in [("mdpi", 48), ("hdpi", 72), ("xhdpi", 96),
                  ("xxhdpi", 144), ("xxxhdpi", 192)]:
    for suf in ("ic_launcher.png", "ic_launcher_round.png"):
        p = MOB / f"app/src/main/res/mipmap-{dens}/{suf}"
        ok(p.is_file() and png_size(p) == (tam, tam),
           f"Mobile mipmap-{dens}/{suf} {tam}x{tam}")
strings = (MOB / "app/src/main/res/values/strings.xml").read_text()
ok(f'<string name="app_name">{NOME}</string>' in strings,
   "Mobile app_name oficial")
manifest = (MOB / "app/src/main/AndroidManifest.xml").read_text()
ok('android:icon="@mipmap/ic_launcher"' in manifest
   and 'android:roundIcon="@mipmap/ic_launcher_round"' in manifest
   and 'android:label="@string/app_name"' in manifest,
   "Mobile manifest icon/roundIcon/label")
wf_mob = (MOB / ".github/workflows/build.yml").read_text()
ok("Aquela-Galera-Mobile-debug.apk" in wf_mob
   and "RealFighters" not in wf_mob and "GuigoFighters" not in wf_mob,
   "Mobile nome do APK entregue sem nome antigo")

# 3DS: icon 48x48, banner 256x128, wav stereo 44100 <=3s, titulos
ok(png_size(DS / "icon.png") == (48, 48), "3DS icon.png 48x48")
ok(png_size(DS / "banner.png") == (256, 128), "3DS banner.png 256x128")
w = wave.open(str(DS / "banner.wav"))
ok((w.getnchannels(), w.getframerate(), w.getsampwidth()) == (2, 44100, 2)
   and w.getnframes() / w.getframerate() <= 3.0,
   "3DS banner.wav stereo 44100 16-bit <=3s")
mk = (DS / "Makefile").read_text()
ok(f"APP_TITLE := {NOME}" in mk, "3DS APP_TITLE oficial (SMDH .3dsx)")
ok("APP_AUTHOR := DarknessMetal7" in mk, "3DS APP_AUTHOR")
rsf = (DS / "RealFighters3DS.rsf").read_text()
ok(f'Title: "{NOME}"' in rsf, "3DS Title do RSF oficial (.cia)")
wf_ds = (DS / ".github/workflows/build.yml").read_text()
ok(f'bannertool makesmdh -s "Aquela Galera" -l "{NOME}"' in wf_ds,
   "3DS makesmdh curto/longo oficiais")
# Nome de arquivo entregue (.cia/.3dsx/.smdh) nao pode ser o nome antigo
ok("TARGET := RealFighters3DS" not in mk,
   "3DS TARGET sem nome antigo (arquivos .3dsx/.smdh entregues)")
ok("RealFighters3DS.cia" not in wf_ds,
   "3DS nome do .cia entregue sem nome antigo")

# R36S: launcher + port.json com titulo oficial, logo presente
ok((R36 / "Aquela Galera.sh").is_file(), "R36S launcher 'Aquela Galera.sh'")
port = json.loads((R36 / "port.json").read_text())
ok(port["attr"]["title"] == NOME, "R36S port.json title oficial")
ok(port["items"] == ["Aquela Galera.sh", "aquela-galera"],
   "R36S port.json items")
ok(png_size(R36 / "gamedata/logo.png") == (960, 373),
   "R36S gamedata/logo.png 960x373")
ok((MOB / "app/src/main/assets/logo.png").read_bytes()
   == (R36 / "gamedata/logo.png").read_bytes(),
   "logo Mobile == logo R36S (byte a byte)")

print(f"\nFALHAS {len(falhas)}")
raise SystemExit(1 if falhas else 0)
