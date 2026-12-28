# Auditoria tela de dificuldade — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: consertar problemas/erros/bugs e continuar fazendo o
que falta. Sistema: tela de dificuldade nas três versões (níveis
explicados, escolha salva, ordem modo→dificuldade→seleção, sem
corte/sobreposição). **Está em 66%, faltam 34%**, gate fechado,
Jhonatan fora. Tela limpa dele (2026-12-23) mantida: só título e
opções, sem descrição.

## Defeito provado e corrigido

- **3DS:** o cursor da tela de dificuldade mexia direto na
  dificuldade salva (`optDificuldade`) e voltar com B não desfazia —
  a dificuldade mudava sem confirmar e o próximo salvamento gravava.
  Mobile (voltar não muda, tocar confirma e salva) e R36S (cursor
  separado `dificuldadeSel`, B volta sem aplicar) já estavam certos.
  Agora o 3DS tem cursor separado `difSel`, sincronizado com a salva
  em toda entrada (Arcade/VS/Sobrevivência e volta da seleção), só o
  A aplica e salva, B volta sem mudar nada.
- **3DS/R36S:** nível não era explicado visualmente; Mobile já tinha
  estrelas 1..4. Agora bolinhas de nível 1..4 douradas nos painéis
  (3DS x596..695 dentro do painel 246..714; R36S x400..472 dentro
  do painel até 490/510), sem descrição, tela continua limpa.

## Auditado limpo

- Nomes/ordem FÁCIL/NORMAL/DIFÍCIL/SOMBRA iguais nas três; Arcade,
  VS CPU e Sobrevivência passam pela dificuldade antes da seleção;
  Treino/Desafios/VS jogador sem tela de dificuldade; confirmar
  salva nas três (Mobile `salvarOpcoes`, 3DS OPT, R36S config).
- Geometria sem corte: Mobile painéis 28..932/163..400 + voltar;
  3DS 246..714/176..444, rodapé 492; R36S título 260≤painel 300,
  painéis até y408/480.

## Versões locais

Mobile **0.385.0/code448** (intocado), 3DS **0.365.0 → 0.366.0**,
R36S **2.252.0 → 2.253.0** (155 pinos internos atualizados).
READMEs do 3DS/R36S atualizados; pacote Projetos atualizado, não
aplicado.

## Evidência (host, não é aparelho)

- `testar_auditoria_dificuldade.py`: antes **14/22, FALHAS 8**
  (cursor 3DS, bolinhas, versões); depois **22/22 OK, FALHAS 0**.
- 3DS `tools/check_syntax.sh`: OK. R36S `make teste`:
  **TESTE HEADLESS: OK** (inclui o teste interno de
  morph/dificuldade/fichas/nomes).
- Capturas reais host (Robolectric, BUILD SUCCESSFUL) em
  `mobile/capturas-reais/auditoria-dificuldade-2026-12-27/`:
  dificuldade 0.385 (4 painéis, estrelas 1..4, NORMAL destacado,
  sem corte) e seleção logo depois (ordem modo→dificuldade→seleção).

## Próximo sistema

Seguir a fila de auditorias um por vez; aparelho real e subida em
bloco só quando o Guigo mandar.
