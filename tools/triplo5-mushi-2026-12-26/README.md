# Triplo 5 do Mushi — 2026-12-26 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `mu5_*` das famílias fracas (entrada,
  taunt, vitória, tonto, derrota, andar, andar-trás,
  correr, pular, rolamento, esquiva, cair, levantar,
  rec aérea, MAX, empurrão, rasteira, chute aéreo,
  palma judô, projeção, queda pesada, contra-ataque,
  freada, apanhar), 4 folhas chroma magenta 1600×800 3×2
  da folha E aprovada + contato triplo4, conferidas uma a
  uma, nenhuma descartada: cabelo cacheado escuro,
  bigode/cavanhaque pequeno, camiseta vermelha lisa,
  cargo cinza-escuro, tênis azul, proporção do Darkness,
  sem avental/raio azul. Folha gerada, não desenho à mão
  literal, sem aprovação do Guigo ainda. Ressalvas:
  taunt aponta dedo sorriso largo; vitória boca aberta;
  esquiva costas parciais mão no chão; MAX aura laranja
  grande; empurrão palmas abertas; freada sem poeira lê
  avanço; apanhar cabeça pra trás; poses ativas em slot
  sem `hit=`.
- Mobile 0.308.0/code371: cada `mu5_*` substitui slot blend
  `m2_b_*` sem `hit=` do clip semântico, ticks/hitboxes/save
  intactos, blend **305→281/888**, Mushi 144→**168 poses
  novas distintas**, 654→678 sprites do Mushi, zips 69
  partes/6.739, fatorPoseMu5Mushi20261226 1.1818f, preload
  só mushi (Sombra copia lendo a pasta mushi, sem duplicar).
- 3DS 0.284.0: 24/24 em slot derivado mushi_f00-f23 livre
  (semântica aproximada declarada), gfx.zip 1.962
  entradas/27.333.097 bytes, sha256 `cf0e49c2…`, pinos de
  remontar_gfx atualizados. Ressalva: rasteira/palma canvas
  alargado até 1,69×.
- R36S 2.185.0: 24/24 em slot variante/intermediário livre
  (mushi segue 187 PNG, ch=4), bases pinadas
  soco2/especial15/agachar2 restauradas (poses movidas pra
  chute2/agachar25), LARG 437→446, 156 pinos de versão
  trocados. Ressalva: queda_pesada em slot pequeno
  agachar15; rasteira/palma canvas alargado.
- Testes host (não é aparelho): frente
  `testar_triplo5_mushi.py` FALHAS 0; paridade 3DS/R36S
  idempotente (0 regravados); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK (após
  restaurar bases pinadas e atualizar pino LARG 437→446);
  Mobile captura real Robolectric BUILD SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo5-mushi-2026-12-26/` (contato não
  é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  281/888 só no Mushi), voz gravada, foto boa do
  Jhonatan, veredito lado a lado, decisão tamanho Mobile,
  subida/CI quando ele mandar, aparelho real. Pacote
  Projetos atualizado, não aplicado.
