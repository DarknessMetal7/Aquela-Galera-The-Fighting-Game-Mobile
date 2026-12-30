# Triplo 3 do Batuta + HUD vídeo aplicado nas três versões — 2026-12-26 (LOCAL, sem subir, não pronto)

As 24 poses novas `z_*` do Batuta de
`opcoes/batuta-triplo3-2026-12-26/` (folhas geradas da folha D
aprovada, conferidas visualmente, ainda sem aprovação do Guigo)
aplicadas localmente, **preservando o HUD da comparação com o
vídeo da rodada anterior** (vida verde-menta 8 segmentos,
moldura do retrato roxa dos dois lados, energia ciano com
rótulo ENERGIA e nome do cenário embaixo, Mobile botões em
escada SOCO<CHUTE<ESPECIAL<TAUNT e direcional roxo sólido,
combo "N GOLPES!" grande, guindaste recuado sem contorno
amarelo com a corrente fora do nome BATUTA, véu/luz âmbar;
detalhe em `docs/comparacao-hud-2026-12-26/README.md`):
**Mobile 0.258.0/code321 → 0.259.0/code322**,
**3DS 0.234.0 → 0.235.0**, **R36S 2.135.0 → 2.136.0**.
**Nada subiu ao GitHub, sem CI.** Estado honesto segue
**60% / faltam 40%**: não é desenho à mão literal, não está
igual ao vídeo, falta aparelho e o Guigo ver/aprovar lado a
lado. Jhonatan fora em tudo. Batuta passa a 96 poses novas
distintas (24 `v_` + 24 `t_` + 24 `x_` + 24 `z_`); prefixo
novo `z_` na sequência das levas (v/t/x do Batuta, y do
Darkness triplo3), sem colisão de token.

## Mobile 0.259.0

- **Recorte** (`aplicar_triplo3_batuta.py`, molde da leva
  triplo2 do Batuta): chroma verde amostrado dos cantos,
  componentes conectados (vizinha fundida dividida pelo centro
  mais perto), escala uniforme por folha pela pose em pé de
  referência (conteúdo → 435px; folha1 idle_peso_trocado,
  folha2 apanhar_rosto_virando, folha3
  chute_baixo_recolhendo, folha4 taunt_chamando; poses
  baixas/aéreas ko_sentado/cair_girando/defender_agachado
  escalam pela referência da folha, não pela altura própria).
  Canvas comum altura 520, pés na base, 24 PNGs em
  `app/src/main/assets/sprites/rodolpho/skin1/z_*.png`
  (Batuta 579 → 603 sprites). Contato das aplicadas conferido
  visualmente: sem fragmento de vizinha, sem halo verde,
  proporção coerente com a folha D.
- **Clips** (`remapear_clips_batuta.py`, trocas em
  `trocas-clips.json`): cada `z_*` substitui UM slot blend
  `v_b_*` sem `hit=` do clip semântico, mantendo
  ticks/dx/dy/esc/rot/smear/ghost/hurt/hit. Blend nos clips do
  Batuta: **517 → 493 de 904 slots**.
- **Sombra (decisão: NÃO duplicar):** a cópia do Sombra usa
  `def = LUTADORES[estilo]` em `criarLutador` e o desenho usa
  `defSprite = l.def` com `sombraProprio = false`; copiando o
  Batuta, `obterSprite` lê `sprites/rodolpho/skin1/z_*.png`.
  Nenhum `z_*` duplicado na pasta sombra (teste trava isso e
  confere as linhas da prova no código).
- **fatorPose/preload:** subfunção nova `fatorPoseZB20261226`
  (24 entradas 1.1818f) ligada na cadeia depois do Y e antes
  do `1f` final; `POSES_PRELOAD_TRIPLO3_BATUTA` só no ramo
  rodolpho do preload.
- **Versão/workflow/zips:** `VERSAO_JOGO` 0.259.0 com
  comentário da leva + HUD preservado, gradle code322, entrada
  no topo do README; `empacotar_zips_batuta.py` acrescentou 11
  `z_*` em `tools/sprites-rodolpho-parte5.zip` (11.409.852
  bytes) e criou `parte6.zip` com os outros 13 (1.364.458
  bytes), workflow em **56 partes / 5.587 sprites** (era
  55/5.563), comentário Darkness 586 + Batuta 603. Backups
  pré-leva em `backups/` (MainActivity já com HUD, gradle,
  workflow, README, zips rodolpho 1–5, e os das irmãs).

## 3DS 0.235.0

