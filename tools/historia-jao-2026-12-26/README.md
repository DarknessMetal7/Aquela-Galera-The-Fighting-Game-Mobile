# História/final do Jão Sequela — 2026-12-26 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada subido,
sem CI (decisão do Guigo: continuar local, subir depois).

- 24 poses novas de cena `hj_*` (início/rival/penúltimo/chefão-final),
  folhas chroma magenta 1600×800 grade 3×2 da direção aprovada
  2026-12-24 + contato triplo2, conferidas uma a uma, nenhuma
  descartada: magro braços finos, rosto magro/alongado, barba
  curta rala + cavanhaque, brinco, gorro xadrez preto/branco,
  camiseta branca geek, jeans azul, tênis preto/branco, proporção
  do Darkness. Folha gerada da direção aprovada, não desenho à mão
  literal, sem aprovação do Guigo ainda. Ressalvas:
  mao_chamando/chama_mao apontam; olhar_lateral de costas;
  palma_levantada mão grande; comemora/riso sorriso largo;
  recua_susto olhos arregalados.
- Mobile 0.281.0/code344: `CLIP_HISTORIA_JAO` 24×15 ticks
  início/interlúdio/final (idx 7), gates estendidos ao idx 7,
  textos intactos, nenhuma fala nova, ticks/hitboxes/save
  intactos; Jão 72→96 poses novas distintas, 370→394 sprites,
  zips 63 partes/6.091, workflow atualizado. Sombra copiando lê a
  pasta joao, sem duplicar.
- 3DS 0.257.0 (quem 7): 24 slots `joao_f30-f59/f159-f168`
  regravados nos mesmos tokens FR do mapa do Gil, sem tocar slots
  triplo/triplo2-jao; `CLIP_CENA_HISTORIA_JAO` 24×15, gates
  estendidos; gfx.zip 1.962 entradas, 29.726.718 bytes, sha256
  `93ea56888fc489e6c5de2f1a801a25a6296a7578bc7ebf84a3452fd2092720f7`,
  partes e `remontar_gfx.py` atualizados. Turma do final cai no
  equivalente (heap Old), declarado.
- R36S 2.158.0 (ch 6): 24 slots meio/variante regravados, segue 187
  PNG; `CENA_HISTORIA_JAO` 24×15, cenas de captura 39/40,
  `LARG_POSE_LARGA` 249 entradas (+{6,48,1054} hit25 alargado),
  154 pinos de versão trocados, zips joao-sequela reempacotados.
- Testes host: frente `testar_historia_jao.py` TUDO OK; paridade
  idempotente; 3DS check_syntax OK e remontar_gfx OK; R36S
  `make teste` headless OK; Mobile Cenas11 BUILD SUCCESSFUL (11
  lutadores, Jão idx 7 animando) e comprovação Arcade 3× zeradas
  (Sombra liberado, autosave/3 slots, narrador 3/5/7/10, log sem
  ERRO). Host não é aparelho.
- Capturas reais de host conferidas: Mobile início e final turma em
  `mobile/capturas-reais/historia-jao-2026-12-26/` (Jão de braços
  cruzados no centro da turma, proporção coerente lado a lado).
  R36S/3DS sem captura nesta rodada (stub recusa captura; sem
  headers SDL2 no host; 3DS sem harness) — declarado, contato de
  poses não é captura.
- História/final fechados: Darkness, Batuta, Nuscas, Alex, Piu,
  Mushi, Sombra, Rafael, Gil, Jão. Falta só o PV, depois triplo
  integral aprovado um a um, voz gravada, foto do Jhonatan,
  veredito lado a lado, subida/CI quando o Guigo mandar e aparelho
  real. Pacote Projetos atualizado, não aplicado.
