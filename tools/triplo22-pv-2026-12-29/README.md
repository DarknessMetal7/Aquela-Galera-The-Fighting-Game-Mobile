# Triplo22 PV — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `pv22_*` do PV Pvoi, preparação e volta
de virar_defesa, cair, levantar, tonto, virar_agachado,
pouso, pouso_corrida, pouso_andar, pouso_agachado,
entrar_guarda, sair_guarda_passo e
entrar_guarda_agachado, 4 folhas chroma magenta 1600×800
3×2 da direção aprovada 2026-12-24 + contato triplo21,
conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Magro não musculoso, braços
finos, degradê, bigode fino, cavanhaque curto, tatuagens,
corrente dourada, camiseta bege, calça verde escura,
botas pretas. Folhas geradas da direção aprovada, **não é
desenho à mão literal nem igual ao vídeo**. Subida em
bloco só depois de fechar tudo (autorizado 2026-12-28
20:13); nada subido nesta rodada. **Rodada triplo22
fechada nos 11.**

## Aplicação
- Mobile 0.524.0/code587: canvas 520, pés na base, cada
  pose substituindo slot blend `pv2_b_*` sem `hit=` do
  clip próprio (pouso_corrida/pouso_andar) ou vizinho
  declarado onde o blend restante estava (derrota,
  pouso_agachado, entrar/sair guarda agachado,
  bloquear/impacto guarda agachado, descer/subir defesa,
  andar_fim, MAX; ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend PV **30→6/942**;
  PV **504→528 poses novas**; pv 802→826 sprites; zips
  116 partes/10.867 (sem parte nova); fatorPosePv22
  1.1818f; preload só pv; Sombra sem duplicar.
- 3DS 0.499.0: 24/24 em atlas novo `extra_pv14`
  (rgba5551, frames 4034–4057, tokens FR_XPV14_00..23,
  dono 11), só no par solo/seleção, fallback equivalente,
  sem apagar nada; gfx.zip 5877 entradas/65.408.425
  bytes, sha256 `3024e831394c…`. Clips próprios (cair,
  tonto, virar_agachado, pouso no cair_chao próprio,
  pouso_agachado/entrar agachado no apanhar agachado
  próprio, sair passo na esquiva própria) e vizinhos
  declarados onde o próprio/genérico esgotou
  (virar_defesa/entrar_guarda no cair_ko genérico,
  levantar no cair_chao próprio — levantar próprio
  esgotado), no manifesto-3ds.json.
- R36S 2.387.0: 24/24 `POSE_XPV22_*` com PNG próprio em
  paulo-vitor-pv (NPOSE 3414→3438, TEX_MAX 3881→3905,
  BASE_B 3343→3367, pose só-PV ch=10), token trocado nos
  clips próprios (taunt/vitória/tonto) e vizinhos
  declarados (pouso_corrida/pouso_andar no chute
  genérico), canvas/âncora da pose-base.

## Blend total da rodada nos 11
Darkness 57, Batuta 36, Nuscas 81, Alex 73, Piu 18,
Mushi 0, Sombra 0, Rafael 42, Gil 27, Jão 21, PV 6.
**Total restante: 361 slots derivados** (triplo22 tirou
196; triplo21 fechou em 557; Mushi e Sombra já zerados).
Poses novas: Darkness/Batuta 576 cada; outros 9, 528
cada.

## Ressalvas
Braços definidos em algumas; voltas leem guarda; cair
ajoelhado; tonto mão na cabeça; pouso_corrida no ar;
folha3 veio com as células de pouso_andar_volta e
pouso_agachado_prep trocadas na geração — rotuladas pela
pose real; canvas-base baixo no R36S em cair/tonto
(232–259×400) e pouso_corrida/andar (303×383); ativas em
slot sem `hit=` (completam preparação/volta, não o
impacto). Blend restante 6/942.

## Testes host (não é aparelho)
Frente (`testar_triplo22_pv.py`, FALHAS 0, inclui blend 6
e total 361 contados), idempotência (remapear/empacotar/
atlas reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK** (corrigidos no caminho:
token R36S com sublinhado duplo renomeado, clip levantar
3DS esgotado foi pro cair_chao próprio, entrar agachado
foi pro apanhar agachado próprio). Mobile sem Java/Gradle
local; contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo22-pv-2026-12-29/`. Host não é
aparelho.

Está em 78%, faltam 22% (recálculo é da conversa
principal; triplo22 fechou nos 11). Nada subido ainda,
sem CI; subida em bloco depois de fechar tudo, como o
Guigo autorizou. Jhonatan fora.

## Próximo
Próximas levas um por vez; vereditos dele, voz gravada,
foto do Jhonatan, aparelho real e zerar conferindo; só
depois subir tudo em bloco com conferência verde.
