#!/usr/bin/env python3
# Auditoria PvP local/replay/biblioteca 2026-12-27:
# VS pessoa, replay grava/reproduz igual, biblioteca,
# sem travar/dessincronizar, Jhonatan fora sem quebrar
# replay antigo. Host, nao e aparelho.
import pathlib, sys
R = pathlib.Path.home() / "workspace"
mob = (R/"jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt").read_text(errors="ignore")
ds = (R/"jogo-luta-3ds/3ds/source/main.c").read_text(errors="ignore")
r36 = (R/"r36s-ports/aquela-galera/src/main.c").read_text(errors="ignore")
falhas = []
def ok(nome, cond):
    print(("OK  " if cond else "FALHA ") + nome)
    if not cond: falhas.append(nome)

# Espelho do saneamento das irmas: Jhonatan antigo -> 0
# (Darkness), resto intacto; replay nao quebra, so troca.
def sanear(idx, jhonatan):
    return 0 if idx == jhonatan else idx
ok("espelho saneamento: Jhonatan->Darkness, resto igual",
   [sanear(i, 8) for i in (0, 8, 11)] == [0, 0, 11] and
   [sanear(i, 7) for i in (0, 7, 11)] == [0, 0, 11])
ok("3DS saneia snapshot/PvP (sanearQuem)",
   "static int sanearQuem(int q){return q==IDX_JHONATAN?0:q;}" in ds
   and ds.count("sanearQuem(") >= 6)
ok("R36S saneia replay antigo (sanearCh, 7 vira Darkness)",
   "static int sanearCh(int ch){ return ch==CH_JHONATAN?0:ch; }" in r36
   and "replay antigo: 7 vira Darkness" in r36)

# DEFEITO: Mobile aceitava o Jhonatan vindo de fora --
# SEL/START do amigo (versao antiga), defIdx do snapshot
# (PvP/replay) e times do cabecalho do replay so faziam
# coerceIn, sem sanear. Ele voltava jogavel/visivel no
# Mobile, diferente do 3DS/R36S.
ok("Mobile tem sanearQuem igual as irmas",
   "fun sanearQuem(idx: Int): Int =" in mob
   and "if (idx == JHONATAN_IDX) 0 else idx" in mob)
ok("Mobile saneia SEL do amigo (cursor e time)",
   "pvpSelAmigo = sanearQuem(idx)" in mob
   and ".map { sanearQuem(it.coerceIn(0," in mob)
ok("Mobile saneia START do host (times)",
   mob.count("sanearQuem(it.coerceIn(0,") >= 2)
ok("Mobile saneia defIdx do snapshot (PvP/replay)",
   "val defIdx = sanearQuem(v[0].toInt().coerceIn(" in mob)
ok("Mobile saneia times do cabecalho do replay",
   "it.toIntOrNull()?.let { n ->" in mob
   and "sanearQuem(n.coerceIn(" in mob)

# Auditado limpo
ok("gravacao: treino/attract fora nas tres",
   "modo != Modo.TREINO" in mob and "modo==MODO_TREINO)return" in ds
   and "modo==MODO_TREINO||attractAtivo" in r36)
ok("3DS convidado PvP nao grava (so host autoritativo)",
   "modo==MODO_PVP&&!pvpHost)return" in ds)
ok("biblioteca Mobile: teto 12, fixada nao sai, protegido fica",
   "MAX_REPLAYS_BIBLIOTECA = 12" in mob
   and "!it.favorito &&" in mob and "it.nomeArquivo != protegido" in mob)
ok("biblioteca: corrompido sai com aviso nas tres",
   "saiu da lista" in mob and "replayDescartarCorrompido" in ds
   and "bibAvisoCorrompido=1" in r36)
ok("replay busca com clamp nas tres",
   ".coerceIn(0f, ultimo.toFloat())" in mob
   and "if(novo>replayTotal-1)novo=replayTotal-1" in ds
   and "if(replayPos8<0) replayPos8=0" in r36)
ok("PvP Mobile: HELLO de outra versao recusado + watchdog",
   'partes.getOrNull(1) != "3"' in mob
   and "silencioMs > 10000L" in mob)
ok("VS pessoa local existe (R36S VS2P, Mobile/3DS PvP)",
   "MODO_VS2P" in r36 and "MODO_PVP" in ds and "Modo.PVP" in mob)

print(f"\nFALHAS {len(falhas)}")
sys.exit(1 if falhas else 0)
