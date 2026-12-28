# Auditoria movimentação/fluidez Piu+Mushi — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: todos os personagens com movimentação concluída,
golpes com movimentos fluidos, intro/história/ending/intro de todos,
menus sons música e o restante até 100%, atualizando com
porcentagem; espaços só quando terminar e der os 100% (não
atualizados nesta rodada). Rodada: movimentação e fluidez dos
golpes do Piu e do Mushi nas três versões, mesmo método das
rodadas Darkness/Batuta e Nuscas/Alex. **Está em 66%, faltam 34%**,
gate fechado, Jhonatan fora. Derivado não conta como desenho novo;
nada aqui declara igual ao vídeo.

## Inventário (Mobile, medido no código)

- Piu: 62 clips, 942 quadros, 1.374 ticks, 273 poses distintas
  usadas (284 depois), 316 slots blend (`_b_`, derivado; 306 depois).
- Mushi: 62 clips, 912 quadros, 1.332 ticks, 271 poses distintas
  (288 depois), 209 slots blend (209 depois).
- Golpes com hit: 13 de cada (26 no total), ativo de 5 quadros.
- 3DS/R36S: tabelas por tick próprias conferidas sem o defeito
  (3DS 78 clips PIU/MUSHI, nenhum run>=3; R36S tabelas QuadroClip
  PIU/MUSHI, nenhum run>=3). Correção só no Mobile, igual às
  rodadas anteriores.

## Defeitos provados e corrigidos (Mobile, pose existente)

Teste da frente antes: **42 falhas**; depois: **FALHAS 0**
(131 trocas de pose, `aplicar_fluidez.py` idempotente: 2ª vez
0 alterações). Só ordem/pose existente; ticks, hitbox, hurtbox
e dano intactos; escY do quadro mantido.

- **Mushi ativo 1/5 (mesma pose 5x):** avanço agarrão, contra-ataque,
  judô longe, projeção e queda pesada (ativo era `m2_agarrao_prep`
  5x), palma aérea/baixa/judô (ativo era `m2_soco` 5x) e postura
  recuo (ativo era `m2_defender` 5x). Agora poses do próprio golpe
  (prep/meio/esticada/saída existentes) no ativo.
- **Ativo 3/5–4/5:** Piu empurrão CD, esforço, soco aéreo, soco
  baixo e soco esforçado (3/5), beat final e rodado esforçado
  (4/5, este com blend repetido 2x); Mushi chute aéreo, chute
  judô, empurrão CD e rasteira judô (3/5, ativo era `m2_chute` 3x).
  Blend no ativo do Piu (recuo tropeçando, rodado curto/forte)
  trocado por pose própria existente. Agora os 26 golpes têm
  ativo 5/5 sem repetir pose e sem run>=3 no clip inteiro.
- **Corrida início/parado/virar, pouso corrida, freada e dash
  frente** dos dois: mesma pose de correr 4–9 quadros seguidos —
  agora ciclo existente inclinado/aéreo/impulso/passada, sem
  run de 3+.

## O que ainda falta de quadro novo (exato, por golpe)

Ativo 5/5 sem repetir e sem blend no ativo, mas nem tudo é desenho
próprio do golpe: pose genérica compartilhada ainda precisa de
quadro novo de verdade pra fechar o triplo desenhado.

- Piu, por golpe (genérica compartilhada + blend no ativo):
  beat final 2+0, chute aéreo 1+0, chute rodado 2+0,
  empurrão CD 0+0 (poses próprias do empurrão), esforço 1+0,
  rasteira 2+0, recuo tropeçando 1+0, rodado curto 1+0,
  rodado esforçado 2+0, rodado forte 1+0, soco aéreo 2+0,
  soco baixo 3+0, soco esforçado 3+0.
  Total no ativo: 21 genéricas + 0 blend = **21 quadros novos**.
- Mushi, por golpe: avanço agarrão 3+0, chute aéreo 0+0,
  chute judô 2+0, contra-ataque 1+0, empurrão CD 0+0,
  judô longe 4+0, palma aérea 2+0, palma baixa 2+0,
  palma judô 3+0, postura recuo 4+0, projeção 1+0,
  queda pesada 1+0, rasteira judô 1+0.
  Total no ativo: 24 genéricas + 0 blend = **24 quadros novos**.
- Slots blend derivados restantes em todos os clips: Piu 306,
  Mushi 209 (derivado não fecha triplo).
- Runs de 3+ restantes fora de golpe/corrida: Piu 9 (cair,
  derrota, impacto guarda agachado, tonto x5, virar defesa),
  Mushi 22 (agachar, andar início, apanhar, derrota, descer,
  esquiva, impacto guarda, pular, rolamento, sair/subir guarda,
  virar, virar defesa); runs de 2: Piu 78, Mushi 78. Triplo
  desenhado aprovado um a um segue aberto.

## Versões locais

Mobile **0.387.0/code450 → 0.388.0/code451**; 3DS **0.366.0** e
R36S **2.253.0** intocados (conferidos sem o defeito). README do
Mobile atualizado. Pacote/espaço Projetos **não** atualizado
(pedido dele: só quando terminar e der os 100%).

## Evidência (host, não é aparelho)

- `testar_auditoria_movimentacao_fluidez.py`: antes 42 falhas,
  depois **FALHAS 0**; `aplicar_fluidez.py` idempotente.
- 3DS `tools/check_syntax.sh`: OK. R36S `make teste`:
  **TESTE HEADLESS: OK**.
- Capturas reais host conferidas (Robolectric, BUILD SUCCESSFUL)
  em `mobile/capturas-reais/auditoria-movimentacao-fluidez-piu-mushi-2026-12-27/`:
  luta Darkness × Mushi na Usina e seleção grade 11 com Sombra
  bloqueado.

## Próximo

Restantes movimentação/fluidez (Rafael/Gil/Jão/PV/Sombra) no mesmo
método; depois intro/história/ending/intro de todos, menus/sons/
música, até o gate. Aparelho real e subida em bloco só quando o
Guigo mandar.