- Gerador `3ds/tools/gerar_triplo3_batuta_paridade_2026_12_26.py
  triplo3-3ds` (molde do gerador triplo2 do Batuta): cada pose
  entra na **imagem** de um slot `var`/`meio` livre da família
  semântica (Batuta livres eram 18 var + 16 meio; usados 15
  var + 9 meio, **restam 3 var + 7 meio**; nenhum slot das 264
  `t_*` nem das `x_*` tocado — trava no gerador contra os dois
  manifestos), sem token/clip/tick/atlas novo. Escala pela
  fração de conteúdo, pés na base do slot; 6 canvas alargados
  até 2,026x sem deformar (super_carga var47 2,026,
  pular_queda var22 1,517, dash_freada var48 1,430,
  pular_subida var08 1,151, soco_pesado_carga var37 1,050,
  defender_impacto var34 1,028). Manifesto
  `3ds/tools/triplo3-batuta-paridade-2026-12-26.json` com
  ressalvas de slot (ex.: defender impacto/agachado sem
  bloquear livre, em andar/idle variante; soco aéreo em
  correr variante; chute aéreo em passo variante).
- `gfx.zip` remontado inteiro de `gfx/`: **1.961 entradas**
  (iguais), 30.529.679 bytes (era 30.541.480), sha256
  `8f7371ed…368b2`; `tools/gfx.zip.parte1/2` repartidas,
  `TAMANHO_ESPERADO`/`SHA256_ESPERADO` de
  `tools/remontar_gfx.py` atualizados, comentário de tamanho
  no workflow. Bump só `#define VERSAO_JOGO` + comentário em
  `source/main.c` (HUD preservado); entrada no README. Atlas
  da captura real regenerado pelo `gerar_atlas.py` sem erro
  (comprovação/captura host abaixo).

## R36S 2.136.0

- Mesmo gerador `triplo3-r36s`: slot variante `_b`/`_c` livre
  da família (rodolpho segue 187 PNG, nenhum slot `t_*`/`x_*`
  tocado), manifesto `tools/triplo3-batuta-paridade-2026-12-26.json`
  no repo R36S com ressalvas. 7 canvas alargados (defender
  impacto bloquear_c 1,197 → permille 1197, defender
  agachado bloquear2_b 1,195 → 1195, pular subida pular_b
  1,005 → 1005, pular queda pular2_b 1,315 → 1315, soco
  aéreo esquiva_c 1,018 → 1018, chute baixo chute2_b 1,133 →
  1133, super carga idle2_c 1,060 → 1060).
- **`LARG_POSE_LARGA` mesclada colada no `src/main.c`**
  (143 → 150 entradas, ch=1; tabela emitida em
  `larg-pose-larga-mesclada.txt` desta pasta) e assert de
  contagem do teste headless atualizado 143 → 150.
- Bump `#define VERSAO` 2.136.0 + comentário (HUD preservado)
  e **todos os 154 pinos** `strcmp(VERSAO,"2.135.0")` →
  `"2.136.0"` (nenhum pino 2.135.0 sobrando).
  `tools/sprites-rodolpho-parte1/2.zip` reempacotados (114/73
  PNG). README título + entrada. Workflow e `port.json` sem
  mudança de contagem.

## Trocas pose → slot/clip

