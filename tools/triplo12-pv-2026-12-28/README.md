# Triplo12 PV — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `pv12_*` do PV Pvoi estilo Joe, preparação e
volta dos golpes (soco, soco baixo, soco aéreo, chute, chute
aéreo, rasteira, empurrão CD, especial, forte, frente, recuo,
super), 4 folhas chroma magenta 1600×800 3×2 da direção
aprovada 2026-12-24 + contato triplo11, conferidas uma a uma,
**nenhuma descartada**, sem aprovação do Guigo ainda. Magro
não musculoso, degradê curto, bigode fino, cavanhaque curto,
tatuagens, corrente dourada, camiseta bege, calça verde
escura, botas pretas, proporção do Darkness. Folhas geradas
da direção aprovada, **não é desenho à mão literal nem igual
ao vídeo**. Com o PV, **o triplo12 fecha nos 11**.

## Aplicação
- Mobile 0.414.0/code477: canvas 520, pés na base, cada pose
  substituindo slot blend `pv2_b_*` sem `hit=`, ticks/hitboxes/
  dano intactos. Blend PV **270→246/942**; PV **264→288 poses
  novas**; pv 562→586 sprites; zips 88 partes/8.227 (nova
  parte5); fatorPosePv1220261228 1.1818f; preload só pv;
  Sombra sem duplicar. Vizinhos declarados: soco prep/volta
  no FORTE e soco_aereo prep/volta no PULAR.
- 3DS 0.389.0: 24/24 em atlas novo `extra_pv4` (rgba5551,
  frames 1394–1417, tokens FR_XPV4_00..23, dono 11), só no
  par solo/seleção, fallback equivalente, sem apagar nada;
  gfx.zip 3127 entradas/38391807 bytes, sha256
  `b08e2da7f827…`. Clips genéricos/vizinhos declarados no
  manifesto-3ds.json (especial/super no CLIP_SUPER_TICK_Q).
- R36S 2.277.0: 24/24 `POSE_XPV12_*` com PNG próprio em
  paulo-vitor-pv (NPOSE 774→798, TEX_MAX 1001→1025 pior par
  798+227, BASE_B 703→727, pose só-PV ch=10), token trocado
  em clip genérico/vizinho declarado (ASSENTA_TONTO,
  VIRAR_AGACHADO, APANHAR_AEREO, VIRAR_CORRER, ROLAMENTO,
  ASSENTA_GETUP, TAUNT_PV, POUSO, ASSENTA_DASHBACK,
  VITORIA_PV — genéricos do golpe esgotados), canvas/âncora
  da pose-base. Extras fora dos zips de sprites. Corrigido no
  caminho: enum ganhou POSE_XGL12_SUPER_VOLTA duplicado no
  lugar do POSE_XJ12_SUPER_VOLTA — script e main.c corrigidos.

## Blend total da rodada nos 11
Darkness 297/976, Batuta 276/928, Nuscas 321/942, Alex
313/942, Piu 258/942, Mushi 161/912, Sombra 81/672, Rafael
282/942, Gil 258/942, Jão 250/942, PV 246/942.
**Total restante: 2.743 slots derivados** (rodada triplo12
tirou 264, 24 por lutador). Poses novas: Darkness/Batuta
336 cada; os outros 9, 288 cada.

## Ressalvas
Braços definidos em algumas, sem musculoso demais;
`soco_prep`, `soco_baixo_prep` e `empurrao_prep` leem golpe
ativo; empurrão palmas abertas; especial/super com aura
dourada grande; voltas leem guarda; fit pequeno em canvas
baixo do R36S (170×204 em soco_baixo/rasteira/frente_prep);
ativas em slot sem `hit=` (o quadro do golpe em si segue o
de antes — a pose nova completa a preparação/volta do
movimento, não o impacto). Blend restante 246/942.

## Testes host (não é aparelho)
Frente (`testar_triplo12_pv.py`, FALHAS 0, inclui blend 246),
idempotência (remapear/empacotar/atlas reaplicados sem
mudança), 3DS `check_syntax.sh` OK, R36S `make teste`
headless **OK**. Mobile sem Java/Gradle local; contato das
aplicadas (não é captura do jogo) em
`capturas-reais/triplo12-pv-2026-12-28/contato-pv-pv12-aplicadas.png`.
Host não é aparelho. Nada subido, sem CI. Jhonatan fora.

## Próximo
Triplo12 fechado nos 11. Recálculo da porcentagem pela
conversa principal; próximas levas de quadros, vereditos
dele, voz gravada, foto do Jhonatan, aparelho real e zerar
conferindo.
