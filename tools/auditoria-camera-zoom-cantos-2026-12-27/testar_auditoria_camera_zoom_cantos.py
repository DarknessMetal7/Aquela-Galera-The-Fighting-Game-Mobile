#!/usr/bin/env python3
"""Auditoria camera/zoom/cantos (2026-12-27).

Canonico (plano-mestre-video + 3DS/R36S): camera so frente/tras
seguindo o ponto medio, zoom fixo 1, lutadores sempre visiveis,
canto nao prende nem empurra indevido (pushbox respeita parede,
outro recua o resto), shake curto com decaimento SEM tremer HUD
(nem controles: area de toque nao pode dessincronizar do desenho).
Defeito provado: no Mobile o shake transladava o canvas INTEIRO
antes de desenhar a luta -- HUD, anuncio e botoes de toque
tremiam junto (ate ~40px), dessincronizando o desenho do botao
da area de toque registrada (sem shake). 3DS/R36S ja tremiam so
o mundo, HUD firme.
"""
import math, random, sys
from pathlib import Path

W = Path.home() / "workspace"
mob = (W/"jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt").read_text(errors="ignore")
ds = (W/"jogo-luta-3ds/3ds/source/main.c").read_text(errors="ignore")
r36 = (W/"r36s-ports/aquela-galera/src/main.c").read_text(errors="ignore")
falhas = []
def chk(nome, ok):
    print(("OK  " if ok else "FALHA ") + nome)
    if not ok: falhas.append(nome)
def clamp(v, a, b): return a if v < a else b if v > b else v

# ---------- Mobile: simulacao da camera (VW 960, paredes 50/910) ----------
# alvo=clamp(meio,340,620); zona morta 16; passo erro*min(1,dt*6.5);
# desenho: tela_x = x - (cam-480)*0.62
def sim_mobile(x1, x2, cam=480.0, frames=600, dt=1/60):
    for _ in range(frames):
        alvo = clamp((x1+x2)/2, 340, 620)
        erro = alvo - cam
        if abs(erro) > 16:
            cam += erro * min(1, dt*6.5)
    off = (cam-480)*0.62
    return cam, x1-off, x2-off
ok = True
for x1 in range(50, 911, 20):
    for x2 in range(50, 911, 20):
        cam, s1, s2 = sim_mobile(x1, x2)
        if not (0 <= s1 <= 960 and 0 <= s2 <= 960): ok = False
        if abs(clamp((x1+x2)/2, 340, 620) - cam) > 16.01: ok = False
chk("mobile camera: centros sempre na tela + assenta na zona morta", ok)
# sem overshoot nem oscilacao mesmo com dt de travada (passo teto 1)
cam, seq = 480.0, []
for dt in [1/60]*30 + [0.5, 1/60, 0.25] + [1/60]*120:
    alvo = 620.0; erro = alvo - cam
    if abs(erro) > 16: cam += erro * min(1, dt*6.5)
    seq.append(cam)
chk("mobile camera: sem overshoot/oscilacao com dt grande",
    all(b >= a for a, b in zip(seq, seq[1:])) and max(seq) <= 620)
chk("mobile alvo/zona morta/passo no codigo",
    "((j1.x + j2.x) / 2f).coerceIn(340f, 620f)" in mob
    and "if (abs(erroCam) > 16f)" in mob
    and "cameraMeio += erroCam * min(1f, dt * 6.5f)" in mob)
chk("mobile paredes 50/910 + pushbox respeita parede",
    "j1.x = j1.x.coerceIn(50f, VW - 50f)" in mob
    and "j1Parede && !j2Parede -> j2.x += dir * (sobre + 1f)" in mob
    and "j2Parede && !j1Parede -> j1.x -= dir * (sobre + 1f)" in mob)
chk("mobile camera reseta no round", "cameraMeio = 480f" in mob)
chk("mobile sem zoom na luta (so offset frente/tras)",
    "val camOffX = (cameraVisual() - 480f) * 0.62f" in mob)

# ---------- Mobile: shake SO no mundo, HUD/controles firmes ----------
# o translate do shake tem que estar DENTRO de desenharLuta, depois
# do save da camera e antes do restore que precede desenharHud;
# e NAO pode existir translate de shake no onDraw externo (que
# envolve HUD/botoes/anuncio de todas as telas).
i_luta = mob.index("private fun desenharLuta(c: Canvas)")
i_hud = mob.index("desenharHud(c)", i_luta)
trecho_luta = mob[i_luta:i_hud]
chk("mobile shake dentro do mundo da luta (antes do HUD)",
    "canvas.translate(shakeX, shakeY)" in trecho_luta
    or "c.translate(shakeX, shakeY)" in trecho_luta)
