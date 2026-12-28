# Auditoria movimentação/fluidez Jão+PV — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: todos os personagens com movimentação concluída,
golpes com movimentos fluidos, intro/história/ending/intro de todos,
menus sons música e o restante até 100%, atualizando com
porcentagem; espaços só quando terminar e der os 100% (não
atualizados nesta rodada). Rodada: movimentação e fluidez dos
golpes do Jão e do PV nas três versões, mesmo método das rodadas
anteriores. PV estilo Joe preservado (tornado/quique nas poses
próprias pv3/pv5). **Está em 66%, faltam 34%**, gate fechado,
Jhonatan fora. Derivado não conta como desenho novo; nada aqui
declara igual ao vídeo.

## Inventário (Mobile, medido no código)

- Jão: 62 clips, 942 quadros, 1.374 ticks, 272 poses distintas
  usadas (277 depois), 314 slots blend (`_b_`, derivado; 298 depois).
- PV: 62 clips, 942 quadros, 1.374 ticks, 272 poses distintas
  (277 depois), 310 slots blend (294 depois).
- Golpes com hit: 13 de cada (26 no total), ativo de 5 quadros.
- R36S: tabelas QuadroClip nomeadas Jão/PV (6) sem run>=3; 3DS
  `check_syntax.sh` OK. Correção só no Mobile, igual às rodadas
  anteriores.

## Defeitos provados e corrigidos (Mobile, pose existente)

Teste da frente antes: **56 falhas** (54 do sistema + 2 de versão);
depois: **FALHAS 0** (123 trocas de pose, `aplicar_fluidez.py`
idempotente: 2ª vez 0 alterações). Só ordem/pose existente; ticks,
hitbox, hurtbox e dano intactos; escY do quadro mantido.

- **Ativo 4/5 nos 26 golpes:** a primeira pose do ativo repetia no
  fim e vários golpes tinham blend derivado no ativo (chute,
  empurrão CD, especial, forte, frente, recuo, super, único; no
  PV o chute tinha 2 blends no ativo). Agora pose própria/saída
  existente do mesmo golpe: os 26 golpes têm ativo 5/5 sem
  repetir pose, sem blend no ativo e sem run>=3 no clip inteiro.
- **Corrida início/parado/virar, pouso corrida, freada e dash
  frente** dos dois: mesma pose de correr 4–7 quadros seguidos —
  agora ciclo existente (correr2–6 + passo/passada + aéreo), sem
  run de 3+.

## O que ainda falta de quadro novo (exato, por golpe)

Ativo 5/5 sem repetir e sem blend no ativo, mas nem tudo é desenho
próprio do golpe: pose genérica compartilhada (base j2_/pv2_ ou t_)
ainda precisa de quadro novo de verdade pra fechar o triplo
desenhado. Contagem igual nos dois, por golpe (genéricas no ativo):

- chute aéreo 2, chute 2, empurrão CD 1, especial 1, forte 1,
  frente 1, rasteira 2, recuo 1, soco aéreo 3, soco baixo 2,
  soco 4, super 1, único 1.
- Total no ativo: **22 quadros novos** pro Jão e **22** pro PV.
- Slots blend derivados restantes em todos os clips: Jão 298,
  PV 294 (derivado não fecha triplo).
- Runs de 3+ restantes fora de golpe/corrida: Jão 11 (tonto x7,
  virar, virar agachado, virar defesa, entrar guarda), PV 10
  (tonto x7, virar, virar defesa, entrar guarda); runs de 2:
  Jão 41, PV 40. Triplo desenhado aprovado um a um segue aberto.

## Versões locais

Mobile **0.389.0/code452 → 0.390.0/code453**; 3DS **0.366.0** e
R36S **2.253.0** intocados. README do Mobile atualizado.
Pacote/espaço Projetos **não** atualizado (pedido dele: só quando
terminar e der os 100%).

## Evidência (host, não é aparelho)

- `testar_auditoria_movimentacao_fluidez.py`: antes 56 falhas,
  depois **FALHAS 0**; `aplicar_fluidez.py` idempotente.
- 3DS `tools/check_syntax.sh`: OK. R36S `make teste`:
  **TESTE HEADLESS: OK**.
- Capturas reais host (Robolectric) em
  `mobile/capturas-reais/auditoria-movimentacao-fluidez-jao-pv-2026-12-27/`:
  luta Darkness × Rafael na Usina (PRIMEIRO GOLPE/CONTRA-ATAQUE) e seleção grade 11 com Jão/PV na
  grade e Sombra bloqueado.

## Próximo

Restante movimentação/fluidez (Sombra) no mesmo método; depois
intro/história/ending/intro de todos, menus/sons/música, até o
gate. Aparelho real e subida em bloco só quando o Guigo mandar.
