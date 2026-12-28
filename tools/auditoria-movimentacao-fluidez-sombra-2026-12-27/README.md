# Auditoria movimentação/fluidez Sombra — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: todos os personagens com movimentação concluída,
golpes com movimentos fluidos, intro/história/ending/intro de todos,
menus sons música e o restante até 100%, atualizando com
porcentagem; espaços só quando terminar e der os 100% (não
atualizados nesta rodada). Rodada: movimentação e fluidez do
Sombra nas três versões, incluindo troca de estilo sem
salto/travamento. **Está em 66%, faltam 34%**, gate fechado,
Jhonatan fora. Sombra copia todos nas trevas, olhos vermelhos,
nada escrito do que copiou. Derivado não conta como desenho novo;
nada aqui declara igual ao vídeo.

## Inventário (Mobile, medido no código)

- Sombra: 49 clips próprios, 696 quadros, 1.112 ticks, 266 poses
  distintas usadas (270 depois), 131 slots blend (`_b_`, derivado;
  129 depois). Sem golpe próprio com hit: os golpes são os do
  estilo copiado (já auditados personagem por personagem).
- 3DS/R36S: troca de estilo já esperava estar livre (3DS
  `ocupado()` + taunt curto 22f; R36S `act==ACT_NONE` + clip de
  transição 18f + taunt curto) e movimento por pose/tick variado.
  Correção só no Mobile, igual às rodadas anteriores.

## Defeitos provados e corrigidos (Mobile, pose existente)

Teste da frente antes: **14 falhas** (12 do sistema + 2 de versão);
depois: **FALHAS 0** (59 alterações, `aplicar_fluidez.py`
idempotente: 2ª vez 0 alterações). Só ordem/pose existente;
ticks, hitbox, hurtbox e dano intactos; escY do quadro mantido.

- **Pose travada na corrida e afins:** corrida início (mesma pose
  6 quadros), corrida início parado (7), virar corrida (7), dash
  frente (5 no fim), freada (4), pouso corrida (5 no fim) e virar
  defesa (3) — agora ciclo existente do próprio Sombra
  (correr2–6 + manto baixo/passada/aéreo/voando/inclinado, pouso
  meio/aberto, bloquear cruzado/manto frente), sem run de 3+.
- **Andar pra trás travado 18/18:** o clip inteiro era a mesma
  pose — agora ciclo de andar existente (passo pra trás do manto,
  passagem, calcanhar, passada, cruzado, arrastando), sem run.
- **Troca de estilo com salto:** o Mobile trocava no meio de
  blockstun, tonto, rolamento/esquiva, levantando e taunt, e
  mantinha corrida/dash, sem transição — o sprite saltava de
  estilo. Agora espera estar livre igual 3DS/R36S
  (`ocupado()` + levantar + taunt), cancela corrida/dash e entra
  no taunt curto de 22f do estilo novo nas trevas, vulnerável,
  sem energia de taunt e sem texto do que copiou.

## O que ainda falta de quadro novo (exato)

- Slots blend derivados restantes nos clips próprios: **129**
  (derivado não fecha triplo).
- Runs de 3+ restantes fora de corrida/andar: 9 (taunt 1,
  vitória 4, tonto 2, cair 2); runs de 2: 61. Triplo desenhado
  aprovado um a um segue aberto, igual aos outros 10.

## Versões locais

Mobile **0.390.0/code453 → 0.391.0/code454**; 3DS **0.366.0** e
R36S **2.253.0** intocados (conferidos sem o defeito). README do
Mobile atualizado. Pacote/espaço Projetos **não** atualizado
(pedido dele: só quando terminar e der os 100%).

## Evidência (host, não é aparelho)

- `testar_auditoria_movimentacao_fluidez.py`: antes 14 falhas,
  depois **FALHAS 0**; `aplicar_fluidez.py` idempotente.
- 3DS `tools/check_syntax.sh`: OK. R36S `make teste`:
  **TESTE HEADLESS: OK**.
- Capturas reais host conferidas (Robolectric, BUILD SUCCESSFUL)
  em `mobile/capturas-reais/auditoria-movimentacao-fluidez-sombra-2026-12-27/`:
  luta Darkness × Batuta na Usina (PRIMEIRO GOLPE, HUD/retratos
  certos) e seleção grade 11 com Sombra bloqueado com cadeado.

## Próximo

Movimentação/fluidez dos 11 fechada neste método; depois
intro/história/ending/intro de todos, menus/sons/música, até o
gate. Aparelho real e subida em bloco só quando o Guigo mandar.
