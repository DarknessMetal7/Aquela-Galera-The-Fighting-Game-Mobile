# Triplo29 Gil — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `gl29_*` do Gil Kurtinho: prep/volta de
soco, chute, especial, rasteira, super, empurrão, taunt,
vitória, derrota, bloquear, tonto e MAX, 4 folhas chroma
magenta 1600×800 3×2 da direção aprovada 2026-12-24 + contato
triplo28, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Cabelão castanho ondulado,
bigode/cavanhaque/barba curta, tatuagens, camiseta
cinza-escuro, corrente prateada, cargo preta, magro braços
finos, proporção do Darkness. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao vídeo**.
Subida em bloco só depois de fechar tudo (autorizado
2026-12-28 20:13); nada subido, sem CI.

## Aplicação
- Mobile 0.591.0/code654: canvas 520, pés na base, 24 poses
  substituindo **referência repetida sem `hit=`** (clips próprios;
  rasteira no vizinho taunt e soco_prep movida pro vizinho
  derrota depois que o teste balanceado pegou slot com hit
  escondido atrás de `copy(`, ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Derivados zerados;
  **total dos 11: 0**; Gil **648→672 poses novas**;
  gil 946→970 sprites; zips 135 partes/12.475 (sem parte
  nova); fatorPoseGl29 1.1818f; preload só gil; Sombra sem
  duplicar.
- 3DS 0.566.0: 24/24 em atlas novo `extra_gil20` (rgba5551,
  frames 5642–5665, tokens FR_XG20_00..23, dono 10), só no par
  solo/seleção, fallback equivalente, sem apagar nada; gfx.zip
  7552 entradas/81.359.200 bytes, sha256 `e01a831dc2f4…`.
  Vizinhos declarados: CLIP_JHONATAN_APANH_AR_TICK_Q (16) +
  CLIP_JHONATAN_BLOQUEAR_AGACH_TICK_Q (8) — clips do Gil
  esgotaram quadros livres; Jhonatan fora do jogável.
- R36S 2.454.0: 24/24 `POSE_XGL29_*` com PNG próprio em
  gil-marvila (NPOSE 5022→5046, TEX_MAX 5657→5681,
  BASE_B 4951→4975, pose só-Gil ch=9), token trocado no
  vizinho declarado CLIP_IDLE_BATUTA (24) — armazenamento
  restrito ch=9, outro lutador cai no fallback BASE_B
  equivalente, ticks/caixas intactos. Canvas-base ~199–201×440.

## Ressalvas
Braços definidos em algumas; voltas leem guarda; rasteira_prep
lê ativa; empurrão/taunt palma aberta; derrota ajoelhado;
tonto mão na cabeça com estrelas; especial/super/MAX aura
roxa grande; ativas em slot sem `hit=` (completam prep/volta,
não o impacto). Derivados zerados; **total dos 11: 0**.

## Testes host (não é aparelho)
Frente (`testar_triplo29_gil.py`, FALHAS 0, inclui blend
total 0 contado e cadeias dono/atlas/índice), idempotência
(remapear/empacotar/atlas reaplicados sem mudança), 3DS
`check_syntax.sh` OK e R36S `make teste` headless (log em
`r36s-teste.log`; corrigidos no caminho o token final do enum
herdado do Sombra no lugar do do Rafael e o pino
NCHAR*NPOSE 55530→55506). Mobile sem Java/Gradle local;
contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo29-gil-2026-12-29/`. Host não é aparelho.

Está em 85%, faltam 15% (9 de 11 no triplo29; recálculo é da
conversa principal). Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Jão/PV triplo29, um por vez; vereditos dele, voz gravada,
foto do Jhonatan, aparelho real e zerar conferindo; subir
tudo em bloco só depois de fechar tudo.
