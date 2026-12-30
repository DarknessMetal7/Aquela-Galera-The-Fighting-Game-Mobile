# Triplo16 Alex — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `a16_*` do Alex, preparação e volta de
entrada, taunt, idle, correr, pular, agachar, dash frente/trás,
virar, pouso, freada e guarda baixa, 4 folhas chroma magenta
1600×800 3×2 da opção D + contato triplo15, conferidas uma a
uma, **nenhuma descartada**, sem aprovação do Guigo ainda.
Careca, bandana azul royal, camiseta preta, cargo azul royal,
munhequeiras pretas, não musculoso. Folhas geradas da
referência aprovada, **não é desenho à mão literal nem igual
ao vídeo**.

## Aplicação
- Mobile 0.451.0/code514: canvas 520, pés na base, cada pose
  substituindo slot blend `a_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (dash frente/freada no CORRER; ver
  trocas-clips.json), ticks/hitboxes/dano intactos. Blend
  Alex **241→217/942**; Alex **360→384 poses novas**; alex
  876→900 sprites; zips 99 partes/9.115 (sem parte nova);
  fatorPoseA16 1.1818f; preload só alex; Sombra sem duplicar.
- 3DS 0.426.0: 24/24 em atlas novo `extra_alex9`
  (rgba5551, frames 2282–2305, tokens FR_XA9_00..23, dono 5),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 4052 entradas/47.761.964 bytes, sha256
  `acb321aaa83f…`. Clips próprios declarados no
  manifesto-3ds.json.
- R36S 2.314.0: 24/24 `POSE_XA16_*` com PNG próprio em
  alex (NPOSE 1662→1686, TEX_MAX 1985→2009, BASE_B
  1591→1615, pose só-Alex ch=5/9, espelho Alex 299→323),
  token trocado nos clips `_ALEX` próprios, canvas/âncora
  da pose-base. Pinos acompanhados: conta/ultima, cache em
  1542 (teto 2009) e espelho Alex 323.

## Ressalvas
Braços definidos em algumas; sorriso largo; taunt_prep
palma aberta; idle prep/volta parecidas; dash_tras_prep lê
queda para trás; virar_prep de costas; freada_prep com
rastro azul; voltas leem guarda; canvas-base baixo no R36S
em agachar/guarda baixa (170×204) e dash trás/freada_prep
(269×300); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto).
Blend restante Alex 217/942; total dos 11: 1.855.

## Testes host (não é aparelho)
Frente (`testar_triplo16.py`, FALHAS 0, inclui blend 217 e
total 1.855 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK**. Mobile sem Java/Gradle local,
captura Robolectric não rodada; contato das aplicadas (não é
captura do jogo) em `capturas-reais/triplo16-alex-2026-12-28/`.
Host não é aparelho.

Está em 72%, faltam 28%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Piu triplo16 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
