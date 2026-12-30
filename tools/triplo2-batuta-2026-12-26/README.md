# Triplo 2 do Batuta aplicado nas três versões — 2026-12-26 (LOCAL, sem subir, não pronto)

As 24 poses novas `x_*` do Batuta de
`opcoes/batuta-triplo2-2026-12-26/` (folhas geradas da folha D
aprovada, conferidas visualmente, ainda sem aprovação do Guigo)
aplicadas localmente: **Mobile 0.256.0/code319 → 0.257.0/code320**,
**3DS 0.232.0 → 0.233.0**, **R36S 2.133.0 → 2.134.0**.
**Nada subiu ao GitHub, sem CI.** Estado honesto segue
**60% / faltam 40%**: não é desenho à mão literal, não está
igual ao vídeo, falta aparelho e o Guigo ver/aprovar lado a
lado. Jhonatan fora em tudo.

## Mobile 0.257.0

- **Recorte** (`aplicar_triplo2_batuta.py`, molde da leva Darkness
  `tools/triplo2-2026-12-26/`): chroma verde amostrado dos
  cantos, componentes conectados (vizinha fundida dividida pelo
  centro mais perto), escala uniforme por folha pela pose em pé
  de referência (conteúdo → 435px; folha1 andartras_passagem,
  folha2 chute_pesado_meio, folha3 entrada_chegada, folha4
  recuo_guarda_passo; derrota_chao/esquiva_mergulho escalam pela
  referência da folha). Canvas comum altura 520, pés na base,
  24 PNGs em `app/src/main/assets/sprites/rodolpho/skin1/x_*.png`
  (Batuta 555 → 579 sprites). Contato das aplicadas conferido
  visualmente: sem fragmento de vizinha, sem halo verde.
  `x_vitoria_final` teve a altura capeada pelo canvas 520
  (punho erguido).
- **Clips** (`remapear_clips_batuta.py`, trocas em
  `trocas-clips.json`): cada `x_*` substitui UM slot blend
  `v_b_*` sem `hit=` do clip semântico, mantendo
  ticks/dx/dy/esc/rot/smear/ghost/hurt/hit. Blend nos clips do
  Batuta: **541 → 517 de 904 slots**; poses novas em tela
  363 → 387 slots (40,2% → 42,8%).
- **Sombra (decisão: NÃO duplicar):** a cópia do Sombra usa
  `def = LUTADORES[estilo]` em `criarLutador` e o desenho usa
  `defSprite = l.def` com `sombraProprio = false`; copiando o
  Batuta, `obterSprite` lê `sprites/rodolpho/skin1/x_*.png`.
  Nenhum `x_*` duplicado na pasta sombra (teste trava isso e
  confere as três linhas da prova no código).
- **fatorPose/preload:** subfunção nova `fatorPoseXB20261226`
  (23 entradas 1.1818f; `x_virar_meio` já estava em
  `fatorPoseX20261226` do Darkness com o mesmo valor — token
  igual, pasta diferente por lutador) ligada na cadeia depois
  do X e antes do `1f` final; `POSES_PRELOAD_TRIPLO2_BATUTA`
  só no ramo rodolpho do preload.
- **Versão/workflow/zips:** `VERSAO_JOGO` 0.257.0 com
  comentário da leva, gradle code320, entrada no topo do
  README; `empacotar_zips_batuta.py` acrescentou os 24 `x_*`
  em `tools/sprites-rodolpho-parte5.zip` (10.179.189 bytes),
  workflow em **55 partes / 5.539 sprites** (era 55/5.515),
  comentário Darkness 562 + Batuta 579. Backups pré-leva em
  `backups/` (MainActivity, gradle, workflow, README, zips
  rodolpho 1–5, e os das irmãs).

## 3DS 0.233.0

