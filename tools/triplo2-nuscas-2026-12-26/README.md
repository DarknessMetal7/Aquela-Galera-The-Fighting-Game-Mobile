# Triplo 2 do Nuscas + card de frente — 2026-12-26 (Frente 1, madrugada)

Estado honesto mantido: **está em 60%, faltam 40%**, não pronto, não
igual ao vídeo/comparação além dos controles, gate fechado, Jhonatan
fora do jogável em tudo. **Nada subido ao GitHub, nenhum CI** — subida
preparada no fim, não executada. Intro/final/história não mexidos
(outra frente audita em paralelo); tamanho do lutador no Mobile não
mexido. Host não é aparelho: desempenho/toque/áudio/heap só aparelho e
CI provam.

Versões locais: Mobile **0.262.0/code325 → 0.263.0/code326**, 3DS
**0.238.0 → 0.239.0**, R36S **2.139.0 → 2.140.0** (código, README,
workflow e pinos coerentes nas três; R36S 154 pinos de versão trocados).

## Auditoria antes (números reais)
- Nuscas tinha 48 poses novas distintas (24 `u_*` padrão vídeo + 24
  `t_*` triplo). Mobile: 61 clips, 918 slots, **542 slots blend
  derivados `u_b_*`**. Maiores buracos por clip: esquiva 20, tonto 19,
  cair 19, rolamento 18, andar trás 18 (sem pose nova naquele clip),
  taunt 17, MAX 17, vitória 16, levantar 14, derrota/entrada/rasteira/
  empurrão/chute aéreo 13, giro avançando/rec. aérea/soco aéreo 12,
  correr/soco baixo 11, chute rodado/andar/apanhar aéreo/soco
  giratório/bloquear agachado 10.
- Correção à premissa da missão: no 3DS o Nuscas **ainda tinha slots
  livres** (diferente de Darkness/Batuta): 35 `var` + 23 `meio` livres,
  só os 24 `t_*` ocupados. Usados 15 `var` + 9 `meio`; restam **20
  `var` + 14 `meio` livres**. Nenhum slot derivado `f_*` precisou ser
  usado nesta leva.

## Leva n2_ (24 poses novas distintas)
- Folhas: 4 × 6 poses, chroma **magenta #FF00FF** (verde comeria a
  camiseta verde-oliva e as samambaias), geradas da folha D aprovada
  (`opcoes/desenho-novo-nuscas/opcao-d-nuscas-quadro-a-quadro.png`) +
  contato triplo. Conferidas uma a uma (rosto, cabelo cacheado escuro,
  barba cheia, camiseta verde-oliva, cargo preta, tênis preto/branco,
  magro/braços finos, proporção do Darkness, 2 braços/2 pernas, sem
  casaco/touca/computador/janela de erro/tatuagem/logo/texto).
  **Nenhuma folha descartada.** Folhas/contato/card em
  `opcoes/nuscas-triplo2-2026-12-26/` (README próprio).
- São folhas geradas por modelo de imagem da referência aprovada — não
  é desenho à mão literal, sem aprovação do Guigo ainda.
- Poses fracas declaradas: `esquiva_desvio_lateral` lê guarda agachada
  (desvio lateral fraco); `taunt_chamando_mao` mão chamando lê
  apontando; `empurrao_palmas_folhas` palmas fundidas numa só;
  `chute_aereo_mergulho` joelho dobrado (perna não estendeu);
  `correr_impulso_baixo` aéreo (dois pés fora do chão);
  `soco_giratorio_meio` em extensão total; `bloquear_agachado_fechado`
  rosto escondido atrás dos antebraços; `andartras_guarda_alta` direção
  só lê no jogo; `rasteira_giro_baixo` perna estendida relativamente
  alta; `giro_avancando_meio` costas parciais (próprio do giro);
  franja rosa leve em alguns arcos de samambaia após o recorte. Poses
  ativas entraram em slots sem `hit=`, pela regra das levas anteriores.
