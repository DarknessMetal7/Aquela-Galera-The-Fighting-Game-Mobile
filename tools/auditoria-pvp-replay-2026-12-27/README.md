# Auditoria PvP local/replay/biblioteca — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: consertar problemas/erros/bugs e continuar
fazendo o que falta. Sistema: PvP local/replay/biblioteca nas
três versões (VS pessoa, replay grava/reproduz igual,
biblioteca, sem travar nem dessincronizar, Jhonatan fora sem
quebrar replay antigo). **Está em 65%, faltam 35%**, gate
fechado, Jhonatan fora. Sem declarar Bluetooth/Wi-Fi: nada
disso foi provado em aparelho nesta rodada.

## Defeito provado e corrigido (Mobile; 3DS/R36S já faziam certo)

- O Jhonatan vindo de fora voltava no Mobile: SEL/START do
  amigo (versão antiga em que ele era jogável), o `defIdx`
  do snapshot (convidado PvP e reprodução de replay) e os
  times do cabeçalho do replay só passavam por `coerceIn`,
  sem saneamento. Resultado: ele aparecia/jogava no Mobile,
  quebrando a regra dele fora até foto melhor e a paridade
  com as irmãs — o 3DS já tinha `sanearQuem` (snapshot/PvP)
  e o R36S `sanearCh` ("replay antigo: 7 vira Darkness").
- Correção: `sanearQuem(idx)` no Mobile (Jhonatan → 0
  Darkness, resto intacto), aplicado no cursor/time do SEL,
  nos times do START, no `defIdx` do snapshot e nos times
  do cabeçalho do replay. Replay/partida antiga não quebra:
  só troca quem entra, igual às irmãs. Protocolo intacto,
  sem campo novo.
- Versões: **Mobile 0.352.0/code415 → 0.353.0/code416**,
  3DS 0.338.0 e R36S 2.231.0 inalterados.

## Auditado limpo (sem defeito provado)

- Gravação: treino/attract fora nas três; no 3DS o
  convidado do PvP não grava (só o host autoritativo);
  luta curta/parcial não vira replay.
- Biblioteca: teto de 12 no Mobile com fixada e recém-salva
  protegidas da poda; corrompido sai da lista com aviso nas
  três, sem item morto nem crash.
- Reprodução: busca ±5s/recomeço com clamp nas três, salto
  zera inferências de som (sem rajada retroativa).
- PvP Mobile: HELLO de outra versão recusado com aviso,
  watchdog de silêncio (aguardando >1,2s, perda >10s),
  START duplicado/time incompleto ignorados.
- VS pessoa local presente: R36S VS2P no mesmo aparelho,
  Mobile/3DS PvP (transporte não provado em aparelho aqui).

## Evidência (host, não é aparelho)

- `testar_auditoria_pvp_replay.py` (nesta pasta): antes da
  correção FALHAS 5 (helper + SEL + START + snapshot +
  cabeçalho); depois 14/14 OK, FALHAS 0.
- R36S `make teste` headless: TESTE HEADLESS: OK (exit 0).
- 3DS `tools/check_syntax.sh`: gcc -fsyntax-only OK (exit 0).
- Mobile sem gradlew local: compilação só no CI quando o
  Guigo mandar subir; mudança pequena e espelha o padrão
  das irmãs.

## Próximo sistema

Desempenho/heap ou acessibilidade, rodada própria sem
pressa. Aparelho real e subida em bloco só quando o Guigo
mandar.