- Gerador `3ds/tools/gerar_triplo2_batuta_paridade_2026_12_26.py
  triplo2-3ds` (molde do gerador Darkness): cada pose entra na
  **imagem** de um slot `var`/`meio` livre da família semântica
  (Batuta: 54 var com 19 das `t_*` + 28 meio com 5 das `t_*`;
  nenhum slot das 264 `t_*` tocado), sem token/clip/tick/atlas
  novo. Escala pela fração de conteúdo, pés na base do slot;
  7 canvas alargados até 1,458x sem deformar (tonto_esquerda
  var26 1,117, tonto_direita var06 1,192, soco_baixo var12
  1,458, empurrao var39 1,029, chute_pesado var29 1,269,
  derrota_joelhos var49 1,162, esquiva_mergulho meio12 1,208 —
  e os demais fatores no manifesto). Manifesto
  `3ds/tools/triplo2-batuta-paridade-2026-12-26.json` com
  ressalvas de slot (ex.: andar trás/virar em passo de andar
  variante porque não há slot próprio livre; sísmico carga em
  idle15 porque os especial estão com `t_*`/onda).
- `gfx.zip` remontado inteiro de `gfx/`: **1.961 entradas**
  (iguais), 30.630.420 bytes (era 30.657.574), sha256
  `8765f11f…34ee`; `tools/gfx.zip.parte1/2` repartidas,
  `TAMANHO_ESPERADO`/`SHA256_ESPERADO` de
  `tools/remontar_gfx.py` atualizados, comentário de tamanho
  no workflow. Bump só `#define VERSAO_JOGO` + comentário em
  `source/main.c`; entrada no README. Atlas da captura real
  regenerado pelo `gerar_atlas.py` sem erro (comprovação/
  captura host abaixo).

## R36S 2.134.0

- Mesmo gerador `triplo2-r36s`: slot variante `_b`/`_c` livre
  da família (rodolpho segue 187 PNG, nenhum slot `t_*`
  tocado), manifesto `tools/triplo2-batuta-paridade-2026-12-26.json`
  no repo R36S com ressalvas. 7 canvas alargados (tonto_b
  1,113 → permille 1113, tonto_c 1,387 → 1387, especial2_b
  onda_disparo 1,039 → 1039, chute_b 1,014 → 1014, correr_b
  1,107 → 1107, correr_c 1,082 → 1082, bloquear_b recuo
  1,148 → 1148).
- **`LARG_POSE_LARGA` mesclada colada no `src/main.c`**
  (136 → 143 entradas, ch=1; tabela emitida em
  `larg-pose-larga-mesclada.txt` desta pasta) e assert de
  contagem do teste headless atualizado 136 → 143.
- Bump `#define VERSAO` 2.134.0 + comentário e **todos os 154
  pinos** `strcmp(VERSAO,"2.133.0")` → `"2.134.0"` (nenhum
  pino 2.133.0 sobrando). `tools/sprites-rodolpho-parte1/2.zip`
  reempacotados (114/73 PNG). README título + entrada.
  Workflow e `port.json` sem mudança de contagem.

## Trocas pose → slot/clip

