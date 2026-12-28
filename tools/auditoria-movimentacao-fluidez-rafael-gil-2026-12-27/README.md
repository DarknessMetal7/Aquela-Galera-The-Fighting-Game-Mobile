# Auditoria movimentação/fluidez Rafael+Gil — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: todos os personagens com movimentação concluída,
golpes com movimentos fluidos, intro/história/ending/intro de todos,
menus sons música e o restante até 100%, atualizando com
porcentagem; espaços só quando terminar e der os 100% (não
atualizados nesta rodada). Rodada: movimentação e fluidez dos
golpes do Rafael e do Gil nas três versões, mesmo método das
rodadas anteriores. Rafael estilo bêbado Chin preservado
(cambaleio nas poses próprias rf*). **Está em 66%, faltam 34%**,
gate fechado, Jhonatan fora. Derivado não conta como desenho novo;
nada aqui declara igual ao vídeo.

## Inventário (Mobile, medido no código)

- Rafael: 62 clips, 942 quadros, 1.374 ticks, 272 poses distintas
  usadas (277 depois), 342 slots blend (`_b_`, derivado; 330 depois).
- Gil: 62 clips, 942 quadros, 1.374 ticks, 272 poses distintas
  (277 depois), 317 slots blend (306 depois).
- Golpes com hit: 13 de cada (26 no total), ativo de 5 quadros.
- 3DS: clips tick RAFAEL/GIL (14 de cada) sem run>=3; R36S:
  tabelas QuadroClip nomeadas dos dois sem run>=3. Correção só no
  Mobile, igual às rodadas anteriores.

## Defeitos provados e corrigidos (Mobile, pose existente)

Teste da frente antes: **56 falhas** (54 do sistema + 2 de versão);
depois: **FALHAS 0** (114 trocas de pose, `aplicar_fluidez.py`
idempotente: 2ª vez 0 alterações). Só ordem/pose existente; ticks,
hitbox, hurtbox e dano intactos; escY do quadro mantido.

- **Ativo 4/5 nos 26 golpes:** a primeira pose do ativo repetia no
  fim e vários golpes tinham blend derivado no ativo (chute,
  empurrão CD, especial, forte, frente, recuo, super, único).
  Agora pose própria/saída existente do mesmo golpe: os 26 golpes
  têm ativo 5/5 sem repetir pose, sem blend no ativo e sem run>=3
  no clip inteiro.
- **Corrida início/parado/virar, pouso corrida, freada e dash
  frente** dos dois: mesma pose de correr 4–7 quadros seguidos —
  agora ciclo existente (correr2–6 + cambaleio/cabelo + aéreo),
  sem run de 3+.

## O que ainda falta de quadro novo (exato, por golpe)

Ativo 5/5 sem repetir e sem blend no ativo, mas nem tudo é desenho
próprio do golpe: pose genérica compartilhada (base r2_/g2_ ou t_)
ainda precisa de quadro novo de verdade pra fechar o triplo
desenhado. Contagem igual nos dois, por golpe (genéricas no ativo):

- chute aéreo 2, chute 2, empurrão CD 1, especial 1, forte 1,
  frente 1, rasteira 2, recuo 1, soco aéreo 3, soco baixo 2,
  soco 4, super 1, único 1.
- Total no ativo: **22 quadros novos** pro Rafael e **22** pro Gil.
- Slots blend derivados restantes em todos os clips: Rafael 330,
  Gil 306 (derivado não fecha triplo).
- Runs de 3+ restantes fora de golpe/corrida: Rafael 10 (tonto x7,
  andar, andar trás, pular), Gil 9 (tonto x7, virar, entrar guarda);
  runs de 2: Rafael 37, Gil 44. Triplo desenhado aprovado um a um
  segue aberto.

## Versões locais

Mobile **0.388.0/code451 → 0.389.0/code452**; 3DS **0.366.0** e
R36S **2.253.0** intocados (conferidos sem o defeito). README do
Mobile atualizado. Pacote/espaço Projetos **não** atualizado
(pedido dele: só quando terminar e der os 100%).

## Evidência (host, não é aparelho)

- `testar_auditoria_movimentacao_fluidez.py`: antes 56 falhas,
  depois **FALHAS 0**; `aplicar_fluidez.py` idempotente.
- 3DS `tools/check_syntax.sh`: OK. R36S `make teste`:
  **TESTE HEADLESS: OK**.
- Capturas reais host conferidas (Robolectric, BUILD SUCCESSFUL)
  em `mobile/capturas-reais/auditoria-movimentacao-fluidez-rafael-gil-2026-12-27/`:
  luta Darkness × Jão na Usina (PRIMEIRO GOLPE) e seleção grade 11
  com Rafael/Gil na grade e Sombra bloqueado.

## Próximo

Restantes movimentação/fluidez (Jão/PV/Sombra) no mesmo método;
depois intro/história/ending/intro de todos, menus/sons/música,
até o gate. Aparelho real e subida em bloco só quando o Guigo
mandar.
