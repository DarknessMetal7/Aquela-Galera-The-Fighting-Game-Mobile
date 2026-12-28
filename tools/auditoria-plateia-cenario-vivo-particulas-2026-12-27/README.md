# Auditoria plateia/cenário vivo/partículas — 2026-12-27

Local, sem subir, sem CI, não pronto. **Está em 65%, faltam 35%**,
gate fechado, Jhonatan fora. Plateia genérica fica (regra dele).

## Defeitos provados e corrigidos (4 falhas antes → 0 depois)

Teste: `testar_auditoria_plateia_cenario_vivo_particulas.py`
(19 checagens).

1. **Plateia da Usina invisível no Mobile** — a fileira da frente
   nascia abaixo da tela: base `VH+52/VH+78`, topo da cabeça
   561/577 em repouso numa tela de 540; só pontinha de cabelo
   aparecia no pulo máximo com agitação cheia (conferido também
   na captura real 0.368 da Usina: rodapé sem plateia). No 3DS
   (base 424/446) e no R36S (base 344/372/400) ela aparece atrás
   da grade. Correção: base `VH+14/VH+34` — cabeça no rodapé
   (topo ~523/533 em repouso, ~505/500 pulando com agitação
   cheia), atrás do HUD/botões de toque e abaixo do chão (474),
   sem cobrir lutador nem HUD (HUD desenha depois).
2. **Pausa não congelava o visual** — no Mobile, `tempoGlobal`,
   partículas, flash e `plateiaAgitacao` seguiam atrás do painel
   (pausar no impacto apagava faísca/flash e a reação da plateia
   antes de voltar); no 3DS, `frameCena` avançava e cenário/
   plateia animavam na pausa (partículas já congelavam). O R36S
   congela tudo (`atualizaLuta` não roda pausado) e o hitstop das
   três já congelava a cena. Correção: Mobile `pausaVisual`
   (luta/attract + pausado/amigo/conexão) zera o avanço do
   relógio visual e pula partículas/flash/plateia; 3DS
   `frameCena` não avança com `tela==TELA_LUTA&&pausado`
   (opções vindas da pausa seguem animando).

R36S intocado nesta rodada (já era a referência).

## Auditado limpo

- Tetos sem vazamento: Mobile partículas 220/efeitos 180/
  rastros 24 (sai o mais velho), 3DS pool fixo de 90 com
  `limparResiduoLuta`, R36S pool fixo de 220 com prioridade
  (núcleo não é expulso por poeira) e `memset` + `plateiaAnim=0`
  a cada round; Mobile limpa partículas/efeitos/rastros ao
  começar luta/replay.
- Reação sem exagero: Mobile agitação 0..1 proporcional ao dano
  (defesa 0,3, K.O./super 1) decaindo 0,55/s; 3DS `excit`
  1 + combo 0,9 + fim de round 1,2 + hitstop 0,7; R36S
  `plateiaAnim` 18/45/90/140 decaindo 1/frame, onda viajando.
- Ordem de desenho: cenário/plateia atrás dos lutadores,
  partículas sobre a luta e HUD sempre depois nas três;
  plateia da Praça nas laterais sem cobrir a luta.
- Hitstop/congelada do super congelam cena/partículas/plateia
  nas três (relógio visual a 6% no Mobile).

## Testes e capturas (host, não aparelho)

- `testar_auditoria_plateia_cenario_vivo_particulas.py`:
  4 falhas antes, **19/19 OK** depois.
- 3DS `tools/check_syntax.sh`: OK (avisos pré-existentes).
- R36S `make teste` headless: **TESTE HEADLESS: OK** (exit 0,
  árvore intocada).
- Capturas reais host conferidas (motor R36S, SDL dummy/software,
  plateia em silhueta atrás da grade, HUD legível, partículas de
  impacto sem cobrir rosto/HUD):
  `r36s-ports/aquela-galera/capturas-reais/auditoria-plateia-cenario-vivo-particulas-2026-12-27/captura-real-r36s-2.239-darkness-batuta-usina.png`
  (quadro 32) e `...-usina-f90.png` (quadro 89, congelada do
  super). Captura Mobile nova não gerada nesta rodada (sem
  Gradle/SDK no host); a prova da plateia Mobile é geométrica no
  teste + captura 0.368 anterior sem plateia no rodapé.
- Backups pré-correção nesta pasta:
  `MainActivity-antes-0.368.0.kt.bak`,
  `main-3ds-antes-0.349.0.c.bak`.

## Versões locais

Mobile **0.369.0/code432**, 3DS **0.350.0**, R36S **2.239.0**
(intocado). READMEs Mobile/3DS atualizados; pacote Projetos
atualizado, **não aplicado**.

Próximo sistema sugerido: som ambiente/música por cenário ou
anúncios/textos da luta (corte/sobreposição).
