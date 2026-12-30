# Triplo 6 do Rafael — 2026-12-27 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `rf6_*` das famílias fracas (idle,
  bloquear, bloquear agachado, agachar, impacto guarda,
  impacto guarda agachado, apanhar, apanhar aéreo, soco
  baixo, soco aéreo, chute aéreo, dash trás, virar, virar
  agachado, pouso, pouso agachado, entrar guarda, sair
  guarda, subir, descer, dash frente, freada, especial
  prep, super prep), 4 folhas chroma magenta 1600×800 3×2
  da direção aprovada 2026-12-24 + contato triplo5,
  conferidas uma a uma, nenhuma descartada: magro braços
  finos, topo descolorido, bigode fino + faixa no queixo,
  piercing, faixa vermelha na cintura, bêbado cambaleando,
  proporção do Darkness. Folha gerada, não desenho à mão
  literal, sem aprovação do Guigo ainda. Ressalvas:
  bloquear palmas abertas; impacto cabeça trás; apanhar lê
  aéreo; dash trás aéreo horizontal; pouso aéreo;
  subir/descer vizinhos; freada braços abertos; poses
  ativas em slot sem `hit=`.
- Mobile 0.321.0/code384: cada `rf6_*` substitui slot
  blend `r2_b_*` sem `hit=` do clip semântico,
  ticks/hitboxes/save intactos, blend **414→390/918**,
  Rafael 168→**192 poses novas distintas**, 466→490
  sprites, zips 73 partes/7.051,
  fatorPoseRf6Rafael20261227 1.1818f, preload só rafael
  (Sombra sem duplicar).
- 3DS 0.298.0: **18/24 aplicadas** em slot derivado
  rafael_f24-f29/f38/f41/f42/f47-f53/f55/f56 livre
  (semântica aproximada declarada); 6 sem slot
  (subir/descer/dash_frente/freada/especial_prep/
  super_prep) pra atlas novo, declarado. gfx.zip 2.054
  entradas/27.979.030 bytes, sha256 `e2a4fe30…`, pinos de
  remontar_gfx atualizados. Ressalva: dash_tras canvas
  alargado até 1,48×.
- R36S 2.199.0: 24/24 em slot variante livre
  (rafael-nazario segue 187 PNG, ch=8), LARG 527→539,
  155 pinos de versão trocados + pino LARG do autoteste
  527→539 após 1 falha. Ressalva: apanhar_aereo/freada em
  slot pequeno, canvas alargado até 1,85×.
- Testes host (não é aparelho): frente
  `testar_triplo6_rafael.py` FALHAS 0; paridade 3DS/R36S
  idempotente (0 regravados); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK; Mobile
  captura real Robolectric BUILD SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo6-rafael-2026-12-27/` (Darkness ×
  Rafael na Usina, HUD/retratos sem caixa preta; seleção
  grade 11 com Sombra bloqueado; contato não é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  390/918 só no Rafael), atlas novo 3DS pras 6 sem slot,
  voz gravada, foto boa do Jhonatan, veredito lado a lado
  do Guigo, decisão tamanho Mobile, subida/CI quando ele
  mandar, aparelho real. Pacote Projetos atualizado, não
  aplicado.