- Nuscas passa a **72 poses novas distintas** (24 `u_*` + 24 `t_*` + 24
  `n2_*`); Darkness/Batuta seguem 120 cada, demais 48.

## Aplicação nas três (ticks/hitboxes/dano intactos)
- Mobile: recorte chroma amostrado dos cantos + componentes conectados
  (vizinha fundida dividida pelo centro mais perto), escala uniforme
  por folha pela pose em pé de referência (conteúdo → 435 px), canvas
  comum altura 520 pés na base (`vitoria_folha_alta` bateu no teto 520
  pelo braço/folha levantados). 24 PNGs `n2_*.png`; Nuscas **558 → 582
  sprites**. Cada `n2_*` substituiu exatamente um slot blend `u_b_*` sem
  `hit=` no clip semântico: blend **542 → 518 de 918 slots**. Ticks,
  quadros, parâmetros e `hit` de todos os clips conferidos intactos
  contra backup. Nova `fatorPoseN2Nuscas20261226` (24 × `1.1818f`)
  ligada depois de `fatorPoseQB20261226`; preload
  `POSES_PRELOAD_TRIPLO2_NUSCAS` só no ramo `nuscas` (bug achado pelo
  teste e corrigido: o preload do Batuta tinha caído no ramo `nuscas`;
  `rodolpho` mantém `POSES_PRELOAD_TRIPLO4_BATUTA`). Workflow: **56
  partes, 5.659 sprites** (antes 5.635; Darkness 610, Batuta 627,
  Nuscas 582). `n2_*` em `tools/sprites-nuscas-parte6.zip`
  (5.105.074 B); card novo substituiu a entrada em
  `tools/sprites-nuscas-parte1.zip` (11.076.704 B); teste confere byte
  a byte nos zips.
- Sombra sem duplicar: nenhum `n2_*` em `sprites/sombra/skin1` (trava
  no teste); prova no código — a cópia usa o `def` do lutador copiado,
  `sombraProprio = false`, desenho usa `defSprite = l.def` e
  `obterSprite(defSprite, l.skin, pose)`; copiando o Nuscas, lê
  `sprites/nuscas/skin1/n2_*.png`.
- 3DS: 24 poses nos slots livres `var`/`meio` da tabela, nenhum `t_*`
  tocado (trava contra o manifesto triplo), sem token/clip/tick/caixa/
  dano/save novo. Escala pela fração de conteúdo, pés na base; 7 canvas
  alargados sem deformar: rasteira `nuscas_var12` 1,2927×, chute aéreo
  `nuscas_var53` 1,4268×, giro avançando `nuscas_var39` 1,3092×, soco
  aéreo `nuscas_var22` 1,3889×, correr `meio_nuscas_26` 1,0575×, chute
  rodado `nuscas_var29` 1,0237×, soco giratório `nuscas_var24` 1,4412×.
  Slots pequenos de 97/120 px seguem a escala do molde (declarado).
  `gfx.zip` remontado inteiro de `gfx/`: **1.962 entradas,
  30.620.662 B** (antes 30.619.683), sha256
  `8cf42dec1a1e8ea340af9adb79787cea507715daa580822a2b288008bf0b8e0f`,
  partes 15.310.331 + 15.310.331 B; `tools/remontar_gfx.py` e
  comentário do workflow atualizados; `gfx.zip` inteiro não sobe
  (partes são o canônico). Reaplicação idempotente: 0 slots regravados.
