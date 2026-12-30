# Triplo 4 do Darkness + Usina nova + testes vermelhos — 2026-12-26 (LOCAL, sem subir, não pronto)

Rodada inteira fechada num bump só: **Mobile 0.259.0/code322 →
0.260.0/code323**, **3DS 0.235.0 → 0.236.0**, **R36S 2.136.0 →
2.137.0**, comentários de versão citando
`TRIPLO4_DARKNESS_2026_12_26 + USINA_2026_12_26` e os testes
vermelhos obsoletos, entrada no topo do README das três.
**Nada subiu ao GitHub, sem CI.** Estado honesto segue
**60% / faltam 40%**: não é desenho à mão literal, não está
igual ao vídeo, falta aparelho e o Guigo ver/aprovar lado a
lado. Jhonatan fora em tudo. Darkness passa a 120 poses novas
distintas (24 `w_` + 24 `t_` + 24 `x_` + 24 `y_` + 24 `k_`).

Frentes da rodada já feitas por outras mãos e só bumpadas aqui:
fundo novo da Usina do Metal nas três (`tools/usina-2026-12-26/`,
âmbar, véu leve, R36S carregando `gamedata/cenarios/bar.png`) e
os 4 testes vermelhos resolvidos como obsoletos
(`docs/testes-vermelhos-2026-12-26/`, exit 0, sem tocar código
do jogo). Esta frente aplicou a leva triplo4 e fechou o bump.

## Mobile 0.260.0

- **Recorte** (`aplicar_triplo4.py`, molde triplo3): folhas
  1600×800 em grade 3 colunas × 2 linhas (leitura
  esquerda→direita, cima→baixo), chroma verde amostrado dos
  cantos, componentes conectados (vizinha fundida dividida pelo
  centro mais perto), escala uniforme por folha pela referência
  em pé (folha1 defender_passo_tras → 435px, folha3
  idle_respiracao_alta → 435px, folha4 vitoria_garra_peito →
  435px; folha2 garra_gancho_curto → 370px, referência em
  guarda/lunge mais baixa que o em pé inteiro, alvo
  proporcional pra não inflar as cargas baixas). Canvas comum
  altura 520, pés na base, 24 PNGs em
  `app/src/main/assets/sprites/guigo/skin1/k_*.png`
  (Darkness 586 → 610 sprites). Contato das aplicadas conferido
  visualmente: sem fragmento de vizinha, sem halo verde,
  proporção consistente, magrinho/cabelão roxo/garras abertas.
- **Clips** (`remapear_clips.py`, trocas em `trocas-clips.json`):
  cada `k_*` substitui UM slot blend `w_b_*` sem `hit=` do clip
  semântico, mantendo ticks/dx/dy/esc/rot/smear/ghost/hurt/hit.
  Blend nos clips do Darkness: **534 → 510 de 952 slots**.
  Chute médio foi pro `CLIP_GARRA_LARGO` (ataque 2 no chão do
  Darkness, o clip que usa `w_chute` com `HIT_CHUTE`; não há
  clip de chute genérico dele). Ressalvas: poses ativas
  (rekka1/garras/chute) em slot sem `hit=` pela regra da leva.
- **Sombra (decisão: NÃO duplicar):** a cópia do Sombra usa
  `def = LUTADORES[estilo]` em `criarLutador` e o desenho usa
  `defSprite = l.def` com `sombraProprio = false`; copiando o
  Darkness, `obterSprite` lê `sprites/guigo/skin1/k_*.png`.
  Nenhum `k_*` duplicado na pasta sombra (teste trava isso e
  confere as linhas da prova no código).
- **fatorPose/preload:** subfunção nova `fatorPoseK20261226`
  (24 entradas 1.1818f) ligada na cadeia depois do ZB e antes
  do `1f` final; `POSES_PRELOAD_TRIPLO4` só no ramo guigo.
