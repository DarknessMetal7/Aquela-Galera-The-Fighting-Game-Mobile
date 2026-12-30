# Triplo 3 do Jão — 2026-12-26 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `j3_*` das famílias fracas (chute aéreo,
  apanhar aéreo, apanhar, agachar, impacto guarda agachado,
  bloquear, bloquear agachado, soco baixo, impacto guarda,
  pouso agachado, soco aéreo, soco, dash trás, virar, virar
  agachado, sair guarda agachado, pouso, virar corrida,
  subir, entrar guarda agachado, descer, dash frente,
  pré-pulo, idle), 4 folhas chroma magenta 1600×800 3×2 da
  direção aprovada 2026-12-24 + contato triplo2, conferidas
  uma a uma, nenhuma descartada: rosto magro/alongado, barba
  curta rala + cavanhaque, brinco, gorro xadrez preto/branco,
  camiseta branca geek, jeans azul, tênis preto/branco, magro
  braços finos, proporção do Darkness. Folha gerada, não
  desenho à mão literal, sem aprovação do Guigo ainda.
  Ressalvas: soco_baixo lê avanço em pé; dash_tras aéreo
  inclinado; virar costas parciais; virar_agachado mão no
  chão; descer lê passo; poses ativas em slot sem `hit=`.
- Mobile 0.292.0/code355: cada `j3_*` substitui slot blend
  `j2_b_*` sem `hit=` do clip semântico, ticks/hitboxes/save
  intactos, blend **458→434/918**, Jão 96→**120 poses novas
  distintas**, 394→418 sprites, zips 64 partes/6.355,
  fatorPoseJ3Jao20261226 1.1818f, preload só joao (Sombra
  copia lendo a pasta joao, sem duplicar).
- 3DS 0.268.0: slots var livres 15 + meio livres 9
  (semântica aproximada declarada), gfx.zip 1.962
  entradas/28.826.754 bytes, sha256 `45a4a31a…`, pinos de
  remontar_gfx atualizados. Ressalva: soco_baixo canvas
  alargado 1,657×; var pequeno.
- R36S 2.169.0: slots variante livres (joao-sequela segue
  187 PNG, ch=6), bases intactas, LARG 323→327, 155 pinos
  de versão trocados, autoteste poses largas 327. Ressalva:
  agachar/cair/bloquear em slot pequeno (escala do molde).
- Testes host (não é aparelho): frente
  `testar_triplo3_jao.py` FALHAS 0; paridade 3DS/R36S
  idempotente (0 regravados); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK; Mobile
  captura real host BUILD SUCCESSFUL (compila o
  MainActivity real).
- Capturas reais host conferidas em
  `capturas-reais/triplo3-jao-2026-12-26/` (luta na Usina
  Darkness × Jão, HUD/retratos sem caixa preta; seleção
  grade 11 com Sombra bloqueado; contato não é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  434/918 só no Jão), voz gravada, foto boa do Jhonatan,
  veredito lado a lado, decisão tamanho Mobile, subida/CI
  quando ele mandar, aparelho real. Pacote Projetos
  atualizado, não aplicado.
