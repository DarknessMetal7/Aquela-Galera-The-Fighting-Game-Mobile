#!/usr/bin/env python3
"""Auditoria combo/hitbox 2026-12-27: le os valores REAIS das tres
versoes (Mobile .kt, 3DS main.c, R36S main.c) e confere paridade:
janela do combo 0,85s = 51 quadros a 60Hz, escala 100/90/80/68/56/45,
counter +20%/+3f, hitstop canonico, crossup aereo soco/chute,
narrador marcos 3/5/7/10/13. Somente leitura."""
import os, re, sys
RAIZ = os.path.expanduser("~/workspace")
KT = open(f"{RAIZ}/jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt").read()
C3 = open(f"{RAIZ}/jogo-luta-3ds/3ds/source/main.c").read()
CR = open(f"{RAIZ}/r36s-ports/aquela-galera/src/main.c").read()
falhas = []
def confere(nome, cond, detalhe=""):
    print(("OK  " if cond else "FALHA"), nome, detalhe)
    if not cond: falhas.append(nome)

# Janela: Mobile 0.85f; 3DS max(hitstun+12,51); R36S comboT=N
m = re.search(r"comboT = ([\d.]+)f; comboPopT", KT)
confere("Mobile janela 0,85s = 51f", m and abs(float(m.group(1))*60-51) < 0.01, m.group(1) if m else "?")
m = re.search(r"comboTimer=hitstun\+12>(\d+)\?hitstun\+12:(\d+)", C3)
confere("3DS janela minima 51f", m and m.group(1)=="51" and m.group(2)=="51", m.group(0) if m else "?")
m = re.search(r"a->comboT=(\d+);", CR)
confere("R36S janela 51f (0,85s)", m and m.group(1)=="51", f"comboT={m.group(1) if m else '?'}")
# decremento: zera ao chegar em 0 nas C
confere("3DS decremento zera combo", "if(comboTimer>0&&--comboTimer==0){comboHits=0;" in C3)
confere("R36S decremento zera combo", "if(f->comboT>0){ if(--f->comboT==0) f->combo=0; }" in CR)
confere("Mobile decremento zera combo", "if (comboT > 0f) { comboT -= dt; if (comboT <= 0f) { comboHits = 0;" in KT)

# Escala 90/80/68/56/45 (2o..6o+ acerto) nas tres
confere("Mobile escala", "1 -> 0.90f; 2 -> 0.80f; 3 -> 0.68f; 4 -> 0.56f" in KT and "else -> 0.45f" in KT)
for nome, src in (("3DS", C3), ("R36S", CR)):
    confere(f"{nome} escala", src.count("==1?90:")>=1 and "==2?80:" in src and "==3?68:" in src and "==4?56:45" in src)
# continua so com alvo preso/no ar (nao soma golpe solto)
confere("Mobile continua exige hitstun/ar", "(alvo.hitstun > 0f || !alvo.noChao())" in KT)
confere("3DS emCombo hitstun/ar", "int emCombo=l->hitstun>0||l->y>0;" in C3)
confere("R36S emCombo ACT_HIT/DOWN", "int emCombo=(d->act==ACT_HIT||d->act==ACT_DOWN);" in CR)

# Counter +20% e +3f hitstun; puniu +10%/+2f
confere("Mobile counter +20%", "if (contraAtaque) dano *= 1.20f" in KT)
confere("3DS counter +20%/+3f", "dano=(dano*6+4)/5;hitstun+=3;" in C3)
confere("R36S counter +20%/+3f", "dmg=(dmg*6+4)/5; hitstun+=3;" in CR)
confere("Mobile puniu +10%", "if (puniu) dano *= 1.10f" in KT)
confere("3DS puniu +10%/+2f", "dano=(dano*11+5)/10;hitstun+=2;" in C3)
confere("R36S puniu +10%/+2f", "dmg=(dmg*11+5)/10; hitstun+=2;" in CR)

# Hitstop canonico: defesa 2, soco 3, chute 4, especial 6, super 8, partes 3, teto 10
confere("Mobile hitstop tabela", "defendeu || escudado -> 2" in KT and "tipo == 2 -> 4" in KT)
confere("3DS hitstop tabela", "o->superGolpe?8:tipo==0?3:tipo==1?4:6;" in C3 and "if(hs>10)hs=10;" in C3)
confere("R36S hitstop tabela", "ehSuper?8:tipo==0?3:tipo==1?4:6;" in CR and "if(hitstop>10)hitstop=10;" in CR)

# Crossup: aereo soco/chute cruzando o centro
confere("Mobile crossup", "val cruzado = !atacante.noChao() && tipo in 1..2 &&" in KT)
confere("3DS crossup", "int cruzado=o->y>0&&tipo<=1&&" in C3)
confere("R36S crossup", "int cruzado = !ehProjetil && a->y<0 && tipo<=1 &&" in CR)

# Narrador marcos 3/5/7/10/13, uma vez por marco
confere("Mobile narrador marco", "comboHits >= 7 -> 7 + (comboHits - 7) / 3 * 3" in KT)
confere("3DS narrador marco", "if(comboHits==3||comboHits==5||" in C3 and "(comboHits>=7&&(comboHits-7)%3==0)" in C3)
confere("R36S narrador marco", "if(golpes==3) return 1;" in CR and "if(golpes>=7&&(golpes-7)%3==0) return 3;" in CR)

print(f"\nFALHAS {len(falhas)}")
sys.exit(1 if falhas else 0)
