# Auditoria pausa/fim de luta/rounds/tempo — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: consertar problemas/erros/bugs e continuar
fazendo o que falta. Sistema: pausa/fim de luta/rounds/tempo
nas três versões. **Está em 65%, faltam 35%**, gate fechado,
Jhonatan fora.

## Defeito provado e corrigido

A regra canônica do tempo esgotado (declarada no 3DS 0.125.0
e no R36S 2.06.0, com a CPU lendo o mesmo sinal) é: **1v1 sem
Sombra decide por vida bruta; time (2v2/3v3) ou Sombra em
campo decide por fração da barra**. Empate é igualdade na
medida que vale.

- **Mobile decidia sempre por fração:** no 1v1, Batuta com
  66/132 (50%) perdia pro Piu com 60/96 (62,5%) só no
  celular — no 3DS/R36S ele vencia por vida bruta (66 > 60).
  Correção em `fimDoRound` (`tempoFracao = formatoN > 1 ||
  assombrado`) e no `cpuRelogioRegime`, que lia o sinal
  errado junto.
- **R36S decidia sempre por vida bruta:** em time/Sombra,
  frações iguais com vida máxima diferente (ex.: 660/1320 x
  480/960, os dois 50%) davam vencedor em vez de empate.
  Correção no timeout de `atualizaLuta` (fração por
  multiplicação cruzada inteira) e no `cpuRelogioRegime`.
- 3DS já estava canônico, sem mexer.

K.O. não muda em nenhuma (quem caiu perde; K.O. duplo é
empate sem somar vitória nas três).

Versões: **Mobile 0.360.0/code423 → 0.361.0/code424**,
3DS 0.344.0 inalterado, **R36S 2.234.0 → 2.235.0**
(154 pinos internos de versão trocados). READMEs das duas
árvores atualizados.

## Auditado limpo (sem defeito provado)

- Pausa: não abre na tela de fim nas três (no fim o botão
  confirma revanche); congela a simulação/relógio e limpa a
  entrada pendente; voltar ao menu pela pausa registra/
  devolve pontos da tentativa sem farm.
- Rounds: melhor de 3 no solo, eliminação em time com
  vencedor ficando (+15%), empate derruba os dois lados e
  empate de partida se os dois times acabam juntos — sem
  travar nem contar vitória errada.
- Revanche só na tela de fim (Mobile fase 3, 3DS A/B,
  R36S confirma/volta), campeão vê o final antes do menu.
- Tempo infinito/treino não decrementa nas três.

## Evidência (host, não é aparelho)

- `testar_auditoria_pausa_fim_luta_rounds_tempo.py` (nesta
  pasta): antes FALHAS 4 (Mobile tempo, Mobile CPU, R36S
  tempo, R36S CPU); depois **27/27 OK, FALHAS 0**.
- R36S `make teste` headless: **TESTE HEADLESS: OK**
  (exit 0).
- 3DS `tools/check_syntax.sh`: OK (exit 0, warnings
  pré-existentes de stubs).
- Backups pré-correção nesta pasta:
  `MainActivity-antes-0.360.0.kt.bak`,
  `main-r36s-antes-2.234.0.c.bak`.

## Próximo sistema

A definir na fila de auditorias, rodada própria sem pressa.
Aparelho real e subida em bloco só quando o Guigo mandar.
