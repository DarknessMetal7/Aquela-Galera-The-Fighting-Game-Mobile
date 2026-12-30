# Triplo16 Sombra — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `so16_*` do Sombra, preparação e volta de
entrada, taunt, idle, correr, pular, agachar, dash
frente/trás, virar, pouso, freada e guarda baixa, 4 folhas
chroma verde 1600×800 3×2 da opção D + contato triplo15,
conferidas uma a uma, **nenhuma descartada**, sem aprovação
do Guigo ainda. Capuz roxo rasgado, rosto vazio, olhos
vermelhos, garras abertas, proporção do Darkness, nada
escrito do que copiou. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.454.0/code517: canvas 520, pés na base. O blend
  do Sombra só tinha 9 slots restantes: 9 poses substituem
  esses últimos slots blend `s2_b_*` sem `hit=` em vizinhos
  declarados (cair, subir/descer defesa, virar/sair/entrar
  guarda agachado, pouso agachado) e as outras 15
  substituem referência repetida `s2_*` sem `hit=` nos
  clips próprios, sem apagar pose nenhuma (ver
  trocas-clips.json), ticks/hitboxes/dano intactos.
  Blend Sombra **9→0/672**; Sombra **360→384 poses
  novas**; sombra 838→862 sprites; zips 99 partes/9.187
  (sem parte nova); fatorPoseSo16 1.1818f; preload só
  sombra; cópia de estilos sem duplicar.
- 3DS 0.429.0: 24/24 em atlas novo `extra_sombra10`
  (rgba5551, frames 2354–2377, tokens FR_XS10_00..23,
  dono 6), só no par solo/seleção, fallback equivalente,
  sem apagar nada; gfx.zip 4127 entradas/48.576.088
  bytes, sha256 `9bcb2c4b0e94…`. Clips genéricos DARK
  declarados no manifesto-3ds.json (genéricos esgotados;
  pouso_volta no rec aérea).
- R36S 2.317.0: 24/24 `POSE_XSO16_*` com PNG próprio em
  sombra (NPOSE 1734→1758, TEX_MAX 2057→2081, BASE_B
  1663→1687, pose só-Sombra ch=11), token trocado em
  clip DARK declarado (dash trás no assenta dashback,
  esgotado), canvas/âncora da pose-base.

## Ressalvas
Braços definidos em algumas; entrada_prep com fumaça
roxa grande; idle prep/volta parecidas; correr com mãos
semicerradas; dash_tras_prep lê avanço; virar_prep com
manto grande; freada_volta e bloquear_agachado_volta
leem guarda em pé; voltas leem guarda; canvas-base baixo
no R36S em agachar_volta/pouso_prep/bloquear_agachado
(170×204); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante 0/672.

## Testes host (não é aparelho)
Frente (`testar_triplo16_sombra.py`, FALHAS 0, inclui
blend 0 contado), idempotência (remapear/empacotar/
atlas reaplicados sem mudança), 3DS `check_syntax.sh`
OK, R36S `make teste` headless **OK**. Mobile sem
Java/Gradle local, captura Robolectric não rodada;
contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo16-sombra-2026-12-28/`.
Host não é aparelho.

Está em 72%, faltam 28%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Rafael/Gil/Jão/PV triplo16 no mesmo método, um por vez;
vereditos dele, voz gravada, foto do Jhonatan, aparelho
real e zerar conferindo; subida em bloco só quando ele
mandar.
