# Triplo 3 do Darkness aplicado nas três versões — 2026-12-26 (LOCAL, sem subir, não pronto)

As 24 poses novas `y_*` do Darkness de
`opcoes/darkness-triplo3-2026-12-26/` (folhas geradas da opção D,
conferidas visualmente, ainda sem aprovação do Guigo) aplicadas
localmente: **Mobile 0.257.0/code320 → 0.258.0/code321**,
**3DS 0.233.0 → 0.234.0**, **R36S 2.134.0 → 2.135.0**.
**Nada subiu ao GitHub, sem CI.** Estado honesto segue
**60% / faltam 40%**: não é desenho à mão literal, não está
igual ao vídeo, falta aparelho e o Guigo ver/aprovar lado a
lado. Jhonatan fora em tudo. Darkness passa a 96 poses novas
distintas (24 `w_` + 24 `t_` + 24 `x_` + 24 `y_`).

## Mobile 0.258.0

- **Recorte** (`aplicar_triplo3.py`, molde
  `tools/triplo2-2026-12-26/`): chroma verde amostrado dos
  cantos, componentes conectados (vizinha fundida dividida pelo
  centro mais perto — pés de `correr_contato`/`esquiva_mergulho`
  vizinhos na folha 3 saíram limpos, sem fragmento), escala
  uniforme por folha pela referência em pé (folha1
  andartras_passagem → 435px, folha3 entrada_chegada → 435px;
  folha2 rekka2_cruzado → 360px e folha4 backdash_pouso →
  380px, referências em guarda/lunge mais baixas que o em pé
  inteiro, alvo proporcional pra não inflar as baixas). Canvas
  comum altura 520, pés na base, 24 PNGs em
  `app/src/main/assets/sprites/guigo/skin1/y_*.png`
  (Darkness 562 → 586 sprites). Contato das aplicadas conferido
  visualmente: sem fragmento de vizinha, sem halo verde;
  `y_vitoria_final` capeada pelo canvas 520 (garras pro céu).
- **Clips** (`remapear_clips.py`, trocas em `trocas-clips.json`):
  cada `y_*` substitui UM slot blend `w_b_*` sem `hit=` do clip
  semântico, mantendo ticks/dx/dy/esc/rot/smear/ghost/hurt/hit.
  Blend nos clips do Darkness: **558 → 534 de 952 slots**.
  Ressalvas: poses ativas (rekka2/rekka3/garra aérea/varrida)
  em slot sem `hit=` pela regra da leva.
- **Sombra (decisão: NÃO duplicar):** a cópia do Sombra usa
  `def = LUTADORES[estilo]` em `criarLutador` e o desenho usa
  `defSprite = l.def` com `sombraProprio = false`; copiando o
  Darkness, `obterSprite` lê `sprites/guigo/skin1/y_*.png`.
  Nenhum `y_*` duplicado na pasta sombra (teste trava isso e
  confere as linhas da prova no código).
- **fatorPose/preload:** subfunção nova `fatorPoseY20261226`
  (24 entradas 1.1818f) ligada na cadeia depois do XB e antes
  do `1f` final; `POSES_PRELOAD_TRIPLO3` só no ramo guigo.
- **Versão/workflow/zips:** `VERSAO_JOGO` 0.258.0 com
  comentário da leva, gradle code321, entrada no topo do
  README; `empacotar_zips.py` acrescentou os 24 `y_*` em
  `tools/sprites-guigo-parte8.zip` (5.452.882 bytes), workflow
  em **55 partes / 5.563 sprites** (era 55/5.539), comentário
  Darkness 586 + Batuta 579. Backups pré-leva em `backups/`
  (MainActivity, gradle, workflow, README, zips guigo 1–8, e
  os das irmãs). Testes das levas anteriores atualizados só
  nas contagens superadas (versão/workflow/cadeia fatorPose).

## 3DS 0.234.0