| pose | Mobile (clip quadro ← slot) | 3DS slot | R36S slot |
|---|---|---|---|
| z_idle_exalando_guarda_aberta | CLIP_IDLE_BATUTA q1 ← v_b_idle_idle267 | batuta_var10 | idle_b |
| z_idle_peso_trocado | CLIP_IDLE_BATUTA q5 ← v_b_idle_idle233 | batuta_var20 | idle2_b |
| z_dash_frente_freada | CLIP_FREDA_BATUTA q5 ← v_b_correr_pular33 | batuta_var48 | dash_b |
| z_backdash_pouso | CLIP_DASH_TRAS_BATUTA q9 ← v_b_correr_pular67 | batuta_var05 | dash3_c |
| z_agachar_descendo | CLIP_DESCER_BATUTA q4 ← v_b_idle2_agachar67 | meio_batuta_23 | agachar_b |
| z_agachar_subindo | CLIP_SUBIR_BATUTA q4 ← v_b_idle2_agachar33 | meio_batuta_21 | agachar_c |
| z_defender_impacto_forte | CLIP_IMPACTO_GUARDA_BATUTA q5 ← v_b_idle_defender67 | batuta_var34 | bloquear_c |
| z_defender_agachado_impacto | CLIP_IMPACTO_GUARDA_AGACHADO_BATUTA q7 ← v_b_idle2_agachar67 | meio_batuta_22 | bloquear2_b |
| z_pular_subida_joelhos | CLIP_PULAR_BATUTA q4 ← v_b_correr_pular67 | batuta_var08 | pular_b |
| z_pular_queda | CLIP_PULAR_BATUTA q11 ← v_b_pular_pular267 | batuta_var22 | pular2_b |
| z_pouso_joelho_mao_chao | CLIP_POUSO_AGACHADO_BATUTA q6 ← v_b_idle2_agachar67 | meio_batuta_00 | cair2_b |
| z_apanhar_rosto_virando | CLIP_APANHAR_BATUTA q5 ← v_b_apanhar_idle33 | meio_batuta_04 | hit_b |
| z_apanhar_corpo_dobrando | CLIP_APANHAR_BATUTA q9 ← v_b_apanhar_idle33 | meio_batuta_16 | hit2_b |
| z_cair_girando | CLIP_CAIR_BATUTA q11 ← v_b_cair_levantar67 | batuta_var03 | cair15_b |
| z_levantar_apoiando_mao | CLIP_LEVANTAR_BATUTA q7 ← v_b_cair_levantar33 | meio_batuta_25 | levantar25_b |
| z_soco_aereo_descendente | CLIP_BATUTA_SOCO_AEREO q7 ← v_b_soco_prep_soco67 | meio_batuta_27 | esquiva_c |
| z_soco_pesado_carga | CLIP_BATUTA_SOCO_PESADO q1 ← v_b_idle_idle233 | batuta_var37 | idle3_b |
| z_chute_baixo_recolhendo | CLIP_BATUTA_RASTEIRA q15 ← v_b_idle2_agachar33 | batuta_var53 | chute2_b |
| z_chute_aereo_joelho | CLIP_BATUTA_CHUTE_AEREO q8 ← v_b_chute_prep_chute67 | batuta_var33 | chute3_b |
| z_ombrada_impacto_avancado | CLIP_BATUTA_OMBRADA q9 ← v_b_correr_pular67 | batuta_var42 | dash2_c |
| z_super_carga_profunda | CLIP_MAX_BATUTA q7 ← v_b_super_prep_super33 | batuta_var47 | idle2_c |
| z_super_recuperacao | CLIP_MAX_BATUTA q18 ← v_b_super_prep_super33 | batuta_var24 | idle25_b |
| z_taunt_chamando | CLIP_TAUNT_BATUTA q13 ← v_b_taunt_idle33 | batuta_var16 | taunt_b |
| z_ko_sentado_encostado | CLIP_DERROTA_BATUTA q24 ← v_b_cair_levantar33 | meio_batuta_13 | cair25_b |

## Contagens antes → depois

- Mobile: Batuta 579 → 603 sprites (**96 poses novas
  distintas**: 24 `v_` + 24 `t_` + 24 `x_` + 24 `z_`;
  derivados em arquivo seguem 441, base antiga 65 + card);
  partes 55 → 56; total 5.563 → 5.587; blend `v_b_*` nos
  clips **517 → 493/904**; versão 0.258.0/321 → 0.259.0/322.
- 3DS: gfx 1.961 → 1.961 entradas; gfx.zip 30.541.480 →
  30.529.679 bytes; slots Batuta trocados 24 (15 var + 9
  meio), livres restantes 3 var + 7 meio; versão
  0.234.0 → 0.235.0.
- R36S: rodolpho 187 → 187 PNG; LARG_POSE_LARGA 143 → 150;
  pinos 154 trocados; versão 2.135.0 → 2.136.0.

## Ressalvas honestas

- Folhas geradas por modelo de imagem da referência aprovada,
  não desenho à mão literal, **sem aprovação do Guigo ainda**;
  fluidez só o jogo/aparelho e o olho dele provam.
- Das folhas, mantidas: `dash_frente_freada` lê avanço/lunge,
  não freada; `backdash_pouso` lê agachamento em guarda (a
  direção só lê no jogo); `agachar_descendo` quase no fundo e
  `agachar_subindo` quase em pé; `pouso_joelho_mao_chao` com
  pele exposta no joelho; `levantar_apoiando_mao` vizinha do
  rolamento_fim `x_*`; `soco_pesado_carga` com o punho armado
  sem tatuagem visível; `chute_baixo_recolhendo` lê quase
  passo (pose mais fraca da leva); `taunt_chamando` com dedos
  aproximados; `ko_sentado_encostado` com um braço atrás do
  corpo.
