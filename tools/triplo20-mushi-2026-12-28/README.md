# Triplo20 Mushi — 2026-12-28 (local, sem subir ainda, não pronto)

24 poses novas `mu20_*` do Mushi, preparação e volta de
max, andar, bloquear, bloquear agachado, agachar, levantar,
recuperação aérea, virar corrida, descer defesa, subir defesa,
pouso corrida e sair guarda agachado, 4 folhas chroma magenta
1600×800 3×2 da opção E + contato triplo19, conferidas uma a
uma, **nenhuma descartada**, sem aprovação do Guigo ainda.
Camiseta vermelha lisa, cargo cinza-escuro, tênis azul, cabelo
cacheado escuro, bigode/cavanhaque pequeno, judô, proporção do
Darkness, sem avental/raio azul. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao vídeo**.
Subida em bloco só depois de fechar tudo (autorizado
2026-12-28 20:13).

## Aplicação
- Mobile 0.497.0/code560: canvas 520, pés na base, cada pose
  substituindo referência repetida sem `hit=` do clip próprio
  (derivados já zerados; ver trocas-clips.json), ticks/hitboxes/
  dano intactos. Blend Mushi **0→0/912**; Mushi **456→480 poses
  novas**; mushi 966→990 sprites; zips 110 partes/10.219 (sem
  parte nova); fatorPoseMu20 1.1818f; preload só mushi; Sombra
  sem duplicar.
- 3DS 0.472.0: 24/24 em atlas novo `extra_mushi12`
  (rgba5551, frames 3386–3409, tokens FR_XMU12_00..23, dono 4),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 5202 entradas/59.020.770 bytes, sha256
  `ecfd49e4ac2d…`. Vizinhos declarados: descer_defesa no
  IDLE, subir_defesa no BLOQUEAR, sair_guarda_agachado no
  AGACHAR.
- R36S 2.360.0: 24/24 `POSE_XMU20_*` com PNG próprio em
  mushi (NPOSE 2766→2790, TEX_MAX 3185→3209, BASE_B
  2695→2719, pose só-Mushi ch=4/9, espelho Mushi 395→419),
  token trocado nos clips próprios/vizinhos declarados
  (bloquear na GUARDA_SEG_PE, bloquear agachado e sair na
  GUARDA_SEG_BAIXA, agachar no AGACHADO, descer na
  GUARDA_SAIDA, subir na GUARDA_ENTRADA_PE, pouso no FREIO),
  canvas/âncora da pose-base. Corrigidos no caminho: enum
  POSE_XP20_SAIR_GUARDA_AGACHADO_VOLTA duplicado como XA20 e
  pino do espelho Mushi 395→419.

## Ressalvas
Braços definidos em algumas; max aura/chamas nos pés; voltas
leem guarda; agachar_prep mãos baixas perto do chão;
subir_defesa_prep palmas abertas; canvas-base baixo no R36S em
bloquear/descer prep (171×244), bloquear agachado volta/
agachar volta/sair (170×204), levantar (181×171) e rec_aerea
(320×300); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante Mushi 0/912;
total dos 11: 869.

## Testes host (não é aparelho)
Frente (`testar_triplo20_mushi.py`, FALHAS 0, inclui blend 0
e total 869 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK**. Mobile sem Java/Gradle
local, captura Robolectric não rodada; contato das aplicadas
(não é captura do jogo) em
`capturas-reais/triplo20-mushi-2026-12-28/`.
Host não é aparelho.

Está em 76%, faltam 24% (recálculo é da conversa principal;
triplo19 fechou nos 11). Nada subido ainda, sem CI.
Jhonatan fora.

## Próximo
Sombra triplo20 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
