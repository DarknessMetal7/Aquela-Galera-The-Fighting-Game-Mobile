# Triplo 6 do Gil — 2026-12-27 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `gl6_*` das famílias fracas (idle,
  bloquear, bloquear agachado, agachar, impacto guarda,
  impacto guarda agachado, apanhar, apanhar aéreo, soco
  baixo, soco aéreo, chute aéreo, dash trás, virar, virar
  agachado, pouso, pouso agachado, entrar guarda, sair
  guarda, subir, descer, dash frente, freada, especial
  prep, super prep), 4 folhas chroma magenta 1600×800 3×2
  da direção aprovada 2026-12-24 + contato triplo5,
  conferidas uma a uma, nenhuma descartada: cabelão
  castanho ondulado até os ombros, bigode/cavanhaque/barba
  curta, tatuagens, camiseta cinza-escuro, corrente
  prateada, cargo preta, magro, proporção do Darkness.
  Folha gerada, não desenho à mão literal, sem aprovação
  do Guigo ainda. Ressalvas: braços definidos; cabelo
  voando grande; impacto braços abertos; apanhar cabeça
  trás; dash trás aéreo inclinado; virar costas parciais;
  subir/descer vizinhos; freada sem poeira; poses ativas
  em slot sem `hit=`; dash_frente em slot do clip correr
  (dash frente sem blend livre).
- Mobile 0.322.0/code385: cada `gl6_*` substitui slot
  blend `g2_b_*` sem `hit=` do clip semântico,
  ticks/hitboxes/save intactos, blend **389→365/918**,
  Gil 168→**192 poses novas distintas**, 466→490
  sprites, zips 73 partes/7.075,
  fatorPoseGl6Gil20261227 1.1818f, preload só gil
  (Sombra sem duplicar).
- 3DS 0.299.0: **18/24 aplicadas** em slot derivado
  gil_f24-f29/f38/f41/f42/f47-f53/f55/f56 livre
  (semântica aproximada declarada); 6 sem slot
  (subir/descer/dash_frente/freada/especial_prep/
  super_prep) pra atlas novo, declarado. gfx.zip 2.054
  entradas/27.937.717 bytes, sha256 `4f9c0e89…`, pinos de
  remontar_gfx atualizados. Ressalva: apanhar_aereo
  canvas alargado 1,17×.
- R36S 2.200.0: 24/24 em slot variante livre
  (gil-marvila segue 187 PNG, ch=9), LARG 539→544,
  154 pinos de versão trocados. Ressalva:
  apanhar_aereo/soco_baixo/chute_aereo em slot pequeno,
  canvas alargado até 2,03×.
- Testes host (não é aparelho): frente
  `testar_triplo6_gil.py` FALHAS 0; paridade 3DS/R36S
  idempotente (0 regravados); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK; Mobile
  captura real Robolectric BUILD SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo6-gil-2026-12-27/` (Darkness ×
  Gil na Usina, HUD/retratos sem caixa preta; seleção
  grade 11 com Sombra bloqueado; contato não é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  365/918 só no Gil), atlas novo 3DS pras 6 sem slot,
  voz gravada, foto boa do Jhonatan, veredito lado a lado
  do Guigo, decisão tamanho Mobile, subida/CI quando ele
  mandar, aparelho real. Pacote Projetos atualizado, não
  aplicado.
