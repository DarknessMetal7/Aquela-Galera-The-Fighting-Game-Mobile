# Auditoria entrada/buffer/comandos especiais — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: consertar problemas/erros/bugs e continuar
fazendo o que falta. Sistema: entrada/buffer/comandos
especiais nas três versões (buffer 8f, comandos de
especial/super, dash de toque duplo, sem comando fantasma
nem perdido; SOCD última apertada já auditado antes).
**Está em 65%, faltam 35%**, gate fechado, Jhonatan fora.

## Defeitos provados e corrigidos

- **3DS: aperto durante hitstop/congelada do super se
  perdia.** Os returns do congelamento vinham antes de
  `atualizarLutador` guardar o buffer, então o botão
  apertado no impacto/congelada sumia seco (o remoto do
  PvP já acumulava em `remotoDown`). Mobile guarda por
  evento e o R36S captura no freeze. Correção:
  `capturarBufferCongelado()` nos dois ramos do freeze,
  traduzindo o controle e guardando no buffer de 8f,
  sem armar tonto/guarda quebrada e sem capturar em
  attract/replay/pausa; gravando a sequência do boneco,
  o aperto é do boneco.
- **3DS: comando do super fora do canônico.** Era 20f
  por passo + 18f de pronto: a sequência lenta
  (baixo/frente a cada 20f) completava só aqui, e
  segurar o baixo até expirar travava o token e o
  comando não rearmava. Agora janela total de 48f do
  primeiro baixo + 14f de pronto, igual Mobile/R36S,
  e expirar limpa o token (baixo segurado rearma).
- **R36S: janela do dash menor e dash fantasma.** O
  toque duplo era 16f (toque a 17–19f perdia o dash só
  aqui; Mobile 0,32s ≈ 19f, 3DS 19f) e o dash saía
  agachado/no ar (baixo+trás duas vezes virava dash).
  Agora 19f e exige chão e não agachado, igual às irmãs
  (frente e trás).
- **Mobile: agachado velho comia dash/pulo.** O dash e o
  pulo liam o `agachado` do quadro anterior: soltar o
  baixo e tocar a direção, ou cima com baixo segurado
  vencendo no SOCD, perdia o comando. Agora o agachado
  do quadro atual é calculado antes do dash/pulo, igual
  3DS/R36S.

## Auditado limpo (sem defeito provado)

- Buffer único de 8f nas três, com tipo/direção do
  aperto guardados; cancel só no acerto.
- Especial direcional: prioridade super > cima (único)
  > baixo (forte) > frente > trás no Mobile/3DS;
  variante frente/tras do aperto guardada no R36S.
- Super rápido (0/6/12/18f) completa nas três; lento
  (0/20/40/60f) não completa em nenhuma.
- SOCD última apertada segue nas três (auditoria de
  controles anterior).

## Versões locais

Mobile **0.371.0/code434**, 3DS **0.352.0**, R36S
**2.241.0** (154 pinos de versão do teste headless
trocados). READMEs das três árvores atualizados.
Backups nesta pasta: `MainActivity-antes-0.370.0.kt.bak`,
`main-3ds-antes-0.351.0.c.bak`,
`main-r36s-antes-2.240.0.c.bak`.

## Evidência (host, não é aparelho)

- `testar_auditoria_entrada_buffer_comandos.py` (nesta
  pasta): antes da correção FALHAS 11 (captura no
  freeze 3DS, janela/dash agachado R36S, agachado velho
  Mobile, super 3DS); depois 27/27 OK, FALHAS 0.
- 3DS `tools/check_syntax.sh`: OK (exit 0; warnings
  antigos de stubs).
- R36S `make teste` headless: TESTE HEADLESS: OK
  (exit 0, após trocar os 154 pinos de versão).
- Mobile sem gradlew local: compilação só no CI quando
  o Guigo mandar subir; mudança pequena e local
  (mover o cálculo do agachado pra antes do dash).

## Próximo sistema

A definir na fila de auditorias, rodada própria sem
pressa. Aparelho real e subida em bloco só quando o
Guigo mandar.
