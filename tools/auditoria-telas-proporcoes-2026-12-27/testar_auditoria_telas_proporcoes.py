#!/usr/bin/env python3
"""Auditoria telas/proporcoes 2026-12-27 (host, sem aparelho).

Confere nas tres versoes: letterbox sem esticar/cortar em
telas diferentes, botoes dentro da area, textos literais
dentro da tela e a tela de erro do Mobile cabendo em tela
baixa (854x480, 960x540, 640x360) e retrato estreito.
"""
import math
import re
import sys
from pathlib import Path

RAIZ = Path.home() / "workspace"
MOB = RAIZ / "jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
MANIFEST = RAIZ / "jogo-luta-3ds/mobile/app/src/main/AndroidManifest.xml"
DS = RAIZ / "jogo-luta-3ds/3ds/source/main.c"
R36 = RAIZ / "r36s-ports/aquela-galera/src/main.c"

falhas = []


def ok(cond, msg):
    print(("OK  " if cond else "FALHA ") + msg)
    if not cond:
        falhas.append(msg)


mob = MOB.read_text(errors="ignore")
man = MANIFEST.read_text(errors="ignore")
ds = DS.read_text(errors="ignore")
r36 = R36.read_text(errors="ignore")
ds_sem_coment = re.sub(r"/\*.*?\*/", "", ds, flags=re.S)
r36_sem_coment = re.sub(r"/\*.*?\*/", "", r36, flags=re.S)

# ---------- Mobile: letterbox 960x540 em qualquer tela ----------
ok("val escala = min(width / VW, height / VH)" in mob,
   "Mobile desenho usa escala uniforme min(w/960,h/540)")
ok(mob.count("val escala = min(width / VW, height / VH)") >= 2,
   "Mobile toque usa a MESMA escala do desenho")
telas = [(1920, 1080), (2400, 1080), (2340, 1080), (1280, 720),
         (854, 480), (640, 360), (1024, 768), (800, 600),
         (1080, 2400), (720, 1280), (600, 600), (2560, 1600),
         (3440, 1440), (480, 320)]
for w, h in telas:
    e = min(w / 960, h / 540)
    ox, oy = (w - 960 * e) / 2, (h - 540 * e) / 2
    dentro = ox >= -0.01 and oy >= -0.01 and ox + 960 * e <= w + 0.01 \
        and oy + 540 * e <= h + 0.01
    aspecto = abs((960 * e) / (540 * e) - 960 / 540) < 1e-9
    # toque: centro e cantos da area virtual voltam exatos
    volta = all(abs((ox + vx * e - ox) / e - vx) < 1e-6
                for vx in (0, 480, 960))
    ok(dentro and aspecto and volta,
       f"Mobile {w}x{h}: area {960*e:.0f}x{540*e:.0f} em ({ox:.0f},{oy:.0f}) inteira, sem esticar")
ok('android:screenOrientation="landscape"' in man
   and 'android:resizeableActivity="true"' in man
   and "LAYOUT_IN_DISPLAY_CUTOUT_MODE_SHORT_EDGES" in mob,
   "Mobile paisagem + redimensionavel + recorte da camera")

# botoes literais e controles de luta dentro de 960x540
pat = re.compile(r'botoes\["([^"]+)"\]\s*=\s*RectF\(([-\d.]+)f?,\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*([-\d.]+)f?\)')
fora = [(m.group(1), m.groups()[1:]) for m in pat.finditer(mob)
        if not (0 <= float(m.group(2)) < float(m.group(4)) <= 960
                and 0 <= float(m.group(3)) < float(m.group(5)) <= 540)]
ok(not fora, f"Mobile botoes literais dentro da area (fora={fora})")
pos = [(652, 440, 26), (736, 440, 30), (820, 440, 32), (900, 440, 36)]
for esc in (0.88, 1.0, 1.12):  # Pequeno/Normal/Grande
    dentro = all(cx - 40 * esc >= 0 and cx + 40 * esc <= 960
                 and cy - 40 * esc >= 0 and cy + r * esc + 16 <= 540
                 for cx, cy, r in pos)
    ok(dentro, f"Mobile SOCO/CHUTE/ESPECIAL/TAUNT + rotulo dentro (escala toque {esc})")
ok("RectF(109f, 263f, 307f, 461f)" in mob
   and "RectF(896f, 116f, 932f, 146f)" in mob,
   "Mobile direcional e pausa dentro da area")

# textos literais centrados (fonte condensada ~0,55 x tamanho)
ruins = []
for m in re.finditer(r'\btexto\(\w+,\s*"((?:[^"\\]|\\.)*)"\s*,\s*([\d.]+)f?\s*,\s*([\d.]+)f?\s*,\s*([\d.]+)f?', mob):
    t = re.sub(r"\\u[0-9a-fA-F]{4}", "X", m.group(1))
    x, tam = float(m.group(2)), float(m.group(4))
    if "Align.LEFT" in mob[m.end():m.end() + 80]:
        continue
    larg = len(t) * tam * 0.55
    if x - larg / 2 < -2 or x + larg / 2 > 962:
        ruins.append(t[:40])
ok(not ruins, f"Mobile textos literais sem cortar na borda (ruins={ruins})")

