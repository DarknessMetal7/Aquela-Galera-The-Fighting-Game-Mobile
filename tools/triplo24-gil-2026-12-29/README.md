# Triplo24 Gil — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `gl24_*` do Gil Kurtinho, preparação e volta
de soco, chute, especial, rasteira, entrada, taunt, max,
andar, correr, pular, apanhar e esquiva, 4 folhas chroma
magenta 1600×800 3×2 da direção aprovada 2026-12-24 +
contato triplo23, conferidas uma a uma, **nenhuma
descartada**, sem aprovação do Guigo ainda. Cabelão castanho
ondulado, bigode/cavanhaque/barba curta, tatuagens, camiseta
cinza-escuro, corrente prateada, cargo preta, magro, proporção
do Darkness. Folhas geradas da referência aprovada, **não é
desenho à mão literal nem igual ao vídeo**. Subida em bloco
só depois de fechar tudo (autorizado 2026-12-28 20:13).

## Aplicação
- Mobile 0.544.0/code607: canvas 520, pés na base, cada pose
  substituindo slot sem `hit=` do clip próprio (3 slots blend
  `g2_b_*` + 21 referência repetida onde o blend do clip
  esgotou; ver trocas-clips.json), ticks/hitboxes/dano
  intactos. Blend Gil **20→17/942**; Gil **552→576 poses
  novas**; gil 850→874 sprites; zips 122 partes/11.347 (sem
  parte nova); fatorPoseGl24 1.1818f; preload só gil; Sombra
  sem duplicar.
- 3DS 0.519.0: 24/24 em atlas novo `extra_gil16` (rgba5551,
  frames 4514–4537, tokens FR_XG16_00..23, dono 10), só no
  par solo/seleção, fallback equivalente, sem apagar nada;
  gfx.zip 6377 entradas/70.278.668 bytes, sha256
  `d87e3cb04814…`. Vizinhos declarados
  CLIP_GIL_CAIR_KO_TICK_Q (13) e CLIP_GIL_CAIR_CHAO_TICK_Q
  (11, cair_ko esgotou quadros livres) onde clip
  próprio/genérico esgotou, no manifesto-3ds.json.
- R36S 2.407.0: 24/24 `POSE_XGL24_*` com PNG próprio em
  gil-marvila (NPOSE 3894→3918, TEX_MAX 4409→4433, BASE_B
  3823→3847, pose só-Gil ch=9), token trocado no vizinho
  declarado CLIP_VITORIA_GIL (clips próprios esgotados no
  padrão anterior), canvas/âncora da pose-base (199–287×440).
  Pino NCHAR*NPOSE 42834→43098 corrigido no caminho (derrubou
  o `make teste` com 2 falhas antes).

## Ressalvas
Braços definidos em algumas; soco_prep lê ativo/guarda;
chute_volta joelho alto; especial com aura roxa nas mãos;
max com aura grande nos pés/cabelo levantado; voltas leem
guarda; esquiva_prep lê corrida; apanhar_prep diagonal;
canvas-base estreito no R36S em várias (199–204×440); ativas
em slot sem `hit=` (completam preparação/volta, não o
impacto). Blend restante 17/942; total dos 11: 140.

## Testes host (não é aparelho)
Frente (`testar_triplo24_gil.py`, FALHAS 0, inclui blend 17
e total 140 contados), idempotência (remapear/empacotar/
atlas reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK**. Mobile sem Java/Gradle
local; contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo24-gil-2026-12-29/`.
Host não é aparelho.

Está em 80%, faltam 20% (recálculo é da conversa principal).
Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Jão/PV triplo24 no mesmo método, um por vez; vereditos
dele, voz gravada, foto do Jhonatan, aparelho real e zerar
conferindo; só depois subir tudo em bloco com conferência
verde.