- Gerador `3ds/tools/gerar_triplo3_darkness_paridade_2026_12_26.py
  triplo3-3ds` (molde do gerador Batuta): cada pose entra na
  **imagem** de um slot `var`/`meio` livre da família semântica
  (Darkness livres eram 19 var + 22 meio; usados 11 var + 13
  meio, **restam 8 var + 9 meio**; nenhum slot das 264 `t_*`
  nem das `x_*` tocado — trava no gerador contra os dois
  manifestos), sem token/clip/tick/atlas novo. Escala pela
  fração de conteúdo, pés na base do slot; 2 canvas alargados
  sem deformar (rekka2 var50 1,423, rekka3 var39 1,035).
  Manifesto `3ds/tools/triplo3-darkness-paridade-2026-12-26.json`
  com ressalvas de slot (ex.: tonto direita/cabeça baixa em hit
  variante porque só havia um slot tonto livre; andar
  trás/virar em passo de andar variante; dash início em correr
  variante).
- `gfx.zip` remontado inteiro de `gfx/`: **1.961 entradas**
  (iguais), 30.541.480 bytes (era 30.630.420), sha256
  `b1e59977…b32e1`; `tools/gfx.zip.parte1/2` repartidas,
  `TAMANHO_ESPERADO`/`SHA256_ESPERADO` de
  `tools/remontar_gfx.py` atualizados, comentário de tamanho
  no workflow. Bump só `#define VERSAO_JOGO` + comentário em
  `source/main.c`; entrada no README. Atlas da captura real
  regenerado pelo `gerar_atlas.py` sem erro (comprovação/
  captura host abaixo).

## R36S 2.135.0

- Mesmo gerador `triplo3-r36s`: slot variante `_b`/`_c`/`_d`
  livre da família (guigo segue 187 PNG, nenhum slot `t_*`/`x_*`
  tocado), manifesto `tools/triplo3-darkness-paridade-2026-12-26.json`
  no repo R36S com ressalvas. **Nenhum canvas alargado** nesta
  leva: `LARG_POSE_LARGA` segue com **143 entradas** (tabela
  mesclada emitida em `larg-pose-larga-mesclada.txt` desta
  pasta, idêntica à do `src/main.c`; o permille 1868 da
  `vitoria2_b` já existia e foi preservado).
- Bump `#define VERSAO` 2.135.0 + comentário e **todos os 154
  pinos** `strcmp(VERSAO,"2.134.0")` → `"2.135.0"` (nenhum
  pino 2.134.0 sobrando). `tools/sprites-guigo-parte1/2/3.zip`
  reempacotados (79/70/38 PNG). README título + entrada.
  Workflow e `port.json` sem mudança de contagem. Testes de
  paridade das levas anteriores atualizados só na janela do
  README/título.

## Trocas pose → slot/clip

