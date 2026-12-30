# Triplo28 PV — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `pv28_*` do PV Pvoi: prep/volta de
entrada, idle, andar, correr, pular, dash_frente, dash_tras,
esquiva, rolamento, agachar, apanhar e cair, 4 folhas chroma
magenta 1600×800 3×2 da direção aprovada 2026-12-24 + contato
triplo27, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Magro não musculoso, braços finos,
degradê, bigode fino, cavanhaque curto, tatuagens, corrente
dourada, camiseta bege, calça verde escura, botas pretas.
Folhas geradas da referência aprovada, **não é desenho à mão
literal nem igual ao vídeo**. Subida em bloco só depois de
fechar tudo (autorizado 2026-12-28 20:13); nada subido, sem CI.
**Rodada triplo28 fechada nos 11.**

## Aplicação
- Mobile 0.582.0/code645: canvas 520, pés na base, 24 poses
  substituindo **referência repetida sem `hit=`** nos clips
  próprios (ver trocas-clips.json), ticks/hitboxes/dano
  intactos. Derivados zerados; **total dos 11: 0**; PV
  **624→648 poses novas**; pv 922→946 sprites; zips 133
  partes/12.259 (sem parte nova); fatorPosePv28
  1.1818f; preload só pv; Sombra sem duplicar.
- 3DS 0.557.0: 24/24 em atlas novo `extra_pv19` (rgba5551,
  frames 5426–5449, tokens FR_XPV19_00..23, dono 11), só no par
  solo/seleção, fallback equivalente, sem apagar nada; gfx.zip
  7327 entradas/79.097.612 bytes, sha256 `de08d35a8501…`.
  Vizinhos declarados: clips temáticos do Jhonatan
  (CORRER 8 — ANDAR esgotado, entrada/idle/andar/correr vão no
  CORRER —, ESQUIVA 6, DASH_TRAS 2, ROLAMENTO 2,
  APANH_AGACH 2, APANHAR 2, CAIR_KO 2) — clips do PV
  esgotaram quadros livres; Jhonatan fora do jogável.
- R36S 2.445.0: 24/24 `POSE_XPV28_*` com PNG próprio em
  paulo-vitor-pv (NPOSE 4806→4830, TEX_MAX 5417→5441,
  BASE_B 4735→4759, pose só-PV ch=10), token trocado no
  vizinho declarado CLIP_IDLE_PIU (24) — clips do PV
  esgotaram quadros livres; outro lutador cai no fallback
  BASE_B equivalente, ticks/caixas intactos.

## Ressalvas
Braços definidos em algumas; voltas leem guarda; rolamento
sem bola (prep ajoelhado mãos no chão); cair_prep diagonal;
apanhar_prep cabeça pra trás; correr_prep no ar; ativas em
slot sem `hit=` (completam prep/volta, não o impacto).
Derivados zerados; **total dos 11: 0** (Darkness/Batuta 696
poses novas cada, Nuscas/Alex/Piu/Mushi/Rafael 672,
Sombra/Gil/Jão/PV 648).

## Testes host (não é aparelho)
Frente (`testar_triplo28_pv.py`, FALHAS 0, inclui blend
total 0 contado e cadeias dono/atlas/índice), idempotência
(remapear/empacotar/atlas reaplicados sem mudança), 3DS
`check_syntax.sh` OK, R36S `make teste` headless **TESTE
HEADLESS OK** (log em `r36s-teste.log`). Mobile sem Java/Gradle local; contato das
aplicadas (não é captura do jogo) em
`capturas-reais/triplo28-pv-2026-12-29/`. Host não é aparelho.

Está em 84%, faltam 16% (recálculo é da conversa principal).
Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Próximas levas um por vez; vereditos dele, voz gravada,
foto do Jhonatan, aparelho real e zerar conferindo; subir
tudo em bloco só depois de fechar tudo.
