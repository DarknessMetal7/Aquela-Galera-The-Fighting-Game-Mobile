# Triplo 5 do Rafael — 2026-12-26 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `rf5_*` das famílias fracas (bloquear,
  bloquear agachado, agachar, impacto guarda, impacto
  guarda agachado, apanhar, apanhar aéreo, soco baixo,
  soco aéreo, chute aéreo, dash trás/frente, virar, virar
  agachado, pouso, pouso agachado, entrar/sair guarda,
  subir, descer, pré-pulo, idle, freada, apanhar giro),
  4 folhas chroma magenta 1600×800 3×2 da direção
  aprovada 2026-12-24 + contato triplo4, conferidas uma a
  uma, nenhuma descartada: magro braços finos, topo
  descolorido, bigode fino + faixa no queixo, piercing,
  faixa vermelha na cintura, bêbado cambaleando, proporção
  do Darkness. Folha gerada, não desenho à mão literal,
  sem aprovação do Guigo ainda. Ressalvas: chute aéreo lê
  queda perna estendida; dash trás aéreo inclinado; virar
  costas parciais; subir/descer vizinhos; idle cabeça pra
  trás; apanhar giro de costas; poses ativas em slot sem
  `hit=`.
- Mobile 0.310.0/code373: cada `rf5_*` substitui slot
  blend `r2_b_*` sem `hit=` do clip semântico,
  ticks/hitboxes/save intactos, blend **438→414/918**,
  Rafael 144→**168 poses novas distintas**, 442→466
  sprites, zips 71 partes/6.787 (parte nova
  sprites-rafael-parte4), fatorPoseRf5Rafael20261226
  1.1818f, preload só rafael (Sombra sem duplicar).
- 3DS 0.286.0: slot derivado rafael_f00-f23 livre
  (semântica aproximada declarada), gfx.zip 1.962
  entradas/27.287.465 bytes, sha256 `e1b28070…`, pinos de
  remontar_gfx atualizados. Ressalva: soco_baixo/dash
  canvas alargado até 1,47×.
- R36S 2.187.0: slots variante/intermediário livres
  (rafael-nazario segue 187 PNG, ch=8), LARG 459→468,
  155 pinos de versão trocados. Ressalva:
  bloquear_agachado/pouso_agachado em slot pequeno,
  soco_baixo canvas alargado 2,06×.
- Testes host (não é aparelho): frente
  `testar_triplo5_rafael.py` FALHAS 0; paridade 3DS/R36S
  idempotente (0 regravados); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK (após
  atualizar pino LARG 459→468); Mobile captura real
  Robolectric BUILD SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo5-rafael-2026-12-26/` (Darkness ×
  Rafael na Usina, HUD/retratos sem caixa preta; seleção
  grade 11 com Sombra bloqueado; contato não é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  414/918 só no Rafael), voz gravada, foto boa do
  Jhonatan, veredito lado a lado do Guigo, decisão tamanho
  Mobile, subida/CI quando ele mandar, aparelho real.
  Pacote Projetos atualizado, não aplicado.
