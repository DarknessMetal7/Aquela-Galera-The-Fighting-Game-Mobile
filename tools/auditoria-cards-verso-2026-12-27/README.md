# Auditoria fichas/cards verso — 2026-12-27

Local, sem subir, sem CI. Está em 66%, faltam 34%, gate fechado,
Jhonatan fora. Versões: Mobile 0.378.0/code441, 3DS 0.357.0,
R36S 2.246.0.

## Defeitos provados (teste antes: 13 falhas) e corrigidos
- R36S verso: nome real dos principais repetia o título de luta
  (DARKNESS OF THE MOON, BATUTA O BARBUDO, NUSCAS SAMAMBAIA,
  MUSHI SALES MUSHIMBA). Agora Guilherme Ferreira (Guigo),
  Rodolpho Motta, Lucas Arveres, Victor Saga, Daniel Sales,
  igual Mobile/3DS. Linha apelido+nome real cabe sem corte.
- 3DS verso + tela de baixo: Sombra mostrava "SUPER: —".
  Agora "SUPER: O DE QUEM COPIOU, NAS TREVAS".
- Mobile verso: super do Sombra era genérico "GOLPE DE
  DESESPERO" (agora "O COPIADO, NAS TREVAS"); título do verso
  era só nome curto (agora completo: DARKNESS OF THE MOON,
  BATUTA O BARBUDO etc., igual 3DS/R36S); jargão interno
  "Opção D" no verso/skin do Darkness removido; frases
  quebradas na história do Alex ("pra ele ficar" solto) e do
  PV ("Muay Thai / ao fim") completadas.
- 3DS verso/skin Darkness: "Opção D" e "casaco" removidos
  (colete do sprite, cabelão cacheado roxo).

## Conferido limpo
- Nome real, estilo, história e cor de tema dos 11 batem com o
  personagem e entre as três (cores idênticas por personagem);
  características ensinadas presentes (death metal, computação,
  quack, birrento, poser do rock, Agente Seco, bêbado tipo Chin,
  Joe). Texto do verso sem corte (métrica R36S 6px/caractere +
  captura; Mobile quebra por largura, 3DS linhas cabem no card).
- Jhonatan fora das ordens de card nas três (11, Sombra por
  último); dados dele preservados só pra save antigo.

## Testes host (não é aparelho)
- testar_auditoria_cards_verso.py: antes FALHAS 13, depois 0.
- 3DS tools/check_syntax.sh: OK (avisos antigos de stub).
- R36S make teste: TESTE HEADLESS OK (pinos 2.246.0).
- Mobile captura real Robolectric: BUILD SUCCESSFUL
  (capturas-reais/auditoria-cards-verso-2026-12-27/luta-0.378.png).
- Capturas reais host R36S conferidas:
  r36s-ports/aquela-galera/capturas-reais/
  auditoria-cards-verso-2026-12-27/card-verso-darkness-2.246.png
  (nome real Guilherme Ferreira (Guigo), sem corte, 11/11) e
  card-verso-rafael-2.246.png (bêbado tipo Chin, sem corte).
  Cena 44 nova de harness: verso do Darkness liberado.

Próximo sistema sugerido: seleção/grade por personagem
(nomes/retratos) ou intro/título. Aparelho real e subida em
bloco só quando o Guigo mandar.
