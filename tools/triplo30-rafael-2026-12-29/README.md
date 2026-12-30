# Triplo30 Rafael — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `rf30_*` do Rafael Magrão: prep/volta de
entrada, idle, andar, correr, pular, dash_frente, dash_tras,
esquiva, rolamento, agachar, apanhar e cair, 4 folhas chroma
magenta 1600×800 3×2 da direção aprovada 2026-12-24 + contato
triplo29, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Magrão, braços finos, topo descolorido,
bigode fino + faixa no queixo, piercing, faixa vermelha na
cintura, cambaleando estilo Chin, proporção do Darkness. Folhas
geradas da referência aprovada, **não é desenho à mão literal nem
igual ao vídeo**. Subida em bloco só depois de fechar tudo
(autorizado 2026-12-28 20:13); nada subido, sem CI.

## Aplicação
- Mobile 0.601.0/code664: canvas 520, pés na base, 24 poses
  substituindo **referência repetida sem `hit=`** (andar/correr/
  cair nos clips próprios; entrada/idle/pular/dash_frente_prep
  no vizinho derrota, dash_frente_volta/dash_tras_prep no
  esquiva, dash_tras_volta/esquiva_prep no rolamento,
  esquiva_volta/rolamento_prep no bloquear_agachado e
  rolamento_volta/agachar/apanhar no rec_aerea — declarados em
  trocas-clips.json), ticks/hitboxes/dano intactos. Derivados
  zerados; **total dos 11: 0**; Rafael **696→720 poses novas**;
  rafael 994→1018 sprites; zips 136 partes/12.715 (sem parte
  nova); fatorPoseRf30 1.1818f; preload só rafael; Sombra sem
  duplicar.
- 3DS 0.576.0: 24/24 em atlas novo `extra_rafael22` (rgba5551,
  frames 5882–5905, tokens FR_XR22_00..23, dono 9), só no par
  solo/seleção, fallback equivalente, sem apagar nada; gfx.zip
  7802 entradas/83.832.931 bytes, sha256 `3d1407fd82b2…`.
  Vizinhos declarados: CLIP_APANHAR_AGACH_TICK_Q (20) +
  CLIP_APANHAR_AEREO_TICK_Q (4) — clips do Rafael/Jhonatan
  esgotaram quadros livres; Jhonatan fora do jogável.
- R36S 2.464.0: 24/24 `POSE_XRF30_*` com PNG próprio em
  rafael-nazario (NPOSE 5262→5286, TEX_MAX 5921→5945,
  BASE_B 5191→5215, pose só-Rafael ch=8/9), token trocado nos
  vizinhos declarados CLIP_IDLE_BATUTA (12) + CLIP_IDLE_PIU
  (12) — armazenamento restrito ch=8/9, outro lutador cai no
  fallback BASE_B equivalente, ticks/caixas intactos.
  Canvas-base ~199–201×440.

## Ressalvas
Braços definidos em algumas; cabeça inclinada pra trás
recorrente; voltas leem guarda; rolamento sem bola
engatinhando; cair diagonal/ajoelhado no chão; agachar_prep
lê rasteira; ativas em slot sem `hit=` (completam prep/volta,
não o impacto). Derivados zerados; **total dos 11: 0**.

## Testes host (não é aparelho)
Frente (`testar_triplo30_rafael.py`, FALHAS 0, inclui blend
total 0 contado e cadeias dono/atlas/índice), idempotência
(remapear/empacotar/atlas reaplicados sem mudança), 3DS
`check_syntax.sh` exit 0 e R36S `make teste` headless (log em
`r36s-teste.log`). Mobile sem Java/Gradle local; contato das
aplicadas (não é captura do jogo) em
`capturas-reais/triplo30-rafael-2026-12-29/`. Host não é
aparelho.

Segue 86%, faltam 14% (8 de 11 no triplo30; recálculo é da
conversa principal). Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Gil/Jão/PV triplo30, um por vez; vereditos dele, voz gravada,
foto do Jhonatan, aparelho real e zerar conferindo; subir tudo
em bloco só depois de fechar tudo.
