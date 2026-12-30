# Triplo19 Alex — 2026-12-28 (local, sem subir ainda, não pronto)

24 poses novas `a19_*` do Alex, preparação e volta de
tonto, impacto de guarda, impacto de guarda agachado, cair,
sumiço, vitória, recuo, apanhar aéreo, andar para trás, pouso
para andar, rolamento e esquiva, 4 folhas chroma magenta
1600×800 3×2 da opção D + contato triplo18, conferidas uma a
uma, **nenhuma descartada**, sem aprovação do Guigo ainda.
Careca, bandana azul royal, camiseta preta, cargo azul royal,
munhequeiras pretas, não musculoso. Folhas geradas da
referência aprovada, **não é desenho à mão literal nem igual
ao vídeo**. Subida em bloco só depois de fechar tudo
(autorizado 2026-12-28 20:13).

## Aplicação
- Mobile 0.484.0/code547: canvas 520, pés na base, cada pose
  substituindo slot blend `a_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (sumico_volta no CLIP_TAUNT_ALEX e
  recuo no CLIP_ANDAR_TRAS_ALEX, clips próprios sem slot
  blend; ver trocas-clips.json), ticks/hitboxes/dano intactos.
  Blend Alex **169→145/942**; Alex **432→456 poses
  novas**; alex 948→972 sprites; zips 108 partes/9.907
  (sem parte nova); fatorPoseA19 1.1818f; preload só
  alex; Sombra sem duplicar.
- 3DS 0.459.0: 24/24 em atlas novo `extra_alex12`
  (rgba5551, frames 3074–3097, tokens FR_XA12_00..23, dono 5),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 4877 entradas/55.875.199 bytes, sha256
  `7bbf5a3efe71…`. Clips próprios declarados no manifesto.
- R36S 2.347.0: 24/24 `POSE_XA19_*` com PNG próprio em
  alex (NPOSE 2454→2478, TEX_MAX 2849→2873, BASE_B
  2383→2407, pose só-Alex ch=5/9, espelho Alex
  371→395), token trocado nos clips próprios/vizinhos
  declarados (impacto guarda e pouso_andar no
  GUARDA_SEG_PE, impacto agachado no GUARDA_SEG_BAIXA, cair
  no CAIR_CHAO, sumiço no COSTAS, recuo no DASH_TRAS,
  andar_tras no ENTRADA, rolamento no AGACHADO, esquiva no
  VIRAR_AGACHADO), canvas/âncora da pose-base.

## Ressalvas
Braços definidos em algumas; sorriso largo; tonto prep
estrela de impacto; cair volta engatinhando; voltas leem
guarda; rolamento prep cabeça baixa sem bola; canvas-base
baixo no R36S em impacto agachado volta/rolamento
prep/esquiva (170×204), pouso_andar (171×244) e cair_prep
achatado (281×78); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante Alex
145/942; total dos 11: 1.126.

## Testes host (não é aparelho)
Frente (`testar_triplo19.py`, FALHAS 0, inclui blend 145 e
total 1.126 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK**. Mobile sem Java/Gradle
local, captura Robolectric não rodada; contato das aplicadas
(não é captura do jogo) em
`capturas-reais/triplo19-alex-2026-12-28/`.
Host não é aparelho.

Está em 75%, faltam 25%. Nada subido ainda, sem CI.
Jhonatan fora.

## Próximo
Piu triplo19 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
