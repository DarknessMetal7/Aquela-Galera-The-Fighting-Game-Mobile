# Triplo 2 do Darkness aplicado nas três versões — 2026-12-26 (LOCAL, sem subir, não pronto)

As 24 poses novas `x_*` do Darkness de
`opcoes/darkness-triplo2-2026-12-26/` (folhas geradas da opção D,
conferidas visualmente, ainda sem aprovação do Guigo) aplicadas
localmente: **Mobile 0.255.0/code318 → 0.256.0/code319**,
**3DS 0.231.0 → 0.232.0**, **R36S 2.132.0 → 2.133.0**.
**Nada subiu ao GitHub, sem CI.** Estado honesto segue
**60% / faltam 40%**: não é desenho à mão literal, não está
igual ao vídeo, falta aparelho e o Guigo ver/aprovar lado a
lado. Jhonatan fora em tudo.

## Mobile 0.256.0

- **Recorte** (`aplicar_triplo2.py`, molde
  `tools/triplo-2026-12-25/`): chroma verde amostrado dos
  cantos, componentes conectados (vizinha fundida dividida pelo
  centro mais perto), escala uniforme por folha pela pose em pé
  de referência (conteúdo → 435px; folha1 virar_meio, folha2
  chute_recupera, folha3 garras_cruzadas_fim, folha4 idle_peso;
  aéreas/deitadas escalam pela referência da folha). Canvas
  comum altura 520, pés na base, 24 PNGs em
  `app/src/main/assets/sprites/guigo/skin1/x_*.png`
  (Darkness 538 → 562 sprites). Contato das aplicadas conferido
  visualmente: sem fragmento de vizinha, sem halo verde.
- **Clips** (`remapear_clips.py`, trocas em `trocas-clips.json`):
  cada `x_*` substitui UM slot blend `w_b_*` sem `hit=` do clip
  semântico, mantendo ticks/dx/dy/esc/rot/smear/ghost/hurt/hit.
  Ressalvas: `x_apanhar_agachado` no clip de apanhar (sem clip
  de apanhar agachado) e `x_chute_recupera` na garra larga
  (Darkness sem clip de chute, precedente `t_chute_alto`).
- **Sombra (decisão: NÃO duplicar):** a cópia do Sombra usa
  `def = LUTADORES[estilo]` em `criarLutador` e o desenho usa
  `defSprite = l.def` com `sombraProprio = false`; copiando o
  Darkness, `obterSprite` lê `sprites/guigo/skin1/x_*.png`.
  Sem risco de procurar em `sprites/sombra/skin1/x_*`; nenhum
  `x_*` duplicado na pasta sombra (teste trava isso).
- **fatorPose/preload:** subfunção nova `fatorPoseX20261226`
  (24 entradas 1.1818f) ligada na cadeia antes do `1f` final;
  `POSES_PRELOAD_TRIPLO2` só no ramo guigo do preload.
- **Versão/workflow/zips:** `VERSAO_JOGO` 0.256.0 com
  comentário da leva, gradle code319, entrada no topo do
  README; `empacotar_zips.py` criou
  `tools/sprites-guigo-parte8.zip` (24 `x_*`), workflow em
  **55 partes / 5.515 sprites** (era 54/5.491), comentário
  Darkness 562. Backups pré-leva em `backups/` (MainActivity,
  gradle, workflow, README, zips guigo 1–7, e os das irmãs).

## 3DS 0.232.0

- Gerador adaptado `3ds/tools/gerar_triplo2_paridade_2026_12_26.py
  triplo2-3ds` (molde `gerar_paridade_video_2026_12_25.py`,
  prefixo `x_`, só Darkness): cada pose entra na **imagem** de
  um slot `var`/`meio` livre da família semântica (livres eram
  40 var + 25 meio; nenhum slot das 264 `t_*` tocado), sem
  token/clip/tick/atlas novo. Escala pela fração de conteúdo,
  pés na base do slot; 4 canvas alargados até 1,344x sem
  deformar (super_carga_profunda var17 1,088, teleporte_saindo
  var21 1,025, teleporte_chegando var32 1,344, varrida_recupera
  var13 1,066). Manifesto
  `3ds/tools/triplo2-paridade-2026-12-26.json` com ressalvas de
  slot (ex.: chute_recupera em andar3_b porque todos os slots
  de chute estão com `t_*`; teleporte sem slot próprio).
