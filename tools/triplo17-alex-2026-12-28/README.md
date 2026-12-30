# Triplo17 Alex — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `a17_*` do Alex, preparação e volta de
avanço, agarrão, especial, super, MAX, empurrão, recuo,
aéreo, vitória, andar, tonto e esquiva, 4 folhas chroma
magenta 1600×800 3×2 da opção D + contato triplo16,
conferidas uma a uma, **nenhuma descartada**, sem aprovação
do Guigo ainda. Careca, bandana azul royal, camiseta preta,
cargo azul royal, munhequeiras pretas, não musculoso.
Folhas geradas da referência aprovada, **não é desenho à
mão literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.462.0/code525: canvas 520, pés na base, cada pose
  substituindo slot blend `a_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (avanço no AVANCO_BAIXO porque o
  AVANCO_RAPIDO sem blend livre; agarrão/empurrão no AGACHAR
  porque EMPURRAO_CD sem blend livre; ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend Alex **217→193/942**;
  Alex **384→408 poses novas**; alex 900→924 sprites;
  zips 101 partes/9.379 (nova parte sprites-alex-parte11);
  fatorPoseA17 1.1818f; preload só alex; Sombra sem duplicar.
- 3DS 0.437.0: 24/24 em atlas novo `extra_alex10`
  (rgba5551, frames 2546–2569, tokens FR_XA10_00..23, dono 5),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 4327 entradas/50.544.394 bytes, sha256
  `7be806eba2b1…`. Clips próprios/vizinhos declarados no
  manifesto-3ds.json (avanço no COSTAS porque o AVANCO
  esgotou slot livre; agarrão no AGACHAR, empurrão no SOCO).
- R36S 2.325.0: 24/24 `POSE_XA17_*` com PNG próprio em
  alex (NPOSE 1926→1950, TEX_MAX 2273→2297, BASE_B
  1855→1879, pose só-Alex ch=5/9, espelho Alex 323→347),
  token trocado nos clips `_ALEX` próprios/vizinhos
  declarados (avanço no DASH_FRENTE, agarrão/empurrão no CD,
  andar no IDLE, aéreo no CAIR_AR), canvas/âncora da
  pose-base. Pino do loop de cache acompanhado: início
  1758→1782 (teto 2297).

## Ressalvas
Braços definidos em algumas; sorriso largo; agarrão/
empurrão palmas abertas; especial com pós-imagens azuis
grandes (pose menor no canvas); super/MAX aura azul grande;
recuo_prep lê pulo; tonto com estrelas e mão na testa;
andar prep/volta parecidas; voltas leem guarda; canvas-base
baixo no R36S em recuo/aéreo (355×360, 277×300, 320×300) e
esquiva (240×260); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante Alex
193/942; total dos 11: 1.606.

## Testes host (não é aparelho)
Frente (`testar_triplo17.py`, FALHAS 0, inclui blend 193 e
total 1.606 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK**. Mobile sem Java/Gradle local,
captura Robolectric não rodada; contato das aplicadas (não é
captura do jogo) em `capturas-reais/triplo17-alex-2026-12-28/`.
Host não é aparelho.

Está em 73%, faltam 27%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Piu triplo17 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
