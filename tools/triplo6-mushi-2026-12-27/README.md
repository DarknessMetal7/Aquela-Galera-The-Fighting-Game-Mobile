# Triplo 6 do Mushi — 2026-12-27 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `mu6_*` das famílias fracas (idle,
  bloquear, bloquear agachado, agachar, impacto guarda,
  impacto guarda agachado, apanhar, apanhar aéreo, palma
  baixa, palma aérea, chute aéreo, dash trás, virar,
  virar agachado, pouso, pouso agachado, entrar guarda,
  sair guarda agachado, subir, descer, corrida início,
  freada, avanço agarrão prep, judô longe prep), 4 folhas
  chroma magenta 1600×800 3×2 da folha E aprovada +
  contato triplo5, conferidas uma a uma, nenhuma
  descartada: cabelo cacheado escuro, bigode/cavanhaque
  pequeno, camiseta vermelha lisa, cargo cinza-escuro,
  tênis azul, proporção do Darkness, sem avental/raio
  azul. Folha gerada, não desenho à mão literal, sem
  aprovação do Guigo ainda. Ressalvas: impacto olhos
  arregalados; apanhar dente rangendo; dash trás lê
  avanço; virar costas parciais; pouso punhos fechados;
  subir joelho e mão no chão; corrida início aérea;
  freada sem poeira; poses ativas em slot sem `hit=`.
- Mobile 0.319.0/code382: cada `mu6_*` substitui slot
  blend `m2_b_*` sem `hit=` do clip semântico,
  ticks/hitboxes/save intactos, blend **281→257/888**,
  Mushi 168→**192 poses novas distintas**, 678→702
  sprites do Mushi, zips 73 partes/7.003,
  fatorPoseMu6Mushi20261227 1.1818f, preload só mushi
  (Sombra copia lendo a pasta mushi, sem duplicar).
- 3DS 0.296.0: **22/24 aplicadas** em slot derivado
  mushi_f24-f29/f33/f35/f36/f38/f41/f42/f47-f53/f55/f56/
  f162 livre (semântica aproximada declarada); 2 sem slot
  (avanco_agarrao/judo_longe) ficam pra atlas novo,
  declarado. gfx.zip 2.029 entradas/27.746.959 bytes,
  sha256 `f26a3d84…`, pinos de remontar_gfx atualizados.
  Ressalva: palma baixa/aérea e dash trás canvas alargado
  até 2,20×.
- R36S 2.197.0: 24/24 em slot variante livre (mushi
  segue 187 PNG, ch=4), LARG 508→517, 154 pinos de
  versão trocados. Ressalva: apanhar aéreo/pouso
  agachado em slot pequeno; palma baixa/freada canvas
  alargado.
- Testes host (não é aparelho): frente
  `testar_triplo6_mushi.py` FALHAS 0; paridade 3DS/R36S
  idempotente (0 regravados); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK;
  Mobile captura real Robolectric BUILD SUCCESSFUL
  (1ª tentativa com oponente 5 = Alex, refeita com
  4 = Mushi).
- Capturas reais host conferidas em
  `capturas-reais/triplo6-mushi-2026-12-27/` (Darkness ×
  Mushi na Usina; contato não é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  257/888 só no Mushi), atlas novo 3DS pras 2 sem slot,
  voz gravada, foto boa do Jhonatan, veredito lado a
  lado, decisão tamanho Mobile, subida/CI quando ele
  mandar, aparelho real. Pacote Projetos atualizado,
  não aplicado.
