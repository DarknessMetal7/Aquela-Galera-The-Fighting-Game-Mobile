# Triplo 7 do Darkness — 2026-12-27 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `r_*` das famílias fracas (entrada, taunt,
  vitória, tonto, derrota, andar, andar-trás, correr, pular,
  rolamento, esquiva saída, cair, levantar, rec aérea, MAX,
  dash frente, virar, freada, garra cruzada/gancho/aérea/
  descendente/largo prep, especial saída), 4 folhas chroma
  verde 1600×800 3×2 da opção D + contato triplo6,
  conferidas uma a uma, nenhuma descartada: magrinho,
  cabelão cacheado roxo, bigode+cavanhaque, lápis nos
  olhos, garras sempre abertas. Folha gerada, não desenho
  à mão literal, sem aprovação do Guigo ainda. Ressalvas:
  entrada/vitória vizinhas; taunt aponta; derrota rosto
  escondido; rolamento bola sem rosto; esquiva sentado;
  MAX aura roxa grande; freada poeira branca; poses ativas
  em slot sem `hit=`.
- Mobile 0.314.0/code377: cada `r_*` substitui slot blend
  `w_b_*` sem `hit=` do clip semântico, ticks/hitboxes/save
  intactos, blend **462→438/952**, Darkness 192→**216
  poses novas distintas**, 682→706 sprites guigo, zips 73
  partes/6.883, fatorPoseR20261227 1.1818f, preload só
  guigo (Sombra sem duplicar).
- 3DS 0.290.0: **19/24 aplicadas** em slot derivado
  darkness_f52-f71/f191 livre; 5 sem slot (garra gancho/
  aérea/descendente/largo prep, especial saída) ficam pra
  frente de atlas novo, declarado. gfx.zip 1.962
  entradas/27.152.640 bytes, sha256 `32c98439…`, pinos de
  remontar_gfx atualizados.
- R36S 2.191.0: **12/24 aplicadas** em slot livre
  (guigo segue 187 PNG, ch=0), LARG 482→484, 156 pinos;
  12 sem slot declarado (bases idle/soco15/card/taunt/
  vitória/soco/soco2 preservadas pelos pinos de proporção
  — taunt/vitória/soco/soco2 restauradas após 2 falhas do
  autoteste, corrigido e verde).
- Testes host (não é aparelho): frente
  `testar_triplo7.py` FALHAS 0; paridade 3DS/R36S
  idempotente (0 regravados); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK; Mobile
  captura real Robolectric BUILD SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo7-darkness-2026-12-27/` (Darkness ×
  Batuta na Usina, PRIMEIRO GOLPE, HUD/retratos sem caixa
  preta; seleção grade 11, Sombra bloqueado; contato não é
  captura).
- Falta: triplo integral aprovado um a um (blend ainda
  438/952 só no Darkness), atlas novo 3DS/R36S pras poses
  sem slot, voz gravada, foto boa do Jhonatan, veredito
  lado a lado, decisão tamanho Mobile, subida/CI quando
  ele mandar, aparelho real. Pacote Projetos atualizado,
  não aplicado.