- **Versão/workflow/zips:** `VERSAO_JOGO` 0.260.0 com
  comentário da rodada, gradle code323, entrada no topo do
  README; `empacotar_zips.py` acrescentou os 24 `k_*` em
  `tools/sprites-guigo-parte8.zip` (9.501.801 bytes), workflow
  em **56 partes / 5.611 sprites** (era 56/5.587), comentário
  Darkness 610 + Batuta 603. Backups pré-leva em `backups/`
  (MainActivity, gradle, workflow, README, zips guigo 1–8, e
  os das irmãs). Testes das levas anteriores atualizados só
  nas contagens superadas (versão/workflow/cadeia fatorPose/
  blend).

## 3DS 0.236.0

- Gerador `3ds/tools/gerar_triplo4_darkness_paridade_2026_12_26.py
  triplo4-3ds` (molde triplo3): cada pose entra na **imagem**
  de um slot `var`/`meio` livre da família semântica.
  **Livres reais do Darkness conferidos nos manifestos
  t/x/y: 8 var + 9 meio = 17** (a triplo3 do Batuta usou slots
  do Batuta, não do Darkness). Faltaram 7: entraram em slot
  **derivado `f_*` da mesma família**, sem tocar nenhum slot
  `t_*`/`x_*`/`y_*` (trava no gerador contra os três
  manifestos): apanhar_cabeca_tras `darkness_f166` hit_b,
  agachar_descendo `f160` agachar15, agachar_subindo `f161`
  agachar25, chute_medio_prep `f49` chute25,
  chute_medio_extensao `f38` chute2, especial_prep `f182`
  agachar_b, super_prep `f189` agachar2_b. **Livres restantes:
  0 var + 0 meio.** Sem token/clip/tick/atlas novo. Escala pela
  fração de conteúdo, pés na base do slot; 6 canvas alargados
  sem deformar (chute extensão f38 1,751, pular descida var22
  1,233, agachar descendo f160 1,183, defender var31 1,153,
  rekka recupera var24 1,128, andar var44 1,105). Manifesto
  `3ds/tools/triplo4-darkness-paridade-2026-12-26.json` com
  ressalvas de slot.
- `gfx.zip` remontado inteiro de `gfx/` (**fundo Usina novo
  preservado**, `cenario_bar.png` byte a byte igual ao
  `usina-448x252.png`): **1.961 entradas** (iguais),
  30.568.181 bytes (era 30.549.983 com a Usina nova),
  sha256 `19c79466…231`; `tools/gfx.zip.parte1/2` repartidas,
  `TAMANHO_ESPERADO`/`SHA256_ESPERADO` de
  `tools/remontar_gfx.py` atualizados, comentário de tamanho
  no workflow. Bump `#define VERSAO_JOGO` + comentário em
  `source/main.c`; entrada no README. Atlas da captura real
  regenerado pelo `gerar_atlas.py` sem erro (comprovação/
  captura host abaixo).

## R36S 2.137.0

- Mesmo gerador `triplo4-r36s`: slot variante `_b`/`_c`/`_d`
  livre da família (guigo segue 187 PNG, nenhum slot
  `t_*`/`x_*`/`y_*` tocado), manifesto
  `tools/triplo4-darkness-paridade-2026-12-26.json` no repo
  R36S com ressalvas. **1 canvas alargado**: chute2_c 1,789 →
  `LARG_POSE_LARGA` **150 → 151 entradas** (tabela mesclada em
  `larg-pose-larga-mesclada.txt` desta pasta, aplicada no
  `src/main.c`; pino interno do autoteste headless atualizado
  150 → 151).
- Bump `#define VERSAO` 2.137.0 + comentário e **todos os 154
  pinos** `strcmp(VERSAO,"2.136.0")` → `"2.137.0"` (nenhum
  pino 2.136.0 sobrando). `tools/sprites-guigo-parte1/2/3.zip`
  reempacotados (78/71/38 PNG). README título + entrada.
  Workflow e `port.json` sem mudança de contagem
  (`gamedata/` inteiro sobe, `cenarios/bar.png` entra sem
  contagem nova). Testes de paridade das levas anteriores
  atualizados só em LARG/título do README.

