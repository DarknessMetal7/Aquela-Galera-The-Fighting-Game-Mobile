# Auditoria som/narrador — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: consertar problemas/erros/bugs e continuar
fazendo o que falta. Sistema: som/narrador nas três versões
(BGM por cenário, efeitos, narrador 3/5/7+, volumes,
mudo/pause). **Está em 65%, faltam 35%**, gate fechado,
Jhonatan fora. Voz do narrador é TTS pt-BR embutida, não é
voz gravada humana.

## Defeito provado e corrigido (Mobile + R36S; 3DS já fazia certo)

- Desligar o Som/Efeitos só impedia efeito **novo**: a frase do
  narrador já tocando (1,3–1,8s conforme o marco) e os efeitos
  em curso seguiam até o fim com o som desligado. No Mobile,
  sair do app (`pausarLoop`) parava música e TTS de reserva,
  mas a frase embutida e os efeitos seguiam tocando fora do app.
  O 3DS já cortava os canais de efeito ao desligar o Som
  (`audioAtualizar`), então era quebra de paridade.
- Correção: Mobile `pararEfeitos()` (para/libera trilhas de
  efeito + narrador, TTS de reserva e bip) chamado ao desligar
  o Som nas Opções e no `pausarLoop`; R36S `limpaVozes()` ao
  desligar Efeitos nas Opções. Música continua opção separada.
- Versões: **Mobile 0.350.0/code413 → 0.351.0/code414**,
  3DS 0.338.0 inalterado, **R36S 2.230.0 → 2.231.0**
  (155 pinos internos de versão + READMEs).

## Auditado limpo (sem defeito provado)

- Pacote do narrador idêntico nas três (mesmo md5), marcos
  3/5/7/10/…/40, frases dentro do pacote e ≤2s
  (3=1,80s, 5=1,47s, 7=1,33s).
- Emoção: 3 entediado / 5 entusiasmo / 7+ empolgado no volume
  (Mobile/R36S 0,90/0,95/1,0; 3DS 0,72/0,82/0,88) e no
  pitch/rate do TTS de reserva do Mobile.
- Marco uma vez por combo nas três; frase nova corta a anterior.
- BGM: tema do cenário na luta, menu fora dela (Mobile splash
  em silêncio, intro/história tema do show), música desligada
  não gera/toca nas três.
- Efeito novo respeita o mudo nas três.

## Evidência (host, não é aparelho)

- `testar_auditoria_som_narrador.py` (nesta pasta): antes da
  correção FALHAS 3 (Mobile toggle, Mobile pause, R36S toggle);
  depois 21/21 OK, FALHAS 0.
- R36S `make teste` headless: TESTE HEADLESS: OK (exit 0).
- 3DS `tools/check_syntax.sh`: OK (exit 0; warnings antigos de
  comentário aninhado, sem relação com esta rodada).
- Mobile sem gradlew local: compilação só no CI quando o Guigo
  mandar subir; mudança é pequena e espelha o padrão existente
  de `encerrarRecursos`.

## Próximo sistema

Controles/entrada ou PvP/replay, rodada própria sem pressa.
Aparelho real e subida em bloco só quando o Guigo mandar.
