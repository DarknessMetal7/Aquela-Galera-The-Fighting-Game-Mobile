# Triplo13 Sombra — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `so13_*` do Sombra, preparação e volta da
movimentação (andar, correr, pular/pouso, agachar,
defender, dash frente/trás, apanhar, cair, levantar,
esquiva, taunt, vitória, entrada, guarda), 4 folhas
chroma verde 1600×800 3×2 da opção D + contato
triplo12, conferidas uma a uma, **nenhuma descartada**,
sem aprovação do Guigo ainda. Capuz roxo rasgado,
rosto vazio, olhos vermelhos, garras abertas,
proporção do Darkness, nada escrito do que copiou.
Folhas geradas da referência aprovada, **não é desenho
à mão literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.421.0/code484: canvas 520, pés na base, cada
  pose substituindo slot blend `s2_b_*` sem `hit=` do
  clip de movimentação (vizinhos declarados onde o clip
  não tinha blend livre: pouso, agachar_volta,
  defender_volta, dash frente/trás, apanhar_volta,
  guarda), ticks/hitboxes/dano intactos. Blend Sombra
  **81→57/672**; Sombra **288→312 poses novas**; sombra
  766→790 sprites; zips 89 partes/8.395 (sem parte
  nova); fatorPoseSo13 1.1818f; preload só sombra;
  cópia de estilos sem duplicar.
- 3DS 0.396.0: 24/24 em atlas novo `extra_sombra7`
  (rgba5551, frames 1562–1585, tokens FR_XS7_00..23,
  dono 6), só no par solo/seleção, fallback equivalente,
  sem apagar nada; gfx.zip 3302 entradas/40.214.958
  bytes, sha256 `7c281689290c…`. Clips
  genéricos/vizinhos declarados no manifesto-3ds.json
  (genéricos esgotados em andar/pular/agachar/defender/
  dash/levantar: vizinhos entrada/esquiva/idle/taunt/
  dash_tras/cair declarados).
- R36S 2.284.0: 24/24 `POSE_XSO13_*` com PNG próprio em
  sombra (NPOSE 942→966, TEX_MAX 1193→1217, BASE_B
  871→895, pose só-Sombra ch=11), token trocado em clip
  genérico/vizinho declarado, canvas/âncora da
  pose-base. Extras fora dos zips de sprites, igual às
  levas anteriores. Corrigidos no caminho: enum que
  perdia POSE_XMU13_GUARDA_PREP (âncora) e pino tHit
  15→16 no teste de animação.

## Ressalvas
Braços definidos em algumas; defender_prep com braços
altos; dash_tras lê corrida; esquiva_prep agachado sem
rolamento; voltas leem guarda; canvas-base baixo no
R36S em agachar/defender/cair/levantar (pose encaixada
no molde); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante 57/672.

## Testes host (não é aparelho)
Frente (`testar_triplo13_sombra.py`, FALHAS 0, inclui
blend 57 contado), idempotência (remapear/atlas/
empacotar reaplicados sem mudança), 3DS
`check_syntax.sh` OK, R36S `make teste` headless
**OK**. Mobile sem Java/Gradle local, captura
Robolectric não rodada; contato das aplicadas (não é
captura do jogo) em
`capturas-reais/triplo13-sombra-2026-12-28/`.
Host não é aparelho.

Está em 69%, faltam 31%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Rafael/Gil/Jão/PV triplo13 no mesmo método, um por vez;
vereditos dele, voz gravada, foto do Jhonatan, aparelho
real e zerar conferindo; subida em bloco só quando ele
mandar.