## Trocas pose → slot/clip

| pose | Mobile (clip quadro ← slot) | 3DS slot | R36S slot |
|---|---|---|---|
| k_defender_impacto_alto | CLIP_IMPACTO_GUARDA_DARKNESS q6 ← w_b_idle_defender67 | darkness_var31 | bloquear_c |
| k_defender_passo_tras | CLIP_SAIR_GUARDA_PASSO_DARKNESS q3 ← w_b_idle_idle267 | meio_darkness_10 | bloquear_d |
| k_apanhar_cabeca_tras | CLIP_APANHAR_DARKNESS q3 ← w_b_apanhar_idle67 | darkness_f166 (derivado) | hit2_c |
| k_apanhar_barriga_dobrado | CLIP_APANHAR_DARKNESS q12 ← w_b_apanhar_idle33 | meio_darkness_01 | tonto3_b |
| k_cair_girando_lado | CLIP_CAIR_DARKNESS q12 ← w_b_cair_levantar67 | meio_darkness_00 | cair15_c |
| k_levantar_apoio_garra | CLIP_LEVANTAR_DARKNESS q7 ← w_b_cair_levantar33 | meio_darkness_13 | cair25_c |
| k_rekka1_prep_baixa | CLIP_GARRA_REKKA1 q5 ← w_b_idle_idle267 | meio_darkness_11 | esquiva3_b |
| k_rekka1_recupera | CLIP_GARRA_REKKA1 q16 ← w_b_idle_idle233 | darkness_var24 | esquiva3_c |
| k_garra_dupla_descendente | CLIP_GARRA_DESCENDENTE q7 ← w_b_idle_soco33 | meio_darkness_17 | taunt2_b |
| k_garra_gancho_curto | CLIP_GARRA_GANCHO q8 ← w_b_garra_prep_garra33 | darkness_var42 | taunt2_c |
| k_especial_prep_agachado | CLIP_GARRA_ESPECIAL_DARKNESS q6 ← w_b_especial_prep_especial67 | darkness_f182 (derivado) | agachar25_c |
| k_super_prep_ajoelhado | CLIP_MAX_DARKNESS q4 ← w_b_super_prep_super33 | darkness_f189 (derivado) | agachar_d |
| k_idle_respiracao_alta | CLIP_IDLE_DARKNESS q1 ← w_b_idle_idle267 | darkness_var20 | idle3_b |
| k_idle_garra_baixando | CLIP_IDLE_DARKNESS q6 ← w_b_idle_idle267 | darkness_var37 | idle3_c |
| k_agachar_descendo | CLIP_DESCER_DARKNESS q4 ← w_b_idle2_agachar33 | darkness_f160 (derivado) | agachar15_b |
| k_agachar_subindo | CLIP_SUBIR_DARKNESS q4 ← w_b_idle2_agachar33 | darkness_f161 (derivado) | agachar15_c |
| k_chute_medio_prep | CLIP_GARRA_LARGO q5 ← w_b_chute_prep_chute67 | darkness_f49 (derivado) | chute15_c |
| k_chute_medio_extensao | CLIP_GARRA_LARGO q9 ← w_b_chute_prep_chute33 | darkness_f38 (derivado) | chute2_c |
| k_entrada_virada_casaco | CLIP_ENTRADA_DARKNESS q12 ← w_b_garra_prep_garra67 | meio_darkness_21 | esquiva2_c |
| k_vitoria_garra_peito | CLIP_VITORIA_DARKNESS q12 ← w_b_vitoria_idle67 | darkness_var47 | vitoria25_b |
| k_taunt_chama_garras | CLIP_TAUNT_DARKNESS q9 ← w_b_taunt_idle33 | meio_darkness_05 | taunt15_b |
| k_andar_contato_frente | CLIP_ANDAR_DARKNESS q8 ← w_b_andar_andar267 | darkness_var44 | dash2_c |
| k_correr_suspensao | CLIP_CORRER_DARKNESS q10 ← w_b_correr_pular33 | meio_darkness_22 | correr15_b |
| k_pular_descida_garra | CLIP_PULAR_DARKNESS q11 ← w_b_pular_pular267 | darkness_var22 | pular15_b |