- R36S: 24 poses em slots variantes `_b`/`_c` livres, Nuscas segue
  **187 PNGs**, nenhum `t_*` tocado, sem token/clip/tick/caixa/dano/
  save novo. 5 canvas alargados: rolamento `esquiva3_c` 1,0377×
  (permille 1038), entrada `taunt15_c` 1,2681× (1268), rasteira
  `agachar15_b` 1,2777× (1278), chute aéreo `chute2_c` 1,3043× (1304),
  correr `correr25_b` 1,4255× (1426); `soco25_c` já tinha permille
  1487 e foi preservado. `LARG_POSE_LARGA` **161 → 166** (`ch=2`
  Nuscas), tabela mesclada em `src/main.c`, pino do autoteste 166;
  reaplicação idempotente (166, antes 166). Correção durante a
  aplicação: primeira geração leu permille de `ch=1` (Batuta) por
  resíduo do molde — slots restaurados dos backups, gerador corrigido
  pra `ch=2`, regerado; valores acima são os finais. Zips remontados:
  parte1 79 PNG/7.566.487 B, parte2 69/7.616.572 B, parte3
  39/4.396.032 B (187 total, card byte a byte). `levantar_b` tem
  canvas pequeno 169×171 e lê menor no contato (escala do slot/molde).

## Tabela pose → clip/slot
| pose | Mobile (clip, quadro ← blend) | slot 3DS | slot R36S |
|---|---|---|---|
| n2_esquiva_desvio_lateral | CLIP_ESQUIVA_NUSCAS q13 ← u_b_cair_levantar33 | meio_nuscas_10 | esquiva3_b |
| n2_tonto_cabeca_girando | CLIP_TONTO_NUSCAS q17 ← u_b_apanhar_idle33 | nuscas_var26 | tonto3_b |
| n2_cair_girando_costas | CLIP_CAIR_NUSCAS q12 ← u_b_cair_levantar33 | nuscas_var07 | cair15_c |
| n2_rolamento_saida_guarda | CLIP_ROLAMENTO_NUSCAS q19 ← u_b_idle2_agachar33 | meio_nuscas_25 | esquiva3_c |
| n2_andartras_guarda_alta | CLIP_ANDAR_TRAS_NUSCAS q8 ← u_b_andar_andar233 | meio_nuscas_09 | andar_b |
| n2_taunt_chamando_mao | CLIP_TAUNT_NUSCAS q11 ← u_b_especial_prep_especial67 | nuscas_var38 | taunt15_b |
| n2_super_giro_total_meio | CLIP_MAX_NUSCAS q12 ← u_b_idle_giro67 | nuscas_var19 | especial_c |
| n2_vitoria_folha_alta | CLIP_VITORIA_NUSCAS q15 ← u_b_idle_giro67 | meio_nuscas_18 | vitoria25_b |
| n2_levantar_giro_guarda | CLIP_LEVANTAR_NUSCAS q12 ← u_b_cair_levantar33 | nuscas_var09 | levantar_b |
| n2_derrota_joelhos_caindo | CLIP_DERROTA_NUSCAS q18 ← u_b_cair_levantar33 | meio_nuscas_14 | cair25_c |
| n2_entrada_passo_folhas | CLIP_ENTRADA_NUSCAS q9 ← u_b_entrada_idle67 | meio_nuscas_20 | taunt15_c |
| n2_rasteira_giro_baixo | CLIP_NUSCAS_RASTEIRA q9 ← u_b_idle2_agachar67 | nuscas_var12 | agachar15_b |
| n2_empurrao_palmas_folhas | CLIP_NUSCAS_EMPURRAO_CD q10 ← u_b_correr_pular67 | nuscas_var40 | dash4_c |
| n2_chute_aereo_mergulho | CLIP_NUSCAS_CHUTE_AEREO q9 ← u_b_chute_prep_chute67 | nuscas_var53 | chute2_c |
| n2_giro_avancando_meio | CLIP_NUSCAS_GIRO_AVANCANDO q10 ← u_b_idle_giro67 | nuscas_var39 | especial15_c |
| n2_rec_aerea_virando | CLIP_REC_AEREA_NUSCAS q9 ← u_b_pular_pular267 | nuscas_var08 | pular_b |
| n2_soco_aereo_descendente | CLIP_NUSCAS_SOCO_AEREO q8 ← u_b_soco_prep_soco67 | nuscas_var22 | soco_c |
| n2_correr_impulso_baixo | CLIP_CORRER_NUSCAS q8 ← u_b_correr_pular67 | meio_nuscas_26 | correr25_b |
| n2_soco_baixo_prep | CLIP_NUSCAS_SOCO_BAIXO q5 ← u_b_idle2_agachar67 | meio_nuscas_12 | agachar25_b |
| n2_chute_rodado_prep_joelho | CLIP_NUSCAS_CHUTE_RODADO q6 ← u_b_idle_giro33 | nuscas_var29 | chute_b |
| n2_andar_contato_frente | CLIP_ANDAR_NUSCAS q5 ← u_b_andar_andar233 | nuscas_var27 | andar2_b |
| n2_apanhar_aereo_arqueado | CLIP_APANHAR_AEREO_NUSCAS q9 ← u_b_cair_levantar33 | nuscas_var28 | hit2_c |
| n2_soco_giratorio_meio | CLIP_NUSCAS_SOCO_GIRATORIO q10 ← u_b_soco_prep_soco33 | nuscas_var24 | soco25_c |
| n2_bloquear_agachado_fechado | CLIP_BLOQUEAR_AGACHADO_NUSCAS q6 ← u_b_idle2_agachar67 | meio_nuscas_24 | bloquear2_c |

