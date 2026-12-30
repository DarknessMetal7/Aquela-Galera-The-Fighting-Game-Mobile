# Triplo20 PV — 2026-12-28 (local, sem subir ainda, não pronto)

24 poses novas `pv20_*` do PV Pvoi, preparação e volta
de max, andar, bloquear, bloquear agachado, agachar, levantar,
recuperação aérea, virar corrida, descer defesa, subir defesa,
pouso corrida e sair guarda agachado, 4 folhas chroma magenta
1600×800 3×2 da direção aprovada 2026-12-24 + contato
triplo19, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Magro não musculoso, braços finos,
degradê, bigode fino, cavanhaque curto, tatuagens, corrente
dourada, camiseta bege, calça verde escura, botas pretas.
Folhas geradas da direção aprovada, **não é desenho à mão
literal nem igual ao vídeo**. Subida em bloco só depois de
fechar tudo (autorizado 2026-12-28 20:13); nada subido nesta
rodada. **Rodada triplo20 fechada nos 11.**

## Aplicação
- Mobile 0.502.0/code565: canvas 520, pés na base, cada pose
  substituindo slot blend `pv2_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (bloquear/agachar_volta/virar_volta na
  vitória porque bloquear próprio esgotou; ver
  trocas-clips.json), ticks/hitboxes/dano intactos. Blend PV
  **78→54/942**; PV **456→480 poses novas**; pv 754→778
  sprites; zips 111 partes/10.339 (sem parte nova);
  fatorPosePv20 1.1818f; preload só pv; Sombra sem duplicar.
- 3DS 0.477.0: 24/24 em atlas novo `extra_pv12`
  (rgba5551, frames 3506–3529, tokens FR_XPV12_00..23, dono
  11), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 5327 entradas/60.239.532 bytes,
  sha256 `d541973941b4…`. Clips próprios (bloquear agachado,
  levantar, virar/pouso na esquiva própria, sair no apanhar
  agachado próprio — genérico DARK esgotou, corrigido no
  caminho) e genéricos DARK declarados onde o próprio não
  existe/esgotou (max/andar na entrada, bloquear/descer/subir
  no idle, agachar no apanh_agach, rec_aerea no apanh_ar),
  no manifesto-3ds.json.
- R36S 2.365.0: 24/24 `POSE_XPV20_*` com PNG próprio em
  paulo-vitor-pv (NPOSE 2886→2910, TEX_MAX 3305→3329,
  BASE_B 2815→2839, pose só-PV ch=10), token trocado nos
  vizinhos declarados (max/andar/bloquear/virar/subir/pouso
  no taunt próprio — andar fora do ciclo de andar —,
  bloquear agachado/sair no apanhar_baixo, agachar/rec_aerea/
  descer no tonto próprio, levantar na vitória própria),
  canvas/âncora da pose-base.

## Blend total da rodada nos 11
Darkness 105, Batuta 84, Nuscas 129, Alex 121, Piu 66,
Mushi 0, Sombra 0, Rafael 90, Gil 66, Jão 58, PV 54.
**Total restante: 773 slots derivados** (triplo20 tirou 216;
triplo19 fechou em 989; Mushi e Sombra já zerados).
Poses novas: Darkness/Batuta 528 cada; outros 9, 480 cada.

## Ressalvas
Braços definidos em algumas; max com chama grande; voltas
leem guarda; rec_aerea_prep horizontal de costas;
levantar_prep mão no chão; subir/descer de frente em
algumas; canvas-base baixo no R36S em bloquear
agachado_prep/sair_prep (170×204), bloquear
agachado_volta/sair_volta (327×360) e agachar/rec_aerea/
descer (232–259×400/440); ativas em slot sem `hit=`
(completam preparação/volta, não o impacto). Blend
restante 54/942.

## Testes host (não é aparelho)
Frente (`testar_triplo20_pv.py`, FALHAS 0, inclui blend 54
e total 773 contados), idempotência (remapear/empacotar/
atlas reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK**. Mobile sem Java/Gradle
local, captura Robolectric não rodada; contato das
aplicadas (não é captura do jogo) em
`capturas-reais/triplo20-pv-2026-12-28/`. Host não é
aparelho.

Está em 76%, faltam 24% (recálculo é da conversa principal).
Nada subido ainda, sem CI; subida em bloco depois de fechar
tudo, como o Guigo autorizou. Jhonatan fora.

## Próximo
Próximas levas um por vez; vereditos dele, voz gravada,
foto do Jhonatan, aparelho real e zerar conferindo; só
depois subir tudo em bloco com conferência verde.
