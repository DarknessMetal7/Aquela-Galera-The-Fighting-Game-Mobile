# Triplo 7 do Piu — 2026-12-27 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `p7_*` das famílias fracas (entrada,
  taunt, vitória, tonto, derrota, andar, andar-trás,
  correr, pular, rolamento, esquiva, cair, levantar,
  rec aérea, MAX, dash frente, virar, freada, chute
  rodado prep, rodado esforçado prep, esforço carga,
  empurrão CD prep, recuo tropeçando, soco esforçado
  prep), 4 folhas chroma magenta 1600×800 3×2 da opção C
  aprovada + contato triplo6, conferidas uma a uma,
  nenhuma descartada: magro, boné azul-branco pra trás,
  camiseta/jeans azuis, cordão dourado reto centrado nas
  poses em pé, proporção do Darkness, sem
  pato/microfone/notas. Folha gerada, não desenho à mão
  literal, sem aprovação do Guigo ainda. Ressalvas:
  braços definidos; vitória sorriso largo; taunt aponta
  dedo; tonto cabeça pra trás; rolamento bola sem rosto;
  cair horizontal; MAX aura azul grande; virar de
  costas; freada com poeira; empurrão palmas abertas;
  esforço/soco esforçado dente rangendo; poses ativas em
  slot sem `hit=`.
- Mobile 0.329.0/code392: cada `p7_*` substitui slot
  blend `p_b_*` sem `hit=` do clip semântico,
  ticks/hitboxes/save intactos, blend **364→340/918**,
  Piu 192→**216 poses novas distintas**, 703→727 sprites
  do Piu, zips 75 partes/7.243, fatorPoseP7Piu20261227
  1.1818f, preload só piu (Sombra sem duplicar).
- 3DS 0.310.0: **0/24 aplicadas** — piu_f esgotado
  (f00-f71/f159-f168 todos usados), precisa atlas novo
  em frente própria, declarado; gfx.zip inalterado.
- R36S 2.208.0: 24/24 em slot variante livre (piu segue
  187 PNG, ch=3), fit no canvas do slot sem LARG novo,
  154 pinos de versão trocados, zips piu parte1/2
  remontados. Ressalva: poses largas menores no slot
  (andar-trás/freada/levantar em slot pequeno).
- Testes host (não é aparelho): frente
  `testar_triplo7_piu.py` FALHAS 0; paridade R36S
  idempotente (md5 igual na 2ª execução); 3DS
  check_syntax OK; R36S `make teste` headless OK;
  Mobile captura real Robolectric BUILD SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo7-piu-2026-12-27/` (Darkness ×
  Piu na Usina; seleção grade 11, Sombra bloqueado;
  contato não é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  340/918 só no Piu), atlas novo 3DS pras 24 sem slot,
  voz gravada, foto boa do Jhonatan, veredito lado a
  lado, decisão tamanho Mobile, subida/CI quando ele
  mandar, aparelho real. Pacote Projetos atualizado,
  não aplicado.
