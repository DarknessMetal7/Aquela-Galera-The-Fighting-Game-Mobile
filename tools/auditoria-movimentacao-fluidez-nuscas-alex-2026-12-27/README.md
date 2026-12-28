# Auditoria movimentação/fluidez Nuscas+Alex — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: todos os personagens com movimentação concluída,
golpes com movimentos fluidos, intro/história/ending/intro de todos,
menus sons música e o restante até 100%, atualizando com
porcentagem; espaços só quando terminar e der os 100% (não
atualizados nesta rodada). Rodada: movimentação e fluidez dos
golpes do Nuscas e do Alex nas três versões, mesmo método da
rodada Darkness/Batuta. **Está em 66%, faltam 34%**, gate fechado,
Jhonatan fora. Derivado não conta como desenho novo; nada aqui
declara igual ao vídeo.

## Inventário (Mobile, medido no código)

- Nuscas: 62 clips, 942 quadros, 1.374 ticks, 270 poses distintas
  usadas (279 depois), 374 slots blend (`_b_`, derivado; 369 depois).
- Alex: 62 clips, 942 quadros, 1.374 ticks, 276 poses distintas
  (282 depois), 365 slots blend (361 depois).
- Golpes com hit: 13 de cada (26 no total), ativo de 5 quadros.
- 3DS/R36S: tabelas por tick próprias conferidas sem o defeito
  (3DS giro Nuscas 28 quadros/22 distintas, avanço Alex 25/19,
  sumiço Alex 24/17, correr 18/9–10, nenhum run>=3; R36S
  CLIP_GIRO_NUSCAS/CLIP_CORRER_*/CLIP_VIRAR_CORRER_* com poses
  variadas por quadro). Correção só no Mobile, igual à rodada
  anterior.

## Defeitos provados e corrigidos (Mobile, pose existente)

Teste da frente antes: **40 falhas**; depois: **FALHAS 0**
(103 trocas de pose, `aplicar_fluidez.py` idempotente: 2ª vez
0 alterações). Só ordem/pose existente; ticks, hitbox, hurtbox
e dano intactos; escY do quadro mantido.

- **Ativo repetido 3x (3/5→5/5):** Nuscas chute rodado, chute
  rodado forte, empurrão CD (ativo era pose de correr), giro
  avançando/muda lado/recuo/troca lado (ativo era `u_giro` 3x),
  giro samambaia total (4/5→5/5) e soco baixo (4/5→5/5). Alex
  avanço baixo/baixo forte/rápido (ativo era `a_corte_costas`
  3x), sumiço costas/curto (ativo era `a_entrada` repetida),
  corte costas e soco baixo (4/5→5/5). Agora os 26 golpes têm
  ativo 5/5 sem repetir pose e sem run>=3 no clip inteiro
  (startup de chute/soco aéreo, rasteira, soco giratório,
  empurrão e sumiço curto também sem run de 3).
- **Corrida início/parado/virar, pouso corrida, freada e dash
  frente** dos dois: mesma pose de correr 4–7 quadros seguidos —
  agora ciclo existente inclinado/aéreo/impulso/contato, sem
  run de 3+.

## O que ainda falta de quadro novo (exato, por golpe)

Ativo 5/5 sem repetir, mas nem tudo é desenho próprio do golpe:
pose genérica compartilhada e slot blend no ativo ainda precisam
de quadro novo de verdade pra fechar o triplo desenhado.

- Nuscas, por golpe (genérica compartilhada + blend no ativo):
  chute rodado 3+0, chute rodado forte 3+1, empurrão CD 0+0
  (poses próprias do empurrão), giro avançando 3+0, giro muda
  lado 3+1, giro recuo 3+0, giro troca lado 3+1, giro
  samambaia total 2+1, soco baixo 1+1, soco aéreo 0+1,
  rasteira 0+1, chute aéreo 0+1, soco giratório 0+0.
  Total no ativo: 21 genéricas + 8 blend = **29 quadros novos**.
- Alex, por golpe: avanço baixo 3+0, avanço baixo forte 3+0,
  avanço rápido 3+1, corte costas 1+0, sumiço costas 0+0,
  sumiço curto 0+0 (poses próprias do sumiço), soco baixo 1+1,
  soco preciso 0+1, chute baixo 0+2, rasteira 0+1, chute
  aéreo 0+1, empurrão CD 0+1, soco aéreo 0+0.
  Total no ativo: 11 genéricas + 8 blend = **19 quadros novos**.
- Slots blend derivados restantes em todos os clips: Nuscas
  369, Alex 361 (derivado não fecha triplo).
- Runs de 3+ restantes fora de golpe/corrida: Nuscas 13
  (MAX, tonto, bloquear/agachar agachado, cair, rec. aérea,
  virar, entrar/impacto guarda), Alex 11 (taunt, bloquear/
  agachar agachado, cair, virar, impacto guarda, derrota);
  runs de 2: Nuscas 100, Alex 82. Triplo desenhado aprovado
  um a um segue aberto.

## Versões locais

Mobile **0.386.0/code449 → 0.387.0/code450**; 3DS **0.366.0** e
R36S **2.253.0** intocados (conferidos sem o defeito). README do
Mobile atualizado. Pacote/espaço Projetos **não** atualizado
(pedido dele: só quando terminar e der os 100%).

## Evidência (host, não é aparelho)

- `testar_auditoria_movimentacao_fluidez.py`: antes 40 falhas,
  depois **FALHAS 0**; `aplicar_fluidez.py` idempotente.
- 3DS `tools/check_syntax.sh`: OK. R36S `make teste`:
  **TESTE HEADLESS: OK**.
- Capturas reais host conferidas (Robolectric, BUILD SUCCESSFUL)
  em `mobile/capturas-reais/auditoria-movimentacao-fluidez-nuscas-alex-2026-12-27/`:
  luta Darkness × Batuta na Usina (PRIMEIRO GOLPE, HUD/retratos
  certos) e seleção grade 11 com Sombra bloqueado.

## Próximo

Piu/Mushi movimentação e fluidez no mesmo método; depois
intro/história/ending/intro de todos, menus/sons/música, até o
gate. Aparelho real e subida em bloco só quando o Guigo mandar.