- Slots semânticos aproximados onde não há slot/clip próprio
  (ressalva por pose nos manifestos): defender impacto/
  agachado no 3DS em andar/idle variante (sem bloquear
  livre); soco aéreo no 3DS em correr variante e no R36S em
  esquiva variante (soco ocupados pelas `t_*`/`x_*`); chute
  aéreo no 3DS em passo variante; ombrada no 3DS em idle
  variante e no R36S em dash variante; soco pesado carga e
  super carga/recuperação em idle variante nas irmãs. No
  Mobile, poses ativas (soco/chute aéreo, ombrada) em slot
  sem `hit=` pela regra da leva.
- No R36S, slots baixos (`agachar_b/c` 126×204,
  `levantar25_b` 188×171, `cair25_b` 317×300) seguem a escala
  do molde `t_`: conteúdo ocupa fração menor do canvas, igual
  ao que as levas anteriores já faziam nesses slots.
  Declarado, não corrigido por fora do pipeline.
- Capturas host não são aparelho: desempenho/toque/áudio/heap
  do Old só o aparelho e o CI provam.

## Testes host (exit codes)

- `python3 tools/testar_gate_host_2026_12_26.py` (raiz
  jogo-luta-3ds) — exit 0 (versões 0.259.0/0.235.0/2.136.0
  lidas das fontes; escada/Sombra/autosave/3 slots/narrador).
- `python3 docs/comparacao-hud-2026-12-26/testar_hud_video_2026_12_26.py`
  — exit 0, 20/20 (HUD preservado depois do bump).
- Mobile `python3 tools/triplo3-batuta-2026-12-26/testar_triplo3_batuta.py`
  — exit 0 (24/24 nos clips, blend 517→493, canvas/pés/chroma,
  ticks/hit vs backup com HUD, zips byte a byte, workflow
  56/5587, Sombra sem duplicar).
- Mobile testes das levas anteriores rerodados, atualizados
  só nas contagens superadas (versão/workflow/cadeia
  fatorPose/blend; no triplo 2025 também o marcador
  `def.pasta` superado) — `tools/triplo-2026-12-25/testar_triplo.py`
  exit 0, `tools/triplo2-2026-12-26/testar_triplo2.py` exit 0,
  `tools/triplo2-batuta-2026-12-26/testar_triplo2_batuta.py`
  exit 0, `tools/triplo3-darkness-2026-12-26/testar_triplo3.py`
  exit 0.
- Mobile `tools/captura-real/comprovacao.sh` (zera Arcade 3x,
  Robolectric; Sombra bloqueado→liberado, autosave/3 slots
  sem relock, narrador 3/5/7+, intro no log, 0 erros) —
  exit 0, BUILD SUCCESSFUL.
- Mobile captura real cenário 2 (Usina)
  `capturas-reais/triplo3-batuta-2026-12-26/captura-real-triplo3-batuta-0.259-luta.png`
  — conferida visualmente (Usina, PRIMEIRO GOLPE!, vida menta
  8 segmentos, retratos roxos, ENERGIA + USINA DO METAL
  embaixo, botões em escada, direcional roxo, Batuta
  correndo proporcional, sem caixa preta, corrente/barril
  recuado fora do nome BATUTA).
- 3DS `sh tools/check_syntax.sh` — exit 0 (warnings de stub
  pré-existentes); `python3 tools/remontar_gfx.py` — exit 0;
  `python3 tools/testar_triplo3_batuta_paridade_2026_12_26.py`
  — exit 0; `tools/testar_triplo3_darkness_paridade_2026_12_26.py`
  — exit 0; `tools/testar_triplo2_batuta_paridade_2026_12_26.py`
  — exit 0; `tools/testar_triplo2_paridade_2026_12_26.py` —
  exit 0; `tools/testar_triplo_paridade_2026_12_25.py` —
  exit 0 (264 intactas).
- 3DS `tools/captura-real/comprovacao.sh` — exit 0 (zera 3x,
  Sombra bloqueado→liberado, autosave/slots sem relock,
  narrador, reabrir ok); `capturar.sh` — exit 0,
  `3ds/capturas-reais/2026-12-26-madrugada/2026-12-26-3ds-0.235.0-triplo3-batuta-host-darkness-batuta-q198.png`
  conferida (vida menta 8 segmentos, retratos roxos ok,
  ASSALTO 1, Batuta proporcional, sem caixa preta).
