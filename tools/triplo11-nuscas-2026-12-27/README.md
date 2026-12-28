# Triplo11 Nuscas — 2026-12-27 (local, sem subir, não pronto)

24 poses novas `n11_*` do Nuscas nos golpes registrados na
auditoria de movimentação/fluidez (chute rodado, chute rodado
forte, giro avançando, giro muda lado, giro recuo, giro troca
lado, giro samambaia total, soco baixo, soco giratório, soco
aéreo, rasteira e chute aéreo — meio e saída de cada um), 4
folhas chroma magenta 1600×800 3×2 da opção D + contato
triplo8, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Cabelo cacheado escuro, barba cheia,
camiseta verde-oliva, cargo preta, tênis preto/branco, magro,
proporção do Darkness, sem casaco/touca/computador. Folhas
geradas da referência aprovada, **não é desenho à mão literal
nem igual ao vídeo**.

## Aplicação
- Mobile 0.395.0/code458: canvas 520, pés na base, cada pose
  substituindo slot blend `u_b_*` sem `hit=` do clip do golpe,
  ticks/hitboxes/dano intactos. Blend Nuscas **369→345/942**;
  Nuscas **240→264 poses novas**; nuscas 750→774 sprites;
  zips 82 partes/7.771; fatorPoseN1120261227 1.1818f;
  preload só nuscas; Sombra sem duplicar.
- 3DS 0.370.0: 24/24 em atlas novo `extra_nuscas3` (rgba5551,
  frames 938–961, tokens FR_XN3_00..23, dono 2), só no par
  solo/seleção, fallback equivalente, sem apagar nada;
  gfx.zip 2652 entradas/34038745 bytes, sha256
  `5bc1f16821f1…`. Clips vizinhos declarados: chutes rodados
  no CHUTE_GIR, giros no GIRO, samambaia no SUPER, soco baixo
  no AGACHAR, giratório no SOCO, aéreos no PULAR, rasteira
  no CHUTE.
- R36S 2.258.0: 24/24 `POSE_XN11_*` com PNG próprio em
  nuscas (NPOSE 318→342, TEX_MAX 498→522, BASE_B 247→271,
  pose só-Nuscas ch=2/9), token trocado em clip próprio/
  vizinho declarado, canvas/âncora da pose-base. Extras
  fora dos zips de sprites, igual às levas anteriores
  (subida em bloco inclui os PNG soltos).

## Ressalvas
`chute_rodado_forte_meio` e `giro_samambaia_total_meio` quase
iguais ao `chute_rodado_meio` (mesma silhueta de chute alto
com samambaia); saídas de giro/samambaia/giratório leem
guarda; franja magenta do chroma nos giros de folha;
braços definidos em algumas; `soco_baixo_meio` com fit
pequeno no R36S (canvas 170×204); poses ativas em slot sem
`hit=` (o quadro do golpe em si segue o de antes — a pose
nova completa o meio/saída do movimento, não o impacto).
Blend restante 345/942.

## Testes host (todos exit 0)
Frente (`testar_triplo11_nuscas.py`, FALHAS 0, inclui blend
345), idempotência (remapear/atlas/empacotar reaplicados
sem mudança), 3DS check_syntax OK, R36S `make teste`
headless **OK** (pinos de preload/cache/ultima/espelho
Nuscas 203 atualizados para NPOSE 342), Mobile captura real
Robolectric (Darkness × Batuta na Usina + seleção grade 11
com Sombra bloqueado, capturas em
`capturas-reais/triplo11-nuscas-2026-12-27/`; contato não é
captura). Host não é aparelho.

Está em 67%, faltam 33%, gate fechado, Jhonatan fora.
Espaços não atualizados (só nos 100%, como ele pediu).
Nada subido, sem CI.

## Próximo
Alex nova leva nos golpes registrados, no mesmo método;
depois Piu/Mushi e os demais, um por vez.
