# História/final do Gil Kurtinho — 2026-12-26 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada subido,
sem CI (decisão do Guigo: continuar local, subir depois).

- 24 poses novas de cena `hg_*` (início/rival/penúltimo/chefão-final),
  folhas chroma magenta 1600×800 grade 3×2 da direção aprovada
  2026-12-24 + contato triplo2, conferidas uma a uma, nenhuma
  descartada: cabelão castanho ondulado até ombros, bigode/
  cavanhaque/barba curta, tatuagens discretas, camiseta
  cinza-escuro, corrente prateada, cargo preta, tênis preto/branco,
  magro normal, proporção do Darkness. Folha gerada da direção
  aprovada, não desenho à mão literal, sem aprovação do Guigo ainda.
  Ressalvas: mao_chamando palma estendida; olhar_lateral cabelo
  cobre rosto; comemora sorriso largo com punhos; riso_final
  cabeça para trás.
- Mobile 0.280.0/code343: `CLIP_HISTORIA_GIL` 24×15 ticks
  início/interlúdio/final (idx 10), textos intactos, nenhuma fala
  nova, ticks/hitboxes/save intactos; Gil 72→96 poses novas
  distintas, 370→394 sprites, zips 63 partes/6.067, workflow
  atualizado. Sombra copiando lê a pasta gil, sem duplicar.
- 3DS 0.256.0 (quem 10): 24 slots `gil_f30-f59/f159-f168` regravados
  nos mesmos tokens FR do mapa do Rafael, sem tocar slots
  triplo/triplo2-gil; `CLIP_CENA_HISTORIA_GIL` 24×15, gates
  estendidos; gfx.zip 1.962 entradas, 29.791.738 bytes, sha256
  `680a340f19cb20b8761bd669125952b65eb9ccc23420c1fcdc94b1b935faf243`.
  Turma do final cai no equivalente (heap Old), declarado.
- R36S 2.157.0 (ch 9): 24 slots meio/variante regravados, segue 187
  PNG; `CENA_HISTORIA_GIL` 24×15, cenas de captura 37/38,
  `LARG_POSE_LARGA` 248 entradas; gate de `desenhaClipCena` passou
  a incluir ch 8 (Rafael, que faltava) e ch 9, e o interlúdio prox
  passou a incluir 3/4/8/9 — defeito de irmão corrigido e declarado.
- Testes host: frente `testar_historia_gil.py` TUDO OK; paridade
  idempotente (reaplicar = fator 1.0, mesmo sha); 3DS check_syntax
  OK e remontar_gfx OK; R36S `make teste` headless OK (pinos de
  versão/LARG atualizados); Mobile Cenas11 BUILD SUCCESSFUL (11
  lutadores, Gil idx 10 animando). Comprovação Arcade 3×: ver
  relatório da rodada. Host não é aparelho.
- Capturas reais de host conferidas: Mobile início e final turma em
  `mobile/capturas-reais/historia-gil-2026-12-26/`. R36S/3DS sem
  captura nesta rodada (stub recusa captura; sem headers SDL2 no
  host; 3DS sem harness) — declarado, contato de poses não é captura.
- História/final fechados: Darkness, Batuta, Nuscas, Alex, Piu,
  Mushi, Sombra, Rafael, Gil. Faltam Jão e PV, depois triplo
  integral aprovado um a um, voz gravada, foto do Jhonatan,
  veredito lado a lado, subida/CI quando o Guigo mandar e aparelho
  real. Pacote Projetos atualizado, não aplicado.