| pose | Mobile (clip quadro ← slot) | 3DS slot | R36S slot |
|---|---|---|---|
| x_andartras_passagem | CLIP_ANDAR_TRAS_BATUTA q7 ← v_b_andar_andar267 | meio_batuta_09 | andar_b |
| x_andartras_calcanhar | CLIP_ANDAR_TRAS_BATUTA q11 ← v_b_andar_andar233 | meio_batuta_20 | andar2_b |
| x_tonto_esquerda | CLIP_TONTO_BATUTA q11 ← v_b_apanhar_idle33 | batuta_var26 | tonto_b |
| x_tonto_direita | CLIP_TONTO_BATUTA q19 ← v_b_apanhar_idle33 | batuta_var06 | tonto_c |
| x_tonto_cabeca_baixa | CLIP_TONTO_BATUTA q27 ← v_b_apanhar_idle33 | batuta_var28 | tonto2_b |
| x_soco_baixo_ativo | CLIP_BATUTA_SOCO_BAIXO q7 ← v_b_idle2_agachar33 | batuta_var12 | soco2_b |
| x_agarrao_fechando | CLIP_BATUTA_AGARRAO_FORTE q7 ← v_b_correr_pular33 | batuta_var40 | especial2_c |
| x_empurrao_ombro | CLIP_BATUTA_EMPURRAO_CD q8 ← v_b_correr_pular33 | batuta_var39 | especial15_c |
| x_onda_carga | CLIP_BATUTA_ONDA_GIGANTE q5 ← v_b_especial_prep_especial67 | batuta_var19 | especial_c |
| x_onda_disparo | CLIP_BATUTA_ONDA_GIGANTE q9 ← v_b_especial_prep_especial33 | batuta_var41 | especial2_b |
| x_sismico_carga | CLIP_BATUTA_PUNHO_SISMICO q3 ← v_b_especial_prep_especial33 | batuta_var11 | soco25_c |
| x_chute_pesado_meio | CLIP_BATUTA_CHUTE_PESADO q8 ← v_b_chute_prep_chute67 | batuta_var29 | chute_b |
| x_virar_meio | CLIP_VIRAR_BATUTA q3 ← v_b_idle_idle267 | batuta_var25 | virar_b |
| x_virar_costas | CLIP_VIRAR_BATUTA q4 ← v_b_idle_idle267 | batuta_var32 | virar2_b |
| x_derrota_chao | CLIP_DERROTA_BATUTA q21 ← v_b_cair_levantar33 | batuta_var00 | cair_b |
| x_derrota_joelhos | CLIP_DERROTA_BATUTA q15 ← v_b_cair_levantar33 | batuta_var49 | cair_c |
| x_entrada_chegada | CLIP_ENTRADA_BATUTA q14 ← v_b_entrada_idle33 | batuta_var27 | andar3_b |
| x_vitoria_final | CLIP_VITORIA_BATUTA q20 ← v_b_vitoria_idle33 | meio_batuta_06 | vitoria_b |
| x_correr_passagem | CLIP_CORRER_BATUTA q8 ← v_b_correr_pular67 | meio_batuta_15 | correr_b |
| x_correr_contato | CLIP_CORRER_BATUTA q11 ← v_b_correr_pular67 | meio_batuta_26 | correr_c |
| x_esquiva_mergulho | CLIP_ESQUIVA_BATUTA q13 ← v_b_cair_levantar33 | meio_batuta_12 | esquiva2_b |
| x_rolamento_inicio | CLIP_ROLAMENTO_BATUTA q5 ← v_b_pular_pular233 | batuta_var02 | esquiva_b |
| x_rolamento_fim | CLIP_ROLAMENTO_BATUTA q19 ← v_b_idle2_agachar33 | batuta_var09 | levantar_b |
| x_recuo_guarda_passo | CLIP_BATUTA_RECUO_GUARDA q8 ← v_b_idle_defender33 | meio_batuta_24 | bloquear_b |

## Contagens antes → depois

- Mobile: Batuta 555 → 579 sprites (72 poses novas distintas:
  24 `v_` + 24 `t_` + 24 `x_`; derivados em arquivo seguem 441,
  base antiga 65 + card); partes 55 → 55; total
  5.515 → 5.539; blend `v_b_*` nos clips 541 → 517/904;
  versão 0.256.0/319 → 0.257.0/320.
- 3DS: gfx 1.961 → 1.961 entradas; gfx.zip 30.657.574 →
  30.630.420 bytes; slots Batuta trocados 24 (17 var + 7
  meio), livres restantes 18 var + 16 meio; versão
  0.232.0 → 0.233.0.
- R36S: rodolpho 187 → 187 PNG; LARG_POSE_LARGA 136 → 143;
  pinos 154 trocados; versão 2.133.0 → 2.134.0.

