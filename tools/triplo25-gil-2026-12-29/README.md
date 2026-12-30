# Triplo25 Gil — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `gl25_*` do Gil Kurtinho, meio/saída de
corrida_inicio, pouso_agachado, freda, max,
impacto_guarda_agachado, subir, subir_defesa, andar_fim,
entrar_guarda_agachado, sair_guarda_agachado, unico,
correr, virar_defesa, descer, andar_inicio, frente e
virar_corrida, 4 folhas chroma magenta 1600×800 3×2 da
direção aprovada 2026-12-24 + contato triplo24, conferidas
uma a uma, **nenhuma descartada**, sem aprovação do Guigo
ainda. Cabelão castanho ondulado, bigode/cavanhaque/barba
curta, tatuagens, camiseta cinza-escuro, corrente
prateada, cargo preta, magro, proporção do Darkness.
Folhas geradas da referência aprovada, **não é desenho à
mão literal nem igual ao vídeo**. Subida em bloco só
depois de fechar tudo (autorizado 2026-12-28 20:13); nada
subido.

## Aplicação
- Mobile 0.555.0/code618: canvas 520, pés na base, cada
  pose substituindo slot sem `hit=` do clip próprio (17
  slots blend `g2_b_*` + 7 referência repetida onde o
  blend do clip esgotou, virar_corrida no vizinho ENTRADA
  declarado; ver trocas-clips.json), ticks/hitboxes/dano
  intactos. Blend Gil **17→0/942 derivados zerados**;
  Gil **576→600 poses novas**; gil 874→898 sprites; zips
  125 partes/11.611 (sem parte nova); fatorPoseGl25
  1.1818f; preload só gil; Sombra sem duplicar.
- 3DS 0.530.0: 24/24 em atlas novo `extra_gil17`
  (rgba5551, frames 4778–4801, tokens FR_XG17_00..23, dono
  10), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 6652 entradas/72.869.163 bytes,
  sha256 `133c7003138e…`. Vizinhos declarados
  CLIP_GIL_CAIR_CHAO_TICK_Q (14) e
  CLIP_GIL_APANHAR_TICK_Q (10, cair_ko esgotou quadros
  livres) onde clip próprio/genérico esgotou, no
  manifesto-3ds.json.
- R36S 2.418.0: 24/24 `POSE_XGL25_*` com PNG próprio em
  gil-marvila (NPOSE 4158→4182, TEX_MAX 4697→4721,
  BASE_B 4087→4111, pose só-Gil ch=9), token trocado nos
  vizinhos declarados CLIP_VITORIA_GIL (13),
  CLIP_TONTO_GIL (5) e CLIP_VITORIA genérica (6, próprios
  esgotados), canvas/âncora da pose-base (199–287×440).

## Ressalvas
Braços definidos em algumas; freda diagonal; max com aura
roxa nos pés; voltas leem guarda; canvas-base estreito no
R36S em várias (199–204×440); ativas em slot sem `hit=`
(completam meio/saída, não o impacto). Blend restante
0/942; total dos 11: 30.

## Testes host (não é aparelho)
Frente (`testar_triplo25_gil.py`, FALHAS 0, inclui blend 0
e total 30 contados), idempotência (remapear/empacotar/
atlas reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK**. Mobile sem Java/Gradle
local; contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo25-gil-2026-12-29/`.
Host não é aparelho.

Está em 81%, faltam 19% (recálculo é da conversa principal).
Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Jão/PV triplo25 no mesmo método, um por vez; vereditos
dele, voz gravada, foto do Jhonatan, aparelho real e zerar
conferindo; só depois subir tudo em bloco com conferência
verde.
