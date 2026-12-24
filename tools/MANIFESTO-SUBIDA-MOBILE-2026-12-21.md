# Manifesto de subida em bloco — Mobile (2026-12-21, noite)

Nada foi subido. Quando o Guigo mandar subir, é em bloco, com o
workflow POR ÚLTIMO. Sem Java/Kotlin local: quem prova é o CI;
depois, teste no aparelho (desinstalar o antigo, instalar o novo).

## Arquivos desta leva (frente Mobile)

1. `tools/sprites-guigo.zip` — regerado: 115 PNGs (65 aprovados +
   35 intermediários `d_*` + 15 quadros novos da direção D),
   CRC e conteúdo conferidos byte a byte contra
   `app/src/main/assets/sprites/guigo/skin1/`.
   Backup do zip antigo (65): `tools/sprites-guigo-antes-2026-12-21.zip`.
2. `tools/sprites-joao.zip`, `tools/sprites-jonathan.zip`,
   `tools/sprites-rafael.zip`, `tools/sprites-gil.zip`,
   `tools/sprites-pv.zip` — novos, 65 PNGs cada (arte provisória
   já existente dos 5 novos, só empacotada; sem eles o CI não
   tinha os sprites que o código 0.162.0 carrega).
3. `app/src/main/assets/sprites/guigo/skin1/d_*.png` — 15 quadros
   novos da direção D (escolha do Guigo em 2026-12-21 21:06):
   `d_garra25`, `d_garra35`, `d_guarda15`, `d_guarda35`,
   `d_baixa15/25/35`, `d_rasteira15/25/35`, `d_idle45`,
   `d_idle55`, `d_cruzado35`, `d_vitoria35`, `d_cair55`.
4. `app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt`
   — 43 subquadros religados pros quadros novos (só nome de pose;
   ticks/caixas/transformações idênticos ao backup), preload e
   `fatorPose` registrados. Backup:
   `tools/backup-darkness-direcao-d-2026-12-21/MainActivity.kt.antes`.
5. `tools/aplicar_darkness_direcao_d_2026_12_21.py`,
   `tools/testar_darkness_direcao_d_2026_12_21.py` (33/33),
   `tools/folha-contato-darkness-d-2026-12-21.png` (guardada,
   não mostrar fora da janela oficial).
6. `tools/testar_quadro_a_quadro_v161.py` — pinos zip/cair6
   atualizados pra realidade pós-zip novo.
7. `README.md` — entrada da leva no topo.
8. `.github/workflows/build.yml` — POR ÚLTIMO: extrai os 12 zips
   e espera 830 sprites (115 + 11×65); cabeçalho 0.162.0/code 224.
   Backup: `tools/build-yml-antes-2026-12-21.bak`.

## Bloqueios exatos antes de subir/testar

- **Bump de versão:** `app/build.gradle.kts` segue 0.162.0/code 224,
  que colide com a árvore limpa 0.161.4/code 224. Antes da subida,
  bump acima de 224 (decisão de numeração do orquestrador/Guigo).
- **CI verde** ainda não existe pra esta leva (sem Java local).
- **Aparelho:** funcionamento no Redmi não comprovado; se não
  abrir, pedir `aquela-galera.log` ou foto da tela de erro.
- **Paridade:** os 15 quadros D, os 35 intermediários e os 22 da rodada 2 existem só
  no Mobile por enquanto (R36S guigo tem 95 PNGs, 3DS darkness
  82 frames) — as irmãs precisam do mesmo inventário pra Regra
  das versões iguais; agentes 3DS/R36S com a mesma direção D.
- **Darkness não fechou:** teto da auditoria 123 quadros novos;
  feitos 72 distintos (35 + 15 + 22) + 14 edições à mão;
  metas de poses distintas dos clips principais batidas na rodada 2.
  Faltam poses novas de verdade
  (não intermediário) — Batuta só depois, com folha própria
  (taunt2/vitória dele ainda são poses antigas).
- Arte dos 5 novos segue provisória, sem folha/aprovação; Gil/PV
  ainda sem personalidade/roupa ensinadas pelo Guigo.

## Rodada 2 Darkness direção D (2026-12-21, noite)

Prioridade MAX/entrada/cair-KO/idle + abaixo da meta (pular,
levantar, rasteira). Backup datado antes:
`tools/backup-darkness-rodada2-2026-12-21/` (MainActivity, zip,
workflow, README, manifesto, teste direção D).

