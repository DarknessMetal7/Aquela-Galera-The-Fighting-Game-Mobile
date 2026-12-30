# Triplo13 Gil — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `gl13_*` do Gil Kurtinho, preparação e volta
da movimentação (andar, correr, pular/pouso, agachar,
defender, dash frente/trás, apanhar, cair, levantar, esquiva,
taunt, vitória, entrada, guarda), 4 folhas chroma magenta
1600×800 3×2 da direção aprovada 2026-12-24 + contato
triplo12, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Cabelão castanho ondulado até os
ombros, bigode/cavanhaque/barba curta, tatuagens, camiseta
cinza-escuro, corrente prateada, cargo preta, magro,
proporção do Darkness. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.423.0/code486: canvas 520, pés na base, cada pose
  substituindo slot blend `g2_b_*` sem `hit=`, ticks/hitboxes/
  dano intactos. Blend Gil **258→234/942**; Gil
  **288→312 poses novas**; gil 586→610 sprites; zips 89
  partes/8.443 (sem parte nova); fatorPoseGl1320261228
  1.1818f; preload só gil; Sombra sem duplicar. Vizinhos
  declarados: pouso no POUSO_ANDAR, agachar_volta no
  VIRAR_AGACHADO, defender_volta no VIRAR_DEFESA,
  dash_frente no CORRIDA_INICIO (dash_frente/freda sem blend
  livre), apanhar_volta no APANHAR_AEREO, guarda no
  IMPACTO_GUARDA.
- 3DS 0.398.0: 24/24 em atlas novo `extra_gil5`
  (rgba5551, frames 1610–1633, tokens FR_XG5_00..23, dono
  10), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 3352 entradas/40.603.178 bytes,
  sha256 `8b3a876b5308…`. Clips tick do Gil onde existem
  (andar/correr/defender/dash_tras/apanhar/cair/levantar/
  esquiva) e genéricos/vizinhos declarados no
  manifesto-3ds.json (pular/pouso/taunt/vitoria/entrada no
  ENTRADA_Q — TAUNT_Q/VITORIA_Q esgotados —, agachar no
  VIRAR_AGACHADO_Q, dash_frente no VIRAR_CORRER_Q, guarda
  no BLOQUEAR_TICK_Q).
- R36S 2.286.0: 24/24 `POSE_XGL13_*` com PNG próprio em
  gil-marvila (NPOSE 990→1014, TEX_MAX 1241→1265 pior par
  1014+251, BASE_B 919→943, pose só-Gil ch=9), token
  trocado em clip genérico/vizinho declarado (pouso no
  PULO_DARK — POUSO esgotado), canvas/âncora da pose-base.
  Pinos acompanhados: teste de blindagem com índice fora
  999→9999 (NPOSE passou de 999) e tHit 16→17 (gl13
  apanhar +1 pose distinta). Extras fora dos zips de
  sprites, igual às levas anteriores.

## Ressalvas
Braços definidos em algumas; andar/correr prep parecidas;
apanhar/cair com cabeça pra trás exagerada; taunt de mão
aberta; vitória sorriso; voltas leem guarda; canvas-base
baixo no R36S em defender/cair/levantar (pose encaixada no
molde); ativas em slot sem `hit=` (o quadro do golpe em si
segue o de antes — a pose nova completa a preparação/volta
do movimento, não o impacto). Blend restante 234/942.

## Testes host (não é aparelho)
Frente (`testar_triplo13_gil.py`, FALHAS 0, inclui blend
234 contado), idempotência (remapear/atlas/empacotar
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK**. Mobile sem Java/Gradle local,
captura Robolectric não rodada; contato das aplicadas (não
é captura do jogo) em
`capturas-reais/triplo13-gil-2026-12-28/`. Host não é
aparelho.

Nada subido, sem CI. Jhonatan fora. Próximo: Jão triplo13
no mesmo método; vereditos dele, voz gravada, aparelho real
e zerar conferindo.
