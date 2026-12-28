# Auditoria cenários/HUD/attract — 2026-12-27

Local, sem subir, sem CI, não pronto. Está em 65%, faltam 35%,
gate fechado, Jhonatan fora. Tamanho do lutador Mobile intacto
(decisão dele pendente).

## Defeitos provados e corrigidos (9 falhas antes → 0 depois)

Teste: `testar_auditoria_cenarios_hud_attract.py` (42 checagens).

1. **Rotação de cenário no Aleatório divergia do R36S**
   (referência: Arcade gira os 3 comuns contando do fim —
   chefão Terror, penúltima Praça, antepenúltima Prática,
   depois Usina; Sobrevivência gira Praça/Usina/Prática).
   Mobile/3DS sorteavam o cenário por etapa do Arcade
   (podia repetir o mesmo palco em etapas vizinhas) e a
   Sobrevivência alternava só Praça/Usina — a Sala de
   Prática nunca entrava na corrida. Corrigido nos dois,
   IDs internos/save/replay/PvP preservados; VS/Treino
   segue sorteando entre os 3 comuns, igual ao R36S;
   opção fixa e chefão no Terror intactos.
2. **Attract Mobile sempre na Usina** — o comentário dizia
   "cenário da demo não repete o anterior", mas o palco era
   cravado e `attractUltimoCenario` estava morto. Agora gira
   Usina/Praça/Prática, restaurando a opção do jogador.
3. **Attract 3DS quase sempre Darkness×Batuta** (12 de 13
   pares) + 1 Darkness×Sombra de vitrine; os novos
   (Rafael/Gil/Jão/PV) e os demais amigos nunca apareciam
   na demo. Agora rotação determinística com os 10
   jogáveis (cada um 2×, dupla nunca repete em seguida,
   sem Sombra/Jhonatan, igual Mobile/R36S) e palco girando
   Usina/Praça/Prática (era Usina/Prática/Praça).

R36S intocado nesta rodada (já era a referência).

## Auditado limpo

- Assets: Mobile/R36S `cenarios/{bar,praca,treino}.png`
  960×540 (+ `terror.png` Mobile; Terror R36S procedural);
  3DS `gfx/cenario_*.png` 448×252 e atlas `cenarios.t3s`
  na ordem bar/terror/treino/praca.
- HUD nas três: fotos/retratos no topo com nome ao lado,
  timer central, energia ciano embaixo com ENERGIA + nome
  do cenário, sem linha/escudo azul de guarda, corrente
  fora do nome BATUTA (conferido nas capturas).
- Attract sem contar zerada/pontos/replay nas três
  (guards + retrato de estado no R36S); duração 28s.
- Divergências declaradas, sem mexer: saída da demo
  (Mobile/3DS vão ao placar automático, R36S volta ao
  título), `desenharMaxHud` Mobile definido e não chamado
  (HUD limpo × MAX/SUPER no 3DS/R36S — decisão visual),
  nome "PRÁTICA" × "SALA DE PRATICA" no R36S.

## Testes e capturas (host, não aparelho)

- `testar_auditoria_cenarios_hud_attract.py`: 9 falhas
  antes, **42/42 OK** depois.
- 3DS `tools/check_syntax.sh`: OK (avisos pré-existentes).
- R36S `make teste` headless: OK.
- Capturas reais host conferidas visualmente (HUD legível,
  fotos no topo, ENERGIA + cenário, sem escudo azul):
  `mobile/capturas-reais/auditoria-cenarios-hud-attract-2026-12-27/captura-real-mobile-0.359-pratica-hud.png`
  (Robolectric BUILD SUCCESSFUL, cenário Prática) e
  `r36s-ports/aquela-galera/capturas-reais/auditoria-cenarios-hud-attract-2026-12-27/captura-real-r36s-2.233-pratica-hud.png`
  (cena 19).

## Versões locais

Mobile **0.359.0/code422**, 3DS **0.343.0**, R36S **2.233.0**
(intocado). READMEs Mobile/3DS atualizados.

Próximo sistema sugerido: telas de menu/opções (navegação,
voltar sem travar, textos cortados) ou créditos/ajuda.
