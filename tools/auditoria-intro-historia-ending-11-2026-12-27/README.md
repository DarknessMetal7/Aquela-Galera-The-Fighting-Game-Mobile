# Auditoria intro de cada personagem + história + ending dos 11 — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: movimentação concluída, golpes fluidos, intro do
jogo, história/ending/intro de todos, menus sons música e o
restante, até 100%, sempre atualizando com porcentagem; espaços
só quando terminar e der os 100%. **Está em 67%, faltam 33%**,
gate fechado, Jhonatan fora. Espaços não atualizados.

## Defeitos provados e corrigidos (só R36S, só desenho/tempo)

- **Entrada da cena caía no clip de taunt:** em `desenhaClipCena`
  o ramo genérico escolhia `CLIP_VITORIA` ou `CLIP_TAUNT`, então
  `CENA_ENTRADA` (Sombra-chefão se apresentando no interlúdio)
  mostrava a provocação esticada em 66f, enquanto Mobile usa
  `CLIP_ENTRADA_SOMBRA` e 3DS `CLIP_ENTRADA`. Agora ramo próprio
  com a mesma sequência de entrada da luta (60f) esticada pros
  66f da cena.
- **Tempos do final divergiam:** as 4 cenas duravam
  270/330/330/300 no R36S contra 300/360/300/270 (5/6/5/4,5s)
  canônicos Mobile/3DS, mesmo total 1230. Igualado
  (`FINAL_CENA_INICIO {0,300,660,960,1230}`) e balões da cena 2
  de 120/225 para **138/246** (2,3s/4,1s), pinos internos do
  teste atualizados.
- Versão: **R36S 2.253.0 → 2.254.0** (155 pinos + README).
  Mobile 0.391.0/code454 e 3DS 0.366.0 intocados. Backup
  pré-correção nesta pasta.

## Auditado limpo nas três

- História dos 11: clip próprio de **24 poses distintas × 15
  ticks = 360** em cada versão (Mobile `CLIP_HISTORIA_*`, 3DS
  `CLIP_CENA_HISTORIA_*`, R36S `CENA_HISTORIA_*`); início 6s e
  interlúdio 4s iguais; líder e próximo adversário com cena
  própria, Sombra-chefão em entrada/idle trevas de propósito.
- Intro de cada personagem: entrada própria dos 11 no Mobile,
  `CLIP_ENTRADA` no 3DS e, após a correção, sequência de entrada
  no R36S; sem troca de personagem.
- Ending: 4 cenas na mesma ordem (chefão cai → praça/balões →
  comemoração → lua/logo), elenco turma inteira com campeão no
  centro (10 amigos; 11 com Sombra campeão), Jhonatan fora.
- Textos história/final/balões iguais nas três (frente
  `auditoria-historia-final-personagem-2026-12-27` verde de novo),
  campeão fala primeiro, Sombra só "...", nada escrito do que
  copiou, sem corte.

## O que ainda falta de desenho aprovado

- As 24 poses de cena de cada um são folhas geradas das
  referências aprovadas, **sem veredito do Guigo** e sem ser
  desenho à mão literal no padrão do vídeo; derivado/blend da
  luta segue aberto (registrado nas rodadas de movimentação).
  Intro desenhada completa por lutador no padrão integral e
  reprodução da intro MP4 no Redmi seguem pendentes.

## Evidência (host, não é aparelho)

- `testar_auditoria_intro_historia_ending_11.py`: antes FALHAS 4
  (entrada taunt, durações e balões do R36S); depois **50 OK,
  FALHAS 0**.
- R36S `make teste`: **TESTE HEADLESS: OK**. 3DS
  `tools/check_syntax.sh`: OK. Mobile captura real Robolectric
  **BUILD SUCCESSFUL** em
  `capturas-reais/auditoria-intro-historia-ending-11-2026-12-27/`
  (luta Darkness × Batuta na Usina conferida; história do Sombra
  da mesma versão visual, Mobile intocado nesta rodada).

## Próximo

Menus/sons/música na fila do pedido dele; aparelho real e subida
em bloco só quando o Guigo mandar.
