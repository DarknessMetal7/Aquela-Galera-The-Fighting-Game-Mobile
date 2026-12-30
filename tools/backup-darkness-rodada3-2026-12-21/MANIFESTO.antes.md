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