1. 22 PNGs novos em `app/src/main/assets/sprites/guigo/skin1/`:
   `d_idle75/85`, `d_cruzado45`, `d_guarda45`, `d_garra45`,
   `d_agachar35/45`, `d_cair05/75/85/95`, `d_levantar25`,
   `d_pular35/65/75`, `d_vitoria45/55`, `d_hit15/25/35/45/65`
   (folha de contato guardada
   `tools/folha-contato-darkness-rodada2-d-2026-12-21.png`,
   conferida, não mostrar fora da janela oficial).
2. `MainActivity.kt`: 63 subquadros religados (só nome da pose),
   preload e `fatorPose` dos 22 registrados.
3. `tools/sprites-guigo.zip` regerado: **137 PNGs** (65 + 35 +
   15 + 22), byte a byte igual à pasta.
4. `.github/workflows/build.yml` POR ÚLTIMO: 12 zips, espera
   **852 sprites** (137 + 11×65).
5. `tools/aplicar_darkness_rodada2_d_2026_12_21.py`,
   `tools/testar_darkness_rodada2_d_2026_12_21.py` (**84/84**);
   pinos cumulativos do teste direção D atualizados (**33/33**).
   `testar_quadro_a_quadro_v161.py` segue 72/80, falhas só de
   pinos históricos (versão/contagens antigas).

Resultado medido: MAX 10→13 distintas (mesma-pose 7→2),
entrada 12→15 (5→0), idle 8→9 (11→0), cair 10→13 (9→0),
levantar 7→11 (11→0), pular 7→9 (6→0), rasteira 7→8,
vitória 10→13, taunt 12→14, bloquear agachado 5→7,
apanhar 7→11, rolamento 9→11. Todos os clips principais do
Darkness batem/passam a meta de poses distintas da auditoria;
transições na mesma pose dos clips dele: 165→85.

**Darkness ainda NÃO fechou** (não começar Batuta): os 22 são
intermediários de movimento secundário na direção D, não poses
novas de verdade — teto da auditoria 123, distintos feitos
72 (35 + 15 + 22) + 14 edições; faltam poses novas de verdade
(folha de 5 variações + aprovação do Guigo), as 85 transições
repetidas restantes (maiores: rec. aérea 8, pouso/recuo/
esquiva/entrar-guarda-agachado 4 cada), paridade 3DS/R36S do
inventário (137 Mobile × irmãs), CI verde e aparelho.

## Rodada 3 Darkness direção D — corpo/transições (2026-12-21, noite)

Folha de coreografias dos especiais A-E mostrada às 22:06 aguarda
aprovação do Guigo: nenhum clip de garra/especial/super/teleporte
tocado (22 transições repetidas restantes neles). Backup datado:
`tools/backup-darkness-rodada3-2026-12-21/`.

1. 23 PNGs novos em `app/src/main/assets/sprites/guigo/skin1/`:
   `d_agachar05/55/65`, `d_andar65`, `d_bloquear35/45/55`,
   `d_correr65`, `d_dash15/25/45/55`, `d_esquiva45`,
   `d_hit75/85`, `d_idle95`, `d_levantar35`, `d_pular05/85/95`,
   `d_tonto35/45`, `d_virar35` (folha de contato guardada
   `tools/folha-contato-darkness-rodada3-d-2026-12-21.png`,
   conferida, não mostrar fora da janela oficial).
2. `MainActivity.kt`: 58 subquadros religados em 25 clips de
   corpo (só nome da pose), preload e `fatorPose` dos 23.
3. `tools/sprites-guigo.zip` regerado: **160 PNGs** (137 + 23),
   byte a byte igual à pasta.
4. `.github/workflows/build.yml` POR ÚLTIMO: 12 zips, espera
   **875 sprites** (160 + 11×65).
5. `tools/aplicar_darkness_rodada3_d_2026_12_21.py`,
   `tools/testar_darkness_rodada3_d_2026_12_21.py` (**81/81**);
   pinos cumulativos rodada 2 (**84/84**) e direção D (**33/33**).

Resultado medido: os 44 clips de corpo `_DARKNESS` foram de 63
transições na mesma pose para **0** (rec. aérea 8→0, pouso 4→0,
entrar-guarda-agachado 4→0, esquiva 4→0, pré-pulo 3→0, MAX
13→15 distintas 2→0). Distintos feitos no Darkness: 95
(35 + 15 + 22 + 23) + 14 edições; teto da auditoria 123.

**Darkness ainda NÃO fechou** (não começar Batuta): faltam as
poses novas de verdade e a coreografia dos especiais (folha A-E
aguardando o Guigo; 22 repetições nos clips de garra/teleporte),
paridade 3DS/R36S do inventário (160 Mobile × irmãs), bump acima
de 224, CI verde e aparelho real.
