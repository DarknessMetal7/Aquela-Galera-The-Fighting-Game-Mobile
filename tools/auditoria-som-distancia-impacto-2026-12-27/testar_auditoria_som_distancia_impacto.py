#!/usr/bin/env python3
"""Auditoria som por distancia/lado + efeitos de impacto (2026-12-27).

Canonico (Mobile): som de lutador com pan pela posicao na tela
((x/VW)*1.5-0.75, teto +-0.8) e volume meu 0.92 / oponente 0.52;
faisca/anel no centro exato da sobreposicao hitbox x hurtbox,
flash no defensor.
Defeito provado: 3DS so parte dos sons de lutador tinha pan
(soco/chute/especial/unico/taunt/pulo/dash/queda no centro mesmo
com o lutador no canto) e o R36S era mono (channels=1, sem pan
nenhum: impacto no canto soava no centro).
"""
import re, sys
from pathlib import Path

W = Path.home() / "workspace"
mob = (W/"jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt").read_text(errors="ignore")
ds = (W/"jogo-luta-3ds/3ds/source/main.c").read_text(errors="ignore")
r36 = (W/"r36s-ports/aquela-galera/src/main.c").read_text(errors="ignore")
falhas = []
def chk(nome, ok):
    print(("OK  " if ok else "FALHA ") + nome)
    if not ok: falhas.append(nome)

# Mobile referencia
chk("mobile pan posicao tela", "((l.x / VW) * 1.5f - 0.75f).coerceIn(-0.8f, 0.8f)" in mob)
chk("mobile volume meu/oponente", "if (l === meu) 0.92f else 0.52f" in mob)
chk("mobile faisca centro sobreposicao", "val x0 = max(hit.left, hurt.left)" in mob and "impactoEfeitos(contatoX, contatoY" in mob)
chk("mobile flash defensor", "alvo.flashImpactoT = 1f / 60f" in mob)

# 3DS: nenhum som de lutador sem pan (somTocar com quem de lutador)
# sites permitidos sem pan: menu/anuncio (quem=-1) e selecao (grade)
sem_pan = []
for m in re.finditer(r"somTocar\(([^;]{0,120}?)\);", ds, re.S):
    arg = m.group(1)
    if "SOM_MENU" in arg or ",-1" in arg.replace(" ", "") or "SOM_SELECAO" in arg \
       or "SOM_PRONTO" in arg or "SOM_LUTEM" in arg or "SOM_VS" in arg \
       or "SOM_KO" in arg or "SOM_TEMPO" in arg or "SOM_ATTRACT" in arg \
       or "SOM_VITORIA,-1" in arg.replace(" ", ""):
        continue
    sem_pan.append(arg.replace("\n", " ")[:70])
chk(f"3ds som lutador sempre com pan (sem pan: {len(sem_pan)} {sem_pan[:3]})", not sem_pan)
chk("3ds pan formula tela", "(l->x-200)/200.0f" in ds)
chk("3ds faisca contato ix/iy", "soltarImpacto(ix,iy,dir" in ds)
chk("3ds flash defensor", "l->flashFrame=frame" in ds)

# R36S: estereo com pan por voz
chk("r36s saida estereo", "want.channels=2" in r36)
chk("r36s voz com pan", "float pan;" in r36 and "panAtual" in r36)
chk("r36s pan do contato", "somPanDefine(contatoX)" in r36)
chk("r36s pan do lutador", "somPanDefine(f->x)" in r36)
chk("r36s faisca contato", "fxImpactoEx(contatoX,contatoY,dir,corImpacto" in r36)
chk("r36s flash defensor", "d->flashT=2" in r36)

print(f"\nFALHAS {len(falhas)}")
sys.exit(1 if falhas else 0)
