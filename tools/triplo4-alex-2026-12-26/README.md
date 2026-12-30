# Triplo 4 do Alex — 2026-12-26 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `a4_*` das famílias fracas (bloquear,
  bloquear agachado, agachar, impacto guarda, impacto
  guarda agachado, apanhar, soco preciso prep, soco baixo,
  soco aéreo descendo, chute aéreo descendo, corte costas
  prep, avanço rápido, dash trás, dash frente, virar,
  virar agachado, pouso, pouso agachado, entrar guarda,
  sair guarda, subir, descer, pré-pulo, idle quicando),
  4 folhas chroma magenta 1600×800 3×2 da folha D +
  contato triplo3, conferidas uma a uma, nenhuma
  descartada: careca, bandana azul royal, camiseta preta,
  cargo azul royal, não musculoso, proporção do Darkness,
  sem paletó/chapéu/jaqueta/gravata/chama. Folha gerada,
  não desenho à mão literal, sem aprovação do Guigo ainda.
  Ressalvas: chute aéreo perna dobrada lê salto; dash trás
  aéreo sentado; virar costas parciais; virar agachado lê
  pouso agachado; pré-pulo lê salto agachado aéreo; sair
  guarda olhando pra cima; subir/descer vizinhos; soco
  preciso palma aberta mirando; poses ativas em slot sem
  `hit=`.
- Mobile 0.295.0/code358: cada `a4_*` substitui slot blend
  `a_b_*` sem `hit=` do clip semântico, ticks/hitboxes/save
  intactos, blend **485→461/918**, Alex 120→**144 poses
  novas distintas**, 636→660 sprites, zips 64 partes/6.427,
  fatorPoseA4Alex20261226 1.1818f, preload só alex
  (Sombra copia lendo a pasta alex, sem duplicar).
- 3DS 0.271.0: slots var/meio livres 9+2 + derivado
  alex_f60-f67/f33/f35/f36/f38/f41 (semântica aproximada
  declarada), 3 canvas alargados até 1,844×, gfx.zip
  1.962 entradas/28.362.986 bytes, sha256 `0fd7a98f…`,
  pinos de remontar_gfx atualizados.
- R36S 2.172.0: slots variante livres (alex segue 187 PNG,
  ch=5), bases intactas, LARG 340→352, 155 pinos de
  versão trocados, pino do autoteste poses largas 352.
  Ressalva: agachar/descer em slot pequeno (escala do
  molde).
- Testes host (não é aparelho): frente
  `testar_triplo4_alex.py` FALHAS 0; paridade 3DS/R36S
  idempotente (0 regravados); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK
  (168 ok, TESTE HEADLESS: OK); Mobile captura real host
  BUILD SUCCESSFUL (compila o MainActivity real).
- Capturas reais host conferidas em
  `capturas-reais/triplo4-alex-2026-12-26/` (contato não é
  captura).
- Falta: triplo integral aprovado um a um (blend ainda
  461/918 só no Alex), voz gravada, foto boa do Jhonatan,
  veredito lado a lado, decisão tamanho Mobile, subida/CI
  quando ele mandar, aparelho real. Pacote Projetos
  atualizado, não aplicado.
