# Triplo30 Gil — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `gl30_*` do Gil Kurtinho: prep/volta de
entrada, idle, andar, correr, pular, dash_frente, dash_tras,
esquiva, rolamento, agachar, apanhar e cair, 4 folhas chroma
magenta 1600×800 3×2 da direção aprovada 2026-12-24 + contato
triplo29, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Cabelão castanho ondulado,
bigode/cavanhaque/barba curta, tatuagens, camiseta
cinza-escuro, corrente prateada, cargo preta, magro braços
finos, proporção do Darkness. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao vídeo**.
Subida em bloco só depois de fechar tudo (autorizado
2026-12-28 20:13); nada subido, sem CI.

## Aplicação
- Mobile 0.602.0/code665: canvas 520, pés na base, 24 poses
  substituindo **referência repetida sem `hit=`** (correr,
  esquiva, rolamento, agachar, apanhar e cair nos clips
  próprios; entrada/idle/andar/pular_prep no vizinho vitória
  e pular_volta/dash_frente/dash_tras no vizinho derrota —
  declarados em trocas-clips.json), ticks/hitboxes/dano
  intactos. Derivados zerados; **total dos 11: 0**; Gil
  **672→696 poses novas**; gil 970→994 sprites; zips 136
  partes/12.739 (sem parte nova); fatorPoseGl30 1.1818f;
  preload só gil; Sombra sem duplicar.
- 3DS 0.577.0: 24/24 em atlas novo `extra_gil21` (rgba5551,
  frames 5906–5929, tokens FR_XG21_00..23, dono 10), só no par
  solo/seleção, fallback equivalente, sem apagar nada; gfx.zip
  7827 entradas/84.041.158 bytes, sha256 `bad2b50dd35c…`.
  Vizinho declarado: CLIP_PIU_SUPER_SEQ_TICK_Q (24) — clips do
  Gil/Jhonatan esgotaram quadros livres; Jhonatan fora do
  jogável.
- R36S 2.465.0: 24/24 `POSE_XGL30_*` com PNG próprio em
  gil-marvila (NPOSE 5286→5310, TEX_MAX 5945→5969,
  BASE_B 5215→5239, pose só-Gil ch=9), token trocado no
  vizinho declarado CLIP_SUPER_NUSCAS (24) — armazenamento
  restrito ch=9, outro lutador cai no fallback BASE_B
  equivalente, ticks/caixas intactos. Canvas-base variado
  (243×440, 303×383, 376×440).

## Ressalvas
Braços definidos em algumas; voltas leem guarda; rolamento
sem bola engatinhando/ajoelhado; cair diagonal; dash_frente_prep
lê ativo; ativas em slot sem `hit=` (completam prep/volta,
não o impacto). Derivados zerados; **total dos 11: 0**.
Corrigidos no caminho: âncoras de frame/EXTRA_EQ e cadeias
dono/atlas/índice da adaptação, e o TEX_MAX do R36S que não
subiu na primeira passada (5945→5969).

## Testes host (não é aparelho)
Frente (`testar_triplo30_gil.py`, FALHAS 0, inclui blend
total 0 contado e cadeias dono/atlas/índice), idempotência
(remapear/empacotar/atlas reaplicados sem mudança), 3DS
`check_syntax.sh` exit 0 e R36S `make teste` headless (log em
`r36s-teste.log`). Mobile sem Java/Gradle local; contato das
aplicadas (não é captura do jogo) em
`capturas-reais/triplo30-gil-2026-12-29/`. Host não é
aparelho.

Segue 86%, faltam 14% (9 de 11 no triplo30; recálculo é da
conversa principal). Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Jão/PV triplo30, um por vez; vereditos dele, voz gravada,
foto do Jhonatan, aparelho real e zerar conferindo; subir
tudo em bloco só depois de fechar tudo.
