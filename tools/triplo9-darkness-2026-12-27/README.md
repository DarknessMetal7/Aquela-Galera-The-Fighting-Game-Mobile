# Triplo 9 do Darkness — 2026-12-27 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `dk9_*` das famílias fracas (entrada,
  taunt, vitória, tonto, derrota, andar, andar-trás,
  correr, pular, rolamento, esquiva, cair, levantar,
  rec aérea, MAX, virar defesa, freada, garra cruzada
  prep, garra gancho prep, rekka2 prep, rekka3 prep,
  garra recuo prep, garra aérea prep, especial prep),
  4 folhas chroma verde 1600×800 3×2 da opção D +
  contato triplo8, conferidas uma a uma, nenhuma
  descartada: magrinho, cabelão cacheado roxo, bigode+
  cavanhaque, lápis nos olhos, garras sempre abertas.
  Folha gerada, não desenho à mão literal, sem aprovação
  do Guigo ainda. Ressalvas: taunt mão no quadril;
  vitória garras pouco visíveis; derrota rosto escondido;
  rolamento bola rosto parcial; esquiva lê apanhar; cair
  horizontal; MAX aura roxa nos pés; virar costas
  parciais; freada poeira esverdeada; especial esfera
  roxa; poses ativas em slot sem `hit=`.
- Mobile 0.336.0/code399: cada `dk9_*` substitui slot
  blend `w_b_*` sem `hit=` do clip semântico,
  ticks/hitboxes/save intactos, blend **414→390/952**,
  Darkness 240→**264 poses novas distintas**, 730→754
  sprites guigo, zips 77 partes/7.411 (parte nova
  sprites-guigo-parte11), fatorPoseDk920261227 1.1818f,
  preload só guigo (Sombra sem duplicar).
- 3DS 0.319.0: **0/24 aplicadas** — atlas darkness
  var/meio/f/extra esgotado, sem slot livre; as 24 ficam
  pra frente de atlas novo, declarado. gfx.zip inalterado.
- R36S 2.215.0: **0/24 aplicadas** — sem slot livre
  utilizável (bases preservadas pelos pinos); as 24 ficam
  pra frente de atlas novo, declarado. 154 pinos de
  versão trocados.
- Testes host (não é aparelho): frente
  `testar_triplo9.py` FALHAS 0; paridade idempotente
  (0/24 declarada); 3DS check_syntax OK; R36S
  `make teste` headless OK; Mobile captura real
  Robolectric BUILD SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo9-darkness-2026-12-27/` (Darkness
  × Batuta na Usina, PRIMEIRO GOLPE, HUD/retratos sem
  caixa preta; seleção grade 11, Sombra bloqueado;
  contato não é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  390/952 só no Darkness), atlas novo 3DS/R36S pras 24
  poses sem slot, voz gravada, foto boa do Jhonatan,
  veredito lado a lado, decisão tamanho Mobile, subida/CI
  quando ele mandar, aparelho real. Pacote Projetos
  atualizado, não aplicado.
