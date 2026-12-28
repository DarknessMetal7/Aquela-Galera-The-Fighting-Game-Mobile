# Auditoria grade de seleção por personagem — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: consertar problemas/erros/bugs e continuar fazendo o
que falta. Sistema: grade de seleção por personagem nas três versões
(retrato/nome/cor de cada um, cursor sem pular nem travar, Sombra
último bloqueado). **Está em 66%, faltam 34%**, gate fechado,
Jhonatan fora.

## Defeito provado e corrigido (3DS)

- A grade do 3DS é **6+5 em duas linhas**, mas o cursor só andava
  esquerda/direita: **BAIXO era tecla morta** e **CIMA na 2ª linha
  disparava a roleta** em vez de subir pra célula de cima — embora o
  rodapé diga "D-pad escolhe". Mobile já navega a grade 4x3 nas 4
  direções (foco geométrico + toque); R36S é fileira única rolável,
  esquerda/direita basta.
- Correção (`passoSelecaoLinha`, solo e PvP): baixo desce pra mesma
  coluna (a última célula da 1ª linha, sem par embaixo, cai no
  Sombra) e da 2ª linha volta pra 1ª; cima sobe de linha e **só na
  1ª linha continua sendo a roleta** do rótulo "? ALEATÓRIO (cima)".
  No modo time, destino já escolhido desliza pra próxima célula
  livre (sem loop). Arcade/Sobrevivência repreparam igual ao
  esquerda/direita.
- Versões: **3DS 0.357.0 → 0.358.0** (VERSAO_JOGO + README);
  Mobile 0.378.0/code441 e R36S 2.246.0 inalterados (já estavam
  certos). Backup `main-3ds-antes-0.357.0.c.bak` nesta pasta.

## Auditado limpo (sem defeito provado)

- Ordem visual igual nas três: Darkness, Batuta, Nuscas, Piu, Mushi,
  Alex, Jão, Rafael, Gil, PV e **Sombra por último** (R36S: 10
  ativos + célula ALEATÓRIO, Sombra é a sombra do cursor no Y).
  Jhonatan fora da grade nas três.
- Retrato e nome de cada célula saem do mesmo índice/def nas três
  (Mobile sprite+nome do `LutadorDef`, pasta única por lutador; 3DS
  `retratoIdx` confere com a ordem do `retratos.t3s` e `nomeCurto`
  bate célula a célula; R36S sprite+rótulo do mesmo índice,
  `CHAR_DIR` único). Nenhum retrato trocado.
- Cor tema canônica igual nas três por personagem (tabela
  `corTemaCard`/`CARD_TEMA` conferida nos 11).
- Sombra bloqueado até zerar nas três, com cadeado na célula
  (Mobile/3DS) e aviso com cadeado (R36S); confirmar bloqueado não
  entra (trava central já auditada).
- Cursor: Mobile alcança as 11 células nas 4 direções (simulação
  do foco geométrico, BFS completa, nenhuma célula morta); 3DS
  esquerda/direita cicla as 11 e agora baixo/cima troca de linha;
  R36S esquerda/direita cicla 10 ativos + aleatório pulando o
  Jhonatan, sem travar.

## Testes (host, não é aparelho)

- `testar_auditoria_grade_selecao.py` (nesta pasta): antes **4
  falhas** (baixo/cima solo, baixo/cima PvP, token); depois
  **FALHAS 0** (64 checagens).
- 3DS `tools/check_syntax.sh`: **OK** (avisos de stub pré-existentes).
- R36S `make teste` headless: **TESTE HEADLESS: OK**.
- Mobile captura real Robolectric **BUILD SUCCESSFUL**.

## Capturas reais host conferidas

- `capturas-reais/auditoria-grade-selecao-2026-12-27/`
  `captura-real-mobile-0.378-darkness-batuta-usina-selecao.png` —
  grade 11, retrato/nome batendo em cada célula, Sombra último com
  cadeado, selo 1P no Darkness.
- `captura-real-mobile-0.378-darkness-batuta-usina.png` — luta
  Darkness × Batuta na Usina, PRIMEIRO GOLPE, HUD/retratos certos.
  Host não é aparelho.

## Próximo sistema sugerido

Tela VS/entrada dos lutadores por personagem, ou placar/recordes
por personagem. Aparelho real e subida em bloco só quando o Guigo
mandar.
