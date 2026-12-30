# Triplo13 Jão — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `j13_*` do Jão Sequela, preparação e volta
da movimentação (andar, correr, pular/pouso, agachar,
defender, dash frente/trás, apanhar, cair, levantar, esquiva,
taunt, vitória, entrada, guarda), 4 folhas chroma magenta
1600×800 3×2 da direção aprovada 2026-12-24 + contato
triplo12, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Rosto magro/alongado, barba curta
rala + cavanhaque, brinco, gorro xadrez preto/branco,
camiseta branca geek, jeans azul, magro braços finos,
proporção igual aos demais sem desproporção. Folhas geradas
da direção aprovada, **não é desenho à mão literal nem igual
ao vídeo**.

## Aplicação
- Mobile 0.424.0/code487: canvas 520, pés na base, cada pose
  substituindo slot blend `j2_b_*` sem `hit=`, ticks/hitboxes/
  dano intactos. Blend Jão **250→226/942**; Jão
  **288→312 poses novas**; joao 586→610 sprites; zips 89
  partes/8.467 (sem parte nova); fatorPoseJ1320261228
  1.1818f; preload só joao; Sombra sem duplicar. Vizinhos
  declarados: pouso no POUSO_ANDAR, agachar_volta no
  VIRAR_AGACHADO, defender_volta no VIRAR_DEFESA,
  dash_frente no ANDAR_INICIO (dash_frente/corrida_inicio/
  freda sem blend livre), apanhar_volta no APANHAR_AEREO,
  guarda no IMPACTO_GUARDA.
- 3DS 0.399.0: 24/24 em atlas novo `extra_jao6`
  (rgba5551, frames 1634–1657, tokens FR_XJ6_00..23, dono
  7), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 3377 entradas/40.767.711 bytes,
  sha256 `96bfcfdda806…`. Clips tick do Jão onde existem
  (andar/correr/defender/dash_tras/apanhar/cair/levantar/
  esquiva) e genéricos/vizinhos declarados no
  manifesto-3ds.json (pular/pouso/agachar_volta/taunt no
  ENTRADA_Q — VIRAR_AGACHADO_Q esgotado —, agachar no
  VIRAR_AGACHADO_Q, dash_frente no VIRAR_CORRER_Q, vitória
  no TONTO_Q e entrada/guarda no BLOQUEAR_TICK_Q —
  ENTRADA_Q esgotado).
- R36S 2.287.0: 24/24 `POSE_XJ13_*` com PNG próprio em
  joao-sequela (NPOSE 1014→1038, TEX_MAX 1265→1289 pior par
  1038+251, BASE_B 943→967, pose só-Jão ch=6), token
  trocado em clip genérico/vizinho declarado (pouso no
  PULO_DARK — POUSO esgotado), canvas/âncora da pose-base.
  Pinos acompanhados: tHit 17→18 (j13 apanhar +1 pose
  distinta) e teste de poses distintas contando poses
  extra (vistas 186→2048). Extras fora dos zips de
  sprites, igual às levas anteriores.

## Ressalvas
Braços definidos em algumas; dash_tras lê avanço pra
frente; esquiva_volta ajoelhado em guarda; taunt com dedo
apontando; vitória_volta com braços altos demais; voltas
leem guarda; canvas-base baixo no R36S em
agachar_volta/cair/levantar (pose encaixada no molde);
ativas em slot sem `hit=` (o quadro do golpe em si segue o
de antes — a pose nova completa a preparação/volta do
movimento, não o impacto). Blend restante 226/942.

## Testes host (não é aparelho)
Frente (`testar_triplo13_jao.py`, FALHAS 0, inclui blend
226 contado), idempotência (remapear/atlas/empacotar
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK**. Mobile sem Java/Gradle local,
captura Robolectric não rodada; contato das aplicadas (não
é captura do jogo) em
`capturas-reais/triplo13-jao-2026-12-28/`. Host não é
aparelho.

Nada subido, sem CI. Jhonatan fora. Próximo: PV triplo13
no mesmo método (fecha a rodada nos 11); vereditos dele,
voz gravada, aparelho real e zerar conferindo.
