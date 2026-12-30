# Triplo 7 do Mushi — 2026-12-27 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `mu7_*` das famílias fracas (entrada,
  taunt, vitória, tonto, derrota, andar, andar-trás,
  correr, pular, rolamento, esquiva, cair, levantar,
  rec aérea, MAX, dash frente, virar, freada, rasteira
  judô prep, chute judô prep, projeção prep, empurrão CD
  prep, contra-ataque prep, queda pesada prep), 4 folhas
  chroma magenta 1600×800 3×2 da folha E aprovada +
  contato triplo6, conferidas uma a uma, nenhuma
  descartada: cabelo cacheado escuro, bigode/cavanhaque
  pequeno, camiseta vermelha lisa, cargo cinza-escuro,
  tênis azul, proporção do Darkness, sem avental/raio
  azul. Folha gerada, não desenho à mão literal, sem
  aprovação do Guigo ainda. Ressalvas: braços definidos;
  taunt aponta dedo; derrota rosto escondido; rolamento
  bola rosto parcial; cair/rec aérea horizontais; MAX
  chamas vermelhas nos pés; virar costas parciais;
  freada com poeira; projeção de costas; empurrão palmas
  abertas; dash frente/virar/freada em slot de clip
  vizinho (correr/andar/pouso corrida, clips sem blend
  livre); poses ativas em slot sem `hit=`.
- Mobile 0.330.0/code393: cada `mu7_*` substitui slot
  blend `m2_b_*` sem `hit=` do clip semântico,
  ticks/hitboxes/save intactos, blend **257→233/888**,
  Mushi 192→**216 poses novas distintas**, 702→726
  sprites do Mushi, zips 75 partes/7.267,
  fatorPoseMu7Mushi20261227 1.1818f, preload só mushi
  (Sombra copia lendo a pasta mushi, sem duplicar).
- 3DS 0.312.0: **24/24 aplicadas** nos últimos slots
  derivados `mushi_f` livres (f30-f32/f34/f37/f39/f40/
  f43-f46/f54/f57-f59/f159-f161/f163-f168, semântica
  aproximada declarada, fit no canvas do slot). gfx.zip
  2.202 entradas/29.329.903 bytes, sha256 `bf5f6382…`,
  pinos de remontar_gfx atualizados.
- R36S 2.209.0: 24/24 em slot variante livre (mushi
  segue 187 PNG, ch=4), fit no canvas do slot sem LARG
  novo, 154 pinos de versão trocados, zips mushi
  parte1/2/3 remontados. Ressalva: poses largas menores
  no slot.
- Testes host (não é aparelho): frente
  `testar_triplo7_mushi.py` FALHAS 0; paridade
  idempotente (2ª execução sem mudança de versão);
  3DS check_syntax + remontar_gfx OK; R36S `make teste`
  headless OK; Mobile captura real Robolectric
  BUILD SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo7-mushi-2026-12-27/` (Darkness ×
  Mushi na Usina, seleção grade 11 Sombra bloqueado;
  contato não é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  233/888 só no Mushi), voz gravada, foto boa do
  Jhonatan, veredito lado a lado, decisão tamanho
  Mobile, subida/CI quando ele mandar, aparelho real.
  Pacote Projetos atualizado, não aplicado.