- R36S `make teste CFLAGS=-O0` — exit 0 (TESTE HEADLESS OK,
  zera 3x); `python3 tools/testar_triplo3_batuta_paridade_2026_12_26.py`
  — exit 0 (LARG 150, pinos 154);
  `tools/testar_triplo3_darkness_paridade_2026_12_26.py` —
  exit 0; `tools/testar_triplo2_batuta_paridade_2026_12_26.py`
  — exit 0; `tools/testar_triplo2_paridade_2026_12_26.py` —
  exit 0; `tools/testar_triplo_paridade_2026_12_25.py` —
  exit 0.
- R36S `make captura-real` — exit 0,
  `capturas-reais/2026-12-26-madrugada/2026-12-26-r36s-2.136.0-triplo3-batuta-host-darkness-batuta-frame32.png`
  conferida (Usina, vida menta, retratos roxos, ENERGIA +
  nome do cenário, garra conectando, proporcionais, sem
  caixa preta).
- Geradores reaplicados: 0 slots regravados nas duas
  (idempotente por hash); remapear/empacotar idempotentes.
- Falhas **pré-existentes, não desta leva** (conferidas,
  separadas): 3DS `tools/test_hud_retrato.py` (retrato
  darkness ≠ esperado, sprite mudou na leva triplo), 3DS
  `tools/test_sombra_nome_combo_hud.py` 3 falhas
  (grade/narrador), Mobile `tools/testar_hud_retrato_v304.py`
  (falta `rodolpho/skin2/idle.png`), Mobile
  `tools/testar_botoes_video_2026_12_22.py` espera as posições
  antigas dos botões (substituído pelo
  `testar_hud_video_2026_12_26.py` 20/20).
- Contatos das aplicadas (não são captura do jogo):
  `mobile/capturas-reais/triplo3-batuta-2026-12-26/contato-{batuta,3ds,r36s}-z-aplicadas.png`.

## Manifesto de subida (preparado, NÃO executado)

Subir só quando o Guigo mandar, workflow por último em cada
repo (e depois das subidas anteriores ainda locais, na ordem
das versões; inclui o HUD vídeo, que também segue local):

**Mobile** (Aquela-Galera-The-Fighting-Game-Mobile):
1. `app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt`
   (HUD vídeo + triplo3 Batuta)
2. `app/build.gradle.kts` (0.259.0/322)
3. `tools/sprites-rodolpho-parte5.zip` (reempacotado com 11
   `z_*`) e `tools/sprites-rodolpho-parte6.zip` (nova, 13
   `z_*`; os PNGs soltos em `app/src/main/assets/sprites/`
   não sobem, o workflow extrai dos zips)
4. `README.md` e, se quiser registro,
   `tools/triplo3-batuta-2026-12-26/` (scripts + manifestos,
   sem `backups/` grandes) e
   `capturas-reais/triplo3-batuta-2026-12-26/`
5. `.github/workflows/build.yml` (56 partes/5.587 sprites) —
   por último

**3DS** (Aquela-Galera-The-Fighting-Game-3DS):
1. `source/main.c` (0.235.0, HUD + triplo3 Batuta)
2. `tools/gfx.zip.parte1` + `tools/gfx.zip.parte2` (gfx.zip
   inteiro não sobe) e `tools/remontar_gfx.py`
3. `tools/gerar_triplo3_batuta_paridade_2026_12_26.py`,
   `tools/testar_triplo3_batuta_paridade_2026_12_26.py`,
   `tools/triplo3-batuta-paridade-2026-12-26.json`,
   `README.md`, captura em
   `capturas-reais/2026-12-26-madrugada/`
4. `.github/workflows/build.yml` (comentário de tamanho) —
   por último

**R36S** (Aquela-Galera-The-Fighting-Game-R36S):
1. `src/main.c` (2.136.0, HUD + LARG 150, pinos)
2. `tools/sprites-rodolpho-parte1.zip`,
   `tools/sprites-rodolpho-parte2.zip`
3. `tools/testar_triplo3_batuta_paridade_2026_12_26.py`,
   `tools/triplo3-batuta-paridade-2026-12-26.json`,
   `README.md`, captura em
   `capturas-reais/2026-12-26-madrugada/`
   (workflow/`port.json` sem mudança)

Depois de subir: esperar CI verde nas três, baixar e só então
chamar o Guigo pra testar (celular primeiro, desinstalar
antigo/instalar novo; depois 3DS/R36S). Verde não é pronto
nem igual ao vídeo.
