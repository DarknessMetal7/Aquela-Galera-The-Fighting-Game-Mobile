# Triplo13 Rafael — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `rf13_*` do Rafael Magrão, preparação e volta
da movimentação bêbada (andar, correr, pular/pouso, agachar,
defender, dash frente/trás, apanhar, cair, levantar, esquiva,
taunt, vitória, entrada, guarda), 4 folhas chroma magenta
1600×800 3×2 da direção aprovada 2026-12-24 + contato
triplo12, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Magrão, braços finos, topo
descolorido, bigode fino + faixa no queixo, piercing, faixa
vermelha na cintura, cambaleando estilo Chin, proporção do
Darkness. Folhas geradas da referência aprovada, **não é
desenho à mão literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.422.0/code485: canvas 520, pés na base, cada pose
  substituindo slot blend `r2_b_*` sem `hit=`, ticks/hitboxes/
  dano intactos. Blend Rafael **282→258/942**; Rafael
  **288→312 poses novas**; rafael 586→610 sprites; zips 89
  partes/8.419 (sem parte nova); fatorPoseRf1320261228
  1.1818f; preload só rafael; Sombra sem duplicar. Vizinhos
  declarados: pouso no POUSO_ANDAR, agachar_volta no
  VIRAR_AGACHADO, defender_volta no VIRAR_DEFESA,
  dash_frente no CORRIDA_INICIO (dash_frente/freda sem blend
  livre), apanhar_volta no APANHAR_AEREO, guarda no
  IMPACTO_GUARDA.
- 3DS 0.397.0: 24/24 em atlas novo `extra_rafael5`
  (rgba5551, frames 1586–1609, tokens FR_XR5_00..23, dono
  9), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 3327 entradas/40.402.811 bytes,
  sha256 `dfd458123dd2…`. Clips tick do Rafael onde existem
  (andar/correr/defender/dash_tras/apanhar/cair/levantar/
  esquiva) e genéricos/vizinhos declarados no
  manifesto-3ds.json (pular/pouso/vitoria_volta/entrada no
  ENTRADA_Q, agachar no VIRAR_AGACHADO_Q, dash_frente no
  VIRAR_CORRER_Q, taunt no TAUNT_Q, vitoria_prep no
  VITORIA_Q, guarda no BLOQUEAR_TICK_Q).
- R36S 2.285.0: 24/24 `POSE_XRF13_*` com PNG próprio em
  rafael-nazario (NPOSE 966→990, TEX_MAX 1217→1241 pior par
  990+251, BASE_B 895→919, pose só-Rafael ch=8/9), token
  trocado em clip genérico/vizinho declarado, canvas/âncora
  da pose-base. Extras fora dos zips de sprites, igual às
  levas anteriores.

## Ressalvas
Braços definidos em algumas; andar prep/volta parecidas;
defender_prep palmas abertas altas; taunt_prep com garrafa;
vitória sorriso largo; voltas leem guarda/cambaleio;
canvas-base baixo no R36S em agachar/defender/cair/levantar
(pose encaixada no molde); ativas em slot sem `hit=` (o
quadro do golpe em si segue o de antes — a pose nova
completa a preparação/volta do movimento, não o impacto).
Blend restante 258/942.

## Testes host (não é aparelho)
Frente (`testar_triplo13_rafael.py`, FALHAS 0, inclui blend
258 contado), idempotência (remapear/atlas/empacotar
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK**. Mobile sem Java/Gradle local,
captura Robolectric não rodada; contato das aplicadas (não
é captura do jogo) em
`capturas-reais/triplo13-rafael-2026-12-28/`. Host não é
aparelho.

Nada subido, sem CI. Jhonatan fora. Próximo: Gil triplo13
no mesmo método; vereditos dele, voz gravada, aparelho real
e zerar conferindo.