- `gfx.zip` remontado inteiro de `gfx/`: **1.961 entradas**
  (iguais), 30.657.574 bytes (era 30.755.533), sha256
  `1a853eef…3b3b`; `tools/gfx.zip.parte1/2` repartidas,
  `TAMANHO_ESPERADO`/`SHA256_ESPERADO` de
  `tools/remontar_gfx.py` atualizados, comentário de tamanho
  no workflow. Bump só `#define VERSAO_JOGO` + comentário em
  `source/main.c`; entrada no README. Atlas da captura real
  regenerado pelo `gerar_atlas.py` sem erro (empacotamento
  conferido na captura/comprovação host).

## R36S 2.133.0

- Mesmo gerador `triplo2-r36s`: slot variante `_b`/`_c` livre
  da família (guigo segue 187 PNG, nenhum slot `t_*` tocado),
  manifesto `tools/triplo2-paridade-2026-12-26.json` no repo
  R36S com ressalvas. 3 canvas alargados (chute_recupera
  chute2_b 1,088 → permille 1088, teleporte_saindo idle_b
  1,163 → 1163, teleporte_chegando andar25_b 1,117 → 1116;
  vitoria_b já tinha 1331 e foi preservado).
- **`LARG_POSE_LARGA` mesclada colada no `src/main.c`**
  (133 → 136 entradas; tabela emitida em
  `larg-pose-larga-mesclada.txt` desta pasta) e assert de
  contagem do teste headless atualizado 133 → 136.
- Bump `#define VERSAO` 2.133.0 + comentário e **todos os 154
  pinos** `strcmp(VERSAO,"2.132.0")` → `"2.133.0"` (restam 3
  ocorrências de 2.132.0 só em comentário histórico).
  `tools/sprites-guigo-parte1/2/3.zip` reempacotados
  (80/71/36 PNG). README título + entrada. Workflow e
  `port.json` sem mudança de contagem.

## Trocas pose → slot/clip

| pose | Mobile (clip quadro ← slot) | 3DS slot | R36S slot |
|---|---|---|---|
| x_virar_meio | CLIP_VIRAR_DARKNESS q4 ← w_b_idle_idle233 | darkness_var25 | virar_b |
| x_tonto_cambaleio | CLIP_TONTO_DARKNESS q17 ← w_b_apanhar_idle33 | darkness_var26 | tonto_b |
| x_bloquear_agachado | CLIP_BLOQUEAR_AGACHADO_DARKNESS q5 ← w_b_idle2_agachar67 | darkness_var54 | bloquear2_c |
| x_apanhar_agachado | CLIP_APANHAR_DARKNESS q10 ← w_b_apanhar_idle33 | darkness_var06 | hit_b |
| x_apanhar_aereo | CLIP_APANHAR_AEREO_DARKNESS q9 ← w_b_cair_levantar33 | darkness_var28 | hit2_b |
| x_cair_costas | CLIP_CAIR_DARKNESS q15 ← w_b_cair_levantar33 | darkness_var00 | cair_b |
| x_levantar_rolando | CLIP_LEVANTAR_DARKNESS q9 ← w_b_cair_levantar33 | darkness_var09 | levantar_b |
| x_esquiva_rolamento | CLIP_ESQUIVA_DARKNESS q13 ← w_b_cair_levantar67 | meio_darkness_12 | esquiva2_b |
| x_dash_fim | CLIP_DASH_FRENTE_DARKNESS q6 ← w_b_correr_pular33 | meio_darkness_15 | dash_b |
| x_correr_freio | CLIP_FREDA_DARKNESS q5 ← w_b_correr_pular33 | darkness_var46 | correr25_b |
| x_garra_curta_recupera | CLIP_GARRA_DESCENDENTE q13 ← w_b_idle_idle267 | darkness_var52 | soco15_b |
| x_chute_recupera | CLIP_GARRA_LARGO q14 ← w_b_idle_idle233 | darkness_var33 | chute2_b |
| x_garras_cruzadas_fim | CLIP_GARRA_CRUZADA q13 ← w_b_idle_idle267 | darkness_var18 | especial2_c |
| x_especial_recupera | CLIP_GARRA_ESPECIAL_DARKNESS q17 ← w_b_idle_idle267 | darkness_var60 | especial_c |
| x_super_carga_profunda | CLIP_MAX_DARKNESS q5 ← w_b_idle2_agachar33 | darkness_var17 | especial15_c |
| x_super_recupera | CLIP_MAX_DARKNESS q19 ← w_b_super_prep_super33 | darkness_var11 | idle25_b |
| x_teleporte_saindo | CLIP_TELEPORTE_SOMBRIO q4 ← w_b_idle_idle233 | darkness_var21 | idle_b |
| x_teleporte_chegando | CLIP_TELEPORTE_SOMBRIO q16 ← w_b_garra_prep_garra67 | darkness_var32 | andar25_b |
| x_entrada_passo | CLIP_ENTRADA_DARKNESS q7 ← w_b_entrada_idle33 | darkness_var27 | andar_b |
| x_taunt_garra_alta | CLIP_TAUNT_DARKNESS q12 ← w_b_idle_idle233 | darkness_var16 | taunt_b |
| x_vitoria_cabelo | CLIP_VITORIA_DARKNESS q15 ← w_b_vitoria_idle33 | meio_darkness_06 | vitoria_b |
| x_idle_peso | CLIP_IDLE_DARKNESS q5 ← w_b_idle_idle233 | darkness_var10 | idle2_b |
| x_ko_deitado | CLIP_DERROTA_DARKNESS q21 ← w_b_cair_levantar33 | darkness_var49 | cair25_b |
| x_varrida_recupera | CLIP_GARRA_RASTEIRA q14 ← w_b_idle2_agachar67 | darkness_var13 | agachar25_b |

