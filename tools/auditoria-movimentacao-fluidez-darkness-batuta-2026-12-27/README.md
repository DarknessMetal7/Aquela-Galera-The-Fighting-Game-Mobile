# Auditoria movimentação/fluidez Darkness+Batuta — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: todos os personagens com movimentação concluída,
golpes com movimentos fluidos, intro/história/ending/intro de todos,
menus sons música e o restante até 100%, atualizando com
porcentagem; espaços só quando terminar e der os 100% (não
atualizados nesta rodada). Rodada: movimentação e fluidez dos
golpes do Darkness e do Batuta (a dupla do vídeo) nas três
versões. **Está em 66%, faltam 34%**, gate fechado, Jhonatan fora.
Derivado não conta como desenho novo; nada aqui declara igual ao
vídeo.

## Inventário (Mobile, medido no código)

- Darkness: 64 clips, 976 quadros, 1.409 ticks, 322 poses
  distintas usadas, 347 slots blend (`_b_`, derivado).
- Batuta: 63 clips, 928 quadros, 1.348 ticks, 319 poses
  distintas, 324 slots blend.
- Golpes Darkness (15): cruzada, baixa, gancho, rasteira,
  rekka1/2/3, recuo, teleporte, aérea, aérea cruzada, empurrão CD,
  descendente, largo, especial. Batuta (14): soco pesado/baixo/
  aéreo, chute pesado, rasteira, chute aéreo, empurrão CD, punho
  sísmico, sísmico forte, agarrão forte, ombrada, recuo guarda,
  onda gigante, punho especial.
- 3DS/R36S: tabelas por tick próprias (ex.: bloquear 16t no 3DS,
  32 quadros no R36S, reação ao impacto com clamp, sem loop de
  guarda segurada); conferidas, sem o defeito da emenda.

## Defeitos provados e corrigidos (Mobile, pose existente)

Teste da frente antes: **46 falhas**; depois: **FALHAS 0**.
Só ordem/pose existente/transformação visual; ticks, hitbox,
hurtbox e dano intactos; escY do quadro mantido (fatorPose cuida
do canvas).

- **Garra baixa**: ativo repetia a mesma pose blend em pé 4
  quadros (distintas 2/5) — agora varrida agachada quadro a
  quadro (5/5). Idem rekka1 (2/5→5/5), teleporte (2/5→4/5),
  aérea cruzada (2/5→4/5), empurrão CD (2/5→4/5), recuo
  (3/5→5/5), recuperação da rekka1/rekka2 sem run de 3.
- **Soco pesado do Batuta**: impacto era a pose do especial no
  chão com fogo, repetida 3× no ativo (3/5) — agora extensão no
  impacto e ativo 5/5.
- **Corrida início/parado/virar, pouso corrida, freada e dash
  frente** dos dois: mesma pose de correr 4–7 quadros seguidos —
  agora passada/passagem/suspensão/impulso/contato existentes,
  sem run de 3+.
- **Emenda do loop de bloquear** (em pé e agachado, todos os
  lutadores, defeito igual nos irmãos): arco de entrada em loop
  saltava dx 6,0/rot 4,0 a cada volta segurando a guarda — agora
  vai-e-volta espelhado, emenda dx/rot 0,00 nos 26 clips.

## O que ainda falta de quadro (não inventado)

- Slots blend derivados restantes: Darkness 347, Batuta 324
  (contagem de todos os clips; derivado não fecha triplo).
- Ativo ainda sem 5 poses distintas: Darkness aérea 3/5,
  descendente 3/5, cruzada/gancho/rasteira/rekka2/rekka3/
  teleporte/aérea cruzada/empurrão/largo/especial 4/5; Batuta
  soco baixo/empurrão/sísmico/sísmico forte/agarrão/ombrada/
  punho especial 3/5, soco aéreo/chute pesado/rasteira/chute
  aéreo/recuo/onda 4/5. Cada um precisa de 1–2 quadros novos de
  verdade por golpe pra fechar 5/5 sem repetir.
- Runs de 2–3 poses restantes em tonto/pular/pouso/virar/
  vitória/taunt/MAX (82 runs Darkness, 94 Batuta contando os de
  2; piores de 3). Triplo desenhado aprovado um a um segue aberto.

## Versões locais

Mobile **0.385.0/code448 → 0.386.0/code449**; 3DS **0.366.0** e
R36S **2.253.0** intocados (conferidos sem o defeito). README do
Mobile atualizado. Pacote/espaço Projetos **não** atualizado
(pedido dele: só quando terminar e der os 100%).

## Evidência (host, não é aparelho)

- `testar_auditoria_movimentacao_fluidez.py`: antes 46 falhas,
  depois **FALHAS 0**; `aplicar_fluidez.py` idempotente (2ª vez:
  0 alterações).
- 3DS `tools/check_syntax.sh`: OK. R36S `make teste`: **TESTE HEADLESS: OK**.
- Capturas reais host conferidas (Robolectric, BUILD SUCCESSFUL)
  em `mobile/capturas-reais/auditoria-movimentacao-fluidez-darkness-batuta-2026-12-27/`:
  luta Darkness × Batuta na Usina (PRIMEIRO GOLPE, HUD/retratos
  certos) e seleção grade 11 com Sombra bloqueado.

## Próximo

Nuscas/Alex movimentação e fluidez no mesmo método; depois
intro/história/ending/intro de todos, menus/sons/música, até o
gate. Aparelho real e subida em bloco só quando o Guigo mandar.
