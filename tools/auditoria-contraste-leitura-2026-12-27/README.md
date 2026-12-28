# Auditoria contraste/leitura — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: consertar problemas/erros/bugs e continuar
fazendo o que falta. Sistema: contraste/leitura nas três
versões (texto sobre cenário claro/escuro, HUD, menus,
seleção, sem texto sumindo). **Está em 66%, faltam 34%**,
gate fechado, Jhonatan fora.

## Defeito provado e corrigido (Mobile)

- **Nome da célula da grade sumia sobre arte clara.** No
  Mobile o nome curto (branco, 12px, só sombra) caía direto
  sobre o retrato da célula: medido na captura real 0.374,
  contraste mediano do branco contra a faixa atrás do nome
  era **3,3 no Jão** (camiseta branca), **3,5 no Piu**
  (azul claro) e **4,2 no Mushi** — abaixo de 4,5 pra texto
  pequeno. As irmãs já tinham fundo: 3DS põe o nome sobre a
  célula escura (retrato acima, nome embaixo) e o R36S
  sobre o painel diagonal. Agora o Mobile desenha uma faixa
  escura `argb(200,8,5,20)` atrás do nome, antes dos selos
  de time/1P/2P: branco sobre a faixa mesmo com arte branca
  pura atrás dá **10,97**. Só desenho; layout/toque intactos.

## Auditado limpo (sem defeito provado)

- Pares reais medidos (WCAG): branco/placa roxa selecionada
  7,10; branco/placa vermelha 6,47; lavanda/menu escuro
  10,14; cinza apagado (versão/bloqueado)/menu 5,64;
  dourado/menu 12,62; balão de fala escuro/branco 15,46;
  preto/dourado do selo 1P 13,71; anúncios com contorno
  escuro (céu 8,32, verde 8,55, dourado/vermelho do combo
  4,34 em texto grande).
- Helpers com sombra nas três: Mobile `texto()` sombra
  preta, 3DS `textoM` sombra preta (+1,+1), R36S
  `textoSombra/textoGrosso` sombra escura. Nome do HUD com
  contorno preto no Mobile; ENERGIA/nome do cenário com
  preto deslocado atrás; timer branco/vermelho claro sobre
  placa preta.
- Cenários escuros no geral (luminância mediana dos PNG:
  Usina 21, Praça 58, Terror 25, Prática 32 em 0–255) e o
  véu do jogo escurece mais; faixas atrás de nome/anúncio/
  combo/energia medidas nos 4 cenários sem texto sumindo
  (anúncio e combo têm contorno).
- Tela de baixo do 3DS: fundo gradiente escuro, textos
  claros (o mais apagado, 150/130/185, dá 5,64).
- Piscadas: "TOQUE OU APERTE START" firme fora do Normal
  (acessibilidade) e visível no ciclo; no 3DS o meio ciclo
  é branco alfa 140 sobre a placa selecionada, ainda legível.

## Testes

`testar_auditoria_contraste_leitura.py`: antes 2 falhas
(faixa do nome + versão); depois **FALHAS 0**. Captura real
host (Robolectric) da seleção e da luta conferidas.
Host não é aparelho: brilho da tela no sol só o aparelho prova.

## Versões locais

Mobile **0.375.0/code438** (única que mexeu), 3DS
**0.354.0**, R36S **2.243.0**. Backup do MainActivity
antes em `MainActivity-antes-0.374.0.kt.bak` nesta pasta.
