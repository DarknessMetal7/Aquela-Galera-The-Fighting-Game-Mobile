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
- **Paridade:** os 15 quadros D e os 35 intermediários existem só
  no Mobile por enquanto (R36S guigo tem 95 PNGs, 3DS darkness
  82 frames) — as irmãs precisam do mesmo inventário pra Regra
  das versões iguais; agentes 3DS/R36S com a mesma direção D.
- **Darkness não fechou:** teto da auditoria 123 quadros novos;
  feitos 50 distintos (35 + 15) + 14 edições à mão. Faltam, entre
  outros, mais idle/entrada/cair-KO/MAX e poses novas de verdade
  (não intermediário) — Batuta só depois, com folha própria
  (taunt2/vitória dele ainda são poses antigas).
- Arte dos 5 novos segue provisória, sem folha/aprovação; Gil/PV
  ainda sem personalidade/roupa ensinadas pelo Guigo.
