# Triplo14 Gil — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `gl14_*` do Gil Kurtinho, preparação e volta
dos golpes (soco, soco baixo, chute, rasteira, forte, único,
especial, super, MAX, empurrão CD, aéreo, recuo), 4 folhas
chroma magenta 1600×800 3×2 da direção aprovada 2026-12-24 +
contato triplo13, conferidas uma a uma, **nenhuma
descartada**, sem aprovação do Guigo ainda. Cabelão castanho
ondulado até os ombros, bigode/cavanhaque/barba curta,
tatuagens, camiseta cinza-escuro, corrente prateada, cargo
preta, magro, proporção do Darkness. Folhas geradas da
referência aprovada, **não é desenho à mão literal nem igual
ao vídeo**.

## Aplicação
- Mobile 0.434.0/code497: canvas 520, pés na base, cada pose
  substituindo slot blend `g2_b_*` sem `hit=`, ticks/hitboxes/
  dano intactos. Blend Gil **234→210/942**; Gil **312→336
  poses novas**; gil 610→634 sprites; zips 92 partes/8.707
  (sem parte nova); fatorPoseGl1420261228 1.1818f na cadeia
  após Rf14; preload só gil; Sombra sem duplicar. Vizinhos
  declarados: soco/soco_baixo/forte_volta no FRENTE (soco e
  soco baixo sem slot blend livre, forte só 1 livre),
  chute no CHUTE_AEREO, aéreo no REC_AEREA.
- 3DS 0.409.0: 24/24 em atlas novo `extra_gil6` (rgba5551,
  frames 1874–1897, tokens FR_XG6_00..23, dono 10), só no par
  solo/seleção, fallback equivalente, sem apagar nada;
  gfx.zip 3627 entradas/43.537.576 bytes, sha256
  `0ccc3c87edce…`. Clips genéricos/vizinhos declarados no
  manifesto-3ds.json (soco/chute/forte/empurrão no
  GARRA3_TICK — SOCO_Q esgotado —, soco baixo/rasteira no
  GARRA2_TICK, único/super no SUPER_SEQ_TICK, especial/MAX
  no SUPER_TICK, aéreo no APANHAR_AEREO_Q, recuo no
  GIL_DASH_TRAS_TICK_Q; clips de golpe próprios do Gil não
  existem no 3DS).
- R36S 2.297.0: 24/24 `POSE_XGL14_*` com PNG próprio em
  gil-marvila (NPOSE 1254→1278, TEX_MAX 1529→1553 pior par
  1278+275, BASE_B 1183→1207, pose só-Gil ch=9), token
  trocado em clip genérico/vizinho declarado
  (SOCO/SOCO_BAIXO/CHUTE/CHUTE_BAIXO/CD/SUPER/SUPER_SEQ/
  MAX/REC_AEREA/DASH_TRAS do Darkness; recuo_volta no
  REC_AEREA porque DASH_TRAS esgotou), canvas/âncora da
  pose-base. Extras fora dos zips de sprites, igual às levas
  anteriores.

## Ressalvas
Braços definidos em algumas; soco prep/volta parecidas;
especial/super/MAX com aura/energia grande; empurrão_volta
palma aberta lendo empurrão ativo; único_prep de costas;
voltas leem guarda; canvas-base baixo no R36S em soco_baixo_
volta/rasteira (170×204), chute_prep/recuo_prep (200×440) e
aéreo (320×300, pose encaixada no molde); ativas em slot sem
`hit=` (o quadro do golpe em si segue o de antes — a pose
nova completa a preparação/volta do golpe, não o impacto).
Blend restante 210/942.

## Testes host (não é aparelho)
Frente (`testar_triplo14_gil.py`, FALHAS 0, inclui blend 210
contado), idempotência (remapear/atlas/empacotar reaplicados
sem mudança), 3DS `check_syntax.sh` OK, R36S `make teste`
headless **OK**. Mobile sem Java/Gradle local, captura
Robolectric não rodada; contato das aplicadas (não é captura
do jogo) em `capturas-reais/triplo14-gil-2026-12-28/`. Host
não é aparelho.

Está em 70%, faltam 30%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Jão/PV triplo14 no mesmo método, um por vez; vereditos dele,
voz gravada, foto do Jhonatan, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
