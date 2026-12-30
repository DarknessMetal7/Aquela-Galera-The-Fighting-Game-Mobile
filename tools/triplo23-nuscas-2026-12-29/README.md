# Triplo23 Nuscas — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `n23_*` do Nuscas, preparação e volta de
chute_rodado_forte, chute_aereo, soco_aereo, andar_tras,
corrida_inicio_parado, sair_guarda_agachado, descer_defesa,
subir_defesa, impacto_guarda, impacto_guarda_agachado,
apanhar_aereo e bloquear_agachado, 4 folhas chroma magenta
1600×800 3×2 da opção D + contato triplo22, conferidas uma
a uma, **nenhuma descartada**, sem aprovação do Guigo ainda.
Cabelo cacheado escuro, barba cheia, camiseta verde-oliva,
cargo preta, tênis preto/branco, magro, sem
casaco/touca/computador. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao vídeo**.
Subida em bloco só depois de fechar tudo (autorizado
2026-12-28 20:13); nada subido.

## Aplicação
- Mobile 0.527.0/code590: canvas 520, pés na base, cada pose
  substituindo slot blend `u_b_*` sem `hit=` do clip próprio
  (vizinhos declarados: chute_aereo no SOCO_AEREO,
  corrida_inicio_parado_volta no CORRIDA_INICIO,
  sair_guarda_agachado_volta e subir_defesa_volta no
  POUSO_AGACHADO, descer_defesa_volta no DESCER,
  apanhar_aereo_volta e bloquear_agachado_prep no CAIR,
  bloquear_agachado_volta no APANHAR; ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend Nuscas **81→57/942**;
  Nuscas **528→552 poses novas**; nuscas 1038→1062 sprites;
  zips 117 partes/10.939 (nova parte nuscas12);
  fatorPoseN23 1.1818f; preload só nuscas; Sombra sem duplicar.
- 3DS 0.502.0: 24/24 em atlas novo `extra_nuscas15`
  (rgba5551, frames 4106–4129, tokens FR_XN15_00..23, dono 2),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 5952 entradas/66.138.127 bytes, sha256
  `1cf6855cf652…`. Vizinhos declarados onde o clip próprio
  esgotou (impacto_guarda_prep no BLOQ_TROCA, impacto_guarda_volta,
  impacto_guarda_agachado e bloquear_agachado no IDLE; ver
  manifesto-3ds.json).
- R36S 2.390.0: 24/24 `POSE_XN23_*` com PNG próprio em
  nuscas (NPOSE 3486→3510, TEX_MAX 3977→4001, BASE_B
  3415→3439, pose só-Nuscas ch=2/9, espelho Nuscas
  467→491), token trocado nos clips próprios/vizinhos
  declarados (ver manifesto-r36s.json), canvas/âncora da
  pose-base. Corrigido no caminho: token gerado sem a
  primeira letra (pose[5:] de prefixo bt23_ herdado) —
  renomeados os 24 tokens e o script para pose[4:];
  loop de cache do teste 3174→3198 (teto exato 4001).

## Ressalvas
Braços definidos em algumas; voltas leem guarda;
soco_aereo_prep lê ativo; impacto_guarda_prep palma aberta;
agachados semelhantes entre si; canvas-base baixo no R36S em
sair_guarda_agachado/impacto_guarda_agachado_prep/
bloquear_agachado_prep/subir_defesa_volta (170×204),
impacto_guarda_prep (171×244) e apanhar_aereo_volta
(320×300); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante Nuscas
57/942; total dos 11: 289.

## Testes host (não é aparelho)
Frente (`testar_triplo23.py`, FALHAS 0, inclui blend 57 e
total 289 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK**. Mobile sem
Java/Gradle local; contato das aplicadas (não é captura do
jogo) em `capturas-reais/triplo23-nuscas-2026-12-29/`.
Host não é aparelho.

Está em 79%, faltam 21% (recálculo é da conversa principal).
Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Alex triplo23 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
