# História/final do PV Pvoi — 2026-12-26 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada subido,
sem CI (decisão do Guigo: continuar local, subir depois).
**História/final dos 11 fecha com esta rodada.**

- 24 poses novas de cena `hpv_*` (início/rival/penúltimo/chefão-final),
  folhas chroma magenta 1600×800 grade 3×2 da direção aprovada
  2026-12-24 + contato triplo2, conferidas uma a uma, nenhuma
  descartada: magro sem musculoso excessivo, degradê, bigode
  fino/cavanhaque curto, tatuagens, camiseta bege, corrente
  dourada, cargo verde escura, botas pretas, proporção do
  Darkness. Folha gerada da direção aprovada, não desenho à mão
  literal, sem aprovação do Guigo ainda. Ressalvas: chama_mao
  aponta mais que chama; olhar_lateral de costas; palma_levantada
  mão grande; comemora/riso sorriso largo; recua_susto olhos
  arregalados.
- Mobile 0.282.0/code345: `CLIP_HISTORIA_PV` 24×15 ticks
  início/interlúdio/final (idx 11), gates estendidos ao idx 11,
  textos intactos, nenhuma fala nova, ticks/hitboxes/save
  intactos; PV 72→96 poses novas distintas, 370→394 sprites,
  zips 64 partes/6.115 (parte nova sprites-pv-parte3), workflow
  atualizado. Sombra copiando lê a pasta pv, sem duplicar.
- 3DS 0.258.0 (quem 11): 24 slots `pv_f30-f59/f159-f168`
  regravados nos mesmos tokens FR do mapa do Jão;
  `CLIP_CENA_HISTORIA_PV` 24×15, gates estendidos; defeito irmão
  corrigido: gate do final agora inclui quem 7 (Jão), que faltava,
  além de quem 11. gfx.zip 1.962 entradas, 29.691.902 bytes,
  sha256
  `37ffeae34ab4d5e8507ffe7547eb6573ed884ccd203e10f89248f87ca45e0072`,
  partes e `remontar_gfx.py` atualizados.
- R36S 2.159.0 (ch 10): 24 slots meio/variante regravados, segue
  187 PNG; `CENA_HISTORIA_PV` 24×15, cenas de captura 41/42,
  `LARG_POSE_LARGA` 250 entradas (+{10,58,1029} virar alargado
  209→215), 154 pinos de versão trocados, zips paulo-vitor-pv
  reempacotados. Defeito irmão corrigido: gate do próximo no
  interlúdio agora inclui ch=6 (Jão), que faltava, além de ch=10.
- Testes host: frente `testar_historia_pv.py` TUDO OK; paridade
  idempotente; 3DS check_syntax OK e remontar_gfx OK; R36S
  `make teste` headless OK; Mobile Cenas11 BUILD SUCCESSFUL (11
  lutadores, PV idx 11 animando) e comprovação Arcade 3× zeradas
  (Sombra liberado, autosave/3 slots, narrador 3/5/7+, log sem
  ERRO). Host não é aparelho.
- Capturas reais de host conferidas: Mobile início e final turma em
  `mobile/capturas-reais/historia-pv-2026-12-26/` (PV de braços
  cruzados no centro da turma, proporção coerente lado a lado).
  R36S/3DS sem captura nesta rodada (stub recusa captura; sem
  headers SDL2 no host; 3DS sem harness) — declarado, contato de
  poses não é captura.
- História/final fechados: os 11 (Darkness, Batuta, Nuscas, Alex,
  Piu, Mushi, Sombra, Rafael, Gil, Jão, PV). Falta triplo integral
  aprovado um a um, voz gravada, foto do Jhonatan, veredito lado a
  lado, subida/CI quando o Guigo mandar e aparelho real. Pacote
  Projetos atualizado, não aplicado.