## Ressalvas honestas

- Folhas geradas por modelo de imagem da referência aprovada,
  não desenho à mão literal, **sem aprovação do Guigo ainda**;
  fluidez só o jogo/aparelho e o olho dele provam.
- Das folhas, mantidas: `empurrao_ombro` lê ombro/cotovelo,
  não ombrada pura; `chute_pesado_meio` quase em extensão
  total e alta, não o meio dobrado; `vitoria_final` com o
  braço erguido sem tatuagem visível (a tatuagem aparece no
  outro braço) e altura capeada pelo canvas 520 no Mobile;
  `onda_carga` com esfera de energia pequena entre as palmas
  e `onda_disparo` com brilho mínimo nas mãos (ficam, não
  cobrem o corpo); andar trás só lê a direção no jogo;
  correr passagem/contato com braços na mesma fase;
  virar meio/costas silhuetas parecidas (ângulo diferente).
- Slots semânticos aproximados onde não há slot/clip próprio
  (ressalva por pose nos manifestos): andar trás e virar no
  3DS/R36S em passo de andar variante; tonto direita/cabeça
  baixa no 3DS em hit variante (só um slot tonto livre);
  soco baixo no 3DS em agachar variante e no R36S em soco
  variante; agarrão em assinatura/especial variante; sísmico
  carga no 3DS em idle variante e no R36S em soco variante;
  rolamento início em cair/esquiva variante; entrada no R36S
  em andar3_b. No Mobile, `x_soco_baixo_ativo` (pose ativa)
  entrou em slot sem `hit=` pela regra da leva.
- No R36S, slots baixos (`cair_b`/`cair_c` 174×78,
  `levantar_b` 200×171) seguem a escala do molde `t_`:
  derrota chão/joelhos e rolamento fim ocupam fração menor
  do canvas, igual ao que a leva `t_` já fazia nesses slots.
  Declarado, não corrigido por fora do pipeline.
- Capturas host não são aparelho: desempenho/toque/áudio/heap
  do Old só o aparelho e o CI provam.

## Testes host (exit codes)

- `python3 tools/testar_gate_host_2026_12_26.py` (raiz
  jogo-luta-3ds) — exit 0 (versões 0.257.0/0.233.0/2.134.0
  lidas das fontes; escada/Sombra/autosave/3 slots/narrador).
- Mobile `python3 tools/triplo2-batuta-2026-12-26/testar_triplo2_batuta.py`
  — exit 0 (24/24 nos clips, blend 541→517, canvas/pés/chroma,
  ticks/hit vs backup, zips byte a byte, workflow 55/5539,
  Sombra sem duplicar).
- Mobile `tools/captura-real/comprovacao.sh` (zera Arcade 3x,
  Robolectric; Sombra/autosave/3 slots/narrador 3/5/7+/intro
  no log, 0 erros) — exit 0, BUILD SUCCESSFUL.
- Mobile captura real cenário 2 (Usina)
  `capturas-reais/triplo2-batuta-2026-12-26/captura-real-triplo2-batuta-0.257-luta.png`
  — conferida visualmente (HUD/retratos, sem caixa preta,
  Darkness/Batuta proporcionais, Batuta correndo; corrente/
  barril pendurado perto do nome BATUTA segue defeito antigo
  do cenário).
- Mobile teste da leva anterior atualizado só nas contagens
  superadas (versão/workflow/preload) e rerodado —
  `tools/triplo2-2026-12-26/testar_triplo2.py` exit 0.
- 3DS `sh tools/check_syntax.sh` — exit 0 (warnings de stub
  pré-existentes); `python3 tools/remontar_gfx.py` — exit 0;
  `python3 tools/testar_triplo2_batuta_paridade_2026_12_26.py`
  — exit 0; `tools/testar_triplo2_paridade_2026_12_26.py` —
  exit 0; `tools/testar_triplo_paridade_2026_12_25.py` —
  exit 0 (264 intactas).
