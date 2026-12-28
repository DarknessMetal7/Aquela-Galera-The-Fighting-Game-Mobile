# Auditoria save corrompido/antigo — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: consertar problemas/erros/bugs e continuar
fazendo o que falta. Sistema: save corrompido/antigo nas três
versões (arquivo truncado, valor absurdo, versão antiga, sem
travar nem inventar desbloqueio, preservando o que der).
**Está em 66%, faltam 34%**, gate fechado, Jhonatan fora.

## Defeitos provados e corrigidos

- **Card liberado não provava a zerada (três versões).**
  Card só libera zerando o Arcade, mas se o contador de
  zeradas corrompia/sumia (Mobile chave com tipo errado,
  3DS RFZE1+`.bak` ruins nos slots, R36S linha
  `zeradas_arcade` estragada) e os cards estavam bons, o
  Sombra relockava mesmo com a prova no save. Agora card
  liberado dá piso de 1 zerada (nunca diminui; sem card
  não inventa nada), igual ao placar `venceu=1` do R36S.
  Mobile em `carregarOpcoes`, 3DS em `carregarCards`,
  R36S no `carregaConfig` só com os cards do arquivo
  (card da sessão não ressuscita desbloqueio se o cartão
  manda bloqueado). Caso interno novo no bloco da Sombra
  do R36S: contador lixo + `cards_liberados` = piso 1.
- **Máscara de cards absurda virava todos os cards
  (Mobile).** Valor >4095 (nunca gravado pelo jogo) caía
  no `coerceIn` e ligava os 12 bits. Agora faixa
  impossível é chave recusada (0), igual 3DS
  (`mask>=4096` recusa o arquivo) e R36S (string exata
  de 12); a união entre slots preserva o que os outros
  provam.

## Auditado limpo (sem defeito provado)

- 3DS: fuzz dos 9 parsers reais extraídos do `main.c`
  (RFPT3/RFPT2/RFPT1, RFDS1, RFBG1, RFSV1, RFAC1, RFCT1,
  RFZE1, RFCD1, RFSL1) com ASan/UBSan: 5.091 casos de
  truncamento em todo ponto, bitflip em todo bit, lixo
  depois do CHK e valor absurdo com checksum válido —
  nenhuma mutação aceita mudando o valor (só equivalências
  benignas: perder o `\n` final, caixa do hex do CHK,
  zero à esquerda do CHK virando espaço; RFPT1 antigo sem
  checksum aceita placar na faixa, como sempre). Fallback
  `.bak`, escrita atômica e migração slot 1 intactos.
- R36S: linha longa descartada inteira, inteiro estrito
  (lixo após o número recusa a linha), teto de 64 KiB,
  chave ruim ignorada sozinha, desafios 35 antigo
  remapeado, slots antigos migram pro slot 1.
- Mobile: leitura isolada por chave (tipo errado só
  derruba a chave), tetos de texto em sequência/desafios/
  recordes, permutação de controles tudo-ou-nada, save
  0.152/0.153 migra pro Slot 1 sem inventar desbloqueio.
- Contador absurdo de zeradas segue clamp no teto
  999999 no Mobile/R36S (preserva o desbloqueio alegado;
  3DS recusa pelo checksum) — desenho documentado, sem
  mexer.

## Versões locais

Mobile **0.373.0/code436**, 3DS **0.354.0**, R36S
**2.243.0** (155 pinos de versão do teste headless
trocados). READMEs das três árvores atualizados.
Backups nesta pasta: `MainActivity-antes-0.372.0.kt.bak`,
`main-3ds-antes-0.353.0.c.bak`,
`main-r36s-antes-2.242.0.c.bak`.

## Evidência (host, não é aparelho)

- `testar_auditoria_save_corrompido.py` (nesta pasta):
  antes da correção FALHAS 6; depois 17/17 OK, FALHAS 0
  (inclui o fuzz 3DS acima, 5.091 casos, ruins 0).
- 3DS `tools/check_syntax.sh`: OK (exit 0; warnings
  antigos de stubs).
- R36S `make teste` headless: TESTE HEADLESS: OK
  (exit 0, com o caso novo do piso pelos cards).
- Mobile sem gradlew local: compilação só no CI quando
  o Guigo mandar subir; mudança local em `carregarOpcoes`.

## Próximo sistema

A definir na fila de auditorias, rodada própria sem
pressa. Falta ainda: aparelho real, subida em bloco só
quando o Guigo mandar, voz gravada, foto boa do
Jhonatan, veredito lado a lado e decisão do tamanho do
lutador no Mobile.
