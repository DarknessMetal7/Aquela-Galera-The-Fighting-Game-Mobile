# Triplo25 Mushi — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `mu25_*` do Mushi, meio/saída/subida/descida de
palma_judo, palma_baixa, rasteira_judo, avanco_agarrao,
chute_judo, palma_aerea, apanhar, tonto, cair, rec_aerea,
virar_agachado, pouso_andar, pouso_agachado, corrida_inicio,
andar_tras, impacto_guarda_agachado, derrota e esquiva,
4 folhas chroma magenta 1600×800 3×2 da opção E + contato
triplo24, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Camiseta vermelha lisa, cargo
cinza-escuro, tênis azul, cabelo cacheado escuro,
bigode/cavanhaque pequeno, judô, proporção do Darkness, sem
avental/raio azul. Folhas geradas da referência aprovada,
**não é desenho à mão literal nem igual ao vídeo**. Subida em
bloco só depois de fechar tudo (autorizado 2026-12-28 20:13);
nada subido.

## Aplicação
- Mobile 0.552.0/code615: canvas 520, pés na base, cada pose
  substituindo referência repetida sem `hit=` do clip próprio
  (derivados já zerados; corrida_inicio/andar_tras no vizinho
  CLIP_TAUNT_MUSHI declarado, ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend Mushi **0→0/912**;
  Mushi **576→600 poses novas**; mushi 1086→1110 sprites;
  zips 124 partes/11.539 (sem parte nova); fatorPoseMu25
  1.1818f; preload só mushi; Sombra sem duplicar.
- 3DS 0.527.0: 24/24 em atlas novo `extra_mushi17`
  (rgba5551, frames 4706–4729, tokens FR_XMU17_00..23, dono 4),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 6577 entradas/72.099.704 bytes, sha256
  `af8807a36d20…`. Vizinhos declarados no manifesto-3ds.json:
  palma_judo/rasteira_saida no IDLE (SOCO/AGACHAR esgotaram),
  pouso no PULAR (POUSO esgotou).
- R36S 2.415.0: 24/24 `POSE_XMU25_*` com PNG próprio em
  mushi (NPOSE 4086→4110, TEX_MAX 4625→4649, BASE_B
  4015→4039, pose só-Mushi ch=4/9, espelho Mushi 515→539),
  token trocado nos clips próprios (ver manifesto-r36s.json),
  canvas/âncora da pose-base. Corrigidos no caminho: token
  com sublinhado duplo e pino do espelho Mushi 515→539 no
  teste variantes dash/virar, que derrubou o `make teste`.

## Ressalvas
Braços definidos em algumas; saídas leem guarda; cair
horizontal; tonto mão na cabeça; apanhar cabeça pra trás;
esquiva engatinhando sem bola; palma_aerea_subida braço alto;
canvas-base baixo/estreito no R36S em agachados (170×204),
agarrao (171×244), esquiva (240×260), derrota (281×78) e
cair/rec_aerea (320×300); ativas em slot sem `hit=` (completam
meio/saída, não o impacto). Blend restante Mushi 0/912;
total dos 11: 70.

## Testes host (não é aparelho)
Frente (`testar_triplo25_mushi.py`, FALHAS 0, inclui blend 0
e total 70 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK** (após corrigir o pino do
espelho). Mobile sem Java/Gradle local; contato das
aplicadas (não é captura do jogo) em
`capturas-reais/triplo25-mushi-2026-12-29/`.
Host não é aparelho.

Está em 81%, faltam 19% (recálculo é da conversa principal).
Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Sombra triplo25 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