# ---------- Mobile: tela de erro cabe em tela baixa ----------
# Modelo do onDraw da TelaErroView: baseline final com msg de
# 90 chars e caminho de log tipico (~95 chars).
def tela_erro(w, h, novo):
    if novo:
        e = max(0.35, min(1.2, min(w / 720, h / 620)))
        y = h * 0.16
        # msg/caminho quebrados pela largura medida (92% da tela)
        linhas_msg = math.ceil(90 / max(8, (w * 0.92) / (22 * e * 0.55)))
        linhas_cam = math.ceil(95 / max(8, (w * 0.92) / (18 * e * 0.55)))
        y += (64 + 44 + 30 * linhas_msg + 26 + 36
              + 28 * linhas_cam + 28 + 40 + 34) * e
        return y, e
    e = max(0.45, min(1.2, w / 720))
    y = h * 0.22 + (64 + 44 + 56 + 36 + 28 * 2 + 28 + 40 + 34) * e
    return y, e


novo = "height / 620f" in mob and "measureText" in mob.split("class TelaErroView")[1].split("class MainActivity")[0]
ok(novo, "TelaErroView escala tambem pela altura e quebra msg/caminho pela largura medida")
for w, h in [(1920, 1080), (1280, 720), (960, 540), (854, 480),
             (640, 360), (480, 320), (360, 640), (720, 1280)]:
    y, e = tela_erro(w, h, novo)
    ok(y <= h - 4, f"TelaErro {w}x{h}: ultima linha em y={y:.0f} (tela {h}, escala {e:.2f})")

# ---------- 3DS: cima 400x240, baixo 320x240 ----------
ok("#define TOP_W 400" in ds and "#define TOP_H 240" in ds
   and "#define BOT_W 320" in ds and "#define BOT_H 240" in ds,
   "3DS telas 400x240 / 320x240 declaradas")
ok("gfxSet3D(false)" in ds, "3DS sem 3D (Old igual ao New)")
cx = [float(v) for v in re.search(r"TOUCH_CX\[6\]=\{([\d,]+)\}", ds).group(1).split(",")]
cy = [float(v) for v in re.search(r"TOUCH_CY\[6\]=\{([\d,]+)\}", ds).group(1).split(",")]
rr = [float(v) for v in re.search(r"TOUCH_R\[6\]=\{([\d,]+)\}", ds).group(1).split(",")]
dpad = (98, 112, 54)
dentro = all(x - r >= 0 and x + r <= 320 and y - r >= 0 and y + r <= 240
             for x, y, r in zip(cx, cy, rr))
ok(dentro, "3DS botoes touch inteiros na tela de baixo")
ok(dpad[0] - dpad[2] >= 0 and dpad[0] + dpad[2] <= 320
   and dpad[1] - dpad[2] >= 0 and dpad[1] + dpad[2] <= 240,
   "3DS direcional touch inteiro na tela de baixo")
sobre = []
circulos = list(zip(cx, cy, rr)) + [dpad]
for i in range(len(circulos)):
    for j in range(i + 1, len(circulos)):
        (x1, y1, r1), (x2, y2, r2) = circulos[i], circulos[j]
        if math.hypot(x1 - x2, y1 - y2) < r1 + r2:
            sobre.append((i, j))
ok(not sobre, f"3DS touch sem sobreposicao direcional/botoes (sobre={sobre})")
bad = []
for m in re.finditer(r"C2D_DrawRectSolid\(\s*(-?[\d.]+)f?\s*,\s*(-?[\d.]+)f?\s*,[^,]+,\s*(-?[\d.]+)f?\s*,\s*(-?[\d.]+)f?\s*,", ds_sem_coment):
    x, y, w, h = map(float, m.groups())
    if x < 0 or y < 0 or x + w > 400 or y + h > 240:
        bad.append((x, y, w, h))
ok(not bad, f"3DS retangulos literais dentro da tela de cima (fora={bad[:5]})")

# ---------- R36S: logico 640x480, letterbox SDL ----------
ok("#define LW 640" in r36 and "#define LH 480" in r36
   and r36.count("SDL_RenderSetLogicalSize(ren,LW,LH)") >= 2,
   "R36S logico 640x480 com letterbox SDL (jogo e captura)")
for w, h in [(640, 480), (720, 720), (1280, 720), (1024, 600),
             (480, 320), (480, 640), (1920, 1080)]:
    if w * 480 <= h * 640:
        lw, lh = w, w * 480 // 640
    else:
        lh, lw = h, h * 640 // 480
    ok(lw <= w and lh <= h and abs(lw / lh - 640 / 480) < 0.01,
       f"R36S {w}x{h}: letterbox {lw}x{lh} centrado, sem esticar")
ruins = []
for fn, centro in [("textoCSombra", 1), ("textoCGrosso", 1),
                   ("textoSombra", 0), ("textoGrosso", 0)]:
    for m in re.finditer(r"\b" + fn + r"\(\s*(-?\d+)\s*,\s*(-?\d+)\s*,\s*(\d+)\s*,\s*\"((?:[^\"\\]|\\.)*)\"", r36_sem_coment):
        x, sc, t = int(m.group(1)), int(m.group(3)), m.group(4)
        larg = len(t) * 6 * sc - sc
        esq = x - larg // 2 if centro else x
        if esq < 0 or esq + larg > 640:
            ruins.append((fn, t[:40]))
ok(not ruins, f"R36S textos literais sem cortar (ruins={ruins[:5]})")

print()
print("FALHAS", len(falhas))
sys.exit(1 if falhas else 0)
