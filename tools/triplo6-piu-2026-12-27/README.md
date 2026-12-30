# Triplo 6 do Piu — 2026-12-27 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `p6_*` das famílias fracas (idle,
  bloquear, bloquear agachado, agachar, impacto guarda,
  impacto guarda agachado, apanhar, apanhar aéreo, soco
  baixo, soco aéreo, chute aéreo, dash trás, virar, virar
  agachado, pouso, pouso agachado, entrar guarda, sair
  guarda, subir, descer, dash frente, freada, rodado curto
  prep, beat final prep), 4 folhas chroma magenta 1600×800
  3×2 da opção C aprovada + contato triplo5, conferidas uma
  a uma, nenhuma descartada: magro, boné azul-branco pra
  trás, camiseta/jeans azuis, cordão dourado reto centrado
  nas poses em pé, proporção do Darkness, sem
  pato/microfone/notas. Folha gerada, não desenho à mão
  literal, sem aprovação do Guigo ainda. Ressalvas:
  impacto guarda braços altos lê apanhar; apanhar dente
  rangendo; dash trás lê corrida pra frente; virar lê
  andar; subir/descer vizinhos; freada sem poeira; poses
  ativas em slot sem `hit=`.
- Mobile 0.318.0/code381: cada `p6_*` substitui slot blend
  `p_b_*` sem `hit=` do clip semântico, ticks/hitboxes/save
  intactos, blend **388→364/918**, Piu 168→**192 poses
  novas distintas**, 679→703 sprites do Piu, zips 73
  partes/6.979, fatorPoseP6Piu20261227 1.1818f, preload só
  piu (Sombra sem duplicar).
- 3DS 0.295.0: **21/24 aplicadas** em slot derivado
  piu_f24-f29/f33/f35/f36/f38/f41/f42/f47-f53/f56/f162
  livre (semântica aproximada declarada); 3 sem slot
  (freada/rodado_curto/beat_final) ficam pra atlas novo,
  declarado. gfx.zip 2.029 entradas/27.736.507 bytes,
  sha256 `e31382bf…`, pinos de remontar_gfx atualizados.
  Ressalva: soco baixo/chute aéreo/dash trás/dash frente
  canvas alargado até 1,50×.
- R36S 2.196.0: 24/24 em slot variante livre (piu segue
  187 PNG, ch=3), LARG 504→508, 154 pinos de versão
  trocados; pinos de poses largas (504→508) e soco2 do Piu
  (88→107) atualizados. Ressalva: apanhar aéreo/pouso
  agachado em slot pequeno; soco baixo/soco aéreo/chute
  aéreo/dash frente canvas alargado.
- Testes host (não é aparelho): frente
  `testar_triplo6_piu.py` FALHAS 0; paridade 3DS/R36S
  idempotente (0 regravados); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK (após
  atualizar pinos LARG/soco2); Mobile captura real
  Robolectric BUILD SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo6-piu-2026-12-27/` (Darkness × Piu
  na Usina; contato não é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  364/918 só no Piu), atlas novo 3DS pras 3 sem slot, voz
  gravada, foto boa do Jhonatan, veredito lado a lado,
  decisão tamanho Mobile, subida/CI quando ele mandar,
  aparelho real. Pacote Projetos atualizado, não aplicado.