## Contagens antes → depois

- Mobile: Darkness 538 → 562 sprites; partes 54 → 55; total
  5.491 → 5.515; versão 0.255.0/318 → 0.256.0/319.
- 3DS: gfx 1.961 → 1.961 entradas; gfx.zip 30.755.533 →
  30.657.574 bytes; slots Darkness trocados 24 (21 var + 3
  meio), livres restantes 19 var + 22 meio; versão
  0.231.0 → 0.232.0.
- R36S: guigo 187 → 187 PNG; LARG_POSE_LARGA 133 → 136;
  pinos 154 trocados; versão 2.132.0 → 2.133.0.

## Ressalvas honestas

- Folhas geradas por modelo de imagem da referência aprovada,
  não desenho à mão literal, **sem aprovação do Guigo ainda**;
  fluidez só o jogo/aparelho e o olho dele provam.
- Slots semânticos aproximados onde não há slot/clip próprio
  (ressalva por pose nos manifestos): apanhar agachado, chute
  recuperação, teleporte no 3DS/R36S, super recuperação
  (exausto em idle variante), bloquear agachado em bloquear
  variante, garra curta recuperação em garra/soco variante.
- No R36S, slots baixos (`cair_b` 185×78, `levantar_b`
  246×171) seguem a escala do molde `t_`: conteúdo ocupa
  fração menor do canvas (cair_costas 61×40, levantar_rolando
  98×79), igual ao que a leva `t_` já fazia nesses slots
  (levantar15_b 124×90). Declarado, não corrigido por fora do
  pipeline.
- Capturas host não são aparelho: desempenho/toque/áudio/heap
  do Old só o aparelho e o CI provam.

## Testes host (exit codes)

- `python3 tools/testar_gate_host_2026_12_26.py` — exit 0
  (versões 0.256.0/0.232.0/2.133.0 lidas das fontes).
- Mobile `python3 tools/triplo2-2026-12-26/testar_triplo2.py`
  — exit 0 (24/24 nos clips, canvas/pés/chroma, ticks/hit vs
  backup, zips byte a byte, workflow 55/5515).
- Mobile `tools/captura-real/comprovacao.sh` (zera Arcade 3x,
  Robolectric) — exit 0, BUILD SUCCESSFUL.
