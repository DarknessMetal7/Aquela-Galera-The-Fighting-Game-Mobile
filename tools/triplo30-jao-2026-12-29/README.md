# Triplo30 Jão — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `j30_*` do Jão Sequela: prep/volta de
entrada, idle, andar, correr, pular, dash_frente, dash_tras,
esquiva, rolamento, agachar, apanhar e cair, 4 folhas chroma
magenta 1600×800 3×2 da direção aprovada 2026-12-24 + contato
triplo29, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Rosto magro/alongado, barba curta
rala + cavanhaque, brinco, gorro xadrez preto/branco,
camiseta branca geek, jeans azul, magro braços finos,
proporção igual aos demais. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao vídeo**.
Subida em bloco só depois de fechar tudo (autorizado
2026-12-28 20:13); nada subido, sem CI.

## Aplicação
- Mobile 0.603.0/code666: canvas 520, pés na base, 24 poses
  substituindo **referência repetida sem `hit=`** (esquiva,
  rolamento, agachar, apanhar e cair nos clips próprios;
  entrada/idle no vizinho taunt, andar/correr/pular no
  vizinho vitória e dash_frente/dash_tras no vizinho derrota
  — declarados em trocas-clips.json), ticks/hitboxes/dano
  intactos. Derivados zerados; **total dos 11: 0**; Jão
  **672→696 poses novas**; joao 970→994 sprites; zips 136
  partes/12.763 (sem parte nova); fatorPoseJ30 1.1818f;
  preload só joao; Sombra sem duplicar.
- 3DS 0.578.0: 24/24 em atlas novo `extra_jao22` (rgba5551,
  frames 5930–5953, tokens FR_XJ22_00..23, dono 7), só no par
  solo/seleção, fallback equivalente, sem apagar nada; gfx.zip
  7852 entradas/84.263.747 bytes, sha256 `8656efc0e116…`.
  Vizinho declarado: CLIP_MUSHI_SUPER_SEQ_TICK_Q (24) — clips
  do Jão/Jhonatan esgotaram quadros livres; Jhonatan fora do
  jogável.
- R36S 2.466.0: 24/24 `POSE_XJ30_*` com PNG próprio em
  joao-sequela (NPOSE 5310→5334, TEX_MAX 5969→5993,
  BASE_B 5239→5263, pose só-Jão ch=6), token trocado no
  vizinho declarado CLIP_VITORIA_MUSHI (24) — armazenamento
  restrito ch=6, outro lutador cai no fallback BASE_B
  equivalente, ticks/caixas intactos. Canvas-base variado
  (204×440, 199×440).

## Ressalvas
Braços definidos em algumas; voltas leem guarda; rolamento
sem bola engatinhando; cair diagonal; dash_tras lê
frente/corrida; ativas em slot sem `hit=` (completam
prep/volta, não o impacto). Derivados zerados; **total dos
11: 0**. Corrigidos no caminho: âncoras de frame/cadeias
dono/atlas/índice da adaptação e tokens R36S sem a primeira
letra (restaurados no código, manifesto e script).

## Testes host (não é aparelho)
Frente (`testar_triplo30_jao.py`, FALHAS 0, inclui blend
total 0 contado e cadeias dono/atlas/índice), idempotência
(remapear/empacotar/atlas reaplicados sem mudança), 3DS
`check_syntax.sh` exit 0 e R36S `make teste` headless
(TESTE HEADLESS: OK, log em `r36s-teste.log`). Mobile sem
Java/Gradle local; contato das aplicadas (não é captura do
jogo) em `capturas-reais/triplo30-jao-2026-12-29/`. Host não
é aparelho.

Segue 86%, faltam 14% (10 de 11 no triplo30; recálculo é da
conversa principal). Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
PV triplo30, um por vez; vereditos dele, voz gravada,
foto do Jhonatan, aparelho real e zerar conferindo; subir
tudo em bloco só depois de fechar tudo.