Ressalvas semânticas de slot registradas nos manifestos de paridade
(`3ds/tools/triplo2-nuscas-paridade-2026-12-26.json`,
`r36s/tools/triplo2-nuscas-paridade-2026-12-26.json`).

## Card do Nuscas de frente
- Anterior era de perfil, semelhança fraca. Ilustração nova de frente
  no molde dos outros cards: moldura verde dupla, fundo industrial
  verde-escuro com correntes/neon, chão molhado, placa `NUSCAS` /
  `SAMAMBAIA` (grafia conferida), rosto de frente/três-quartos visível,
  guarda alta, joelho levantado, espiral de samambaia. Conferido
  visualmente, melhor que o anterior. **Veredito do Guigo pendente.**
- Aplicado nas três: Mobile `sprites/nuscas/skin1/card_frente.png`
  900×1200; R36S `gamedata/sprites/nuscas/skin1/card_frente.png`
  450×600; 3DS `gfx/card_nuscas.png` 240×320. Fonte em
  `opcoes/nuscas-triplo2-2026-12-26/card-nuscas-frente-ilustracao.png`.

## Testes (todos exit 0)
- Mobile: novo `tools/triplo2-nuscas-2026-12-26/testar_triplo2_nuscas.py`
  (24/24 nos clips, blend 542→518, canvas/pés/chroma, ticks/quadros/hit
  intactos vs backup, zips byte a byte, workflow 56/5.659, Sombra sem
  duplicar + prova no código, card 900×1200 byte a byte no zip).
  Rerodados: triplo4/triplo3/triplo2 Batuta e Darkness, Usina,
  Cenários Praça/Prática (atualizados só em contagens superadas:
  versão/code, 5.659, cadeia `fatorPose` com N2, janelas de README,
  pinos de gfx). Gate host `tools/testar_gate_host_2026_12_26.py`
  exit 0 `FALHAS: 0`; HUD vídeo exit 0.
- 3DS: nova paridade Nuscas exit 0; paridades anteriores (triplo,
  triplo2/3/4 Darkness e Batuta) exit 0; `sh tools/check_syntax.sh`
  exit 0; `python3 tools/remontar_gfx.py` exit 0;
  `tools/test_cenarios_usina.py` exit 0 (pino atualizado pra 0.239.0);
  gerador reaplicado 0 slots.
- R36S: nova paridade Nuscas exit 0 (LARG 166, 2.140.0, 154 pinos);
  paridades anteriores exit 0 (atualizadas só em LARG 166, título
  v2.140.0, janela de README); triplo original exit 0; gerador
  reaplicado idempotente.
