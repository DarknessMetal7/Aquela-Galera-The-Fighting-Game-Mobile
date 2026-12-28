# Auditoria ajuda/comandos por personagem — 2026-12-27

Local, sem subir, sem CI. Está em 66%, faltam 34%, gate fechado, Jhonatan fora.
Versões: Mobile 0.377.0/code440, 3DS 0.356.0, R36S 2.245.0.

## Defeitos provados (teste antes: 33 falhas) e corrigidos
- Mobile COMANDOS: Jão chamado de JOÃO (3 linhas), "arte provisória,
  aguardando folha" velha, PV "macacão laranja" (sprite bege/verde),
  resumo da frente sem garra do Darkness e com "ombro" solto, linhas
  de Jão/Rafael/Gil/PV sem cor de lutador. Ficha/skin: Gil camiseta
  branca e PV macacão não batiam com o sprite.
- 3DS COMANDOS pág.2: novos resumidos como "fichas no menu" sem
  nomear único/direcional deles; nomes do SUPER truncados (GIRO
  SAMAMBAIA, BEAT FINAL, NÃO PARA, FORMATAÇÃO). Agora 17 linhas
  fonte 19 passo 20 nomeando os 10 jogáveis e o SUPER inteiro.
  Desafios: especial do Darkness rotulado TREVA (projétil removido,
  só garras) e frente do PV MARCHA; agora GARRAS/TORNADO.
  Ficha/skin PV macacão e Gil camiseta branca corrigidos.
- R36S ajuda seleção/card: PV tudo "(30)", mas frente Tornado custa
  40 (30+10 no comecaGolpe); Rafael/PV sem nomes reais das variantes;
  card PV "joelhada voadora" pro rush baixo. Agora nomeados com custo.

## Conferido limpo
- Custos Mobile: especial 30, forte 50, direcional 20 (PV frente +10),
  único 20 (Mushi/Jão 25, Batuta agarrão sem custo declarado),
  SUPER 70, MAX 50, cancela defesa 30; projétil só Batuta/Jão,
  Darkness sem projétil; Jhonatan fora declarado, sem golpe dele.
- Economias próprias de cada versão declaradas em rodadas anteriores
  (R36S especial 30/variantes dos novos, 3DS único/direcional próprios)
  não foram rebalanceadas nesta rodada de texto.

## Testes host (não é aparelho)
- testar_auditoria_ajuda_comandos.py: antes FALHAS 33, depois FALHAS 0.
- 3DS tools/check_syntax.sh: OK (avisos antigos de stub).
- R36S make teste: TESTE HEADLESS OK.
- Mobile captura real Robolectric: ver capturas-reais da rodada.

Próximo sistema sugerido: seleção/grade por personagem (nomes/retratos)
ou fichas/cards verso completo nas três.
