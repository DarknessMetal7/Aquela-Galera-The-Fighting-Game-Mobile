# Triplo 3 do Gil — 2026-12-26 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `gl3_*` das famílias fracas (chute aéreo,
  apanhar aéreo, apanhar, agachar, impacto guarda agachado,
  bloquear, bloquear agachado, soco baixo, impacto guarda,
  pouso agachado, soco aéreo, soco, dash trás, virar, virar
  agachado, sair guarda agachado, pouso, virar corrida,
  subir, entrar guarda agachado, descer, dash frente,
  pré-pulo, idle), 4 folhas chroma magenta 1600×800 3×2 da
  direção aprovada 2026-12-24 + contato triplo2, conferidas
  uma a uma, nenhuma descartada: cabelão castanho ondulado
  ombros, bigode/cavanhaque/barba curta, camiseta cinza-escuro,
  corrente prateada, tatuagens antebraços, cargo preta,
  proporção do Darkness. Folha gerada, não desenho à mão
  literal, sem aprovação do Guigo ainda. Ressalvas:
  virar_agachado mão no chão/costas parciais; dash_tras
  aéreo; subir/descer/idle vizinhos; braços definidos;
  poses ativas em slot sem `hit=`.
- Mobile 0.291.0/code354: cada `gl3_*` substitui slot blend
  `g2_b_*` sem `hit=` do clip semântico, ticks/hitboxes/save
  intactos, blend **461→437/918**, Gil 96→**120 poses novas
  distintas**, 394→418 sprites, zips 64 partes/6.331,
  fatorPoseGl3Gil20261226 1.1818f, preload só gil (Sombra
  copia lendo a pasta gil, sem duplicar).
- 3DS 0.267.0: slots meio livres 9 + derivado
  f60–f71/f162/f33/f35 (semântica aproximada declarada),
  gfx.zip 1.962 entradas/28.898.802 bytes, sha256
  `a969137b…`, pinos de remontar_gfx atualizados. Ressalva:
  f33/f35/f65–f67 canvas baixo, pose entra pequena.
- R36S 2.168.0: slots variante livres (gil-marvila segue
  187 PNG, ch=9), bases intactas, LARG 311→323, 154 pinos
  de versão trocados, teto permille do autoteste 2300→2500
  (chute15_c 2483). Ressalva: agachar/cair/bloquear em slot
  pequeno (escala do molde).
- Testes host (não é aparelho): frente
  `testar_triplo3_gil.py` FALHAS 0; paridade 3DS/R36S
  idempotente (0 regravados); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK; Mobile
  captura real host BUILD SUCCESSFUL (compila o
  MainActivity real).
- Capturas reais host conferidas em
  `capturas-reais/triplo3-gil-2026-12-26/` (luta na Usina
  Darkness × Gil, HUD/retratos sem caixa preta; seleção
  grade 11 com Sombra bloqueado; contato não é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  437/918 só no Gil), voz gravada, foto boa do Jhonatan,
  veredito lado a lado, decisão tamanho Mobile, subida/CI
  quando ele mandar, aparelho real. Pacote Projetos
  atualizado, não aplicado.
