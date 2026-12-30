# Triplo 5 do Jão — 2026-12-26 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `j5_*` das famílias fracas (bloquear,
  bloquear agachado, agachar, impacto guarda, impacto
  guarda agachado, apanhar, apanhar aéreo, soco baixo,
  soco aéreo, chute aéreo, dash trás/frente, virar, virar
  agachado, pouso, pouso agachado, entrar/sair guarda,
  subir, descer, pré-pulo, idle, freada, apanhar giro),
  4 folhas chroma magenta 1600×800 3×2 da direção
  aprovada 2026-12-24 + contato triplo4, conferidas uma a
  uma, nenhuma descartada: rosto magro/alongado, barba
  curta rala + cavanhaque, brinco, gorro xadrez
  preto/branco, camiseta branca geek, jeans azul, magro
  braços finos, proporção do Darkness. Folha gerada, não
  desenho à mão literal, sem aprovação do Guigo ainda.
  Ressalvas: braços definidos; soco_baixo lê médio; chute
  aéreo lê queda; dash aéreo inclinado; virar costas
  parciais; pré-pulo aéreo; freada lê queda sentado;
  subir/descer/idle vizinhos; poses ativas em slot sem
  `hit=`.
- Mobile 0.312.0/code375: cada `j5_*` substitui slot
  blend `j2_b_*` sem `hit=` do clip semântico,
  ticks/hitboxes/save intactos, blend **410→386/918**,
  Jão 144→**168 poses novas distintas**, 442→466
  sprites, zips 72 partes/6.835, fatorPoseJ5Jao20261226
  1.1818f, preload só joao (Sombra sem duplicar).
- 3DS 0.288.0: slot derivado joao_f00-f23 livre
  (semântica aproximada declarada), gfx.zip 1.962
  entradas/27.192.954 bytes, sha256 `fb8e019b…`, pinos de
  remontar_gfx atualizados.
- R36S 2.189.0: slots variante livres (joao-sequela segue
  187 PNG, ch=6), LARG 475→479, 156 pinos de versão
  trocados. Ressalva: impacto_agachado/pre_pulo em slot
  pequeno, soco_baixo canvas alargado 1,35×.
- Testes host (não é aparelho): frente
  `testar_triplo5_jao.py` FALHAS 0; paridade 3DS/R36S
  idempotente (0 regravados); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK;
  Mobile captura real Robolectric BUILD SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo5-jao-2026-12-26/` (Darkness ×
  Jão na Usina, HUD/retratos sem caixa preta; seleção
  grade 11 com Sombra bloqueado; contato não é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  386/918 só no Jão), voz gravada, foto boa do
  Jhonatan, veredito lado a lado do Guigo, decisão tamanho
  Mobile, subida/CI quando ele mandar, aparelho real.
  Pacote Projetos atualizado, não aplicado.
