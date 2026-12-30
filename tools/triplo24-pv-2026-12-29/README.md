# Triplo24 PV — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `pv24_*` do PV Pvoi, preparação e volta
de soco, chute, especial, rasteira, entrada, taunt, max,
andar, correr, pular, apanhar e esquiva, 4 folhas chroma
magenta 1600×800 3×2 da direção aprovada 2026-12-24 +
contato triplo23, conferidas uma a uma, **nenhuma
descartada**, sem aprovação do Guigo ainda. Magro não
musculoso, braços finos, degradê, bigode fino, cavanhaque
curto, tatuagens, corrente dourada, camiseta bege, calça
verde escura, botas pretas. Folhas geradas da direção
aprovada, **não é desenho à mão literal nem igual ao
vídeo**. Subida em bloco só depois de fechar tudo
(autorizado 2026-12-28 20:13); nada subido nesta rodada.
**Rodada triplo24 fechada nos 11.**

## Aplicação
- Mobile 0.546.0/code609: canvas 520, pés na base, cada
  pose substituindo slot sem `hit=` do clip próprio
  (1 slot blend `pv2_b_*` + 23 referência repetida onde o
  blend do clip esgotou; ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend PV **6→5/942**
  (restante em MAX/UNICO); PV **552→576 poses novas**;
  pv 850→874 sprites; zips 122 partes/11.395 (sem parte
  nova); fatorPosePv24 1.1818f; preload só pv; Sombra
  sem duplicar.
- 3DS 0.521.0: 24/24 em atlas novo `extra_pv16`
  (rgba5551, frames 4562–4585, tokens FR_XPV16_00..23,
  dono 11), só no par solo/seleção, fallback equivalente,
  sem apagar nada; gfx.zip 6427 entradas/70.728.960
  bytes, sha256 `81ef63e60852…`. Vizinhos declarados
  CLIP_PV_CAIR_KO_TICK_Q (9) e CLIP_PV_CAIR_CHAO_TICK_Q
  (15, cair_ko esgotou quadros livres), no
  manifesto-3ds.json.
- R36S 2.409.0: 24/24 `POSE_XPV24_*` com PNG próprio em
  paulo-vitor-pv (NPOSE 3942→3966, TEX_MAX 4457→4481,
  BASE_B 3871→3895, pose só-PV ch=10), token trocado nos
  vizinhos declarados CLIP_VITORIA_PV/CLIP_TAUNT_PV/
  CLIP_ASSENTA_ESQUIVA (vitória/taunt/tonto próprios
  esgotaram), canvas/âncora da pose-base. Corrigidos no
  caminho: pasta R36S pv-sequela→paulo-vitor-pv, token
  com sublinhado duplo e âncora ch do Jão.

## Blend total da rodada nos 11
Darkness 16, Batuta 3, Nuscas 33, Alex 25, Piu 0,
Mushi 0, Sombra 0, Rafael 27, Gil 17, Jão 11, PV 5.
**Total restante: 137 slots derivados** (triplo24 tirou
86; triplo23 fechou em 223; Piu, Mushi e Sombra
zerados). Poses novas: Darkness/Batuta 624 cada; outros
9, 576 cada.

## Ressalvas
Braços definidos em algumas; voltas leem guarda;
especial/max com aura grande; taunt apontando dedo;
apanhar_prep cabeça pra trás; rasteira_prep lê ativo;
canvas-base estreito no R36S em várias (199–287×440);
ativas em slot sem `hit=` (completam preparação/volta,
não o impacto). Blend restante 5/942 em MAX/UNICO.

## Testes host (não é aparelho)
Frente (`testar_triplo24_pv.py`, FALHAS 0, inclui blend
5 e total 137 contados), idempotência (remapear/
empacotar/atlas reaplicados sem mudança), 3DS
`check_syntax.sh` OK, R36S `make teste` headless
**OK**. Mobile sem Java/Gradle local; contato das
aplicadas (não é captura do jogo) em
`capturas-reais/triplo24-pv-2026-12-29/`. Host não é
aparelho.

Está em 80%, faltam 20% (recálculo é da conversa
principal; triplo24 fechou nos 11). Nada subido ainda,
sem CI; subida em bloco depois de fechar tudo, como o
Guigo autorizou. Jhonatan fora.

## Próximo
Próximas levas um por vez; vereditos dele, voz gravada,
foto do Jhonatan, aparelho real e zerar conferindo; só
depois subir tudo em bloco com conferência verde.
