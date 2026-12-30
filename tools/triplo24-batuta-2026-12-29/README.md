# Triplo24 Batuta — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `bt24_*` do Batuta, preparação e volta de
chute_pesado, chute_aereo, vitoria, andar, andar_fim,
virar_corrida, virar_defesa, pouso_andar, tonto, agachar,
rolamento e esquiva, 4 folhas chroma verde 1600×800 3×2 da
opção D + contato triplo23, conferidas uma a uma, **nenhuma
descartada**, sem aprovação do Guigo ainda. Barbudo, fade,
alargador, braço tatuado, regata/bermuda cargo pretas,
pulseiras de cravo. Folhas geradas da referência aprovada,
**não é desenho à mão literal nem igual ao vídeo**. Subida em
bloco só depois de fechar tudo (autorizado 2026-12-28 20:13);
nada subido.

## Aplicação
- Mobile 0.537.0/code600: canvas 520, pés na base, cada pose
  substituindo slot blend `v_b_*` sem `hit=` do clip próprio
  (9 slots blend; 15 referência repetida sem `hit=` onde o
  blend do clip esgotou), ticks/hitboxes/dano intactos.
  Blend Batuta **12→3/928** (restante nos clips de chute);
  Batuta **600→624 poses novas**; rodolpho 1107→1131 sprites;
  zips 122 partes/11.179 (sem parte nova); fatorPoseBt24
  1.1818f; preload só rodolpho; Sombra sem duplicar.
- 3DS 0.512.0: 24/24 em atlas novo `extra_batuta18`
  (rgba5551, frames 4346–4369, tokens FR_XB18_00..23, dono 1),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 6202 entradas/68.519.264 bytes, sha256
  `9df180b0b012…`. Vizinho declarado: pouso_andar_volta no
  CLIP_BATUTA_ANDAR_TICK_Q (POUSO esgotou); demais nos clips
  próprios (ver manifesto-3ds.json).
- R36S 2.400.0: 24/24 `POSE_XB24_*` com PNG próprio em
  rodolpho (NPOSE 3726→3750, TEX_MAX 4217→4265, BASE_B
  3655→3679, pose só-Batuta ch=1, espelho Batuta 491→515),
  token trocado nos clips próprios (ver manifesto-r36s.json),
  canvas/âncora da pose-base. Corrigidos no caminho: pino do
  espelho Batuta no teste 2.64.0 (conta 491→515) e início
  do loop de cache mantido em 3414 (TEX +48, NPOSE +24).

## Ressalvas
Braços definidos em algumas; voltas leem guarda; andar e
andar_fim semelhantes entre si; agachar_prep lê avanço;
rolamento_prep horizontal sem bola; tonto_prep mão na
cabeça; vitoria_volta parado; canvas-base baixo/estreito no
R36S em virar_defesa (171×244), rolamento/esquiva (240×260)
e tonto_volta (259×400); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante Batuta
3/928; total dos 11: 197.

## Testes host (não é aparelho)
Frente (`testar_triplo24.py`, FALHAS 0, inclui blend 3 e
total 197 contados e cadeias dono/atlas/índice),
idempotência (remapear/empacotar/atlas reaplicados sem
mudança), 3DS `check_syntax.sh` OK, R36S `make teste`
headless **OK**. Mobile sem Java/Gradle local; contato das
aplicadas (não é captura do jogo) em
`capturas-reais/triplo24-batuta-2026-12-29/`.
Host não é aparelho.

Está em 80%, faltam 20% (recálculo é da conversa principal;
triplo23 fechou nos 11). Nada subido ainda, sem CI.
Jhonatan fora.

## Próximo
Nuscas triplo24 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
