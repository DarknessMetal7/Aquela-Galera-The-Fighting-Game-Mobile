# Triplo 4 do Batuta — 2026-12-26 (LOCAL, sem subir, não pronto)

Leva de 24 poses novas `q_*` do Batuta dos maiores buracos
restantes dele (vitória/esquiva/cair/tonto/andar trás/taunt/
entrada/rolamento/MAX/chute pesado/levantar/rec aérea/empurrão/
chute aéreo/recuo/derrota/rasteira/andar/apanhar aéreo/soco
aéreo/punho especial/agachar/bloquear/bloquear agachado, um clip
por pose), aplicadas localmente nas três versões:
**Mobile 0.260.0/code323 → 0.261.0/code324**,
**3DS 0.236.0 → 0.237.0**, **R36S 2.137.0 → 2.138.0**.
**Nada subiu ao GitHub, sem CI.** Estado honesto segue
**60% / faltam 40%**: não é desenho à mão literal, não está
igual ao vídeo, falta aparelho e o Guigo ver/aprovar lado a
lado. Jhonatan fora em tudo. Batuta passa a 120 poses novas
distintas (24 `v_` + 24 `t_` + 24 `x_` + 24 `z_` + 24 `q_`);
prefixo novo `q_` sem colisão de token. Tamanho do lutador no
Mobile **não mexido** (decisão pendente do Guigo). Cenários e
pacote Projetos não mexidos (frentes seguintes).

Folhas em `opcoes/batuta-triplo4-2026-12-26/` (folha D aprovada
+ contato triplo3 como referências, 4 folhas chroma verde × 6
poses, conferidas uma a uma: barba cheia, fade, alargador,
braço tatuado, regata/bermuda cargo pretas, pulseiras de cravo,
proporção da folha D, sem musculoso exagerado). **Nenhuma folha
descartada** — as 4 aprovadas na primeira geração, poses fracas
declaradas abaixo.

## Mobile 0.261.0

- **Recorte** (`aplicar_triplo4_batuta.py`, molde triplo3):
  chroma verde amostrado dos cantos, componentes conectados
  (vizinha fundida dividida pelo centro mais perto), escala
  uniforme por folha pela pose em pé de referência (conteúdo →
  435px; folha1 vitoria_punho_peito, folha2 entrada_apontando,
  folha3 andar_contato_calcanhar_frente, folha4
  bloquear_guarda_fechada; poses baixas/aéreas escalam pela
  referência da folha). Canvas comum altura 520, pés na base,
  24 PNGs em `app/src/main/assets/sprites/rodolpho/skin1/q_*.png`
  (Batuta 603 → 627 sprites). Contato das aplicadas conferido
  visualmente: sem fragmento de vizinha, sem halo verde,
  proporção coerente com a folha D.
- **Clips** (`remapear_clips_batuta.py`, trocas em
  `trocas-clips.json`): cada `q_*` substitui UM slot blend
  `v_b_*` sem `hit=` do clip semântico, mantendo
  ticks/dx/dy/esc/rot/smear/ghost/hurt/hit. Blend nos clips do
  Batuta: **493 → 469 de 904 slots**.
- **Sombra (decisão: NÃO duplicar):** a cópia do Sombra usa
  `def = LUTADORES[estilo]` em `criarLutador` e o desenho usa
  `defSprite = l.def` com `sombraProprio = false`; copiando o
  Batuta, `obterSprite` lê `sprites/rodolpho/skin1/q_*.png`.
  Nenhum `q_*` duplicado na pasta sombra (teste trava isso e
  confere as linhas da prova no código).
- **fatorPose/preload:** subfunção nova `fatorPoseQB20261226`
  (24 entradas 1.1818f) ligada na cadeia depois do K e antes do
  `1f` final; `POSES_PRELOAD_TRIPLO4_BATUTA` só no ramo
  rodolpho do preload.
