# Triplo 6 do Jão — 2026-12-27 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `j6_*` das famílias fracas (idle,
  bloquear, bloquear agachado, agachar, impacto guarda,
  impacto guarda agachado, apanhar, apanhar aéreo, soco
  baixo, soco aéreo, chute aéreo, dash trás, virar, virar
  agachado, pouso, pouso agachado, entrar guarda, sair
  guarda, subir, descer, dash frente, freada, especial
  prep, super prep), 4 folhas chroma magenta 1600×800 3×2
  da direção aprovada 2026-12-24 + contato triplo5,
  conferidas uma a uma, nenhuma descartada: rosto
  magro/alongado, barba curta rala + cavanhaque, brinco,
  gorro xadrez preto/branco, camiseta branca geek, jeans
  azul, magro braços finos, proporção do Darkness. Folha
  gerada, não desenho à mão literal, sem aprovação do
  Guigo ainda. Ressalvas: braços definidos; impacto
  cabeça trás; soco_baixo lê médio; dash trás lê queda
  inclinado; virar costas; pouso joelho chão; freada lê
  corrida sem poeira; subir/descer vizinhos; poses ativas
  em slot sem `hit=`; dash_frente em slot do clip correr
  (dash frente sem blend livre).
- Mobile 0.323.0/code386: cada `j6_*` substitui slot
  blend `j2_b_*` sem `hit=` do clip semântico,
  ticks/hitboxes/save intactos, blend **386→362/918**,
  Jão 168→**192 poses novas distintas**, 466→490
  sprites, zips 73 partes/7.099,
  fatorPoseJ6Jao20261227 1.1818f, preload só joao
  (Sombra sem duplicar).
- 3DS 0.300.0: **18/24 aplicadas** em slot derivado
  joao_f24-f29/f38/f41/f42/f47-f53/f55/f56 livre
  (semântica aproximada declarada); 6 sem slot
  (subir/descer/dash_frente/freada/especial_prep/
  super_prep) pra atlas novo, declarado. gfx.zip 2.054
  entradas/27.884.964 bytes, sha256 `6ab086cd…`, pinos de
  remontar_gfx atualizados. Ressalva: apanhar_aereo
  canvas alargado 1,02×.
- R36S 2.201.0: 24/24 em slot variante livre
  (joao-sequela segue 187 PNG, ch=6), LARG 544→548,
  154 pinos de versão trocados. Ressalva:
  apanhar_aereo/soco_baixo em slot pequeno, canvas
  alargado até 1,85×.
- Testes host (não é aparelho): frente
  `testar_triplo6_jao.py` FALHAS 0; paridade 3DS/R36S
  idempotente (0 regravados); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK; Mobile
  captura real Robolectric BUILD SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo6-jao-2026-12-27/` (Darkness ×
  Jão na Usina, HUD/retratos sem caixa preta; seleção
  grade 11 com Sombra bloqueado; contato não é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  362/918 só no Jão), atlas novo 3DS pras 6 sem slot,
  voz gravada, foto boa do Jhonatan, veredito lado a lado
  do Guigo, decisão tamanho Mobile, subida/CI quando ele
  mandar, aparelho real. Pacote Projetos atualizado, não
  aplicado.
