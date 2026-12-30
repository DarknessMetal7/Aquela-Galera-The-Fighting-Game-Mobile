# Triplo28 Gil — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `gl28_*` do Gil Kurtinho: prep/volta de
entrada, idle, andar, correr, pular, dash_frente, dash_tras,
esquiva, rolamento, agachar, apanhar e cair, 4 folhas chroma
magenta 1600×800 3×2 da direção aprovada 2026-12-24 + contato
triplo27, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Cabelão castanho ondulado,
bigode/cavanhaque/barba curta, tatuagens, camiseta
cinza-escuro, corrente prateada, cargo preta, magro braços
finos, proporção do Darkness. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao vídeo**.
Subida em bloco só depois de fechar tudo (autorizado
2026-12-28 20:13); nada subido, sem CI.

## Aplicação
- Mobile 0.580.0/code643: canvas 520, pés na base, 24 poses
  substituindo **referência repetida sem `hit=`** nos clips
  próprios (idle nos vizinhos declarados CLIP_ENTRADA_GIL e
  CLIP_TAUNT_GIL, ver trocas-clips.json), ticks/hitboxes/dano
  intactos. Derivados zerados; **total dos 11: 0**; Gil
  **624→648 poses novas**; gil 922→946 sprites; zips 133
  partes/12.211 (nova parte9); fatorPoseGl28 1.1818f;
  preload só gil; Sombra sem duplicar. Folha3 escalada por
  dash_tras_volta (rolamento_volta inflava a escala).
- 3DS 0.555.0: 24/24 em atlas novo `extra_gil19` (rgba5551,
  frames 5378–5401, tokens FR_XG19_00..23, dono 10), só no par
  solo/seleção, fallback equivalente, sem apagar nada; gfx.zip
  7277 entradas/78.668.488 bytes, sha256 `23c20cd92ebd…`.
  Vizinhos declarados: clips temáticos do Jhonatan
  (ANDAR 6, CORRER 2, ESQUIVA 6, DASH_TRAS 2, ROLAMENTO 2,
  APANH_AGACH 2, APANHAR 2, CAIR_KO 2) — clips do Gil
  esgotaram quadros livres; Jhonatan fora do jogável.
- R36S 2.443.0: 24/24 `POSE_XGL28_*` com PNG próprio em
  gil-marvila (NPOSE 4758→4782, TEX_MAX 5369→5393,
  BASE_B 4687→4711, pose só-Gil ch=9), token trocado no
  vizinho declarado CLIP_IDLE_MUSHI (24) — clips do Gil
  esgotaram quadros livres; outro lutador cai no fallback
  BASE_B equivalente, ticks/caixas intactos. Corrigido no
  caminho: âncora do case do Rafael (ch=8||ch=9).

## Ressalvas
Braços definidos em algumas; voltas leem guarda; rolamento
sem bola (prep engatinhando); cair_volta horizontal de
costas; dash_tras_prep cabeça pra trás; ativas em slot sem
`hit=` (completam prep/volta, não o impacto). Derivados
zerados; **total dos 11: 0**.

## Testes host (não é aparelho)
Frente (`testar_triplo28_gil.py`, FALHAS 0, inclui blend
total 0 contado e cadeias dono/atlas/índice), idempotência
(remapear/empacotar/atlas reaplicados sem mudança), 3DS
`check_syntax.sh` OK, R36S `make teste` headless **TESTE
HEADLESS OK** (binário compilado pelo make e rodado da raiz
do repo; log em `r36s-teste.log`). Mobile sem Java/Gradle
local; contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo28-gil-2026-12-29/`. Host não é aparelho.

Está em 84%, faltam 16% (9 de 11 no triplo28; recálculo é da
conversa principal). Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Jão/PV triplo28, um por vez; vereditos dele, voz gravada,
foto do Jhonatan, aparelho real e zerar conferindo; subir
tudo em bloco só depois de fechar tudo.