- **Versão/workflow/zips:** `VERSAO_JOGO` 0.261.0 com
  comentário da leva, gradle code324, entrada no topo do
  README; `empacotar_zips_batuta.py` acrescentou os 24 `q_*` em
  `tools/sprites-rodolpho-parte6.zip` (3.790.090 bytes),
  workflow em **56 partes / 5.635 sprites** (era 56/5.611),
  comentário Darkness 610 + Batuta 627. Backups pré-leva em
  `backups/` (MainActivity, gradle, workflow, README, zips
  rodolpho mobile/R36S, e os das irmãs). Testes das levas
  anteriores atualizados só nas contagens superadas
  (versão/workflow/cadeia fatorPose/blend).

## 3DS 0.237.0

- Gerador `3ds/tools/gerar_triplo4_batuta_paridade_2026_12_26.py
  triplo4-3ds` (molde triplo3): cada pose entra na **imagem**
  de um slot livre da família semântica. **Livres reais do
  Batuta conferidos nos manifestos t/x/z: 3 var + 7 meio = 10**,
  usados todos (vitória meio18, esquiva meio10, cair var07,
  tonto meio17, andar trás meio11, taunt var38, entrada meio05,
  rolamento meio01, rec aérea var21, derrota meio14).
  **Faltaram 14: entraram em slot derivado `f_*` da mesma
  família**, sem tocar nenhum slot `t_*`/`x_*`/`z_*` (trava no
  gerador contra os três manifestos): super_disparo `batuta_f50`
  especial25, chute_pesado_prep `f49` chute25,
  levantar_giro `f55` levantar25, empurrao_palmas `f48` soco25,
  chute_aereo_mergulho `f51` pular25, recuo_guarda `f53`
  bloquear25, rasteira_giro `f56` agachar25, andar_contato
  `f47` andar25, apanhar_aereo `f52` hit25, soco_aereo_subindo
  `f36` pular_b, punho_especial_carga `f18` especial2,
  agachar_guarda `f42` agachar2, bloquear_fechada `f41`
  bloquear2, bloquear_agachado `f162` bloquear15 (transição).
  **Livres restantes: 0 var + 0 meio.** Sem token/clip/tick/
  atlas novo. Escala pela fração de conteúdo, pés na base do
  slot; 8 canvas alargados sem deformar (super f50 1,899,
  empurrão f48 1,757, chute aéreo f51 1,422, rasteira f56
  1,433, punho especial f18 1,329, recuo f53 1,235, apanhar
  f52 1,117, soco aéreo f36 1,084). Manifesto
  `3ds/tools/triplo4-batuta-paridade-2026-12-26.json` com
  ressalvas de slot.
- `gfx.zip` remontado inteiro de `gfx/`: **1.961 entradas**
  (iguais), 30.560.376 bytes (era 30.568.181), sha256
  `69d30875…851`; `tools/gfx.zip.parte1/2` repartidas,
  `TAMANHO_ESPERADO`/`SHA256_ESPERADO` de
  `tools/remontar_gfx.py` atualizados, comentário de tamanho
  no workflow. Bump `#define VERSAO_JOGO` + comentário em
  `source/main.c`; entrada no README. Atlas da captura real
  regenerado pelo `gerar_atlas.py` sem erro (comprovação/
  captura host abaixo).

## R36S 2.138.0

- Mesmo gerador `triplo4-r36s`: slot variante `_b`/`_c`/`_d`
  livre da família (rodolpho segue 187 PNG, nenhum slot
  `t_*`/`x_*`/`z_*` tocado), manifesto
  `tools/triplo4-batuta-paridade-2026-12-26.json` no repo R36S
  com ressalvas. 10 canvas alargados (chute aéreo chute2_c
  1,769 → 1769, agachar rasteira agachar15_b 1,578 → 1578,
  super idle25_c 1,557 → 1557, recuo bloquear15_c 1,327 →
  1327, punho especial agachar25_b 1,229 → 1229, empurrão
  dash4_c 1,226 → 1226, soco aéreo pular2_c 1,172 → 1172,
  tonto tonto3_b 1,143 → 1143, apanhar hit2_c 1,142 → 1142,
  entrada taunt15_c 1,060 → 1060).
