# Triplo23 Rafael — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `rf23_*` do Rafael Magrão, preparação e volta
de chute_forte, chute_aereo, soco_aereo, andar_tras,
corrida_inicio_parado, sair_guarda_agachado, descer_defesa,
subir_defesa, impacto_guarda, impacto_guarda_agachado,
apanhar_aereo e bloquear_agachado, 4 folhas chroma magenta
1600×800 3×2 da direção aprovada 2026-12-24 + contato
triplo22, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Magrão, braços finos, topo
descolorido, bigode fino + faixa no queixo, piercing, faixa
vermelha na cintura, cambaleando estilo Chin, proporção do
Darkness. Folhas geradas da referência aprovada, **não é
desenho à mão literal nem igual ao vídeo**. Subida em bloco
só depois de fechar tudo (autorizado 2026-12-28 20:13).

## Aplicação
- Mobile 0.532.0/code595: canvas 520, pés na base, cada pose
  substituindo slot sem `hit=` do clip próprio (9 slots blend
  `r2_b_*` + 15 referência repetida onde o blend do clip
  esgotou; corrida volta no vizinho entrada declarado; ver
  trocas-clips.json), ticks/hitboxes/dano intactos. Blend
  Rafael **42→33/942**; Rafael **528→552 poses novas**;
  rafael 826→850 sprites; zips 120 partes/11.059 (nova parte
  rafael8); fatorPoseRf23 1.1818f; preload só rafael; Sombra
  sem duplicar.
- 3DS 0.507.0: 24/24 em atlas novo `extra_rafael15`
  (rgba5551, frames 4226–4249, tokens FR_XR15_00..23, dono
  9), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 6077 entradas/67.374.250 bytes,
  sha256 `ffd224cef4b1…`. Vizinho declarado
  CLIP_RAFAEL_CAIR_KO_TICK_Q onde clip próprio/genérico
  esgotou (chute forte/aéreos/andar trás/sair agachado/
  descer/subir/impactos/bloquear), corrida e apanhar aéreo
  próprios, no manifesto-3ds.json.
- R36S 2.395.0: 24/24 `POSE_XRF23_*` com PNG próprio em
  rafael-nazario (NPOSE 3606→3630, TEX_MAX 4097→4121,
  BASE_B 3535→3559, pose só-Rafael ch=8/9), token trocado
  nos clips próprios/vizinhos declarados (vitória própria
  onde chute vizinho esgotou, taunt próprio nos agachados/
  corrida, tonto próprio nos impactos/apanhar),
  canvas/âncora da pose-base.

## Ressalvas
Braços definidos em algumas; cabeça inclinada pra trás em
várias; folha1 camisa clara e demais regata escura; voltas
leem guarda/cambaleio; aéreos no ar; canvas-base estreito
no R36S em chute_aereo_prep/bloquear_agachado_prep
(199×440); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante 33/942;
total dos 11: 238.

## Testes host (não é aparelho)
Frente (`testar_triplo23_rafael.py`, FALHAS 0, inclui blend
33 e total 238 contados), idempotência (remapear/empacotar/
atlas reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK**. Mobile sem Java/Gradle
local; contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo23-rafael-2026-12-29/`.
Host não é aparelho.

Está em 79%, faltam 21% (recálculo é da conversa principal).
Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Gil/Jão/PV triplo23 no mesmo método, um por vez; vereditos
dele, voz gravada, foto do Jhonatan, aparelho real e zerar
conferindo; só depois subir tudo em bloco com conferência
verde.
