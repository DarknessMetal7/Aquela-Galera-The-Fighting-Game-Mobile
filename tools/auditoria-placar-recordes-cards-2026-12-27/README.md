# Auditoria placar/recordes/cards-galeria — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: consertar problemas/erros/bugs e continuar
fazendo o que falta. Sistema: placar/recordes/cards-galeria
nas três versões (pontuação, recorde salva e volta, card
gira frente/verso, libera ao zerar, sem Jhonatan, texto sem
corte). **Está em 65%, faltam 35%**, gate fechado, Jhonatan
fora.

## Defeitos provados e corrigidos

- **Mobile — rodapé das Pontuações mentia:** dizia
  "Arcade zerado: 0 vezes · SOMBRA jogável" mesmo sem
  nenhuma zerada (Sombra ainda bloqueado). No R36S o
  subtítulo já era condicional. Correção: "SOMBRA jogável"
  só com zerada; sem zerada, "zere pra liberar a SOMBRA".
- **Jhonatan de save antigo no placar (três):** recorde
  gravado quando ele ainda era jogável voltava com nome/
  retrato dele na tabela (Mobile string, 3DS quem=8, R36S
  lutador=7) e no recorde de Sobrevivência (3DS/R36S).
  Igual à auditoria PvP/replay: vira Darkness mantendo os
  pontos, na leitura e ao registrar (líder saneado).
- **R36S — recorde do Sombra era o estilo copiado:**
  zerar o Arcade (ou recorde de Sobrevivência) jogando de
  Sombra registrava o lutador do estilo copiado, não
  SOMBRA; Mobile/3DS já registravam o Sombra. Correção:
  líder Sombra (solo ou time, `equipeShadow`) grava 11,
  `recordeValido`/config/slots aceitam 11 e o placar
  desenha "SOMBRA" sem estourar `CHAR_NAME` (11 entradas).
  Coluna DIFICULDADE do placar afastada (encostava em
  "ETAPA 8/10"). Cena de captura 43 (placar) só de harness.

Versões: **Mobile 0.357.0/code420 → 0.358.0/code421**,
**3DS 0.341.0 → 0.342.0**, **R36S 2.232.0 → 2.233.0**
(pinos de versão dos testes internos do R36S atualizados).
READMEs das três árvores atualizados.

## Auditado limpo (sem defeito provado)

- Cards/galeria: 11 nas três (Jhonatan fora da ordem e da
  conta, Sombra por último), frente só personagem, verso
  com informações, giro frente↔verso (meio do giro
  inverte no Mobile; 3DS/R36S trocam no meio), abrir/
  trocar volta pra frente, bloqueado sem spoiler, libera
  ao zerar com ele (união global+slots, sem relock —
  auditoria save/Sombra anterior), texto do verso sem
  corte conferido na captura e nas tabelas.
- Pontuação: multiplicador por dificuldade 80/100/125/
  150% nas três, snapshot anti-farm por etapa, recorde
  registra 1x por corrida, qualifica só acima do último,
  salva e volta (SharedPreferences / RFPT3 com checksum
  e .bak / placar.txt atômico), tabela saneada contra
  save estranho (separador, gigante, fora de faixa).

## Evidência (host, não é aparelho)

- `testar_auditoria_placar_recordes_cards.py` (nesta
  pasta): antes FALHAS 14; depois 20/20 OK, FALHAS 0.
- R36S `make teste` headless: TESTE HEADLESS: OK (exit 0;
  primeira rodada 154 falhas eram só o pino de versão
  2.232.0 dos testes internos, atualizado pra 2.233.0).
- 3DS `tools/check_syntax.sh`: OK (exit 0).
- Capturas reais host conferidas (framebuffer SDL real):
  `r36s-ports/aquela-galera/capturas-reais/
  auditoria-placar-recordes-cards-2026-12-27/
  placar-sombra-2.233.png` (SOMBRA 1º FINAL!, recorde de
  Sobrevivência SOMBRA) e `card-verso-2.233.png` (verso
  do Rafael, texto sem corte, 3/11 fichas).
- Mobile: captura real Robolectric BUILD SUCCESSFUL
  (compila o MainActivity 0.358 novo) em
  `mobile/capturas-reais/
  auditoria-placar-recordes-cards-2026-12-27/luta-0.358.png`,
  Darkness × Batuta na Usina conferida.

## Próximo sistema

A definir na fila de auditorias (ex.: cenários/HUD ou
attract/demo), rodada própria sem pressa. Aparelho real e
subida em bloco só quando o Guigo mandar.
