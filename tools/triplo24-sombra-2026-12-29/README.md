# Triplo24 Sombra — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `so24_*` do Sombra, preparação e volta de
garra_frente, garra_baixa, garra_rasteira, avanco_sombra,
entrada, taunt, max, andar, correr, pular, apanhar e
esquiva, 4 folhas chroma verde 1600×800 3×2 da opção D
olhos vermelhos + contato triplo23, conferidas uma a uma,
**nenhuma descartada**, sem aprovação do Guigo ainda.
Capuz roxo rasgado, rosto vazio, olhos vermelhos, garras
abertas, proporção do Darkness, nada escrito do que
copiou. Folhas geradas da referência aprovada, **não é
desenho à mão literal nem igual ao vídeo**. Subida em
bloco só depois de fechar tudo (autorizado 2026-12-28
20:13); nada subido.

## Aplicação
- Mobile 0.542.0/code605: canvas 520, pés na base.
  Derivados já zerados: as 24 substituem referência
  repetida sem `hit=` nos clips próprios/vizinhos
  declarados (garra_*/avanco/entrada/taunt/max/andar/
  correr/esquiva no vizinho TONTO porque os clips
  próprios esgotaram referência repetida; pular/apanhar
  nos próprios; ver trocas-clips.json), ticks/hitboxes/
  dano intactos. Blend Sombra **0/672**; Sombra
  **552→576 poses novas**; sombra 1030→1054 sprites;
  zips 122 partes/11.299 (sem parte nova);
  fatorPoseSo24 1.1818f; preload só sombra; cópia de
  estilos sem duplicar.
- 3DS 0.517.0: 24/24 em atlas novo `extra_sombra18`
  (rgba5551, frames 4466–4489, tokens FR_XS18_00..23,
  dono 6), só no par solo/seleção, fallback equivalente,
  sem apagar nada; gfx.zip 6327 entradas/69.830.503
  bytes, sha256 `4094b1861744…`. Clips DARK próprios
  esgotaram quadro livre sem hit: vizinhos declarados
  CLIP_SOMBRA_CAIR_KO_TICK_Q (8) e
  CLIP_CENA_HISTORIA_SOMBRA (16) (ver manifesto-3ds.json).
- R36S 2.405.0: 24/24 `POSE_XSO24_*` com PNG próprio em
  sombra (NPOSE 3846→3870, TEX_MAX 4361→4385, BASE_B
  3775→3799, pose só-Sombra ch=11), token trocado no
  vizinho declarado CLIP_VITORIA (clips DARK próprios
  esgotados; ver manifesto-r36s.json), canvas/âncora da
  pose-base. Corrigido no caminho: token do enum
  POSE_XMU24_ESQUIVA_VOLTA que a adaptação trocou por
  POSE_XP24 (redeclaração), restaurado no script e no
  main.c, que derrubou a primeira rodada do `make teste`.

## Ressalvas
Braços definidos em algumas; voltas leem guarda; max com
aura roxa grande; entrada_prep manto grande; andar_volta
com energia residual; pular_prep/apanhar_prep aéreos;
canvas-base estreito no R36S em várias (199–204×440);
ativas em slot sem `hit=` (completam preparação/volta,
não o impacto). Blend restante 0/672; total dos 11: 149.

## Testes host (não é aparelho)
Frente (`testar_triplo24_sombra.py`, FALHAS 0, inclui
blend 0 e total 149 contados), idempotência (remapear/
empacotar/atlas reaplicados sem mudança), 3DS
`check_syntax.sh` OK, R36S `make teste` headless **OK**
(após corrigir o token do enum). Mobile sem Java/Gradle
local; contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo24-sombra-2026-12-29/`.
Host não é aparelho.

Está em 80%, faltam 20% (recálculo é da conversa principal).
Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Rafael/Gil/Jão/PV triplo24 no mesmo método, um por vez;
vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
