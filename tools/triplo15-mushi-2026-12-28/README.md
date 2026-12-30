# Triplo15 Mushi — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `mu15_*` do Mushi, preparação e volta de
reação/movimentação (tonto, esquiva, cair, vitória, rolamento,
levantar, MAX, andar, apanhar aéreo, recuperação aérea,
derrota, bloquear), 4 folhas chroma magenta 1600×800 3×2 da
opção E + contato triplo14, conferidas uma a uma, **nenhuma
descartada**, sem aprovação do Guigo ainda. Camiseta vermelha
lisa, cargo cinza-escuro, tênis azul, cabelo cacheado escuro,
bigode/cavanhaque pequeno, judô, proporção do Darkness, sem
avental/raio azul. Folhas geradas da referência aprovada,
**não é desenho à mão literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.442.0/code505: canvas 520, pés na base, cada pose
  substituindo slot blend `m2_b_*` sem `hit=` (vizinhos
  declarados em trocas-clips.json: max_volta no IDLE,
  bloquear no BLOQUEAR_AGACHADO), ticks/hitboxes/dano
  intactos. Blend Mushi **113→89/912**; Mushi **336→360 poses
  novas**; mushi 846→870 sprites; zips 94 partes/8.899 (sem
  parte nova); fatorPoseMu15 1.1818f; preload só mushi;
  Sombra sem duplicar.
- 3DS 0.417.0: 24/24 em atlas novo `extra_mushi7`
  (rgba5551, frames 2066–2089, tokens FR_XM7_00..23, dono 4),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 3827 entradas/45.457.133 bytes, sha256
  `d2f09f041cb8…`. Clips próprios de reação declarados no
  manifesto-3ds.json.
- R36S 2.305.0: 24/24 `POSE_XMU15_*` com PNG próprio em
  mushi (NPOSE 1446→1470, TEX_MAX 1745→1769, BASE_B
  1375→1399, pose só-Mushi ch=4/9), token trocado nos
  clips `_MUSHI` de reação, canvas/âncora da pose-base.
  Pino espelho Mushi 275→299 acompanhado.

## Ressalvas
Braços definidos em algumas; vitória_prep lê guarda
sorrindo; MAX com chamas nos pés; cair/derrota horizontais;
bloquear_prep com antebraços altos; voltas leem guarda;
canvas-base baixo no R36S em cair/derrota_volta (281×78),
levantar (181×171), esquiva/rolamento (240×260) e bloquear
(171×244); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante 89/912.

## Testes host (não é aparelho)
Frente (`testar_triplo15_mushi.py`, FALHAS 0, inclui blend
89 contado), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK**. Mobile sem
Java/Gradle local, captura Robolectric não rodada;
contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo15-mushi-2026-12-28/`.
Host não é aparelho.

Está em 71%, faltam 29%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Sombra triplo15 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
