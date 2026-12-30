# Triplo23 Sombra — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `so23_*` do Sombra, preparação e volta de
dash_frente, esquiva, andar_tras, corrida_inicio_parado,
sair_guarda_agachado, descer_defesa, subir_defesa,
impacto_guarda, impacto_guarda_agachado, apanhar_aereo,
bloquear_agachado e dash_tras, 4 folhas chroma verde
1600×800 3×2 da opção D olhos vermelhos + contato
triplo22, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Capuz roxo rasgado, rosto vazio,
olhos vermelhos, garras abertas, proporção do Darkness,
nada escrito do que copiou. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao
vídeo**. Subida em bloco só depois de fechar tudo
(autorizado 2026-12-28 20:13); nada subido.

## Aplicação
- Mobile 0.531.0/code594: canvas 520, pés na base.
  Derivados já zerados: as 24 substituem referência repetida
  sem `hit=` nos clips próprios/vizinhos declarados
  (dash_frente/esquiva/sair_guarda_agachado no vizinho
  DERROTA e apanhar_aereo/dash_tras no vizinho TONTO porque
  os clips próprios esgotaram referência repetida; ver
  trocas-clips.json), ticks/hitboxes/dano intactos.
  Blend Sombra **0/672**; Sombra **528→552 poses novas**;
  sombra 1006→1030 sprites; zips 119 partes/11.035 (nova
  parte sombra15); fatorPoseSo23 1.1818f; preload só sombra;
  cópia de estilos sem duplicar.
- 3DS 0.506.0: 24/24 em atlas novo `extra_sombra17`
  (rgba5551, frames 4202–4225, tokens FR_XS17_00..23, dono 6),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 6052 entradas/67.153.534 bytes, sha256
  `9af12e473bc3…`. Clips DARK próprios esgotaram quadro
  livre sem hit: vizinho declarado
  CLIP_SOMBRA_CAIR_KO_TICK_Q (ver manifesto-3ds.json).
- R36S 2.394.0: 24/24 `POSE_XSO23_*` com PNG próprio em
  sombra (NPOSE 3582→3606, TEX_MAX 4073→4097, BASE_B
  3511→3535, pose só-Sombra ch=11), token trocado no
  vizinho declarado CLIP_GARRA_DARK3 (clips DARK próprios
  esgotados; ver manifesto-r36s.json), canvas/âncora da
  pose-base.

## Ressalvas
Braços definidos em algumas; voltas leem guarda; agachados
semelhantes entre si; apanhar_aereo diagonal; canvas-base
estreito no R36S em dash_frente_prep/andar_tras/dash_tras
(200×440) e impacto_guarda_prep/apanhar_aereo/
bloquear_agachado (199×440); ativas em slot sem `hit=`
(completam preparação/volta, não o impacto). Blend
restante 0/672; total dos 11: 247.

## Testes host (não é aparelho)
Frente (`testar_triplo23_sombra.py`, FALHAS 0, inclui blend
0 e total 247 contados), idempotência (remapear/empacotar/
atlas reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK**. Mobile sem Java/Gradle
local; contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo23-sombra-2026-12-29/`.
Host não é aparelho.

Está em 79%, faltam 21% (recálculo é da conversa principal).
Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Rafael/Gil/Jão/PV triplo23 no mesmo método, um por vez;
vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
