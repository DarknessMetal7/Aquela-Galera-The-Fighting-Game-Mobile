# Triplo15 Rafael — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `rf15_*` do Rafael Magrão, preparação e volta
de reação/movimentação (tonto, esquiva, cair, vitória,
rolamento, levantar, MAX, andar, apanhar aéreo, recuperação
aérea, derrota, bloquear), 4 folhas chroma magenta 1600×800
3×2 da direção aprovada 2026-12-24 + contato triplo14,
conferidas uma a uma, **nenhuma descartada**, sem aprovação
do Guigo ainda. Magrão, braços finos, topo descolorido,
bigode fino + faixa no queixo, piercing, faixa vermelha na
cintura, cambaleando estilo Chin, proporção do Darkness.
Folhas geradas da referência aprovada, **não é desenho à mão
literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.444.0/code507: canvas 520, pés na base, cada pose
  substituindo slot blend `r2_b_*` sem `hit=`, ticks/hitboxes/
  dano intactos. Blend Rafael **234→210/942**; Rafael
  **336→360 poses novas**; rafael 634→658 sprites; zips 96
  partes/8.947 (nova parte6 do Rafael); fatorPoseRf15
  1.1818f; preload só rafael; Sombra sem duplicar. Vizinhos
  declarados em trocas-clips.json (tonto/vitória/max/andar/
  bloquear/esquiva_volta/derrota_volta esgotados: derrota/
  levantar/rolamento/rec aérea/sair guarda/pouso andar/
  descer-subir defesa/cair).
- 3DS 0.419.0: 24/24 em atlas novo `extra_rafael7`
  (rgba5551, frames 2114–2137, tokens FR_XR7_00..23, dono
  9), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 3877 entradas/46.058.715 bytes,
  sha256 `cd09c4bf5512…`. Clips próprios/vizinhos declarados
  no manifesto-3ds.json (tonto no apanhar do Rafael,
  vitória/MAX na cena de história do Rafael — genéricos
  esgotados; rec aérea no genérico).
- R36S 2.307.0: 24/24 `POSE_XRF15_*` com PNG próprio em
  rafael-nazario (NPOSE 1494→1518, TEX_MAX 1793→1817 pior
  par 1518+299, BASE_B 1423→1447, pose só-Rafael ch=8/9),
  token trocado em clip próprio/genérico/vizinho declarado
  (tonto/vitória próprios; esquiva no rolamento e rec aérea
  no apanhar aéreo genéricos esgotados), canvas/âncora da
  pose-base. Pinos acompanhados: tBloq 15→16 e ultima
  1493→1517 nos testes headless.

## Ressalvas
Braços definidos em algumas; MAX com aura azul/roxa grande
nos pés; cair/derrota horizontais; rolamento_prep
engatinhando sem bola; bloquear_prep antebraços altos
cruzados; voltas leem guarda/cambaleio; canvas-base baixo
no R36S em levantar_prep (181×171), MAX (170×204/200×440),
derrota (281×78) e bloquear (171×244); ativas em slot sem
`hit=` (completam preparação/volta, não o impacto).
Blend restante 210/942.

## Testes host (não é aparelho)
Frente (`testar_triplo15_rafael.py`, FALHAS 0, inclui blend
210 contado), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK** (pinos tBloq/ultima
acompanhados). Mobile sem Java/Gradle local, captura
Robolectric não rodada; contato das aplicadas (não é
captura do jogo) em
`capturas-reais/triplo15-rafael-2026-12-28/`. Host não é
aparelho.

Está em 71%, faltam 29%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Gil/Jão/PV triplo15 no mesmo método, um por vez;
vereditos dele, voz gravada, foto do Jhonatan, aparelho
real e zerar conferindo; subida em bloco só quando ele
mandar.