- **`LARG_POSE_LARGA` mesclada colada no `src/main.c`**
  (151 → 161 entradas, ch=1; tabela emitida em
  `larg-pose-larga-mesclada.txt` desta pasta) e pino interno do
  autoteste headless atualizado 151 → 161.
- Bump `#define VERSAO` 2.138.0 + comentário e **todos os 154
  pinos** `strcmp(VERSAO,"2.137.0")` → `"2.138.0"` (nenhum
  pino 2.137.0 sobrando). `tools/sprites-rodolpho-parte1/2.zip`
  reempacotados (114/73 PNG). README título + entrada.
  Workflow e `port.json` sem mudança de contagem. Testes de
  paridade das levas anteriores atualizados só em LARG/título
  do README.

## Trocas pose → slot/clip

| pose | Mobile (clip quadro ← slot) | 3DS slot | R36S slot |
|---|---|---|---|
| q_vitoria_punho_peito | CLIP_VITORIA_BATUTA q10 ← v_b_vitoria_idle67 | meio_batuta_18 | vitoria25_b |
| q_esquiva_desvio_tronco | CLIP_ESQUIVA_BATUTA q11 ← v_b_cair_levantar67 | meio_batuta_10 | esquiva3_b |
| q_cair_impacto_chao | CLIP_CAIR_BATUTA q17 ← v_b_cair_levantar67 | batuta_var07 | cair15_c |
| q_tonto_joelhos_bambos | CLIP_TONTO_BATUTA q16 ← v_b_apanhar_idle67 | meio_batuta_17 | tonto3_b |
| q_andartras_guarda_alta_ponta_pe | CLIP_ANDAR_TRAS_BATUTA q9 ← v_b_andar_andar267 | meio_batuta_11 | dash4_b |
| q_taunt_batendo_peito | CLIP_TAUNT_BATUTA q11 ← v_b_especial_prep_especial67 | batuta_var38 | taunt15_b |
| q_entrada_apontando | CLIP_ENTRADA_BATUTA q11 ← v_b_especial_prep_especial67 | meio_batuta_05 | taunt15_c |
| q_rolamento_ombro_chao | CLIP_ROLAMENTO_BATUTA q11 ← v_b_cair_levantar67 | meio_batuta_01 | esquiva3_c |
| q_super_disparo_punho | CLIP_MAX_BATUTA q11 ← v_b_super_prep_super67 | batuta_f50 (derivado) | idle25_c |
| q_chute_pesado_prep_joelho_alto | CLIP_BATUTA_CHUTE_PESADO q5 ← v_b_chute_prep_chute33 | batuta_f49 (derivado) | chute15_c |
| q_levantar_giro_guarda | CLIP_LEVANTAR_BATUTA q12 ← v_b_cair_levantar33 | batuta_f55 (derivado) | cair2_c |
| q_rec_aerea_giro | CLIP_REC_AEREA_BATUTA q9 ← v_b_pular_pular267 | batuta_var21 | correr2_b |
| q_empurrao_palmas | CLIP_BATUTA_EMPURRAO_CD q10 ← v_b_correr_pular67 | batuta_f48 (derivado) | dash4_c |
| q_chute_aereo_mergulho | CLIP_BATUTA_CHUTE_AEREO q9 ← v_b_chute_prep_chute67 | batuta_f51 (derivado) | chute2_c |
| q_recuo_guarda_deslizando | CLIP_BATUTA_RECUO_GUARDA q7 ← v_b_idle_defender67 | batuta_f53 (derivado) | bloquear15_c |
| q_derrota_rolando_lado | CLIP_DERROTA_BATUTA q18 ← v_b_cair_levantar33 | meio_batuta_14 | cair25_c |
| q_rasteira_varrida_giro | CLIP_BATUTA_RASTEIRA q9 ← v_b_idle2_agachar67 | batuta_f56 (derivado) | agachar15_b |
| q_andar_contato_calcanhar_frente | CLIP_ANDAR_BATUTA q5 ← v_b_andar_andar233 | batuta_f47 (derivado) | correr25_b |
| q_apanhar_aereo_arqueado | CLIP_APANHAR_AEREO_BATUTA q9 ← v_b_cair_levantar33 | batuta_f52 (derivado) | hit2_c |
| q_soco_aereo_subindo | CLIP_BATUTA_SOCO_AEREO q4 ← v_b_correr_pular67 | batuta_f36 (derivado) | pular2_c |
| q_punho_especial_carga_baixa | CLIP_BATUTA_PUNHO_ESPECIAL q5 ← v_b_especial_prep_especial67 | batuta_f18 (derivado) | agachar25_b |
| q_agachar_guarda_baixa | CLIP_AGACHAR_BATUTA q10 ← v_b_idle2_agachar67 | batuta_f42 (derivado) | agachar_d |
| q_bloquear_guarda_fechada | CLIP_BLOQUEAR_BATUTA q6 ← v_b_idle_defender33 | batuta_f41 (derivado) | bloquear_d |
| q_bloquear_agachado_fechado | CLIP_BLOQUEAR_AGACHADO_BATUTA q6 ← v_b_idle2_agachar67 | batuta_f162 (derivado) | bloquear2_c |