i_ondraw = mob.index("canvas.translate(ox, oy)")
trecho_ondraw = mob[i_ondraw:i_ondraw+2500]
chk("mobile onDraw externo sem shake (HUD/botoes firmes)",
    "shakeX" not in trecho_ondraw and "tremorT * 95f" not in trecho_ondraw)
chk("mobile shake teto/decaimento/acessibilidade",
    "tremor = amplitude.coerceIn(0f, 40f)" in mob
    and "escalaTremorAcess()" in trecho_luta)

# ---------- 3DS: simulacao (mundo 400, paredes 28/372, virtual 960) ----------
# offAlvo=clamp(-(meioV-480)*0.42,-64,64); zona morta 7; passo 0.07;
# tela_x = x + off/2.4 ; zoom fixo 1
def sim_3ds(x1, x2, off=0.0, frames=600):
    for _ in range(frames):
        meio_v = (x1+x2)*1.2
        alvo = clamp(-(meio_v-480)*0.42, -64, 64)
        erro = alvo - off
        if erro > 7 or erro < -7: off += erro*0.07
    return off, x1+off/2.4, x2+off/2.4
ok = True
for x1 in range(28, 373, 8):
    for x2 in range(28, 373, 8):
        off, s1, s2 = sim_3ds(x1, x2)
        if not (0 <= s1 <= 400 and 0 <= s2 <= 400): ok = False
        if abs(off) > 64.01: ok = False
chk("3ds camera: centros sempre na tela, offset teto 64", ok)
chk("3ds zoom fixo 1 + HUD sem camera",
    "camZoom=1.0f;camZoomSuave=1.0f;" in ds
    and "camZoom=1.0f;camOffX=0;camOffY=0; /* HUD sempre fixo */" in ds)
chk("3ds paredes 28/372 + pushbox outro cede na parede",
    "if(l->x<28)l->x=28;if(l->x>TOP_W-28)l->x=TOP_W-28;" in ds
    and "um encostou na parede: outro cede" in ds)
chk("3ds camera reseta no round (limparResiduoLuta)",
    "camOffXSuave=0;camOffX=0;camOffY=0;" in ds)

# ---------- R36S: simulacao (mundo 1024, tela 640, CAM_MAX 384) ----------
# alvo=clamp(meio-320,0,384); passo 0.14; snap <0.6; parede da
# tela clamp camX+42..camX+598 (ninguem sai da tela)
random.seed(42)
ok = True
for _ in range(200):
    cam = 192.0; xs = [362.0, 662.0]
    for _ in range(900):
        xs = [clamp(x + random.uniform(-9, 9), 42, 982) for x in xs]
        alvo = clamp((xs[0]+xs[1])/2 - 320, 0, 384)
        cam += (alvo-cam)*0.14
        if abs(alvo-cam) < 0.6: cam = alvo
        cam = clamp(cam, 0, 384)
        xs = [clamp(x, cam+42, cam+598) for x in xs]
        if not all(41.99 <= x-cam <= 598.01 for x in xs): ok = False
        if abs(xs[0]-xs[1]) > 556.01: ok = False
chk("r36s camera: ninguem sai da tela, separacao teto 556", ok)
chk("r36s camera/parede de tela no codigo",
    "float alvo=clampf((F[0].x+F[1].x)/2.0f-LW/2.0f,0,(float)CAM_MAX);" in r36
    and "F[p].x=clampf(F[p].x,camX+42,camX+LW-42);" in r36)
chk("r36s pushbox parede: outro recua o resto",
    "um encostou na parede: o outro recua o resto" in r36)
chk("r36s camera reseta no round + HUD firme no shake",
    "camX=CAM_MAX/2.0f;" in r36 and "cenaDX=0; cenaDY=0;" in r36)
chk("r36s sem zoom (CAM_MAX = mundo - tela)",
    "#define CAM_MAX (WORLD_W-LW)" in r36)

print(f"\nFALHAS {len(falhas)}")
sys.exit(1 if falhas else 0)
