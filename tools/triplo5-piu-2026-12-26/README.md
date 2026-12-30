# Triplo 5 do Piu — 2026-12-26 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `p5_*` das famílias fracas (entrada,
  taunt, vitória, tonto, derrota, andar, andar-trás,
  correr, pular, rolamento, esquiva, cair, levantar,
  rec aérea, MAX, empurrão, rasteira, chute aéreo,
  rodado curto, rodado forte, esforço, recuo tropeçando,
  freada, apanhar), 4 folhas chroma magenta 1600×800 3×2
  da opção C aprovada + contato triplo4, conferidas uma a
  uma, nenhuma descartada: magro, boné azul-branco pra
  trás, camiseta/jeans azuis, cordão dourado reto
  centrado nas poses em pé, proporção do Darkness, sem
  pato/microfone/notas. Folha gerada, não desenho à mão
  literal, sem aprovação do Guigo ainda. Ressalvas:
  taunt aponta dedo; vitória sorriso largo; MAX aura azul
  grande; empurrão palmas abertas; rodado forte costas
  parciais; freada poeira nos pés; apanhar cordão
  voando; poses ativas em slot sem `hit=`.
- Mobile 0.307.0/code370: cada `p5_*` substitui slot blend
  `p_b_*` sem `hit=` do clip semântico, ticks/hitboxes/save
  intactos, blend **412→388/918**, Piu 144→**168 poses
  novas distintas**, 655→679 sprites do Piu, zips 69
  partes/6.715, fatorPoseP5Piu20261226 1.1818f, preload
  só piu (Sombra sem duplicar).
- 3DS 0.283.0: 24/24 em slot derivado piu_f00-f23 livre
  (semântica aproximada declarada), gfx.zip 1.962
  entradas/27.484.453 bytes, sha256 `a132ccaa…`, pinos de
  remontar_gfx atualizados. Ressalva: rasteira/chute
  aéreo/rodado curto canvas alargado até 1,65×.
- R36S 2.184.0: 24/24 em slot variante livre (piu segue
  187 PNG, ch=3), LARG 425→437, 156 pinos de versão
  trocados. Ressalva: derrota/rolamento/cair/levantar em
  slot pequeno; esquiva/rec aérea/apanhar canvas
  alargado.
- Testes host (não é aparelho): frente
  `testar_triplo5_piu.py` FALHAS 0; paridade 3DS/R36S
  idempotente (0 regravados); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK (após
  atualizar o pino do autoteste poses largas 425→437);
  Mobile captura real Robolectric BUILD SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo5-piu-2026-12-26/` (contato não é
  captura).
- Falta: triplo integral aprovado um a um (blend ainda
  388/918 só no Piu), voz gravada, foto boa do Jhonatan,
  veredito lado a lado, decisão tamanho Mobile, subida/CI
  quando ele mandar, aparelho real. Pacote Projetos
  atualizado, não aplicado.
