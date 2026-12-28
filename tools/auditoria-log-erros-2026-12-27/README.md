# Auditoria log/erros/tela de erro — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: consertar problemas/erros/bugs e continuar
fazendo o que falta. Sistema: log persistente, erros e tela
de erro nas três versões (abertura/versão/aparelho, tela,
rotação 512 KiB, sessão anterior, storage falhando, sem
dado pessoal, tela de erro quando possível).
**Está em 65%, faltam 35%**, gate fechado, Jhonatan fora.

## Defeitos provados e corrigidos

- **Rotação bloqueada crescia sem teto (três versões).**
  Com o `.log.1` travado/corrompido (ex.: diretório não
  vazio no SD), o `rename` falhava e o código seguia
  anexando no arquivo já acima de 512 KiB pra sempre —
  log enchendo o cartão. Agora, se a rotação falhar, o
  arquivo recomeça (`wb`/sem append): o teto manda.
  C: `log_jogo.c` (3DS e R36S, cópias idênticas);
  Mobile: `LogJogo.gravar` confere o `renameTo`.
- **Mobile não cortava erro repetido.** O C corta
  evento+detalhe iguais depois de 3; o Mobile gravava
  linha + pilha (até 12 mil caracteres) a cada repetição
  (ex.: `bip_falhou` em loop), enchendo o log e apagando
  a abertura na rotação. Agora `registrar` devolve
  `Boolean`, corta depois de 3 igual ao C e `erro` não
  regrava a pilha do repetido cortado.
- **Crash do R36S sem última tela e com hora velha.** O
  prefixo do `crash_sinal` era montado na abertura: hora
  da abertura e nenhuma tela. Agora é remontado a cada
  evento gravado (eventos são raros), com hora e
  `tela=` do último evento; o tratador de sinal segue só
  com open/write/close.
- **Tela de erro Mobile cortava em retrato estreito.**
  Texto em tamanho fixo (mensagem de 90 caracteres e
  caminho de 58 por linha) passava das bordas em tela
  estreita. Agora escala pela largura
  (`width/720`, preso entre 0,45 e 1,2).
- **Rabo do log Mobile podia ler do lugar errado.**
  `skip()` pode pular menos que o pedido e o
  `readBytes()` lia o resto inteiro; a detecção de
  sessão anterior podia olhar o trecho errado. Agora
  insiste no skip e lê só os últimos 16 KiB.
- De quebra: reiniciar o log C depois de encerrar não
  herdava mais a tela da sessão anterior.

## Auditado limpo (sem defeito provado)

- Abertura grava versão real nas três (Mobile versão do
  pacote + aparelho/Android/tela/heap; 3DS modelo
  genérico/formato/memória; R36S plataforma), tela troca
  sem repetir, detalhe com quebra vira uma linha,
  encerramento limpo e sessão anterior sem encerramento
  virando aviso na abertura seguinte.
- Storage falhando (pasta inexistente/SD ausente): o log
  engole a falha e o jogo segue; Mobile ainda tem o
  espelho interno se o externo falhar.
- Sem dado pessoal: nada de IP, hostname, nome de
  aparelho de rede, texto digitado (iniciais do recorde
  ficam fora do log de botão) ou save.
- Tela de erro nas três: Mobile `TelaErroView`, 3DS
  console na tela de cima, R36S caixa de mensagem SDL —
  todas dizendo onde está o log pra mandar pro Darkness.

## Versões locais

Mobile **0.372.0/code435**, 3DS **0.353.0**, R36S
**2.242.0** (154 pinos de versão do teste headless
trocados). READMEs das três árvores atualizados.
Backups nesta pasta: `MainActivity-antes-0.371.0.kt.bak`,
`log_jogo-antes.c.bak`, `main-3ds-antes-0.352.0.c.bak`,
`main-r36s-antes-2.241.0.c.bak`.

## Evidência (host, não é aparelho)

- `testar_auditoria_log_erros.py` (nesta pasta): compila
  o `log_jogo.c` real no host e exercita
  abertura/tela/erro repetido/sessão anterior/rotação
  normal e bloqueada/storage falhando/crash por sinal,
  mais checagens estáticas do Mobile. Antes da correção
  FALHAS 7; depois 22/22 OK, FALHAS 0.
- 3DS `tools/check_syntax.sh`: OK (exit 0; warnings
  antigos de stubs).
- R36S `make teste` headless: TESTE HEADLESS: OK
  (exit 0, após trocar os 154 pinos de versão).
- Mobile sem gradlew local: compilação só no CI quando
  o Guigo mandar subir; mudança local no `LogJogo` e na
  `TelaErroView`.

## Próximo sistema

A definir na fila de auditorias, rodada própria sem
pressa. Falta ainda: aparelho real, subida em bloco só
quando o Guigo mandar, voz gravada, foto boa do
Jhonatan, veredito lado a lado e decisão do tamanho do
lutador no Mobile.