- Comprovação zerar Arcade 3× (host, não aparelho): Mobile
  `tools/captura-real/comprovacao.sh` exit 0, `BUILD SUCCESSFUL`, 3
  campanhas zeradas (tentativas 14/14/15), Sombra bloqueado→liberado,
  autosave/3 slots sem relock, narrador 3/5/7+/10, intro no log
  (`intro_video=2`), 0 linhas de erro. 3DS
  `tools/captura-real/comprovacao.sh` exit 0, campanhas CAMPEAO
  zeradas 1→2→3, autosave, slots sem relock, Sombra liberado pra
  sempre. R36S `make teste CFLAGS=-O0` exit 0 `TESTE HEADLESS: OK`
  (cards, Arcade, Sombra/autosave).

## Capturas reais host com Nuscas (conferidas visualmente)
- Mobile 0.263.0: `mobile/capturas-reais/triplo2-nuscas-2026-12-26/aquela-2026-12-26-mobile-0.263-darkness-nuscas-usina-q20-pronto.png`
  (1920×1080, Darkness × Nuscas CPU na Usina, `CAPTURA_OPONENTE=2`,
  quadro "LUTEM!": Nuscas de camiseta verde-oliva/cargo/tênis ao lado do
  Darkness de garra, retratos/HUD roxos, botões em escada, sem caixa
  preta; rosto do Nuscas parcialmente atrás do "LUTEM!"). Quadros de
  ação da mesma leva (`-usina.png`, `-q20.png`) caíram em flash branco
  de impacto e corpos sobrepostos — declarados, não são a captura
  oficial.
- 3DS 0.239.0: `3ds/capturas-reais/triplo2-nuscas-2026-12-26/aquela-2026-12-26-3ds-0.239-nuscas-batuta.png`
  (400×480, Nuscas de camiseta verde em soco estendido × Batuta,
  retratos/HUD ok; Nuscas lê menor que o Batuta — escala do molde 3DS,
  declarado; fonte da tela de baixo é substituta do host).
- R36S 2.140.0: `r36s/capturas-reais/triplo2-nuscas-2026-12-26/aquela-2026-12-26-r36s-2.140-nuscas-piu.png`
  (640×480 cena 4 quadro 234, Nuscas camiseta verde × Piu na Usina,
  retratos ok sem caixa preta, plateia em blocos pixel).
- Contatos das aplicadas (não são captura do jogo):
  `mobile/capturas-reais/triplo2-nuscas-2026-12-26/contato-*-n2-aplicadas.png`
  (rótulos longos se sobrepõem no contato — defeito do contato, não do
  jogo).
- Pacote Projetos atualizado com as capturas novas (PNG + WebP), **não
  aplicado** no espaço (o pai aplica).

## Subida preparada — NÃO executada
Quando o Guigo mandar, em bloco, na ordem das versões, respeitando as
subidas locais anteriores, workflow por último em cada repositório:
1. Mobile 0.263.0/code326: código, gradle, README, assets `n2_*` +
   card, zips `sprites-nuscas-parte1/6.zip`, ferramentas/manifestos;
   `.github/workflows/build.yml` por último (56 partes, 5.659 sprites).
2. 3DS 0.239.0: código, README, slots `var`/`meio` + `card_nuscas.png`,
   partes do `gfx.zip` (15.310.331 + 15.310.331 B, sha acima — nunca o
   `gfx.zip` inteiro), ferramentas/manifestos; workflow por último.
3. R36S 2.140.0: código (LARG 166, 154 pinos), README, slots `_b`/`_c`
   + card, zips `sprites-nuscas-parte1..3.zip`,
   ferramentas/manifestos; workflow por último.
Nada disso foi subido; nenhum CI rodou. Verde não é pronto; falta
aparelho real e o veredito do Guigo (poses `n2_*` e card de frente).
