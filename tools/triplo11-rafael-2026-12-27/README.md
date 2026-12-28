# Triplo11 Rafael — 2026-12-27 (local, sem subir, não pronto)

24 poses novas `rf11_*` do Rafael Magrão nos golpes registrados
na auditoria de movimentação/fluidez (soco, soco baixo, soco
aéreo, chute, chute aéreo, rasteira, empurrão CD, especial,
forte, frente, recuo, super — meio e saída de cada um), 4 folhas
chroma magenta 1600x800 3x2 da direção aprovada em 2026-12-24 +
contato triplo8, conferidas uma a uma, **nenhuma descartada**,
sem aprovação do Guigo ainda. Magrão, braços finos, topo
descolorido, bigode fino + faixa no queixo, piercing, faixa
vermelha na cintura, bêbado cambaleando estilo Chin, proporção
do Darkness. Folhas geradas da referência aprovada, **não é
desenho à mão literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.400.0/code463: canvas 520, pés na base, cada pose
  substituindo slot blend `r2_b_*` sem `hit=` do clip do golpe,
  ticks/hitboxes/dano intactos. Blend Rafael **330->306/942**;
  Rafael **240->264 poses novas**; rafael 538->562 sprites;
  zips 83 partes/7.891; fatorPoseRf1120261227 1.1818f;
  preload só rafael, Sombra sem duplicar.
- 3DS 0.375.0: 24/24 em atlas novo `extra_rafael3` (rgba5551,
  frames 1058-1081, tokens FR_XR3_00..23, dono 9), só no par
  solo/seleção, fallback equivalente, sem apagar nada;
  gfx.zip 2777 entradas/35233810 bytes, sha256
  `fe72b1e45aca…`. Clips genéricos/vizinhos declarados (golpes
  genéricos do 3DS sem slot livre sem hit): soco/empurrão no
  CLIP_RAFAEL_BLOQUEAR_TICK_Q, soco baixo no
  CLIP_RAFAEL_BLOQUEAR_AGACH_TICK_Q, soco aéreo no CLIP_PULAR_Q
  e CLIP_RAFAEL_APANH_AR_TICK_Q, chute/forte no
  CLIP_RAFAEL_ANDAR_TICK_Q, chute aéreo no
  CLIP_RAFAEL_APANH_AR_TICK_Q, rasteira no
  CLIP_RAFAEL_ESQUIVA_TICK_Q, especial no CLIP_MAX_Q, frente no
  CLIP_DASH_FRENTE_Q, recuo no CLIP_RAFAEL_DASH_TRAS_TICK_Q,
  super no CLIP_SUPER_TICK_Q.
- R36S 2.263.0: 24/24 `POSE_XRF11_*` com PNG próprio em
  rafael-nazario (NPOSE 438->462, TEX_MAX 641->665 pior par
  Darkness462+203, BASE_B 367->391, pose só-Rafael ch=8),
  token trocado em clip genérico/vizinho declarado (soco no
  CLIP_GUARDA_ENTRADA_PE, soco baixo no
  CLIP_BLOQUEAR_AGACHADO, soco aéreo no CLIP_APANHAR_AEREO,
  chute/frente no CLIP_DASH_FRENTE, chute aéreo no
  CLIP_CAIR_AR, rasteira no CLIP_AGACHAR_DESCER, empurrão no
  CLIP_ASSENTA_BLOCK, especial/super no CLIP_MAX, forte no
  CLIP_FREIO, recuo no CLIP_DASH_TRAS), canvas/âncora da
  pose-base. Extras fora dos zips de sprites, igual às levas
  anteriores (subida em bloco inclui os PNG soltos).

## Ressalvas
Braços definidos em algumas; saídas lê cambaleio/guarda;
empurrão de palmas abertas; super com aura vermelha grande nas
mãos; chute_aereo_saida achatado no canvas-base do R36S
(281x78); poses ativas em slot sem `hit=` (o quadro do golpe
em si segue o de antes — a pose nova completa meio/saída do
movimento, não o impacto). Blend restante 306/942. Único
(1 genérica no ativo) ficou pra próxima leva.

## Testes host (não é aparelho)
Frente (`testar_triplo11_rafael.py`, FALHAS 0, inclui blend
306), idempotência (remapear/atlas/empacotar reaplicados sem
mudança), 3DS check_syntax OK, R36S `make teste` headless
**OK**, Mobile captura real Robolectric (Darkness x Rafael na
Usina + seleção grade 11, capturas em
`capturas-reais/triplo11-rafael-2026-12-27/`; contato não é
captura). Host não é aparelho.

Está em 67%, faltam 33%, gate fechado, Jhonatan fora.
Espaços não atualizados (só nos 100%, como ele pediu).
Nada subido, sem CI.

## Próximo
Gil nova leva nos golpes registrados, no mesmo método;
depois os demais, um por vez.