## Contagens antes → depois

- Mobile: Darkness 586 → 610 sprites (120 poses novas
  distintas); partes 56 → 56; total 5.587 → 5.611; blend
  `w_b_*` nos clips 534 → 510/952; versão 0.259.0/322 →
  0.260.0/323.
- 3DS: gfx 1.961 → 1.961 entradas; gfx.zip 30.549.983 →
  30.568.181 bytes; slots Darkness trocados 24 (8 var + 9
  meio livres + 7 derivados f_*), livres restantes 0+0;
  versão 0.235.0 → 0.236.0.
- R36S: guigo 187 → 187 PNG; LARG_POSE_LARGA 150 → 151;
  pinos 154 trocados; versão 2.136.0 → 2.137.0.

## Decisão pendente (não mexido nesta rodada)

- **Tamanho do lutador no Mobile**: referência (vídeo/
  comparação) ~50% da altura da tela; Mobile hoje ~62–67%
  (cabeça encosta no HUD), 3DS ~50%, R36S ~40%
  (`docs/comparacao-hud-2026-12-26/README.md` item 9).
  Opções pra ele votar: (A) manter ~62–67% (lutador grandão,
  leitura fácil no celular); (B) reduzir pra ~50% igual à
  referência (mais cenário visível, cabeça longe do HUD);
  (C) meio-termo ~56%. Nada foi mexido; decisão do Guigo.

## Ressalvas honestas

- Folhas geradas por modelo de imagem da referência aprovada,
  não desenho à mão literal, **sem aprovação do Guigo ainda**;
  fluidez só o jogo/aparelho e o olho dele provam.
- Das folhas, mantidas: `defender_impacto_alto` com rosto
  escondido atrás dos antebraços/cabelo; `rekka1_recupera`
  com a garra de trás enrolada, lê quase punho de longe
  (primeira candidata a refazer se ele estranhar);
  `agachar_descendo` já com mão no chão (fim da descida, não
  o meio); `especial_prep_agachado`/`super_prep_ajoelhado`
  com cabelo cobrindo o rosto (leitura pela silhueta);
  `chute_medio_prep/extensao` são chute médio, não baixo — o
  buraco do chute baixo segue aberto pra próxima leva.
- Slots semânticos aproximados onde não há slot/clip próprio
  (ressalva por pose nos manifestos): no 3DS, defender passo/
  entrada/vitória/andar/correr em idle variante, rekka/garras
  em taunt/idle variante, levantar em cauda de cair; no R36S,
  rekka em esquiva variante, garras em taunt variante, andar
  em dash variante, entrada em esquiva variante. No Mobile,
  poses ativas em slot sem `hit=` pela regra da leva.
- Slots baixos (3DS var de 97px, R36S agachar15_b/dash2_c e
  afins) seguem a escala do molde: conteúdo ocupa fração
  menor do canvas, igual às levas anteriores nesses slots.
  Declarado, não corrigido por fora do pipeline.
- Capturas host não são aparelho: desempenho/toque/áudio/heap
  do Old só o aparelho e o CI provam.

## Testes host (exit codes)

- `python3 tools/testar_gate_host_2026_12_26.py` (raiz
  jogo-luta-3ds) — exit 0 (versões 0.260.0/0.236.0/2.137.0
  lidas das fontes; escada/Sombra/autosave/3 slots/narrador).
