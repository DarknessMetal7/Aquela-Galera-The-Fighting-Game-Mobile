# Auditoria controles/entrada/pause — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: consertar problemas/erros/bugs e continuar
fazendo o que falta. Sistema: controles/entrada/pause nas
três versões (botões, direcional, SOCD última apertada,
buffer, pause/voltar, toque 3DS, configuráveis, sem botão
morto nem preso). **Está em 65%, faltam 35%**, gate
fechado, Jhonatan fora.

## Defeito provado e corrigido (Mobile; 3DS/R36S já faziam certo)

- Pausar não limpava a entrada pendente no Mobile: o
  buffer de 8f, o toque duplo do dash e o leitor do SUPER
  congelavam na pausa (o `atualizar` retorna antes de
  decair o buffer) — apertou, pausou por minutos, voltou
  e o golpe/dash/super velho executava. O 3DS já chamava
  `limparEntradaPendente()` ao pausar e o R36S limpava
  buffer/super/dash no `pausaAlterna`, então era quebra
  de paridade. Sair do app já limpava (`limparEntradaAoSair`).
- Correção: `limparEntradaPendente()` no Mobile (buffer,
  toque do dash local/remoto, passo/janela/pronto do
  SUPER do jogador local), chamado ao pausar e quando a
  pausa do amigo chega no PvP. Estado da luta (reversal
  armado, plano da CPU) congela como sempre.
- Versões: **Mobile 0.351.0/code414 → 0.352.0/code415**,
  3DS 0.338.0 e R36S 2.231.0 inalterados.

## Auditado limpo (sem defeito provado)

- SOCD última apertada idêntico nas três (borda sobe =
  vencedor, soltar reassume, desempate direita/baixo),
  simulado no teste.
- Buffer único de 8f nas três.
- Sem botão preso: Mobile `ACTION_CANCEL` e sair do app
  soltam ponteiros/apertados; 3DS toque só na luta,
  direcional OU botão, centro morto; R36S aperto travado
  até o passo consumir (tela >60Hz não perde aperto).
- Configuráveis: remapear troca sem duplicar/sumir
  (3DS `girarBotao`, Mobile `girarMapa`, R36S mapas
  pad/tecla separados).
- Pause não abre na tela de fim nas três; voltar Android
  pausa/volta sem fechar no meio da luta.

## Evidência (host, não é aparelho)

- `testar_auditoria_controles.py` (nesta pasta): antes da
  correção FALHAS 3 (pausar, pausa do amigo, helper);
  depois 18/18 OK, FALHAS 0.
- R36S `make teste` headless: TESTE HEADLESS: OK (exit 0).
- 3DS `tools/check_syntax.sh`: OK (exit 0).
- Mobile sem gradlew local: compilação só no CI quando o
  Guigo mandar subir; mudança pequena, espelha o padrão
  de `limparEntradaAoSair`.
- Capturas reais host conferidas em
  `mobile/capturas-reais/auditoria-controles-2026-12-27/`:
  R36S 2.231 Darkness×Batuta PRIMEIRO GOLPE na Usina e
  3DS 0.338 com painel touch (direcional à esquerda,
  A Soco vermelho, sem escudo azul).

## Próximo sistema

PvP/replay ou desempenho/heap, rodada própria sem pressa.
Aparelho real e subida em bloco só quando o Guigo mandar.
