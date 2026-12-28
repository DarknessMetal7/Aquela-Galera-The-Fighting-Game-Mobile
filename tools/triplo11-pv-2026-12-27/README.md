# Triplo11 PV — 2026-12-27 (local, sem subir, não pronto)

24 poses novas `pv11_*` do PV Pvoi nos golpes registrados
na auditoria de movimentação/fluidez (soco, soco baixo, soco
aéreo, chute, chute aéreo, rasteira, empurrão CD, especial,
forte, frente, recuo, super — meio e saída de cada um), 4 folhas
chroma magenta 1600x800 3x2 da direção aprovada em 2026-12-24 +
contato triplo8, conferidas uma a uma, **nenhuma descartada**,
sem aprovação do Guigo ainda. Magro não musculoso, degradê
curto, bigode fino, cavanhaque curto, tatuagens, corrente
dourada, camiseta bege lisa, calça verde escura, botas pretas,
quicando estilo Joe, proporção do Darkness. Folhas geradas da
referência aprovada, **não é desenho à mão literal nem igual
ao vídeo**. Com esta rodada o triplo11 fecha nos 11
(Darkness/Batuta 312 poses novas; os outros 9, 264 cada).

## Aplicação
- Mobile 0.403.0/code466: canvas 520, pés na base, cada pose
  substituindo slot blend `pv2_b_*` sem `hit=` do clip do golpe,
  ticks/hitboxes/dano intactos. Blend PV **294->270/942**;
  PV **240->264 poses novas**; pv 538->562 sprites;
  zips 84 partes/7.963; fatorPosePv1120261227 1.1818f;
  preload só pv, Sombra sem duplicar.
- 3DS 0.378.0: 24/24 em atlas novo `extra_pv3` (rgba5551,
  frames 1130-1153, tokens FR_XPV3_00..23, dono 11), só no par
  solo/seleção, fallback equivalente, sem apagar nada;
  gfx.zip 2852 entradas/35795509 bytes, sha256
  `cd97ddcbf499…`. Clips genéricos/vizinhos declarados (golpes
  genéricos do 3DS sem slot livre sem hit): soco/empurrão no
  CLIP_PV_BLOQUEAR_TICK_Q, soco baixo no
  CLIP_PV_BLOQUEAR_AGACH_TICK_Q, soco aéreo/chute aéreo no
  CLIP_PV_APANH_AR_TICK_Q, chute/forte no
  CLIP_PV_ANDAR_TICK_Q, rasteira no CLIP_PV_ESQUIVA_TICK_Q,
  especial/super no CLIP_SUPER_TICK_Q, frente no
  CLIP_PV_CORRER_TICK_Q, recuo no CLIP_PV_DASH_TRAS_TICK_Q.
- R36S 2.266.0: 24/24 `POSE_XPV11_*` com PNG próprio em
  paulo-vitor-pv (NPOSE 510->534, TEX_MAX 713->737 pior par
  Darkness534+203, BASE_B 439->463, pose só-PV ch=10),
  token trocado em clip genérico/vizinho declarado (soco no
  CLIP_VIRAR, soco baixo/rasteira no CLIP_BLOQUEAR_AGACHADO,
  soco aéreo no CLIP_APANHAR_AEREO, chute no
  CLIP_VIRAR_CORRER, chute aéreo no CLIP_CAIR_AR, empurrão no
  CLIP_ASSENTA_HIT, especial/super no CLIP_TAUNT_PV, forte no
  CLIP_FREIO, frente no CLIP_POUSO, recuo no CLIP_DASH_TRAS —
  CLIP_AGACHAR_DESCER e CLIP_MAX esgotados nas levas
  anteriores), canvas/âncora da pose-base. Extras fora dos
  zips de sprites, igual às levas anteriores (subida em bloco
  inclui os PNG soltos). Pinos de contagem acompanharam NPOSE
  (NCHAR*NPOSE 5874, ultima 533, p2 a partir de 510).

## Ressalvas
Braços definidos em algumas; empurrão de palmas abertas;
especial/super com aura dourada grande; saídas leem guarda;
soco_baixo_saida lê guarda em pé; chute_meio alto; recuo_meio
lê esquiva; franja magenta leve; fit pequeno de
soco_baixo_meio/rasteira/frente_meio no canvas-base do R36S
(170x204); poses ativas em slot sem `hit=` (o quadro do golpe
em si segue o de antes — a pose nova completa meio/saída do
movimento, não o impacto). Blend restante 270/942. Único
(1 genérica no ativo) ficou pra próxima leva.

## Testes host (não é aparelho)
Frente (`testar_triplo11_pv.py`, FALHAS 0, inclui blend
270), idempotência (remapear/atlas/empacotar reaplicados sem
mudança), 3DS check_syntax OK, R36S `make teste` headless
**OK** (corrigido no caminho: enum ganhou
POSE_XGL11_SUPER_SAIDA duplicado no lugar do
POSE_XJ11_SUPER_SAIDA — script e main.c corrigidos), Mobile
captura real Robolectric (Darkness x PV na Usina + seleção
grade 11, capturas em `capturas-reais/triplo11-pv-2026-12-27/`;
contato não é captura). Host não é aparelho.

Está em 67%, faltam 33%, gate fechado, Jhonatan fora.
Espaços não atualizados (só nos 100%, como ele pediu).
Nada subido, sem CI.

## Próximo
Triplo11 fechado nos 11. Seguir a fila até o gate: próximas
levas de quadros (único e blend restante), vereditos dele,
voz gravada, aparelho real e zerar conferindo; subida em
bloco só quando ele mandar.
