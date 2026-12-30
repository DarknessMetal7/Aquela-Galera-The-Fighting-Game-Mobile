# Triplo23 Gil — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `gl23_*` do Gil Kurtinho, preparação e volta
de chute_forte, chute_aereo, soco_aereo, andar_tras,
corrida_inicio_parado, sair_guarda_agachado, descer_defesa,
subir_defesa, impacto_guarda, impacto_guarda_agachado,
apanhar_aereo e bloquear_agachado, 4 folhas chroma magenta
1600×800 3×2 da direção aprovada 2026-12-24 + contato
triplo22, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Cabelão castanho ondulado até os
ombros, bigode/cavanhaque/barba curta, tatuagens, camiseta
cinza-escuro, corrente prateada, cargo preta, magro,
proporção do Darkness. Folhas geradas da referência aprovada,
**não é desenho à mão literal nem igual ao vídeo**. Subida em
bloco só depois de fechar tudo (autorizado 2026-12-28 20:13).

## Aplicação
- Mobile 0.533.0/code596: canvas 520, pés na base, cada pose
  substituindo slot sem `hit=` do clip próprio (7 slots blend
  `g2_b_*` + 17 referência repetida onde o blend do clip
  esgotou; ver trocas-clips.json), ticks/hitboxes/dano
  intactos. Blend Gil **27→20/942**; Gil **528→552 poses
  novas**; gil 826→850 sprites; zips 121 partes/11.083 (nova
  parte gil8); fatorPoseGl23 1.1818f; preload só gil; Sombra
  sem duplicar.
- 3DS 0.508.0: 24/24 em atlas novo `extra_gil15`
  (rgba5551, frames 4250–4273, tokens FR_XG15_00..23, dono
  10), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 6102 entradas/67.588.994 bytes,
  sha256 `6cb3e262e326…`. Vizinho declarado
  CLIP_GIL_CAIR_KO_TICK_Q onde clip próprio/genérico esgotou
  (chute forte/aéreos/andar trás/sair agachado/descer/subir/
  impactos/bloquear e apanhar_aereo_volta), corrida e
  apanhar_aereo_prep próprios, no manifesto-3ds.json.
- R36S 2.396.0: 24/24 `POSE_XGL23_*` com PNG próprio em
  gil-marvila (NPOSE 3630→3654, TEX_MAX 4121→4145,
  BASE_B 3559→3583, pose só-Gil ch=9), token trocado nos
  clips próprios/vizinhos declarados (vitória própria onde
  chute vizinho esgotou e bloquear_agachado_volta porque
  taunt esgotou, taunt próprio nos agachados/corrida, tonto
  próprio nos impactos/apanhar), canvas/âncora da pose-base.

## Ressalvas
Braços definidos em algumas; voltas leem guarda;
impacto_guarda_prep cabeça pra trás; apanhar_aereo diagonal;
aéreos no ar; canvas-base estreito no R36S em
chute_aereo_prep/corrida/impacto agachado (199–200×440) e
baixo em impacto_guarda (257×400); ativas em slot sem
`hit=` (completam preparação/volta, não o impacto).
Blend restante 20/942; total dos 11: 231.

## Testes host (não é aparelho)
Frente (`testar_triplo23_gil.py`, FALHAS 0, inclui blend
20 e total 231 contados), idempotência (remapear/empacotar/
atlas reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK** (corrigido no caminho:
pino ultima do preload 3629→3653). Mobile sem Java/Gradle
local; contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo23-gil-2026-12-29/`. Host não é
aparelho.

Está em 79%, faltam 21% (recálculo é da conversa principal).
Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Jão/PV triplo23 no mesmo método, um por vez; vereditos
dele, voz gravada, foto do Jhonatan, aparelho real e zerar
conferindo; só depois subir tudo em bloco com conferência
verde.
