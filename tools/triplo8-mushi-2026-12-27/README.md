# Triplo 8 do Mushi — 2026-12-27 (local, sem subir)

Está em 64%, faltam 36%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `mu8_*` das famílias fracas (esquiva,
  tonto, cair, rolamento saída, andar-trás, taunt, MAX,
  vitória, rasteira saída, chute aéreo saída, empurrão
  saída, projeção saída, contra saída, queda saída,
  levantar, avanço agarrão saída, postura recuo, rec
  aérea, derrota, judô longe saída, impacto guarda,
  bloquear, agachar, palma saída), 4 folhas chroma
  magenta 1600×800 3×2 da folha E aprovada + contato
  triplo7, conferidas uma a uma, nenhuma descartada:
  cabelo cacheado escuro, bigode/cavanhaque pequeno,
  camiseta vermelha lisa, cargo cinza-escuro, tênis
  azul, proporção do Darkness, sem avental/raio azul.
  Folha gerada, não desenho à mão literal, sem aprovação
  do Guigo ainda. Ressalvas: braços definidos; taunt
  aponta dedo; vitória boca aberta; MAX chamas vermelhas
  nos pés; cair/rec/derrota horizontais; impacto rosto
  parcial; rolamento de quatro; poses ativas em slot sem
  `hit=`.
- Mobile 0.341.0/code404: cada `mu8_*` substitui slot
  blend `m2_b_*` sem `hit=` do clip semântico,
  ticks/hitboxes/save intactos, blend **233→209/888**,
  Mushi 216→**240 poses novas distintas**, 726→750
  sprites do Mushi, zips 80 partes/7.531 (parte nova
  sprites-mushi-parte8), fatorPoseMu8Mushi20261227
  1.1818f, preload só mushi (Sombra sem duplicar).
- 3DS 0.329.0: **0/24 aplicadas** — mushi_f esgotado,
  precisa atlas novo em frente própria, declarado;
  gfx.zip inalterado.
- R36S 2.221.0: 24/24 em slot variante da família
  (mushi segue 187 PNG, ch=4), fit no canvas do slot
  sem LARG novo, 154 pinos de versão trocados, zips
  mushi parte1/2/3 remontados. Ressalva: poses largas
  menores no slot.
- Testes host (não é aparelho): frente
  `testar_triplo8_mushi.py` FALHAS 0; paridade R36S
  idempotente (md5 igual); 3DS check_syntax OK; R36S
  `make teste` headless OK; Mobile captura real
  Robolectric BUILD SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo8-mushi-2026-12-27/` (Darkness ×
  Mushi na Usina, PRIMEIRO GOLPE, HUD/retratos sem caixa
  preta; seleção grade 11, Sombra bloqueado; contato não
  é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  209/888 só no Mushi), atlas novo 3DS pras 24 sem slot,
  voz gravada, foto boa do Jhonatan, veredito lado a
  lado, decisão tamanho Mobile, subida/CI quando ele
  mandar, aparelho real. Pacote Projetos atualizado,
  não aplicado.
