# Triplo24 Mushi — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `mu24_*` do Mushi, preparação e volta de
palma_judo, palma_baixa, rasteira_judo, avanco_agarrao,
entrada, taunt, max, andar, correr, pular, apanhar e
esquiva, 4 folhas chroma magenta 1600×800 3×2 da opção E
+ contato triplo23, conferidas uma a uma,
**nenhuma descartada**, sem aprovação do Guigo ainda.
Camiseta vermelha lisa, cargo cinza-escuro, tênis azul,
cabelo cacheado escuro, bigode/cavanhaque pequeno, judô,
proporção do Darkness, sem avental/raio azul. Folhas
geradas da referência aprovada, **não é desenho à mão
literal nem igual ao vídeo**. Subida em bloco só depois de
fechar tudo (autorizado 2026-12-28 20:13); nada subido.

## Aplicação
- Mobile 0.541.0/code604: canvas 520, pés na base, cada pose
  substituindo referência repetida sem `hit=` do clip próprio
  (derivados já zerados; entrada prep/volta no vizinho
  CLIP_TAUNT_MUSHI declarado, ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend Mushi **0→0/912**;
  Mushi **552→576 poses novas**; mushi 1062→1086 sprites;
  zips 122 partes/11.275 (sem parte nova); fatorPoseMu24
  1.1818f; preload só mushi; Sombra sem duplicar.
- 3DS 0.516.0: 24/24 em atlas novo `extra_mushi16`
  (rgba5551, frames 4442–4465, tokens FR_XMU16_00..23, dono 4),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 6302 entradas/69.466.223 bytes, sha256
  `9b9ef65f0177…`. Clips próprios declarados no
  manifesto-3ds.json (palma_judo no SOCO, palma_baixa/
  rasteira_judo no AGACHAR).
- R36S 2.404.0: 24/24 `POSE_XMU24_*` com PNG próprio em
  mushi (NPOSE 3822→3846, TEX_MAX 4337→4361, BASE_B
  3751→3775, pose só-Mushi ch=4/9, espelho Mushi 491→515),
  token trocado nos clips próprios (ver manifesto-r36s.json),
  canvas/âncora da pose-base. Corrigido no caminho: pino do
  espelho Mushi no teste variantes dash/virar (491→515),
  que derrubou o `make teste` na primeira rodada.

## Ressalvas
Braços definidos em algumas; voltas leem guarda; max com
aura amarela nos pés/mãos; apanhar_prep diagonal de palmas
abertas; taunt_prep mão aberta apontando; entrada_prep lê
passo; canvas-base baixo/estreito no R36S em palma_baixa_
volta/rasteira_judo_prep (170×204), avanco_agarrao
(171×244), esquiva (240×260) e entrada_volta (199×440);
ativas em slot sem `hit=` (completam preparação/volta, não
o impacto). Blend restante Mushi 0/912; total dos 11: 149.

## Testes host (não é aparelho)
Frente (`testar_triplo24_mushi.py`, FALHAS 0, inclui blend 0
e total 149 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK** (após corrigir o pino do
espelho). Mobile sem Java/Gradle local; contato das
aplicadas (não é captura do jogo) em
`capturas-reais/triplo24-mushi-2026-12-29/`.
Host não é aparelho.

Está em 80%, faltam 20% (recálculo é da conversa principal).
Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Sombra triplo24 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
