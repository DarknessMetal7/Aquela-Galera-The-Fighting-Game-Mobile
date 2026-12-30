# Triplo17 Mushi — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `mu17_*` do Mushi, preparação e volta de
ombrada, agarrão, especial, super, MAX, empurrão, recuo,
aéreo, vitória, andar, tonto e esquiva, 4 folhas chroma
magenta 1600×800 3×2 da opção E + contato triplo16,
conferidas uma a uma, **nenhuma descartada**, sem aprovação
do Guigo ainda. Camiseta vermelha lisa, cargo cinza-escuro,
tênis azul, cabelo cacheado escuro, bigode/cavanhaque
pequeno, judô, proporção do Darkness, sem avental/raio azul.
Folhas geradas da referência aprovada, **não é desenho à mão
literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.464.0/code527: canvas 520, pés na base, cada pose
  substituindo slot blend `m2_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (blend do Mushi já baixo; ver
  trocas-clips.json — ombrada/agarrão/especial/super/MAX nos
  vizinhos TONTO/CAIR porque os clips próprios esgotaram),
  ticks/hitboxes/dano intactos.
  Blend Mushi **65→41/912**; Mushi **384→408 poses novas**;
  mushi 894→918 sprites; zips 102 partes/9.427 (nova parte
  sprites-mushi-parte10); fatorPoseMu17 1.1818f; preload só
  mushi; Sombra sem duplicar.
- 3DS 0.439.0: 24/24 em atlas novo `extra_mushi9`
  (rgba5551, frames 2594–2617, tokens FR_XM9_00..23, dono 4),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 4377 entradas/50.997.780 bytes, sha256
  `e086b17aad3d…`. Clips próprios declarados no
  manifesto-3ds.json.
- R36S 2.327.0: 24/24 `POSE_XMU17_*` com PNG próprio em
  mushi (NPOSE 1974→1998, TEX_MAX 2321→2345, BASE_B
  1903→1927, pose só-Mushi ch=4/9), token trocado nos
  clips `_MUSHI`, canvas/âncora da pose-base. Pino espelho
  Mushi 323→347 acompanhado. Corrigido no caminho: enum
  mantinha token final do Piu triplo16 duplicado no lugar do
  POSE_XP17_ESQUIVA_VOLTA; restaurado.

## Ressalvas
Braços definidos em algumas; agarrão_prep com palmas
abertas estendidas; empurrão_prep palmas juntas; recuo_prep
palmas abertas; vitória_prep braço alto e sorriso largo;
tonto mão na testa; esquiva_prep lê agachar/dash; voltas
leem guarda; canvas-base baixo no R36S em agarrão/super
(171×244), esquiva (240×260), recuo_volta (277×300) e
aéreo (207×307); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante 41/912.

## Testes host (não é aparelho)
Frente (`testar_triplo17_mushi.py`, FALHAS 0, inclui blend
41 contado), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK**. Mobile sem
Java/Gradle local, captura Robolectric não rodada;
contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo17-mushi-2026-12-28/`.
Host não é aparelho.

Está em 73%, faltam 27%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Sombra triplo17 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
