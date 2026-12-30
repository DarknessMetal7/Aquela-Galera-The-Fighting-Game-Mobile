# Triplo14 Mushi — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `mu14_*` do Mushi, preparação e volta dos
golpes (soco, soco baixo, chute, rasteira, agarrão,
ombrada, especial, super, MAX, empurrão CD, aéreo, recuo),
4 folhas chroma magenta 1600×800 3×2 da opção E,
conferidas uma a uma, **nenhuma descartada**, sem aprovação
do Guigo ainda. Camiseta vermelha lisa, cargo cinza-escuro,
tênis azul, cabelo cacheado escuro, bigode/cavanhaque
pequeno, judô, proporção do Darkness, sem avental/raio
azul. Folhas geradas da referência aprovada, **não é
desenho à mão literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.431.0/code494: canvas 520, pés na base, cada
  pose substituindo slot blend `m2_b_*` sem `hit=` (clips
  próprios sem blend livre usaram vizinhos declarados em
  trocas-clips.json: soco/soco baixo/agarrão/ombrada/
  especial/super/empurrão/recuo volta), ticks/hitboxes/
  dano intactos. Blend Mushi **137→113/912**; Mushi
  **312→336 poses novas**; mushi 822→846 sprites; zips
  92 partes/8.635; fatorPoseMu14 1.1818f; preload só
  mushi (triplo13 também entrou no ramo mushi, estava no
  do Piu); Sombra sem duplicar.
- 3DS 0.406.0: 24/24 em atlas novo `extra_mushi6`
  (rgba5551, frames 1802–1825, tokens FR_XM6_00..23,
  dono 4), só no par solo/seleção, fallback equivalente,
  sem apagar nada; gfx.zip 3552 entradas/42.604.615
  bytes, sha256 `b2b2eb697c6a…`.
- R36S 2.294.0: 24/24 `POSE_XMU14_*` com PNG próprio em
  mushi (NPOSE 1182→1206, TEX_MAX 1457→1481, BASE_B
  1111→1135, pose só-Mushi ch=4/9), token trocado nos
  clips `_MUSHI` de golpe, canvas/âncora da pose-base.
  Corrigidos no caminho: enum com token final do Piu
  duplicado do Alex, NPOSE/versão e pino conta Mushi
  251→275 no teste dash/virar.

## Ressalvas
Braços definidos em algumas; empurrão com palmas abertas
e volta lendo empurrão ativo; voltas leem guarda; aura de
fogo nos pés no MAX prep; canvas-base baixo no R36S em
soco baixo/especial/super volta (pose encaixada no molde);
ativas em slot sem `hit=` (completam preparação/volta,
não o impacto). Blend restante 113/912.

## Testes host (não é aparelho)
Frente (`testar_triplo14_mushi.py`, FALHAS 0, inclui blend
113 contado), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK**. Mobile sem
Java/Gradle local, captura Robolectric não rodada;
contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo14-mushi-2026-12-28/`.
Host não é aparelho.

Está em 70%, faltam 30%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Sombra triplo14 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