- Mobile `python3 tools/triplo4-darkness-2026-12-26/testar_triplo4.py`
  — exit 0 (24/24 nos clips, blend 534→510, canvas/pés/chroma,
  ticks/hit vs backup, zips byte a byte, workflow 56/5611,
  Sombra sem duplicar, t_*/x_*/y_* intactas, Usina no asset).
- Mobile testes das levas anteriores rerodados —
  `triplo3-darkness/testar_triplo3.py`, `triplo3-batuta/
  testar_triplo3_batuta.py`, `triplo2/testar_triplo2.py`,
  `triplo2-batuta/testar_triplo2_batuta.py` — exit 0 os quatro
  (contagens superadas atualizadas).
- Mobile Usina `tools/usina-2026-12-26/testar_usina_2026_12_26.py`
  — exit 0 (versões do bump e pinos do gfx atualizados);
  HUD `docs/comparacao-hud-2026-12-26/testar_hud_video_2026_12_26.py`
  — exit 0 (20/20).
- Os 4 testes vermelhos resolvidos — `3ds/tools/test_hud_retrato.py`,
  `3ds/tools/test_sombra_nome_combo_hud.py`,
  `mobile/tools/testar_hud_retrato_v304.py`,
  `mobile/tools/testar_botoes_video_2026_12_22.py` — exit 0
  os quatro.
- Mobile `tools/captura-real/comprovacao.sh` (zera Arcade 3x,
  Robolectric; Sombra bloqueado→liberado, autosave/3 slots,
  narrador 3/5/7+, intro no log) — exit 0, BUILD SUCCESSFUL.
- Mobile captura real cenário 2 (Usina nova)
  `capturas-reais/triplo4-darkness-2026-12-26/captura-real-triplo4-0.260-luta.png`
  — conferida visualmente (Usina nova âmbar, PRIMEIRO GOLPE!,
  HUD/retratos roxos ok, botões em escada, guindaste recuado
  fora do nome BATUTA, sem caixa preta; lutadores ~62–67% da
  tela, decisão pendente acima).
- 3DS `sh tools/check_syntax.sh` — exit 0 (warnings de stub
  pré-existentes; pegou e corrigiu `*/` no comentário de
  versão que fechava o bloco); `python3 tools/remontar_gfx.py`
  — exit 0; `tools/testar_triplo4_darkness_paridade_2026_12_26.py`
  — exit 0; paridades anteriores (triplo, triplo2, triplo2
  batuta, triplo3 darkness, triplo3 batuta) — exit 0 as cinco.
- 3DS `tools/captura-real/comprovacao.sh` — exit 0 (zera 3x,
  Sombra bloqueado→liberado, autosave/slots sem relock,
  narrador, reabrir ok); `capturar.sh` — exit 0,
  `3ds/capturas-reais/triplo4-darkness-2026-12-26/2026-12-26-3ds-0.236.0-triplo4-host-darkness-batuta-q198.png`
  conferida (Usina nova âmbar, HUD/retratos ok, ASSALTO 1,
  Darkness no redemoinho do teleporte, Batuta proporcional,
  sem caixa preta).
- R36S `make teste CFLAGS=-O0` — exit 0 (TESTE HEADLESS OK,
  zera 3x; pino interno LARG 150→151); paridades triplo4 +
  anteriores (triplo, triplo2, triplo2 batuta, triplo3
  darkness, triplo3 batuta) — exit 0 as seis (LARG/título
  atualizados nas anteriores).
- R36S `make captura-real` — exit 0,
  `capturas-reais/triplo4-darkness-2026-12-26/2026-12-26-r36s-2.137.0-triplo4-host-darkness-batuta-frame32.png`
  conferida (Usina nova pintada, PRIMEIRO GOLPE!, HUD/retratos
  dos dois, garra conectando, proporcionais, sem caixa preta;
  plateia segue blocos pixel em silhueta, declarado).
