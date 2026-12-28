# Triplo11 Gil — 2026-12-27 (local, sem subir, não pronto)

24 poses novas `gl11_*` do Gil Kurtinho nos golpes registrados
na auditoria de movimentação/fluidez (soco, soco baixo, soco
aéreo, chute, chute aéreo, rasteira, empurrão CD, especial,
forte, frente, recuo, super — meio e saída de cada um), 4 folhas
chroma magenta 1600x800 3x2 da direção aprovada em 2026-12-24 +
contato triplo8, conferidas uma a uma, **nenhuma descartada**,
sem aprovação do Guigo ainda. Cabelão castanho ondulado até os
ombros, bigode/cavanhaque/barba curta, tatuagens, camiseta
cinza-escuro, corrente prateada, cargo preta, magro, proporção
do Darkness. Folhas geradas da referência aprovada, **não é
desenho à mão literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.401.0/code464: canvas 520, pés na base, cada pose
  substituindo slot blend `g2_b_*` sem `hit=` do clip do golpe,
  ticks/hitboxes/dano intactos. Blend Gil **306->282/942**;
  Gil **240->264 poses novas**; gil 538->562 sprites;
  zips 84 partes/7.915; fatorPoseGl1120261227 1.1818f;
  preload só gil, Sombra sem duplicar.
- 3DS 0.376.0: 24/24 em atlas novo `extra_gil3` (rgba5551,
  frames 1082-1105, tokens FR_XG3_00..23, dono 10), só no par
  solo/seleção, fallback equivalente, sem apagar nada;
  gfx.zip 2802 entradas/35455025 bytes, sha256
  `8457481e81ee…`. Clips genéricos/vizinhos declarados (golpes
  genéricos do 3DS sem slot livre sem hit): soco/empurrão no
  CLIP_GIL_BLOQUEAR_TICK_Q, soco baixo no
  CLIP_GIL_BLOQUEAR_AGACH_TICK_Q, soco aéreo/chute aéreo no
  CLIP_GIL_APANH_AR_TICK_Q (CLIP_PULAR_Q esgotado), chute/forte
  no CLIP_GIL_ANDAR_TICK_Q, rasteira no CLIP_GIL_ESQUIVA_TICK_Q,
  especial/super no CLIP_SUPER_TICK_Q (CLIP_MAX_Q esgotado),
  frente_meio no CLIP_DASH_FRENTE_Q, frente_saida no
  CLIP_GIL_CORRER_TICK_Q (dash frente só tinha 1 slot livre),
  recuo no CLIP_GIL_DASH_TRAS_TICK_Q.
- R36S 2.264.0: 24/24 `POSE_XGL11_*` com PNG próprio em
  gil-marvila (NPOSE 462->486, TEX_MAX 665->689 pior par
  Darkness486+203, BASE_B 391->415, pose só-Gil ch=9),
  token trocado em clip genérico/vizinho declarado (soco no
  CLIP_GUARDA_ENTRADA_PE, soco baixo no
  CLIP_BLOQUEAR_AGACHADO, soco aéreo no CLIP_APANHAR_AEREO,
  chute/frente no CLIP_DASH_FRENTE, chute aéreo no
  CLIP_CAIR_AR, rasteira no CLIP_AGACHAR_DESCER, empurrão no
  CLIP_ASSENTA_BLOCK, especial/super no CLIP_MAX, forte no
  CLIP_FREIO, recuo no CLIP_DASH_TRAS), canvas/âncora da
  pose-base. Extras fora dos zips de sprites, igual às levas
  anteriores (subida em bloco inclui os PNG soltos). Pinos de
  contagem acompanharam NPOSE (NCHAR*NPOSE 5346, ultima 485,
  p2 a partir de 462).

## Ressalvas
Braços definidos em algumas; soco/chute/rasteira meio quase
igual à saída; empurrão de palmas abertas; especial/super com
aura roxa grande nas mãos; franja magenta leve no cabelo;
poses ativas em slot sem `hit=` (o quadro do golpe em si segue
o de antes — a pose nova completa meio/saída do movimento, não
o impacto). Blend restante 282/942. Único (1 genérica no
ativo) ficou pra próxima leva.

## Testes host (não é aparelho)
Frente (`testar_triplo11_gil.py`, FALHAS 0, inclui blend
282), idempotência (remapear/atlas/empacotar reaplicados sem
mudança), 3DS check_syntax OK, R36S `make teste` headless
**OK**, Mobile captura real Robolectric (Darkness x Gil na
Usina + seleção grade 11, capturas em
`capturas-reais/triplo11-gil-2026-12-27/`; contato não é
captura). Host não é aparelho.

Está em 67%, faltam 33%, gate fechado, Jhonatan fora.
Espaços não atualizados (só nos 100%, como ele pediu).
Nada subido, sem CI.

## Próximo
Jão nova leva nos golpes registrados, no mesmo método;
depois os demais, um por vez.
