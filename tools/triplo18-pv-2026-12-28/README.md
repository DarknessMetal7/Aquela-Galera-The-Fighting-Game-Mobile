# Triplo18 PV — 2026-12-28 (local, sem subir ainda, não pronto)

24 poses novas `pv18_*` do PV Pvoi, preparação e volta
de entrada, taunt, pular, apanhar, bloquear, agachar, cair,
levantar, rolamento, esquiva, recuperação aérea e andar para
trás, 4 folhas chroma magenta 1600×800 3×2 da direção
aprovada 2026-12-24 + contato triplo17, conferidas uma a
uma, **nenhuma descartada**, sem aprovação do Guigo ainda.
Magro não musculoso, braços finos, degradê, bigode fino,
cavanhaque curto, tatuagens, corrente dourada, camiseta
bege, calça verde escura, botas pretas. Folhas geradas da
direção aprovada, **não é desenho à mão literal nem igual ao
vídeo**. Guigo autorizou subir tudo depois de fechar tudo;
nada subido nesta rodada. **Rodada triplo18 fechada nos 11.**

## Aplicação
- Mobile 0.480.0/code543: canvas 520, pés na base, cada pose
  substituindo slot blend `pv2_b_*` sem `hit=` do clip próprio
  (ver trocas-clips.json), ticks/hitboxes/dano intactos.
  Blend PV **126→102/942**; PV **408→432 poses novas**;
  pv 706→730 sprites; zips 106 partes/9.811 (sem parte nova);
  fatorPosePv18 1.1818f; preload só pv; Sombra sem duplicar.
- 3DS 0.455.0: 24/24 em atlas novo `extra_pv10`
  (rgba5551, frames 2978–3001, tokens FR_XPV10_00..23, dono
  11), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 4777 entradas/54.888.757 bytes,
  sha256 `acdab4479fdd…`. Clips próprios (apanhar, bloquear,
  cair, levantar, rolamento, esquiva, rec_aerea, andar),
  genéricos DARK declarados (entrada, taunt, agachar) e
  vizinhos próprios declarados (pular no apanhar aéreo porque
  pular/rec_aerea genéricos esgotaram; andar_tras_volta no
  correr porque andar próprio tinha 1 slot), no
  manifesto-3ds.json.
- R36S 2.343.0: 24/24 `POSE_XPV18_*` com PNG próprio em
  paulo-vitor-pv (NPOSE 2358→2382, TEX_MAX 2729→2753,
  BASE_B 2287→2311, pose só-PV ch=10), token trocado em
  clip próprio (taunt), genéricos DARK e vizinhos declarados
  (bloquear no assenta_block e esquiva no guarda_saida
  porque bloquear_baixo/virar_guarda genéricos esgotaram;
  cair no cair_chao porque o último quadro da derrota é
  pinado; levantar/rec_aerea no tonto próprio), canvas/
  âncora da pose-base. Pino tHit mantido em 20; pino
  NCHAR*NPOSE corrigido 25938→26202 no caminho.

## Blend total da rodada nos 11
Darkness 153/976, Batuta 132/928, Nuscas 177/942, Alex
169/942, Piu 114/942, Mushi 17/912, Sombra 0/672, Rafael
138/942, Gil 114/942, Jão 106/942, PV 102/942. **Total
restante: 1.222 slots derivados** (triplo18 tirou 240;
triplo17 fechou em 1.462; Sombra já estava zerado).
Poses novas: Darkness/Batuta 480 cada; outros 9, 432 cada.

## Ressalvas
Braços definidos em algumas; taunt palma aberta; voltas
leem guarda; cair_volta horizontal; rolamento_prep tuck sem
bola; esquiva_prep lê agachar; canvas-base baixo no R36S em
pular_prep (181×171), bloquear_volta/esquiva_volta
(171×244), agachar (170×204), cair_prep achatado (281×78) e
cair_volta/rolamento (320×300); ativas em slot sem `hit=`
(completam preparação/volta, não o impacto).
Blend restante 102/942.

## Testes host (não é aparelho)
Frente (`testar_triplo18_pv.py`, FALHAS 0, inclui blend
102 e total 1.222 contados), idempotência (remapear/
empacotar/atlas reaplicados sem mudança), 3DS
`check_syntax.sh` OK, R36S `make teste` headless **OK**
(corrigido no caminho: pino NCHAR*NPOSE 25938→26202, que
derrubava skin única e sombra jogável). Mobile sem
Java/Gradle local, captura Robolectric não rodada; contato
das aplicadas (não é captura do jogo) em
`capturas-reais/triplo18-pv-2026-12-28/`. Host não é
aparelho.

Está em 74%, faltam 26% (recálculo é da conversa
principal). Nada subido ainda, sem CI; subida em bloco
depois de fechar tudo, como o Guigo autorizou. Jhonatan fora.

## Próximo
Próximas levas um por vez; vereditos dele, voz gravada,
foto do Jhonatan, aparelho real e zerar conferindo; só
depois subir tudo em bloco com conferência verde.
