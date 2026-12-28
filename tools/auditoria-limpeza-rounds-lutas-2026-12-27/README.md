# Auditoria limpeza entre rounds/lutas — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: consertar problemas/erros/bugs e continuar
fazendo o que falta. Sistema: limpeza entre rounds/lutas nas
três versões (projétil em voo, efeitos, combo, energia/vida,
posição; nada vaza pro round seguinte nem pra revanche/menu).
**Está em 65%, faltam 35%**, gate fechado, Jhonatan fora.

## Defeito provado e corrigido

O piso de energia de **30 por round** é canônico do Mobile
(`comecarRound`: `energia = max(energia, 30)`, "o mínimo de
sempre") e o 3DS já aplicava o mesmo piso entre ondas da
Sobrevivência — mas no round comum 3DS/R36S preservavam a
energia seca: gastar tudo no round 1 (super 70 + especial)
começava o round 2 com menos de 30 só nessas versões,
inclusive o vencedor que fica em campo na eliminação de time
(quem entra já vinha com 30 nas três).

- **3DS:** piso no fim do `prepararRound` e no `timeEnergia`
  do vencedor (o avanço de time reaplica a energia depois do
  `prepararRound`, então o piso precisa valer nos dois).
- **R36S:** piso no `iniciaRound` ao restaurar `e0/e1`.
- Energia acima de 30 atravessa igual nas três (não é reset
  seco pra 30); Mobile intocado (referência do piso).

Versões: Mobile 0.367.0/code430 inalterado,
**3DS 0.347.0 → 0.348.0**, **R36S 2.237.0 → 2.238.0**
(154 pinos internos de versão trocados). READMEs das duas
árvores atualizados.

## Auditado limpo (sem defeito provado)

- Projétil em voo não atravessa: Mobile `projeteis.clear()`,
  3DS `proj[i].ativo=0` dos dois lados, R36S
  `memset(proj,0,...)` no round novo.
- Efeitos: Mobile limpa efeitos/rastros (partículas vivem
  ≤0,7s e a fase de K.O. dura 1,6s — morrem antes do anúncio,
  sem vazamento); 3DS `limparResiduoLuta` zera
  faíscas/shake/flash/câmera/buffer; R36S zera
  partículas/shake/flash/speedlines.
- Combo/timers/avisos zeram nas três (R36S o combo é campo do
  lutador e morre no `memset` do `iniciaLutador`).
- Vida cheia e posições de largada nas três; vencedor de time
  fica com vida +15% e quem entra vem cheio com 30 de energia.
- Revanche/menu: partida nova zera vitórias e energia volta a
  30 nas três; estado da luta anterior não vaza pra seleção.

## Evidência (host, não é aparelho)

- `testar_auditoria_limpeza_rounds.py` (nesta pasta): antes
  **FALHAS 2** (piso 3DS, piso R36S); depois **13/13 OK,
  FALHAS 0**.
- 3DS `tools/check_syntax.sh`: OK (exit 0, warnings
  pré-existentes de stubs).
- R36S `make teste` headless: **TESTE HEADLESS: OK**
  (exit 0).
- Backups pré-correção nesta pasta:
  `main-3ds-antes-0.347.0.c.bak`,
  `main-r36s-antes-2.237.0.c.bak`.

## Próximo sistema

A definir na fila de auditorias, rodada própria sem pressa.
Aparelho real e subida em bloco só quando o Guigo mandar.
