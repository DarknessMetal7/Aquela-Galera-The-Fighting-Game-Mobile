# Triplo30 PV — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `pv30_*` do PV Pvoi: prep/volta de
entrada, idle, andar, correr, pular, dash_frente, dash_tras,
esquiva, rolamento, agachar, apanhar e cair, 4 folhas chroma
magenta 1600×800 3×2 da direção aprovada 2026-12-24 + contato
triplo29, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Magro não musculoso, braços finos,
degradê, bigode fino, cavanhaque curto, tatuagens, corrente
dourada, camiseta bege, calça verde escura, botas pretas.
Folhas geradas da referência aprovada, **não é desenho à mão
literal nem igual ao vídeo**. Subida em bloco só depois de
fechar tudo (autorizado 2026-12-28 20:13); nada subido, sem CI.
**Rodada triplo30 fechada nos 11.**

## Aplicação
- Mobile 0.604.0/code667: canvas 520, pés na base, 24 poses
  substituindo **referência repetida sem `hit=`** (esquiva,
  rolamento, agachar, apanhar e cair nos clips próprios;
  entrada/idle/andar/correr_prep no vizinho vitória e
  correr_volta/pular/dash_frente/dash_tras no vizinho derrota
  — declarados em trocas-clips.json), ticks/hitboxes/dano
  intactos. Derivados zerados; **total dos 11: 0**; PV
  **672→696 poses novas** (Darkness/Batuta 744,
  Nuscas/Alex/Piu/Mushi/Rafael 720, Sombra/Gil/Jão/PV 696);
  pv 970→994 sprites; zips 137 partes/12.787 (nova parte9);
  fatorPosePV30 1.1818f; preload só pv; Sombra sem duplicar.
- 3DS 0.579.0: 24/24 em atlas novo `extra_pv21` (rgba5551,
  frames 5954–5977, tokens FR_XPV21_00..23, dono 11), só no par
  solo/seleção, fallback equivalente, sem apagar nada; gfx.zip
  7877 entradas/84.496.093 bytes, sha256 `84d490534895…`.
  Vizinho declarado: CLIP_MUSHI_SUPER_SEQ_TICK_Q (24) — clips
  do PV/Jhonatan esgotaram quadros livres; Jhonatan fora do
  jogável.
- R36S 2.467.0: 24/24 `POSE_XPV30_*` com PNG próprio em
  paulo-vitor-pv (NPOSE 5334→5358, TEX_MAX 5993→6017,
  BASE_B 5263→5287, pose só-PV ch=10), token trocado no
  vizinho declarado CLIP_VITORIA_MUSHI (24) — armazenamento
  restrito ch=10, outro lutador cai no fallback BASE_B
  equivalente, ticks/caixas intactos. Canvas-base variado
  (204×440, 200×440, 199×440).

## Ressalvas
Braços definidos em algumas; voltas leem guarda; rolamento
sem bola engatinhando; cair diagonal; dash_tras_prep lê
frente; ativas em slot sem `hit=` (completam prep/volta, não
o impacto). Derivados zerados; **total dos 11: 0**.
Corrigidos no caminho: âncora do ramo de preload do PV,
regex BASE_B da adaptação e pinos/cadeias dono/atlas/índice.

## Testes host (não é aparelho)
Frente (`testar_triplo30_pv.py`, FALHAS 0, inclui blend
total 0 contado e cadeias dono/atlas/índice), idempotência
(remapear/empacotar/atlas reaplicados sem mudança), 3DS
`check_syntax.sh` exit 0 e R36S `make teste` headless
(TESTE HEADLESS: OK, log em `r36s-teste.log`). Mobile sem
Java/Gradle local; contato das aplicadas (não é captura do
jogo) em `capturas-reais/triplo30-pv-2026-12-29/`. Host não
é aparelho.

Segue 86%, faltam 14% (rodada triplo30 fechada nos 11;
recálculo é da conversa principal). Nada subido ainda, sem
CI. Jhonatan fora.

## Próximo
Próximas levas um por vez; vereditos dele, voz gravada,
foto do Jhonatan, aparelho real e zerar conferindo; subir
tudo em bloco só depois de fechar tudo.
