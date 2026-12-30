# Triplo 3 do Mushi — 2026-12-26 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `mu3_*` das famílias fracas (tonto,
  andar-trás, cair, vitória, entrada, taunt, MAX, esquiva,
  levantar, correr, rec aérea, empurrão, chute judô, andar,
  rolamento, rasteira, chute aéreo, derrota, queda pesada,
  bloquear agachado, palma baixa, contra-ataque, agachar,
  bloquear), 4 folhas chroma magenta 1600×800 3×2 da folha
  E + contato triplo2, conferidas uma a uma, nenhuma
  descartada: cabelo cacheado escuro, bigode/cavanhaque
  pequeno, camiseta vermelha lisa, cargo cinza-escuro,
  tênis azul, proporção do Darkness, sem avental/raio azul.
  Folha gerada, não desenho à mão literal, sem aprovação do
  Guigo ainda. Ressalvas: taunt aponta dedo; chute judô
  joelho alto lê joelhada; chute aéreo joelho dobrado;
  bloquear com punhos; cair/rec aérea aéreos; poses ativas
  em slot sem `hit=`.
- Mobile 0.288.0/code351: cada `mu3_*` substitui slot blend
  `m2_b_*` sem `hit=` do clip semântico, ticks/hitboxes/save
  intactos, blend **353→329/888**, Mushi 96→**120 poses
  novas distintas**, 606→630 sprites, zips 64 partes/6.259,
  fatorPoseMu3Mushi20261226 1.1818f, preload só mushi
  (Sombra copiando lê a pasta mushi, sem duplicar).
- 3DS 0.264.0: slots var/meio livres 12+12 (restam 9 var +
  3 meio; semântica aproximada declarada), 1 canvas alargado
  1,610× (empurrão), gfx.zip 1.962 entradas/29.329.480
  bytes, sha256 `e67833e2…`, pinos de remontar_gfx
  atualizados.
- R36S 2.165.0: slots variante livres (mushi segue 187 PNG,
  ch=4), bases intactas, LARG 292→296, 155 pinos de versão
  trocados. Ressalva: levantar/rasteira/bloquear em slot
  pequeno (escala do molde).
- Testes host (não é aparelho): frente
  `testar_triplo3_mushi.py` FALHAS 0; paridade 3DS/R36S
  idempotente (0 regravados); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK; Mobile
  captura real host BUILD SUCCESSFUL (compila o MainActivity
  real).
- Capturas reais host conferidas em
  `capturas-reais/triplo3-mushi-2026-12-26/` (contato não é
  captura).
- Falta: triplo integral aprovado um a um (blend ainda
  329/888 só no Mushi), voz gravada, foto boa do Jhonatan,
  veredito lado a lado, decisão tamanho Mobile, subida/CI
  quando ele mandar, aparelho real. Pacote Projetos
  atualizado, não aplicado.
