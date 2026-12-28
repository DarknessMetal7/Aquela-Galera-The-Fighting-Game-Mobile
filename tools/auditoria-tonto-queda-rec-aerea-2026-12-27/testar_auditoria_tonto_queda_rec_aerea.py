#!/usr/bin/env python3
"""Auditoria tonto/stun, queda/levantar e recuperacao aerea 2026-12-27.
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

# Tonto: 132f, mash -4f/aperto novo com piso 54f, CPU 18/12/8f,
# ganho clamp(round(dano*1,35),3,20) contra x1,5 teto 24, +25/vez,
# decaimento apos 150f -1 a cada 3f, apanhar tonto acorda+trava
chk("Mobile tonto 132/mash54/decai150",
    "alvo.tonturaT = 132f / 60f" in M and "54f / 60f" in M
    and "150f / 60f" in M and "25f * l.tonturasRound" in M)
chk("3DS tonto 132/mash54/decai150",
    "l->tonto=132" in D and "l->tonto>54" in D
    and "l->tonturaEspera>150" in D and "25*lut[idx].tonturaVezes" in D)
chk("R36S tonto 132/mash54/decai150",
    "d->stunT=132" in R and "resta>54" in R
    and "f->tonturaSemAcertoT>150" in R and "25*f->tonturasRound" in R)
chk("CPU mash canonico 18/12/8 nas tres",
    "0 -> 18f / 60f; 1 -> 12f / 60f" in M
    and "optDificuldade==0?18:optDificuldade==1?12:8" in D
    and "MASH_CPU[7]={18,12,8,8,8,8,8}" in R)
# DEFEITO 1: limiar dos novos divergia (Mobile tudo 100; 3DS Rafael/PV
# trocados). Canonico R36S: Jao 95, Rafael 85, Gil 100, PV 88
# (originais 100/118/100/85/105/95, Sombra 105/chefao 135, Jhonatan 120 fora)
chk("Mobile limiar novos Jao95/Rafael85/Gil100/PV88",
    'l.def.nome == "JÃO" -> 95f' in M
    and 'l.def.nome == "RAFAEL" -> 85f' in M
    and 'l.def.nome == "GIL" -> 100f' in M
    and 'l.def.nome == "PV" -> 88f' in M)
chk("3DS limiar tabela canonica",
    "{100,118,100,85,105,95,105,95,120,85,100,88}" in D)
chk("R36S limiar tabela canonica",
    "{100,118,100,85,105,95,95,120,85,100,88}" in R)
# DEFEITO 2: R36S tonto disparado no ar contava/mashava caindo e
# substituia a queda (sem tempo caido). Irmas: relogio so no chao,
# fora de hitstun/queda; derrubado espera levantar pra contar
chk("Mobile relogio tonto so chao livre",
    "l.tonturaT > 0f && l.hitstun <= 0f && !l.caido &&" in M)
chk("3DS relogio tonto so chao livre",
    "l->y==0&&l->quedaTimer==0&&!l->quedaPendente&&" in D)
chk("R36S relogio tonto so no chao",
    "else if(f->act==ACT_TONTO&&f->y==0){" in R)
chk("R36S tonto derrubado no ar fica pendente pos-levantar",
    "tonturaTrava=2" in R
    and re.search(r"if\(derruba&&d->y<0\)\{ d->act=ACT_DOWN; d->tonturaTrava=2;", R) is not None
    and "f->act=ACT_TONTO; f->actT=0; f->stunT=132;" in R)
chk("R36S pendente sem campo novo (snapshot intacto)",
    "tontoPendente" not in R and R.count("tonturaTrava=0") >= 3)
# Queda/levantar: nao apanha caido, levanta sozinho vivo, K.O. nao
# levanta, rolamento/reversal ja auditados; tempos de animacao
# proprios declarados (Mobile 0,85s+levantar, 3DS 52f, R36S 34+14f)
chk("Mobile caido nao apanha e levanta vivo",
    "if (alvo.caido || alvo.invulnT > 0f) return" in M
    and "l.caidoT > 0.85f" in M and "l.vida > 0f" in M)
chk("3DS queda 52 e invuln wakeup 8",
    "l->quedaTimer=52" in D and "l->invuln<8)l->invuln=8" in D)
chk("R36S queda 34+levantar 14 sem travar",
    "++f->actT>=34" in R and "++f->actT>=14" in R
    and "o->act!=ACT_DOWN" in R)
# Recuperacao aerea: caindo em hitstun/derrubado, invuln 11f/0,18s,
# 1x por voo + CD 180f/3s, sem atacar ate pousar, combo acaba
chk("Mobile rec aerea gate/CD/invuln/sem atacar",
    "l.recAereaCd = 3f" in M and "l.invulnT = max(l.invulnT, 0.18f)" in M
    and "l.ataqueAereoFeito = true" in M and "comboHits = 0" in M)
chk("3DS rec aerea gate/CD180/invuln11/sem atacar",
    "l->recAereaCd=180" in D and "l->invuln<11)l->invuln=11" in D
    and "if(l->y>0&&l->recAereaUsada)return;" in D)
chk("R36S rec aerea gate/CD180/invuln11/sem atacar",
    "f->recAereaCd=180" in R and "f->invulnT=11" in R
    and "if(f->y<0&&f->recAereaUsada) return 0;" in R)
chk("rec aerea reseta ao pousar nas tres",
    "l.recAereaUsada = false" in M
    and "l->recAereaUsada=0" in D and "f->recAereaUsada=0" in R)
print(f"\nFALHAS {len(falhas)}")
sys.exit(1 if falhas else 0)
