# Triplo23 Alex — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `a23_*` do Alex, preparação e volta de
avanco_baixo_forte, chute_aereo, soco_aereo, andar_tras,
corrida_inicio_parado, sair_guarda_agachado, descer_defesa,
subir_defesa, impacto_guarda, impacto_guarda_agachado,
apanhar_aereo e bloquear_agachado, 4 folhas chroma magenta
1600×800 3×2 da opção D + contato triplo22, conferidas uma
a uma, **nenhuma descartada**, sem aprovação do Guigo ainda.
Careca, bandana azul royal, camiseta preta, cargo azul royal,
munhequeiras pretas, não musculoso. Folhas geradas da
referência aprovada, **não é desenho à mão literal nem igual
ao vídeo**. Subida em bloco só depois de fechar tudo
(autorizado 2026-12-28 20:13); nada subido.

## Aplicação
- Mobile 0.528.0/code591: canvas 520, pés na base, cada pose
  substituindo slot blend `a_b_*` sem `hit=` do clip próprio
  (vizinhos declarados: chute_aereo no SOCO_AEREO,
  corrida_inicio_parado_volta no CORRIDA_INICIO,
  descer_defesa_volta no DESCER, subir_defesa_volta no
  POUSO_AGACHADO, impacto_guarda_prep no VIRAR_DEFESA,
  impacto_guarda_volta/apanhar_aereo_volta/
  bloquear_agachado_volta no CAIR; ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend Alex **73→49/942**;
  Alex **528→552 poses novas**; alex 1044→1068 sprites;
  zips 117 partes/10.963 (sem parte nova);
  fatorPoseA23 1.1818f; preload só alex; Sombra sem duplicar.
- 3DS 0.503.0: 24/24 em atlas novo `extra_alex16`
  (rgba5551, frames 4130–4153, tokens FR_XA16_00..23, dono 5),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 5977 entradas/66.373.397 bytes, sha256
  `dde71dcbc9af…`. Vizinhos declarados onde o clip próprio
  esgotou (avanco_baixo_forte no CHUTE, soco_aereo no PULAR,
  impacto_guarda/impacto_guarda_agachado/bloquear_agachado
  no IDLE; ver manifesto-3ds.json).
- R36S 2.391.0: 24/24 `POSE_XA23_*` com PNG próprio em
  alex (NPOSE 3510→3534, TEX_MAX 4001→4025, BASE_B
  3439→3463, pose só-Alex ch=5/9, espelho Alex
  467→491), token trocado nos clips próprios/vizinhos
  declarados (ver manifesto-r36s.json), canvas/âncora da
  pose-base.

## Ressalvas
Braços definidos em algumas; sorriso largo; voltas leem
guarda; agachados semelhantes entre si; canvas-base baixo
no R36S em avanco_baixo_forte/sair_guarda_agachado/
subir_defesa_volta/impacto_guarda_agachado_prep/
bloquear_agachado_prep (170×204), impacto_guarda_prep
(171×244) e apanhar_aereo (320×300); ativas em slot sem
`hit=` (completam preparação/volta, não o impacto). Blend
restante Alex 49/942; total dos 11: 265.

## Testes host (não é aparelho)
Frente (`testar_triplo23.py`, FALHAS 0, inclui blend 49 e
total 265 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK**. Mobile sem
Java/Gradle local; contato das aplicadas (não é captura do
jogo) em `capturas-reais/triplo23-alex-2026-12-29/`.
Host não é aparelho.

Está em 79%, faltam 21% (recálculo é da conversa principal).
Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Piu triplo23 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
