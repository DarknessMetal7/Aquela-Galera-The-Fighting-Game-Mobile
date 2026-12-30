# Triplo 5 do Alex — 2026-12-26 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `a5_*` das famílias fracas (entrada, taunt,
  vitória, tonto, derrota, andar, andar-trás, correr, pular,
  rolamento, esquiva, cair, levantar, rec aérea, MAX,
  empurrão, rasteira, chute baixo, avanço baixo, avanço baixo
  forte, sumiço curto, sumiço costas, freada, apanhar aéreo),
  4 folhas chroma magenta 1600×800 3×2 da folha D + contato
  triplo4, conferidas uma a uma, nenhuma descartada: careca,
  bandana azul royal, camiseta preta, cargo azul royal,
  munhequeiras pretas, não musculoso, proporção do Darkness,
  sem paletó/chapéu/jaqueta/gravata/chama. Folha gerada, não
  desenho à mão literal, sem aprovação do Guigo ainda.
  Ressalvas: taunt/vitória sorriso largo; rolamento cabeça
  baixa; esquiva aéreo sentado; MAX aura roxa após despill;
  empurrão palmas abertas; chute baixo lê chute médio;
  sumiços fantasmas grandes; freada poeira nos pés; poses
  ativas em slot sem `hit=`.
- Mobile 0.306.0/code369: cada `a5_*` substitui slot blend
  `a_b_*` sem `hit=` do clip semântico, ticks/hitboxes/save
  intactos, blend **461→437/918**, Alex 144→**168 poses
  novas distintas**, 660→684 sprites, zips 69 partes/6.691
  (parte nova sprites-alex-parte8), fatorPoseA5Alex20261226
  1.1818f, preload só alex (Sombra sem duplicar).
- 3DS 0.282.0: 24/24 em slot derivado alex_f00-f23 livre
  (semântica aproximada declarada), gfx.zip 1.962
  entradas/27.539.857 bytes, sha256 `70280eb9…`, pinos de
  remontar_gfx atualizados. Ressalva: sumiços/freada canvas
  alargado até 2,2×.
- R36S 2.183.0: 24/24 em slot variante livre (alex segue
  187 PNG, ch=5), LARG 413→425, 154 pinos de versão
  trocados. Ressalva: levantar/rolamento em slot pequeno;
  sumiços/freada canvas alargado.
- Testes host (não é aparelho): frente
  `testar_triplo5_alex.py` FALHAS 0; paridade 3DS/R36S
  idempotente (0 regravados); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK; Mobile
  captura real Robolectric BUILD SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo5-alex-2026-12-26/` (contato não é
  captura).
- Falta: triplo integral aprovado um a um (blend ainda
  437/918 só no Alex), voz gravada, foto boa do Jhonatan,
  veredito lado a lado, decisão tamanho Mobile, subida/CI
  quando ele mandar, aparelho real. Pacote Projetos
  atualizado, não aplicado.
