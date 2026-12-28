# Auditoria telas/proporções — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: consertar problemas/erros/bugs e continuar
fazendo o que falta. Sistema: telas/proporções nas três
versões (Mobile retrato/paisagem e telas diferentes, 3DS
telas de cima/baixo, R36S resolução, sem corte nem botão
fora). **Está em 66%, faltam 34%**, gate fechado, Jhonatan
fora. Tamanho do lutador no Mobile segue decisão pendente
dele — não mexido.

## Defeito provado e corrigido (Mobile)

- **Tela de erro estourava em tela baixa.** A `TelaErroView`
  escalava só pela largura (`width/720`, teto 1,2): a última
  linha caía em y=548 numa tela de 960x540, y=530 em
  854x480 e y=397 em 640x360 — abaixo da tela, justamente
  na tela que explica o erro e onde está o log. A mensagem
  de erro (até 90 chars numa linha só) também cortava nas
  bordas. Agora a escala é `min(largura/720, altura/620)` e
  mensagem/caminho quebram pela largura medida (92% da
  tela), igual aos balões do jogo. Última linha depois:
  y=400 em 960x540, y=356 em 854x480, y=267 em 640x360,
  retrato estreito segue cabendo.
- Irmãs conferidas: 3DS mostra o erro no console da tela de
  cima (linhas curtas, sem estourar) e o R36S usa a caixa de
  mensagem do SDL, que quebra o texto sozinha — sem o
  defeito, sem mexer.

## Auditado limpo (sem defeito provado)

- Mobile: letterbox 960x540 com escala uniforme em 14 telas
  (16:9, 20:9, 4:3, quadrada, retrato, ultrawide, 480x320):
  área sempre inteira e centrada, fundo estendido nas
  bordas, toque com a mesma conta do desenho (ida e volta
  exata). Paisagem forçada + redimensionável + recorte da
  câmera no manifesto. Botões literais, direcional, pausa e
  SOCO/CHUTE/ESPECIAL/TAUNT (Pequeno/Normal/Grande, com
  rótulo) dentro da área; textos literais sem cortar.
- 3DS: cima 400x240 / baixo 320x240, sem 3D (Old igual ao
  New). Botões e direcional touch inteiros na tela de baixo
  e sem sobreposição entre si; retângulos literais dentro
  da tela de cima.
- R36S: lógico 640x480 com `SDL_RenderSetLogicalSize`
  (letterbox do SDL no jogo e na captura): 640x480, 720x720,
  1280x720, 1024x600, 480x320, retrato e 1920x1080 sem
  esticar; textos literais medidos sem cortar.

## Testes

`testar_auditoria_telas_proporcoes.py`: antes da correção
5 falhas (tela de erro em 960x540/854x480/640x360 + escala
só-largura); depois **FALHAS 0**. Host não é aparelho:
notch/furo de câmera e toque físico só o aparelho prova.

## Versões locais

Mobile **0.374.0/code437** (única que mexeu), 3DS
**0.354.0**, R36S **2.243.0**. Backup do MainActivity
antes em `MainActivity-antes-0.373.0.kt.bak` nesta pasta.
