# Fechamento da rodada — 2026-12-26 (madrugada, LOCAL, sem subir)

Verificação independente das frentes 1 (triplo4 Batuta) e 2
(cenários Praça/Prática). Estado honesto mantido: **está em
60%, faltam 40%**; não pronto, não igual ao vídeo, gate
fechado, Jhonatan fora do jogável.

## Versões/contagens conferidas nos arquivos

- Mobile **0.262.0/code325**: `VERSAO_JOGO`, gradle e README
  batem; workflow 56 partes / 5.635 sprites e confere
  `cenarios/praca.png`; rodolpho 627 PNG (24 `q_*`), 24
  tokens `q_*` no código, blend declarado 493→469/904;
  cenários bar/terror/treino/praca presentes.
- 3DS **0.238.0**: `#define VERSAO_JOGO` e README batem;
  `gfx/` com 1.962 arquivos, `remontar_gfx.py` exit 0
  remontando 30.619.683 B / 1.962 entradas / sha256
  `97059e76…24c8b` (partes 15.309.841+15.309.842); pinos do
  remontador batem. `gfx.zip` inteiro não fica na árvore —
  as partes são o canônico, como declarado.
- R36S **2.139.0**: `#define VERSAO`, título/README batem;
  154 pinos `strcmp(VERSAO,"2.139.0")`, 0 pinos 2.138.0;
  `gamedata/cenarios/` com bar/praca/treino.
- Nada das frentes 1–2 pela metade encontrado; nenhuma
  divergência a corrigir nesta verificação.

## Testes host rerodados no fechamento (todos exit 0)

- Gate host `tools/testar_gate_host_2026_12_26.py` — 0.
- Mobile: cenários, triplo4-batuta, triplo4-darkness,
  triplo3-batuta, triplo3-darkness, triplo2-batuta,
  triplo2, Usina, HUD vídeo (20/20), cenário Usina viva
  v50 (vermelho antigo atualizado) — 0 os dez.
- Mobile comprovação Robolectric — 0, BUILD SUCCESSFUL:
  Arcade zerado 3× (CAMPEAO ×3), Sombra bloqueado→liberado,
  autosave ao voltar ao menu, 3 slots sem relock, reabrir
  mantém, narrador marcos 3/5/7, `intro_video=2` no log.
- 3DS: `test_cenarios_usina.py` (vermelho antigo
  atualizado), paridades triplo/triplo2/triplo2-batuta/
  triplo3-darkness/triplo3-batuta/triplo4-darkness/
  triplo4-batuta — 0 as oito; `check_syntax.sh` 0;
  `remontar_gfx.py` 0.
- 3DS comprovação — 0: Arcade zerado 3×, Sombra
  bloqueado→liberado, autosave, slots 1/2/3 sem relock,
  narrador som3/som5/som7 no resumo, 45 checks `ok`.
- R36S: paridades triplo…triplo4-batuta — 0 as sete;
  `make teste CFLAGS=-O0` — 0, TESTE HEADLESS OK (zera 3×,
  Sombra bloqueado→liberado, autosave/3 slots sem relock,
  intro/telas, versão 2.139.0 nos checks).
- Nenhum vermelho nesta rerodada. (A primeira chamada do
  HUD foi com caminho errado meu — exit 2 de arquivo
  inexistente; no caminho certo, exit 0. A comprovação
  Mobile chamada com `sh` falhou no `pipefail`; com `bash`,
  exit 0. Nenhum dos dois é defeito do jogo.)

## Capturas reais host finais (versões atuais, conferidas)

Geradas no fechamento porque as da frente 1 eram da versão
anterior (0.261/0.237/2.138); as de Praça da frente 2 já
eram das atuais e foram reconferidas.

- Mobile 0.262 Usina: `mobile/capturas-reais/fechamento-2026-12-26/captura-real-fechamento-0.262-usina-darkness-batuta.png`
  — HUD/retratos roxos legíveis, PRIMEIRO GOLPE!, botões em
  escada, sem caixa preta; lutador grande (~62–67%, decisão
  pendente do Guigo, não mexido), guindaste/corrente
  pequenos no alto à direita.
- Mobile 0.262 Praça: `.../captura-real-fechamento-0.262-praca-darkness-batuta.png`
  (+ reconferida `cenarios-2026-12-26/depois-mobile-praca.png`)
  — coreto/torre/fonte/barraca pintados, nome do cenário no
  HUD, retratos ok; cordões de luzinhas cruzam na altura
  dos lutadores.
- 3DS 0.238: `3ds/capturas-reais/fechamento-2026-12-26/2026-12-26-3ds-0.238.0-fechamento-host-darkness-batuta-q198.png`
  — ASSALTO 1, Batuta em guarda proporcional, retratos ok,
  sem caixa preta; Darkness nesse quadro está numa pose
  escura/enrolada (teleporte/intro) e lê mal — não usar
  como capa.
- R36S 2.139: `r36s/capturas-reais/fechamento-2026-12-26/2026-12-26-r36s-2.139.0-fechamento-host-darkness-batuta.png`
  — Usina pintada, garra conectando, retratos dos dois ok,
  sem caixa preta; plateia em blocos pixel, declarado.
- Copiadas pro pacote Projetos (`capturas/` +
  `capturas-webp/`): mobile-0.262 usina/praça, 3ds-0.238,
  r36s-2.139.

## Ressalvas e o que falta pro gate

- Host não é aparelho: desempenho/toque/áudio/heap do Old
  3DS e do Redmi só o aparelho e o CI provam.
- Sem aprovação do Guigo: poses q_* do Batuta, fundos
  novos e tamanho do lutador no Mobile (decisão pendente:
  manter ~62–67% / ~50% referência / ~56% meio-termo).
- Falta pro gate: triplo desenhado aprovado um a um no
  padrão do vídeo (Darkness e Batuta em 120 poses novas
  distintas cada, ainda folha gerada, não desenho à mão
  literal), foto boa do Jhonatan, veredito dos cards, voz
  gravada do narrador, aparelho real, e o Guigo aprovar
  lado a lado. Percentual não sobe nesta rodada.

## Subida

**Nada foi subido ao GitHub nesta rodada e nenhum CI
rodou.** Últimas verdes seguem Mobile 0.255 CI #210, 3DS
0.231 CI #71, R36S 2.132 CI #71. A subida em bloco das
versões locais (0.256–0.262 / 0.232–0.238 / 2.133–2.139)
só acontece quando o Guigo mandar, na ordem das versões,
com o workflow por último em cada repositório, conforme
os manifestos das frentes. Pacote Projetos atualizado,
**não aplicado** no espaço.
