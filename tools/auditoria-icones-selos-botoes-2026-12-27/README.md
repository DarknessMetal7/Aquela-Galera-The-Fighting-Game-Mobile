# Auditoria ícones/selos/botões — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: consertar problemas/erros/bugs e continuar
fazendo o que falta. Sistema: ícones/selos/botões nas três
versões (cadeado Sombra, 1P/2P, botões, símbolos claros sem
depender só de cor). **Está em 66%, faltam 34%**, gate
fechado, Jhonatan fora. Só desenho; lógica/toque intactos.

## Defeitos provados e corrigidos (teste antes: 7 falhas)

- **Cadeado do bloqueado só existia na seleção do 3DS.**
  Mobile: célula do Sombra na grade era só silhueta escura
  sem símbolo (captura real 0.375: lia como lutador comum
  apagado) e os cards bloqueados usavam o emoji 🔒, que
  depende da fonte do aparelho. R36S: nenhum cadeado em
  tela nenhuma (card = só `???`, aviso da Sombra = só
  texto). 3DS: seleção tinha cadeado, cards não.
  Agora as três desenham o mesmo cadeado por código
  (arco + corpo dourado + buraco escuro, geometria do
  `cadeadoM` do 3DS): Mobile seleção (véu + cadeado na
  célula) e cards (galeria/frente/verso, emoji fora);
  3DS cards (galeria/frente/verso, escalando com o giro);
  R36S cards (miniatura/frente/verso) e aviso
  "SOMBRA BLOQUEADA!" na seleção.
- **R36S sem selo 2P na seleção.** Só mostrava o 1P já
  escolhido no passo do oponente; quem estava escolhendo
  não tinha selo. Agora 1P no passo 0 e 2P (vermelho, canto
  direito da célula) no passo 1, igual Mobile/3DS.

## Auditado limpo (sem defeito provado)

- Botões de luta com rótulo de texto além da cor: Mobile
  SOCO vermelho/CHUTE azul/ESPECIAL roxo/TAUNT dourado com
  nome embaixo do círculo (forma ●▲■◆ opcional na
  acessibilidade); 3DS touch letra do botão físico + nome
  da ação dentro do círculo colorido nas mesmas cores;
  R36S sem botão na tela (pad), nomes de ação nas opções.
- Ícones de menu do Mobile desenhados por código, sempre
  ao lado do texto do item (nunca só o símbolo).
- Selos 1P/2P Mobile/3DS, selo de ordem do time, selo
  J1/J2 de espelho e `???`/silhueta do card bloqueado nas
  três.

## Testes (host, não é aparelho)

- `testar_auditoria_icones_selos_botoes.py`: antes 7
  falhas, depois **FALHAS 0** (16 checagens).
- R36S `make teste` headless: **TESTE HEADLESS: OK**.
- 3DS `tools/check_syntax.sh`: **OK** (avisos de stub
  pré-existentes).
- Mobile captura real Robolectric: ver capturas abaixo.

## Versões locais

- Mobile **0.376.0/code439**, 3DS **0.355.0**,
  R36S **2.244.0** (pinos de versão dos testes internos
  atualizados). Backups `.bak` nesta pasta.

## Capturas reais host

- `capturas-reais/auditoria-icones-selos-botoes-2026-12-27/`
  (seleção com cadeado na célula do Sombra + luta com
  botões rotulados). Host não é aparelho.

## Próximo sistema sugerido

Textos/avisos de ajuda e comandos por personagem, ou
símbolos de dificuldade/modo nos menus.