- Mobile captura real cenário 2 (Usina)
  `capturas-reais/triplo2-2026-12-26/captura-real-triplo2-0.256-luta.png`
  — conferida visualmente (HUD/retratos, sem caixa preta,
  Darkness/Batuta proporcionais).
- 3DS `sh tools/check_syntax.sh` — exit 0 (warnings de stub
  pré-existentes); `python3 tools/remontar_gfx.py` — exit 0;
  `python3 tools/testar_triplo2_paridade_2026_12_26.py` —
  exit 0; `tools/testar_triplo_paridade_2026_12_25.py` —
  exit 0 (264 intactas).
- 3DS `tools/captura-real/comprovacao.sh` — exit 0 (zera 3x,
  Sombra/autosave/slots/narrador, reabrir ok);
  `capturar.sh` — exit 0,
  `3ds/capturas-reais/2026-12-26-madrugada/2026-12-26-3ds-0.232.0-triplo2-host-darkness-batuta-q198.png`
  conferida (HUD/retratos ok, Darkness no redemoinho do
  teleporte, Batuta proporcional, sem caixa preta).
- R36S `make teste CFLAGS=-O0` — exit 0 (TESTE HEADLESS OK,
  zera 3x); `python3 tools/testar_triplo2_paridade_2026_12_26.py`
  — exit 0 (LARG 136, pinos 154);
  `tools/testar_triplo_paridade_2026_12_25.py` — exit 0.
- R36S `make captura-real` — exit 0,
  `capturas-reais/2026-12-26-madrugada/2026-12-26-r36s-2.133.0-triplo2-host-darkness-batuta-frame32.png`
  conferida (Usina, HUD/retratos, garra conectando,
  proporcionais, sem caixa preta).
- Contatos das aplicadas (não são captura do jogo):
  `mobile/capturas-reais/triplo2-2026-12-26/contato-{darkness,3ds,r36s}-x-aplicadas.png`.

## Manifesto de subida (preparado, NÃO executado)

Subir só quando o Guigo mandar, workflow por último em cada
repo:

**Mobile** (Aquela-Galera-The-Fighting-Game-Mobile):
1. `app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt`
2. `app/build.gradle.kts` (0.256.0/319)
3. `tools/sprites-guigo-parte8.zip` (novo; os PNGs soltos em
   `app/src/main/assets/sprites/` não sobem, o workflow extrai
   dos zips)
4. `README.md` e, se quiser registro,
   `tools/triplo2-2026-12-26/` (scripts + manifestos, sem
   `backups/` grandes) e `capturas-reais/triplo2-2026-12-26/`
5. `.github/workflows/build.yml` (55 partes/5.515 sprites) —
   por último

**3DS** (Aquela-Galera-The-Fighting-Game-3DS):
1. `source/main.c` (0.232.0)
2. `tools/gfx.zip.parte1` + `tools/gfx.zip.parte2` (gfx.zip
   inteiro não sobe) e `tools/remontar_gfx.py`
3. `tools/gerar_triplo2_paridade_2026_12_26.py`,
   `tools/testar_triplo2_paridade_2026_12_26.py`,
   `tools/triplo2-paridade-2026-12-26.json`, `README.md`,
   captura em `capturas-reais/2026-12-26-madrugada/`
4. `.github/workflows/build.yml` (comentário de tamanho) —
   por último

**R36S** (Aquela-Galera-The-Fighting-Game-R36S):
1. `src/main.c` (2.133.0, LARG 136, pinos)
2. `tools/sprites-guigo-parte1.zip`,
   `tools/sprites-guigo-parte2.zip`,
   `tools/sprites-guigo-parte3.zip`
3. `tools/testar_triplo2_paridade_2026_12_26.py`,
   `tools/triplo2-paridade-2026-12-26.json`, `README.md`,
   captura em `capturas-reais/2026-12-26-madrugada/`
   (workflow/`port.json` sem mudança)

Depois de subir: esperar CI verde nas três, baixar e só então
chamar o Guigo pra testar (celular primeiro, desinstalar
antigo/instalar novo; depois 3DS/R36S). Verde não é pronto
nem igual ao vídeo.
