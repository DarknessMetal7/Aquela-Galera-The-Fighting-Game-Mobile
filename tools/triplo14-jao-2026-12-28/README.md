# Triplo14 Jão — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `j14_*` do Jão Sequela, preparação e volta
dos golpes (soco, soco baixo, chute, rasteira, forte, único,
especial, super, MAX, empurrão CD, aéreo, recuo), 4 folhas
chroma magenta 1600×800 3×2 da direção aprovada 2026-12-24 +
contato triplo13, conferidas uma a uma, **nenhuma
descartada**, sem aprovação do Guigo ainda. Rosto magro/
alongado, barba curta rala + cavanhaque, brinco, gorro
xadrez preto/branco, camiseta branca geek, jeans azul,
magro braços finos, proporção igual aos demais sem
desproporção. Folhas geradas da direção aprovada, **não é
desenho à mão literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.435.0/code498: canvas 520, pés na base, cada pose
  substituindo slot blend `j2_b_*` sem `hit=`, ticks/hitboxes/
  dano intactos. Blend Jão **226→202/942**; Jão
  **312→336 poses novas**; joao 610→634 sprites; zips 93
  partes/8.731 (nova parte sprites-joao-parte6); fatorPoseJ14
  20261228 1.1818f na cadeia após Gl14; preload só joao;
  Sombra sem duplicar. Vizinhos declarados: soco/soco_baixo/
  forte_volta no FRENTE, chute_volta no CHUTE_AEREO,
  aéreo no REC_AEREA (clips próprios sem slot blend livre).
- 3DS 0.410.0: 24/24 em atlas novo `extra_jao7`
  (rgba5551, frames 1898–1921, tokens FR_XJ7_00..23, dono
  7), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 3652 entradas/43.787.449 bytes,
  sha256 `f773f6c29338…`. Clips genéricos/vizinhos declarados
  no manifesto-3ds.json (preps no GARRA3_TICK/SUPER_TICK,
  voltas e soco baixo/rasteira no SUPER_SEQ_TICK_Q —
  GARRA2_Q esgotado e GARRA3/SUPER_TICK sem slot livre pras
  voltas —, aéreo no APANHAR_AEREO_Q, recuo no
  CLIP_JAO_DASH_TRAS_TICK_Q; clips de golpe próprios do Jão
  não existem no 3DS).
- R36S 2.298.0: 24/24 `POSE_XJ14_*` com PNG próprio em
  joao-sequela (NPOSE 1278→1302, TEX_MAX 1553→1577 pior par
  1302+275, BASE_B 1207→1231, pose só-Jão ch=6), token
  trocado em clip genérico/vizinho declarado
  (SOCO/SOCO_BAIXO/CHUTE/CHUTE_BAIXO/CD/SUPER/SUPER_SEQ/
  MAX/REC_AEREA do Darkness; recuo_prep e recuo_volta no
  REC_AEREA porque DASH_TRAS esgotou; super_volta no
  DERROTA porque o SUPER_SEQ não tem slot livre compatível
  — quadro 0 é pino POSE_ESP e quadros 3–5 esperam base
  ESP15 — e REC_AEREA tem pino de padrão), canvas/âncora da
  pose-base. Extras fora dos zips de sprites, igual às levas
  anteriores.

## Ressalvas
Braços definidos em algumas; voltas leem guarda;
especial/super/MAX com aura azul grande; empurrão_prep com
palmas abertas lendo empurrão ativo; aéreo_prep lê soco
ativo; canvas-base baixo no R36S em soco_baixo_volta/
rasteira (170×204), chute_prep (200×440), aéreo (320×300) e
recuo (207×307/287×380, pose encaixada no molde); ativas em
slot sem `hit=` (o quadro do golpe em si segue o de antes —
a pose nova completa a preparação/volta do golpe, não o
impacto). Blend restante 202/942.

## Testes host (não é aparelho)
Frente (`testar_triplo14_jao.py`, FALHAS 0, inclui blend 202
contado), idempotência (remapear/atlas/empacotar reaplicados
sem mudança), 3DS `check_syntax.sh` OK, R36S `make teste`
headless **OK** (corrigido no caminho: super_volta fora do
SUPER_SEQ/REC_AEREA pelos pinos, no vizinho DERROTA
declarado). Mobile sem Java/Gradle local, captura
Robolectric não rodada; contato das aplicadas (não é captura
do jogo) em `capturas-reais/triplo14-jao-2026-12-28/`. Host
não é aparelho.

Está em 70%, faltam 30%. Nada subido, sem CI. Jhonatan fora.

## Próximo
PV triplo14 no mesmo método (fecha a rodada nos 11);
vereditos dele, voz gravada, foto do Jhonatan, aparelho real
e zerar conferindo; subida em bloco só quando ele mandar.