| pose | Mobile (clip quadro ← slot) | 3DS slot | R36S slot |
|---|---|---|---|
| y_tonto_esquerda | CLIP_TONTO_DARKNESS q10 ← w_b_apanhar_idle67 | meio_darkness_03 | tonto_c |
| y_tonto_direita | CLIP_TONTO_DARKNESS q19 ← w_b_apanhar_idle33 | meio_darkness_04 | tonto2_b |
| y_tonto_cabeca_baixa | CLIP_TONTO_DARKNESS q28 ← w_b_apanhar_idle67 | meio_darkness_16 | tonto2_c |
| y_andartras_passagem | CLIP_ANDAR_TRAS_DARKNESS q6 ← w_b_andar_andar267 | meio_darkness_08 | andar2_b |
| y_andartras_calcanhar | CLIP_ANDAR_TRAS_DARKNESS q10 ← w_b_andar_andar267 | meio_darkness_09 | andar3_b |
| y_virar_costas | CLIP_VIRAR_DARKNESS q5 ← w_b_idle_idle233 | darkness_var34 | virar2_b |
| y_rolamento_inicio | CLIP_ROLAMENTO_DARKNESS q5 ← w_b_pular_pular233 | darkness_var02 | esquiva_b |
| y_rolamento_fim | CLIP_ROLAMENTO_DARKNESS q19 ← w_b_idle2_agachar33 | meio_darkness_25 | levantar25_b |
| y_derrota_joelhos | CLIP_DERROTA_DARKNESS q15 ← w_b_cair_levantar33 | darkness_var45 | cair_c |
| y_rekka2_cruzado | CLIP_GARRAS_REKKA2 q11 ← w_b_garra_prep_garra33 | darkness_var50 | soco_c |
| y_rekka3_descendente | CLIP_GARRAS_REKKA3 q13 ← w_b_garra_prep_garra33 | darkness_var39 | soco25_c |
| y_garra_aerea_mergulho | CLIP_GARRA_AEREA q8 ← w_b_garra_prep_garra33 | darkness_var08 | pular_b |
| y_entrada_chegada | CLIP_ENTRADA_DARKNESS q16 ← w_b_entrada_idle67 | meio_darkness_20 | idle2_c |
| y_vitoria_final | CLIP_VITORIA_DARKNESS q21 ← w_b_vitoria_idle33 | meio_darkness_18 | vitoria2_b |
| y_defender_agachado_impacto | CLIP_IMPACTO_GUARDA_AGACHADO_DARKNESS q6 ← w_b_idle2_agachar33 | meio_darkness_24 | bloquear_b |
| y_correr_passagem | CLIP_CORRER_DARKNESS q5 ← w_b_correr_pular67 | meio_darkness_26 | correr_c |
| y_correr_contato | CLIP_CORRER_DARKNESS q11 ← w_b_correr_pular67 | meio_darkness_27 | correr_d |
| y_esquiva_mergulho | CLIP_ESQUIVA_DARKNESS q9 ← w_b_idle2_agachar67 | darkness_var07 | esquiva_c |
| y_garra_baixa_varrida | CLIP_GARRA_RASTEIRA q9 ← w_b_idle2_agachar33 | meio_darkness_23 | agachar_c |
| y_dash_inicio | CLIP_DASH_FRENTE_DARKNESS q4 ← w_b_correr_pular33 | darkness_var48 | dash4_b |
| y_backdash_pouso | CLIP_DASH_TRAS_DARKNESS q9 ← w_b_correr_pular33 | darkness_var04 | dash3_c |
| y_pular_subida | CLIP_PULAR_DARKNESS q4 ← w_b_correr_pular67 | darkness_var05 | pular2_b |
| y_pouso_agachado | CLIP_POUSO_AGACHADO_DARKNESS q6 ← w_b_idle2_agachar33 | meio_darkness_14 | agachar2_c |
| y_taunt_garra_baixa | CLIP_TAUNT_DARKNESS q17 ← w_b_taunt_idle67 | darkness_var38 | taunt_c |

## Contagens antes → depois

- Mobile: Darkness 562 → 586 sprites (96 poses novas
  distintas); partes 55 → 55; total 5.539 → 5.563; blend
  `w_b_*` nos clips 558 → 534/952; versão 0.257.0/320 →
  0.258.0/321.
- 3DS: gfx 1.961 → 1.961 entradas; gfx.zip 30.630.420 →
  30.541.480 bytes; slots Darkness trocados 24 (11 var + 13
  meio), livres restantes 8 var + 9 meio; versão
  0.233.0 → 0.234.0.
- R36S: guigo 187 → 187 PNG; LARG_POSE_LARGA 143 → 143;
  pinos 154 trocados; versão 2.134.0 → 2.135.0.

## Ressalvas honestas

- Folhas geradas por modelo de imagem da referência aprovada,
  não desenho à mão literal, **sem aprovação do Guigo ainda**;
  fluidez só o jogo/aparelho e o olho dele provam.