## Contagens antes → depois

- Mobile: Batuta 603 → 627 sprites (120 poses novas
  distintas); partes 56 → 56; total 5.611 → 5.635; blend
  `v_b_*` nos clips 493 → 469/904; versão 0.260.0/323 →
  0.261.0/324.
- 3DS: gfx 1.961 → 1.961 entradas; gfx.zip 30.568.181 →
  30.560.376 bytes; slots Batuta trocados 24 (3 var + 7 meio
  livres + 14 derivados f_*), livres restantes 0+0; versão
  0.236.0 → 0.237.0.
- R36S: rodolpho 187 → 187 PNG; LARG_POSE_LARGA 151 → 161;
  pinos 154 trocados; versão 2.137.0 → 2.138.0.

## Ressalvas honestas

- Folhas geradas por modelo de imagem da referência aprovada,
  não desenho à mão literal, **sem aprovação do Guigo ainda**;
  fluidez só o jogo/aparelho e o olho dele provam.
- Nenhuma folha descartada. Poses fracas mantidas:
  `taunt_batendo_peito` palma no peito vizinha da
  `vitoria_punho_peito`; `rec_aerea_giro` arqueada vizinha do
  `apanhar_aereo_arqueado`; `empurrao_palmas` com as palmas
  fundidas numa só visível; `chute_aereo_mergulho` lê joelhada
  descendente (perna não estendeu de todo);
  `entrada_apontando` com o braço sem tatuagem apontando;
  `super_disparo_punho` com barba mais curta de perfil;
  `soco_aereo_subindo` com braço tatuado embaixo e o erguido
  com tatuagem leve; `andartras_guarda_alta_ponta_pe` aéreo na
  ponta do pé (lê saltinho pra trás);
  `andar_contato_calcanhar_frente` com calcanhar pouco
  marcado; `recuo_guarda_deslizando` direção só lê no jogo;
  `bloquear_guarda_fechada`/`bloquear_agachado_fechado` com
  rosto escondido atrás dos antebraços.
- Slots semânticos aproximados onde não há slot/clip próprio
  (ressalva por pose nos manifestos): no 3DS, esquiva/tonto/
  andar trás/entrada/rolamento/rec aérea em idle/taunt/cair
  variante e 14 poses em `f_*` derivado da família; no R36S,
  andar trás/empurrão em dash variante, entrada em taunt
  variante, rolamento em esquiva variante, super em idle
  variante, levantar em cauda de cair, rec aérea/andar em
  correr variante, rasteira em agachar variante, soco aéreo
  em pular variante, punho especial em agachar variante. No
  Mobile, poses ativas (super/chute/empurrão/rasteira/soco
  aéreo/punho especial) em slot sem `hit=` pela regra da leva.
