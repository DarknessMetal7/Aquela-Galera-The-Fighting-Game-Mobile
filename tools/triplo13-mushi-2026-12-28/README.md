# Triplo13 Mushi — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `mu13_*` do Mushi, preparação e volta da
movimentação (andar, correr/freada, pular/pouso, agachar,
defender, dash frente/trás, apanhar, cair, levantar, esquiva,
taunt, vitória, entrada, guarda), 4 folhas chroma magenta
1600×800 3×2 da opção E, conferidas uma a uma, **nenhuma
descartada**, sem aprovação do Guigo ainda. Camiseta
vermelha lisa, cargo cinza-escuro, tênis azul, cabelo
cacheado escuro, bigode/cavanhaque pequeno, judô, proporção
do Darkness, sem avental/raio azul. Folhas geradas da
referência aprovada, **não é desenho à mão literal nem
igual ao vídeo**.

## Aplicação
- Mobile 0.420.0/code483: canvas 520, pés na base, cada
  pose substituindo slot blend `m2_b_*` sem `hit=` do clip
  de movimentação (vizinhos declarados onde o clip não
  tinha blend livre: andar/correr/pular/defender/apanhar),
  ticks/hitboxes/dano intactos. Blend Mushi
  **161→137/912**; Mushi **288→312 poses novas**; mushi
  798→822 sprites; zips 89 partes/8.371 (nova
  sprites-mushi-parte9); fatorPoseMu13 1.1818f; preload só
  mushi; Sombra sem duplicar.
- 3DS 0.395.0: 24/24 em atlas novo `extra_mushi5`
  (rgba5551, frames 1538–1561, tokens FR_XM5_00..23,
  dono 4), só no par solo/seleção, fallback equivalente,
  sem apagar nada; gfx.zip 3277 entradas/39.959.028
  bytes, sha256 `b04ef4e1571b…`. Clips próprios de
  movimentação do Mushi declarados no manifesto-3ds.json.
- R36S 2.283.0: 24/24 `POSE_XMU13_*` com PNG próprio em
  mushi (NPOSE 918→942, TEX_MAX 1169→1193, BASE_B
  847→871, pose só-Mushi ch=4/9), token trocado nos clips
  `_MUSHI` de movimentação, canvas/âncora da pose-base.
  Extras fora dos zips de sprites, igual às levas
  anteriores. Corrigido no caminho: pino conta Mushi
  227→251 no teste dash/virar.

## Ressalvas
Braços definidos em algumas; taunt com palma aberta;
vitória com sorriso largo; dash_tras lê guarda; voltas
leem guarda; canvas-base baixo no R36S em
agachar/defender/cair/levantar (pose encaixada no molde);
ativas em slot sem `hit=` (completam preparação/volta,
não o impacto). Blend restante 137/912.

## Testes host (não é aparelho)
Frente (`testar_triplo13_mushi.py`, FALHAS 0, inclui blend
137 contado), idempotência (remapear/atlas/empacotar
reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK**. Mobile sem
Java/Gradle local, captura Robolectric não rodada;
contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo13-mushi-2026-12-28/`.
Host não é aparelho.

Está em 69%, faltam 31%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Sombra triplo13 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subida em bloco só quando ele mandar.