- Das folhas, mantidas: `andartras_passagem/calcanhar` só leem
  a direção no movimento (cabelo/casaco voam pra trás);
  `rekka3_descendente` lê o fim do rasgo, não o meio do arco;
  `correr_contato` com o pé da frente sem contato claro;
  `taunt_garra_baixa` com sorriso de dentes bem marcado
  (primeira candidata a refazer se ele estranhar);
  `vitoria_final` capeada pelo canvas 520 no Mobile.
- Slots semânticos aproximados onde não há slot/clip próprio
  (ressalva por pose nos manifestos): tonto direita/cabeça
  baixa no 3DS em hit variante; andar trás/virar no 3DS/R36S
  em passo de andar variante; rolamento início em cair/esquiva
  variante; rekka2/3 em soco/assinatura variante; garra aérea
  em pular variante; entrada no R36S em idle variante; dash
  início no 3DS em correr variante; pouso agachado no 3DS em
  cair variante. No Mobile, poses ativas em slot sem `hit=`
  pela regra da leva.
- No R36S, slots baixos (`cair_c` 185×78 derrota joelhos,
  `levantar25_b` 232×171 rolamento fim) seguem a escala do
  molde `t_`: conteúdo ocupa fração menor do canvas, igual ao
  que as levas anteriores já faziam nesses slots. Declarado,
  não corrigido por fora do pipeline.
- Capturas host não são aparelho: desempenho/toque/áudio/heap
  do Old só o aparelho e o CI provam.

## Testes host (exit codes)

- `python3 tools/testar_gate_host_2026_12_26.py` (raiz
  jogo-luta-3ds) — exit 0 (versões 0.258.0/0.234.0/2.135.0
  lidas das fontes; escada/Sombra/autosave/3 slots/narrador).
- Mobile `python3 tools/triplo3-darkness-2026-12-26/testar_triplo3.py`
  — exit 0 (24/24 nos clips, blend 558→534, canvas/pés/chroma,
  ticks/hit vs backup, zips byte a byte, workflow 55/5563,
  Sombra sem duplicar, t_*/x_* intactas).
- Mobile testes das levas anteriores rerodados —
  `tools/triplo2-2026-12-26/testar_triplo2.py` exit 0 e
  `tools/triplo2-batuta-2026-12-26/testar_triplo2_batuta.py`
  exit 0 (contagens superadas atualizadas).
- Mobile `tools/captura-real/comprovacao.sh` (zera Arcade 3x,
  Robolectric; Sombra bloqueado→liberado, autosave/3 slots,
  narrador 3/5/7+, intro no log) — exit 0, BUILD SUCCESSFUL.
- Mobile captura real cenário 2 (Usina)
  `capturas-reais/triplo3-darkness-2026-12-26/captura-real-triplo3-0.258-luta.png`
  — conferida visualmente (Usina, PRIMEIRO GOLPE!, HUD/
  retratos ok, Darkness/Batuta proporcionais, sem caixa preta;
  corrente/barril perto do nome BATUTA segue defeito antigo do
  cenário; as duas primeiras tentativas falharam por lock do
  Gradle com outra instância paralela, não pelo jogo).
- 3DS `sh tools/check_syntax.sh` — exit 0 (warnings de stub
  pré-existentes); `python3 tools/remontar_gfx.py` — exit 0;
  `python3 tools/testar_triplo3_darkness_paridade_2026_12_26.py`
  — exit 0; `tools/testar_triplo2_batuta_paridade_2026_12_26.py`
  — exit 0; `tools/testar_triplo2_paridade_2026_12_26.py` —
  exit 0; `tools/testar_triplo_paridade_2026_12_25.py` —
  exit 0 (264 intactas).
