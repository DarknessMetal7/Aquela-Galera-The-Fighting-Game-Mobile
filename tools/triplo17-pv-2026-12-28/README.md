# Triplo17 PV — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `pv17_*` do PV Pvoi, preparação e volta
de ombrada, agarrão, especial, super, MAX, empurrão, recuo,
aéreo, vitória, andar, tonto e esquiva, 4 folhas chroma
magenta 1600×800 3×2 da direção aprovada 2026-12-24
+ contato triplo16, conferidas uma a uma, **nenhuma
descartada**, sem aprovação do Guigo ainda. Magro não
musculoso, braços finos, degradê, bigode fino, cavanhaque
curto, tatuagens, corrente dourada, camiseta bege, calça
verde escura, botas pretas. Folhas geradas da direção
aprovada, **não é desenho à mão literal nem igual ao
vídeo**. **Rodada triplo17 fechada nos 11.**

## Aplicação
- Mobile 0.469.0/code532: canvas 520, pés na base, cada pose
  substituindo slot blend `pv2_b_*` sem `hit=`, ticks/hitboxes/
  dano intactos. Blend PV **150→126/942**; PV **384→408
  poses novas**; pv 682→706 sprites; zips 103 partes/9.547
  (sem parte nova); fatorPosePv17 1.1818f na cadeia após J17;
  preload só pv; Sombra sem duplicar. Vizinhos declarados em
  trocas-clips.json (agarrão, voltas de especial/super/recuo
  e empurrão no TONTO; aéreo e tonto no CAIR, porque os
  clips próprios esgotaram).
- 3DS 0.444.0: 24/24 em atlas novo `extra_pv9`
  (rgba5551, frames 2714–2737, tokens FR_XPV9_00..23, dono
  11), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 4502 entradas/52.253.845 bytes,
  sha256 `bef9d780db66…`. Cena de história (ombrada) e
  clips próprios tick (agarrão/recuo_volta no correr,
  especial no apanhar, super no cair, MAX no levantar,
  empurrão no bloquear, recuo no dash trás, aéreo no
  apanhar aéreo, vitória no rolamento, andar, tonto no
  apanhar agachado, esquiva), no manifesto-3ds.json.
- R36S 2.332.0: 24/24 `POSE_XPV17_*` com PNG próprio em
  paulo-vitor-pv (NPOSE 2094→2118, TEX_MAX 2441→2465 pior
  par 2118+347, BASE_B 2023→2047, pose só-PV ch=10),
  token trocado em clip próprio (taunt, vitória, tonto),
  genéricos DARK e vizinhos declarados (ombrada e empurrão
  no CLIP_BLOQUEAR_DARK porque o CD genérico esgotou;
  esquiva no CLIP_BLOQUEAR_BAIXO_DARK porque o assenta
  esquiva esgotou), canvas/âncora da pose-base.

## Blend total da rodada nos 11
Darkness 177/976, Batuta 156/928, Nuscas 201/942, Alex
193/942, Piu 138/942, Mushi 41/912, Sombra 0/672, Rafael
162/942, Gil 138/942, Jão 130/942, PV 126/942. **Total
restante: 1.462 slots derivados** (triplo17 tirou 240;
triplo16 fechou em 1.702; Sombra já estava zerado).
Poses novas: Darkness/Batuta 456 cada; outros 9, 408 cada.

## Ressalvas
Braços definidos em algumas; agarrão/empurrão palmas
abertas; recuo_prep lê avanço; vitória sorriso; tonto mão
na testa; esquiva_prep lê agachar; voltas leem guarda;
canvas-base baixo no R36S em ombrada/empurrão (171×244) e
esquiva (170×204); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante 126/942.

## Testes host (não é aparelho)
Frente (`testar_triplo17_pv.py`, FALHAS 0, inclui blend
126 contado), idempotência (aplicar/remapear/empacotar/
atlas reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK**. Mobile sem Java/Gradle
local, captura Robolectric não rodada; contato das
aplicadas (não é captura do jogo) em
`capturas-reais/triplo17-pv-2026-12-28/`. Host não é
aparelho.

Está em 73%, faltam 27% (recálculo é da conversa
principal). Nada subido, sem CI. Jhonatan fora.

## Próximo
Próximas levas um por vez; vereditos dele, voz gravada,
foto do Jhonatan, aparelho real e zerar conferindo; subida
em bloco só quando ele mandar.
