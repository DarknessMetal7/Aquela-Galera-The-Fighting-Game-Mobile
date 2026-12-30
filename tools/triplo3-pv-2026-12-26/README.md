# Triplo 3 do PV — 2026-12-26 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI. Com esta rodada o triplo3 fecha nos 9
(Darkness/Batuta já triplo5).

- 24 poses novas `pv4_*` das famílias fracas (chute aéreo
  descendo, apanhar aéreo, apanhar, agachar, impacto guarda
  agachado, bloquear, bloquear agachado, soco baixo, impacto
  guarda, pouso agachado, soco aéreo, soco, dash trás, virar,
  virar agachado, sair guarda agachado, pouso, virar corrida,
  subir, entrar guarda agachado, descer, dash frente,
  pré-pulo, idle quicando), 4 folhas chroma magenta 1600×800
  3×2 da direção aprovada 2026-12-24 + contato triplo2,
  conferidas uma a uma; folha2 original descartada e regerada
  (camisa rasgada/peito musculoso numa pose): degradê curto,
  bigode fino + cavanhaque curto, tatuagens, corrente dourada,
  camiseta bege lisa, cargo verde escura, botas pretas, magro
  sem musculoso excessivo, proporção do Darkness. Folha
  gerada, não desenho à mão literal, sem aprovação do Guigo
  ainda. Ressalvas: dash_tras aéreo inclinado; virar costas
  parciais; virar_agachado mão no chão; subir/descer/idle
  vizinhos; poses ativas em slot sem `hit=`.
- Mobile 0.293.0/code356: cada `pv4_*` substitui slot blend
  `pv2_b_*` sem `hit=` do clip semântico, ticks/hitboxes/save
  intactos, blend **454→430/918**, PV 96→**120 poses novas
  distintas**, 394→418 sprites, zips 64 partes/6.379,
  fatorPosePv4Pv20261226 1.1818f, preload só pv (Sombra
  copia lendo a pasta pv, sem duplicar).
- 3DS 0.269.0: slots pv_var livres 15 + meio_pv livres 9
  (semântica aproximada declarada), gfx.zip 1.962
  entradas/28.769.815 bytes, sha256 `6531bdbe…`, pinos de
  remontar_gfx atualizados.
- R36S 2.170.0: slots variante livres (paulo-vitor-pv segue
  187 PNG, ch=10), bases intactas, LARG 327→334, 154 pinos
  de versão trocados, autoteste poses largas 334. Ressalva:
  agachar/cair/bloquear em slot pequeno (escala do molde).
- Testes host (não é aparelho): frente
  `testar_triplo3_pv.py` FALHAS 0; paridade 3DS/R36S
  idempotente (0 regravados); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK (após
  trocar os 154 pinos de versão); Mobile captura real host
  BUILD SUCCESSFUL (compila o MainActivity real).
- Capturas reais host conferidas em
  `capturas-reais/triplo3-pv-2026-12-26/` (luta na Usina
  Darkness × PV, PRIMEIRO GOLPE, HUD/retratos sem caixa
  preta, proporção coerente; seleção grade 11 com Sombra
  bloqueado; contato não é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  430/918 só no PV), voz gravada, foto boa do Jhonatan,
  veredito lado a lado, decisão tamanho Mobile, subida/CI
  quando ele mandar, aparelho real. Pacote Projetos
  atualizado, não aplicado.