- 3DS `tools/captura-real/comprovacao.sh` — exit 0 (zera 3x,
  Sombra bloqueado→liberado, autosave/slots sem relock,
  narrador, reabrir ok); `capturar.sh` — exit 0,
  `3ds/capturas-reais/2026-12-26-madrugada/2026-12-26-3ds-0.234.0-triplo3-host-darkness-batuta-q198.png`
  conferida (HUD/retratos ok, ASSALTO 1, Darkness no redemoinho
  do teleporte, Batuta proporcional, sem caixa preta).
- R36S `make teste CFLAGS=-O0` — exit 0 (TESTE HEADLESS OK,
  zera 3x); `python3 tools/testar_triplo3_darkness_paridade_2026_12_26.py`
  — exit 0 (LARG 143, pinos 154);
  `tools/testar_triplo2_batuta_paridade_2026_12_26.py` —
  exit 0; `tools/testar_triplo2_paridade_2026_12_26.py` —
  exit 0; `tools/testar_triplo_paridade_2026_12_25.py` —
  exit 0.
- R36S `make captura-real` — exit 0,
  `capturas-reais/2026-12-26-madrugada/2026-12-26-r36s-2.135.0-triplo3-host-darkness-batuta-frame32.png`
  conferida (Usina, HUD/retratos dos dois, garra conectando,
  proporcionais, sem caixa preta).
- Geradores reaplicados: 0 slots regravados nas duas
  (idempotente por hash).
- Contatos das aplicadas (não são captura do jogo):
  `mobile/capturas-reais/triplo3-darkness-2026-12-26/contato-{darkness,3ds,r36s}-y-aplicadas.png`.

## Manifesto de subida (preparado, NÃO executado)

Subir só quando o Guigo mandar, workflow por último em cada
repo (e depois das subidas anteriores ainda locais, na ordem
das versões):

**Mobile** (Aquela-Galera-The-Fighting-Game-Mobile):
1. `app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt`
2. `app/build.gradle.kts` (0.258.0/321)
3. `tools/sprites-guigo-parte8.zip` (reempacotado com os 24
   `y_*`; os PNGs soltos em `app/src/main/assets/sprites/`
   não sobem, o workflow extrai dos zips)
4. `README.md` e, se quiser registro,
   `tools/triplo3-darkness-2026-12-26/` (scripts + manifestos,
   sem `backups/` grandes) e
   `capturas-reais/triplo3-darkness-2026-12-26/`
5. `.github/workflows/build.yml` (55 partes/5.563 sprites) —
   por último

**3DS** (Aquela-Galera-The-Fighting-Game-3DS):
1. `source/main.c` (0.234.0)
2. `tools/gfx.zip.parte1` + `tools/gfx.zip.parte2` (gfx.zip
   inteiro não sobe) e `tools/remontar_gfx.py`
3. `tools/gerar_triplo3_darkness_paridade_2026_12_26.py`,
   `tools/testar_triplo3_darkness_paridade_2026_12_26.py`,
   `tools/triplo3-darkness-paridade-2026-12-26.json`,
   `README.md`, captura em
   `capturas-reais/2026-12-26-madrugada/`
4. `.github/workflows/build.yml` (comentário de tamanho) —
   por último

**R36S** (Aquela-Galera-The-Fighting-Game-R36S):
1. `src/main.c` (2.135.0, pinos; LARG segue 143)
2. `tools/sprites-guigo-parte1.zip`,
   `tools/sprites-guigo-parte2.zip`,
   `tools/sprites-guigo-parte3.zip`
3. `tools/testar_triplo3_darkness_paridade_2026_12_26.py`,
   `tools/triplo3-darkness-paridade-2026-12-26.json`,
   `README.md`, captura em
   `capturas-reais/2026-12-26-madrugada/`
   (workflow/`port.json` sem mudança)

Depois de subir: esperar CI verde nas três, baixar e só então
chamar o Guigo pra testar (celular primeiro, desinstalar
antigo/instalar novo; depois 3DS/R36S). Verde não é pronto
nem igual ao vídeo.