- Slots baixos (3DS var de 97px/meio de 120px, R36S
  agachar15_b/agachar_d/bloquear15_c e afins) seguem a escala
  do molde: conteúdo ocupa fração menor do canvas, igual às
  levas anteriores nesses slots. Declarado, não corrigido por
  fora do pipeline.
- Capturas host não são aparelho: desempenho/toque/áudio/heap
  do Old só o aparelho e o CI provam.

## Testes host (exit codes)

- `python3 tools/testar_gate_host_2026_12_26.py` (raiz
  jogo-luta-3ds) — exit 0 (versões 0.261.0/0.237.0/2.138.0
  lidas das fontes; escada/Sombra/autosave/3 slots/narrador).
- Mobile `python3 tools/triplo4-batuta-2026-12-26/testar_triplo4_batuta.py`
  — exit 0 (24/24 nos clips, blend 493→469, canvas/pés/chroma,
  ticks/hit vs backup, zips byte a byte, workflow 56/5635,
  Sombra sem duplicar, t_*/x_*/z_* intactas).
- Mobile testes das levas anteriores rerodados —
  `triplo4-darkness/testar_triplo4.py`, `triplo3-batuta/
  testar_triplo3_batuta.py`, `triplo3-darkness/testar_triplo3.py`,
  `triplo2-batuta/testar_triplo2_batuta.py`,
  `triplo2/testar_triplo2.py` — exit 0 os cinco (contagens
  superadas atualizadas).
- Mobile Usina `tools/usina-2026-12-26/testar_usina_2026_12_26.py`
  — exit 0 (versões do bump e pinos do gfx atualizados); HUD
  `docs/comparacao-hud-2026-12-26/testar_hud_video_2026_12_26.py`
  — exit 0 (20/20).
- Mobile `tools/captura-real/comprovacao.sh` (zera Arcade 3x,
  Robolectric; Sombra bloqueado→liberado, autosave/3 slots,
  narrador 3/5/7+, intro no log, 0 erros) — exit 0, BUILD
  SUCCESSFUL.
- Mobile captura real cenário 2 (Usina)
  `capturas-reais/triplo4-batuta-2026-12-26/captura-real-triplo4-batuta-0.261-luta.png`
  — conferida visualmente (Usina âmbar, PRIMEIRO GOLPE!,
  HUD/retratos roxos ok, botões em escada, Batuta avançando
  proporcional com barba/tatuagem/regata, sem caixa preta;
  tamanho do lutador inalterado, decisão pendente do Guigo).
- 3DS `sh tools/check_syntax.sh` — exit 0 (warnings de stub
  pré-existentes); `python3 tools/remontar_gfx.py` — exit 0;
  `tools/testar_triplo4_batuta_paridade_2026_12_26.py` —
  exit 0; paridades anteriores (triplo, triplo2, triplo2
  batuta, triplo3 darkness, triplo3 batuta, triplo4 darkness)
  — exit 0 as seis.
- 3DS `tools/captura-real/comprovacao.sh` — exit 0 (zera 3x,
  Sombra bloqueado→liberado, autosave/slots sem relock,
  narrador, reabrir ok); `capturar.sh` — exit 0,
  `3ds/capturas-reais/triplo4-batuta-2026-12-26/2026-12-26-3ds-0.237.0-triplo4-batuta-host-darkness-batuta-q198.png`
  conferida (Usina âmbar, HUD/retratos ok, ASSALTO 1, Batuta
  proporcional em guarda, sem caixa preta).
- R36S `make teste CFLAGS=-O0` — exit 0 (TESTE HEADLESS OK,
  zera 3x; pino interno LARG 151→161); paridades triplo4
  batuta + anteriores (triplo, triplo2, triplo2 batuta,
  triplo3 darkness, triplo3 batuta, triplo4 darkness) — exit 0
  as sete (LARG/título atualizados nas anteriores).
