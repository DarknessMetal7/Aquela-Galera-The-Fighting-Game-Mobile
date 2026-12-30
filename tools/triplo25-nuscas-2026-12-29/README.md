# Triplo25 Nuscas — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `n25_*` do Nuscas: meio/saída/volta de
giro_troca_lado, giro_muda_lado, soco_baixo, rasteira, tonto,
rolamento, rec_aerea, virar_defesa, virar_corrida, pouso_andar,
andar_fim, corrida_inicio, andar_tras, impacto_guarda_agachado
e derrota, 4 folhas chroma magenta 1600×800 3×2 da opção D +
contato triplo24, conferidas uma a uma, **nenhuma descartada**,
sem aprovação do Guigo ainda. Cabelo cacheado escuro, barba
cheia, camiseta verde-oliva, cargo preta, tênis preto/branco,
magro, sem casaco/touca/computador. Folhas geradas da
referência aprovada, **não é desenho à mão literal nem igual
ao vídeo**. Subida em bloco só depois de fechar tudo
(autorizado 2026-12-28 20:13); nada subido.

## Aplicação
- Mobile 0.549.0/code612: canvas 520, pés na base, cada pose
  substituindo slot blend `u_b_*` sem `hit=` do clip próprio
  (24/24 slots blend, nenhum vizinho; ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend Nuscas **33→9/942**;
  total dos 11 **118→94**; Nuscas **576→600 poses novas**;
  nuscas 1086→1110 sprites; zips 123 partes/11.467 (sem parte
  nova); fatorPoseN25 1.1818f; preload só nuscas; Sombra sem
  duplicar.
- 3DS 0.524.0: 24/24 em atlas novo `extra_nuscas17`
  (rgba5551, frames 4634–4657, tokens FR_XN17_00..23, dono 2),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 6502 entradas/71.466.277 bytes, sha256
  `e990b2546715…`. Clips próprios/vizinhos declarados (giros
  no GIRO, virar_defesa no VIRAR, andar_fim/andar_tras no
  ANDAR, corrida_inicio no CORRER, impacto no
  BLOQUEAR_AGACH, derrota no CAIR_KO; ver manifesto-3ds.json).
- R36S 2.412.0: 24/24 `POSE_XN25_*` com PNG próprio em
  nuscas (NPOSE 4014→4038, TEX_MAX 4553→4577, BASE_B
  3943→3967, pose só-Nuscas ch=2/9, espelho Nuscas 515→539),
  token trocado nos clips próprios/vizinhos declarados
  (ver manifesto-r36s.json), canvas/âncora da pose-base.

## Ressalvas
Braços definidos em algumas; giros com perna alta leem ativo;
voltas leem guarda; rasteira_volta agachada no ar;
rolamento_meio mão no chão sem bola; tonto sem espiral;
canvas-base baixo/estreito no R36S em soco_baixo/rasteira/
pouso/impacto (170×204), virar_defesa (171×244), rolamento
(240×260) e derrota_meio (281×78); ativas em slot sem `hit=`
(completam meio/saída, não o impacto). Blend restante Nuscas
9/942; total dos 11: 94.

## Testes host (não é aparelho)
Frente (`testar_triplo25.py`, FALHAS 0, inclui blend 9 e
total 94 contados e cadeias dono/atlas/índice),
idempotência (remapear/empacotar/atlas reaplicados sem
mudança), 3DS `check_syntax.sh` OK, R36S `make teste`
headless **OK**. Mobile sem Java/Gradle local; contato das
aplicadas (não é captura do jogo) em
`capturas-reais/triplo25-nuscas-2026-12-29/`.
Host não é aparelho.

Está em 81%, faltam 19% (recálculo é da conversa principal).
Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Alex triplo25 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
