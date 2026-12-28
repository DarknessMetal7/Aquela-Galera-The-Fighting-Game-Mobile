# Auditoria HUD vida/energia/timer — 2026-12-27

Local, sem subir, sem CI, não pronto. **Está em 65%, faltam 35%**,
gate fechado, Jhonatan fora.

## Defeitos provados e corrigidos (3 falhas antes → 0 depois)

Teste: `testar_auditoria_hud_vida_energia_timer.py` (18 checagens,
geometria das fontes reais das três versões). Todos no 3DS, lado
direito do HUD:

1. **Energia do lado direito enchia do centro** — os 3 stocks eram
   desenhados sempre da esquerda pra direita; com 20% de energia o
   preenchimento aparecia no terço junto do centro da tela, e a
   marca dourada dos 70 (em 30% da barra, espelhada certa) não
   batia com o enchimento. Agora o stock 0 mora na ponta externa
   dos dois lados e a barra enche rumo ao centro, igual vida,
   Mobile e R36S.
2. **Barrinha do tempo do MAX direita drenava do lado errado** —
   ancorada à esquerda da pill nos dois lados; agora a direita
   ancora na ponta externa e drena rumo ao centro.
3. **Rótulo ENERGIA sumia no ciano** — o texto branco mora sobre o
   preenchimento da barra (y506–526, texto em 522) só com sombra
   de 1px; agora com contorno preto, legível com a barra cheia.

Mobile e R36S intocados nesta rodada (barras espelhadas já
ancoradas na ponta externa nos dois).

## Auditado limpo nas três

- Vida: fração com clamp 0–1 sobre a vida máxima real de cada
  lutador, cores verde/amarelo/vermelho nos mesmos limiares
  (>50%/>25%), dano fantasma claro drenando a 22%/s atrás da vida
  (pausa congela no 3DS), cura cola o fantasma na vida nova.
- Energia: clamp 0–100 no desenho, marca dos 70 do SUPER
  espelhada certa nas três, MAX 8s (480f) nas três, pill
  SUPER/SDM PRONTO no 3DS e SUPER! no R36S; Mobile limpo por
  decisão de 2026-12-23 (só marca dourada, sem pilha MAX).
- Timer: número em teto nas três (60 não vira 61, 1 não vira 0
  cedo), vermelho nos últimos 10s, infinito/treino sem contagem
  (∞ / -- / placa TREINO), opções 30/60/99/infinito.
- Fotos no topo com moldura roxa, nome ao lado, ENERGIA +
  nome do cenário embaixo no centro, sem sobreposição nova.

## Testes e capturas (host, não aparelho)

- `testar_auditoria_hud_vida_energia_timer.py`: 3 falhas antes,
  **18/18 OK** depois.
- 3DS `tools/check_syntax.sh`: OK (avisos pré-existentes).
- R36S `make teste` headless: **TESTE HEADLESS: OK** (exit 0,
  árvore intocada).
- Capturas reais host conferidas (motor R36S, HUD/retratos/
  ENERGIA/cenário ok): `r36s-ports/aquela-galera/capturas-reais/`
  `auditoria-hud-vida-energia-timer-2026-12-27/` (quadros 32 e 89).
  Prova do conserto 3DS é geométrica no teste (sem harness 3DS
  nesta rodada).
- Backup pré-correção nesta pasta: `main-3ds-antes-0.350.0.c.bak`.

## Versões locais

Mobile **0.370.0/code433** (intocado), 3DS **0.351.0**, R36S
**2.240.0** (intocado). README do 3DS atualizado; pacote Projetos
atualizado, **não aplicado**.

Próximo sistema sugerido: entrada/controles (SOCD/buffer) em
profundidade ou câmera/zoom revisitado.
