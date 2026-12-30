# Triplo16 PV — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `pv16_*` do PV Pvoi, preparação e volta
de entrada, taunt, idle, correr, pular, agachar, dash
frente/trás, virar, pouso, freada e guarda baixa, 4 folhas
chroma magenta 1600×800 3×2 da direção aprovada 2026-12-24
+ contato triplo15, conferidas uma a uma, **nenhuma
descartada**, sem aprovação do Guigo ainda. Magro não
musculoso, braços finos, degradê, bigode fino, cavanhaque
curto, tatuagens, corrente dourada, camiseta bege, calça
verde escura, botas pretas. Folhas geradas da direção
aprovada, **não é desenho à mão literal nem igual ao
vídeo**. **Rodada triplo16 fechada nos 11.**

## Aplicação
- Mobile 0.458.0/code521: canvas 520, pés na base, cada pose
  substituindo slot blend `pv2_b_*` sem `hit=`, ticks/hitboxes/
  dano intactos. Blend PV **174→150/942**; PV **360→384
  poses novas**; pv 658→682 sprites; zips 100 partes/9.283
  (nova parte sprites-pv-parte6); fatorPosePv1620261228
  1.1818f na cadeia após J16; preload só pv; Sombra sem
  duplicar. Vizinhos declarados em trocas-clips.json
  (idle/dash frente/freada/pouso_volta/virar/dash_tras_volta
  esgotados: sair/entrar guarda, corrida, andar fim, pouso
  andar, virar agachado, andar trás).
- 3DS 0.433.0: 24/24 em atlas novo `extra_pv8`
  (rgba5551, frames 2450–2473, tokens FR_XPV8_00..23, dono
  11), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 4227 entradas/49.451.984 bytes,
  sha256 `90ef49674925…`. Clips próprios (correr, dash trás,
  bloquear agachado) e cena de história do PV declarada
  onde os genéricos esgotaram (entrada/taunt/idle/pular/
  agachar/dash frente/virar/pouso/freada), no
  manifesto-3ds.json. **Defeito irmão corrigido:** as
  cadeias de folha/índice do atlas pulavam o trecho do
  Rafael (`extraRafael8`, frames 2378–2401 caíam no atlas
  do Gil com índice errado); restaurado e conferido.
- R36S 2.321.0: 24/24 `POSE_XPV16_*` com PNG próprio em
  paulo-vitor-pv (NPOSE 1830→1854, TEX_MAX 2153→2177 pior
  par 1854+323, BASE_B 1759→1783, pose só-PV ch=10),
  token trocado em clip próprio (taunt), genéricos DARK e
  vizinhos declarados (correr/dash frente/freada no
  CLIP_IDLE_DARK porque CORRER quebrava o ciclo de correr
  e DASH_FRENTE/FREIO esgotaram; pular no CLIP_CAIR_AR_DARK
  porque PULO_DARK esgotou; dash trás no CLIP_IDLE_DARK
  porque ASSENTA_DASHBACK esgotou; virar no
  CLIP_VIRAR_AGACHADO_DARK), canvas/âncora da pose-base.
  Pino tBloqB 15→16 (bloquear agachado +1 pose distinta).

## Blend total da rodada nos 11
Darkness 201/976, Batuta 180/928, Nuscas 225/942, Alex
217/942, Piu 162/942, Mushi 65/912, Sombra 0/672, Rafael
186/942, Gil 162/942, Jão 154/942, PV 150/942. **Total
restante: 1.702 slots derivados** (triplo16 tirou 249;
triplo15 fechou em 1.951; Sombra só tinha 9). Poses novas:
Darkness/Batuta 432 cada; outros 9, 384 cada.

## Ressalvas
Braços definidos em algumas; taunt palma aberta; idle
prep/volta parecidas; dash_tras_prep lê queda para trás;
virar_prep de costas; freada_prep lê queda para trás com
riscos de velocidade; bloquear agachado punhos no rosto;
voltas leem guarda; canvas-base baixo no R36S em
pouso (281×78, achatado), virar/bloquear_agachado_prep
(170×204) e pular (320×300); ativas em slot sem `hit=`
(completam preparação/volta, não o impacto). Blend
restante 150/942.

## Testes host (não é aparelho)
Frente (`testar_triplo16_pv.py`, FALHAS 0, inclui blend
150 contado), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK** (corrigidos no caminho:
correr/dash frente/freada fora do CORRER pelo ciclo de
correr, nos vizinhos IDLE declarados, TEX_MAX 2177 e pino
tBloqB 15→16). Mobile sem Java/Gradle local, captura
Robolectric não rodada; contato das aplicadas (não é
captura do jogo) em
`capturas-reais/triplo16-pv-2026-12-28/`. Host não é
aparelho.

Está em 72%, faltam 28% (recálculo é da conversa
principal). Nada subido, sem CI. Jhonatan fora.

## Próximo
Próximas levas um por vez; vereditos dele, voz gravada,
foto do Jhonatan, aparelho real e zerar conferindo; subida
em bloco só quando ele mandar.
