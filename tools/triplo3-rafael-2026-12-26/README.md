# Triplo 3 do Rafael — 2026-12-26 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `rf3_*` das famílias fracas (chute aéreo,
  apanhar aéreo, apanhar, agachar, impacto guarda agachado,
  bloquear, bloquear agachado, soco baixo, impacto guarda,
  pouso agachado, soco aéreo, soco, dash trás, virar, virar
  agachado, sair guarda agachado, pouso, virar corrida,
  subir, entrar guarda agachado, descer, dash frente,
  pré-pulo, idle), 4 folhas chroma magenta 1600×800 3×2 da
  direção aprovada 2026-12-24 + contato triplo2, conferidas
  uma a uma, nenhuma descartada: magro, topo descolorido,
  bigode fino + faixa no queixo, piercing, faixa vermelha,
  bêbado cambaleando, proporção do Darkness. Folha gerada,
  não desenho à mão literal, sem aprovação do Guigo ainda.
  Ressalvas: soco_baixo lê avanço em pé; virar costas
  parciais; sair_guarda_agachado lê passo; idle cabeça pra
  trás; poses ativas em slot sem `hit=`.
- Mobile 0.290.0/code353: cada `rf3_*` substitui slot blend
  `r2_b_*` sem `hit=` do clip semântico, ticks/hitboxes/save
  intactos, blend **486→462/918**, Rafael 96→**120 poses
  novas distintas**, 394→418 sprites, zips 64 partes/6.307,
  fatorPoseRf3Rafael20261226 1.1818f, preload só rafael
  (Sombra copia lendo a pasta rafael, sem duplicar).
- 3DS 0.266.0: slots meio livres 9 + derivado
  f60–f71/f162/f33/f35 (semântica aproximada declarada),
  gfx.zip 1.962 entradas/28.929.277 bytes, sha256
  `c248814c…`, pinos de remontar_gfx atualizados. Ressalva:
  f33/f35/f65–f67 canvas baixo, pose entra pequena.
- R36S 2.167.0: slots variante livres (rafael-nazario segue
  187 PNG, ch=8), bases intactas, LARG 307→311, 154 pinos
  de versão trocados, pino do autoteste de poses largas
  atualizado. Ressalva: agachar/cair/bloquear em slot
  pequeno (escala do molde).
- Testes host (não é aparelho): frente
  `testar_triplo3_rafael.py` FALHAS 0; paridade 3DS/R36S
  idempotente (0 regravados); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK; Mobile
  captura real host BUILD SUCCESSFUL (compila o
  MainActivity real).
- Capturas reais host conferidas em
  `capturas-reais/triplo3-rafael-2026-12-26/` (luta na Usina
  Darkness × Rafael, PRIMEIRO GOLPE/CONTRA-ATAQUE,
  HUD/retratos sem caixa preta; seleção grade 11 com Sombra
  bloqueado; contato não é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  462/918 só no Rafael), voz gravada, foto boa do Jhonatan,
  veredito lado a lado, decisão tamanho Mobile, subida/CI
  quando ele mandar, aparelho real. Pacote Projetos
  atualizado, não aplicado.
