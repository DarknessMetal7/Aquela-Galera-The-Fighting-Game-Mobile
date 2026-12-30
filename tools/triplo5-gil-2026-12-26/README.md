# Triplo 5 do Gil — 2026-12-26 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `gl5_*` das famílias fracas (bloquear,
  bloquear agachado, agachar, impacto guarda, impacto
  guarda agachado, apanhar, apanhar aéreo, soco baixo,
  soco aéreo, chute aéreo, dash trás/frente, virar, virar
  agachado, pouso, pouso agachado, entrar/sair guarda,
  subir, descer, pré-pulo, idle, freada, apanhar giro),
  4 folhas chroma magenta 1600×800 3×2 da direção
  aprovada 2026-12-24 + contato triplo4, conferidas uma a
  uma, nenhuma descartada: cabelão castanho ondulado até
  os ombros, bigode/cavanhaque/barba curta, tatuagens,
  camiseta cinza-escuro, corrente prateada, cargo preta,
  magro, proporção do Darkness. Folha gerada, não desenho
  à mão literal, sem aprovação do Guigo ainda. Ressalvas:
  braços definidos; chute aéreo lê queda; dash aéreo
  inclinado; virar costas parciais; pouso mão chão aéreo;
  subir/descer/idle vizinhos; freada lê corrida; apanhar
  giro de costas; poses ativas em slot sem `hit=`.
- Mobile 0.311.0/code374: cada `gl5_*` substitui slot
  blend `g2_b_*` sem `hit=` do clip semântico,
  ticks/hitboxes/save intactos, blend **413→389/918**,
  Gil 144→**168 poses novas distintas**, 442→466
  sprites, zips 72 partes/6.811 (parte nova
  sprites-gil-parte4), fatorPoseGl5Gil20261226
  1.1818f, preload só gil (Sombra sem duplicar).
- 3DS 0.287.0: slot derivado gil_f00-f23 livre
  (semântica aproximada declarada), gfx.zip 1.962
  entradas/27.267.315 bytes, sha256 `afb560c8…`, pinos de
  remontar_gfx atualizados. Ressalva: soco_baixo/dash
  canvas alargado até 1,22×.
- R36S 2.188.0: slots variante/intermediário livres
  (gil-marvila segue 187 PNG, ch=9), LARG 468→475,
  154 pinos de versão trocados. Ressalva:
  impacto_agachado/pre_pulo em slot pequeno,
  soco_baixo canvas alargado 1,43×.
- Testes host (não é aparelho): frente
  `testar_triplo5_gil.py` FALHAS 0; paridade 3DS/R36S
  idempotente (0 regravados); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK;
  Mobile captura real Robolectric BUILD SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo5-gil-2026-12-26/` (Darkness ×
  Gil na Usina, PRIMEIRO GOLPE, HUD/retratos sem caixa
  preta; seleção grade 11 com Sombra bloqueado; contato
  não é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  389/918 só no Gil), voz gravada, foto boa do
  Jhonatan, veredito lado a lado do Guigo, decisão tamanho
  Mobile, subida/CI quando ele mandar, aparelho real.
  Pacote Projetos atualizado, não aplicado.
