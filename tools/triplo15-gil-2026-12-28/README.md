# Triplo15 Gil — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `gl15_*` do Gil Kurtinho, preparação e volta
de reação/movimentação (tonto, esquiva, cair, vitória,
rolamento, levantar, MAX, andar, apanhar aéreo, recuperação
aérea, derrota, bloquear), 4 folhas chroma magenta 1600×800
3×2 da direção aprovada 2026-12-24 + contato triplo14,
conferidas uma a uma, **nenhuma descartada**, sem aprovação
do Guigo ainda. Cabelão castanho ondulado até os ombros,
bigode/cavanhaque/barba curta, tatuagens, camiseta
cinza-escuro, corrente prateada, cargo preta, magro,
proporção do Darkness. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao
vídeo**.

## Aplicação
- Mobile 0.445.0/code508: canvas 520, pés na base, cada pose
  substituindo slot blend `g2_b_*` sem `hit=` do clip
  próprio, ticks/hitboxes/dano intactos. Blend Gil
  **210→186/942**; Gil **336→360 poses novas**; gil
  634→658 sprites; zips 97 partes/8.971 (nova parte6 do
  Gil); fatorPoseGl1520261228 1.1818f na cadeia após Rf15;
  preload só gil; Sombra sem duplicar.
- 3DS 0.420.0: 24/24 em atlas novo `extra_gil7` (rgba5551,
  frames 2138–2161, tokens FR_XG7_00..23, dono 10), só no
  par solo/seleção, fallback equivalente, sem apagar nada;
  gfx.zip 3902 entradas/46.288.155 bytes, sha256
  `02f9ca241f60…`. Clips próprios/vizinhos declarados no
  manifesto-3ds.json (tonto no apanhar do Gil, vitória/MAX
  na cena de história do Gil, rec aérea no apanhar aéreo
  do Gil — CLIP_REC_AEREA_Q esgotado). Defeito irmão
  corrigido: a cadeia de offset de frames da leva triplo15
  do Rafael tinha derrubado o trecho do Sombra
  (`frame<2114?frame-2090`), restaurado.
- R36S 2.308.0: 24/24 `POSE_XGL15_*` com PNG próprio em
  gil-marvila (NPOSE 1518→1542, TEX_MAX 1817→1841 pior par
  1542+299, BASE_B 1447→1471, pose só-Gil ch=9), token
  trocado em clip próprio/genérico/vizinho declarado
  (tonto/vitória próprios; rolamento no CLIP_ROLAMENTO
  genérico e max_volta/andar_prep no CLIP_DERROTA_DARK
  porque ROLAMENTO_DARK/MAX_DARK esgotaram e ANDAR_DARK
  quebrava o ciclo de andar/clips do Darkness no teste),
  canvas/âncora da pose-base. Pinos acompanhados: ultima
  1517→1541; tBloq mantido em 16 (base repetida).

## Ressalvas
Braços definidos em algumas; tonto com mãos na cabeça e
estrelas; MAX com aura roxa grande; cair/derrota
horizontais; bloquear_prep punhos no rosto; voltas leem
guarda; canvas-base baixo no R36S em esquiva_prep
(181×171), levantar/MAX (170×204), derrota_volta
(281×78) e bloquear_volta (171×244); ativas em slot sem
`hit=` (completam preparação/volta, não o impacto).
Blend restante 186/942.

## Testes host (não é aparelho)
Frente (`testar_triplo15_gil.py`, FALHAS 0, inclui blend
186 contado e a correção da cadeia do Sombra),
idempotência (remapear/empacotar/atlas reaplicados sem
mudança), 3DS `check_syntax.sh` OK, R36S `make teste`
headless **OK**. Mobile sem Java/Gradle local, captura
Robolectric não rodada; contato das aplicadas (não é
captura do jogo) em
`capturas-reais/triplo15-gil-2026-12-28/`. Host não é
aparelho.

Está em 71%, faltam 29%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Jão/PV triplo15 no mesmo método, um por vez; vereditos
dele, voz gravada, foto do Jhonatan, aparelho real e
zerar conferindo; subida em bloco só quando ele mandar.
