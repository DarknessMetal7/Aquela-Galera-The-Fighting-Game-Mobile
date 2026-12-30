# Triplo13 Alex — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `a13_*` do Alex, preparação e volta da
movimentação (andar, correr/freada, pular/pouso, agachar,
defender, dash frente/trás, apanhar, cair, levantar, esquiva,
taunt, vitória, entrada, guarda), 4 folhas chroma magenta
1600×800 3×2 da opção D + folha triplo12, conferidas uma a
uma, **nenhuma descartada**, sem aprovação do Guigo ainda.
Careca, bandana azul royal, camiseta preta, cargo azul royal,
munhequeiras pretas, não musculoso, proporção do Darkness,
sem paletó/chapéu/jaqueta/gravata/chama. Folhas geradas da
referência aprovada, **não é desenho à mão literal nem igual
ao vídeo**.

## Aplicação
- Mobile 0.418.0/code481: canvas 520, pés na base, cada pose
  substituindo slot blend `a_b_*` sem `hit=` do clip de
  movimentação, ticks/hitboxes/dano intactos. Blend Alex
  **313→289/942**; Alex **288→312 poses novas**; alex
  804→828 sprites; zips 88 partes/8.323; fatorPoseA13
  1.1818f; preload só alex; Sombra sem duplicar.
  `correr_volta` em clip vizinho declarado (FREDA sem slot
  blend; foi pra CORRIDA_INICIO).
- 3DS 0.393.0: 24/24 em atlas novo `extra_alex6`
  (rgba5551, frames 1490–1513, tokens FR_XA6_00..23, dono 5),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 3227 entradas/39.481.369 bytes, sha256
  `3be0ecd0f984…`. Clips próprios de movimentação do Alex
  declarados no manifesto-3ds.json.
- R36S 2.281.0: 24/24 `POSE_XA13_*` com PNG próprio em
  alex (NPOSE 870→894, TEX_MAX 1121→1145, BASE_B
  799→823, pose só-Alex ch=5/9), token trocado nos clips
  `_ALEX` de movimentação, canvas/âncora da pose-base.
  `a13_dash_frente_prep` no quadro 5 do DASH_FRENTE
  (quadro 4 pinado DASH2_C no teste quadros Alex).
  Extras fora dos zips de sprites, igual às levas anteriores.

## Ressalvas
Braços definidos em algumas; sorriso largo; `correr_volta`
lê dash, sem freada/poeira; voltas leem guarda; canvas-base
baixo no R36S em agachar/defender/cair/levantar (pose
encaixada no molde agachado/guarda/chão); ativas em slot sem
`hit=` (completam preparação/volta, não o impacto). Blend
restante 289/942.

## Testes host (não é aparelho)
Frente (`testar_triplo13.py`, FALHAS 0, inclui blend 289
contado), idempotência (remapear/atlas/empacotar reaplicados
sem mudança), 3DS `check_syntax.sh` OK, R36S `make teste`
headless **OK** (corrigido no caminho: dash_frente em quadro
pinado, movido pro quadro 5). Mobile sem Java/Gradle local,
captura Robolectric não rodada; contato das aplicadas (não é
captura do jogo) em
`capturas-reais/triplo13-alex-2026-12-28/`.
Host não é aparelho.

Está em 69%, faltam 31%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Piu triplo13 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
