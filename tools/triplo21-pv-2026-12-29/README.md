# Triplo21 PV — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `pv21_*` do PV Pvoi, preparação e volta
de taunt, vitória, apanhar aéreo, tonto, cair, rolamento,
esquiva, andar para trás, impacto na guarda, impacto na
guarda agachado, derrota e sair da guarda, 4 folhas chroma
magenta 1600×800 3×2 da direção aprovada 2026-12-24 + contato
triplo20, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Magro não musculoso, braços finos,
degradê, bigode fino, cavanhaque curto, tatuagens, corrente
dourada, camiseta bege, calça verde escura, botas pretas.
Folhas geradas da direção aprovada, **não é desenho à mão
literal nem igual ao vídeo**. Subida em bloco só depois de
fechar tudo (autorizado 2026-12-28 20:13); nada subido nesta
rodada. **Rodada triplo21 fechada nos 11.**

## Aplicação
- Mobile 0.513.0/code576: canvas 520, pés na base, cada pose
  substituindo slot blend `pv2_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (vitória/tonto/cair/esquiva na
  entrada/taunt/rolamento; ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend PV **54→30/942**; PV
  **480→504 poses novas**; pv 778→802 sprites; zips 113
  partes/10.603 (nova parte7 do pv); fatorPosePv21 1.1818f;
  preload só pv; Sombra sem duplicar.
- 3DS 0.488.0: 24/24 em atlas novo `extra_pv13`
  (rgba5551, frames 3770–3793, tokens FR_XPV13_00..23, dono
  11), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 5602 entradas/62.802.909 bytes,
  sha256 `4e980cab8f03…`. Clips próprios (cair, rolamento,
  esquiva, andar_tras no dash_tras, impacto agachado,
  derrota) e vizinhos declarados onde o próprio/genérico
  esgotou (taunt na entrada, vitória/sair_guarda no levantar
  próprio, apanhar aéreo/impacto no apanhar próprio, tonto no
  genérico), no manifesto-3ds.json.
- R36S 2.376.0: 24/24 `POSE_XPV21_*` com PNG próprio em
  paulo-vitor-pv (NPOSE 3150→3174, TEX_MAX 3593→3617,
  BASE_B 3079→3103, pose só-PV ch=10), token trocado nos
  clips próprios (taunt/vitória/tonto) e vizinhos declarados
  (apanhar aéreo/rolamento no taunt próprio, cair/impacto
  agachado/derrota no tonto próprio, esquiva/andar_tras/
  impacto/sair_guarda na vitória própria), canvas/âncora da
  pose-base.

## Blend total da rodada nos 11
Darkness 81, Batuta 60, Nuscas 105, Alex 97, Piu 42,
Mushi 0, Sombra 0, Rafael 66, Gil 42, Jão 34, PV 30.
**Total restante: 557 slots derivados** (triplo21 tirou 216;
triplo20 fechou em 773; Mushi e Sombra já zerados).
Poses novas: Darkness/Batuta 552 cada; outros 9, 504 cada.

## Ressalvas
Braços definidos em algumas; voltas leem guarda; cair_volta
ajoelhado; rolamento sem bola; derrota ajoelhado; esquiva
agachada; canvas-base baixo no R36S em tonto/cair_prep/
impacto agachado/derrota (232–259×400); ativas em slot sem
`hit=` (completam preparação/volta, não o impacto). Blend
restante 30/942.

## Testes host (não é aparelho)
Frente (`testar_triplo21_pv.py`, FALHAS 0, inclui blend 30
e total 557 contados), idempotência (remapear/empacotar/
atlas reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK**. Mobile sem Java/Gradle
local; contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo21-pv-2026-12-29/`. Host não é
aparelho.

Está em 77%, faltam 23% (recálculo é da conversa principal).
Nada subido ainda, sem CI; subida em bloco depois de fechar
tudo, como o Guigo autorizou. Jhonatan fora.

## Próximo
Próximas levas um por vez; vereditos dele, voz gravada,
foto do Jhonatan, aparelho real e zerar conferindo; só
depois subir tudo em bloco com conferência verde.
