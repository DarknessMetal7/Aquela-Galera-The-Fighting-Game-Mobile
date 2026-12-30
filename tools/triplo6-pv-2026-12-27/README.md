# Triplo 6 do PV — 2026-12-27 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI. Com esta rodada o triplo6 fecha nos 9
(Darkness/Batuta já triplo7).

- 24 poses novas `pv7_*` das famílias fracas (idle,
  bloquear, bloquear agachado, agachar, impacto guarda,
  impacto guarda agachado, apanhar, apanhar aéreo, soco
  baixo, soco aéreo, chute aéreo, dash trás, virar, virar
  agachado, pouso, pouso agachado, entrar guarda, sair
  guarda, subir, descer, dash frente, freada, especial
  prep, super prep), 4 folhas chroma magenta 1600×800 3×2
  da direção aprovada 2026-12-24 + contato triplo5,
  conferidas uma a uma, nenhuma descartada: magro sem
  musculoso excessivo, degradê curto, bigode fino,
  cavanhaque curto, tatuagens, corrente dourada, camiseta
  bege lisa, calça verde escura, botas pretas, quicando
  estilo Joe, proporção do Darkness. Folha gerada, não
  desenho à mão literal, sem aprovação do Guigo ainda.
  Ressalvas: impacto lê apanhar cabeça trás; soco_baixo
  aéreo lê médio; chute aéreo em pé lê chute frente; dash
  trás aéreo inclinado; virar lê andar; sair guarda lê
  andar relaxado; freada lê corrida; subir/descer
  vizinhos; poses ativas em slot sem `hit=`; dash_frente
  em slot do clip correr (dash frente sem blend livre).
- Mobile 0.324.0/code387: cada `pv7_*` substitui slot
  blend `pv2_b_*` sem `hit=` do clip semântico,
  ticks/hitboxes/save intactos, blend **382→358/918**,
  PV 168→**192 poses novas distintas**, 466→490
  sprites, zips 74 partes/7.123,
  fatorPosePv7Pv20261227 1.1818f, preload só pv
  (Sombra sem duplicar).
- 3DS 0.301.0: **18/24 aplicadas** em slot derivado
  pv_f24-f29/f38/f41/f42/f47-f53/f55/f56 livre
  (semântica aproximada declarada); 6 sem slot
  (subir/descer/dash_frente/freada/especial_prep/
  super_prep) pra atlas novo, declarado. gfx.zip 2.054
  entradas/27.863.595 bytes, sha256 `ef2b085c…`, pinos de
  remontar_gfx atualizados. Ressalva: soco_aereo canvas
  alargado 1,21×.
- R36S 2.202.0: 24/24 em slot variante livre
  (paulo-vitor-pv segue 187 PNG, ch=10), LARG 548→555,
  154 pinos de versão trocados. Ressalva:
  apanhar_tronco/soco_baixo/soco_aereo/chute/dash_frente
  em slot pequeno, canvas alargado até 1,42×;
  especial/super em slot pequeno.
- Testes host (não é aparelho): frente
  `testar_triplo6_pv.py` FALHAS 0; paridade 3DS/R36S
  idempotente (0 regravados); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK (após
  atualizar pino LARG 548→555); Mobile captura real
  Robolectric BUILD SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo6-pv-2026-12-27/` (Darkness × PV
  na Usina, PRIMEIRO GOLPE, HUD/retratos sem caixa preta;
  seleção grade 11 com Sombra bloqueado; contato não é
  captura).
- Falta: triplo integral aprovado um a um (blend ainda
  358/918 só no PV), atlas novo 3DS pras 6 sem slot,
  voz gravada, foto boa do Jhonatan, veredito lado a lado
  do Guigo, decisão tamanho Mobile, subida/CI quando ele
  mandar, aparelho real. Pacote Projetos atualizado, não
  aplicado.
