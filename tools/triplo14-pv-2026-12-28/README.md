# Triplo14 PV — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `pv14_*` do PV Pvoi estilo Joe, preparação e
volta dos golpes (soco, soco baixo, chute, rasteira, forte,
único, especial, super, MAX, empurrão CD, aéreo, recuo), 4
folhas chroma magenta 1600×800 3×2 da direção aprovada
2026-12-24 + contato triplo13, conferidas uma a uma,
**nenhuma descartada**, sem aprovação do Guigo ainda. Magro
não musculoso, braços finos, degradê curto, bigode fino,
cavanhaque curto, tatuagens, corrente dourada, camiseta bege
lisa, calça verde escura, botas pretas, proporção do
Darkness. Folhas geradas da direção aprovada, **não é desenho
à mão literal nem igual ao vídeo**. Com o PV, **o triplo14
fecha nos 11**.

## Aplicação
- Mobile 0.436.0/code499: canvas 520, pés na base, cada pose
  substituindo slot blend `pv2_b_*` sem `hit=`, ticks/hitboxes/
  dano intactos. Blend PV **222→198/942**; PV
  **312→336 poses novas**; pv 610→634 sprites; zips 93
  partes/8.755 (sem parte nova); fatorPosePv1420261228
  1.1818f na cadeia após J14; preload só pv; Sombra sem
  duplicar. Vizinhos declarados: soco/soco_baixo/forte_volta
  no FRENTE, chute no CHUTE_AEREO, aéreo no REC_AEREA (clips
  próprios sem slot blend livre). **Defeito irmão corrigido:**
  as listas de preload triplo14 de Darkness/Batuta/Nuscas/Alex
  estavam ligadas no ramo do PV; cada uma voltou ao ramo do
  dono, e a duplicata da lista triplo13 do Mushi saiu do ramo
  do Piu.
- 3DS 0.411.0: 24/24 em atlas novo `extra_pv6`
  (rgba5551, frames 1922–1945, tokens FR_XPV6_00..23, dono
  11), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 3677 entradas/43.993.090 bytes,
  sha256 `058539151b2a…`. Clips genéricos/vizinhos declarados
  no manifesto-3ds.json (soco_prep no GARRA3_TICK_Q, que só
  tinha 1 slot livre; chute/forte/empurrão/especial/max prep
  e as voltas no SUPER_SEQ_TICK_Q — SUPER_TICK_Q esgotado —,
  aéreo no APANHAR_AEREO_Q, recuo no
  CLIP_PV_DASH_TRAS_TICK_Q; clips de golpe próprios do PV não
  existem no 3DS).
- R36S 2.299.0: 24/24 `POSE_XPV14_*` com PNG próprio em
  paulo-vitor-pv (NPOSE 1302→1326, TEX_MAX 1577→1601 pior par
  1326+275, BASE_B 1231→1255, pose só-PV ch=10), token
  trocado em clip genérico/vizinho declarado
  (SOCO/SOCO_BAIXO/CHUTE/CHUTE_BAIXO/CD/SUPER/MAX/REC_AEREA/
  DERROTA do Darkness; soco_volta no GARRA_DARK2 porque
  SOCO_DARK só tinha 1 slot livre; super_prep no SUPER_DARK
  porque o quadro 0 do SUPER_DARK_SEQ é pino POSE_ESP;
  super_volta no DERROTA_DARK), canvas/âncora da pose-base.
  Extras fora dos zips de sprites, igual às levas anteriores.

## Blend total da rodada nos 11
Darkness 249/976, Batuta 228/928, Nuscas 273/942, Alex
265/942, Piu 210/942, Mushi 113/912, Sombra 33/672, Rafael
234/942, Gil 210/942, Jão 202/942, PV 198/942.
**Total restante: 2.215 slots derivados** (rodada triplo14
tirou 264, 24 por lutador; triplo13 fechou em 2.479).
Poses novas: Darkness/Batuta 384 cada; os outros 9, 336
cada.

## Ressalvas
Braços definidos em algumas, sem musculoso demais;
soco_volta com braço estendido e rosto parcialmente coberto;
único_prep de costas; empurrão com punhos fechados em vez de
palmas; recuo_prep lê queda pra trás; voltas leem guarda;
vento dourado contido em especial/super/MAX, sem aura grande;
canvas-base baixo no R36S em rasteira (170×204) e
super_volta (320×300), pose encaixada no molde; ativas em
slot sem `hit=` (o quadro do golpe em si segue o de antes —
a pose nova completa a preparação/volta do golpe, não o
impacto). Blend restante 198/942.

## Testes host (não é aparelho)
Frente (`testar_triplo14_pv.py`, FALHAS 0, inclui blend PV
198 e total 2.215 contados e os ramos de preload corrigidos),
idempotência (remapear/atlas/empacotar reaplicados sem
mudança), 3DS `check_syntax.sh` OK, R36S `make teste`
headless **OK** (corrigidos no caminho: pinos
TEX_MAX/NPOSE/conta/ultima acompanhando 1601/1326 e
super_prep fora do quadro pinado do SUPER_DARK_SEQ). Mobile
sem Java/Gradle local, captura Robolectric não rodada;
contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo14-pv-2026-12-28/`. Host não é
aparelho.

Está em 70%, faltam 30%. Nada subido, sem CI. Jhonatan fora.
Triplo14 fechado nos 11; recálculo da porcentagem pela
conversa principal.

## Próximo
Próximas levas um por vez; vereditos dele, voz gravada, foto
do Jhonatan, aparelho real e zerar conferindo; subida em
bloco só quando ele mandar.
