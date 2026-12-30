# Triplo12 Sombra — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `so12_*` do Sombra, preparação e volta da
movimentação própria (andar, correr, apanhar, bloquear,
bloquear agachado, pouso, entrar/sair da guarda, impacto
agachado, parar, descer, subir), 4 folhas chroma verde
1600×800 3×2 da opção D + contato triplo11, conferidas
uma a uma, **nenhuma descartada**, sem aprovação do Guigo
ainda. Capuz roxo rasgado, rosto vazio, olhos vermelhos,
garras abertas, proporção do Darkness, nada escrito do
que copiou. Folhas geradas da referência aprovada, **não
é desenho à mão literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.410.0/code473: canvas 520, pés na base, cada
  pose substituindo slot blend `s2_b_*` sem `hit=` do clip
  próprio, ticks/hitboxes/dano intactos. Blend Sombra
  **105→81/672**; Sombra **264→288 poses novas**; sombra
  742→766 sprites; zips 87 partes/8.131 (nova parte11
  sombra); fatorPoseSo1220261228 1.1818f; preload só
  sombra; cópia de estilos sem duplicar (poses próprias
  na pasta sombra, estilos copiados leem a pasta do
  copiado).
- 3DS 0.385.0: 24/24 em atlas novo `extra_sombra6`
  (rgba5551, frames 1298–1321, tokens FR_XS6_00..23, dono
  6), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 3027 entradas/37646692 bytes,
  sha256 `2ab3a1802ad6…`. Clips genéricos/vizinhos
  declarados (entrar guarda no DASH_TRAS, sair guarda no
  ESQUIVA, impacto agachado no APANHAR_AGACHADO, subir no
  LEVANTAR; ponta do clip só onde não havia meio livre,
  sem substituir pose extra anterior).
- R36S 2.273.0: 24/24 `POSE_XSO12_*` com PNG próprio em
  sombra (NPOSE 678→702, TEX_MAX 905→929 pior par
  702+227, BASE_B 607→631, pose só-Sombra ch=11), token
  trocado em clip genérico/vizinho declarado (andar/parar
  no FREIO, correr no DASH_FRENTE, apanhar no
  ASSENTA_HIT, bloquear no ASSENTA_BLOCK, impacto no
  VIRAR_AGACHADO), canvas/âncora da pose-base. Extras
  fora dos zips de sprites, igual às levas anteriores.
  Corrigidos no caminho: enum que duplicava
  POSE_XP12_RECUO_VOLTA e perdia
  POSE_XMU12_EMPURRAO_VOLTA, e pino do teste de cache
  (extras a partir de 654).

## Ressalvas
Braços definidos em algumas; voltas leem guarda;
impacto_agachado lê guarda agachada; descer_volta e
subir_prep em agachado profundo; canvas-base baixo no
R36S em bloquear/impacto/descer (pose encaixada no
molde agachado/guarda); ativas em slot sem `hit=` (o
quadro do golpe em si segue o de antes — a pose nova
completa a preparação/volta do movimento, não o
impacto). Blend restante 81/672.

## Testes host (não é aparelho)
Frente (`testar_triplo12_sombra.py`, FALHAS 0, inclui
blend 81 contado), idempotência (remapear/atlas/
empacotar reaplicados sem mudança), 3DS
`check_syntax.sh` OK, R36S `make teste` headless **OK**.
Mobile sem Java/Gradle local, captura Robolectric não
rodada; contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo12-sombra-2026-12-28/`. Host não
é aparelho.

Nada subido, sem CI. Jhonatan fora.