- Geradores reaplicados: 0 slots regravados nas duas
  (idempotente por hash).
- Contatos das aplicadas (não são captura do jogo):
  `mobile/capturas-reais/triplo4-darkness-2026-12-26/contato-{darkness,3ds,r36s}-k-aplicadas.png`.

## Manifesto de subida (preparado, NÃO executado)

Subir só quando o Guigo mandar, workflow por último em cada
repo (e depois das subidas anteriores ainda locais, na ordem
das versões). Inclui os arquivos da Usina e dos testes
vermelhos desta rodada:

**Mobile** (Aquela-Galera-The-Fighting-Game-Mobile):
1. `app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt`
2. `app/build.gradle.kts` (0.260.0/323)
3. `app/src/main/assets/cenarios/bar.png` (Usina nova) e
   overlay já no MainActivity acima
4. `tools/sprites-guigo-parte8.zip` (reempacotado com os 24
   `k_*`; os PNGs soltos em `app/src/main/assets/sprites/`
   não sobem, o workflow extrai dos zips)
5. `tools/testar_hud_retrato_v304.py`,
   `tools/testar_botoes_video_2026_12-22.py` (testes vermelhos
   obsoletos), testes das levas com contagens atualizadas
   (`tools/triplo3-darkness-2026-12-26/testar_triplo3.py`,
   `tools/triplo3-batuta-2026-12-26/testar_triplo3_batuta.py`,
   `tools/triplo2-2026-12-26/testar_triplo2.py`,
   `tools/triplo2-batuta-2026-12-26/testar_triplo2_batuta.py`),
   `tools/usina-2026-12-26/` (README + teste; gerados/master
   só se quiser registro)
6. `README.md` e, se quiser registro,
   `tools/triplo4-darkness-2026-12-26/` (scripts + manifestos,
   sem `backups/` grandes) e
   `capturas-reais/triplo4-darkness-2026-12-26/`
7. `.github/workflows/build.yml` (56 partes/5.611 sprites) —
   por último

**3DS** (Aquela-Galera-The-Fighting-Game-3DS):
1. `source/main.c` (0.236.0)
2. `tools/gfx.zip.parte1` + `tools/gfx.zip.parte2` (gfx.zip
   inteiro não sobe; já contém cenario_bar da Usina nova e os
   24 slots k_*) e `tools/remontar_gfx.py`
3. `tools/gerar_triplo4_darkness_paridade_2026_12_26.py`,
   `tools/testar_triplo4_darkness_paridade_2026_12_26.py`,
   `tools/triplo4-darkness-paridade-2026-12-26.json`,
   `tools/test_hud_retrato.py`,
   `tools/test_sombra_nome_combo_hud.py` (testes vermelhos),
   `README.md`, captura em
   `capturas-reais/triplo4-darkness-2026-12-26/`
4. `.github/workflows/build.yml` (comentário de tamanho) —
   por último

**R36S** (Aquela-Galera-The-Fighting-Game-R36S):
1. `src/main.c` (2.137.0, pinos, LARG 151, Usina bar.png)
2. `gamedata/cenarios/bar.png` (Usina nova)
3. `tools/sprites-guigo-parte1.zip`,
   `tools/sprites-guigo-parte2.zip`,
   `tools/sprites-guigo-parte3.zip`
4. `tools/testar_triplo4_darkness_paridade_2026_12_26.py`,
   `tools/triplo4-darkness-paridade-2026-12-26.json`, testes
   de paridade anteriores com LARG/título atualizados,
   `README.md`, captura em
   `capturas-reais/triplo4-darkness-2026-12-26/`
   (workflow/`port.json` sem mudança)

Depois de subir: esperar CI verde nas três, baixar e só então
chamar o Guigo pra testar (celular primeiro, desinstalar
antigo/instalar novo; depois 3DS/R36S). Verde não é pronto
nem igual ao vídeo.
