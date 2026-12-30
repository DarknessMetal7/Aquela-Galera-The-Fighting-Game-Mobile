# Triplo23 Mushi — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `mu23_*` do Mushi, preparação e volta de
chute_judo, chute_aereo, palma_aerea, andar_tras,
corrida_inicio_parado, sair_guarda_agachado, descer_defesa,
subir_defesa, impacto_guarda, impacto_guarda_agachado,
apanhar_aereo e bloquear_agachado, 4 folhas chroma
magenta 1600×800 3×2 da opção E + contato triplo22,
conferidas uma a uma, **nenhuma descartada**, sem aprovação
do Guigo ainda. Camiseta vermelha lisa, cargo cinza-escuro,
tênis azul, cabelo cacheado escuro, bigode/cavanhaque
pequeno, judô, proporção do Darkness, sem avental/raio azul.
Folhas geradas da referência aprovada, **não é desenho à mão
literal nem igual ao vídeo**. Subida em bloco só depois de
fechar tudo (autorizado 2026-12-28 20:13); nada subido.

## Aplicação
- Mobile 0.530.0/code593: canvas 520, pés na base, cada pose
  substituindo referência repetida sem `hit=` do clip próprio
  (derivados já zerados; andar_tras no vizinho
  CLIP_ENTRADA_MUSHI declarado, ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend Mushi **0→0/912**;
  Mushi **528→552 poses novas**; mushi 1038→1062 sprites;
  zips 118 partes/11.011 (sem parte nova); fatorPoseMu23
  1.1818f; preload só mushi; Sombra sem duplicar.
- 3DS 0.505.0: 24/24 em atlas novo `extra_mushi15`
  (rgba5551, frames 4178–4201, tokens FR_XMU15_00..23, dono 4),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 6027 entradas/66.811.549 bytes, sha256
  `f2d740b80396…`. Vizinhos declarados onde o clip próprio
  esgotou (sair_guarda_agachado_volta e impacto_guarda
  prep/volta no IDLE, BLOQUEAR/BLOQ_TROCA esgotados; ver
  manifesto-3ds.json). Corrigido no caminho: bloco residente
  do extraMushi15 que tinha entrado duplicado como Piu16
  com tamanho errado — corrigido e testado.
- R36S 2.393.0: 24/24 `POSE_XMU23_*` com PNG próprio em
  mushi (NPOSE 3558→3582, TEX_MAX 4049→4073, BASE_B
  3487→3511, pose só-Mushi ch=4/9, espelho Mushi 467→491),
  token trocado nos clips próprios (ver manifesto-r36s.json),
  canvas/âncora da pose-base. Corrigido no caminho: pino do
  espelho Mushi no teste variantes dash/virar (467→491).

## Ressalvas
Braços definidos em algumas; palma_aerea_prep no chão;
corrida_inicio_parado_prep lê corrida; impacto_guarda_prep
cobre o rosto; apanhar_aereo_prep diagonal; mãos abertas em
algumas; voltas leem guarda; agachados semelhantes entre
si; canvas-base baixo no R36S em sair_guarda_agachado/
subir_defesa_volta/impacto_guarda_agachado_prep/
bloquear_agachado_prep (170×204), impacto_guarda_volta
(171×244) e apanhar_aereo (320×300); ativas em slot sem
`hit=` (completam preparação/volta, não o impacto). Blend
restante Mushi 0/912; total dos 11: 247.

## Testes host (não é aparelho)
Frente (`testar_triplo23_mushi.py`, FALHAS 0, inclui blend 0
e total 247 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK**. Mobile sem Java/Gradle local;
contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo23-mushi-2026-12-29/`.
Host não é aparelho.

Está em 79%, faltam 21% (recálculo é da conversa principal).
Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Sombra triplo23 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