- R36S `make captura-real` — exit 0,
  `capturas-reais/triplo4-batuta-2026-12-26/2026-12-26-r36s-2.138.0-triplo4-batuta-host-darkness-batuta-frame32.png`
  conferida (Usina pintada, PRIMEIRO GOLPE!, HUD/retratos dos
  dois, garra conectando, proporcionais, sem caixa preta;
  plateia segue blocos pixel em silhueta, declarado).
- Geradores reaplicados: 0 slots regravados nas duas
  (idempotente por hash); remapear/empacotar idempotentes.
- Contatos das aplicadas (não são captura do jogo):
  `mobile/capturas-reais/triplo4-batuta-2026-12-26/contato-{batuta,3ds,r36s}-q-aplicadas.png`;
  contato das folhas em
  `opcoes/batuta-triplo4-2026-12-26/contato-24-poses.png`.

## Manifesto de subida (preparado, NÃO executado)

Subir só quando o Guigo mandar, workflow por último em cada
repo (e depois das subidas anteriores ainda locais, na ordem
das versões):

**Mobile** (Aquela-Galera-The-Fighting-Game-Mobile):
1. `app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt`
2. `app/build.gradle.kts` (0.261.0/324)
3. `tools/sprites-rodolpho-parte6.zip` (reempacotado com os 24
   `q_*`; os PNGs soltos em `app/src/main/assets/sprites/`
   não sobem, o workflow extrai dos zips)
4. Testes das levas com contagens atualizadas
   (`tools/triplo4-darkness-2026-12-26/testar_triplo4.py`,
   `tools/triplo3-batuta-2026-12-26/testar_triplo3_batuta.py`,
   `tools/triplo3-darkness-2026-12-26/testar_triplo3.py`,
   `tools/triplo2-batuta-2026-12-26/testar_triplo2_batuta.py`,
   `tools/triplo2-2026-12-26/testar_triplo2.py`),
   `tools/usina-2026-12-26/testar_usina_2026_12_26.py`
5. `README.md` e, se quiser registro,
   `tools/triplo4-batuta-2026-12-26/` (scripts + manifestos,
   sem `backups/` grandes) e
   `capturas-reais/triplo4-batuta-2026-12-26/`
6. `.github/workflows/build.yml` (56 partes/5.635 sprites) —
   por último

**3DS** (Aquela-Galera-The-Fighting-Game-3DS):
1. `source/main.c` (0.237.0)
2. `tools/gfx.zip.parte1` + `tools/gfx.zip.parte2` (gfx.zip
   inteiro não sobe; já contém os 24 slots q_*) e
   `tools/remontar_gfx.py`
3. `tools/gerar_triplo4_batuta_paridade_2026_12_26.py`,
   `tools/testar_triplo4_batuta_paridade_2026_12_26.py`,
   `tools/triplo4-batuta-paridade-2026-12-26.json`,
   `tools/testar_triplo2_paridade_2026_12_26.py` (janela do
   README), `README.md`, captura em
   `capturas-reais/triplo4-batuta-2026-12-26/`
4. `.github/workflows/build.yml` (comentário de tamanho) —
   por último

**R36S** (Aquela-Galera-The-Fighting-Game-R36S):
1. `src/main.c` (2.138.0, pinos, LARG 161)
2. `tools/sprites-rodolpho-parte1.zip`,
   `tools/sprites-rodolpho-parte2.zip`
3. `tools/testar_triplo4_batuta_paridade_2026_12_26.py`,
   `tools/triplo4-batuta-paridade-2026-12-26.json`, testes de
   paridade anteriores com LARG/título atualizados, `README.md`,
   captura em `capturas-reais/triplo4-batuta-2026-12-26/`
   (workflow/`port.json` sem mudança)

Depois de subir: esperar CI verde nas três, baixar e só então
chamar o Guigo pra testar (celular primeiro, desinstalar
antigo/instalar novo; depois 3DS/R36S). Verde não é pronto
nem igual ao vídeo.