- 3DS `tools/captura-real/comprovacao.sh` — exit 0 (zera 3x,
  Sombra/autosave/slots/narrador, reabrir ok);
  `capturar.sh` — exit 0,
  `3ds/capturas-reais/2026-12-26-madrugada/2026-12-26-3ds-0.233.0-triplo2-batuta-host-darkness-batuta-q198.png`
  conferida (HUD/retratos ok, ASSALTO 1, Batuta proporcional,
  sem caixa preta).
- R36S `make teste CFLAGS=-O0` — exit 0 (TESTE HEADLESS OK,
  zera 3x); `python3 tools/testar_triplo2_batuta_paridade_2026_12_26.py`
  — exit 0 (LARG 143, pinos 154);
  `tools/testar_triplo2_paridade_2026_12_26.py` — exit 0;
  `tools/testar_triplo_paridade_2026_12_25.py` — exit 0.
- R36S `make captura-real` — exit 0,
  `capturas-reais/2026-12-26-madrugada/2026-12-26-r36s-2.134.0-triplo2-batuta-host-darkness-batuta-frame32.png`
  conferida (Usina, HUD/retratos, garra conectando,
  proporcionais, sem caixa preta).
- Geradores reaplicados: 0 slots regravados nas duas
  (idempotente por hash).
- Contatos das aplicadas (não são captura do jogo):
  `mobile/capturas-reais/triplo2-batuta-2026-12-26/contato-{batuta,3ds,r36s}-x-aplicadas.png`.

## Manifesto de subida (preparado, NÃO executado)

Subir só quando o Guigo mandar, workflow por último em cada
repo (e depois das subidas anteriores ainda locais, na ordem
das versões):

**Mobile** (Aquela-Galera-The-Fighting-Game-Mobile):
1. `app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt`
2. `app/build.gradle.kts` (0.257.0/320)
3. `tools/sprites-rodolpho-parte5.zip` (reempacotado com os
   24 `x_*`; os PNGs soltos em `app/src/main/assets/sprites/`
   não sobem, o workflow extrai dos zips)
4. `README.md` e, se quiser registro,
   `tools/triplo2-batuta-2026-12-26/` (scripts + manifestos,
   sem `backups/` grandes) e
   `capturas-reais/triplo2-batuta-2026-12-26/`
5. `.github/workflows/build.yml` (55 partes/5.539 sprites) —
   por último

**3DS** (Aquela-Galera-The-Fighting-Game-3DS):
1. `source/main.c` (0.233.0)
2. `tools/gfx.zip.parte1` + `tools/gfx.zip.parte2` (gfx.zip
   inteiro não sobe) e `tools/remontar_gfx.py`
3. `tools/gerar_triplo2_batuta_paridade_2026_12_26.py`,
   `tools/testar_triplo2_batuta_paridade_2026_12_26.py`,
   `tools/triplo2-batuta-paridade-2026-12-26.json`,
   `README.md`, captura em
   `capturas-reais/2026-12-26-madrugada/`
4. `.github/workflows/build.yml` (comentário de tamanho) —
   por último

**R36S** (Aquela-Galera-The-Fighting-Game-R36S):
1. `src/main.c` (2.134.0, LARG 143, pinos)
2. `tools/sprites-rodolpho-parte1.zip`,
   `tools/sprites-rodolpho-parte2.zip`
3. `tools/testar_triplo2_batuta_paridade_2026_12_26.py`,
   `tools/triplo2-batuta-paridade-2026-12-26.json`,
   `README.md`, captura em
   `capturas-reais/2026-12-26-madrugada/`
   (workflow/`port.json` sem mudança)

Depois de subir: esperar CI verde nas três, baixar e só então
chamar o Guigo pra testar (celular primeiro, desinstalar
antigo/instalar novo; depois 3DS/R36S). Verde não é pronto
nem igual ao vídeo.
