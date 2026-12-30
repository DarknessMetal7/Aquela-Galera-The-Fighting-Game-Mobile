# Triplo23 PV — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `pv23_*` do PV Pvoi, preparação e volta
de chute_forte, chute_aereo, soco_aereo, andar_tras,
corrida_inicio_parado, sair_guarda_agachado, descer_defesa,
subir_defesa, impacto_guarda, impacto_guarda_agachado,
apanhar_aereo e bloquear_agachado, 4 folhas chroma magenta
1600×800 3×2 da direção aprovada 2026-12-24 + contato
triplo22, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Magro não musculoso, braços
finos, degradê, bigode fino, cavanhaque curto, tatuagens,
corrente dourada, camiseta bege, calça verde escura,
botas pretas. Folhas geradas da direção aprovada, **não é
desenho à mão literal nem igual ao vídeo**. Subida em
bloco só depois de fechar tudo (autorizado 2026-12-28
20:13); nada subido nesta rodada. **Rodada triplo23
fechada nos 11.**

## Aplicação
- Mobile 0.535.0/code598: canvas 520, pés na base, cada
  pose substituindo referência repetida sem `hit=` do clip
  próprio (ver trocas-clips.json), ticks/hitboxes/dano
  intactos. Blend PV **6→6/942** (blend restante está em
  MAX/UNICO, fora dos clips desta leva; declarado); PV
  **528→552 poses novas**; pv 826→850 sprites; zips 121
  partes/11.131 (sem parte nova); fatorPosePv23 1.1818f;
  preload só pv; Sombra sem duplicar.
- 3DS 0.510.0: 24/24 em atlas novo `extra_pv15`
  (rgba5551, frames 4298–4321, tokens FR_XPV15_00..23,
  dono 11), só no par solo/seleção, fallback equivalente,
  sem apagar nada; gfx.zip 6152 entradas/67.991.586
  bytes, sha256 `21bb4c2a821a…`. Vizinho declarado
  CLIP_PV_CAIR_KO_TICK_Q em todas, no manifesto-3ds.json.
- R36S 2.398.0: 24/24 `POSE_XPV23_*` com PNG próprio em
  paulo-vitor-pv (NPOSE 3678→3702, TEX_MAX 4169→4193,
  BASE_B 3607→3631, pose só-PV ch=10), token trocado nos
  clips vitória/taunt/tonto próprios declarados,
  canvas/âncora da pose-base.

## Blend total da rodada nos 11
Darkness 33, Batuta 12, Nuscas 57, Alex 49, Piu 0,
Mushi 0, Sombra 0, Rafael 33, Gil 20, Jão 13, PV 6.
**Total restante: 223 slots derivados** (triplo23 tirou
138; triplo22 fechou em 361; Piu, Mushi e Sombra
zerados). Poses novas: Darkness/Batuta 600 cada; outros
9, 552 cada.

## Ressalvas
Braços definidos em algumas; voltas leem guarda; aéreos
no ar; apanhar_aereo diagonal/horizontal; folha4 veio
4+2 e foi rearranjada pra grade 3×2 sem redesenhar;
canvas-base estreito/baixo no R36S em várias
(199–287×440, impacto/apanhar volta 259×400); ativas em
slot sem `hit=` (completam preparação/volta, não o
impacto). Blend restante 6/942 em MAX/UNICO.

## Testes host (não é aparelho)
Frente (`testar_triplo23_pv.py`, FALHAS 0, inclui blend
6 e total 223 contados), idempotência (remapear/
empacotar/atlas reaplicados sem mudança), 3DS
`check_syntax.sh` OK, R36S `make teste` headless **OK**.
Mobile sem Java/Gradle local; contato das aplicadas (não
é captura do jogo) em
`capturas-reais/triplo23-pv-2026-12-29/`. Host não é
aparelho.

Está em 79%, faltam 21% (recálculo é da conversa
principal; triplo23 fechou nos 11). Nada subido ainda,
sem CI; subida em bloco depois de fechar tudo, como o
Guigo autorizou. Jhonatan fora.

## Próximo
Próximas levas um por vez; vereditos dele, voz gravada,
foto do Jhonatan, aparelho real e zerar conferindo; só
depois subir tudo em bloco com conferência verde.
