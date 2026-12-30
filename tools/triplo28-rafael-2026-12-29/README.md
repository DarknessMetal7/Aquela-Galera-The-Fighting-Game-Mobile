# Triplo28 Rafael — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `rf28_*` do Rafael Magrão: prep/volta de
entrada, idle, andar, correr, pular, dash_frente, dash_tras,
esquiva, rolamento, agachar, apanhar e cair, 4 folhas chroma
magenta 1600×800 3×2 da direção aprovada 2026-12-24 + contato
triplo27, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Magrão, braços finos, topo descolorido,
bigode fino + faixa no queixo, piercing, faixa vermelha na
cintura, cambaleando estilo Chin, proporção do Darkness. Folhas
geradas da referência aprovada, **não é desenho à mão literal nem
igual ao vídeo**. Subida em bloco só depois de fechar tudo
(autorizado 2026-12-28 20:13); nada subido, sem CI.

## Aplicação
- Mobile 0.579.0/code642: canvas 520, pés na base, 24 poses
  substituindo **referência repetida sem `hit=`** (clips próprios;
  entrada/apanhar nos vizinhos declarados CLIP_TAUNT_RAFAEL e
  CLIP_VITORIA_RAFAEL, ver trocas-clips.json), ticks/hitboxes/dano
  intactos. Derivados zerados; **total dos 11: 0**; Rafael
  **648→672 poses novas**; rafael 946→970 sprites; zips 132
  partes/12.187 (sem parte nova); fatorPoseRf28 1.1818f;
  preload só rafael; Sombra sem duplicar.
- 3DS 0.554.0: 24/24 em atlas novo `extra_rafael20` (rgba5551,
  frames 5354–5377, tokens FR_XR20_00..23, dono 9), só no par
  solo/seleção, fallback equivalente, sem apagar nada; gfx.zip
  7252 entradas/78.456.623 bytes, sha256 `9c8d689421ad…`.
  Vizinhos declarados: clips temáticos do Jhonatan
  (ANDAR 6, CORRER 2, ESQUIVA 6, DASH_TRAS 2, ROLAMENTO 2,
  APANH_AGACH 2, APANHAR 2, CAIR_KO 2) — clips do Rafael
  esgotaram quadros livres; Jhonatan fora do jogável.
- R36S 2.442.0: 24/24 `POSE_XRF28_*` com PNG próprio em
  rafael-nazario (NPOSE 4734→4758, TEX_MAX 5345→5369,
  BASE_B 4663→4687, pose só-Rafael ch=8/9), token trocado nos
  vizinhos declarados CLIP_TAUNT_JHONATAN (6, últimos livres) e
  CLIP_IDLE_MUSHI (18) — Rafael/Jhonatan/genéricos esgotaram;
  pose restrita ch=8/9, outro lutador cai no fallback BASE_B
  equivalente, ticks/caixas intactos.

## Ressalvas
Braços definidos em algumas; cabeça inclinada pra trás
recorrente; voltas leem guarda; rolamento sem bola (prep
engatinhando, volta em pé); cair_volta horizontal de costas;
entrada_prep palma aberta; ativas em slot sem `hit=`
(completam prep/volta, não o impacto). Derivados zerados;
**total dos 11: 0**.

## Testes host (não é aparelho)
Frente (`testar_triplo28_rafael.py`, FALHAS 0, inclui blend
total 0 contado e cadeias dono/atlas/índice), idempotência
(remapear/empacotar/atlas reaplicados sem mudança), 3DS
`check_syntax.sh` OK, R36S `make teste` headless TESTE
HEADLESS OK (log em `r36s-teste.log`; corrigidas no caminho as
cadeias dono/atlas/índice da adaptação). Mobile sem
Java/Gradle local; contato das aplicadas (não é captura do
jogo) em `capturas-reais/triplo28-rafael-2026-12-29/`.
Host não é aparelho.

Está em 84%, faltam 16% (8 de 11 no triplo28; recálculo é da
conversa principal). Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Gil/Jão/PV triplo28, um por vez; vereditos dele, voz gravada,
foto do Jhonatan, aparelho real e zerar conferindo; subir tudo
em bloco só depois de fechar tudo.
