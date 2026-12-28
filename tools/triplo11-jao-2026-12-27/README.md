# Triplo11 Jão — 2026-12-27 (local, sem subir, não pronto)

24 poses novas `j11_*` do Jão Sequela nos golpes registrados
na auditoria de movimentação/fluidez (soco, soco baixo, soco
aéreo, chute, chute aéreo, rasteira, empurrão CD, especial,
forte, frente, recuo, super — meio e saída de cada um), 4 folhas
chroma magenta 1600x800 3x2 da direção aprovada em 2026-12-24 +
contato triplo8, conferidas uma a uma, **nenhuma descartada**,
sem aprovação do Guigo ainda. Rosto magro/alongado, barba curta
rala + cavanhaque, brinco, gorro xadrez preto/branco, camiseta
branca geek, jeans azul, magro braços finos, proporção do
Darkness sem desproporção. Folhas geradas da referência aprovada,
**não é desenho à mão literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.402.0/code465: canvas 520, pés na base, cada pose
  substituindo slot blend `j2_b_*` sem `hit=` do clip do golpe,
  ticks/hitboxes/dano intactos. Blend Jão **298->274/942**;
  Jão **240->264 poses novas**; joao 538->562 sprites;
  zips 84 partes/7.939; fatorPoseJ1120261227 1.1818f;
  preload só joao, Sombra sem duplicar.
- 3DS 0.377.0: 24/24 em atlas novo `extra_jao4` (rgba5551,
  frames 1106-1129, tokens FR_XJ4_00..23, dono 7), só no par
  solo/seleção, fallback equivalente, sem apagar nada;
  gfx.zip 2827 entradas/35624374 bytes, sha256
  `fda2141b1cbf…`. Clips genéricos/vizinhos declarados (golpes
  genéricos do 3DS sem slot livre sem hit): soco/empurrão no
  CLIP_JAO_BLOQUEAR_TICK_Q, soco baixo no
  CLIP_JAO_BLOQUEAR_AGACH_TICK_Q, soco aéreo/chute aéreo no
  CLIP_JAO_APANH_AR_TICK_Q, chute/forte no
  CLIP_JAO_ANDAR_TICK_Q, rasteira no CLIP_JAO_ESQUIVA_TICK_Q,
  especial/super no CLIP_SUPER_TICK_Q, frente no
  CLIP_JAO_CORRER_TICK_Q (dash frente genérico esgotado),
  recuo no CLIP_JAO_DASH_TRAS_TICK_Q.
- R36S 2.265.0: 24/24 `POSE_XJ11_*` com PNG próprio em
  joao-sequela (NPOSE 486->510, TEX_MAX 689->713 pior par
  Darkness510+203, BASE_B 415->439, pose só-Jão ch=6),
  token trocado em clip genérico/vizinho declarado (soco no
  CLIP_VIRAR, soco baixo no CLIP_BLOQUEAR_AGACHADO, soco aéreo
  no CLIP_APANHAR_AEREO, chute no CLIP_VIRAR_CORRER, chute
  aéreo no CLIP_CAIR_AR, rasteira no CLIP_AGACHAR_DESCER,
  empurrão no CLIP_ASSENTA_HIT, especial/super no CLIP_MAX,
  forte no CLIP_FREIO, frente no CLIP_POUSO, recuo no
  CLIP_DASH_TRAS — genéricos das levas anteriores esgotados),
  canvas/âncora da pose-base. Extras fora dos zips de sprites,
  igual às levas anteriores (subida em bloco inclui os PNG
  soltos). Pinos de contagem acompanharam NPOSE (NCHAR*NPOSE
  5610, ultima 509, p2 a partir de 486).

## Ressalvas
Braços definidos em algumas; empurrão de palmas abertas;
especial/super com aura roxa nas mãos; saídas leem guarda/idle;
franja magenta leve; poses ativas em slot sem `hit=` (o quadro
do golpe em si segue o de antes — a pose nova completa
meio/saída do movimento, não o impacto). Blend restante
274/942. Único (1 genérica no ativo) ficou pra próxima leva.

## Testes host (não é aparelho)
Frente (`testar_triplo11_jao.py`, FALHAS 0, inclui blend
274), idempotência (remapear/atlas/empacotar reaplicados sem
mudança), 3DS check_syntax OK, R36S `make teste` headless
**OK**, Mobile captura real Robolectric (Darkness x Jão na
Usina + seleção grade 11, capturas em
`capturas-reais/triplo11-jao-2026-12-27/`; contato não é
captura). Host não é aparelho.

Está em 67%, faltam 33%, gate fechado, Jhonatan fora.
Espaços não atualizados (só nos 100%, como ele pediu).
Nada subido, sem CI.

## Próximo
PV nova leva nos golpes registrados, no mesmo método;
depois os demais, um por vez.
