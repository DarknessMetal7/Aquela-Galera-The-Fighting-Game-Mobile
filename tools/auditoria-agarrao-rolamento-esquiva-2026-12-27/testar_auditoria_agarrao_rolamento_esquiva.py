#!/usr/bin/env python3
"""Auditoria agarrao/throw tech/rolamento/esquiva 2026-12-27.
Le as tres fontes e prova paridade do sistema (host)."""
import re, sys
from pathlib import Path
W = Path.home() / "workspace"
M = (W/"jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt").read_text()
D = (W/"jogo-luta-3ds/3ds/source/main.c").read_text()
R = (W/"r36s-ports/aquela-galera/src/main.c").read_text()
falhas = []
def chk(nome, cond):
    print(("OK  " if cond else "FALHA ") + nome)
    if not cond: falhas.append(nome)

# Esquiva: 27f total, 19 invuln, 8 punivel, CD 21f (0,35s)
chk("Mobile evasao 27f/19 invuln/CD 0,35",
    "l.evasaoT = 27f / 60f" in M and "19f / 60f" in M and "l.evasaoCd = 0.35f" in M)
chk("3DS esquiva 27/19/CD21",
    "#define ESQUIVA_TOTAL 27" in D and "#define ESQUIVA_INVULN 19" in D
    and "#define ESQUIVA_CD 21" in D)
chk("R36S esquiva 27/19/CD21",
    "#define ESQUIVA_FRAMES 27" in R and "#define ESQUIVA_INVULN 19" in R
    and "#define ESQUIVA_CD 21" in R)
# Canto: esquiva/rolamento clampados na parede nas tres
chk("Mobile clamp canto 50..VW-50", "coerceIn(50f, VW - 50f)" in M)
chk("3DS clamp canto 28..TOP_W-28", "if(l->x<28)l->x=28;if(l->x>TOP_W-28)l->x=TOP_W-28;" in D)
chk("R36S clamp canto 42..WORLD_W-42", "clampf(f->x+f->rolamentoDir*passo,42,WORLD_W-42)" in R)
# DEFEITO: apanhar no fim punivel cancela a esquiva E liga o CD
# (canonico 3DS: "cooldown 21f apos terminar/cancelar")
chk("3DS hit cancela esquiva ligando CD",
    "if(l->esquivaTimer>0)l->esquivaCd=ESQUIVA_CD;" in D)
chk("Mobile hit cancela evasao ligando CD",
    re.search(r"if \(alvo\.evasaoT > 0f\) alvo\.evasaoCd = 0\.35f", M) is not None)
chk("R36S hit cancela esquiva ligando CD",
    re.search(r"if\(d->act==ACT_ESQUIVA\)\s*esquivaCd\[def\]=ESQUIVA_CD;", R) is not None)
# Escape de agarrao: arma 10f defendendo/blockstun, trava 6f, sem dano
chk("Mobile escape 10f/6f", "escapeAgarraoT = 10f / 60f" in M and "alvo.blockstun = 6f / 60f" in M)
chk("3DS escape 10f/6f", "l->escapeTimer=10;" in D and "l->blockstun=6;" in D)
chk("R36S escape 10f/6f", "f->escapeT=10;" in R and "d->stunT=6;" in R)
# Escape nao vale no ar/hitstun/tonto/guarda quebrada
chk("Mobile escape gate chao/hitstun/tonto",
    "agarrao && alvo.noChao() && alvo.hitstun <= 0f" in M and "alvo.tonturaT <= 0f" in M)
chk("3DS escape gate chao/hitstun/tonto",
    "altura==3&&l->y==0&&l->hitstun==0&&l->guardaQuebrada==0" in D)
chk("R36S escape gate chao/livre-ou-block",
    "altura==ALT_AGARRAO&&d->y==0&&" in R and "(d->act==ACT_NONE||d->act==ACT_BLOCK)" in R)
# Rolamento de recuperacao: so caido no chao, vivo, antes de levantar, pra longe
chk("Mobile rolamento gate", "l.caidoT > 0.65f || l.rolamentoT > 0f" in M and "dirFora" in M)
chk("3DS rolamento gate", "l->quedaTimer<=23||l->y!=0||l->hp<=0" in D)
chk("R36S rolamento gate", "f->act!=ACT_DOWN||f->y!=0||f->hp<=0" in R and "f->actT>20" in R)
print(f"\nFALHAS {len(falhas)}")
sys.exit(1 if falhas else 0)
