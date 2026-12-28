#!/usr/bin/env python3
"""Auditoria icones/selos/botoes 2026-12-27 (host, sem aparelho).

Prova: cadeado do bloqueado desenhado por codigo nas tres
versoes (selecao + cards), sem emoji dependente de fonte;
selos 1P/2P na selecao das tres; botoes de luta com rotulo
de texto alem da cor (SOCO vermelho, CHUTE azul, ESPECIAL
roxo, TAUNT dourado onde ha botao na tela).
"""
import pathlib, re, sys

W = pathlib.Path.home() / "workspace"
mob = (W/"jogo-luta-3ds/mobile/app/src/main/java/br/com/"
       "darknessmetal7/guigofighters/MainActivity.kt").read_text(errors="ignore")
ds = (W/"jogo-luta-3ds/3ds/source/main.c").read_text(errors="ignore")
r36 = (W/"r36s-ports/aquela-galera/src/main.c").read_text(errors="ignore")
falhas = []
def ok(cond, nome):
    print(("OK  " if cond else "FALHA ") + nome)
    if not cond: falhas.append(nome)

# --- cadeado desenhado, sem emoji ---
ok("🔒" not in mob, "Mobile sem emoji de cadeado (fonte)")
ok(mob.count("desenharCadeado(") >= 4,
   f"Mobile cadeado desenhado selecao+cards ({mob.count('desenharCadeado(')} usos)")
ok(ds.count("cadeadoM(") >= 4,
   f"3DS cadeado selecao+cards ({ds.count('cadeadoM(')} usos)")
ok(r36.count("desenhaCadeado(") >= 4,
   f"R36S cadeado selecao+cards ({r36.count('desenhaCadeado(')} usos)")
# selecao: bloqueado com veu+cadeado (Mobile/3DS celula; R36S aviso)
ok("sombraBloqueadoIdx(indice)" in mob and "desenharCadeado(c" in mob,
   "Mobile celula Sombra bloqueada com cadeado")
ok("escolhaBloqueada(quemSel)" in ds, "3DS celula Sombra bloqueada com cadeado")
ok("SOMBRA BLOQUEADA!" in r36 and "desenhaCadeado(" in r36,
   "R36S aviso Sombra bloqueada com cadeado")

# --- selos 1P/2P ---
ok('"1P"' in mob and '"2P"' in mob, "Mobile selos 1P/2P")
ok('"%dP"' in ds, "3DS selos 1P/2P")
ok('"1P"' in r36 and '"2P"' in r36, "R36S selos 1P/2P")

# --- botoes: cor + rotulo texto ---
for rot in ("SOCO", "CHUTE", "ESPECIAL", "TAUNT"):
    ok(f'"{rot}"' in mob, f"Mobile botao rotulo {rot}")
ok("239, 68, 68" in mob and "56, 189, 248" in mob
   and "168, 85, 247" in mob and "250, 204, 21" in mob,
   "Mobile cores SOCO/CHUTE/ESPECIAL/TAUNT")
ok("CTL_ACAO[acao]" in ds and "COR(239,68,68)" in ds
   and "COR(168,85,247)" in ds and "COR(250,204,21)" in ds,
   "3DS touch cor+nome da acao")
ok('"SOCO","CHUTE","ESPECIAL"' in r36.replace(" ", ""),
   "R36S nomes de acao (sem botao na tela, pad)")

print(f"FALHAS {len(falhas)}")
sys.exit(1 if falhas else 0)
