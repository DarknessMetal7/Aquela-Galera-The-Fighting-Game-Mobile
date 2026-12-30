# Triplo 5 do PV — 2026-12-26 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI. Com esta rodada o triplo5 fecha nos 9
(Darkness/Batuta já triplo6).

- 24 poses novas `pv6_*` das famílias fracas (bloquear,
  bloquear agachado, agachar, impacto guarda, impacto
  guarda agachado, apanhar, apanhar aéreo, soco baixo,
  soco aéreo, chute aéreo, dash trás/frente, virar, virar
  agachado, pouso, pouso agachado, entrar/sair guarda,
  subir, descer, pré-pulo, idle, freada, apanhar giro),
  4 folhas chroma magenta 1600×800 3×2 da direção
  aprovada 2026-12-24 + contato triplo4, conferidas uma a
  uma, nenhuma descartada: magro sem musculoso excessivo,
  degradê curto, bigode fino, cavanhaque curto, tatuagens,
  corrente dourada, camiseta bege lisa, calça verde escura,
  botas pretas, quicando estilo Joe, proporção do Darkness.
  Folha gerada, não desenho à mão literal, sem aprovação do
  Guigo ainda. Ressalvas: soco_baixo aéreo lê soco em salto;
  chute aéreo em pé lê chute frente; dash trás aéreo
  inclinado; virar costas parciais; sair guarda anda
  relaxado; subir/descer vizinhos; freada aérea; poses
  ativas em slot sem `hit=`.
- Mobile 0.313.0/code376: cada `pv6_*` substitui slot blend
  `pv2_b_*` sem `hit=` do clip semântico, ticks/hitboxes/save
  intactos, blend **406→382/918**, PV 144→**168 poses
  novas distintas**, 442→466 sprites, zips 72 partes/6.859,
  fatorPosePv6Pv20261226 1.1818f, preload só pv
  (Sombra sem duplicar).
- 3DS 0.289.0: slot derivado pv_f00-f23 livre
  (semântica aproximada declarada), gfx.zip 1.962
  entradas/27.137.867 bytes, sha256 `d8c4e11d…`,
  pinos de remontar_gfx atualizados. Ressalva:
  impacto_agachado/pre_pulo em slot pequeno.
- R36S 2.190.0: slots variante livres (paulo-vitor-pv segue
  187 PNG, ch=10), LARG 479→482, 154 pinos de versão
  trocados. Ressalva: impacto_agachado/pre_pulo em slot
  pequeno, soco_baixo canvas alargado 1,35×.
- Testes host (não é aparelho): frente
  `testar_triplo5_pv.py` FALHAS 0; paridade 3DS/R36S
  idempotente (0 regravados); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK;
  Mobile captura real Robolectric BUILD SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo5-pv-2026-12-26/` (Darkness × PV na
  Usina, HUD/retratos sem caixa preta; seleção grade 11,
  Sombra bloqueado; contato não é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  382/918 só no PV), voz gravada, foto boa do Jhonatan,
  veredito lado a lado, decisão tamanho Mobile, subida/CI
  quando ele mandar, aparelho real. Pacote Projetos
  atualizado, não aplicado.
