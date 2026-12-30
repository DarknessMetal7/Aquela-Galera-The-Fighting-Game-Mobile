# Triplo27 Batuta — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `bt27_*` do Batuta, prep/volta de especial,
sismico_forte, recuo, vitoria, derrota, bloquear, agachar,
apanhar, esquiva, tonto, rolamento e cair, 4 folhas chroma
verde 1600×800 3×2 da opção D + contato triplo25,
conferidas uma a uma, **nenhuma descartada**, sem aprovação
do Guigo ainda. Barbudo, fade, alargador, braço tatuado,
regata/bermuda cargo pretas, pulseiras de cravo. Folhas
geradas da referência aprovada, **não é desenho à mão literal
nem igual ao vídeo**. Subida em bloco só depois de fechar
tudo (autorizado 2026-12-28 20:13); nada subido.

## Aplicação
- Mobile 0.562.0/code625: canvas 520, pés na base, cada
  pose substituindo referência repetida sem `hit=` do clip
  próprio (derivados já zerados; recuo/vitoria no vizinho
  CLIP_DERROTA_BATUTA declarado, clip próprio sem repetida
  livre), ticks/hitboxes/dano intactos. Blend Batuta
  **0/928 derivados zerados**; total dos 11 **0**; Batuta
  **648→672 poses novas**; rodolpho 1155→1179 sprites; zips
  126 partes/11.779 (sem parte nova); fatorPoseBt27
  1.1818f; preload só rodolpho; Sombra sem duplicar.
- 3DS 0.537.0: 24/24 em atlas novo `extra_batuta20`
  (rgba5551, frames 4946–4969, tokens FR_XB20_00..23, dono
  1), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 6827 entradas/74.415.547 bytes,
  sha256 `176f2537fc90…`. Clips próprios; bloquear no
  vizinho CLIP_BATUTA_APANHAR_TICK_Q declarado (bloquear
  próprio esgotado; ver manifesto-3ds.json).
- R36S 2.425.0: 24/24 `POSE_XB27_*` com PNG próprio em
  rodolpho (NPOSE 4326→4350, TEX_MAX 4889→4913, BASE_B
  4255→4279, pose só-Batuta ch=1, espelho Batuta 539→563),
  token trocado nos clips próprios declarados, canvas/
  âncora da pose-base. Corrigido no caminho: pino do
  espelho Batuta no teste (conta 539→563) que derrubou o
  primeiro `make teste`.

## Ressalvas
Braços definidos em algumas; voltas leem guarda;
vitoria_prep lê guarda; derrota_volta ajoelhado; tonto_prep
mão na cabeça; rolamento sem bola; cair_prep horizontal
palmas abertas; canvas-base baixo/estreito no R36S em
várias (171×244, 240×260, 281×78, 320×300, 199–350×440);
ativas em slot sem `hit=` (completam prep/volta, não o
impacto). Blend Batuta 0/928; total dos 11: 0.

## Testes host (não é aparelho)
Frente (`testar_triplo27.py`, FALHAS 0, inclui blend total
0 contado, sem hit balanceado e cadeias dono/atlas/índice),
idempotência (aplicar/remapear/empacotar/atlas reaplicados
sem mudança), 3DS `check_syntax.sh` OK, R36S `make teste`
headless **OK** (log em `r36s-teste.log`). Mobile sem
Java/Gradle local; contato das aplicadas (não é captura do
jogo) em `capturas-reais/triplo27-batuta-2026-12-29/`.
Host não é aparelho.

Está em 83%, faltam 17% (recálculo é da conversa principal).
Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Nuscas triplo27 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
